"""Exercise all channels alone, in blends, and in a combination, with the production renderer."""
import sys,json
sys.path[:0]=['04_Animations','03_Assets/Albert']
from acting import *
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
c=gl.create_standalone_context(require=330);b=Batch(c)
f=c.simple_framebuffer((394,480),samples=4);out=c.simple_framebuffer(f.size);c.enable(gl.DEPTH_TEST)
def shot(i,name,w,phase):
 f.use();f.clear(.063,.112,.19)
 root=S(1.39*.5625*480/394,1.39,1.39)@Y(.35 if name in ('camera','to_camera') else .08)
 params={'yaw':-.6,'dx':.6} if name in ('camera','to_camera') else {}
 if name=='camera':params={'dx':1.0}
 st={name:w}
 if name=='to_camera':st={'to_camera':w,'concentrated':1}
 if name=='rest':st.update({'surprised':1})
 if name=='neutral':st.update({'happy':1-w})
 palm=perform(b,.15+phase*.7,root,st,phase=phase,**params)
 if name in ('inspect','throw','catch','track'):b.draw(T(*(palm+[0,.33 if name!='throw' else .65,0]))@S(.135,.135,.022),'ffb535','orb',1)
 b.flush(0);c.copy_framebuffer(out,f)
 return Image.frombytes('RGB',out.size,out.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
art=Image.new('RGB',(2100,5510),'#0c1524');pen=ImageDraw.Draw(art)
font=lambda n:ImageFont.truetype('03_Assets/fonts/georgian-bold.ttf',n)
pen.text((35,20),'WONDERLOOP     /     ALBERT     02      •      PERFORMANCE LIBRARY',font=font(36),fill='#ffc351')
records=[]
for i,name in enumerate(names):
 phase=.5 if name in ('blink','aperture','nod','react') else .28 if name in ('shake','recover') else .6
 a,mid,z=[shot(i,name,w,phase) for w in [0,.5,1]]
 assert len(set(x.tobytes() for x in (a,mid,z)))==3,name
 for phase2 in (.12,.85):shot(i,name,1,phase2)
 x=15+414*(i%5);y=92+540*(i//5)
 art.paste(z,(x,y));pen.text((x+12,y+487),f'{i+1:02}   '+name.replace('_',' '),fill='#fcead3',font=font(24))
 records.append(dict(id=i+1,channel=['emotion','eyes','speech','head','gesture'][next(k for k,g in enumerate(groups) if name in g)],name=name))
assert len(set(names))==50
Path('03_Assets/Albert/acting_manifest.json').write_text(json.dumps(records,indent=1)+'\n')
art.save('03_Assets/Albert/ACTING_V2.png')
art.resize((790,2073)).save('06_Previews/E02/poses.jpg',quality=92)
print('50 controls x 5 renders OK')

