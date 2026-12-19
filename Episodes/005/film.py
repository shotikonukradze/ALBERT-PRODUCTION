from journal import *
shots=[(0,knocking),(1.91,choice),(7.27,reveal),(20.31,warning),(24.34,run),(30.92,listen2),(38.43,warning),(44.23,pursuit),(51.24,away),(62.94,vanished),(67.77,parkway),(73.32,returnline),(83.13,mydoor),(86.22,calling),(89.11,room),(93.25,bookshot),(107.33,inkmatch),(111.2,bookshot),(119.55,shock),(122.19,slammed)]
timers=[a for a,f in shots]
cues=tracks['cues']
high='კაკუნი მიშლიდა ნიკა დედა აღარ წამოდი უკან დედაჩემის ალბერტ სახლში დაბრუნდი უცნაურად სახელი არ ნაბიჯების ისიც არავინ ფანჯარასთან ფარანი პარკი ოჯახი სიმართლის გამომყევი სამჯერ სახლები გამქრალიყო ადამიანიც რვეული კარი გაქრა ზუსტად სამი წლის ხელით ბოლო ერთი გაჰყვე კარის'.split()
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
 w=.205
 if abs(dt)>w:return
 a=sin(dt/w*pi/2)
 if ix in (4,8,14):
  # pass behind a near window frame, tram pillar, or lamppost
  x=270-769*a
  with tr(x,469,1,-7 if ix%2 else 3):
   box(-390,-690,774,1400,grad(-390,0,384,0,'331e3300','472334','3a203b','502e3b','331e3300'))
   box(-297,-690,594,1400,grad(-297,0,297,0,'54313e','332139','45283a'))
   box(253,-690,18,1400,'f6bd783a')
 elif ix in (17,):
  # Turn a page through the light
  n=ease(-w,0,dt) if dt<0 else 1-ease(0,w,dt)
  box(0,0,540,960,grad(0,0,535,151,alpha('ffede0',n*.82),alpha('ffcc88',n*.94)))

def draw(t):
 canvas().clear(col('000000'))
 if t>=123.50:return
 ix=bisect_right(timers,t)-1
 shots[ix][1](t)
 finish(t,.45-.32*pulse(92.71,94.6,119.53,121.31,t))
 for j in [ix,ix+1]:
  if j<len(shots):cross(t,j)
 label(t)
