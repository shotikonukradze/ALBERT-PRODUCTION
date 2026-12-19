import sys,json,time,subprocess as sp,hashlib
from pathlib import Path
sys.path[:0]=['04_Animations','03_Assets/Albert','08_Reusable_Tools']
from cinematic import *
from acting import perform,Speech,sequence
from environment import cosmos
from render import caption,movie
from PIL import Image,ImageDraw,ImageFont,ImageFilter
HERE=Path('Episodes/002');PRE=Path('06_Previews/E02');CACHE=Path('09_Cache/e02')
cfg=json.loads((HERE/'episode.json').read_text('utf8'));voice=Speech(json.loads((HERE/'alignment.json').read_text('utf8')))
def rounded(u,v):
 a,b,c=sphere(u,v)
 def bend(x):return (1 if x>=0 else -1)*abs(x)**.244
 return bend(a),bend(b),bend(c)
def block():
 vs=[]
 for k in range(3):
  for sign in [-1,1]:
   n=np.eye(3)[k]*sign;a=np.eye(3)[(k+1)%3];b=np.eye(3)[(k+2)%3]
   for u,v in [(-1,-1),(1,-1),(1,1),(-1,-1),(1,1),(-1,1)]:vs.append([*(n+u*a+v*b),*n])
 return np.array(vs,'f4'),None
class Stage(Batch):
 def __init__(self,c):
  self.ctx=c;self.queue={};self.parts={}
  fs=Path('04_Animations/mesh.frag').read_text().replace('uniform float time;', 'uniform float time;uniform int location;')
  fs=fs[:fs.index(' c=mix(c,vec3(.065')]+(HERE/'materials.glsl').read_text()
  self.p=c.program(vertex_shader=Path('04_Animations/mesh.vert').read_text(),fragment_shader=fs)
  meshes=meshlib();meshes['box']=block();meshes['soft']=grid(rounded,32,20)
  meshes['cone']=grid(lambda u,v:((1-v*.992)*cos(tau*u),2*v-1,(1-v*.992)*sin(tau*u)),14,4)
  meshes['spire']=grid(lambda u,v:((1-v*.992)*cos(tau*u+pi/4),2*v-1,(1-v*.992)*sin(tau*u+pi/4)),4,2)
  for k,(v,i) in meshes.items():
   inst=c.buffer(reserve=80*18000,dynamic=True)
   vao=c.vertex_array(self.p,[(c.buffer(v),'3f 3f','pos','nor'),(inst,'16f 4f /i','model','ink')],c.buffer(i) if i is not None else None)
   self.parts[k]=(vao,inst);self.queue[k]=[]
 def box(self,m,p,s,c,mat=9,kind='box'):self.draw(m@T(*p)@S(*s),c,kind,mat)
 def soft(self,m,p,s,c,mat=9):self.box(m,p,s,c,mat,'soft')
 def dot(self,m,p,s,c,mat=9):self.box(m,p,s,c,mat,'dot')
 def freeze(self):
  result={k:np.array(q,dtype='f4') for k,q in self.queue.items() if q}
  for q in self.queue.values():q.clear()
  return result
 def instance(self,m,rows):
  for k,data in rows.items():
   a=data.copy();a[:,:16]=(data[:,:16].reshape(-1,4,4)@m.T).reshape(-1,16);self.queue[k].extend(a)
def lettering(lines):
 art=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(art)
 for text,x,y,sz,col in lines:
  face=ImageFont.truetype('03_Assets/fonts/georgian-bold.ttf',sz)
  d.text((x,y),text,font=face,fill='#'+col,stroke_width=2,stroke_fill='#122336',anchor='mm')
 shadow=Image.new('RGBA',art.size,'#071322');shadow.putalpha(art.getchannel('A').filter(ImageFilter.GaussianBlur(7)))
 return Image.alpha_composite(shadow,art)
class Studio:
 def __init__(self,width,aa=4):
  self.size=(width,width*16//9);self.ctx=c=gl.create_standalone_context(require=330)
  self.scene=c.simple_framebuffer(self.size,samples=aa);self.b=Stage(c)
  self.tex=c.texture(self.size,4);self.tex.repeat_x=self.tex.repeat_y=False
  self.resolve=c.framebuffer([self.tex]);self.out=c.simple_framebuffer(self.size)
  self.passes=[]
  for name in ['world.frag','finish.frag']:
   p=c.program(vertex_shader=Path('04_Animations/screen.vert').read_text(),fragment_shader=(HERE/name).read_text())
   self.passes.append((p,c.vertex_array(p,[])))
  a=cosmos(921);self.atlas=c.texture(a.shape[:2],4,a);self.atlas.build_mipmaps()
  def texture(im):
   tx=c.texture(im.size,len(im.getbands()),im.tobytes());tx.build_mipmaps();tx.repeat_y=False;return tx
  self.earth=texture(Image.open('03_Assets/Earth/blue.jpg').convert('RGB'))
  self.caps=[(a,z,texture(caption(line,'#'+cfg['accent']))) for a,z,line,_ in cfg['beats']]
  gold='ffda89';white='fff6df';aqua='77ffed'
  self.labels=[(5.64,10.4,texture(lettering([('სიჩქარე ეკვატორზე',540,255,45,aqua),('~1,670 km/h',540,346,87,white)]))),
   (30.14,32.6,texture(lettering([('საერთო მოძრაობა',540,250,49,aqua)]))),
   (32.6,35.54,texture(lettering([('აჩქარება ცენტრისკენ',540,225,39,'ffb881'),('≈ 0.034 m/s²',540,285,44,white)]))),
   (42.53,48.88,texture(lettering([('ბრუნვა და ფორმა',540,252,46,aqua),('მასა უცვლელია',540,330,37,white)]))),
   (49.52,54.47,texture(lettering([('რა მოხდებოდა, თუ…',540,248,42,gold)])))]
  self.gauges=[texture(lettering([('წონა',771,1069,36,'9deadd'),(s,771,1129,40,'ffe49c'),(v,771,1199,55,'ffffff')])) for s,v in [('ეკვატორი','99.5%'),('პოლუსი','100%')]]
  print(c.info['GL_RENDERER'],self.size,flush=True)
 def frame(self,t):
  import story
  c=self.ctx
  vals=dict(time=t,atlas=0,day=1,scene=2,caption=3,labels=4,gauge=5,cap=0.,label=0.,meter=0.,road=0.,planet=(0.,0.,.4,0.),tilt=(0.,0.),spin=0.,schematic=0.,stop=0.,mode=3,veil=0.,speed=0.,window=0.,shade=0.,origin=(.5,.5),glass=0.,streak=0.,lab=0.,match=0.)
  story.draw(self.b,t,vals)
  self.atlas.use(0);self.earth.use(1)
  def full(i):
   p,vao=self.passes[i]
   for k,v in vals.items():
    if k in p:p[k]=v
   vao.render(vertices=3)
  self.scene.use();self.scene.clear();c.disable(gl.DEPTH_TEST);full(0)
  c.enable(gl.DEPTH_TEST);self.b.p['location']=vals['mode'];self.b.flush(t)
  c.copy_framebuffer(self.resolve,self.scene);self.out.use();c.disable(gl.DEPTH_TEST);self.tex.use(2)
  for group,key,unit,duration in [(self.caps,'cap',3,.061),(self.labels,'label',4,.32)]:
   for a,z,im in group:
    if a<=t<z:im.use(unit);vals[key]=pulse(a,a+duration,z-duration,z,t);break
  self.gauges[int(t>=47.68)].use(5)
  vals['meter']=pulse(45.3,45.63,47.50,47.68,t)+pulse(47.68,47.86,48.72,49.05,t)
  full(1)
  return self.out.read(components=4)

