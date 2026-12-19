"""Static geometry is instanced into the moving camera. All dimensions in stage units."""
from stage import *
import random
gold='e6a954';ivory='fff2ca';jade='117279';ink='142c44'
def pine(b,m=I):
 b.box(m,(0,.35,0),(.056,.35,.056),'593e35')
 for k in range(3):b.draw(m@T(0,.62+k*.33,0)@S(.46-.08*k,.62,.46-.08*k),['10403d','236259','3f8165'][k],'cone',9)
def city(b):
 rng=random.Random(267)
 b.box(I,(0,-4.3,-20),(60,.22,55),'6d7788')
 for iz in range(7):
  for ix in range(-6,7):
   if ix==0 and iz<4:continue
   x=4.6*ix+rng.uniform(-.43,.43);z=-6-iz*4.7
   h=rng.choice([2,3,4,5])+(iz>3)*2
   m=T(x,-4,z)@Y(rng.uniform(-.24,.24))
   wall=rng.choice(['f4b275','ffc98d','f8dbaf','e89a77','89beb8','d48b65'])
   roof=rng.choice(['b75135','264657','984931'])
   b.box(m,(0,h*.5,0),(1.9,h*.5,1.88),wall)
   b.box(m,(0,h,0),(2,.095,2),ivory)
   b.draw(m@T(0,h+.61,0)@S(2.98,.6,2.98),roof,'spire',9)
   b.box(m,(1,h+.49,.33),(.2,.62,.21),wall)
   b.box(m,(1,h+1.14,.33),(.243,.064,.257),roof)
   if iz<5 and abs(ix)<5:
    for side in [0,-copysign(pi/2,x)]:
     n=m@Y(side)
     for k in range(h):
      for j in [-1.23,0,1.23]:
       b.box(n,(j,k+.52,1.9),(.32,.37,.033),rng.choice([ink,'31616a','ffcb7d']),12)
       b.box(n,(j,k+.5,1.94),(.023,.36,.03),ivory)
       b.box(n,(j,k+.13,1.95),(.43,.045,.12),ivory)
      if k==1 or k==3:
       b.box(n,(0,k+.086,2.09),(1.95,.065,.34),'734730',10)
       b.box(n,(0,k+.44,2.38),(1.95,.04,.04),ink)
       for j in range(-9,10):b.box(n,(j*.21,k+.26,2.38),(.022,.18,.022),ink)
   if iz<4:pine(b,m@T(-1.91,0,2.1)@S(1.8))
 for x,z in [(-6.83,-21),(7,-25)]:
  n=T(x,0,z)
  b.box(n,(0,2,0),(1.12,4,1.12),'f8cd96')
  for j in range(4):
   b.box(n@Y(j*pi/2),(0,5,1.1),(.32,.7,.06),ink)
  b.draw(n@T(0,7.4,0)@S(1.79,1.93,1.79),'20767e','cone',9)
  b.dot(n,(0,9.38,0),(.15,.23,.15),gold,1)
 # terrace
 for j in range(21):b.box(I,((j-10)*.37,-1.49,0),(.183,.07,2.6),'c88051',10)
 for j in range(-12,13):b.box(I,(j*.31,-.93,-1.86),(.026,.53,.026),ink)
 for y in [-.4,-.59]:b.box(I,(0,y,-1.86),(3.76,.027, .04),gold,1)
 for x in [-1.57,1.55]:
  pine(b,T(x,-1.4,-1.4)@S(.97))
  b.soft(I,(x,-1.17,-1.4),(.31,.27,.31),'b54827')
  n=T(x*1.41,0,-1.82)
  b.box(n,(0,.1,0),(.05,1.53,.05),ink)
  b.soft(n,(0,1.55,0),(.193,.299,.19),'ffe3a3',13)
  b.draw(n@T(0,1.94,0)@S(.38,.13,.38),ink,'spire',9)
 b.dot(I,(0,-1.414,0),(.88,.009,.4),'563338')
def train(b):
 for i in range(5):
  m=T(0,0,-3.65-7.4*i)
  b.soft(m,(0,1.56,0),(1.24,1.18,3.67),jade)
  b.soft(m,(0,2.38,0),(1.23,.46,3.59),ivory)
  b.soft(m,(0,1.74,0),(1.256,.66,3.67),ivory)
  b.box(m,(0,1.04,0),(1.245,.054,3.48),gold,1)
  b.box(m,(0,.52,0),(1.16,.15,3.48),ink)
  for x in [-1,1]:
   for j in range(-2,3):
    zz=j*1.217
    b.soft(m,(1.25*x,1.86,zz),(.042,.4,.527),'153f56',12)
    b.box(m,(1.295*x,2.155,zz),(.008,.017,.46),gold)
   for j in [-2.5,-1.8,1.8,2.5]:
    b.dot(m,(x*.91,.38,j),(.12,.34,.34),'1c2128')
  if i==0:
   b.soft(m,(0,1.96,3.56),(.974,.429,.19),'173a53',12)
   b.box(m,(0,1.96,3.75),(.04,.38,.025),ivory)
   b.soft(m,(0,.97,3.42),(1.12,.54,.61),jade)
   b.box(m,(0,1.2,4.02),(.9,.045,.02),gold,1)
   for x in [-.73,.73]:
    b.draw(m@T(x,1.18,4.043)@S(.167),gold,'ring',1)
    b.dot(m,(x,1.18,4.046),(.15,.15,.079),'fff7cd',13)
   for j in range(4):b.box(m,(0,.68+j*.095,4.033),(.56,.026,.021),ink)
   b.draw(m@T(0,1.22,4.06)@S(.19),gold,'curl',1)
def ground(b):
 b.box(I,(0,-.36,-17),(58,.21,78),'82954a')
 b.box(I,(0,-.14,-17),(1.93,.11,68),'6c6970')
 for x in [-.84,.84]:
  b.box(I,(x,.065,-17),(.072,.08,68),'f9b962',1)
  b.box(I,(x,.144,-17),(.042,.012,68),'fff0b2',13)
 for j in range(-70,24):b.box(I,(0,-.014,j*.74),(1.32,.065,.122),'634239',10)
 for j in range(-7,4):
  n=T(-2.48,0,j*7.4)
  b.box(n,(0,2.29,0),(.067,2.47,.067),ink)
  b.box(n,(1.53,4.34,0),(1.63,.05,.047),ink)
  for k in [-1,1]:pine(b,T(k*(7.4),0,j*7.4+2)@S(2.45))
 b.box(I,(0,4.27,-22),(.014,.015,64),ink)
def saloon(b):
 # compartment in amber lacquer, deep peacock velvet and brushed brass
 b.box(I,(0,-1.81,0),(8,.08,6),'523332',10)
 for y,h in [(-1.27,.72),(2.85,.88)]:
  b.box(I,(0,y,-1.96),(9,h,.19),'944432',10)
  for j in range(-9,10):b.box(I,(j,y,-1.754),(.028,h,.035),'553633')
 for j in range(-1,2):
  for x in [-2.05,2.05]:
   x+=j*4.5
   b.box(I,(x,.73,-1.87),(.147,1.35,.25),'763423',10)
   b.box(I,(x,.73,-1.598),(.045,1.35,.017),gold,1)
   for k in range(4):
    b.soft(I,(x+copysign(.09*k,x),1.06,-1.52),(.115,1.26,.094),'b85b37' if k%2 else 'e48949',11)
 for y in [-.54,1.99]:
  b.box(I,(0,y,-1.712),(9,.11,.18),'492a30',10)
  b.box(I,(0,y+.01,-1.514),(9,.031,.036),gold,1)
 b.box(I,(0,2.4,-1.416),(9,.08,.28),'542c2a',10)
 b.box(I,(0,2.335,-1.146),(9,.031,.034),'ffe4ac',13)
 for j in range(-9,10):b.box(I,(0,2.9,j*.352),(9,.1,.17),'cc9363',10)
 for x in [-2.85,-.46,1.93]:
  n=T(x,0,-.17)
  b.soft(n,(0,-.37,-.99),(1.12,1.17,.236),'4f2824',10)
  b.soft(n,(0,-.37,-.91),(1.076,1.121,.24),gold,1)
  for j in range(-3,4):
   b.soft(n,(j*.285,-.35,-.724),(.15,1.038,.157),'13606b',11)
   for y in [.11,-.39]:b.dot(n,(j*.285,y,-.57),(.036,.036,.027),ink)
  b.soft(n,(0,-1.27,0),(1.109,.198,.848),'117280',11)
  b.soft(n,(0,-1.083,0),(.78,.021,.56),'103c4f')
  for k in [-1,1]:
   b.soft(n,(k*1.108,-1.11,0),(.083,.37,.617),'462125',10)
   b.soft(n,(k*1.108,-.76,0),(.117,.063,.717),'b06339',10)
   b.box(n,(k*1.108,-.825,0),(.106,.02,.658),gold,1)
 for x in [-1.62,1.61]:
  n=T(x,2.8,.4)
  b.box(n,(0,-.22,0),(.029,.23,.029),gold,1)
  b.dot(n,(0,-.595,0),(.159,.197,.159),'fff6d3',13)
  b.draw(n@T(0,-.386,0)@S(.315,.22,.315),gold,'cone',1)
def bullion(b):
 for side in [-1,1]:
  m=Y(pi if side<0 else 0)
  b.dot(m,(0,0,.019),(.993,.993,.077),'e19723',1)
  for r in [.967,.839,.783]:
   b.draw(m@T(0,0,.078)@S(r),'ffd979','thread',1)
  for k in range(40):b.dot(m@Z(k*tau/40),(0,.902,.069),(.022,.041,.028),'ffe09e',1)
  for k in range(8):
   n=m@Z(k*pi/4)
   b.draw(n@T(0,.53,.096)@S(.102,.22,.031),'ffde75','dot',1)
  b.draw(m@T(0,0,.114)@S(.42,.42,.13),'ffe8a0','curl',1)
 for k in range(96):b.box(Z(tau*k/96),(0,.983,0),(.023,.019,.066),'f7b32e',1)
def prepare(b):
 if hasattr(b,'cache'):return
 b.cache={}
 for f in (city,train,ground,saloon,bullion,pine):
  f(b);b.cache[f.__name__]=b.freeze()

