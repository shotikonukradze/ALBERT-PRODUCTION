from lost import *
def calling(t):
 f=ease(86.17,89.14,t)
 with cam(290-78*f,466,1.17+.22*f):
  interior(t,1)
  actor(t,344-169*f,745,1.37,look=-.91+1.71*ease(87.32,88.28,t),up=.56,ang=7*sin(t*2.2),walk=sin(pi*f),phase=6*f,mood='confused',arms=((-54,-70-45*pulse(86.48,86.86,87.38,87.75,t)),None),mouth=say(t,86.57,87.29))
 box(0,0,540,960,alpha('090b1b',1-ease(86.18,86.75,t)))
def desktop():
 box(-378,-115,1303,1285,vert(112,810,'4c273d','a16346','4f3041'))
 for i in range(-3,10):
  y=117*i
  box(-170,y,970,112,vert(y,112,'854b38','633342'))
  for j in range(9):
   a=y+9+j*11
   wave('31173544',1.3,(-126,a),(87,a-13,284,a+19,710,a))
  dot(269+194*sin(i*5),y+45,29,11,'421c3080',2)
def writing(s,x,y,sz,c='3e2b36'):
 # Slight tilt and irregular baseline for notebook ink.
 w=font(sz).measureText(s)
 with tr(x-w/2,y,1,-1.1):
  xx=0
  for j,ch in enumerate(s):
   with tr(xx,.82*sin(31*j),1,1.8*sin(j*48)):
    letters(ch,0,0,sz,c,0,0)
   xx+=font(sz).measureText(ch)
def emblem(x,y,s,ink):
 with tr(x,y,s):
  wave(ink,3,(14,23),(37,10,22,-25,-3,-24),(-32,-23,-31,17,-9,17),(3,18,11,8,4,-3))
  dot(0,-6,3,3,ink)
def binding():
 box(-132,-174,272,368,'2f162f96',16)
 box(-132,-179,264,358,'3b1927',10)
 box(-130,-173,260,349,'dfa455',9)
 ribs(-114,161,236,13,'623241',3)
 box(-131,-181,262,345,grad(-130,0,131,0,'291933','6f302c','963f2b','512330'),9)
 box(-119,-168,235,320,'ce8d49',5,2)
 box(-112,-161,220,305,'d9a568',3,1)
 box(-130,-176,24,339,'321d3095',7)
 for y in [-119,-99,87,107]:box(-132,y,27,6,'c99457',2)
 for x in [-88,88]:
  for y in [-138,119]:dot(x,y,7,7,'cd994a',1.6)
 for r in [44,51]:dot(4,-28,r,r,'e8ae55',1.8)
 emblem(4,-27,1.24,'f3c676')
 for i in range(88):
  x=sin(i*77)*108;y=cos(i*36)*149
  line(x,y,x+4*sin(i),y+8*cos(i*5),'edb57d35',1)
 poly('ab3640',(62,162),(85,162),(85,209),(74,199),(62,209))
def room(t):
 a=ease(89.06,92.32,t)
 b=ease(91.84,93.58,t)
 with cam(214+84*b,439+76*b,1+.22*a+.17*b):
  cached(study,-88,-95,764,1081)
  midnight(169,243,.91,t)
  with tr():
   clip(253,-36,418,620);fabric(290,54+5*sin(1.6*t),1,False);fabric(622,90+6*sin(1.6*t),-1,False)
  actor(t,95+135*a,729,1.29,walk=.8*sin(pi*a),phase=5*a,look=.94-1.76*pulse(89.44,89.93,90.28,91.13,t),up=.61-1.37*ease(91.49,92.2,t),mood=fear(t,91.9,92.71),blink=bl(t,89.72,91.63),ang=4+6*b,arms=(None,(53+28*b,-66-36*b)))
  poly('643441',(291,576),(630,576),(677,649),(220,649))
  for x in [240,499]:box(x,657,22,172,'451e36',4)
  box(220,648,405,28,'392033',5)
  box(220,648,405,6,'be7144',3)
  with tr(366,610,.41,-6,.166):cached(binding,-147,-197,295,420)
  glow(356,587,201,188,'ffbc633c')
  moths(t)
def paper(n):
 box(-144,-196,300,416,'2f162f7d',9)
 box(-148,-207,296,414,'532337',6)
 box(-143,-199,283,401,grad(-143,0,132,0,'905434','efd28f','ffe4a7','e9bf78'),4)
 box(-132,-193,268,387,'8b5932',2,1.4)
 for i in range(15):line(-133,-156+i*23,129,-156+i*23,'904a3c42',.95)
 line(-104,-194,-104,192,'b2402b70',1.4)
 for j in range(6):
  x=-139;y=-151+60*j
  dot(x+8,y,4,5,'5e382f')
  wave('372130',3,(x+8,y),(x-32,y-5,x-24,y+8))
 for i in range(46):dot(sin(i*67)*116,cos(i*31)*175,1.2,1,'91473730')
 if n==0:
  writing('კარი გავაღე.',5,-97,22)
  writing('ჩემი სახლი გაქრა.',5,-51,20)
  writing('ქალაქში მოვხვდი.',5,-5,20)
  for x,d in [(-61,-5),(61,4)]:
   with tr(x,73,.69,d):
    if x<0:
     wave('694638',3,(-35,36),(-35,-15),(0,-54),(35,-15),(35,36),(-35,36))
     box(-10,4,20,32,'734733',2,2)
     dot(0,-12,9,9,'743933',2)
    else:
     wave('694638',3,(-30,37),(-19,-37),(32,-37),(42,37))
     wave('694638',3,(4,-35),(4,12),(25,12),(25,-36))
  wave('7e3934',2,(-20,65),(15,65),(7,59))
  writing('ალბერტი',39,149,18)
  emblem(-31,141,.41,'713936')
  letters('2023',68,-160,17,'86342b')
 else:
  writing('ალბერტ,',3,-90,23)
  writing('თუ ნიკა ისევ მოვა',3,-22,20)
  writing('შენს წასაყვანად,',3,15,20)
  writing('ამჯერად',4,78,23,'812c2a')
  writing('არ გაჰყვე.',4,120,24,'812c2a')
  wave('9d4233',1.8,(-73,131),(-28,120,28,131,80,123))
def leaf(p):
 # A bent sheet crosses the lens, carrying its own cast shadow.
 if p<=0 or p>=1:return
 x=142-319*p;bow=68*sin(p*pi)
 glow(x+12,0,63,221,'37192577')
 poly(grad(x-128,0,x+26,0,'ba804e','ffe9ad','f3c57d','bc8149'),(-155,-196),(x,-197-bow*.33),(x+bow,0,x,195-bow*.21),(-156,196))
 for i in range(13):
  y=-167+i*28
  wave('89644749',1,(-151,y),(x-58,y-13,x+bow*.36,y-bow*.27))
def bookshot(t):
 a=ease(93.28,95.31,t);flip=ease(95.02,95.89,t)
 entry=ease(95.72,99.3,t)
 date=ease(103.17,105.45,t)
 late=t>=111
 v=ease(111.41,112.83,t) if late else flip
 z=1.14+.34*a+.16*entry+1.01*date
 y=490+136*entry+246*date-108*ease(98,101.8,t)
 x=264-129*date+6*sin(t)
 if late:
  x=269+4*sin(t);z=1.24+.68*ease(112.46,119.6,t);y=465-99*ease(115.47,119.65,t)
 cached(desktop,-160,-75,877,1150)
 with tr(x,y,z,-11*(1-a)+4.4-8*date if not late else -4+6*v):
  if not flip:cached(binding,-147,-197,295,420)
  else:
   n=1 if late and v>.01 else 0
   cached(paper,-175,-218,340,450,n)
   with tr(-178,0,-1,0,1):
    box(0,-195,275,392,grad(0,0,277,0,'ab6b44','f7dd9c','fff2b3'),4)
    for i in range(15):box(0,-156+23*i,260,1,'96513851')
   if not late and v<1:
    with tr(-141,0,cos(v*pi),0,1):
     with tr(141,0):cached(binding,-147,-197,295,420)
   if late:leaf(v)
   if not late and date>0:
    with tr(67,-166,ease(104.59,105.29,t)):
     dot(0,0,36,16,'ab3830',1.42)
  for i in [-1,1]:
   with tr(134*i,99+6*sin(2*t+i),1.32):
    line(3,0,99*i,268,plum,20);mitten(0,0)
 glow(135+111*sin(t*.96),317,419,388,'ffc76132')
 dust(t,18,.63)
def inkmatch(t):
 a=ease(107.36,109.31,t)
 b=ease(109.49,111.37,t)
 cached(desktop,-160,-75,877,1150)
 with tr(235+3*sin(t*1.37),327+29*b+2.9*cos(t*1.37),1.33,-7):
  cached(paper,-175,-218,340,450,0)
 with tr(549-265*a+4.1*cos(t*1.85),644+3.5*sin(t*1.85),1.27,11-6*a+.65*sin(t*2.21)):
  box(-132,-94,264,212,'255664',6)
  box(-127,-88,254,193,'338d90',5)
  box(-99,-60,198,102,'ffdf9d',3)
  letters('2026',0,-36,14,'66413a')
  writing('ალბერტი',22,9,22);emblem(-61,-1,.56,'713936')
  with tr(102,74,1.41):
   line(0,0,81,175,plum,21);mitten(0,0)
 glow(251,540,213,174,alpha('ffcd62',.39*a))
 dust(t,18,.62)
def shock(t):
 a=ease(119.51,122.91,t);flinch=ease(122.82,123.17,t)
 with cam(246+24*a,427,1.01+.5*a):
  cached(study,-88,-95,764,1081)
  actor(t,260-7*flinch,827,2.11,look=.19-1.1*ease(120.09,120.82,t),up=-.8+1.18*ease(119.89,120.53,t),ang=5-13*a,blink=bl(t,120.03,122.91),mood=sequence(t,(0,'confused'),(120.32,'concerned'),(122.72,'shocked')),wet=.76,back=0,wind=.35)
  with tr(258,727+104*a,1.05,-8+18*a):
   for j in [-1,1]:
    with tr(112*j,0,.84,8*j):
     cached(binding,-147,-197,295,420)
     with tr(93*j,-55,2.1):mitten(0,0)
  glow(237,546,223,191,'ffb65039')
 box(0,0,540,960,alpha('13102d',.22*a))
def slammed(t):
 a=ease(122.18,122.91,t)
 k=hit(t,122.94,.053)
 with cam(354+15*a,467,1.42+.57*a):
  interior(t,1-a,3.3*k)
  box(0,0,641,920,alpha('0c0a20',.44*a))

