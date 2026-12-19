"""Continuation of the illustrated ALBERT stage. Working units are 540 x 960."""
import sys
sys.path.insert(1,'Episodes/004')
from finale import *
import night
EP=Path('Episodes/005');TMP=Path('09_Cache/e05');PRE=Path('06_Previews/E05')
tracks=json.loads((EP/'timing.json').read_text('utf8'))
night.tracks=tracks
def say(t,a,b):
 if not a<=t<=b:return 0
 return max([0]+[pulse(l-.046,l+.019,r-.016,r+.048,t)*(.85 if p in ['ɑ','a','i','ɛ','ɔ','u','e','o'] else .06 if p in ['m','p','b'] else .32) for l,r,p,_ in tracks['phones'] if l-.05<t<r+.05])
def cam(x=270,y=480,z=1,roll=0):
 return tr(270-z*x,480-z*y,z,roll)
def fear(t,a,b):return sequence(t,(0,'thoughtful'),(a,'surprised'),(b,'confused'))
def haze(t,amt=1):
 for j in range(4):
  glow((t*31+267*j)%1080-270,594+59*j+11*sin(t+j),294,53,alpha('81bfdc',.13*amt))
 moths(t,.8*amt)
def threshold():
 wall(True)
 box(265,103,368,632,'271731',121);box(265,371,368,365,'271731')
 box(277,115,344,605,'c08256',112);box(277,385,344,335,'c08256')
 box(285,126,328,589,'100e22',105);box(285,375,328,340,'100e22')
 with tr():
  clip(299,136,300,575,93)
  box(291,120,315,619,vert(160,567,'101435','436491','78abc1','465976','232139'))
  dot(386,268,43,43,'f6ffde');glow(381,266,130,130,'bdfffd68')
  skyline(17,458,563,.72,2)
  box(295,382,319,204,'1a274969')
  lamps(534,639,1.37,.87,-1)
 box(299,634,300,76,vert(634,76,'424d70','617291'))
 box(285,710,330,16,'996954',4)
def interior(t,q=0,k=0,friend=False):
 cached(threshold,-351,-61,1130,1150)
 if q>0:
  poly(grad(384,695,152,923,alpha('83cfeb',.47*q),'73b2e000'),(300,709),(300+273*q,709),(431,956),(-256,956))
  glow(383,517,261,347,alpha('a9edff',.27*q))
 if friend:
  actor(t,434,694,1.29,friend=True,look=-.95,up=-.08,blink=bl(t,9.74,12.35,14.8,16.51),mood=sequence(t,(0,'serious'),(10,'thoughtful'),(14.9,'concerned')),ang=-4+3*sin(1.9*t),wind=1.6)
 d=1-.91*q
 with tr(593*(1-d)+k,0,d,0,1):
  with tr():
   clip(294,132,304,580,89)
   cached(door,-126,-26,825,1040,True)
  with tr():
   clip(294,402,304,310);cached(door,-126,-26,825,1040,True)
  x=294+23*ease(5.96,6.26,t)
  box(x,404,60,12,vert(404,12,'ffe78e','af6937','59332c'),4)
  dot(x+38,408,8,8,brass)
  with tr(344,500,1,12*pulse(7.23,7.65,7.84,8.4,t)):
   with tr(-344,-500):latch(t+95.4667)
 box(289+274*q,264,7+q*6,449,'1b152a',3)
 glow(450,717,223,48,alpha('fed396',.25*(1-q)))
 moths(t,.6)
def knocking(t):
 v=ease(.46,2.14,t)
 k=sum(hit(t,f+.02,.048) for f in [.15,.53,1.18])
 a=ease(89.87,95.93,95.46667)
 z=mix(1.69+a*3.44,2.41,v)
 with tr(261-z*(398-15*a)+k*3.65,453-z*(474+23*a)+k*1.6,z,-.54+.49*a):
  cached(door,-126,-26,825,1040,True)
  box(294,404,60,12,vert(404,12,'ffe78e','af6937','59332c'),4);dot(332,408,8,8,brass)
  with tr(344,500,1,1.57*k):
   with tr(-344,-500):latch(95.46667+t)
  glow(446,539,194,237,alpha('eb8947',.19-.104*a+.05*k))
  moths(95.46667+t,.4)
 box(0,0,540,960,vert(0,902,'0a092097','29173300','19142700','0e0e1b9e'))
def choice(t):
 release=ease(3.95,5.21,t);reach=ease(5.32,6.06,t);lift=ease(6.37,7.51,t)
 x=203+66*release
 with cam(156+117*release+14*lift,482,1.25+.21*ease(2,4.51,t)-.32*release):
  interior(t)
  a=39-110*release
  mom(t,a,724,1.5,look=.98,up=-.28,ang=-4*release,hand=(66-11*release,-86-23*release))
  actor(t,x,729,1.26,walk=sin(pi*release)*.68,phase=release*3.17,look=.81-1.74*pulse(2.35,2.63,3.82,4.21,t),up=.33+.28*release,blink=bl(t,2.31,4.32,6.48),ang=-5+12*release,mood=sequence(t,(0,'confused'),(4.22,'concentrated')),arms=((-54,-101+41*release),(53+16*reach+9*lift,-69-166*reach+52*lift)))
  # Hand reaches past the silhouette for the bolt
  if reach>.28:
   v=reach
   with tr(x,729,1.26):
    wave(plum,16,(48,-86),(84,-100,53+16*v+9*lift,-69-166*v+52*lift))
    mitten(53+16*v+9*lift,-69-166*v+52*lift)
def reveal(t):
 q=ease(7.65,9.69,t)
 turn=ease(10.68,11.61,t)
 search=ease(11.51,14.33,t)
 pull=ease(16.77,18.14,t)
 exit=ease(18.36,20.54,t)
 x=244-63*turn+49*pull+131*exit
 u=434-15*pull+131*exit
 z=1.18+.33*ease(7.6,10.44,t)-.27*search+.42*exit
 with cam(308+48*q-261*search+230*pull+111*exit,485,z):
  interior(t,q)
  if q>.3:
   with tr():
    clip(298-318*pull,130,max(0,271*q)+372*pull,620)
    actor(t,u,697,1.31,friend=True,look=-.91+1.83*exit,up=-.17,ang=-6+6*exit,blink=bl(t,9.98,12.8,15.68,17.26,18.91),mood=sequence(t,(0,'thoughtful'),(13.83,'concerned'),(17.66,'serious')),arms=((-53-17*pull,-68-11*pull),None),walk=.89*sin(pi*exit)+.42*sin(pi*pull),phase=exit*5+pull*2,wind=1.56)
  actor(t,x,731-27*exit,1.27,back=pulse(7,7.55,9.59,10.72,t)+exit,walk=sin(pi*exit)+.51*sin(pi*pull)+.4*sin(pi*turn),phase=exit*6+pull*2.95+turn*2.53,look=.9-1.86*ease(10.71,11.14,t)+1.89*ease(17.36,17.76,t),up=.35+.33*sin(t*1.76),ang=-3+9*search,blink=bl(t,10.69,13.48,14.95,17.64),mood=sequence(t,(0,'curious'),(10.2,'happy'),(13.47,'confused'),(14.62,'concerned'),(17.44,'surprised')),arms=((-51-23*turn+23*pull,-61-61*turn+43*pull),(65+19*q-33*turn+22*pull,-181+114*q-40*pull+21*exit)),wind=.4+1.4*exit)
  if pull>.8:
   # joined hands
   l=x+92;r=u-92
   a=ease(17.75,18.22,t)
   with tr((l+r)/2,594,1.37*a):mitten(0,0)
  glow(433,346,216,310,alpha('86cbff',.19*q))
def lane():
 for i in range(5):
  block(-387+242*i,242,267+63*(i%3),614,i,True)
 box(-416,16,1263,602,vert(76,503,'13183700','132548c6','11152cf2'))
 for i in range(6):
  for j in range(i%3):glass(-271+i*192,441+j*55,27,41,'b36e4e')
 box(-450,614,1404,541,vert(614,407,'464263','26294c','11152d'))
 for i in range(18):
  y=617+i*10+i*i
  for j in range(22):
   x=-389+j*55+22*(i%2);box(x,y,50,5+i*.63,'a9d4dc25',3)
 for j in [0,1,2]:lamps(24+375*j,644,.91,.52)
def travelling(t,p=0):
 distant(t,0,p)
 l=p%726
 for x in [-726-l,-l,726-l,1452-l]:
  if x>660 or x< -826:continue
  with tr(x,0):
   with tr():
    clip(0,-40,726,1200);cached(lane,-30,-45,791,1210)
 haze(t)
def warning(t):
 late=t>32
 e=ease(38.2,44.24,t) if late else ease(20.18,24.4,t)
 z=1.26+.42*e
 with cam(288+44*e,463,z):
  travelling(t,100+e*81)
  gesture=pulse(40.8,41.46,43.41,44,t) if late else pulse(21.51,22.1,23.5,24.1,t)
  actor(t,136,744,1.36,look=.94,up=.4,back=1,mood='concerned',ang=-6+3*sin(t*2),blink=bl(t,21.72,39.88,42.72))
  actor(t,349,727,1.54,friend=True,look=-.88+1.71*pulse(21.6,21.83,22.26,22.51,t),up=-.15,ang=-4+5*sin(2.3*t),blink=bl(t,21.06,22.89,39.13,41.45,42.76),mood=sequence(t,(0,'serious'),(22.38,'thoughtful'),(38.42,'concerned'),(41.23,'serious')),arms=((-56-30*gesture,-64-51*gesture),None),mouth=say(t,38.63,43.96) if late else say(t,20.46,24.13),wind=1.55)
  glow(502,286,226,311,'fbb76424')
def run(t):
 f=t-24.34
 a=ease(28.14,30.97,t)
 p=330*(min(4.1,f)+.61*ease(28.44,29.72,t))
 z=1.01+.27*a
 with cam(265-48*a,495-33*a,z):
  travelling(t,p)
  for i in [1,0]:
   x=147+217*i+(.77*i-.15)*154*a
   w=1-ease(28.3+i*.62,30.67+i*.59,t)
   ph=pi*(min(4.1,f)+.61*ease(28.44,29.72,t))/.231+i*1.75
   actor(t,x,731-20*i-6*w*abs(sin(ph)),1.29-.07*i,friend=bool(i),walk=w,phase=ph,look=.96-1.35*a,up=.27+.28*a,lean=w*12-5*a,ang=3+3*sin(3*t),mood=sequence(t,(0,"concentrated"),(28.45,"confused"),(30.05,"thoughtful")),blink=bl(t,25.21+i,27.81,29.04,30.71),wind=2)
  if f<3.12:lamps(829-587*f,909,2.69,.44)
 if a>0:
  glow(31,326,314,578,alpha('8dccec',a*.26))
def listen2(t):
 turn=ease(35.56,37.04,t)
 z=1.86+.28*ease(31,35.55,t)-.91*turn
 with cam(193+69*turn,473+33*turn,z):
  travelling(t,152-69*turn)
  actor(t,480-92*turn,724,1.29,friend=True,look=-.97,mood='serious',arms=((-51-32*turn,-64-62*turn),None))
  actor(t,190-25*turn,728,1.47,look=-.26-.69*ease(31.9,32.55,t)+1.87*ease(37.51,37.84,t),up=.32+.39*sin(t*1.42),mood=sequence(t,(0,'confused'),(33.1,'thoughtful'),(35.3,'concerned'),(37.82,'surprised')),ang=-4+8*sin(t*1.18),blink=bl(t,31.74,33.83,36.18,37.69),arms=((-52-8*turn,-62-53*pulse(31.86,32.61,35.46,36.23,t)),None),walk=.49*sin(pi*turn),phase=-turn*2,wind=1.4)
  glow(129,561,190,297,'c0e6ff18')
def pursuit(t):
 walk=1-ease(47.38,47.98,t)
 turn=ease(49.16,51.38,t)
 p=130*min(t-44.23,3.52)
 z=1.36-.24*ease(45.5,47.4,t)+.56*turn
 with cam(245-63*turn,629-164*ease(45.67,48.75,t),z):
  travelling(t,p)
  for j in [1,0]:
   x=171+j*207
   dot(x-61,741-19*j,136,22,'0c0d1f69')
   actor(t,x,734-16*j,1.37-.12*j,walk=walk,phase=p/158*tau+j*1.4,look=.84-1.8*ease(48.4,49.72,t),up=.08+.39*turn,mood='concerned' if j else 'confused',friend=bool(j),blink=bl(t,45.2+j,47.84,49.61),ang=4-12*turn,back=turn if not j else 0,wind=1.28)
  for i in range(8):
   a=t-(44.777+i*.4)
   if 0<a<.55:
    dot(72,837,98*a+24,23*a+4,alpha('8cc9e7',.56*(1-a/.55)),1.9)

