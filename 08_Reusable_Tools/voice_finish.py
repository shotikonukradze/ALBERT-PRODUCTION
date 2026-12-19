"""Saturn V3 finishing pass. Decode V2 as the base. Only replace the changed caption band."""
from pathlib import Path
import sys, json, subprocess as sp, hashlib
import numpy as np
from PIL import Image
import saturn_v2 as v2
from narration import schedule
from transitions import ease

ROOT=Path('09_Cache/voiced')
ROOT.mkdir(exist_ok=True)
ORIGINAL=Path('07_Final_Videos/FINAL_VIDEO_V2.mp4')
OUT=Path('07_Final_Videos/FINAL_VIDEO_V3_VOICED.mp4')
SOUND=Path('05_Audio/Albert/V3/mix.wav')
CFG=json.loads(Path('Episodes/001_v3_sync.json').read_text('utf8'))
OLD=[row[:3] for row in v2.C['beats']]
NEW=schedule(CFG)
W,H,TOP,HEIGHT=1080,1920,1408,272
fps=60
def sha(f):
    with f.open('rb') as src:return hashlib.file_digest(src,'sha256').hexdigest()
def state(rows,t):
    for a,z,line in rows:
        if a<=t<z:
            weight=ease(a,a+.092,t)*ease(z,z-.09,t)
            if weight>0:return line,round(weight,6)
    return None

class Band:
    def __init__(self):
        # Original camera, choreography, lighting and particles. Apply only changed subtitle timings.
        self.engine=v2.Cut(W).engine
        for a,z,img in self.engine.captions:img.release()
        self.engine.captions=[]
        for a,z,line in NEW:
            im=v2.render.caption(line,v2.C['accent'])
            tex=self.engine.c.texture(im.size,4,im.tobytes())
            tex.build_mipmaps()
            self.engine.captions.append((a,z,tex))
        self.blank=bytes(W*HEIGHT*4)
        self.count=0
    def patch(self,n):
        t=n/fps
        if state(OLD,t)==state(NEW,t):return self.blank
        self.count+=1
        # Expand the source sampling region for distortion in the brief lens crossing.
        scissor=(0,H-TOP-HEIGHT-40,W,HEIGHT+80)
        e=self.engine
        e.raw.scissor=e.resolve.scissor=None if 8.5<t<10.45 else scissor
        e.out.scissor=e.gate.scissor=None if 8.5<t<10.45 else scissor
        rgba=np.frombuffer(e.frame(t),np.uint8).reshape(H,W,4)
        patch=rgba[H-TOP-HEIGHT:H-TOP].copy()
        # Feather the top and bottom outside the lettering to avoid a compression seam.
        for j in range(16):patch[[j,-1-j],:,3]=j*16
        return patch.tobytes()

def picture(proof):
    digest=hashlib.sha256()
    for path in [Path(__file__),Path('08_Reusable_Tools/narration.py'),Path('08_Reusable_Tools/saturn_v2.py'),
                 Path('Episodes/001_v3_sync.json'),Path('Episodes/001_v2.json'),Path('03_Assets/Albert/rig.py'),
                 *sorted(Path('04_Animations').glob('*.*'))]:
        digest.update(path.read_bytes())
    movie=ROOT/('picture-'+digest.hexdigest()[:14]+'.mp4')
    if not proof and movie.exists():return movie
    b=Band()
    if proof:
        for n in [13,185,370,567,800,1088,1207,1562,1690,2378,2427,2462,3020,3100,3556]:
            raw=b.patch(n)
            if not any(raw):continue
            im=Image.frombytes('RGBA',(W,HEIGHT),raw).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
            im.resize((540,HEIGHT//2)).save(ROOT/f'patch{n:04}.png')
        return
    tmp=ROOT/'pending.mp4'
    command=['ffmpeg','-hide_banner','-v','error','-xerror','-y','-i',str(ORIGINAL),
             '-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{HEIGHT}','-framerate','60','-i','pipe:0',
             '-filter_complex',f'[1:v]vflip,scale=out_color_matrix=bt709,format=yuva420p[band];[0:v][band]overlay=x=0:y={TOP}:format=yuv420:shortest=1[video]',
             '-map','[video]','-an','-c:v','h264_nvenc','-preset','p6','-rc','cbr','-b:v','18M',
             '-maxrate','18M','-bufsize','36M','-g','120','-spatial-aq','1','-colorspace','bt709',
             '-color_trc','bt709','-color_primaries','bt709','-pix_fmt','yuv420p',str(tmp)]
    p=sp.Popen(command,stdin=sp.PIPE)
    try:
        for n in range(3600):
            p.stdin.write(b.patch(n))
            if (n+1)%600==0:print('Composited',n+1,'frames',flush=True)
    finally:
        p.stdin.close()
        code=p.wait()
    if code:raise RuntimeError('FFmpeg caption composite failed')
    assert len(v2.packet_hashes(tmp,'v:0'))==3600
    print(b.count,'changed caption frames out of 3600')
    tmp.replace(movie)
    return movie
def main():
    if sha(ORIGINAL)!=json.loads(Path('13_Quality_Control/FINAL_VIDEO_V2.json').read_text())['sha256']:
        raise ValueError('Restore the verified V2 parent before applying the edit.')
    proof='--proof' in sys.argv
    pic=picture(proof)
    if proof:return
    tmp=ROOT/'master.mp4'
    sp.run(['ffmpeg','-v','error','-xerror','-y','-i',str(pic),'-i',str(SOUND),'-map','0:v','-map','1:a',
            '-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',str(tmp)],check=True)
    tmp.replace(OUT)
    sp.run([sys.executable,'08_Reusable_Tools/verify.py',str(OUT)],check=True)
if __name__=='__main__':main()

