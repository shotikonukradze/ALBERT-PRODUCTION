"""Standalone V1.1 direction pass. Import the unchanged E01 renderer, keep V1 files untouched."""
import sys,json,hashlib,subprocess as sp
from pathlib import Path
from math import sin,cos
sys.path.insert(0,'04_Animations')
import render, saturn, studio
from rig import actor
from geometry import T,S,Y,Z
from transitions import mix,track,pulse,ease
C=json.loads(Path('Episodes/001_v2.json').read_text('utf8'))
base=json.loads(Path('Episodes/001.json').read_text('utf8'))
master=Path('07_Final_Videos/FINAL_VIDEO.mp4')
v2=Path('07_Final_Videos/FINAL_VIDEO_V2.mp4')
def direct(batch,t,root,**p):
 # Target-driven eye lead. Preserve the registered lens position across the optical pass.
 if t<7.65:
  x,y,s,roll,turn=track(t,(0,.55,-.62,.83,-.08,-1.22),(2.6,.38,-.57,.82,-.04,-.82),
                         (4.6,-.12,-.46,.77,.09,.28),(6.1,-.33,-.5,.77,.17,.46))
  w=1-ease(5.7,7.65,t)
  start=T(x,y+.018*sin(2*t),0)@Z(roll)@Y(turn)@S(s)
  # Blend on the original camera path only after the gaze has turned.
  if w<1:
   x0,y0,s0,bank,yaw=track(t,(5.7,-.33,-.5,.77,.17,.53),(7.7,.23,-.46,.9,-.09,-.45))
   start=T(mix(x0+.05*sin(1.74*t),x,w),mix(y0+.071*sin(2.28*t),y+.018*sin(2*t),w),0)@Z(mix(bank+.048*sin(2*t),roll,w))@Y(mix(yaw*.73,turn,w))@saturn.X(.07*sin(t*1.9)*(1-w))@S(mix(s0,s,w))
  root=start
  p['gaze']=(mix(p['gaze'][0],-.88+1.58*ease(2.18,3.4,t),w),mix(p['gaze'][1],.88,w))
  for key,val in dict(yaw=-.12+.27*ease(2.38,3.93,t),tilt=.055,pitch=-.36,reach=.12+.44*ease(3.2,5.1,t),lift=.28+.27*ease(.6,2.1,t),gait=.035,wind=.81).items():p[key]=mix(p[key],val,w)
  if t<6.35:p['mood']='curious'
 if 36<t<55:
  w=pulse(36,37.4,53.5,55,t)
  eye,turn=track(t,(36,-.18,-.03),(37.2,-.88,-.23),(40.3,-.76,-.24),(42.25,.74,.13),(45.4,.8,.18),(48.6,.95,.24),(50.15,.71,.31),(51.39,-.87,-.27),(53.9,-.83,-.28))
  p['gaze']=(mix(p['gaze'][0],eye,w),mix(p['gaze'][1],.83,w))
  p['yaw']+=w*turn
  p['tilt']*=1-.73*w;p['pitch']-=.09*w
  p['reach']*=1-.5*w;p['wind']*=1-.35*w
  if 37.35<t<41.8 or 46<t<52.44:p['mood']='curious'
 if t>=55.9:
  # Settle into an over-the-shoulder wide shot. Preserve the entry pose.
  x,y,s,roll,turn=track(t,(55.9,.19,-.73,.41,-.64,3.32),(57.79,.34,-.66,.52,-.13,3.73),(60,.45,-.61,.55,-.05,3.91))
  w=ease(55.9,57.6,t)
  root=T(x+.05*sin(t*1.74)*(1-w),y+.071*sin(t*2.28)*(1-w),0)@Z(roll+.048*sin(2*t)*(1-w))@Y(turn-.18*sin(1.66*t)*(1-w))@S(s)
  for key,val in dict(yaw=.07,pitch=-.27,tilt=.04,gait=.04,reach=.09,lift=.28,wind=.6,wink=0).items():p[key]=mix(p[key],val,w)
 return actor(batch,t,root,**p)
def draw(b,t,conf):
 data=saturn.draw(b,t,conf)
 if t<6:
  x,y,r,ang,inc=track(t,(0,.035,.98,.725,-.31,.42),(1.72,.09,.90,.644,-.32,.415),(5.5,.085,.46,.244,-.25,.41))
  if t<5.5:
   data.update(planet=(x,y,r,1.),axis=(ang,inc))
  # Trace the actual outer A-ring gap edges in the planet projection, leaving its interior dark.
  opacity=pulse(.12,.67,2.92,4.46,t)
  if opacity>.001:
   for radius in [2.236,2.274]:
    last=None
    for j in range(45):
     a=-1.55+.22*ease(.2,2.81,t)+(j-22)*.0076
     dx,dy=radius*r*cos(a),radius*r*sin(a)*sin(inc)
     spot=((x+dx*cos(ang)-dy*sin(ang))*6/1.96,(y+dy*cos(ang)+dx*sin(ang))*6/1.96,0.)
     if last is not None:b.line(saturn.I,last,spot,.0095*opacity*sin(3.14159*(j-.5)/44)**.65,'27f5e6',3)
     last=spot
     if j==22:b.draw(T(*spot)@S(.017*opacity),'fff8cb','dot',3)
 if t>56.4:
  x,y,r,ang,inc=track(t,(56.4,-.23,.65,.695,-.41,.27),(58.45,-.03,.374,.211,-.305,.489),(60,-.045,.363,.204,-.285,.513))
  data.update(planet=(x,y,r,1.),axis=(ang,inc),flare=(.5,.5,0.))
 return data
class Cut:
 def __init__(self,width):
  self.engine=render.Engine(C,width,4,True)
  saturn.actor=direct
  self.engine.module=sys.modules[__name__]
  self.size=self.engine.size
 def frame(self,t):return self.engine.frame(t)
def write_scripts():
 studio.cues('001_v2')
 path=Path('02_Scripts')
 path.joinpath('NARRATION_KA_V2.txt').write_text('\n'.join(row[2].replace('\n',' ') for row in C['beats'])+'\n','utf8')
 path.joinpath('STORYBOARD_V2.md').write_text('# '+C['title']+'\n\n| Seconds | Georgian | Action |\n|---|---|---|\n'+'\n'.join(f'| {a}–{b} | {s.replace(chr(10)," ")} | {n} |' for a,b,s,n in C['beats'])+'\n','utf8')
def preview():
 from PIL import Image
 engine=Cut(360)
 for t in (.4,1.68,3.48,5.4,7.1,9.92,10.7,11.87,30.88,35,37.9,40.65,44.5,47.7,50.41,53.57,55.96,57.21,58.55,59.83):
  im=Image.frombytes('RGBA',engine.size,engine.frame(t)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
  im.save(f'06_Previews/vtwo{t:06.2f}.png')
 for name,start,end in [('hook',0,7.95),('exit',54.7,60),('pass',46.2,53.7)]:
  render.movie(engine,'06_Previews/v2_'+name+'.mp4',start,end,30,False)
if __name__=='__main__' and 'preview' in sys.argv:
 write_scripts();preview()


def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def packet_hashes(path,stream):
 raw=sp.check_output(['ffprobe','-v','error','-select_streams',stream,'-show_packets','-show_entries','packet=data_hash','-show_data_hash','sha256','-of','json',str(path)])
 return [item['data_hash'] for item in json.loads(raw)['packets']]
def assemble():
 receipt=json.loads(Path('13_Quality_Control/FINAL_VIDEO.json').read_text())
 if sha(master)!=receipt['sha256']:raise ValueError('Unexpected E01 master')
 write_scripts()
 def mid(c):return [row[:3] for row in c['beats'] if row[1]>12 and row[0]<29]
 if mid(C)!=mid(base):raise ValueError('A caption in the copy region changed. Recheck edit boundaries.')
 basehash=hashlib.sha256()
 for f in [Path(__file__),Path('03_Assets/Albert/rig.py'),Path('03_Assets/fonts/georgian-bold.ttf'),*sorted(Path('04_Animations').glob('*.*'))]:
  basehash.update(f.read_bytes())
 folder=Path('09_Cache/saturn-v2');folder.mkdir(exist_ok=True)
 clip=folder/'copy12-29.mp4'
 def ff(*args):
  sp.run(['ffmpeg','-hide_banner','-v','error','-y',*map(str,args)],check=True)
 orig=packet_hashes(master,'v:0')
 if not clip.exists() or packet_hashes(clip,'v:0')!=orig[720:1740]:
  ff('-ss','12','-i',master,'-map','0:v:0','-frames:v',1020,'-c:v','copy',clip)
 assert packet_hashes(clip,'v:0')==orig[720:1740]
 files=[];engine=None
 for a,z in [(0,5),(5,10),(10,12),(12,29),(29,35),(35,40),(40,45),(45,50),(50,55),(55,60)]:
  h=basehash.copy()
  h.update(json.dumps(dict(C,beats=[row[:3] for row in C['beats'] if row[1]>a and row[0]<z])).encode())
  path=clip if a==12 else folder/f'{a:02}-{z:02}-{h.hexdigest()[:12]}.mp4'
  if not path.exists():
   if engine is None:engine=Cut(1080)
   tmp=folder/'working.mp4'
   render.movie(engine,tmp,a,z,60,True)
   assert len(packet_hashes(tmp,'v:0'))==(z-a)*60
   tmp.replace(path)
  print('Ready',path.name,flush=True)
  files.append("file '"+path.name+"'")
 listing=folder/'edit.txt';listing.write_text('\n'.join(files))
 tmp=folder/'output.mp4'
 ff('-f','concat','-safe','0','-i',listing,'-i',master,'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',tmp)
 final=packet_hashes(tmp,'v:0')
 assert len(final)==3600 and final[720:1740]==orig[720:1740]
 assert packet_hashes(master,'a:0')==packet_hashes(tmp,'a:0')
 assert sha(master)==receipt['sha256']
 tmp.replace(v2)
 print('Verified 1,020 copied video packets and the complete original audio stream')
if __name__=='__main__' and 'master' in sys.argv:assemble()
