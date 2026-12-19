from night import *
def ask(t):
 u=t-47
 z=1.11+.048*u
 with tr(270-z*260,444-z*490,z):
  view(t,True,False,True,36+8*u)
  box(-40,0,630,842,vert(140,608,'ffdaa600','ffd59073','bf725c4a'))
  p=pulse(47.3,47.88,49,49.8,t)
  actor(t,146,735,1.39,look=.87,up=-.43,blink=bl(t,47.62,49.61),mood=sequence(t,(47,'curious'),(49.21,'confused')),ang=4-8*p,arms=(None,(51+p*30,-59-52*p)),mouth=speech(t,47.32,48.3))
  with tr(387,735,1.96,-2+4*sin(9*u)*pulse(48.32,48.66,49.57,50.12,t)):
   person(0,0,1,0,1)
   for d in [1]:
    v=pulse(48.12,48.78,49.26,50.43,t)
    x=d*(36+25*v);y=-54-47*v
    wave('407668',13,(d*28,-89),(d*44,-48,x,y));dot(x,y,9,9,plum)
def school():
 box(-150,-90,863,1150,vert(25,867,'ca8954','ffda8b','9c5a48'))
 for i in range(12):
  y=481+51*i
  box(-150,y,849,48,vert(y,48,'c67c48','ae5940'))
  for j in range(4):line(229*j-98*(i%2),y,229*j-98*(i%2),y+48,'5a3436',3)
 for j,c in enumerate(['603134','e1a355','68383c','36605a']):
  box(9+6*j,118+6*j,524-12*j,262-12*j,c,7)
 box(16,376,516,14,'813f34',4)
 box(330,370,26,6,'ffffe6',2)
 midnight(269,102,.62,0)
 wave('edebc6d5',2.3,(326,313),(391,191),(464,313),(326,313))
 dot(392,269,68,68,'fff7cf8e',2)
 letters('ა  ბ  გ',151,229,35,'f7e9ca')
 letters('2 + 3 = 5',149,296,25,'f7e9ca')
 for j in range(2):
  x=259+j*26
  box(x,233,3,82,'f6e3b49d')
 for x in [35,245,451]:
  person(x,521,.82,0,x%4);desk(x,551,.87)
 # Four pale footprints and a sun-bleached patch on the floor
 box(182,614,166,95,'ffe19f72',6)
 for x in (191,338):
  for y in (624,702):box(x,y,11,6,'6b3633',2)
 poly('fff2a532',(-100,33),(39,29),(588,716),(302,756))
def desk(x,y,s):
 with tr(x,y,s):
  for d in [-1,1]:box(d*70-6,-114,12,114,'552838',3)
  box(-81,-123,162,89,'854335',5)
  box(-74,-111,148,65,vert(-111,60,'d98541','ba5938'),4)
  box(-87,-129,174,16,'683133',3)
  box(-91,-137,182,15,'ebad59',4)
  box(-38,-144,55,7,teal,2)
  box(-42,-150,58,6,'fce3b0',2)
def missing(t):
 a=ease(50.53,52.95,t);z=1+.31*a
 with tr(270-248*z,480-z*(449+80*a),z):
  cached(school,-150,-90,850,1150)
  person(474,699,1.46,0,3);desk(470,709,1.04)
  actor(t,92,705,1.22,look=.93,up=.73,ang=7,blink=bl(t,51.52),mood='confused',arms=(None,(69,-114)))
  desk(72,705,.98)
  glow(237,552,211,267,'ffe9ab47')
def floorboards():
 box(-300,-250,1360,1540,'462332')
 for i in range(-3,10):
  x=102*i
  box(x,-222,99,1417,grad(x,0,x+99,0,'612f35','9f5238','783334'))
  for j in range(7):
   y=j*186;v=x+39+12*sin(i*39+j*2)
   wave('39132a51',1.5,(v,y),(v+28,y+72,v-41,y+130,v,y+180))
   dot(v+18,y,6,20,'36163240',1)
def negative():
 actor(3.1,286,581,.78,friend=True,shadow=False)
def photo(t):
 a=ease(52.54,56.62,t);z=.91+.7*a
 cached(floorboards,-90,-80,800,1200)
 with tr(270,446,z,-9+12*a):
  with tr(-278,-491):
   box(-34,232,635,496,'28172c76',9)
   box(-47,213,633,493,'ffedc7',4)
   with tr():
    clip(-27,234,592,399)
    box(-27,234,592,399,vert(234,351,'7fc9c4','f9c88b','da8e58'))
    block(-44,321,213,493,0,False);block(256,313,213,493,2,False)
    for i in range(6):person(12+99*i,439,.87,0,i)
    box(-30,455,606,190,'d99357')
    for j in range(4):box(-30,469+49*j,607,7,'874637')
    for x,i in [(27,3),(409,2),(519,1)]:person(x,576,1.14,0,i)
    actor(.53,149,581,.8,shadow=False)
    v=ease(53.26,54.46,t)
    blit(P.plate(negative,202,315,166,297,P.res),202,315,166,297,1-v)
    for j in range(24):
     dot(282+sin(j*23)*v*96,532-(j*93)%183-v*72,2,2,alpha('ffffd9',sin(v*pi)))
    box(-30,227,621,405,'be6e303c')
    for j in range(13):line(43*j,255,43*j+5,600,'fff4b324',.95)
   box(-27,234,592,399,'913e35',2,3)
   for x in [7,524]:
    with tr(x,655,1.79):
     wave(plum,18,(0,0),(12,118,66,316));mitten(0,0)
   poly('fffdeb28',(-14,214),(157,214),(452,704),(362,704))
 glow(103+420*a,287,284,239,'fff6b44f')
def chart():
 box(-35,93,617,774,vert(93,774,'af6740','ffe5a9','ffda8c','d38946'))
 box(-16,112,572,718,'985231',8,4)
 for i in range(22):
  y=132+i*33
  wave('9d5a3839',1.3,(-35,y),(181,y-26,340,y+32,598,y))
 for i in range(5):
  x=i*137-9
  box(x,108,4,725,'a6573033')
  box(x+4,108,3,725,'fff6ae90')
 for w,c in [(44,'a2633c'),(41,'ffeebb'),(36,'5a9997'),(28,'87c7bb'),(2,'b6f7d9')]:
  wave(c,w,(109,98),(73,236,355,249,328,364),(301,487,44,479,136,651),(191,740,339,725,372,850))
 for i in range(7):
  x=i*117-41
  for w,c in [(13,'a96040'),(10,'fdebaf')]:
   wave(c,w,(x,118),(x+185,413,x-138,577,x+29,825))
 for i in range(6):
  y=169+i*114
  for w,c in [(15,'a96040'),(11,'fff2c0')]:wave(c,w,(-20,y),(89,y+92,448,y-44,576,y+10))
 for x,y in [(241,484),(329,356),(153,652)]:
  with tr(x,y,1,-18):
   for j in range(8):box(-27+7*j,-11,6,23,'ab5a38')
 for i in range(90):
  x=7+(i*93)%529;y=146+(i*53)%645
  box(x,y,13,7,'a1543254',1)
 with tr(446,211):
  dot(0,0,37,37,'fdde96');dot(0,0,37,37,'754431',2)
  for i in range(8):
   with tr(0,0,1,45*i):
    poly('704432',(0,0),(0,-48 if i%2==0 else -26),(9,-9))
    poly('c57834',(0,0),(0,-48 if i%2==0 else -26),(-9,-9))
  dot(0,0,6,6,'efe195')
def miniature(t,x,y,i):
 u=t-[60.04,60.62,61.12,61.74,62.3,62.98,63.64][i]
 q=ease(-.09,.55,u);v=ease(.05,.79,u)
 with tr(x,y):
  dot(6,7,51,20,'a05c354c')
  dot(0,1,41+9*v,16+6*v,'9b613e')
  dot(0,0,39+9*v,14+6*v,'70a454' if v>.15 else 'e79d54')
  if q<1:
   with tr(0,0,1-.4*q,0,1-q+.15*hit(u,0,.1)):
    box(-26,-52,52,54,'934431')
    box(-23,-49,44,48,'f5c27a')
    box(11,-72,10,32,'73352d')
    poly('732d30',(-36,-43),(0,-81),(36,-43))
    poly('c64430',(-34,-48),(0,-85),(34,-48))
    box(-8,-23,16,25,'814133',4)
    for d in [-1,1]:box(14*d-5,-39,11,11,'fff0a8',2)
  if v>0:
   for k1 in [1,-1,0]:
    p=ease(.12+.14*abs(k1),.76,u)+.13*hit(u,.78,.12)
    with tr(k1*24,-5,p*(1-.33*abs(k1))):
     line(0,5,0,-31,'663b31',6)
     dot(0,-45,24,35,vert(-86,82,'bcd450','4ba752','1b6554'))
     dot(-8,-57,10,14,'d5ea686b')
   for j in range(13):
    with tr(54*sin(j*86)*v,-90*v-29*cos(j*2.2)*v,1,j*43+v*180):
     dot(0,0,3,6,alpha('ffece1' if j%2 else '699635',sin(v*pi)))
def mapshot(t):
 a=ease(56.31,58.32,t);b=ease(58.68,63.83,t)
 cached(floorboards,-75,-50,678,1100)
 with tr(269+27*sin(t*1.39),460+548*(1-a),.85+.25*a+.19*b,13-24*b):
  with tr(-269,-456):
   h=109+256*a
   with tr():
    clip(-33,466-h,613,h*2)
    cached(chart,-34,92,620,788)
    for i,(x,y) in enumerate([(226,379),(424,434),(132,521),(110,292),(316,539),(213,669),(405,667)]):miniature(t,x,y,i)
   for d in [-1,1]:
    y=466+d*h
    box(-54,y-22,648,44,vert(y-22,44,'ab5e30','ffd489','fae69c','b26742'),16)
    with tr(270+213*d,y-25*d,2,18*d):
     wave(plum,18,(0,0),(65*d,74,144*d,164));mitten(0,0)
 glow(139,264,315,320,'ffe7993c')
def dawning(t):
 a=ease(64.45,67.46,t)
 cached(study,-88,-95,764,1081)
 glow(251,573,418,462,'ffb8567b')
 actor(t,272,826+109*a,2.28+.5*a,look=-.49+.98*ease(64.83,65.26,t),up=.86-1.19*ease(65.64,66.42,t),blink=bl(t,65.73),mood=sequence(t,(0,'thoughtful'),(65.84,'confused')),ang=-4+7*a,wet=.43)
 with tr(272,653+97*a,1,7-11*a):
  box(-202,-80,404,358,'bb763e',4)
  box(-196,-74,392,342,vert(-72,341,'f3c774','d1884c'))
  box(-6,-71,9,343,'ae603a45')
  for d in [-1,1]:
   with tr(193*d,12,2.35):mitten(0,0)

