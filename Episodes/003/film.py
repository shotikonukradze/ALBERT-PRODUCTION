from evening import *
from bisect import bisect_right
shots=[(0,bed),(6.02,birds),(8.74,traffic),(10.62,coffee),(12.88,walk),(18.99,reading),(22.96,overhead),(27.43,reunion),(37.38,radio),(40.89,museum),(45.95,alone),(49.93,diary),(55.16,roof),(64.68,birds),(66.48,coffee),(68.13,traffic),(70.45,lambda t:reunion(t,True)),(75.39,smile),(77.91,together)]
timers=[a for a,f in shots]
cues=json.loads((EP/'timing.json').read_text('utf8'))['cues']
high='თითებს გაჩერდება გაიყინებიან ჩიტები მანქანები წვეთები მხოლოდ საოცარი დაგაგვიანდება წიგნი წამიც ქალაქის ცას არავინ მეგობართან აღმოჩენის გიპასუხებს ღიმილი მუსიკის დინამიკებიც ქალაქი მუზეუმს ყველაფერი ვერავის წარმოსახვით დღეები ერთი ბოლოს ქალაქს სამუდამოდ ერთხელ ფრენას ყავა ხმაურით მეგობარი წინადადებას დღის გაგეღიმება ძვირფასი დრო საყვარელ გაუძლებდი'.split()
@lru_cache(None)
def split(s,maxsz=29,maxw=460):
 words=s.split()
 for sz in range(maxsz,21,-1):
  f=font(sz);w=f.measureText
  if w(s)<=maxw:return sz,[s]
  if len(words)>1:
   a,b=min([(' '.join(words[:j]),' '.join(words[j:])) for j in range(1,len(words))],key=lambda l:max(map(w,l)))
   if w(a)<=maxw and w(b)<=maxw:return sz,[a,b]
 raise ValueError(s)
def label(t):
 for a,b,s in cues:
  if not a<=t<b:continue
  end=a>85.4;fade=ease(a,a+.072,t) if a else 1
  if not end:fade*=1-ease(b-.053,b,t)
  sz,rows=split(s,31 if end else 29,465)
  y=(218 if end else 788)-.5*(len(rows)-1)*(sz+8)+5*(1-fade)
  if end:
   box(0,0,540,440,vert(0,440,alpha('2c183e',.71*fade),alpha('4b2950',.32*fade),'66334c00'))
  for row in rows:
   f=font(sz);w=f.measureText;offset=266-w(row)/2
   for j in range(4,0,-1):letters(row,offset,y+2,sz,alpha('1d1025',fade*[.68,.19,.11,.062][j-1]),j*3,0)
   for word in row.split():
    c='ffce59' if word.strip('.,?!') in high else 'fffdf4'
    letters(word,offset,y,sz,alpha(c,fade),0,0)
    offset+=w(word+' ')
   y+=sz+8
  break
 if t>=86.26:
  a=ease(86.26,87.1,t)
  for j,ch in enumerate('ALBERT'):
   x=269+(j-2.5)*21
   letters(ch,x,365,22,alpha(plum,a*.64),3)
   letters(ch,x,364,22,alpha('fff0bc',a))
  line(166,356,190,356,alpha('ffe2a2',a),1.7);line(348,356,372,356,alpha('ffe2a2',a),1.7)
def cross(t,ix):
 if ix==0:return
 dt=t-timers[ix]
 w=.225
 if abs(dt)>w:return
 a=sin(dt/w*pi/2)
 if ix in (1,2,4,5,7,9,10,16):
  # pass behind a near window frame, tram pillar, or lamppost
  x=270-769*a
  with tr(x,469,1,-7 if ix%2 else 3):
   box(-390,-690,774,1400,grad(-390,0,384,0,'331e3300','472334','3a203b','502e3b','331e3300'))
   box(-297,-690,594,1400,grad(-297,0,297,0,'54313e','332139','45283a'))
   box(253,-690,18,1400,'f6bd783a')
 elif ix in (6,11,12,13,18):
  # Turn a page through the light
  n=ease(-w,0,dt) if dt<0 else 1-ease(0,w,dt)
  box(0,0,540,960,grad(0,0,535,151,alpha('ffede0',n*.82),alpha('ffcc88',n*.94)))
def draw(t):
 canvas().clear(col('644055'))
 ix=bisect_right(timers,t)-1
 shots[ix][1](t)
 cold=.55*pulse(3.48,5.77,12.7,16.4,t)+pulse(30.81,40.28,57.83,64.6,t)
 dust(t if t<4 or t>64.4 else 4.2,29,.54)
 finish(t,cold)
 for j in (ix,ix+1):
  if j<len(shots):cross(t,j)
 label(t)

