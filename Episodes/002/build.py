"""Run from studio root. Reuse completed, input-hashed 5 s takes on resume."""
from stage import *
PRE.mkdir(exist_ok=True,parents=True);CACHE.mkdir(exist_ok=True,parents=True)
mode=sys.argv[1]
if mode=='sheet':
 times=list(map(float,sys.argv[2:]))
 w=216;e=Studio(360)
 sheet=Image.new('RGB',(5*w,ceil(len(times)/5)*384))
 for i,t in enumerate(times):
  im=Image.frombytes('RGBA',e.size,e.frame(t)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
  im=im.resize((w,384),Image.Resampling.LANCZOS)
  ImageDraw.Draw(im).text((5,5),str(t),fill='white',stroke_width=1,stroke_fill='black')
  sheet.paste(im,(i%5*w,i//5*384))
 sheet.save(PRE/'review.jpg',quality=94)
elif mode=='clips':
 e=Studio(288)
 for a,b in [(3.45,5.45),(10.65,15.25),(17.15,23.35),(24.7,26.9),(35.53,36.75),(37.9,39.7),(40.72,42.),(48.3,55.67)]:
  movie(e,PRE/f'cut_{a}.mp4',a,b,30,False)
elif mode=='master':
 e=Studio(1080)
 deps=[p for d in [HERE,Path('04_Animations'),Path('03_Assets/Albert')] for p in d.iterdir() if p.suffix in ('.frag','.vert','.glsl','.py','.json') and p.name!='audio.py']
 deps+=[Path('08_Reusable_Tools/cinematic.py'),Path('03_Assets/Earth/blue.jpg')]
 key=hashlib.sha256(b''.join(p.read_bytes() for p in sorted(deps))).hexdigest()[:14]
 folder=CACHE/key;folder.mkdir(exist_ok=True)
 files=[]
 for start in range(0,60,5):
  f=folder/f'{start:02}.mp4'
  if not f.exists():
   tmp=folder/'working.mp4';movie(e,tmp,start,start+5,60,True);tmp.replace(f)
  files.append(f)
 lst=folder/'clips.txt';lst.write_text(''.join(f"file '{f.name}'\n" for f in files))
 out=Path('07_Final_Videos/EP02_EARTH_ROTATION.mp4')
 sp.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(lst),'-i','05_Audio/Albert/E02/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',str(folder/'episode.mp4')],check=True)
 (folder/'episode.mp4').replace(out)
 print(out)
else:raise ValueError(mode)

