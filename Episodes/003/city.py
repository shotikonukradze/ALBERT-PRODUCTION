from cast import *
def world(t,delay=0):
 a=3.44+delay;b=64.34+delay
 return min(t,a)+max(0,t-b)
def cloud(x,y,s):
 with tr(x,y,s):cached(cumulus,-158,-60,316,86,0,0,1)
def cumulus(x,y,s):
 with tr(x,y,s):
  poly('fff6d681',(-155,5),(-143,-6,-100,-6,-91,-14),(-76,-31,-66,-24,-46,-30),(-30,-66,16,-60,35,-31),(53,-41,78,-29,83,-17),(110,-17,116,-3,151,6),(81,12,-102,13,-155,5))
  poly('fff9df8a',(-126,-4),(-103,2,6,-6,22,-17),(50,-6,97,-8,111,-4))
def sky(t,pan=0,dusk=0):
 box(-500,-600,1600,1800,vert(0,655,*(['4c638d','ce94a1','ffc78c','ffdb9a'] if dusk else ['62afc7','a8d8d7','ffe9b9','f4b289'])))
 with tr(-pan*.12,0):
  glow(385,249,305,322,'fff6bcca');dot(385,249,51,51,'fff9dc')
  for j in range(7):
   cloud(((j*393+t*3.2)%1090)-255,108+(j*91)%313,.48+.65*(j%3)/2)
  cached(hills,-260,275,1100,572)
def hills():
  for j in range(3):
   poly(['ba9aa04d','ac909d75','8d86977a'][j],(-300,395+36*j),(-80,301+50*j,5,599,280,410+j*60),(485,282+j*66,558,367+j*36,878,368+j*39),(910,850),(-300,850))
def skyline(seed,x,y,scale,layer=0):
 rng=random.Random(seed);pal=[['b69c9a','c4998d','b99d95','c5a29e'],['806f83','897888','a97e7c','956e7a'],['635573','71556b','66475a','6b5b70']][layer]
 with tr(x,y,scale):
  for i in range(-12,14):
   h=rng.randint(54,192);w=rng.randint(56,90);a=i*62
   c=rng.choice(pal)
   box(a,-h,w,h+300,c);box(a,-h,w*.21,h,'37233d2c')
   box(a,-h,w,3,'ffdfac98')
   if i%3:
    box(a+7,-h-13,18,13,c);line(a+11,-h-13,a+11,-h-34,c,1.5)
   else:poly(c,(a,-h),(a+w/2,-h-38),(a+w,-h))
   for j in range(0,h-12,20):
    for u in range(11,w-6,14):box(a+u,-h+9+j,6,9,'ffdc948c' if rng.random()<.27 else '37294e42',.5)
def swallow(x,y,s,t,ang=0):
 with tr(x,y,s,ang):
  a=sin(t*7.4)
  poly('473455',(-9,-2),(-14,-15,-15,-30*a,-37,-37*a),(-8,-32*a,4,-11,10,-3))
  poly('dc7a45',(13,-5),(27,-2),(14,1))
  poly('f6e2b8',(-19,-1),(-1,-4,4,-9,16,-3),(14,7,1,10,-19,-1))
  poly('372140',(-28,12),(-13,-1),(-32,-7),(-10,-5),(8,-4,6,-15,18,-4),(1,-3,-5,3,-16,5))
  dot(13,-6,1.1,1.1,'fff8cc')
  poly('3e294a',(-6,3),(-16,-8,-19,-32*a,-19,-54*a),(-5,-34*a,10,-32*a,6,1))
  wave('785371',1.9,(-17,-46*a),(-9,-32*a,0,-20*a,2,0))
  wave('a77870',1,(-16,-35*a),(-6,-22*a,-5,-17*a,-3,-13*a))
def flock(t,p=0):
 for i,(x,y,s,a) in enumerate([(246,390,2.3,.179),(410,240,1.23,.45),(92,333,.83,.32),(352,509,1.22,.07),(451,438,.6,.24),(156,210,.5,.36)]):
  d=t-4.09
  swallow(x+d*236*s-p,y-68*d*s,s,a+d,-8+i%3*7)
def foliage(x,y,s,seed,t=0):
 rng=random.Random(seed)
 with tr(x,y,s):
  wave('623937',8,(0,88),(-5,0,16,-68))
  wave('704139',4,(2,44),(-7,16,-33,6))
  for j in range(17):
   xx=rng.uniform(-64,64);yy=rng.uniform(-69,13)+abs(xx)*.42
   r=rng.uniform(16,31)
   dot(xx,yy,r,r*1.08,['395b54','4b7156','5f844f','81a454'][j//5])
   for q in range(3):
    dot(xx+rng.uniform(-r*.67,r*.4)+sin(t*2.6+j)*1.6,yy-r*.56+q*4,5.4,2.7,'ffdf8260')
def pot(x,y,s,t):
 with tr(x,y,s):
  for i in range(-4,5):
   with tr(0,-27,1,i*16+sin(3*t+i)*2):
    r=42+12*sin(5*i)
    wave('355953',2,(0,0),(i,-r))
    poly(['477961','6a9666','254f4b'][i%3],(0,-10),(-21,-28,i,-r-16),(19,-r,16,-25,0,-10))
    line(0,-11,i,-r-11,'fff3b958',1)
  poly(grad(-19,0,19,0,'a64532','e67641','ffa453'),(-19,-31),(19,-31),(14,-1),(-13,-1))
  box(-22,-31,44,6,'da683d',2);box(-16,-16,33,2,'ffe0a4')
def block(x,w,h,y,palette,shop=True):
 with tr(x,y):cached(facade,-12,-h-98,w+24,h+101,0,w,h,0,palette,shop)
def facade(x,w,h,y,palette,shop=True):
 c,d,accent,roof=[('ed9b69','ac5540','245866','a34432'),('f5cb87','be764f','386768','995034'),('91bbb1','417f7f','375067','48586a'),('d8846d','934a49','454568','833f3b')][palette%4]
 with tr(x,y):
  box(0,-h,w,h,grad(0,0,w,0,d,c,c))
  box(0,-h,12,h,'4b20332d')
  poly(vert(-h-62,64,roof,d),(-7,-h),(25,-h-54),(w-24,-h-54),(w+7,-h))
  for j in range(1,6):line(25-j*5,-h-54+j*9,w-25+j*5,-h-54+j*9,'55293754',2)
  box(w*.71,-h-86,21,64,d);box(w*.71-3,-h-88,27,6,roof)
  box(-5,-h,w+10,9,roof,2);box(-3,-h+7,w+6,5,'ffe6b5');box(0,-h+13,w,8,'42223745')
  for j in range(4):box(j*59+5,-h+26,26,7,'fff2bc27',1)
  floors=max(1,int((h-145)/100));step=(h-154)/floors
  for a in range(floors):
   yy=-h+32+a*step
   count=3 if w>=216 else 2
   for b in range(count):
    xx=w*(.5+b)/count
    box(xx-21,yy-3,42,65,'ffe0a2',8);box(xx-18,yy,36,58,vert(yy,58,'2b334a','538691'),7)
    line(xx,yy+1,xx,yy+57,'ffdd9e',2);line(xx-16,yy+16,xx+16,yy+16,'ffdd9e',2)
    for i in [-1,1]:
     ax=xx-6+i*28
     box(ax,yy+3,12,55,accent,2);ribs(ax,yy+6,12,50,'ffe5bf50',5)
    poly('fff4ca39',(xx-17,yy+21),(xx+15,yy+5),(xx+15,yy+13),(xx-17,yy+36))
    box(xx-25,yy+59,50,5,'ffce88',2)
    if (b+a)%3==0:
     for l in range(12):dot(xx+18*sin(4.65*l),yy+54-l%3*2,3.5,4,'47754c' if l%3 else 'f15a45')
     box(xx-17,yy+55,34,6,roof)
   if step>86:
    box(8,yy+70,w-16,7,d);box(8,yy+67,w-16,6,accent)
    for j in range(13,int(w-7),9):line(j,yy+67,j,yy+42,accent,1.85)
    box(7,yy+41,w-14,4,accent,1.1)
  box(0,-134,w,134,accent);box(5,-130,w-10,23,d)
  box(10,-98,w-20,92,vert(-94,91,'26273a','6f7772'))
  for j in range(15,int(w-12),44):box(j,-92,5,86,'f3b67d')
  for j in range(3):
   xx=w/4*(j+1)
   line(xx,-90,xx,-68,roof,1.6);dot(xx,-68,5,7,'ffe49f');glow(xx,-68,22,25,'ffb753ae')
  for j in range(12):
   xx=w*j/12
   col=['fff1ca',roof if shop else '38877b'][j%2]
   poly(col,(xx,-109),(xx+w/12,-109),(xx+w/12,-88),(xx+w/24,-77,xx,-88))
  box(0,-7,w,8,d)
def lamp(x,y,s):
 with tr(x,y,s):
  c='302942'
  box(-4,-220,8,220,c,4);box(-9,-42,18,42,c,5);box(-12,-8,24,8,c,2)
  wave(c,5,(0,-182),(3,-221,44,-213,41,-190))
  dot(41,-184,12,16,'ffe59c')
  poly(c,(21,-186),(41,-207),(62,-186));box(26,-185,29,3,'e9984b')
  glow(42,-176,47,46,'ffc96b68')
def car(x,y,s,col,sign=1,spin=0):
 with tr(x,y,sign*s,0,s):
  dot(0,-2,107,11,'3f243754')
  for w in [-64,62]:
   dot(w,-19,23,23,'29233a');dot(w,-19,14,14,'af9e8b');dot(w,-19,10,10,'544550')
   with tr(w,-19,1,spin%360):
    for j in range(5):
     line(0,0,*polar(j*tau/5,9),'f9ce9a',2)
  poly(vert(-100,85,col,col,'57353d'),(-101,-20),(-110,-73,-94,-58,-78,-73),(-59,-99,-54,-101,-5,-102),(22,-104,28,-99,57,-65),(84,-58,103,-58,104,-25),(89,-22),(84,-58,42,-57,36,-22),(-38,-22),(-42,-55,-87,-56,-89,-19))
  for j in [0,1]:
   with tr(-8+j*5,-69,1 if j else -1,0,1):
    poly(vert(-29,33,'354562','609093'),(0,2),(0,-27),(24,-28,27,-25,51,3))
    poly('fff0c332',(5,-22),(16,-25),(41,1),(29,0))
  line(-91,-61,72,-61,'fff3ca96',2)
  line(-34,-29,32,-29,'eaa962',1.8)
  box(-26,-56,12,3,'ffeabe',2);box(88,-48,15,11,'ffe594',5)
  box(93,-27,16,7,'c6bfab',3);box(-107,-53,10,14,'b53329',4)
  line(-2,-60,-2,-26,'5e343954',1.5)
def person(x,y,s,t,idx):
 # Local passersby share the crescent motif, with distinct silhouettes and coats.
 with tr(x,y,s):
  c=['b24c3b','407668','4a4f75','b8783e'][idx%4];d='402740'
  sh(0,0,.84)
  for i in [-1,1]:
   line(14*i,-51,i*30*sin(t*6)-3,-6-10*max(0,i*cos(t*6)),d,14)
   dot(i*30*sin(t*6)-1,-6-10*max(0,i*cos(t*6)),13,6,d)
  poly(c,(-34,-102),(33,-102),(43,-35),(0,-28,-45,-35))
  dot(0,-131,50,44,plum);dot(-4,-129,40,34,'ffd6a1')
  for i in [-1,1]:
   dot(i*15-7,-130,5,8,plum);dot(i*15-9,-133,1.54,1.54,'ffffff')
  wave(plum,2,(-12,-114),(-4,-109,4,-114))
  dot(0,-163,51,16,c);dot(0,-171,37,13,c);box(-54,-163,110,6,'f4bb72',3)
  box(-33,-96,68,10,'f2b465',5)
  line(-23,-82,-30+sin(t*6)*23,-58,c,15)
  box(-45+sin(t*6)*23,-56,31,29,'904b38',4)
def avenue(t,pan,wide=False):
 sky(t,pan)
 skyline(68,-pan*.22,487,.93)
 for j in range(-3,6):
  x=j*232-pan*.6-34
  if -590<x<935:block(x,234,365+42*(j%4),581,j%4,j%2)
 box(-480,580,1640,1180,vert(580,750,'dcb18d','e6ac7c','ad7360'))
 for j in range(3):line(-140,586+j*16,740,586+j*16,'83615a52',1)
 box(-460,628,1580,180,vert(628,180,'816577','897789','726174'))
 box(-460,630,1580,6,'f4ba86');box(-460,799,1580,9,'f4bd8b')
 for j in range(-6,11):box(j*124-(pan%124),702,66,6,'f5daa2bc',1)
 for j in range(-3,6):
  x=j*318-pan*.75+42
  if -114<x<655:foliage(x,481,1.43,j+15,t);lamp(x+86,612,1.16)
 for j in range(-3,5):
  x=j*195-pan*.81-(t-4)*32+90
  if -90<x<620:person(x,618,.78,t+j,j)
 for j in range(2):
  xx=((j*452+207-pan*.9+(t-4)*163+211)%904)-211
  car(xx,691,1.12,['bf493b','e1a336'][j],1,t*340)
 xx=((547-pan-(t-4)*204+202)%959)-202
 car(xx,781,1.57,'188883',-1,-t*330)
 for j in range(-9,11):
  x=j*104-(pan%104)
  line(x,811,x-448,1523,'61394057',1.4)
 for y in [844,891,948,1014,1103,1214,1356,1508]:line(-440,y,1110,y,'7b4c4959',1.5)
 glow(398,268,342,406,'ffe5ac75')

