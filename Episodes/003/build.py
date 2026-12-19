"""Render independent shot ranges. Only successful ranges enter the cache."""
from film import *
import time,hashlib,subprocess as sp
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
MASTER=Path('07_Final_Videos/ALBERT_STOP_TIME.mp4')
FPS=30;N=2652
def segment(task):
 first,last,width,output,final=task
 if output.exists():return str(output)
 start(width)
 temp=output.with_suffix('.part.mp4')
 st=time.monotonic()
 # H.264 4:4:4 intermediate for the final full chroma composite.
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-s',f'{width}x{width*16//9}','-pix_fmt','bgra','-r',str(FPS),'-i','-','-an','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-threads','2','-c:v','libx264','-preset','ultrafast','-pix_fmt','yuv444p' if final else 'yuv420p','-crf','0' if final else '15',str(temp)]
 proc=sp.Popen(cmd,stdin=sp.PIPE)
 for j in range(first,last):
  draw(j/FPS);proc.stdin.write(pixels())
 proc.stdin.close()
 if proc.wait():raise RuntimeError(output)
 temp.replace(output)
 print(first,last,round(time.monotonic()-st,2),'seconds',flush=True)
 return str(output)
def signature():
 files=['paint.py','cast.py','city.py','morning.py','evening.py','film.py','timing.json']
 return hashlib.sha256(b''.join((EP/name).read_bytes() for name in files)).hexdigest()[:12]
if __name__=='__main__':
 mode=sys.argv[1];final=mode=='master'
 os.environ['OPENBLAS_NUM_THREADS']='1'
 if final:
  ranges=[(a,min(N,a+90)) for a in range(0,N,90)]
  folder=TMP/signature()
 else:
  ranges=[(round(a*30),round(b*30)) for a,b in [(3,4.33),(14.39,15.13),(22.63,23.38),(31.14,32.5),(38.15,38.95),(63.8,65.54),(66.56,67.78),(70.3,71.48),(85.12,86.3)]]
  folder=PRE/signature()
 folder.mkdir(exist_ok=True,parents=True)
 tasks=[(a,b,1080 if final else 270,folder/f'{a:04d}.mp4',final) for a,b in ranges]
 print(folder,flush=True)
 with ProcessPoolExecutor(max_workers=4) as pool:
  files=list(pool.map(segment,tasks))
 if not final:
  im=Image.new('RGB',(7*126,len(files)*224))
  for j,f in enumerate(files):
   raw=sp.check_output(['ffmpeg','-loglevel','error','-xerror','-i',f,'-vf','scale=126:224:in_color_matrix=bt709','-pix_fmt','rgb24','-f','rawvideo','-'])
   row=np.frombuffer(raw,np.uint8).reshape(-1,224,126,3)
   for i,q in enumerate(np.linspace(0,len(row)-1,7).astype(int)):im.paste(Image.fromarray(row[q]),(i*126,j*224))
  im.save(PRE/'sequences.jpg',quality=95)
 else:
  lst=folder/'join.txt'
  lst.write_text(''.join(f"file '{Path(f).name}'\n" for f in files),'utf8')
  sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(lst),'-i','05_Audio/Albert/E03/mix.wav','-map','0:v','-map','1:a','-c:v','h264_nvenc','-preset','p6','-rc','vbr','-cq','15','-b:v','18M','-maxrate','26M','-bufsize','44M','-spatial-aq','1','-g','60','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:a','aac','-ar','48000','-b:a','256k','-metadata','title=რა მოხდებოდა, დროის გაჩერება რომ შეგეძლოს?','-metadata','artist=ALBERT','-movflags','+faststart',str(folder/'final.mp4')],check=True)
  (folder/'final.mp4').replace(MASTER)
  print('Saved',MASTER)

