import sys,os,json,importlib,subprocess as sp,hashlib,time,argparse
from pathlib import Path
sys.path.insert(0,'03_Assets/Albert')
from geometry import *
from environment import cosmos
from transitions import ease
from PIL import Image,ImageFont,ImageDraw,ImageFilter
from functools import lru_cache
def caption(txt,color):
 art=Image.new('RGBA',(1080,240));pen=ImageDraw.Draw(art)
 for size in range(52,34,-1):
  font=ImageFont.truetype('03_Assets/fonts/georgian-bold.ttf',size)
  lines=[]
  for para in txt.split('\n'):
   line=''
   for word in para.split():
    if font.getlength((line+' '+word).strip())>876:lines.append(line);line=''
    line=(line+' '+word).strip()
   lines.append(line)
  if len(lines)<=2:break
 if len(lines)>2:raise ValueError(txt)
 for i,line in enumerate(lines):
  y=118+(i-(len(lines)-1)*.5)*68
  pen.text((520,y),line,font=font,fill=color if i==0 and (len(lines)>1 or '?' in line) else '#fff5df',stroke_width=4,stroke_fill='#0a1327',anchor='mm')
 alpha=art.getchannel('A').filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(10))
 sh=Image.new('RGBA',art.size,'#050e20');sh.putalpha(alpha.point(lambda x:int(x*.79)))
 return Image.alpha_composite(sh,art)
class Engine:
 def __init__(self,conf,w,aa,caps):
  self.conf=conf;self.module=importlib.import_module(conf['module']);self.size=(w,w*16//9)
  self.c=c=gl.create_standalone_context(require=330);print(c.info['GL_RENDERER'],self.size,flush=True)
  self.b=Batch(c);self.raw=c.simple_framebuffer(self.size,samples=aa)
  self.tex=c.texture(self.size,4);self.tex.repeat_x=self.tex.repeat_y=False
  self.resolve=c.framebuffer([self.tex]);self.out=c.simple_framebuffer(self.size)
  self.programs=[]
  for k in ['sky','final']:
   p=c.program(vertex_shader=Path('04_Animations/screen.vert').read_text(),fragment_shader=Path('04_Animations/'+k+'.frag').read_text())
   self.programs.append((p,c.vertex_array(p,[])))
  a=cosmos(conf['seed']);self.atlas=c.texture(a.shape[:2],4,a);self.atlas.build_mipmaps()
  self.portal=c.texture(self.size,4);self.portal.repeat_x=self.portal.repeat_y=False
  self.gate=c.framebuffer([self.portal]);self.caps=caps;self.captions=[]
  for t,e,s,n in conf['beats']:
   im=caption(s,conf['accent'])
   tex=c.texture(im.size,4,im.tobytes());tex.build_mipmaps();self.captions.append((t,e,tex))
 def frame(self,t):
  c=self.c
  if 8.5<t<10.45 and self.conf['module']=='saturn':
   self.through=True;self.frame(10.451+(10.45-t)*.48);c.copy_framebuffer(self.gate,self.out);self.through=False
  data=self.module.draw(self.b,t,self.conf);data['time']=t
  self.raw.use();self.raw.clear();c.disable(gl.DEPTH_TEST)
  def draw(i):
   p,vao=self.programs[i]
   for k,v in data.items():
    if k in p:p[k]=v
   vao.render(vertices=3)
  self.atlas.use(0);draw(0)
  c.enable(gl.DEPTH_TEST);self.b.flush(t)
  c.copy_framebuffer(self.resolve,self.raw)
  self.out.use();c.disable(gl.DEPTH_TEST);self.tex.use(0)
  self.portal.use(2);data['portal']=2;data['caption']=1;data['opacity']=0.
  for start,end,img in self.captions:
   if start<=t<end and self.caps and not getattr(self,"through",False):
    img.use(1);data['opacity']=ease(start,start+.092,t)*ease(end,end-.09,t);break
  draw(1)
  return self.out.read(components=4)
def movie(engine,path,a,b,fps,final):
 codec=['-c:v','h264_nvenc','-preset','p5','-rc','cbr','-b:v','17M','-maxrate','17M','-bufsize','34M','-g','120','-spatial-aq','1'] if final else ['-c:v','libx264','-preset','veryfast','-crf','17']
 w,h=engine.size
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{w}x{h}','-r',str(fps),'-i','-','-vf','vflip,scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',*codec,str(path)]
 proc=sp.Popen(cmd,stdin=sp.PIPE);s=time.monotonic()
 for j in range(round(a*fps),round(b*fps)):proc.stdin.write(engine.frame(j/fps))
 proc.stdin.close()
 if proc.wait():raise RuntimeError(path)
 print(path,round((b-a)*fps/(time.monotonic()-s),2),'fps',flush=True)
def main():
 p=argparse.ArgumentParser()
 p.add_argument('mode',choices=['still','preview','master']);p.add_argument('--episode',default='001');p.add_argument('--width',type=int,default=360);p.add_argument('--aa',type=int,default=4);p.add_argument('--times',nargs='+',type=float);p.add_argument('--clean',action='store_true');p.add_argument('--fps',default=30,type=int);p.add_argument('--name',default='test')
 arg=p.parse_args();cp=Path('Episodes')/(arg.episode+'.json');conf=json.loads(cp.read_text('utf8'))
 final=arg.mode=='master'; eng=Engine(conf,1080 if final else arg.width,arg.aa,not arg.clean)
 if arg.mode=='still':
  for t in arg.times:
   im=Image.frombytes('RGBA',eng.size,eng.frame(t)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
   im.save('06_Previews/'+arg.name+('%06.2f'%t)+'.png')
 elif not final:movie(eng,'06_Previews/'+arg.name+'.mp4',*arg.times,arg.fps,False)
 else:
  h=hashlib.sha256(str((arg.aa,arg.clean)).encode())
  for f in [cp,Path('03_Assets/Albert/rig.py'),*sorted(Path('04_Animations').glob('*.*'))]:h.update(f.read_bytes())
  folder=Path('09_Cache')/h.hexdigest()[:16];folder.mkdir(exist_ok=True)
  files=[]
  for i in range(0,conf['seconds'],5):
   path=folder/f'{i:03}.mp4';files.append("file '"+path.name+"'")
   if path.exists():print('Reusing',path);continue
   tmp=folder/'working.mp4';movie(eng,tmp,i,min(i+5,conf['seconds']),60,True)
   tmp.rename(path);print('Complete',i,flush=True)
  (folder/'list.txt').write_text('\n'.join(files))
  sp.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',str(folder/'list.txt'),'-c','copy','09_Cache/picture.mp4'],check=True)
if __name__=='__main__':main()


