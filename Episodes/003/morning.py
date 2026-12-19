from city import *
def clock(x,y,s,t):
 with tr(x,y,s):
  dot(3,5,66,66,'391d3742');dot(0,0,66,66,'43253b');dot(0,0,62,62,'c7894c');dot(0,0,59,59,'ffe7ae')
  dot(0,0,53,53,vert(-54,107,'fff4d6','ffe3b2'))
  for i in range(60):
   with tr(0,0,1,i*6):line(0,-52,0,-47 if i%5 else -43,'733c38',1.2 if i%5 else 3)
  for i in range(1,13):
   a=i*tau/12;letters(str(i),35*sin(a),-35*cos(a)+4,10,'733f36')
  for angle,len1,w,c in [(250,25,5,plum),(47,37,3.6,plum),(120+6*t,43,2,'c24429')]:
   with tr(0,0,1,angle):line(0,6,0,-len1,c,w)
  dot(0,0,5,5,'ad4b2c');dot(0,0,2,2,'ffdc8c')
def snap(t,x,y,restart=False):
 if t<-.2 or t>2.41:return
 c='ffdc7c' if restart else 'a4fff8'
 for j in range(8):
  a=j*tau/8+1.2;d=12+69*ease(-.065,.35,t)
  line(x+d*cos(a),y+d*sin(a),x+1.3*d*cos(a),y+1.3*d*sin(a),alpha('ffea98',pulse(-.12,0,.12,.32,t)),3.8)
 glow(x,y,188,201,alpha(c,.94*hit(t,.08,.14)))
 for j in range(3):
  u=t-.094*j
  if u<=0:continue
  r=40+u*362+u*u*95
  dot(x,y,r,r,alpha(c,.15*(1-ease(.55,1.5,t))),29)
  dot(x,y,r,r,alpha(c,.92*(1-ease(.84,1.55,t))),4-j)
  if j==0:
   for k1 in range(48):
    with tr(x,y,1,k1*7.5-.95*t):
     line(0,-r-3,0,-r-13-14*(k1%4==0),alpha('fff5c2',pulse(0,.16,.87,1.33,t)),2.2)
def bed(t):
 a=world(t,.42);stand=ease(.58,1.86,t);lift=ease(1.68,3.15,t);u=t-3.46
 z=1+.18*ease(0,3.3,t)-.19*ease(3.46,5.61,t)
 with tr(266-51*ease(3.6,5.88,t),438,z):
  with tr(-253,-446):
   box(-90,-10,800,990,grad(-10,330,504,516,'ac593e','efaa67','ffd08c'))
   for j in range(-2,18):
    line(30*j,-5,30*j,820,'78362a1f',2)
   box(138,42,420,472,'7d3d32',13)
   with tr(150,54):
    clip(0,0,398,433)
    with tr(-16,-25,.65):
     avenue(a,380)
     for j in range(3):swallow(595-a*121-j*152,252+49*j+15*sin(a),1.3-j*.24,a+j)
   for xx in [138,330,544]:box(xx,50,15,451,'f6cf96',2);box(xx,50,6,451,'fff3c3')
   box(145,225,410,12,'ffe7a7')
   box(115,487,465,25,'884635',6);box(112,483,476,13,'ffd89d',4)
   for j in range(6):
    x=119+j*12;d=8*sin(2.53*a+j*.19)
    poly(grad(x,0,x+30,0,'a24c397f','ffeaadea'),(x,17),(x+23,17),(x-21,210,x+41+d,326,x+10+d,464-j*5),(x-4+d,477-j*5),(x+23+d,350,x-36,210,x,17))
   box(93,20,514,9,'713235',3)
   clock(60,229,.96,world(t,.29))
   pot(476,483,.83,a)
   poly('fff9ab3b',(219,56),(390,56),(22,793),(-190,780))
   poly('fff9ce34',(409,56),(480,56),(151,751),(82,751))
   box(-41,460,184,326,'642b34',31);box(-30,484,141,284,'ad5441',26)
   box(-46,629,644,330,vert(629,311,'ffebbc','ad613e'),30)
   with tr(130,611,1,-15):box(-146,-59,287,122,vert(-55,142,'ffedbe','d8996d'),50)
   h=hit(t,3.456,.09);p=hit(t,3.28,.126)
   with tr(154+72*stand,543-90*stand,1.42,-69*(1-stand)):
    actor(t,0,177,1,look=.13+.56*lift,up=.08+.29*ease(3.6,5.1,t),blink=max(1-ease(.36,.86,t),bl(t,1.11,3.49,5.34)),mood=sequence(t,(0,'neutral'),(1.57,'happy'),(2.75,'curious'),(3.64,'surprised'),(5.21,'confused')),arms=((-61,-76-34*stand),(53+46*lift-10*p,-68-78*lift-16*p+10*h)),snap=lift*pulse(2.68,3,3.56,3.79,t),shadow=False)
   poly(grad(220,586,220,901,'77b8a3','347272','244a54'),(-99,603),(-10,566,170,603,217,622),(323,656,424,570,698,639),(710,1020),(-100,1010))
   for j in range(8):wave('eada9b63',2.4,(-99,611+24*j),(105,560+24*j,172,664+24*j,340,628+24*j),(497,586+24*j,672,658+24*j))
   for j in range(12):wave('17375347',1,(54*j,636),(54*j-35,710,54*j+18,838,54*j-7,985))
   glow(446,150,266,379,'fff5be9e')
   snap(u,366,493)
def birds(t):
 q=world(t,.65);offset=t-(6 if t<30 else 64.64)
 sky(q,-28*offset)
 skyline(713,-26*offset,692,1.45)
 skyline(214,-47*offset,828,1.58,1)
 for j in range(-1,3):
  x=283*j-52*offset;block(x,284,270+j*43,1000,j)
 glow(283,286,434,582,'ffd89077')
 flock(q,47*offset-44)
 if t>60:
  dt=t-64.63
  r=max(12,76+dt*565)
  dot(241,748,r,r,'ffcf693a',47)
  dot(241,748,r-9,r-9,'ffe2a29b',5)
  dot(241,748,r*.89,r*.89,'fff3c14c',2)
  glow(248,602,652,714,alpha('ffb148',.43*hit(dt,.61,.4)))
 with tr(0,0):
  for xx in [-46,543]:
   line(xx-46*offset,5,xx-76*offset,961,'5a2e3d',32)
 wave('473147',3,(-70,548-offset*14),(286,633-offset*15,605,486-offset*17))
def traffic(t):
 q=world(t,.85);p=(t-(8.7 if t<40 else 68.12))
 with tr(264,586,1.06+.067*p):
  with tr(-270,-580):avenue(q,36+69*p)
 if t>60:
  clock(436-69*p,228,.84,world(t,.29))
  for j in range(4):swallow(100+j*103+135*p,154+28*j-53*p,.75+j*.15,q+j)
def cup(x,y,s,coffee=0,col='188686'):
 with tr(x,y,s):
  dot(2,4,76,13,'472e394f');dot(0,-2,73,12,'ffebb7');dot(0,-5,64,7,'d9ac78')
  dot(53,-43,24,22,col,10);dot(52,-42,20,17,'ffe7a3',2)
  poly(grad(-55,0,55,0,'125364',col,'75b9a4'),(-55,-69),(-51,-5,-32,-3,0,-3),(41,-3,54,-30,55,-69))
  dot(0,-68,55,11,'ffedb7');dot(0,-68,50,8,'592e2a')
  dot(0,-68,45,6,'995035');dot(0,-68,39,5,'4b2226')
  wave('ffedb7',2,(-49,-49),(-37,-38,40,-38,50,-48))
  for i in range(6):
   with tr(-28+11*i,-26-abs(2.5-i)*2,.34,45):box(-6,-6,12,12,'f6c571')
  if coffee:
   dot(0,-68,9+26*coffee,2+4*coffee,alpha('ffe090',1-coffee),1.7)
def drop(x,y,s):
 with tr(x,y,s):
  poly(grad(-13,-7,16,5,'5a2431','a9512c','ed9a42'),(2,-31),(3,-17,16,-10,14,1),(10,22,-16,19,-14,-2),(-12,-15,-4,-18,2,-31))
  wave('ffeabe',2.2,(6,-8),(14,-1,8,6))
def coffee(t):
 later=t>60;d=t-66.61 if later else t-10.6
 flow=max(0,t-66.67)
 with tr(278-23*d,510,1.21-.097*d):
  with tr(-270,-505):
   sky(4,0);skyline(123,0,590,1.63)
   box(-130,0,866,784,'fff2ca51')
   for xx in [86,444]:box(xx,0,23,708,'683f3a');box(xx+18,0,9,708,'ffda9b')
   box(-140,409,860,21,'844e48');box(-140,413,860,4,'fdca8e')
   pot(463,645,1.54,world(t))
   box(-121,620,847,462,vert(620,316,'f6af66','9d533a'))
   for j in range(10):line(-122,631+j*28,700,631+j*28,'4f253844',1.4)
   # The ceramic pot is arrested in mid pour. Its last suspended drops fall on release.
   with tr(118,244,1,-21*ease(.46,1.5,flow)):
    wave('633d3a',20,(-85,-52),(-205,-78,-176,68,-88,42))
    poly('276666',(47,-30),(104,-22,85,50,155,66),(161,76),(82,86,42,37,27,18))
    poly(grad(-107,-10,91,39,'193d54','198083','68b9a0'),(-70,-74),(-129,42,-102,79,-65,86),(1,98,80,92,88,73),(110,25,88,-5,67,-74))
    dot(0,-73,70,16,'346264')
    dot(0,-89,17,13,gold);wave('fed296',3,(-90,28),(8,56,92,26))
    for j in range(-3,4):dot(j*21,6,5,8,'ffcd72')
   cup(271,688,2.08,(flow*3)%1 if flow<.98 else 0)
   for j,y in enumerate([490,420,341]):
    u=max(0,flow-.08*j);yy=y+540*u*u
    if yy<547:drop(270+[5,-2,2][j],yy,[1.29,.68,.86][j])
   for j in range(3):
    v=(flow-.32-.171*j)*3
    if 0<v<1:
     for sign in [-1,1]:drop(270+sign*(9+47*v),543-108*v*(1-v),.31*(1-v))
   if flow>.72:
    for i in range(3):
     z=flow+i*2;wave('fffbe691',3,(247+24*i,533),(193+24*i,455,337+54*sin(z*4),465,252+22*i,376))
   glow(412,200,256,424,'fff6c092')
def walk(t):
 u=t-12.88
 x=143+102*ease(0,4.66,u)
 step=(u*.867+.11)
 z=1.05-.146*hit(t,15.3,1.97)
 with tr(243,537,z):
  with tr(-242,-570):
   pan=152*u-x+180
   avenue(4.35,pan)
   for xx in [496,956,1207]:person(xx-pan,830,1.53,xx,round(xx))
   actor(t,x,831,1.37,walk=1,phase=step*tau,look=.61+.28*sin(3*u),up=.21+.65*hit(t,17.86,.63),mood=sequence(t,(13,'curious'),(15.54,'happy'),(16.3,'excited'),(17.15,'happy')),blink=bl(t,13.62,15.18,16.63,18.32),lean=3,wind=1.8)
   for xx in [1290]:
    lamp(xx-pan*1.31,990,2.24)
   clock(1104-pan,342,1.15,3.73)
   foliage(210-1.52*pan,967,2.2,821)
   foliage(1373-1.52*pan,976,2.29,41)
def bench(x,y,s):
 with tr(x,y,s):
  for j in [-1,1]:box(153*j,-105,12,111,'353242',4)
  for j in range(5):
   box(-189,-121+j*19,378,17,vert(-121+19*j,17,'f2ab60','af5f36'),4)
   for sign in [-1,1]:dot(sign*160,-112+j*19,2,2,'55343a')
  box(-193,-30,386,13,'743731',5);box(-194,-35,388,8,'e59a50',3)
def reading(t):
 u=t-18.99
 with tr(270,506,.94+.07*u):
  with tr(-258,-495):
   sky(4,-10*u);skyline(42,0,501,1.24);skyline(70,-12*u,555,1.14,1)
   box(-150,541,860,492,vert(541,369,'d4b26f','9d6b58'))
   for j in range(5):foliage(145*j-30-8*u,401,1.66,j+14)
   box(396,218,19,409,'353344');clock(408-3*u,252,1.42,3.73)
   bench(266,748,1.48)
   actor(t,245,744,1.63,sit=1,look=.36*sin(9*u)+.6*hit(t,22.52,.25),up=-.76+1.15*hit(t,22.52,.39),ang=3*sin(3*t),mood='happy',blink=bl(t,19.7,21.39,22.74),arms=((-47,-55),(53,-57)),shadow=False)
   book(t,245,603,1.68,(t-19)*1.62,2*sin(u*4))
   for i in range(4):
    box(32,669-i*18,89,18,['803438','205060','9d5032','51754a'][i],3)
    box(39,672-i*18,78,10,'ffe7b7',2)
   glow(406,115,323,375,'ffdb8e72')
   foliage(-26-16*u,829,1.58,2)
def overhead(t):
 u=ease(22.87,27.59,t)
 with tr(270,467,1.63-1.09*u,18-31*u):
  box(-1100,-1500,2200,3000,grad(-520,-100,520,50,'504561','98828b','706478'))
  for i in range(-13,14):box(-4,126*i-31,8,62,'ffe4a987',3)
  for j in [-1,1]:
   with tr(j*385,0):
    box(-8,-1500,17,3000,'ebb467');box(9 if j>0 else -400,-1500,391,3000,'da9b73')
  for i in range(9):box(-349+i*84,363,49,132,'ffe0bfac',3)
  for j in [-1,1]:
   for k1 in [-1,0,1]:
    with tr(j*246,534*k1-58*j,1,90*(j-1)):
     box(-87,-123,201,363,'37233f5e',52)
     box(-94,-191,190,369,['bf6547','e8aa49','279487'][k1+1],38)
     box(-88,-111,174,231,'253953',41)
     box(-75,-51,150,136,['c66c46','edb250','309e8f'][k1+1],14)
     for sign in [-1,1]:
      box(68*sign-14,-182,30,14,'ffe7b6',5);box(64*sign-14,154,30,11,'b93125',5)
     line(-78,-145,78,-145,'ffe8ca67',3)
  with tr(0,12,1.12,-23):
   dot(6,0,78,166,'31183360')
   actor(t,0,141,1,look=-.3+.57*sin(t),up=.38,mood='happy',blink=max(bl(t,23.3),pulse(24.29,24.83,26.8,27.36,t)),arms=((-88,-125),(87,-122)),shadow=False)
  for j in [-1,1]:
   for i in range(-3,4):foliage(492*j,299*i,1.54,i)
  poly('38234d48',(-1200,-481),(815,-972),(844,-182),(-1160,241))
  glow(-71,145,443,732,'fff59e45')

