from PIL import Image,ImageDraw
from pathlib import Path
import sys
prefix=sys.argv[1];n=int(sys.argv[2]);w=int(sys.argv[3]);h=round(w*16/9)
files=sorted(Path('06_Previews').glob(prefix+'[0-9]*.png'))
out=Image.new('RGB',(n*w,(h+18)*((len(files)+n-1)//n)))
for i,p in enumerate(files):
 x=i%n*w;y=i//n*(h+18);out.paste(Image.open(p).resize((w,h)),(x,y));ImageDraw.Draw(out).text((x+4,y+h),p.stem)
out.save('06_Previews/'+prefix+'.jpg',quality=92)

