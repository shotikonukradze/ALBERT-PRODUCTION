from clues import *
def listen(t):
 a=ease(78.53,81.12,t)
 b=ease(81.32,83.48,t)
 k=sum(hit(t,v,.054) for v in K)
 z=1.1+.36*a+.31*b
 with tr(268-z*(257-60*a)+k*3,459-(479-21*b)*z+2*k,z):
  hallway(t)
  actor(t,147,738-6*k,1.48,look=.18+.8*ease(79.55,79.96,t),up=-.25+.4*b,blink=bl(t,79.93,81.02,82.72),mood=sequence(t,(0,'concerned'),(79.9,'confused'),(81.71,'confused'),(82.58,'happy')),ang=-5*a+11*b-k*2,arms=(None,(48+15*b,-69-25*a-25*b)),lean=-1-3*k,wet=.51*b)
  glow(333,485,213,202,alpha('ff9141',k*.12))
def rush(t):
 u=t-83.28
 # follow a run down the hall and land at the same closed lock
 steps=min(1,max(0,u/2.82))
 f=steps*(1.25-.25*steps)
 g=ease(85.18,86.3,t)
 h=ease(86.18,87.52,t)
 hold=ease(86.18,86.56,t)
 turn=ease(86.43,87.18,t)
 doubt=ease(88.93,90.03,t)
 z=1+.13*hold+.34*ease(87.42,90.15,t)
 ax=-434+667*f-12*hold
 mx=62*g+4-360*(1-g)
 ay=733
 # camera and floor share the same speed
 with tr(290-z*(ax-70*h)+1.26*sin(12*u)*(1-hold),469-z*(460+9*h),z):
  if ax<226:
   with tr(-783,0):cached(wall,-350,-110,1268,1205,True)
   for i in [-693,-426,-185]:
    box(i,187,131,250,'41233c',8)
    box(i+7,196,117,232,'d78d53',6)
    box(i+12,202,107,222,vert(201,222,'344865','558899'))
    dot(i+59,282,25,25,'bbdcdc');poly('1d3651',(i+12,412),(i+89,298),(i+120,367),(i+120,424),(i+12,424))
  hallway(t)
  walk=pulse(83.15,83.47,85.92,86.28,t)
  reach=pulse(85.1,86.07,86.25,87.31,t)
  tx=-53-14*hold;ty=-69-22*hold
  arm=((-56-28*cos(12*u)*(1-g),ty), (50+30*reach,-61-90*reach+25*cos(12*u)*(1-g)))
  actor(t,ax,ay,1.28,walk=walk,phase=(ax+434)*tau/158,look=.92-1.84*turn,up=-.23-.37*turn,ang=-6*turn+2*sin(t*2),blink=bl(t,84.58,86.42,88.41),mood=sequence(t,(0,'happy'),(86.2,'confused'),(87.61,'curious'),(89,'concerned')),arms=(arm[0] if g<.97 else (tx,ty),arm[1]),lean=6*walk-2*hold,wind=1+walk,wet=.42*doubt)
  if t>85.16:
   q=ease(85.81,86.18,t)
   mom(t,mx,738,1.51,look=.92,up=.34+.34*doubt,talk=speech(t,87.92,89.89),hand=(62+q*((ax+tx*1.28-mx)/1.51-62),-91+q*((ty*1.28-5)/1.51+91)),walk=sin(g*pi))
def whisper(t):
 a=ease(89.87,95.93,t)
 z=1.69+a*3.44
 with tr(261-z*(398-15*a),453-z*(474+23*a),z,-.54+.49*a):
  # keep the filigree and brass edges vector sharp throughout the push
  door(True)
  box(294,404,60,12,vert(404,12,'ffe78e','af6937','59332c'),4)
  dot(332,408,8,8,brass)
  latch(t)
  glow(446,539,194,237,alpha('eb8947',.19-.104*a))
  moths(t,.4)
 box(0,0,540,960,vert(0,902,'0a092097','29173300','19142700','0e0e1b9e'))

