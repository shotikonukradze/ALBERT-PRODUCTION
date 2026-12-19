import sys,time
from morning import *
from PIL import Image,ImageDraw
def sheet(times,draw,w=180,cols=5):
 start(w*2);st=time.time()
 im=Image.new('RGB',(w*cols,w*16//9*ceil(len(times)/cols)))
 for j,t in enumerate(times):
  canvas().clear(col('ffffff'))
  draw(t)
  f=Image.frombytes('RGBA',(w*2,w*32//9),pixels(),'raw','BGRA').resize((w,w*16//9),Image.Resampling.LANCZOS)
  ImageDraw.Draw(f).text((4,4),str(t),fill='white',stroke_width=2,stroke_fill='black')
  im.paste(f,(j%cols*w,j//cols*w*16//9))
 im.save(PRE/'sheet.jpg',quality=94);print('sec',time.time()-st)
if __name__=='__main__':
 def sample(t):
  for a,fn in [(6,bed),(8.7,birds),(10.65,traffic),(12.89,coffee),(18.99,walk),(22.95,reading),(27.57,overhead)]:
   if t<a:fn(t);break
  finish(t,.25)
 sheet([0,.85,1.9,3.24,3.92,5.4,6.12,8.55,9.47,11.62,13.45,14.61,16.1,17.58,18.48,19.4,22.34,23.17,25.3,27.14],sample)

