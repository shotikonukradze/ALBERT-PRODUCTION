from vault import *
def overcoat(t,walk,phase,light):
 # A familiar head and scarf, taller posture, silver temples and a pocket watch.
 step=sin(phase)
 for i in [-1,1]:
  x=i*(21+22*step*walk);y=-6-15*max(0,i*cos(phase))*walk
  wave(plum,23,(i*19,-98),(i*23,-46,x,y))
  dot(x+i*6,y,20,9,'211426')
 with tr(0,2*sin(2.7*t)-5*abs(cos(phase))*walk,1,-1.4*walk):
  poly(grad(-64,-135,61,-132,'241a3c','553556','382745','211833'),(-44,-181),(-62,-172,-52,-83,-69,-48),(-10,-37,17,-33,65,-48),(53,-85,65,-168,44,-181))
  for d in [-1,1]:
   with tr(0,0,d,0,1):
    poly('69415a',(39,-178),(50,-153),(35,-144),(43,-135),(1,-91))
    line(3,-43,8,-132,'8b5664',1.4)
    x=63-15*d*step*walk;y=-74+5*d*step*walk
    wave('2b1734',25,(45,-156),(67,-121,x,y))
    wave('493052',20,(45,-156),(67,-121,x,y))
    box(x-11,y-9,22,6,'b67c50',2);mitten(x,y)
  for j in range(3):dot(4,-112+22*j,3,3,brass)
  wave('dc9653',1.7,(7,-112),(17,-81,34,-93,38,-103))
  with tr(37,-97,1,5*sin(2.4*t)):
   dot(0,12,11,11,brass);dot(0,12,8,8,milk)
   with tr(0,12,1,drive(t)*32):line(0,0,0,-7,ink,1.2)
  with tr(-28,-184,1,8+4*sin(t*2)):
   poly(vert(0,81,'00a9a6','055464'),(-13,0),(18,0),(14,51,-6,76),(-10,65),(-18,76),(-28,62,-8,18,-13,0))
   line(-18,57,1,61,teal,3)
  poly(grad(-51,-169,53,-170,'027a85',teal,'00616c'),(-53,-197),(-30,-179,23,-179,50,-197),(55,-171),(38,-155,-26,-148,-52,-168))
  wave('84f6d2',3,(-47,-181),(-27,-167,24,-161,48,-178))
  # Reuse the official face, with narrow silver markings only on the outer hair.
  with tr(-2,-238+1.42*sin(t*1.73),1.035,4-6*ease(101.3,106.41,t)):
   head(t,-.52+.86*ease(101.39,102.74,t)-.68*ease(105.67,106.76,t),-.49+.37*ease(104,105.25,t),bl(t,101.14,104.75,107.77),sequence(t,(0,'serious'),(103.53,'thoughtful'),(107,'concerned')),wet=.46)
   for i in [-1,1]:
    with tr(0,0,i,0,1):
     poly('afa7ab',(62,-19),(75,-6,68,19,57,28),(64,7,59,2,62,-19))
     wave('f6d8ac',1.5,(65,-8),(67,0,62,14))
     wave('aa65557a',1.14,(i*0+13,18),(20,23,29,20))
   wave('fbdaab6b',1.37,(-18,-35),(-1,-39,16,-34))
   wave('8d574451',1.1,(-13,-31),(0,-35,13,-31))
   # rim light on the shaded silhouette
   wave(alpha('ffcb78',.76*light),2.2,(35,-52),(56,-41,68,-26,70,-6))
def auditorium():
 box(-115,-155,800,1270,vert(-80,1100,'080c20','222346','12172b','091120'))
 for j in range(4):
  r=316-58*j
  box(270-r,18+78*j,r*2,892-97*j,'0e1024',r*.86)
  box(270-r,18+78*j,r*2,892-97*j,'45324a',r*.86,8)
  for i in [-1,1]:
   x=270+i*r
   box(x-11,231+35*j,22,610,grad(x-11,0,x+11,0,'12152c','453044','241f39'))
   box(x-21,234+39*j,42,12,'795048',4)
 box(-92,738,774,416,vert(738,369,'41314b','161832','090c1f'))
 for j in range(11):line(270+j*44-220,738,270+j*181-905,1121,'c7957a35',2)
 for j in range(12):line(-120,744+j*j*3,691,744+j*j*3,'bd8e7233',2)
def future(t):
 forward=ease(99.61,102.53,t)
 z=1.02+.17*ease(96,99.56,t)+ .74*ease(99.96,103.38,t)-.85*ease(105.68,108.72,t)
 litup=ease(100.56,102.79,t)
 rim=ease(98.76,101.9,t)
 x=280-16*forward+2.5*sin(t*2.7);y=740+58*forward;s=1.03+.53*forward
 cy=485-93*ease(99.63,103.39,t)+100*ease(105.66,108.7,t)
 with cam(268+4*sin((t-96)*.79),cy,z):
  cached(auditorium,-92,-139,767,1225)
  with tr(269,384,2.58):
   cached(dial,-78,-78,156,156,1);hands(1,t,19)
  for i in [-1,1]:
   for j in range(4):
    with tr(270+i*(213+11*sin(j)),154+j*143,.87):
     cached(dial,-78,-78,156,156,j%3);hands(j%3,t,j*5+i)
  box(-72,0,710,735,vert(85,634,'0e10269f','080d23c9','110c1ff3'))
  glow(275,430,279,403,alpha('79c8e8',.49+.29*rim))
  with tr(501+20*sin(t*1.4),56,1,23):
   poly(vert(-80,970,'ebc87900',alpha('fbb668',.46*rim),'fbaf4d00'),(-34,-97),(18,-97),(243,897),(-186,897))
  dot(x-27,y,123,14,'07081ad8')
  glow(266,780,280,86,alpha('ffc474',.59*rim))
  for j in range(14):
   with tr(270,778,1,0,.175):
    with tr(0,0,1,25.714*j+drive(t)*1.6):
     line(0,-149,0,-181,'ffc76f77',4)
  with tr(x,y,s):
   # Multiply the character into darkness without replacing the silhouette.
   f=.018+.982*litup
   cf=k.ColorFilters.Matrix([f,0,0,0,0.019*(1-litup),0,f,0,0,0.026*(1-litup),0,0,f,0,.071*(1-litup),0,0,0,1,0])
   canvas().saveLayer(rect(-132,-391,264,431),k.Paint(ColorFilter=cf))
   overcoat(t,sin(pi*forward),forward*10.4,litup)
   canvas().restore()
   wave(alpha('72bcde',.48*(1-litup)),1.53,(-74,-239),(-73,-255,-68,-269,-52,-282))
   wave(alpha('e8b671',.73*rim),1.4,(66,-260),(83,-226,65,-198,51,-195))
  glow(406,349,183,334,alpha('ffbb69',.20*rim))
  if z<1.85:
   for i in [-1,1]:
    actor(t,270+i*(206+138*(z-1)),931,1.37,friend=i>0,back=1,ang=-6*i,wind=1.4)
  dust(t,38,.84)
  glow(150,230,198,246,alpha('f5c477',.14*hit(t,105.54,.31)))
 box(0,0,540,960,alpha('040719',.38*(1-rim)))

