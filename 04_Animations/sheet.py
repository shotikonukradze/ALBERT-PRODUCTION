from geometry import *
import sys
sys.path.insert(0,'03_Assets/Albert')
from rig import actor
from PIL import Image,ImageDraw,ImageFont
c=gl.create_standalone_context(require=330);b=Batch(c)
f=c.simple_framebuffer((510,600),samples=4);out=c.simple_framebuffer(f.size);c.enable(gl.DEPTH_TEST)
art=Image.new('RGB',(2220,2990),'#101727');pen=ImageDraw.Draw(art)
def label(x,y,text,size=32,col='#ffc978',anchor='mm'):
 pen.text((x,y),text,fill=col,anchor=anchor,font=ImageFont.truetype('03_Assets/fonts/georgian-bold.ttf',size))
label(54,80,'ALBERT    /    THE RING DETECTIVE',64,anchor='lm')
label(2162,82,'WONDERLOOP     •     ASTRA     /     01',32,'#54dfd3','rm')
for i,name in enumerate(['Front','Three quarter','Profile','Back','Neutral','Happy','Curious','Surprised','Worried','Talk  •  A','Talk  •  O','Blink','Walk  •  A','Walk  •  B','Run  •  A','Run  •  B']):
 f.use();f.clear(.091,.134,.206)
 yaw=[0,.61,1.54,pi][i] if i<4 else (.73 if i>=12 else .18)
 root=S(1.42*.5625/.85,1.42,1.42)@Y(yaw)
 actor(b,.15 if i%2==0 else .57,root,tilt=.14 if i==6 else 0,mood=name.lower() if 4<=i<=8 else 'happy',reach=.94 if i in (5,9) else 0,lift=.8 if i in (6,7) else .17,gait=0 if i<12 else (1 if i<14 else 1.48),speech=1 if i==9 else .32 if i==10 else 0,blink=int(i==11),glass=i in [1,5,6,7,8,9,10,11])
 b.flush(0);c.copy_framebuffer(out,f)
 frame=Image.frombytes('RGB',out.size,out.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 x=54+i%4*534;y=162+i//4*700
 art.paste(frame,(x,y));label(x+255,y+638,name,33,'#f8e9d7')
art.save('03_Assets/Albert/ALBERT_SHEET.png')

