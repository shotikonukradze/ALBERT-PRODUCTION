from memory3 import *
START=87.54
def dial(i):
 # inherited numeral face, newly chased bronze rim
 for r,c in [(76,'100f20'),(72,'875337'),(69,'f6c474'),(66,'5f3f33'),(62,'331f2c')]:dot(0,0,r,r,c)
 face=vert(-61,121,*[('ffe5a1','b48454'),('46747a','163048'),('774744','342441')][i])
 dot(0,0,60,60,face)
 ink1='492337' if not i else 'ffe3a0'
 for j in range(60):
  with tr(0,0,1,j*6):line(0,-56,0,-52 if j%5 else -48,ink1,1 if j%5 else 2.2)
 for j in range(1,13):
  a=j*tau/12;letters(str(j),39*sin(a),-39*cos(a)+4,11,ink1)
 for r in [27,29]:dot(0,0,r,r,'bb885755',1)
 for j in range(8):
  a=j*pi/4
  dot(67*sin(a),67*cos(a),1.41,1.41,'fff2ba')
 wave('fff9d67b',1.5,(-55,-32),(-18,-88,40,-62,56,-30))
def drive(t):
 u=max(0,t-START)
 j=floor(u*2)
 return j+ease(0,.16,u*2-j)
def hands(i,t,seed):
 p=drive(t)
 ink1='321e37' if i==0 else 'ffdb8b'
 with tr(0,0,1,seed*113+18+p*2.5):
  line(0,2,0,-24,ink1,5)
 with tr(0,0,1,seed*67+131+p*24):
  line(0,5,0,-45,ink1,2.71)
 with tr(0,0,1,seed*29-p*53):
  line(0,8,0,-52,'b23c32' if not i else '7cf6f4',1.54)
 dot(0,0,4,4,'f2a344')
def dialfull(i):
 cached(dial,-78,-78,156,156,i%3)
 hands(i%3,0,i)
def rack():
 box(-102,-134,787,1139,vert(-40,1057,'090f28','293958','16273d','20162d'))
 for j in range(17):
  y=-16+j*42
  box(-92,y-24,730,2,'8c6349')
  for i in range(16):
   x= -58+i*44
   with tr(x,y,.261):
    cached(dial,-78,-78,156,156,(i+j)%3)
 box(-83,-87,731,794,vert(12,700,'070d2ad6','0c1b3692','0a172bc9'))
 for x in [-49,104,436,589]:
  box(x-13,-142,26,856,grad(x-14,0,x+14,0,'141a31','665243','1d1d35'))
  for y in [12,173,352,519,668]:box(x-16,y,32,9,'806348')
 for j in range(6):
  for i in range(5):
   if i==2 and j in [2,3]:continue
   x=270+(i-2)*141;y=17+121*j
   with tr(x,y,.77):
    cached(dial,-78,-78,156,156,(i+j)%3)
 box(-151,675,841,355,vert(685,323,'2f435a','152334','0b1225'))
 for j in range(-4,6):
  line(270+j*77,679,270+j*194,1027,'a487624b',2)
 for j in range(12):box(-146,681+j**2*3,894,1.7,'efbd7545')
 for j in range(5):glow(32+111*j,732,68,135,'fdb9621b')
def crowd(t):
 cached(rack,-92,-117,747,1148)
 # Hands only on the moving layer. The dials share the cached engraving.
 for j in range(17):
  y=-16+j*42
  for i in range(1,15):
   x=-58+i*44
   a=(39*i+83*j+drive(t)*21)*pi/180
   line(x,y,x+10*sin(a),y+10*cos(a),'311a33ab',1.55)
   line(x,y,x+7*sin(a+2),y-7*cos(a+2),'311a33a8',1.9)
 for j in range(6):
  for i in range(5):
   if i==2 and j in [2,3]:continue
   with tr(270+(i-2)*141,17+121*j,.77):hands((i+j)%3,t,i+5*j+2)
def rushlight(t):
 u=t-START
 if u>=0:
  e=.3+.58*exp(-8*(u%.5))
  for j in [0,1]:
   glow(7+j*532,293,306,560,alpha('f5ad53',e*.44))
  glow(288,698,376,132,alpha('ffac62',e*.35))
def couch():
 wall(False)
 box(70,121,394,301,'733439',21)
 box(81,133,372,275,vert(114,296,'254e61','4d8692','82474b'),13)
 dot(343,220,44,44,'fff8c8')
 for y in range(5):wave('dfbc7594',2,(230,290+11*y),(315,287+11*y,347,297+11*y,392,293+11*y))
 poly('132c47',(80,197),(160,255),(311,307),(416,281),(454,279),(454,404),(80,404))
 for j in [-1,1]:
  x=264+230*j
  box(x-4,325,8,386,'5b2834')
  poly('f6b05b',(x-33,248),(x+29,248),(x+62,348),(x-57,348))
  glow(x,336,217,312,'ffca64b2')
 box(32,376,476,316,'4f2134',64)
 box(39,382,462,296,vert(379,319,'b65245','732c39','471f34'),53)
 for i in range(7):
  x=70+66*i
  for y in [427,502,568]:dot(x,y,4,4,'672436')
 box(41,610,462,102,'9d3c3f',34);box(44,619,458,48,'c15942',22)
 for x in [7,441]:box(x,498,83,214,'86303e',34)
def family():
 box(-167,-147,339,336,'36132774',6)
 box(-170,-158,340,337,'fff1ce',4)
 with tr():
  clip(-155,-143,310,286)
  box(-155,-144,310,289,vert(-144,284,'74bcc7','ffdda0','e19f62'))
  with tr(-230,-365,.78):skyline(12,275,528,.81)
  box(-159,68,325,85,'93a357')
  foliage(129,1,.96,47);bench(56,119,.6)
  mom(0,-64,117,.82,look=.22)
  box(-156,-145,312,293,'da874a35')
  for i in range(16):line(-163+22*i,-140,-169+22*i,146,'ffe7acc2',.43)
 # The hand-drawn double heart is still on the border
 for x in [-13,11]:wave('a62b33',2,(x,166),(x-22,147,x,148,x,156),(x,148,x+22,147,x,166))
def mother(t):
 # Seated variant shares Part 1's bun, pearl, scarf clasp, mittens and facial controls.
 cached(couch,-102,-71,734,1098)
 r=ease(69.61,71.09,t);s=ease(71.21,72.13,t)
 sad=ease(70.67,71.87,t)
 with tr(253,705,1.46):
  for j in [-1,1]:
   line(22*j,-45,j*30,-4,plum,21);dot(j*30,-2,16,8,plum)
  poly(grad(-69,0,70,0,'5b2649','994659','68304b'),(-40,-160),(39,-160),(58,-121,50,-90,78,-21),(23,-12,-35,-12,-70,-21),(-50,-87,-60,-133,-40,-160))
  wave('fbcb8a',9,(-41,-152),(-8,-132,39,-151));dot(2,-143,7,7,'fff0bd')
  with tr(-1+3*sin(t*1.7),-213+3*sin(t*2)+4*s,1,-3+6*r):
   shut=bl(t,59.79,62.3,64.19,66.83,69.41,71.62,75.68)
   head(t,.31+.24*sin(4.15*t),-.68+.4*ease(74,76,t),shut,sequence(t,(0,'thoughtful'),(69.82,'confused'),(70.96,'concerned')),wet=sad)
   dot(50,-53,26,22,'511d42');wave('b64d5c',5,(33,-62),(57,-51,58,-30));dot(58,29,6,8,'ffe59f')
   for i in range(2):
    d=ease(71.09+i*.4,72.46+i*.61,t) if t<74 else ease(74.37+i*.49,75.99+i*.47,t)
    if d>0:
     x=-14+44*i
     wave('b5f2ffab',2.8,(x,20),(x+3,21+9*d,x+2,20+d*29))
     dot(x+2,20+d*29,3,4,'c6ecf7');dot(x+1,19+d*29,1,1.4,'ffffff')
  for j in [-1,1]:
   xx=j*54+16;yy=-59-51*r+4*sin(t*2)
   wave('84304a',20,(j*37,-132),(j*72,-65,xx,yy))
  with tr(14,-65-42*r,.34,-9+8*r):
   for j in range(3):
    with tr(-4*j,-5*j,1,j*6+4*sin(t*3+j)):
     box(-158,-129,317,260,'debc95',3);box(-153,-124,306,250,'fbdda3',3)
   for j in [-1,1]:
    with tr(157*j,22,2.96):mitten(0,0)
 glow(433,411,223,339,'fa8a461c')
 dust(t,18,.55)
def glasslight(t):
 box(-21,-25,600,1040,vert(144,713,'79d5ed35','2267900c','1e587533'))
 for j in [0,1]:
  x=55+j*49+10*sin(t*.71)
  poly('efffff18',(x+120,-20),(x+153,-20),(x-58,957),(x-109,957))
def keydial(t,q,window=True):
 with tr(270,358):
  for r,c in [(132,'10132a'),(127,'986145'),(124,'d8a55d'),(119,'1e2039'),(113,'1a3e50')]:dot(0,0,r,r,c)
  if window and q>0:
   with tr():
    ovalclip(0,0,110,110)
    with tr(-196,-311,.72):
     mother(t);glasslight(t)
  with tr(-205*q,-85*q,1.51,-47*q):
   cached(dial,-78,-78,156,156,0)
   hands(0,t,8)
  for j in [-1,1]:line(33*j,128,33*j,151,brass,4)
  box(-61,143,122,65,'26192b',11)
  box(-56,147,112,57,grad(-60,150,57,204,'a86f3c','ffe4a1','b37344'),8)
  box(-51,152,102,47,'753936',6,2)
  letters('8',0,190,42,'402033')
def hall(t):
 a=ease(44.81,49.86,t)
 z=1+.25*a-.16*ease(49.09,51.75,t)
 with cam(270+33*sin((t-45)*.87),394+74*a,z):
  crowd(t);keydial(t,0)
  if t>46:
   b=ease(46.1,48.4,t)
   for j in [-1,1]:
    actor(t,270+133*j,989-208*b,1.24 if j==1 else 1.14,back=1,ang=j*6*sin(2*t),friend=j==1,walk=sin(pi*b),phase=9*b)
  haze(t)
 box(0,0,540,960,alpha('0c0d20',1-ease(44.88,45.51,t)))
def point(t):
 u=ease(52.09,54.78,t)
 q=ease(55.54,57.07,t)
 z=1.12+1.53*u-1.12*q+2.13*ease(57.28,59.68,t)
 cy=468+55*u-163*q
 with cam(270,cy,z):
  crowd(t);keydial(t,q)
  if t<55.4:
   g=ease(51.32,52.27,t)
   actor(t,142-198*u,749,1.18,look=.95,up=.86,ang=-3,back=1)
   actor(t,416+180*u,742,1.21,friend=True,look=-.92,up=.7,ang=-6,mood='serious',arms=((-56-27*g,-72-127*g),None))
  glow(270,536,104,81,alpha('ffc472',.46*sin(pi*u)))
  moths(t)
def living(t):
 z=1.15+.36*ease(59.48,64.81,t) if t<69 else 1.41+.38*ease(69,72.38,t) if t<74 else 1.83+.18*ease(74.32,76.91,t)
 with cam(268,467 if t<69 else 428,z):mother(t)
 glasslight(t)
 if t<61:
  f=1-ease(59.32,60.86,t)
  for i in [-1,1]:
   box(-12 if i==-1 else 552-84*f,0,84*f+.1,966,'30202d')
def tapping(t):
 k1=sum(hit(t,d,.061) for d in [65.87,66.14,66.49])
 b=ease(66.83,68.64,t)
 with cam(270,459,1.21+.16*b):
  crowd(t)
  box(245,234,276,424,'8d5b41',59)
  with tr():
   clip(253,247,258,395,56)
   with tr(207,130,.739):
    mother(t);glasslight(t)
   for u in [65.87,66.14,66.49]:
    v=t-u
    if 0<v<.53:dot(291,525,13+65*v,14+115*v,alpha('e1fffe',.75-1.4*v),2)
  actor(t,149,734,1.51,look=.96,up=.45-.7*b,blink=bl(t,66.72,67.94),mood=sequence(t,(0,'happy'),(67.01,'confused'),(68.03,'thoughtful')),ang=-3+9*b,arms=(None,(79+20*k1,-138+59*b)),wind=.67)
  if b<.96:
   with tr(149,734,1.51):
    wave(plum,17,(43,-90),(72,-71,79+20*k1,-138+59*b));mitten(79+20*k1,-138+59*b)
  glow(347,408,273,260,'ffe79e26')
def absence(t):
 a=ease(72.21,74.51,t)
 cached(desktop,-160,-75,877,1150)
 with tr(258-46*a,458,1.17+.36*a,-9+13*a):
  cached(family,-182,-166,376,379)
  for j in [-1,1]:
   with tr(j*161,101,1.78):
    wave('84304a',23,(0,0),(j*31,156,j*115,282));mitten(0,0)
  poly('fffbea2b',(-163,-150),(-57,-150),(118,178),(73,178))
 glow(358,394,160,250,'ffec9632')
def together3(t):
 q=ease(79.37,80.38,t)
 walk=pulse(83.82,84.24,87.54,87.95,t)
 u=ease(84,87.55,t)
 z=1.24+.29*q-.49*u+.27*ease(88.74,92.55,t)
 scare=ease(87.49,88.21,t)
 turn=ease(95.16,96.57,t)
 with cam(267+19*sin(t*.76),479,z):
  crowd(t);keydial(t,1-ease(83.82,85.13,t),t<85.13)
  rushlight(t)
  for i in [-1,1]:
   x=270+i*(122-29*q)
   y=716+43*u
   h=1.23+.14*u
   look=-i*.96+i*.74*u+i*.92*scare
   hand=(-i*(56+19*q-8*u),-62-38*q)
   talk=say(t,77.01,79.17) if i<0 else say(t,81.5,83.57)
   gesture=pulse(77.08,77.88,78.92,79.44,t)
   actor(t,x,y,h,friend=i>0,walk=walk,phase=8*u+i*1.3,look=look,up=.11+.71*scare,blink=bl(t,78.14+.4*i,80.72,83.36+i*.2,87.66,89.55+i*.25,92.81,95.31),mood=sequence(t,(0,'confused' if i<0 else 'thoughtful'),(80.82,'serious'),(87.58,'surprised'),(89,'concerned'),(93.61,'confused')),mouth=talk,ang=-i*5*sin(2.31*t)+5*scare,arms=(( -57-18*gesture,-65-54*gesture),hand) if i<0 else (hand,None),back=turn,wind=1+scare)
  if q>.98:
   with tr(270,716+43*u-101*(1.23+.14*u),1.21):mitten(0,0)
  haze(t,.64)

