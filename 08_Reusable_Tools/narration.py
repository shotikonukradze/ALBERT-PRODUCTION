"""Place original PCM at phrase boundaries. Make the cue sheet and a stereo dialogue mix."""
from pathlib import Path
import sys, json, subprocess as sp
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
from scipy.ndimage import gaussian_filter1d,maximum_filter1d

RATE=48000
def samples(t):return round(t*RATE)
def db(d):return 10**(d/20)
def rms(x):return max(1e-9,np.mean(x*x)**.5)
def stamp(s):
    m=round(s*1000)
    return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02},{m%1000:03}'

def schedule(cfg):
    phrases=cfg['phrases']
    fps=cfg['fps']
    end=prev=0
    rows=[]
    for i,(a,b,t,line) in enumerate(phrases):
        stop=t+b-a
        if not (prev<=a<b<=cfg['source_seconds'] and end<=t<stop<=cfg['duration']):
            raise ValueError(f'Overlapping or out-of-range phrase {i+1}')
        following=phrases[i+1][2] if i+1<len(phrases) else cfg['duration']+.1
        ti=round(max(0,t-.09)*fps)/fps
        to=round(min(following-.10,stop+.26,cfg['duration'])*fps)/fps
        rows.append((ti,to,line))
        prev=b;end=stop
    return rows

def stem(p):
    r,x=wavfile.read(p)
    assert r==RATE and x.dtype==np.int16
    return x.astype(float)/32768

def process(cfg,src,music,effects,work,srt):
    work.mkdir(exist_ok=True,parents=True)
    rows=schedule(cfg)
    srt.write_text('\n\n'.join(f'{i+1}\n{stamp(a)} --> {stamp(b)}\n{s}' for i,(a,b,s) in enumerate(rows))+'\n',encoding='utf8',newline='\n')
    raw=work/'original_48k.wav'
    sp.run(['ffmpeg','-v','error','-y','-i',str(src),'-map','0:a:0','-ac','1','-ar','48000','-c:a','pcm_s16le',str(raw)],check=True)
    x=stem(raw);n=samples(cfg['duration'])
    if abs(len(x)-samples(cfg['source_seconds']))>RATE*.01:raise ValueError('Wrong voice take')
    clean=np.zeros(n);voice=np.zeros(n);duck=np.zeros(n);last=0
    phrases=cfg['phrases'];report=[]
    # Keep all samples of the take, including its natural breaths. Only insert quiet time.
    bounds=[0]+[samples((p[1]+q[0])/2) for p,q in zip(phrases,phrases[1:])]+[len(x)]
    for i,(a,b,d,line) in enumerate(phrases):
        l,r=bounds[i:i+2]
        head=l+samples(d)-samples(a);tail=head+r-l
        assert head>=last and tail<=n
        clip=x[l:r].copy()
        # Edits are in room tone, never inside a spoken phoneme.
        edge=samples(.006)
        if max(rms(clip[:edge]),rms(clip[-edge:]))>db(-48):raise ValueError(f'Check break at cue {i+1}')
        clean[head:tail]=clip
        clip[:edge]*=np.linspace(0,1,edge);clip[-edge:]*=np.linspace(1,0,edge)
        active=x[samples(a):samples(b)]
        gain=np.clip(db(-22)/rms(active),db(-1),db(7.5))
        voice[head:tail]=clip*gain
        left=max(0,samples(d-.095));right=min(n,samples(d+b-a+.14))
        duck[left:right]=1
        report.append([i+1,round(d,3),round(d+b-a,3),round((head-last)/RATE,4),round(20*np.log10(gain),2)])
        last=tail
    # Original sample order and duration are preserved even in the archived dialogue stem.
    wavfile.write(work/'dialogue_raw.wav',RATE,(clean*32768).astype(np.int16))
    voice=sosfilt(butter(2,67,'highpass',fs=RATE,output='sos'),voice)
    # Smooth gain at 1 ms resolution. Tame loud syllables without raising breaths.
    peak=maximum_filter1d(abs(voice).reshape(-1,48).max(1),size=37)
    reduction=gaussian_filter1d(np.maximum(0,20*np.log10(peak+1e-8)+10)*.58,10)
    voice*=np.repeat(db(-reduction),48)
    music,fx=stem(music),stem(effects)
    assert music.shape==fx.shape==(n,2)
    env=gaussian_filter1d(duck.reshape(-1,48).max(1),83)
    env=np.repeat(env,48)[:,None]
    m=music*db(-3.2-9.5*env)
    f=fx*db(-2.3-3.5*env)
    mix=voice[:,None]+m+f
    wavfile.write(work/'dialogue.wav',RATE,voice.astype('float32'))
    wavfile.write(work/'premix.wav',RATE,mix.astype('float32'))
    # Measured loudness normalization. Leave headroom for the two AAC encodes.
    target='loudnorm=I=-16:TP=-2:LRA=9'
    cmd=['ffmpeg','-hide_banner','-nostats','-y','-i',str(work/'premix.wav'),'-af']
    log=sp.run(cmd+[target+':print_format=json','-f','null','-'],capture_output=True,text=True,check=True).stderr
    levels=json.loads(log[log.rfind('{'):log.rfind('}')+1])
    filt=target+''.join(':'+k+'='+levels[v] for k,v in [('measured_I','input_i'),('measured_TP','input_tp'),('measured_LRA','input_lra'),('measured_thresh','input_thresh'),('offset','target_offset')])
    sp.run(cmd+[filt+':linear=true,aresample=48000','-c:a','pcm_s24le',str(work/'mix.wav')],check=True,stderr=sp.PIPE)
    print('Voice placement (cue, onset, end, inserted silence, trim dB)',report)
    print('Additional silence in seconds',round((n-len(x))/RATE,3),'premix',levels['input_i'],levels['input_tp'])
    mask=duck.astype(bool)
    for label,y in [('voice',voice),('music',m),('effects',f)]:
        print(label,'speech-window RMS dBFS',round(20*np.log10(rms(y[mask])),1))
    return rows

if __name__=='__main__':
    process(json.loads(Path('Episodes/001_v3_sync.json').read_text('utf8')),Path('05_Audio/Albert/001_original.mp3'),
            Path('05_Audio/Music.wav'),Path('05_Audio/Effects.wav'),Path('05_Audio/Albert/V3'),Path('02_Scripts/001_v3_KA.srt'))

