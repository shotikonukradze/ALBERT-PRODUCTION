from stage import *
from sets import prepare,gold,ivory,ink
sun='ffce62';mint='76fff3'
def blink(t,*at):return min(1.,sum(hit(t,k,.054) for k in at))
def arrow(b,m,length,r=.015,c=mint):
 if length<.035:return
 b.box(m,(length*.42,0,0),(length*.42,r*.67,r*.67),c,13)
 b.draw(m@T(length*.88,0,0)@Z(-pi/2)@S(3.3*r,length*.137,r),c,'cone',13)
def street(b,t,v):
 m=street_ascent(t);v.update(mode=0,road=.083*t)
 b.instance(m,b.cache['city'])
 for j in range(5):
  x=-6+2.4*t+.81*j;y=3.8+.42*sin(j*8)+sin(t+j*.52)*.34
  for s in [-1,1]:b.line(m,(x,y,-11),(x+.245*s,y+.127*sin(11*t+j),-11),.034,ink)
 for j in range(5):
  n=m@T((-1)**j*.94,-3.66,-23+j*4.7+(1 if j%2 else -1)*1.97*t)
  b.soft(n,(0,0,0),(.47,.28,.86),['e65123','e9d094','1a6b74'][j%3])
  b.soft(n,(0,.29,0),(.409,.194,.5),ink,12)
 u=ease(1.43,2.78,t)
 perform(b,t,m,sequence(t,(0,'curious'),(1.2,'neutral'),(2.65,'curious')),voice.sample(t),
  yaw=.036+.71*u,pitch=-.045-.27*u+.1*hit(t,1.13,.29),dx=.765*ease(1.25,2,t),dy=.46*u,
  reach=.14+.81*u,finger=u,lift=.07+.23*hit(t,1.17,.34),blink=blink(t,1.51,3.27),wind=.75+u)
def open_space(b,t,v):
 a=ease(4.3,6.86,t);z=ease(9.18,11.51,t)
 r=1.32-.878*a+.029*sin((t-6.86)*1.23)+z**3*1.21
 v.update(planet=(0.,-.58*(1-a)+.024,r,ease(4.58,6.2,t)),tilt=((- .32+.077*sin(t))*(1-z),.19*(1-z)),spin=.392*(t-5.)-1.43, speed=.017*hit(t,11.24,.36))
def express(b,t,v):
 a=t-11.5
 x,y,z,d=curve(t,(11.48,0,.39,16,0),(12.5,.91,1.02,6.36,0),(13.24,4.12,1.5,1.44,-.71),(13.89,4.43,1.92,-3.55,-3.64),(14.58,1.376,1.86,-3.65,-3.65))
 m=camera((x,y,z),np.array([0,min(1.86,1.05+a*.4),d]),-.046*sin(2*a))
 b.instance(m,b.cache['train']);b.instance(m@T(0,0,(a*11)%7.4),b.cache['ground'])
 v.update(mode=1,road=a*4,speed=.019+.074*hit(t,14.5,.42))
def cabin(b,t,v,braking=False):
 dist,speed=brake(t,38.22,1.08)
 a=hit(t,38.55,.24);recoil=hit(t,39.05,.21)
 if braking:
  x,y,z,tx,ty=curve(t,(36,-.7,.47,5.46,-.36,.14),(38,.45,.17,4.37,-.32,.16),(38.74,.7,.10,5.44,.326,.14),(40.28,.38,.22,4.31,-.27,.07),(41.4,.29,.3,2.97,-.32,.13))
 else:
  x,y,z,tx,ty=curve(t,(14.47,-1.24,.76,5.82,-.38,.15),(16,.2,.32,5.03,-.285,.09),(17.54,.375,.47,4.99,-.196,.096),(18.64,.52,1.204,1.59,.52,1.19),(19.15,.49,1.302,1.023,.499,1.396),(19.39,.48,1.42,1.41,.493,1.549),(20.51,-.1,.402,5.305,-.176,.493),(21.66,.07,.48,4.99,-.02,.34),(22.86,.35,.07,5.06,-.209,.092),(24.4,.53,.22,5.2,-.22,.138),(26.08,.51,.195,2.26,.49,.24))
 m=camera((x,y+speed*.005*sin(33*t),z),np.array([tx,ty,0]),.003*sin(t*11)*speed+.066*a-.014*recoil)
 # Retiming is applied equally to the passing landscape and to the toss.
 def ramp(q):return 0 if q<0 else q-.19 if q>.38 else q*q/.76
 if not braking:dist-=(1-.78/5.10)*(ramp(t-17.43)-ramp(t-22.53))
 road=dist*3.52;v.update(mode=2,road=road,glass=.59,speed=.017*a+.019*hit(t,18.23,.39))
 b.instance(m,b.cache['saloon'])
 for j in range(10):
  xx=(j*3.2-road*2.34)%32-16
  n=m@T(xx,-3.3,-7-j%3)
  b.instance(n@S(1.8+.42*(j%3)),b.cache['pine'])
 n=m@T(6-(road*3.74)%12,-1,-4.3)
 b.box(n,(0,1.05,0),(.061,3,.066),ink)
 b.box(n,(0,3,0),(.62,.06,.054),ink)
 if braking:
  look=pulse(36.64,37.4,38.71,39.83,t)
  st=sequence(t,(36,'concentrated'),(37.8,'curious'),(38.47,'shocked'),(39.32,'concerned'),(40.45,'thoughtful'))
  perform(b,t,m@T(-.42+.194*a,.025,.05),st,voice.sample(t),seat=1,lean=-.322*a+.123*recoil,
   yaw=.12+.51*look,pitch=.25*a-.151*recoil,dy=-.52*a,dx=.71*look,reach=.19+.76*a+.32*recoil,
   lift=.098+.69*a+.17*recoil,wind=.1+4.8*a,blink=blink(t,36.71,38.64,39.87))
  return
 u,h=coin_flight(t);h*=2.06
 toss=hit(t,17.373,.14);land=hit(t,22.88,.144)
 reach= .134+.765*ease(16.03,17.11,t)-.384*toss-.245*land+.093*hit(t,17.63,.09)
 attention=1-ease(14.93,15.76,t)
 eye=(1-ease(14.783,15.53,t))
 def interest(t):return pulse(15.96,16.68,19.7,20.23,t)+pulse(20.55,20.98,23.15,23.86,t)+ease(24.2,25.04,t)
 st=sequence(t,(14.55,'thoughtful'),(15.8,'curious'),(17.38,'concentrated'),(18,'surprised'),(19.94,'skeptical'),(20.59,'skeptical'),(21.48,'concentrated'),(22.82,'happy'),(24.35,'curious'))
 palm=perform(b,t,m@T(-.46,.016,.05),st,voice.sample(t),seat=1,reach=reach,lift=.097+.37*hit(t,23.95,.58),
  pitch=(.14-.412*h)*interest(t)-.08*attention+.116*land,dy=(-.52+.99*h)*interest(t+.123),dx=-.86*eye+.85*interest(t+.123),
  yaw=.081-.93*attention+.47*interest(t),tilt=.117*hit(t,20.36,.42),blink=blink(t,15.21,17.34,21.,23.25,24.83))
 if t<16.16:return
 inhand=np.linalg.solve(m,np.r_[palm,1.])[:3]+[0,.295,.008]
 w=pulse(17.62,17.92,22.44,22.72,t)
 pos=mix(inhand,np.array([.506,.164,.265]),w)+[0,h,0]
 c=(m@np.r_[pos,1.])[:3]
 r=.161*max(.002,ease(16.16,16.69,t))
 k=disc_match(t,24.9,26.05)
 c[2]+=1.11*k
 unit=(6-c[2])/1.96
 c=mix(c,np.array([0,.069*unit,c[2]]),k);r=mix(r,.437*unit,k)
 rot=(.195*sin(t*4.5)+tau*2*u)*(1-k)+tau*2*k
 b.instance(T(*c)@Y(rot)@X(.326*sin(u*4*pi)*(1-k))@Z(-.21*t)@S(r),b.cache['bullion'])
 if h>0:
  for j in range(15):
   if j*.102<h-.18:b.dot(m,(.51,.18+j*.102,.255),(.014,.024,.014),sun,13)
 share=pulse(23.26,23.68,24.66,25.02,t)
 if share>.01:
  for yy in [.879,-.57]:arrow(b,m@T(.18+.135*(t-23.61),yy,.5),.57*share,.029,sun if yy>0 else mint)
def science(b,t,v):
 if t<36.12:
  s=instrument(t);blend=ease(26.65,28.61,t)
  r=.437-.108*blend+.024*sin((t-26.05)*1.04)+.54*ease(35.07,36.18,t)**2
  y=.069+.196*blend-.2*ease(35,36.1,t);angle=.168*sin((t-26.05)*.72)
  spin=.44*(t-26.05)-1.28
  v.update(planet=(0,y,r,s),spin=spin,schematic=s,tilt=(angle,0.),match=.117*hit(t,26.05,.12))
  if t<26.82:
   b.draw(T(0,y*3.061,0)@S(r*3.061*(1+ease(26.05,26.82,t)**3*2.22)),'ffd687','thread',1)
  if s>.008:
   n=T(0,y*3.061,0)@Z(angle)@S(3.061*r)
   for j in range(6):
    q=(spin+j*tau/6)%tau
    if cos(q)<.065:continue
    f=min(1,cos(q)*3)*s
    for h,col in [(-.27,'70deff'),(0.,sun),(.39,mint)]:
     a=sin(q)*sqrt(1-h*h)
     b.dot(n,(a,h,0),(.026*f,)*3,col,13)
     arrow(b,n@T(a,h,.012),.261*f,.014,col)
   if 32.4<t<35.43:
    arrow(b,n@T(0,.96,.05)@Z(-pi/2),.36*pulse(32.4,32.95,35.,35.43,t),.018,'ff9870')
  root=T(-.39+.16*sin(.88*t),-.828-2.88*(1-blend)-1.75*ease(35.16,36.2,t),.3)@S(.462+.044*hit(t,34.8,1.5))
  l=pulse(27.17,28.45,30.76,31.76,t)+pulse(32.36,33.,33.84,34.47,t)
  perform(b,t,root,sequence(t,(27,'curious'),(31,'happy'),(33.2,'thoughtful'),(35,'serious')),voice.sample(t),
    reach=.22+.834*l,finger=l,lift=.27+.38*hit(t,30.42,.83),pitch=-.094-.43*l,yaw=.08+.29*l,dy=.22+.74*l,dx=.22*l,blink=blink(t,29.32,31.68,34.4))
def platform(b,m):
 for h,r,c in [(-.235,1.09,ink),(-.148,1.06,mint),(-.117,1.075,'246678'),(-.064,1.02,gold),(-.032,1.01,'17344a')]:
  b.soft(m,(0,h,0),(r,.048,r*.667),c,13 if c==mint else 9)
 for j in range(-7,8):b.box(m,(j*.117,-.219,.73),(.011,.041 if j%2 else .024,.013),ivory,13)
def scale_lab(b,t,v):
 a=ease(41.25,43.16,t);z=ease(48.21,49.53,t)
 r=.29+.61*(1-a);cy=.284-.39*(1-a);bank=.26*sin((t-44.45)*.67)
 angle=(.18+.3*sin(t-43))*(1-ease(47.14,47.95,t))
 v.update(planet=(0,cy,r,1.-z),tilt=(bank,angle),spin=(t-41)*.49,schematic=.52*(1-z))
 f=ease(47.18,47.93,t)
 n=T(0,cy*3.061,0)@Z(bank)@S(r*3.061)
 q=f*pi/2
 px,py=.62*cos(q),sin(q)*cos(angle)+sin(angle)*cos(q)*.785
 b.dot(n,(px,py,0),(.069,)*3,sun,13)
 b.draw(n@T(px,py,0)@S(.092+.011*sin(7*t)),ivory,'ring',13)
 m=camera((1.1*sin((t-44)*.82),.49,6.04),np.array([0,0,0]))@T(-.556*ease(44.24,45.38,t),-1.32-.69*(1-a)-2*z,0)
 platform(b,m)
 look=pulse(41.34,42.73,44.1,45.14,t)+pulse(46.91,47.8,48.03,48.77,t)
 perform(b,t,m@T(0,.654,0)@S(.46),dict(thoughtful=.96,think=.89*hit(t,43.51,1.21)),voice.sample(t),
  pitch=.28-.7*look,yaw=.23*sin(t)+.27*look,dy=-.71+1.66*look,dx=.38*look,reach=.185+.46*look,blink=blink(t,42.17,44.59,47.31))
def ending(b,t,v):
 dist,velocity=brake(t,51.52,1)
 lift=ease(49.15,50.69,t);rush=ease(53.39,55.29,t);last=ease(55.12,59.98,t)
 r=.29+.116*lift+1.077*rush+.13*last
 cy=.284-.138*lift-.89*rush-.19*last
 v.update(planet=(0,cy,r,lift*(1-rush)),tilt=(-.01*(1-lift), .01*(1-lift)),spin=5.902+dist*.865,stop=1-velocity,match=.096*hit(t,52.52,.083),speed=.037*hit(t,54.49,.47))
 # Compare a surface point to a freely continuing observer on parallel horizontal paths.
 k=pulse(50.38,50.89,53.79,54.42,t)
 if k>.002:
  y=cy*3.061;pos=r*3.061*sin((dist-.306)*.865)
  b.dot(I,(pos,y,0),(.06*k,)*3,sun,13)
  arrow(b,T(pos,y,0),.62*k*velocity,.023,sun)
  arrow(b,T((t-51.86)*.59-.235,y-1.113,0),.57*k,.02,mint)
 x=  .59*(t-51.86)*(1-rush)
 y=mix(cy*3.061-.71,-.118-.052*last,rush)
 sc=.234+1.05*rush+.223*last
 st=sequence(t,(49,'concentrated'),(51.48,'concerned'),(52.73,'shocked'),(54.31,'concerned'),(55.,'serious'),(56.6,'curious'),(57.61,'serious'))
 l=1-ease(54.24,55.13,t)
 perform(b,t,T(x,y,.28)@S(sc),st,voice.sample(t),dx=.73*(1-ease(54.,54.85,t)),yaw=.68*l,
  pitch=-.31*l+.041*hit(t,55.69,.24),tilt=.059*hit(t,56.9,.66),lean=.22*hit(t,52.75,.46),
  reach=.138+.72*hit(t,52.78,.76)+.31*hit(t,56.18,.61),lift=.12+.55*hit(t,52.88,.92),wind=2.83*l+.22,
  blink=blink(t,51.07,53.24,54.73,58.32))
 v['shade']=1. if t>=59.98 else .57*ease(58.44,59.98,t)
def draw(b,t,v):
 prepare(b)
 if t<4.42:street(b,t,v)
 elif t<11.5:open_space(b,t,v)
 elif t<14.56:express(b,t,v)
 elif t<26.05:cabin(b,t,v)
 elif t<36.12:science(b,t,v)
 elif t<41.28:cabin(b,t,v,True)
 elif t<49.23:scale_lab(b,t,v)
 else:ending(b,t,v)
 v.update(veil=atmosphere(t),streak=rail_match(t),window=window_pass(t,14.56,.214)+window_pass(t,36.12,.24),lab=.974*hit(t,41.28,.155))

