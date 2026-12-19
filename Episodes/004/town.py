"""New scenes on the existing ALBERT illustration stage and actor."""
import sys
sys.path.insert(1,'Episodes/003')
import paint as P
from evening import *
from bisect import bisect_right
EP=Path('Episodes/004');TMP=Path('09_Cache/e04');PRE=Path('06_Previews/E04')
ink='191933';blue='193050';milk='ffe6ab';brass='e5a351'
A=[14.21,14.93,15.62,16.31,17.03];B=[71.98,72.52,73.08,73.67,74.26]
K=[79.90,80.24,80.84]
def sway(t):return sin(t*.88)*1.1
def glass(x,y,w,h,c):
 box(x-4,y-4,w+8,h+8,'362336',4)
 box(x,y,w,h,c,3)
 for a in (.34,.69):box(x,y+a*h,w,2.3,'392339')
 box(x+w*.48,y,2.5,h,'38243b')
 box(x-7,y+h,w+14,5,'d48d61',1)
def mountains(mode):
 night=mode==0
 box(-310,-405,1210,1430,vert(-45,763,*[('0a1231','23355d','546689','8c7998'),('689cbe','a9d8dd','ffebbf','ffcb7b'),('555788','c8808b','ffb25d','fb9053')][mode]))
 if night:
  rng=random.Random(216)
  for i in range(116):
   x=rng.uniform(-140,720);y=rng.uniform(0,387);r=rng.uniform(.45,1.54)
   dot(x,y,r,r,'b7e9f4b3')
  glow(392,179,184,189,'9ad9ff55')
  dot(392,179,36,36,'e7f5eb');dot(405,169,33,34,'31486c')
 else:
  glow(386,255,293,294,'fffbb4d9')
  dot(386,255,55,55,'fff6ce')
 for j in range(3):
  y=400+56*j
  poly((['394368','2b3a5b','1e2845'] if night else ['b7828699','8759779a','70456398'])[j],(-310,850),(-310,y),(-130,y-134,20,y-99,142,y-38),(360,y+58,392,y-144,839,y-115),(845,864))
 skyline(7,139,483,.78,2 if night else 0)
 # The same clock tower stays visible over the street throughout the story.
 box(75,238,60,234,'352947' if night else 'b36b54')
 poly('304254',(58,238),(104,129),(150,238))
 line(104,117,104,149,brass,3);dot(104,114,4,4,gold)
 box(64,234,82,9,ink)
 clock(105,277,.35,3.73)
 if night:box(-270,224,1165,485,'0b1b4983')
def distant(t,mode,pan=0):
 with tr(-pan*.21,0):
  cached(mountains,-228,-180,1016,1090,mode)
  for i in range(3):
   x=(t*3.2+338*i)%1060-260
   if mode==0:glow(x,166+31*i,207,16,'94a6df22')
   else:cloud(x,181+49*i,.56+.32*(i%2))
def moths(t,level=1):
 for i in range(15):
  x=(i*113+17*t+14*cos(i+t))%594-23;y=319+22*i+6*sin(t*.82+i)
  dot(x,y,1.1,1.1,alpha('d2e5fc',level*(.31+.27*sin(t*2+i))))
def lamps(x,y,s,on,flip=1):
 with tr(x,y,flip*s,0,s):
  box(-6,-230,12,231,'101731',5);box(-4,-225,2,196,'5d5967',1)
  for j,h in enumerate([9,18,43,56]):box(-16+3*j,-h,32-6*j,h,'18203a',3)
  wave('161b35',6,(0,-169),(0,-215,45,-238,49,-205))
  wave('151934',3,(0,-177),(0,-200,24,-186,21,-202),(20,-212,9,-211,11,-204))
  dot(0,-229,8,8,'20223e');dot(0,-240,4,4,brass)
  poly('13182f',(25,-186),(49,-212),(73,-186))
  box(27,-186,44,4,'995944',2)
  glassc='f6c171' if on>.36 else '344267'
  poly(glassc,(32,-182),(64,-182),(59,-150),(39,-150))
  if on>.001:
   glow(49,-163,118,139,alpha('ffa443',.78*on))
   glow(49,-165,52,63,alpha('ffcb64',on))
   dot(49,-166,8,14,alpha('fff8ba',on))
   # Pool of light and a soft falloff onto the weathered cobbles
   glow(45,-62,79,126,alpha('fbbb5a',.33*on));glow(46,-4,137,29,alpha('ffbd60',.64*on))
   for j in range(7):box(7+21*sin(j*9),j*4-5,39+16*sin(j),1.9,alpha('ffcf77',.42*on),.88)
  for i in [-1,1]:line(49+i*16,-183,49+i*10,-149,ink,2.4)
  box(36,-151,26,4,ink,2);dot(49,-145,4,4,ink)
def streetbase(day):
 for i in [-2,-1,1,2]:
  block(145+i*248,248,324+(i%3)*55,601,1+i)
 box(-313,597,1210,563,vert(597,304,*(['db9e73','b57765','714759'] if day else ['33344d','282c4e','0e162e'])))
 rng=random.Random(77)
 for j in range(24):
  y=611+j*9+.45*j*j
  for i in range(24):
   x=-245+48*i+(j%2)*25
   box(x,y,42+rng.uniform(-5,5),5+.4*j,('f9d39b31' if day else 'aba7c322') if rng.random()<.74 else '100d2524',3)
 if not day:
  box(-300,98,1180,503,vert(98,502,'0c1a4300','0a1841b8','091533dd'))
  for i in range(-4,5):
   for j in [0,1,2]:
    if (i*7+j)%3==0:glass(i*86+14,374+64*j,17,31,'ac7159')
def villa(day,own=False):
 # Gabled home with a distinctive round transom, copper tiles and arched upstairs window
 wood='533039' if day else '1a1b35';trim='ffda8e' if day else '646080'
 box(155,302,230,300,vert(306,301,*(['f4cb8a','ebae76','c87653'] if day else ['4f5379','344064','202343'])))
 poly('517386' if own else ('f3b371' if day else '424364'),(150,336),(270,214),(390,336))
 for x in [155,376]:box(x,329,9,268,wood)
 for y in [338,346,470,593]:box(150,y,241,7,wood)
 for i in range(8):box(157,483+14*i,224,1,'aaa2a738')
 box(331,236,24,69,wood);box(327,230,32,9,wood)
 for i in [-1,1]:
  with tr(270,191,i,0,1):
   poly(('285764' if own else '843b48'),(0,0),(147,143),(126,154),(0,34))
   for j in range(1,10):line(14*j,14*j+1,14*j-14,14*j+18,'451f39',2)
   line(0,0,144,140,'d7775f' if not own else '66aead',3)
   line(0,30,128,157,wood,7)
   line(62,355,103,313,wood,4)
 dot(270,290,32,32,wood);dot(270,290,27,27,trim)
 dot(270,290,23,23,'294267')
 for a in range(4):
  with tr(270,290,1,a*45):line(-24,0,24,0,wood,2)
 dot(270,290,7,7,brass)
 box(204,349,132,113,wood,20);box(211,355,118,101,'152038',17)
 for j in [-1,1]:
  box(258+j*76,353,24,104,'36586d' if own else '61374c',2)
  ribs(259+j*76,359,22,96,'272342',6)
  glass(199 if j<0 else 313,508,27,50,'17203b' if not day else '465975')
 box(232,483,76,117,wood,22);box(239,491,62,107,'295169' if own else '67354c',19)
 box(245,516,50,71,wood,4,2)
 dot(285,551,4,4,gold)
 dot(270,505,10,10,'ffa858');letters('8' if own else '7',270,509,11,wood)
 for j in range(3):box(232-j*5,593+j*5,76+j*10,6,'605276' if not day else 'e7b67a')
def park(t):
 for j in [-1,1]:
  foliage(270+j*73,497,1.38,719+j,t)
 bench(282,589,.48)
 with tr(211,546,.77):
  line(-59,66,-18,-112,'844236',7);line(-18,-112,2,66,'844236',7)
  line(-18,-112,156,-112,'854835',7)
  line(156,-112,179,66,'844236',7);line(156,-112,128,66,'844236',7)
  with tr(29,-112,1,21*sin(t*3.43)):
   for x in [-20,20]:line(x,0,x,131,'63373a',2)
   box(-29,130,58,9,'b54d31',2)
   person(0,134,.48,0,0)
 u=t-37.7
 person(370+36*sin(u*1.72),617,.54,t*1.6,2)
 x=362+52*sin(u*1.72+.9);y=627-39*abs(sin(u*4.1))
 dot(x,y,10,10,'b33e38');dot(x-3,y-4,3,3,'ffbc7d')
def pane(t,own=False):
 u=t-23.32 if not own else t-73.8
 f=ease(-.38,.54,u) if not own else 1.
 with tr():
  clip(211,355,118,101,16)
  box(211,355,118,101,vert(355,101,'faad55','ffe8ae') if f>.003 else '16213c')
  if f>.003:
   box(211,355,118,101,alpha('121c3e',1-f))
   if own:
    actor(t,271,471,.34,mood='concerned',blink=bl(t,76.44),up=-.6,look=.74,shadow=False)
   else:
    wavehand=pulse(1.5,2.21,4.88,5.77,u)
    actor(t,271,477+91*(1-f),.39,friend=True,look=-.24,up=.19,blink=bl(u,1.11,3.54,5.24),ang=4*sin(3*u),
     mood=sequence(u,(0,'happy'),(2.49,'curious'),(4,'concerned')),
     mouth=(.59+.39*sin(20*u))*pulse(2.21,2.76,5.8,6.47,u),arms=((-53-31*wavehand+16*wavehand*sin(8*u),-70-140*wavehand),(61,-74)),shadow=False)
  for s in [-1,1]:
   x=270+58*s
   poly('923d44',(x,341),(x-s*27,341),(x-s*3,401,x-s*14,467),(x,467))
  poly('fff2c423',(224,355),(253,355),(207,452),(192,452))
 box(201,455,138,8,'6c5062',2)
 box(202,454,136,2,'ebae75')
 if f>0:glow(268,402,136,109,alpha('ffac45',.116*f))
def backdrop(day,own,green):
 streetbase(day)
 if not green:villa(day,own)
 for x in [125,416]:
  foliage(x,554,.65,628+x)
  if not day:glow(x,539,90,130,'0d193c97')
 for x in range(116,432,19):
  if abs(x-270)<66:continue
  box(x,573,9,41,'f8d69c' if day else '343654',2)
 for x in [115,336]:box(x,582,95,6,'e5b981' if day else '242541')
def view(t,day=False,own=False,green=False,pan=0):
 distant(t,int(day),pan)
 with tr(-pan,0):
  cached(backdrop,-190,94,910,1020,day,own,green)
  if green:park(t)
  else:pane(t,own)
  times=B if own else A
  # Alternate sides of the street so each pool goes dark separately.
  for j,(x,y,s,k1) in enumerate([(23,597,.74,1),(499,624,.91,-1),(79,679,1.04,1),(484,730,1.28,-1),(25,750,1.41,1),(381,634,1,-1)]):
   q=times[j] if j<5 else 999
   power=0 if day else (1-ease(q-.063,q+.083,t))*(1-.61*hit(t,q-.117,.032))
   lamps(x,y,s,power,k1)
  if not day:
   glow(251,696,503,81,'80c1e426')
   moths(t,.52)
  else:glow(287,229,413,494,'ffdf9145')
def mom(t,x,y,s=1,look=1,up=-.5,ang=0,talk=0,hand=None,walk=0):
 # Family resemblance, braided burgundy bun, flared skirt and pearl clasp.
 sh(x,y,s)
 with tr(x,y,s):
  b=1.6*sin(3.2*t)+walk*3*sin(12*t)
  for d in [-1,1]:
   dot(22*d+walk*24*d*cos(6*t),-7-12*walk*max(0,d*sin(6*t)),17,8,plum)
  with tr(0,b,1,ang):
   poly(grad(-70,0,70,0,'5b2649','994659','68304b'),(-40,-160),(39,-160),(54,-120,48,-91,71,-22),(29,-10,-37,-10,-70,-22),(-51,-93,-58,-107,-40,-160))
   for d in [-1,1]:
    xx,yy=hand if d==1 and hand else (62*d,-88-10*sin(t*2))
    wave('7e3651',22,(d*35,-138),(d*65,-99,xx,yy));mitten(xx,yy)
   wave('fbcb8a',10,(-41,-152),(-8,-132,39,-151))
   dot(2,-143,7,7,'fff0bd')
   with tr(0,-214):
    head(t,look,up,bl(t,5.6,31.76,34.55,36.92,85.68,87.82,89.82),{'thoughtful':.45,'surprised':.18,'concerned':.37},-3,talk)
    dot(50,-53,26,22,'511d42')
    wave('b64d5c',5,(33,-62),(57,-51,58,-30))
    dot(58,29,6,8,'ffe59f')

