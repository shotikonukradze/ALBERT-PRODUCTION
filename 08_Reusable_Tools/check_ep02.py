from pathlib import Path
import json,hashlib,subprocess as sp
import numpy as np
from scipy.io import wavfile
from scipy.signal import correlate
ep=Path('Episodes/002')
m=Path('07_Final_Videos/EP02_EARTH_ROTATION.mp4')
p=Path('06_Previews/EP02_EARTH_ROTATION_MOBILE.mp4')
a=Path('05_Audio/Albert/E02')
sha=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
c=json.loads((ep/'episode.json').read_text('utf8'))['beats']
d=json.loads((ep/'alignment.json').read_text('utf8'))
assert all(x[1]<=y[0] for x,y in zip(c,c[1:]))
assert max(abs(t-d['words'][k][0]+.07) for t,b,line,k in c)<.0011
assert ' '.join((ep/'script.txt').read_text('utf8').split())==' '.join(' '.join(line.split()) for t,b,line,k in c)
print('Caption checks pass')
assert 0<p.read_bytes().index(b'moov')<p.read_bytes().index(b'mdat')
for f in [m,p]:
 receipt=json.loads(Path('13_Quality_Control',f.stem+'.json').read_text())
 assert receipt['sha256']==sha(f)
raw=wavfile.read(a/'original_48k.wav')[1]
assert np.array_equal(raw,wavfile.read(a/'dialogue_raw.wav')[1][:len(raw)])
pcm=wavfile.read(a/'dialogue.wav')[1]
for f in [m,p]:
 b=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(f),'-vn','-ac','1','-ar','48000','-f','f32le','-']),np.float32)
 lags=[]
 for start,stop,line,k in c:
  i,j=round(start*48000),round(stop*48000)
  lags.append(int(np.argmax(correlate(b[i-2400:j+2400],pcm[i:j],mode='valid'))-2400))
 print(f,'max offset across caption windows, samples',max(map(abs,lags)))
 assert max(map(abs,lags))<48
 assert max(abs(b[58*48000:]))<.0001
log=sp.run(['ffmpeg','-hide_banner','-v','info','-i',str(p),'-vn','-af','loudnorm=print_format=json','-f','null','-'],stderr=sp.PIPE,text=True,check=True).stderr
meter=json.loads(log[log.rfind('{'):log.rfind('}')+1])
print('phone loudness',meter['input_i'],meter['input_tp'])
assert float(meter['input_tp'])<0
