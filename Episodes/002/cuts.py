import subprocess as sp
from PIL import Image
from pathlib import Path
import numpy as np
d=Path('06_Previews/E02')
rows=sorted(d.glob('cut_*.mp4'),key=lambda p:float(p.stem[4:]))
out=Image.new('RGB',(9*126,len(rows)*224))
for i,p in enumerate(rows):
 a=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-xerror','-i',str(p),'-vf','scale=126:224','-pix_fmt','rgb24','-f','rawvideo','-']),np.uint8).reshape(-1,224,126,3)
 dd=np.mean(abs(np.diff(a.astype(float),axis=0)),axis=(1,2,3))
 print(p.stem,len(a),round(dd.max(),1),round(dd.argmax()/30+float(p.stem[4:]),2))
 for j,k in enumerate(np.linspace(2,len(a)-3,9).astype(int)):out.paste(Image.fromarray(a[k]),(j*126,i*224))
out.save(d/'cuts.jpg',quality=94)
