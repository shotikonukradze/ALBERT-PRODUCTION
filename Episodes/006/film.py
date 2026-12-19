from future import *
shots=[(0,startle),(2.21,visitor),(3.93,boy),(7.18,nika),(8.49,boy),(11.53,nika),(15.48,oldphoto),(21.79,nika),(24.87,attempts),(32.07,boy),(37.11,nika),(40.71,arrival),(44.88,hall),(50.82,point),(59.50,living),(64.83,tapping),(68.89,living),(72.23,absence),(74.36,living),(76.79,together3),(96.44,future)]
timers=[a for a,f in shots]
cues=tracks['cues']
high='ნიკა რვეული ისევ იპოვე ფოტო სამი წლის პირველად ყველაფერი მავიწყდებოდა მესამე დედაჩემი გაფრთხილება გაჩვენო შენობასთან ასობით საათი დროს არცერთი საათზე ნომერი ფანჯარა დედაჩემი ფოტოებს მინაზე არ ტირილი აღარ აკლდა უკან ერთად ყველა ერთდროულად მოძრაობა უცნობი მოიყვანე სიბნელეში სინათლეზე ნაცნობი მე დიდი'.split()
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
def typography(s):
 end=False;fade=1
 sz,rows=split(s,31 if end else 29,465)
 y=(218 if end else 788)-.5*(len(rows)-1)*(sz+8)+5*(1-fade)
 if end:
  box(0,0,540,440,vert(0,440,alpha('2c183e',.71*fade),alpha('4b2950',.32*fade),'66334c00'))
 for row in rows:
  f=font(sz);w=f.measureText;offset=266-w(row)/2
  for j in range(4,0,-1):letters(row,offset,y+2,sz,alpha('1d1025',fade*[.68,.19,.11,.062][j-1]),j*3,0)
  for word in row.split():
   c='ffce59' if word.strip('.,?!„“') in high else 'fffdf4'
   letters(word,offset,y,sz,alpha(c,fade),0,0)
   offset+=w(word+' ')
  y+=sz+8

def label(t):
 for a,b,s in cues:
  if not a<=t<b:continue
  f=(ease(a,a+.072,t) if a else 1)*(1-ease(b-.053,b,t))
  blit(P.plate(typography,0,690,540,182,P.res,s),0,690+5*(1-f),540,182,f)
  break
def cross(t,ix):
 if ix==0:return
 dt=t-timers[ix]
 w=.185
 if abs(dt)>w:return
 a=sin(dt/w*pi/2)
 if ix in (11,20):
  # pass behind a near window frame, tram pillar, or lamppost
  x=270-769*a
  with tr(x,469,1,-7 if ix%2 else 3):
   box(-390,-690,774,1400,grad(-390,0,384,0,'331e3300','472334','3a203b','502e3b','331e3300'))
   box(-297,-690,594,1400,grad(-297,0,297,0,'54313e','332139','45283a'))
   box(253,-690,18,1400,'f6bd783a')
 elif ix in (6,8,17):
  # Turn a page through the light
  n=ease(-w,0,dt) if dt<0 else 1-ease(0,w,dt)
  box(0,0,540,960,grad(0,0,535,151,alpha('ffede0',n*.82),alpha('ffcc88',n*.94)))


def draw(t):
 canvas().clear(col('000000'))
 if t>=108.8:return
 ix=bisect_right(timers,t)-1
 shots[ix][1](t)
 if 44.88<t<59.5 or 76.79<t<96.44:lit(t,.49)
 finish(t,.45-.32*pulse(58.65,59.88,76.72,77.66,t)-.29*ease(100,103,t))
 for j in [ix,ix+1]:
  if j<len(shots):cross(t,j)
 label(t)
