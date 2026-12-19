"""The Ring Detective. Coordinates use a portrait gate and independent depth planes."""
from geometry import *
from transitions import *
from rig import actor
from functools import lru_cache
@lru_cache(None)
def seeds(seed):
 rng=np.random.default_rng(seed)
 return rng.random((2090,7))
def icefield(b,t,seed,lane,amount,bank):
 if amount<.001:return
 u,v,w,r,a,g,h=seeds(seed).T
 z=(w*38+3.7*t+4*ease(10,14,t)+7*ease(30,34,t))%38-34
 x=(u-.5)*18+.73*np.sin(t*.72+w*18)
 y=(v-.5)*(4+5*(1-lane))
 if lane>0:
  # Foreshortened field. Distant banks converge toward the top of the gate.
  depth=6-z
  side=np.sign(u-.5)
  edge=1.19+.046*depth+.08*np.sin(.52*t+z*.21)
  lx=side*(edge+abs(u-.5)*10)+.029*z
  ly=-.61-z*.422+(v-.5)*(.58+.015*depth)
  x=x*(1-lane)+lx*lane
  y=y*(1-lane)+ly*lane
 x,y=x*cos(bank)-y*sin(bank),y*cos(bank)+x*sin(bank)
 rad=(.018+.31*r**5)*(1+lane*.25)*amount*np.clip((4.-z)*.63,0,1)*np.clip((z+34)*.32,0,1)
 # Keep foreground traffic away from the detective's eyes
 safe=np.maximum((abs(x)-.83)*4,(abs(y)-.83)*4)
 rad*=np.clip(np.maximum(safe,(-.5-z)*2),0,1)
 ok=(abs(x)<(6-z)*.315+rad*2)&(abs(y)<(6-z)*.55+rad*2)&(rad>.002)
 x,y,z,rad,a,g,h=[arr[ok] for arr in (x,y,z,rad,a,g,h)]
 n=len(x)
 mat=np.zeros((n,20),'f4')
 ang=a*17+t*(.27+g);sn=np.sin(ang);cs=np.cos(ang);f=h*6+t*.41
 co=np.cos(f);si=np.sin(f)
 mat[:,0]=rad*cs;mat[:,1]=rad*sn;mat[:,4]=-sn*co*rad;mat[:,5]=cs*co*rad
 mat[:,6]=rad*si;mat[:,8]=sn*si*rad;mat[:,9]=-cs*si*rad;mat[:,10]=rad*co
 mat[:,12:16]=np.stack([x,y,z,np.ones(n)],1);mat[:,16:19]=np.stack([.47+.43*g,.74+.24*g,.97-.12*g],1);mat[:,19]=np.where(rad>.052,5,3)
 for i in range(4):b.queue['ice'+str(i)].extend(mat[i::4])
def lighttrail(b,point,s,col='ffe397'):
 b.draw(T(*point)@S(s),col,'dot',3)
def orbit(b,t,radius,axis,p,alpha,colour):
 # Orthographic orbit projection shared with the planetary shader
 for i in range(47):
  theta=(t-23)*1.03*(radius/.355)**(-1.5)-i*.024
  pos=np.array([cos(theta)*radius,sin(theta)*radius*sin(axis)])
  xy=Z(p[0])[:2,:2]@pos+[p[1],p[2]]
  if sin(theta)>0 and np.linalg.norm(pos)<.229:continue
  lighttrail(b,(*((6-.35)/1.96*xy),.35),(.075 if not i else .026*(1-i/47))*alpha,colour)
def draw(b,t,conf):
 d=b.draw;seed=conf['seed']
 # Position, vertical scale, bank, turn, nod, glass and gesture channels
 x,y,s,bank,yaw,nod,lift,reach=track(t,
 (0,.46,-.89,1.07,-.33,-.51,-.29,.7,.11),
 (1.38,.26,-.59,.91,-.13,-.25,-.24,.8,.5),
 (3.22,.0,-.29,1.01,.05,.02,0,.33,.37),
 (5.7,-.33,-.5,.77,.17,.53,-.26,.08,.98),
 (7.7,.23,-.46,.9,-.09,-.45,-.16,.76,.36),
 (9.87,.52,-.28,1.13,-.13,-.16,.02,1,.06),(10.449,.48,-.31,1.14,-.09,-.15,.02,.97,.12),
 (10.45,.05,.43,.23,-2.9,2.84,-.18,.22,.4),
 (12.5,-.31,.19,.53,-.37,1.27,.07,.17,.79),
 (14.9,-.51,-.14,.72,.09,.45,-.22,.16,.81),
 (17.8,-.47,-.23,.86,-.06,.46,-.16,.55,.95),
 (20.9,.42,.18,.49,-.75,-.81,-.23,.97,.11),
 (22,.45,-.95,.53,-.16,-.4,-.21,.32,.5),
 (25.2,-.47,-.88,.55,.14,.43,-.28,.54,.89),
 (28.7,-.56,-.86,.51,.29,.6,-.3,.24,1),
 (30.7,.12,-.47,.45,-.75,2.74,.1,.16,.76),
 (32.9,-.24,-.28,.59,-.29,2.9,.03,.16,.78),
 (34.85,.28,-.26,.61,.12,3.85,-.16,.34,.33),
 (37.7,.48,-.46,.76,-.21,5.94,-.24,.91,.21),
 (40,.62,-.69,.51,-.12,5.6,-.36,.48,.5),
 (42.6,-.54,-.76,.59,.19,6.63,-.34,.06,.91),
 (45.5,-.39,-.62,.74,.14,6.77,-.2,.53,.83),
 (47.3,-.69,-.93,.43,.31,6.9,-.33,.15,.78),
 (50.35,-.49,-.81,.49,.03,6.45,-.26,.56,.36),
 (53.4,.4,-.72,.57,-.36,5.62,-.33,.79,.38),
 (55.9,.19,-.73,.41,-.64,3.32,.06,.34,.87),
 (57.3,-.12,-.4,.66,.07,.23,-.23,.59,.54),
 (59.95,.07,-.17,.93,-.04,.01,0,.46,.71))
 y+=.071*sin(2.28*t);x+=.05*sin(1.74*t)
 close= ease(8.65,10.43,t) if t<10.45 else 0.
 blink=max(hit(t,k,.071) for k in (2.71,5.1,8.4,12.85,16.3,18.44,23.2,26.43,29.4,37.2,41.35,44.9,48.7,52.6,57.68))
 mood='happy'
 if t<2.56 or 6<t<9.25 or 14<t<17.05 or 30<t<37 or 46<t<50:mood='curious'
 if 10.45<t<14 or 37.3<t<40.75 or 50<t<51.6:mood='surprised'
 if 18.67<t<21.5:mood='worried'
 follow=sin(t*1.66)
 # Optical push anchored exactly at the glass
 root=T(x,y,0)@Z(bank+.048*sin(2*t))@Y(yaw*.73)@X(.07*sin(t*1.9))@S(s)
 opts=dict(yaw=.27*yaw if yaw<2 else .27*yaw+.05*follow,pitch=nod,tilt=.084*sin(t*2.34),gaze=(.7*follow,-2*nod),mood=mood,reach=reach,lift=lift,gait=.18+.35*hit(t,12,2),blink=blink,wink=pulse(59,59.15,59.42,59.56,t),wind=1.3+.55*sin(2.86*t))
 # Factor full turns into root so that head and shoulders stay aligned
 if yaw>1.15:
  w=ease(1.15,2.55,yaw)
  opts['yaw']=mix(.27*yaw,.18*follow,w)
  root=T(x,y,0)@Z(bank+.048*sin(2*t))@Y(yaw-opts['yaw'])@X(.07*sin(t*1.9)*(1-w))@S(s)
 glass,palm=actor(b,t,root,**opts)
 px,py,pr=project(glass)
 # The lens transition applies after the perspective pass
 zoom=1+close**6*17
 optics=lens_pass(glass,.222,.027*hit(t,10.36,.49)+.014*hit(t,30.6,.59)+.013*hit(t,56.28,.49))
 flare=(px,py,.51*hit(t,1.51,.23)+.66*hit(t,8.55,.27)+1.19*hit(t,10.12,.141)+.64*hit(t,59.22,.27))
 if 10.45<=t<10.92:flare=(.5,.51,0.)
 diag=pulse(21.14,22.35,28.62,30.4,t)
 planet=track(t,(0,-.22,.59,.78,1,-.55,.26),(2.68,.03,.422,.221,1,-.34,.47),(5.5,.085,.46,.244,1,-.25,.41),(8.3,-.07,.39,.28,1,-.21,.34),(10.45,-.14,.17,.49,1,-.41,.16),
 (11,.64,.84,.76,.31,-.62,.22),(14.2,.38,.85,.56,.08,-.4,.14),(18.9,-.54,.88,.62,.21,.31,.23),(21,-.58,.92,.68,.1,.55,.13),
 (21.6,0,.26,.22,1,.43,.61),(24,.0,.279,.223,1,.27,.75),(29.6,0,.282,.221,1,-.21,.85),(31,-.29,.94,.83,.16,-.52,.11),
 (34.2,-.54,.97,.78,.01,-.29,.14),(38.4,.42,.94,.52,.08,.36,.17),(41.4,.89,1.05,.71,.4,.47,.13),(46,.96,.86,.63,.33,.41,.18),(49,.0,1.51,.69,.11,.1,.09),(54,-.72,1.13,.87,.21,-.31,.18),(56.4,-.23,.65,.695,.8,-.41,.27),(57.6,0,.46,.226,1,-.33,.42),(60,-.11,.39,.28,1,-.27,.36))
 angle=planet[4];axis=planet[5]
 if diag>.01:
  for rad,col in [(.351,'02ffdf'),(.508,'ffb128')]:orbit(b,t,rad,axis,(angle,*planet[:2]),diag,col)
 field=pulse(10.37,10.96,21.27,21.65,t)+pulse(29.82,31.17,55.4,56.65,t)
 lane=pulse(29,31.44,55.5,56.65,t)
 roll=.045*t+.45*sin(t*.38)-.68*ease(9.3,11.7,t)+.6*ease(28,32,t)
 icefield(b,t,seed,lane,field,track(t,(0,-.21),(11,-.75),(16,.13),(21,.63),(30,-.53),(33,.33),(36,-.17),(40,.21),(45,-.32),(48,.03),(53,-.13),(57,.79))[0])
 if 13.1<t<21.22:
  u=ease(13.1,15.72,t);v=ease(19.06,21.27,t)
  pos=palm+np.array([.26+.08*sin(3*t),.52+.064*cos(3*t),.06])
  pos=pos*u+np.array([2.3,1.25,-2])*(1-u)+v*np.array([-.78,.12,3.7])
  r=(.12+.14*ease(15.,16.45,t)-.159*ease(17.45,18.71,t)+1.06*v)
  d(T(*pos)@Y(t*1.57)@Z(t*.76)@S(r*.9,r*1.3,r),'89edff','ice3',5)
  flare=(*project(pos)[:2],.84*hit(t,15.74,.35)+.48*hit(t,18.2,.26))
 eclipse(b,t,21.13,1.09)
 if 36.2<t<56.9:
  mx,my,r=track(t,(36.2,0,.36,.002),(38.49,-.21,.83,.19),(40.69,-.13,.928,.769),(43,.27,.98,.639),(45.2,.36,1.,.702),(47.6,.05,.79,.394),(51,-.148,.48,.33),(53.7,-.39,.65,.36),(56.9,.08,.24,0))
  M=T(mx,my,-.67)@Z(.31*sin(t*.81))@X(.18+.38*cos(.62*t))@Y(t*.69)@S(r)
  if r>.0001:
   d(M,'e6b782','pan',6)
  if t<40:flare=(*project((mx,my,-.67))[:2],.63*hit(t,38.64,.46))
 if 45.85<t<54.7:
  def path(tt):
   return track(tt,(45.85,2.2,.84,-1.),(48.72,.63,1.22,-.1),(50.11,.14,1.04,0),(51.9,-1.24,.38,.07),(53.6,-1.85,.12,-.2))
  point=path(t);size=pulse(45.85,47,52.4,54,t)
  d(T(*point)@Y(t*2)@X(t)@S(.135*size),'ffcb61','ice1',5)
  for i in range(1,48):lighttrail(b,path(t-i*.043),.024*(1-i/49)*size,'ffb433')
  flare=(*project(point)[:2],.48*size+.48*hit(t,50.15,.39))
 return dict(planet=planet[:4],axis=(angle,axis),diagram=diag,roll=roll,optics=optics,flare=flare,zoom=zoom)





