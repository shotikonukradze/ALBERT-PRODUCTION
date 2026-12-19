"""The third attempt. Shared illustrated cast, interiors and props from Parts 1 and 2."""
import sys
sys.path.insert(1,'Episodes/005')
from journal import *
import stage
EP=Path('Episodes/006');TMP=Path('09_Cache/e06');PRE=Path('06_Previews/E06')
stage.tracks=night.tracks=tracks=json.loads((EP/'timing.json').read_text('utf8'))
def lit(t,m=.5):
 glow(43+14*sin(t),491,288,414,alpha('82dbff',m*.32))
 glow(514,395,220,325,alpha('ffad58',m*.38))
 moths(t,m)
def bookclose(t):
 closed=ease(4.63,5.05,t)
 with tr(257,681+40*closed,1,-6+14*closed):
  with tr(-6,0,.76):
   with tr(127,0):cached(binding,-147,-197,295,420)
   with tr(-122+242*closed,-68*sin(pi*closed),1-2*closed,0,1):
    cached(binding,-147,-197,295,420)
   box(0,-179,8,348,'411f36',3)
   for i in [-1,1]:
    with tr(113+117*i-113*(1-closed)+i*110*(1-closed),-57,2.07):
     line(0,0,35*i,128,plum,21);mitten(0,0)
def startle(t):
 a=ease(.08,.89,t)
 if t<.58:
  with cam(270+16*a,480,1+.19*a):slammed(123.48333+t)
 else:
  with cam(251,446,1.08+.12*sin(t*1.74)):
   cached(study,-88,-95,764,1081)
   actor(t,263,803,2.01,look=.4-1.32*ease(.43,.83,t),up=-.31+.48*a,blink=bl(t,.74,1.97),ang=7-16*a,mood=sequence(t,(0,'confused'),(.81,'surprised'),(1.43,'concerned')),back=ease(1.13,2.26,t),wind=1.74)
   bookclose(t);lit(t)
 if .32<t<.84:box(0,0,540,960,alpha('18132e',hit(t,.58,.094)))
def visitor(t):
 a=ease(2.18,3.97,t)
 with cam(317,465,1.15+.28*a):
  interior(t+120)
  actor(t,365-47*a,719,1.36,friend=True,walk=.65*sin(pi*a),phase=3.2*a,look=-.85,up=-.26,ang=-4+7*a,blink=bl(t,3.11),mood='thoughtful')
  actor(t,92,919,1.99,back=1,wind=.8)
  lit(t)
def boy(t):
 q=t>30
 z=1.12+.24*ease(4,6.91,t) if t<7 else 1.51+.12*ease(8.49,11.63,t) if not q else 1.24+.22*ease(32.17,36.9,t)
 with cam(259,457,z):
  cached(study,-88,-95,764,1081)
  midnight(169,243,.91,t)
  if q:
   actor(t,467,768,1.64,friend=True,back=1)
  x=202 if q else 260
  look=.92-1.63*pulse(33.71,34.54,35.82,36.27,t) if q else -.94+.81*pulse(4.32,4.65,5.08,5.39,t)+.87*pulse(9.28,9.79,10.38,10.79,t)
  act=pulse(32.34,33.19,35.98,36.77,t)
  actor(t,x,778,1.75,look=look,up=.18-.85*pulse(4.1,4.56,5.14,5.49,t)-.9*pulse(33.8,34.54,35.6,36.27,t),blink=bl(t,4.75,5.75,8.75,10.16,32.98,34.42,36.69),mood=sequence(t,(0,'concerned'),(5.2,'thoughtful'),(8.4,'surprised'),(9.38,'confused'),(32.28,'concerned')),ang=4*sin(t*2.01)-7*act,arms=(None,(54+24*act,-65-53*act)),mouth=say(t,32.24,36.82),wet=.52*act)
  if t<7:bookclose(t)
  if q:
   with tr(100,611+18*cos(2*t),.51,-15+8*act):
    cached(binding,-147,-197,295,420)
    with tr(-109,35,2.84):mitten(0,0)
  lit(t)
def original():
 box(-186,-186,369,402,'351c3090',4);box(-192,-195,376,407,'ffebbc',4)
 with tr():
  clip(-175,-175,342,322)
  with tr(-263,-474,1.03):
   cached(study,-88,-95,764,1081)
   actor(1.1,166,625,1.05,ang=5,look=.05,mood='happy')
   actor(.12,334,622,1.08,friend=True,ang=-6,mood='happy')
  box(-175,-175,342,322,vert(-178,332,'c669334a','ffd58644'))
  for i in range(15):line(-175+i*25,-173,-185+i*25,145,'fae6bd29',.86)
 box(-175,-175,342,322,'6f3b34',2,2)
 writing('2023',93,188,26,'82462e')
def nika(t):
 take=pulse(13.55,15.38,25.46,25.7,t)
 lower=pulse(12.92,13.5,14.05,14.77,t)
 explain=pulse(22,22.76,23.98,24.73,t)+pulse(38.61,39.52,40.21,40.98,t)
 angle=-6+3*sin(t*2.3)+8*lower
 z=1.59-.31*take+.07*sin(1.31*t)
 with cam(303-31*take,468,z):
  interior(t+120)
  actor(t,333,762,1.61,look=-.86+.62*lower+1.75*pulse(39.11,39.49,40.22,41,t),up=.05-.85*lower-.47*take,ang=angle,friend=True,blink=bl(t,7.26,12.48,14.4,22.33,23.97,37.87,40.11),mood=sequence(t,(0,'curious'),(11.49,'thoughtful'),(14.51,'serious'),(37,'confused'),(38.83,'serious')),mouth=say(t,7.45,8.19)+say(t,37.31,40.27),arms=((-52+17*lower-25*take,-64-58*take),(51+30*explain,-66-54*explain)))
  if take>0:
   with tr(262-87*take,662-150*take,.32*take,-23+17*take):
    cached(original,-207,-209,415,437)
    with tr(130,151,3.43):mitten(0,0)
  if t>36 or t<11:actor(t,30,919,1.97,back=1,wind=.71)
  lit(t,.76)
def oldphoto(t):
 a=ease(15.41,17.17,t);b=ease(18.39,21.69,t)
 cached(desktop,-160,-75,877,1150)
 with tr(268-132*b,423+32*a-236*b,.94+.24*a+.85*b,-12+16*a-9*b):
  cached(original,-207,-209,415,437)
  for j in [-1,1]:
   with tr(173*j,85,1.97):
    line(0,0,67*j,232,plum,22);mitten(0,0)
  poly('fffbed2b',(-184,-192),(-121,-192),(119,205),(17,205))
  with tr(94,176,ease(19.61,20.37,t)):dot(0,0,55,25,'ab392d',2)
 glow(251,502,329,285,alpha('ffcc88',.18+.07*sin(t)))
 dust(t)
def loopdoor():
 with tr(-177,-21):
  interior(123.48)
  for i in [-1,1]:
   x=447+i*188
   lamps(x,726,.82,.58,-i)
def attempts(t):
 f=t-24.87
 z=1.03+.20*sin(2.05*f)
 cached(desktop,-160,-75,877,1150)
 with cam(270,476,max(1.01,z)):
  cached(loopdoor,-130,-63,885,1168)
  with tr():
   clip(119,191,298,498,36)
   box(115,177,315,540,vert(180,499,'0d1531','256383','f7ca8c'))
   for i in range(3):
    u=(f*.56+i/3)%1
    with tr(270,461,.10+u*u*1.14):
     box(-143,-203,286,418,alpha('88d9e4',.41*(1-u)),45,9)
     dot(0,-105,42,42,alpha('ffe8a6',1-u),4)
   glow(265,478,230,348,'8ecfe788')
  for i in range(3):
   u=max(0,min(1,(f-i*1.84)/2.01))
   if 0<u<1:
    actor(t,252+21*sin(u*pi),755-181*u,1.39-.78*u,back=1,walk=.81,phase=10*u,wind=1.46)
    glow(265,470,251,373,alpha('d4fcff',ease(.66,1,u)*.88))
  if f>5.69:actor(t,270,610,.77,back=1,ang=5*sin(t*2))
  for i in range(3):
   a=ease(25.41+2.55*i,25.88+2.55*i,t)
   with tr(211+59*i,677,1,14):
    box(-5,-46,10,48,'271936',4);box(-5,-46,10,48,alpha(milk,a),4)
    glow(0,-23,39,56,alpha('ffc558',a*.61))
  moths(t)
def tower():
 box(55,191,430,535,vert(192,517,'385176','18182e'))
 for j in [-1,1]:
  x=270+j*192
  box(x-63,187,126,477,grad(x-66,0,x+66,0,'12132a','46577a','22223b'))
  poly('171832',(x-73,191),(x,36),(x+73,191))
  box(x-66,183,132,8,'926646')
  for k1 in range(3):glass(x-20,223+97*k1,40,70,'172947')
 poly('172141',(101,248),(270,91),(437,248))
 for j in [-1,1]:line(270,104,270+j*162,247,brass,5)
 box(116,245,309,13,'89604d')
 clock(270,197,.78,2)
 for i in range(14):box(134+i*21,270,8,121,'5d7091',4)
 for r,c in [(0,'8c6048'),(7,'25223a'),(21,'a86a49'),(26,'101223')]:
  box(159+r,327+r,222-2*r,356-r,c,102-r)
  box(159+r,488,222-2*r,196,c)
 for j in range(6):box(143-15*j,638+12*j,254+30*j,13,'54475b' if j%2 else '392d46')
 for i in [-1,1]:lamps(270+197*i,692,1.38,.77,-i)
def arrival(t):
 u=ease(40.64,44.92,t)
 distant(t,0)
 box(-5,579,555,427,vert(581,452,'584b65','13132c'))
 for i in range(20):
  y=604+i*i
  line(0,y,540,y,'a390a833',1+i*.13)
 with tr(270,638,.69+.53*u):
  with tr(-270,-638):cached(tower,-39,6,640,760)
 for j in [-1,1]:
  with tr(270+j*(241+246*u),742,1.46+.5*u):
   block(-116,230,370,0,1,False)
   box(-135,-467,270,499,'121932cb')
 for i in [-1,1]:
  actor(t,270+i*(98-42*u),886-207*u,1.2-.57*u,friend=i==1,walk=.91,phase=15*u+i*.96,back=1,wind=1.51)
 haze(t)
 box(0,0,540,960,alpha('0c0d20',ease(44.28,44.93,t)))

