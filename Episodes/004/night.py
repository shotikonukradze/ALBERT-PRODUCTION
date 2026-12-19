from town import *
from dial import midnight
tracks=json.loads((EP/'timing.json').read_text('utf8'))
def speech(t,a,b):
 if not a<t<b:return 0
 return max((pulse(l-.05,l+.03,r-.024,r+.049,t)*(.95 if p[:1] in 'aeiouაეიოუ' else .28) for l,r,p,_ in tracks['phones'] if l-.051<t<r+.05),default=0)
def opening(t):
 pan=-132+65*t
 with tr(270,480,1.01+.035*t):
  with tr(-270,-480):
   distant(t,2,pan)
   for j in range(5):swallow(520-t*106+j*38,186-14*j+24*sin(1.2*t+j),.51,t+j,-6)
   box(-10,624,580,461,vert(624,268,'dfa975','805066','532e47'))
   with tr(-pan,0):
    for j in range(5):
     x=-320+j*229
     block(x,226,[307,229,201,292,373][j],626,j)
     v=ease(.2+.51*j,1.85+.51*j,t)
     with tr():
      clip(x+12,550,202,70*v+.1)
      box(x+12,550,202,70,'543348')
      for a in range(9):box(x+13,611-8*a,200,7,grad(x,0,x+213,0,'594059','956161','66465c'))
    for j in range(8):line(-299,634+j**2*4,913,634+j**2*4,'4b285842',2)
    glow(422,389,309,251,'ff943768')
    person(447-43*t,670,.71,t,1);person(505-43*t,679,.49,t+.2,3)
    with tr(0,0,-1,0,1):person(-40-70*t,711,.95,t*1.18,2)
    actor(t,-48+111*t,735,.91,walk=1,phase=t*6,look=.93,up=-.65,blink=bl(t,1.5,3.3),mood='curious',ang=-4)
   glow(351,500,502,581,'fa8b342a')
   lamps(174-pan*2.6,900,2.49,ease(1,1.43,t))
   foliage(-40-pan*1.75,812,1.25,225,t)
def wall(night):
 box(-370,-210,1280,1200,vert(30,846,*(['101427','304064','41365a'] if night else ['652c42','df8961','fbbe78'])))
 for j in range(-6,16):
  x=53*j
  box(x,-100,5,776,'fed9b71a')
  for k1 in range(10):
   with tr(x+27,16+66*k1,1,45):box(-6,-6,12,12,'ffefb71a',2)
 box(-330,548,1270,175,'31243a')
 for i in range(-5,12):box(i*78,562,70,130,'4d364b',5,5)
 box(-320,542,1230,6,'9a6054')
 box(-320,724,1320,405,vert(721,248,'744253','301e36','1e1c35'))
 for i in range(-6,11):line(100+i*86,724,100+i*214,991,'35213b',4)
 for y in (744,803,905):line(-180,y,760,y,'402138',3)
 if night:box(-200,450,940,610,'050f3484')
def door(night):
 wall(night)
 for r,c in [(0,'151526'),(9,'8a5151'),(13,'492339'),(22,'bc794f'),(25,'1d192d'),(33,'512a37')]:
  box(270+r,105+r,354-2*r,630-r,c,113-r)
  box(270+r,333,354-2*r,400-r,c)
 for i in range(6):
  x=304+i*48
  box(x,297,46,402,grad(x,0,x+49,0,'773340','9b4640','6a3040'),3)
  for a in range(5):
   v=x+7+7*a
   wave('391c322d',1.22,(v,337),(v+18,492,v-18,516,v,695))
 for y,h in [(328,138),(534,144)]:
  for i in range(2):
   x=362+i*108
   box(x,y,95,h,'502333',8,7);box(x+4,y+5,88,h-10,'be6748',6,3)
 dot(447,228,87,87,'251930');dot(447,228,80,80,'b16d47')
 dot(447,228,77,77,vert(150,160,*(['112039','518a9d'] if night else ['ea9147','ffd77e'])))
 for j in range(6):
  with tr(447,228,1,30*j):line(-77,0,77,0,'482139',5)
 dot(447,228,35,35,'43233a');dot(447,228,31,31,'d0995c');letters('8',447,241,36,ink)
 for x in (300,322):box(x,395,18,37,'23192b',4)
 if night:box(-50,0,879,724,grad(260,121,588,658,'0d163761','1122429a','141735aa'))
 glow(446,216,242,194,'6297dc4c' if night else 'ffcb6e6b')
def latch(t):
 with tr(344,500):
  for x,y,w,h,r,c in [(-14,-39,35,107,11,'160e23'),(-17,-44,34,107,11,'83422a'),(-15,-42,30,102,9,'faca72'),(-13,-39,26,96,8,'874727')]:
   box(x,y,w,h,c,r)
  for y in [-32,48]:
   dot(0,y,3.7,3.7,'562622');line(-2,y-2,2,y+2,'ffcf76',1)
  dot(0,23,5,5,'241622');poly('241622',(-2,23),(-4,35),(4,35),(2,23))
  dot(3,3,23,23,'170e2090')
  dot(0,0,21,21,vert(-20,43,'fff1af','b0632c','6b2f20'))
  dot(0,0,16,16,'713426')
  dot(0,0,12,12,'f4aa4f')
  with tr(0,0,1,1.6*sum(hit(t,a,.05) for a in K)):
   wave('180e2377',17,(2,6),(35,8,52,18,83,6))
   wave('612625',16,(0,0),(33,2,52,12,83,0))
   wave('e89836',13,(0,0),(33,2,52,12,83,0))
   wave('ffda7d',5,(0,-3),(33,-1,52,9,83,-3))
   wave('ffefc2',1.6,(3,-4),(33,-2,52,7,78,-3))
   dot(84,-1,8,9,vert(-10,18,'fff9bc','e9a449','874023'))
   glow(40+33*sin(1.6*t),1,22,11,'fff8c258')
def hallway(t):
 night=t>7
 cached(door,-126,-26,825,1040,night)
 x=319-25*ease(5.71,5.87,t)
 box(x,404,60,12,vert(404,12,'ffe78e','af6937','59332c'),4)
 dot(x+38,408,8,8,brass)
 latch(t)
 if night:
  glow(454,748,262,61,'ffad5563');line(308,702,584,702,'ffdb8382',2)
  moths(t)
def lock(t):
 z=1.38-.22*ease(4.42,7.95,t)
 with tr(279-235*z,461-459*z,z):
  hallway(t)
  v=pulse(4.71,5.54,6.24,6.97,t)
  mom(t,229,720,1.69,1-2*ease(6.03,6.6,t),-.42+.91*ease(5.89,6.62,t),hand=(72+1*v-15*ease(5.71,5.87,t),-90-95*v))
  actor(t,92,735,1.15,look=.9,up=-.95,blink=bl(t,6.85),mood='thoughtful',ang=-8)
  glow(25,565,388,411,'ff893531')
def fabric(x,span,s,day):
 with tr(x,0,s,0,1):
  box(-52,-76,span+52,1130,'47233e')
  for i in range(12):
   a=span/11
   if a<=0:continue
   x=i*a
   poly(grad(x,0,x+a,0,*(['763446','da7050','f7aa67','aa4f48'] if day else ['1f1931','662c4c','85405b','42213c'])),(x-1,-90),(x+a,-90),(x+a*.55,371,x+a*1.24,677,x+a,1010),(x-1,1000),(x+a*.5,628,x-a*.6,442,x-1,-90))
  line(span-2,-52,span-2,999,'d18a5e',4)
def study():
 wall(True)
 box(331,116,334,482,'20182e',18)
 box(347,129,313,452,vert(129,456,'15204a','79b9c5'),6)
 dot(430,249,49,49,'e9fff2');glow(425,251,170,170,'c3f6ff7a')
 with tr():
  clip(347,129,313,452);skyline(4,393,566,.6,2)
 box(341,387,311,15,'302342');box(480,117,17,468,'302342')
 box(308,581,335,25,'593746',4);box(308,580,344,4,'cd8260')
 box(-90,507,226,230,'432139',8)
 for i in range(3):
  y=523+67*i;box(-66,y,190,58,'794151',6);dot(38,y+27,8,8,brass)
 pot(34,508,.72,0)
 box(141,352,90,110,'512639',3);box(147,358,78,98,'ffde9d')
 actor(0,185,449,.29,friend=True,shadow=False)
 box(-70,-42,780,1070,'09143745')
 poly(grad(462,357,71,771,'99d9fa44','478df900'),(346,131),(610,128),(297,748),(-216,771))
def listening(t):
 late=t>60
 a=ease(10.5,12.5,t) if not late else ease(67.6,71.8,t)
 seen=ease(9.77,10.13,t) if not late else 1
 z=(1.24+.38*a if late else 1.06+.26*a)
 x=204+129*a
 with tr(258-x*z,446-442*z+2*sin(t),z):
  cached(study,-88,-95,764,1081)
  midnight(169,243,.91,t)
  with tr():
   clip(250,-35,410,619);fabric(290,54+4*sin(1.6*t),1,False)
   fabric(622,90+6*sin(1.6*t),-1,False)
  glow(453,389,172,277,'a9f9ff3b')
  actor(t,x,727,1.5 if late else 1.4,look=.14+.79*seen,up=-.18-.48*seen,blink=bl(t,8.43,10.6,11.92,68.44,71.08),ang=6-14*seen+3*sin(2*t),mood='concentrated' if late else sequence(t,(0,'thoughtful'),(9.98,'surprised'),(11.4,'concerned')),walk=sin(pi*a)*.91,phase=a*3.84,arms=(None,(51+27*seen,-74-42*seen)),wind=.54)
  moths(t)
def window(t):
 morning=t>=37.6
 closed=ease(32.45,33.18,t)*(1-ease(38.27,41.64,t))
 zoom=1+1.01*ease(16.64,22.87,t)+1.6*ease(22.89,26.28,t)-2.61*ease(28.46,31.72,t)
 if morning:zoom=1+.47*ease(41.7,46.83,t)
 cy=480-72*ease(1.04,3.38,zoom)
 with tr(270-270*zoom,480-cy*zoom,zoom):
  if closed<.997:view(t,morning,False,morning,9*sin((t-10)*.46))
  if closed<.998:
   box(-3,0,547,900,'6bb4dc0e')
   poly('c8f9ff0e',(122,0),(238,0),(-30,785),(-97,529))
   box(-21,839,605,33,'49354a')
   box(-21,839,605,5,'c28266')
  span=(16+278*closed)*(1-ease(41.18,41.69,t))+2*sin(1.7*t)
  if t<41.7:
   fabric(-12,span,1,morning);fabric(552,span,-1,morning)
 if 30.02<t<37.6:
  a=ease(30.02,31.98,t);x=-202+341*a+59*pulse(32.3,33.13,33.35,34.34,t);g=pulse(31.89,32.55,33.29,34,t)
  with tr(0,246-257*a,1):
   mom(t,x,929,2.16,1,.1+.48*ease(33.08,34.36,t),ang=2,talk=speech(t,33.6,37.52),hand=(55+17*g,-89-39*g),walk=sin(pi*a))
 if t<18.15 or 29.39<t<37.6 or morning:
  show=1-ease(13.93,15.42,t) if t<18.15 else ease(29.39,31.9,t) if not morning else ease(40,42.1,t)
  s=1.66 if not morning else 1.41
  right=not morning and t>28
  x=733-310*show if right else -191+273*show
  actor(t,x,992 if not morning else 967,s,look=-.87 if right else .85,up=-.77,ang=-5+4*sin(t),blink=bl(t,34.72,36.3),mood='confused',back=1-ease(33.28,34,t) if right else 1,shadow=False)
 if 37<t<38.6:box(0,0,540,960,alpha('17132a',pulse(37,37.59,37.62,38.6,t)))
def second(t):
 a=ease(73.42,78.66,t)
 z=1+1.13*a
 with tr(270-z*(270+25*a),473-z*(473-20*a),z):view(t,False,True,False,7*cos(t*.88))

