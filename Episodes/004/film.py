from finale import *
shots=[(0,opening),(4.4,lock),(7.89,listening),(12.59,window),(47.08,ask),(50.65,missing),(52.67,photo),(56.48,mapshot),(64.45,dawning),(67.26,listening),(71.61,second),(78.56,listen),(83.28,rush),(90.08,whisper)]
timers=[a for a,f in shots]
cues=tracks['cues']
high='ქალაქში აკრძალული ღამემდე ხმაური განათებები ქრებოდა ნიკას ფარანი ნიკა ხმა დედაჩემი ფარდა ფანჯრიდან დილით აღარ პარკი არავის მერხიც ცარიელი რუკა პარკის სახლები პირველი შუაღამისას ჩემი კაკუნი ალბერტ გამიღე ხელი ვინ იჩქარე დაგივიწყებენ'.split()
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
   c='ffce59' if word.strip('.,?!') in high else 'fffdf4'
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
 w=.25
 if abs(dt)>w:return
 a=sin(dt/w*pi/2)
 if ix in (1,3,5):
  # pass behind a near window frame, tram pillar, or lamppost
  x=270-769*a
  with tr(x,469,1,-7 if ix%2 else 3):
   box(-390,-690,774,1400,grad(-390,0,384,0,'331e3300','472334','3a203b','502e3b','331e3300'))
   box(-297,-690,594,1400,grad(-297,0,297,0,'54313e','332139','45283a'))
   box(253,-690,18,1400,'f6bd783a')
 elif ix in (6,7):
  # Turn a page through the light
  n=ease(-w,0,dt) if dt<0 else 1-ease(0,w,dt)
  box(0,0,540,960,grad(0,0,535,151,alpha('ffede0',n*.82),alpha('ffcc88',n*.94)))
def draw(t):
 canvas().clear(col('000000'))
 if t>=95.48:return
 ix=bisect_right(timers,t)-1
 shots[ix][1](t)
 cold=.49*pulse(6.54,8.1,37.6,38.3,t)+.45*ease(63.95,67.64,t)
 if t<7.89 or 38<t<67.26:dust(t,21,.43)
 finish(t,cold)
 for j in (ix,ix+1):
  if j<len(shots):cross(t,j)
 for k in [7.89,67.26]:
  if abs(t-k)<.7:box(0,0,540,960,alpha('0c0f23',hit(t,k,.229)))
 label(t)
