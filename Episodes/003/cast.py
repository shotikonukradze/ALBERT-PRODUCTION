"""The illustrated Albert. One articulated silhouette for every shot."""
from paint import *
plum='341337';hi='653663';dark='27102f';cream='ffdfaf';gold='ffbe27';teal='0ad2c2'
def bl(t,*times):
 return min(1,sum(hit(t,k,.065) for k in times))
def head(t,look=0,up=0,blink=0,mood='happy',ang=0,mouth=0,friend=False,back=0,wet=0):
 brow,inc,asym,lid,smile,jaw,tilt=blended(emotion,{mood:1} if type(mood)==str else mood,'neutral')
 with tr(0,0,1,ang-tilt*34):
  with tr(-28+3*sin(t*2),-69,1,-8+2*sin(t*3)):
   dot(0,0,36,34,grad(-25,-34,30,22,'77476a',plum,dark),14)
   poly(grad(-37,-22,21,10,'ffed88','ffc51f','f5940b'),(-38,-9),(-11,-38,25,-24,16,19),(38,-18,0,-58,-38,-9))
   wave('ffdf62',1.4,(-36,-11),(-6,-46,30,-21,17,14))
  dot(0,1,72,62,'2e1236')
  dot(0,-1,71.7,61.5,grad(-46,-64,17,50,'6e395e','411b46','30112e'))
  wave('ffdab454',1.4,(-71,-11),(-56,-75,39,-86,66,-23))
  if friend:
   with tr(2,-37,1,6):
    poly(vert(-39,49,'ed9854','b93d36'),(-68,8),(-68,-36,-26,-52,10,-47),(58,-41,76,-18,71,6),(29,-8,-33,-7,-68,8))
    box(-71,-4,146,12,'ab3b36',6);box(-68,-4,135,3,'ffb965',1.4)
    dot(1,-47,9,4,'ad3238')
  if back>.989:return
  with tr(11.6*look+back*52,5-6*up,(1-.058*abs(look))*(1-back*.66),0,1):
   dot(0,1,56.4,46.8,'230d29')
   dot(0,0,55.5,45.8,grad(-22,-30,33,52,'fff0cb','ffe2ba','fbb87e'))
   wave('fff5ce',1.45,(-53,-10),(-49,-44,3,-59,34,-36))
   for side in [-1,1]:
    x=side*22+3.9*look;y=-1-5*up
    glow(side*34+3*look,13,14,8,'fa735868' if friend else 'ff856248')
    h=14*max(.018,lid*(1-blink))
    if h>2.5:
     dot(x,y,9.6,h,vert(y-h,h*2,dark,plum,'5d2c55'))
     dot(x-3.7,y-h*.42,2.85,min(h*.31,3.1),'fff9eb')
     if h>7:dot(x+3.7,y+h*.38,1.37,1.42,'fbe9e1')
     if wet:wave(alpha('fffbef',wet),1.7,(x-6,y+h*.66),(x,y+h*1.14,x+5,y+h*.73))
    else:wave(plum,3.2,(x-9,y+2),(x,y-4,x+9,y+2))
    by=-24-56*brow-6*up+asym*side*36
    wave(plum,3.25,(x-10,by-inc*side*31),(x,by-9,x+10,by+inc*side*31))
    if friend:
     dot(x,y,18.3,18,'fffde211');dot(x,y,18.3,18,'753832',2.35)
     wave('fff2ccbd',1.8,(x-15,y-5),(x-12,y-12,x-6,y-14))
     for j in range(3):dot(x+side*(12+j*4.4),17+(j%2)*3,1.3,1.28,'c4755d')
   if friend:wave('7f4035',2.5,(-5+look*4,-2),(look*4,-5,5+look*4,-2))
   w=13+smile*17
   with tr(3*look,20-2*up):
    gape=mouth*11+jaw*49
    if gape>1.68:
     poly(plum,(-w*.76,-3),(0,-4+smile*39,w*.76,-3),(w*.77,5+gape,-w*.77,5+gape,-w*.76,-3))
     if gape>5:dot(0,gape*.6+1,5.28,2.22,'df7968')
    else:wave(plum,3.3,(-w,-smile*42),(0,smile*64,w,-smile*42))
def mitten(x,y,snap=0,sign=1):
 with tr(x,y,sign,0,1):
  dot(0,0,11.2,11.2,plum)
  dot(-7,-5,5,6,plum)
  if snap>.005:
   line(-3,-4,1-5*snap,-7-15*snap,plum,7.5)
   line(4,-4,5+7*snap,-6-8*snap,plum,7.5)
  wave('8a4d7380',1.3,(-8,-5),(-6,-9,0,-9))
def actor(t,x,y,s=1,walk=0,phase=None,look=0,up=0,blink=0,mood='happy',ang=0,mouth=0,arms=None,lean=0,wind=1,snap=0,friend=False,back=0,sit=0,rot=0,wet=0,shadow=True):
 # Root anchored at soles. Stance takes half a stride and matches floor speed.
 if shadow:sh(x,y,s)
 ph=t*7.36 if phase==None else phase
 breath=2.25*sin(t*3.24)
 bob=-walk*(5*abs(sin(ph))+.72*sin(2*ph))+breath
 fabric='ce6941' if friend else plum
 with tr(x,y,s,rot):
  for i in [-1,1]:
   p=(ph/tau+(.5 if i<0 else 0))%1
   offset=(1-4*p) if p<.5 else (-cos((p-.5)*tau))
   step=walk*32*offset
   ax=i*(21-11*walk);bx=ax+step+sit*(19+i*3);by=-7-19*max(0,-sin(tau*p))*walk-22*sit
   wave(dark if i<0 else plum,18,(i*19,-60+bob*.4),(ax+step*.38+sit*24,-35+min(0,by*.5),bx,by-4))
   with tr(bx,by,1,walk*13*sin(p*tau)+sit*14):
    dot(i*3,0,18,8.45,plum);dot(i*4,4.3,16.8,4.5,dark)
  with tr(0,bob,1,lean):
   poly(grad(-43,-108,50,-38,'e0994a' if friend else '582452',fabric,'994639' if friend else '270e2c'),(-40,-114),(-51,-99,-53,-69,-49,-50),(-28,-42,27,-42,49,-50),(52,-76,49,-105,39,-114))
   wave('efd6af33',1.1,(-46,-53),(-18,-46,33,-49,46,-54))
   if friend:
    for j in range(3):dot(6,-89+j*17,3,3,'ffc967')
   for i in [-1,1]:
    dest=(i*54-i*sin(ph)*22*walk,-61+6*walk*abs(sin(ph))+1.9*sin(t*2+i))
    if arms and arms[(i+1)//2]!=None:dest=arms[(i+1)//2]
    dx,dy=dest;sx=i*39;sy=-97
    elbow=i*(51+abs(dx-sx)*.4),max(-95,(dy+sy)*.5)+5
    if abs(dx)<46:elbow=(i*56,-58)
    wave(dark,18,(sx,sy),(*elbow,dx,dy))
    wave(fabric,16,(sx,sy),(*elbow,dx,dy))
    mitten(dx,dy,snap if i>0 else 0,i)
   c='ffbf49' if friend else teal;d='e27732' if friend else '008d97'
   with tr(20,-110,1,-23-8*wind*sin(t*4)-wind*5):
    w=sin(4*t)*4*wind
    poly(vert(0,48,d,c),(0,0),(24,0),(14,23,22+w,30,16+w,48),(1+w,42),(-5+w,26,9,24,0,0))
    line(2+w,36,16+w,41,'fff8bca6',1.5)
   poly(vert(-127,31,c,d),(-45,-124),(-26,-114,36,-115,44,-125),(45,-111),(27,-96,-24,-97,-44,-109))
   wave(c,6,(-41,-110),(0,-97,41,-112))
   wave('fff4b872',1.5,(-39,-109),(-12,-101,17,-102,39,-111))
   with tr(1+look*2,-177+breath*.38,1,ang+.78*sin(3.2*t)+walk*2.6*sin(ph)):
    head(t,look,up,blink,mood,0,mouth,friend,back,wet)
def book(t,x,y,s,flip=0,angle=0):
 with tr(x,y,s,angle):
  for side in [-1,1]:
   with tr(0,0,side,0,1):
    poly('5f3130',(0,-13),(61,-31),(62,33),(0,49))
    poly('914331',(0,-16),(60,-32),(60,30),(0,46))
    poly('df9344',(1,-19),(54,-39),(55,22),(1,40))
    poly(grad(1,4,55,2,'e3ba81','fff2cd'),(0,-15),(22,-32,57,-32),(57,25),(33,22,0,42))
    for i in range(6):wave('91544785',1,(8,-10+i*7),(24,-20+i*7,49,-22+i*7))
  if flip:
   side=cos(flip*tau)
   poly('fff4cf',(0,-15),(side*27,-53,side*57,-37),(side*57,21),(side*27,16,0,42))
  for side in [-1,1]:mitten(side*55,15,0,side)

