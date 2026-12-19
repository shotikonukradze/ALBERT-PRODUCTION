from morning import *
def café(t,pan,returning=False):
 # Arcade, brass transoms, ceramics, and an old radio under pendant lights.
 box(-550,-450,1800,1800,vert(0,870,'452e46','a55643','ce8659'))
 for j in range(17):
  for i in range(-3,8):box(i*126-53*(j%2),j*42,122,39,'ffba7d16',5)
 with tr(0,0):
  clip(42,68,520,546,86)
  with tr(62-pan*.38,43,.84):
   avenue(t,112+pan*.26)
  box(42,56,526,558,vert(50,510,'ffac8733','ffe6ac70'))
  for x in [55,296,535]:
   box(x,63,14,552,'5d3236');box(x,65,4,550,'efab74')
  box(43,214,542,14,'683332');box(43,225,548,4,'f2ad79')
  for x in [65,346]:poly('fff5d32f',(x+150,80),(x+204,80),(x-32,595),(x-111,599))
 box(38,67,522,554,'633239',84,9);box(35,66,530,560,'f0a86e',88,2)
 box(-192,587,1030,112,'603336')
 box(-214,587,1080,20,'e2864b')
 for j in range(-2,13):box(j*67,618,61,92,'9d5144',6)
 box(-430,691,1540,590,vert(695,265,'e5a76e','9b4b45'))
 for j in range(-6,10):line(292+(j-2)*98,694,284+185*(j-2),1001,'81463986',2)
 for j in range(6):line(-176,700+24*j+j*j*6,781,700+24*j+j*j*6,'522e364d',2)
 for x,y in [(12,178),(161,132),(472,166)]:
  line(x,-87,x,y,'532d38',4)
  dot(x,y+22,17,23,'fff5ba')
  poly(grad(x-47,y,x+47,y,'773748','be633b','f49945'),(x-55,y+27),(x-18,y-12),(x+18,y-12),(x+55,y+27))
  box(x-54,y+26,108,4,'ffc472',2)
  glow(x,y+38,80,97,'ffdf8298')
 pot(32,584,1.39,t);pot(550,583,1.51,t)
 glow(413,225,383,494,'fff5c173')
def table(x,y,s):
 with tr(x,y,s):
  dot(0,223,156,16,'672b364f')
  box(-12,0,24,217,'4a2833')
  dot(0,216,65,12,'42263b');dot(0,208,31,8,'6c3732')
  box(-170,0,340,22,'723630',11)
  dot(0,3,170,28,vert(-12,28,'ef9d54','ffc885'))
  dot(0,4,141,21,'99532f66',1.5)
def friend(t,x,y,s,alive=False,sit=0):
 u=(t-70.45) if alive else -.001
 v=max(0,u);speak=pulse(.12,.38,4.6,4.97,v);relax=ease(4.49,6.34,v)
 a=4.14+v
 actor(a,x,y,s,friend=True,look=-.76+.32*hit(v,2.67,.72),blink=bl(v,.48,2.79,5.54,8.84,12.4),ang=-6+4*sin(v*4.4)*speak+3*relax,lean=-2-2*sin(a*3)*speak,
       mouth=(1-relax)*(.38+(.29*cos(19*v)+.29*sin(14*v))*speak),mood='happy',sit=sit,
       arms=((-84+20*relax+12*speak*sin(v*6),-118+48*relax+21*speak*sin(v*3.8)),(52,-73)))
def reunion(t,again=False):
 u=t-70.45 if again else t-27.43
 # Return to the exact held pose and window. Match the friend's hand.
 a=ease(0,1.96,u)
 z=(.928+.28*ease(1.2,4.8,u)) if again else .94+.16*a+.186*ease(3.78,6.66,u)-.132*ease(8.16,9.84,u)
 cx=268 if again else 266+21*hit(u,7.22,1.25)
 with tr(270,477,z):
  with tr(-cx,-495):
   café(world(t,.94),cx-250)
   x=149 if again else -64+min(1,u/1.84)*213
   friend(t,398,685,1.21,again)
   if again:
    look=.79;eye=-.08+.25*sin(u*2.7);reach=.4+.25*sin(u*3);mood=sequence(u,(0,'surprised'),(1.47,'curious'),(3.34,'happy'))
    tilt=8*hit(u,1.73,.34)+5*hit(u,3.81,.36);m=0;walking=0
   else:
    look=.88-.33*ease(5.3,8.71,u);eye=.1-.78*ease(5.15,7.19,u)+.62*ease(8.2,9.82,u)
    reach=pulse(1.16,2.15,4.08,5.65,u)*(.93+.17*sin(u*6.44))
    mood=sequence(u,(0,'happy'),(2.03,'excited'),(3.55,'happy'),(4.53,'confused'),(5.9,'concerned'),(7.2,'thoughtful'),(9.47,'concerned'))
    tilt=-6*hit(u,2.63,.41)+9*hit(u,4.5,.72)+7*hit(u,7.33,1.06)
    m=pulse(1.72,1.91,3.38,3.84,u)*(.46+.37*sin(17*u));walking=1-ease(1.5,1.95,u)
   actor(t,x,700,1.265,look=look,up=eye,ang=tilt,mood=mood,walk=walking,phase=u*4.49,arms=(None,(54+31*reach,-67-70*reach)),blink=bl(u,.79,2.11,3.9,5.42,8.5,8.83),mouth=m,wet=.6*ease(5,7,u) if not again else 0)
   if not again:
    for i in range(3):
     h=pulse(1.76+i*.22,2.2+i*.22,3.4,4.3,u)
     if h>0:
      with tr(259+18*i,341-i*24,h,-28+21*i):box(-2,-9,4,18,alpha('fff5b1',h),2)
   table(529,619,.86);cup(475,617,.61)
   table(-61,645,.93);pot(40,647,.76,world(t,.84))
   if again:glow(278,367,391,553,'ffe1a326')
def radio(t):
 u=t-37.38
 with tr(271,484,1+.17*ease(0,2.12,u)):
  with tr(-271,-484):
   café(4.38,29*u)
   box(-83,601,737,382,vert(601,312,'d99554','7e4142'))
   for k1 in range(10):line(-80,609+39*k1,650,609+39*k1,'602f3477',2)
   actor(t,109,644,1.48,look=.9,up=-.62,ang=6+3*sin(3*u),arms=(None,(53,-55)),blink=bl(u,.87,2.65),mood=sequence(u,(0,'curious'),(1.53,'thoughtful'),(3.1,'concerned')))
   box(258,422,150,127,'462941',24,13);box(275,416,116,17,'814d36',8)
   dot(355,675,202,18,'42263370')
   box(166,451,347,217,'4b2935',28);box(163,443,345,214,grad(167,442,267,665,'e69351','b34d34','783537'),26)
   box(173,453,325,193,'f3ce86',18,3);box(183,463,304,173,'492738',14)
   dot(386,548,77,77,'c48552');dot(386,548,69,69,'392337')
   dot(386,548,51,51,'624045');dot(386,548,33,33,'301d2f')
   with tr(0,0):
    ovalclip(386,548,68,68)
    ribs(318,475,136,144,'e99f636a',4)
    for j in range(34):line(318+j*4,478,318+j*4,623,'ffe49747',.9)
   box(197,485,99,36,'f1cb85',6)
   for j in range(15):box(203+6*j,493,1,9+7*(j%3==0),'60363a')
   box(245,487,2.4,33,'b0392d')
   for x in [218,274]:
    dot(x,567,24,24,'ba7941');dot(x,566,19,19,'ffe0a2');line(x,566,x+7,554,'492738',3.5)
   press=hit(t,38.49,.154)+hit(t,39.68,.14)
   box(213,602+4*press,64,14-5*press,'db6a35',4)
   h=pulse(.36,1.08,2.48,3.34,u)
   wave(plum,29,(98,521),(92,593,108,669,144+77*h,627-17*h))
   with tr(144+77*h+5*press,627-17*h+5*press,1.64):mitten(0,0,1)
def museum(t):
 u=t-40.89
 with tr(270,435,1.21-.112*u):
  with tr(-252,-532):
   avenue(4.29,612+51*u)
   person(611-42*u,805,1.51,3.82,2)
   actor(t,238,824,1.09,ang=6,up=.37-.87*ease(1,4,u),look=.74-1.54*ease(1,3,u),mood='concerned',blink=bl(u,.51,2.99),wind=.26)
   person(49-130*u,940,2.7,2.22,0)
   lamp(987-119*u,1060,3.76)
   for i in range(2):swallow(271+95*i-22*u,211+66*i,.96,.14+i,-11)
   box(-330,-510,1370,1620,'4963884a')
def alone(t):
 u=t-45.95
 with tr(265,498,1.03+.06*u):
  with tr(-288,-510):
   café(4.33,-42+18*u)
   friend(t,448,715,1.12)
   actor(t,179,708,1.44,look=.78-.64*ease(1.84,3.66,u),mood=sequence(u,(0,'thoughtful'),(1.44,'curious'),(2.38,'concerned')),up=-.48+.63*hit(u,1.57,.73),ang=3+6*ease(1.9,3.58,u),blink=bl(u,.73,2.37,3.62),wet=.72,arms=(None,(81,-72)))
   table(290,626,1.24)
   for i in [0,1]:cup(213+145*i,626+i*11,1,0,'12847e' if i==0 else 'ab4831')
   box(-65,-15,781,1100,'39336339')
def diary(t):
 u=t-49.93
 box(-20,-20,592,1040,vert(0,990,'233049','94645e','542e3c'))
 for j in range(16):
  box(49*j-103,0,46,990,'ffb16b10')
  for l in range(4):wave('462c433e',1,(49*j-77+l*4,0),(49*j+l*3,220,49*j-136,763,49*j-77+l*4,990))
 glow(176,416,449,626,'ffb98c8c')
 with tr(257,455,1.03+.044*u,-13+u*3.1):
  box(-205,-131,417,304,'39163766',18)
  box(-213,-149,426,299,'2b4a54',14)
  box(-207,-142,414,281,'54a48b',12,3)
  box(-198,-132,396,267,grad(-198,0,198,0,'ffe7b8','d7ac80','fff0c0'),9)
  for j in range(13):line(-182,-100+j*18,182,-100+j*18,'bb7f5863',1)
  line(0,-132,0,131,'8657487d',3)
  for i in range(2):
   with tr(-147+78*i,-24,.424,-6+14*i):
    head(1,mood='happy',friend=i==1)
  wave('784c46',2,(-159,36),(-145,88,-111,48,-80,75),(-60,79,-42,27,-48,40))
  # Tally days, while the same watch stays still.
  for j in range(10):
   x=38+j%5*26;y=-74+(j//5)*74;p=ease(j*.33,.33*j+.31,u)
   if p>0:line(x,y,x-12*p,y+48*p,'54283b',4.5)
  a=min(9,int(u/.33));x=38+a%5*26;y=-74+(a//5)*74;p=ease(a*.33,.33*a+.31,u)
  with tr(x-p*12+120*ease(3.31,4.37,u),y+p*48+90*ease(3.31,4.37,u),1,-39):
   poly('fab076',(-8,27),(0,0),(9,27));box(-8,23,17,145,'da6234',1);box(-8,25,4,141,'ffbb51');dot(0,3,2,4,'38253c')
   with tr(0,76,3.8,0):mitten(0,0)
  with tr(-202,77,3):mitten(0,0)
 clock(413,255,1.28,3.73)
def roof(t):
 u=t-55.16;step=ease(0,1.94,u)
 q=world(t,.65)
 wide=1-ease(.2,3.2,u)
 close=ease(5.37,8.29,u)
 z=.86+.53*wide+1.19*close
 cx=259-144*wide-16*close;cy=507+188*wide+5*close
 with tr(264,492,z):
  with tr(-cx,-cy):
   sky(q,41*u,1)
   for j in range(3):
    skyline(104+25*j,-[4,12,25][j]*u,489+j*105,1.09+j*.17,j)
    box(-240,0,1010,1001,['ffe6b41b','ffb37e14','b486bb0b'][j])
   for i in range(3):swallow(93+216*i-19*u,278+47*i,.63+i*.38,.28+i*.158,-14)
   # A suspended flock just above the copper rooftops
   glow(385-4.9*u,261,336,403,'ffe09783')
   box(-151,675,1002,390,vert(676,181,'724658','39243f'))
   box(-141,667,935,25,'d19679')
   box(-142,661,911,8,'ffdaaf')
   for j in range(-2,11):
    line(j*112-43*u,698,j*112-43*u,961,'312339',2)
    box(j*112-43*u+8,716,94,5,'f9c4963f')
   if u<9.53:
    for j in range(7):
     box(-187+j*50,834-j*29,53,575,'563649')
     box(-192+j*50,830-j*29,58,9,'efaa7c',2)
   # Climb onto the lip, then look toward the horizon.
   x=-32+246*min(u/1.99,1)
   y=659+max(0,1-u/1.21)*82
   f=ease(62.08,63.94,t);p=hit(t,64.23,.144)
   actor(t,x,y,.91,walk=1-step,phase=u*6.65,look=.84-.48*close,up=.54-.82*hit(t,61.45,.82),ang=6*hit(t,61.45,.89),mood=sequence(t,(55,'serious'),(58.33,'thoughtful'),(60,'concerned'),(62.7,'serious'),(64.46,'happy')),blink=max(bl(t,56.91,59.88,64.38),pulse(61.19,61.47,61.91,62.23,t)),arms=(None,(55+42*f-6*p,-61-73*f-12*p)),snap=pulse(63.11,63.72,64.44,64.61,t),wind=1.32,wet=.91,shadow=False)
   snap(t-64.4,303,541,True)
def smile(t):
 u=t-75.39;z=2.56-.13*u
 sky(t-60,u*17,1)
 skyline(72,0,737,2.5)
 glow(393,298,384,444,'ffe897ac')
 actor(t,247,896,z,look=.53,up=-.14+.29*ease(.46,1.67,u),ang=4*sin(u*2),mood=sequence(u,(0,'thoughtful'),(.86,'happy')),blink=pulse(.41,.65,1.18,1.44,u),wet=1,wind=1.16)
 with tr(595-28*u,797,2,-18):head(t,friend=True)
def together(t):
 u=t-77.91;v=ease(0,10.49,u);a=world(t,.65)
 sky(a,71*u,1)
 skyline(197,60-5*u,587+126*v,1.55)
 skyline(94,72-9*u,688+120*v,1.66,1)
 glow(386,252,416,435,'ffdf8eb0')
 for j in range(6):
  swallow((j*142+u*66)%948-128,305+43*sin(j+u*.88)-u*11-j*8,.58+.15*(j%3),a+j*4,-9)
 with tr(268,571+112*v,1.49-.826*v):
  with tr(-266,-579):
   box(-270,686,1190,505,vert(650,441,'ce8862','853d47','48233b'))
   for j in range(-2,4):foliage(295*j-15*u,615,1.93,j+63,a)
   bench(265,731,1.29)
   read=1-ease(2.5,4.4,u)
   actor(t,181,733,1.07,look=.62,up=-.75*read+.46*(1-read),blink=bl(u,1.66,3.41,5.95,8.85),ang=6*ease(2.6,4.19,u),mood='happy',lean=3*ease(2.6,4.3,u),sit=1,shadow=False)
   actor(t+.17,353,733,1.062,look=-.71,up=-.62*read+.43*(1-read),blink=bl(u,.77,2.21,5.33,8.76),ang=-6,lean=-4*ease(2.27,4.14,u),mood='happy',sit=1,friend=True,shadow=False,mouth=.52*pulse(1.3,1.74,1.95,2.37,u))
   book(t,269,655+14*(1-read),1.42,((u*.62)%1) if u<2.45 else 0,sin(u*2))
   foliage(-192+23*v,808,2.06,184,a);foliage(677-31*v,815,2.25,185,a)
   glow(426,305,414,483,'ffda8055')
 for j in range(15):
  x=(43*j+u*29+sin(j+u)*32)%608-35;y=(u*48+j*147)%893
  with tr(x,y,1,60*u+15*j):dot(0,0,3.8,8,'ffd28ca4')

