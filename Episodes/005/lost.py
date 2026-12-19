from stage import *
def ghostpark(i):
 with tr():
  foliage(196,504,1.24,821+i)
  foliage(315,496,1.19,904+i)
  bench(290,592,.72)
  line(167,602,185,432,'96534e',6);line(185,432,214,601,'99574e',6)
  line(185,432,311,432,'9e6952',7)
  line(311,432,338,601,'985049',6);line(311,432,287,599,'97544c',6)
  box(111,354,332,252,vert(354,252,'12264400','14264777','12193ca6'))
def homes(i):
 villa(False,i==1)
 if i not in (0,1):
  box(254,488,32,32,'342640',10)
  letters(str(7+i),270,510,14,milk)
 if i!=1:
  for j in range(12):
   x=196+13*j
   line(x,330-abs(x-270)*.6,x+10,338-abs(x-270)*.6,'553049',2)
def silhouette(t):
 with tr():
  clip(211,355,118,101,16)
  box(211,355,118,101,vert(355,101,'d98443','fcdfa2'))
  glow(250,393,87,69,'ffeea07e')
  w=ease(53.18,54.3,t)
  with tr(270,458+87*(1-w),.421):
   poly('2e2137',(-51,0),(-48,-110,-37,-124,2,-124),(44,-124,51,-96,52,0))
   dot(0,-125,67,66,'291e34')
   wave('74444a',3,(-65,-139),(-54,-200,13,-199,36,-177))
   with tr(-42,-69,1,-19+21*sin((t-54.3)*6.84)):
    wave('271a33',17,(0,0),(-30,-13,-33,-87))
    with tr(-33,-93,1.26):mitten(0,0)
  for x in [210,318]:box(x,354,11,108,'772f44')
  poly('fff6cc1b',(233,350),(271,350),(243,456),(215,456))
 box(201,455,138,8,'6c5062',2)
 glow(266,393,176,118,'ffb2522b')
def change(t,i,q,energy,nightwave=False):
 # A level front unwrites the facade, then draws several streets in reverse.
 if q<1:
  with tr():
   clip(100,125,340,492-441*q)
   cached(ghostpark,100,330,340,290,i)
   with tr(244,435,1,12*sin(t*3.1+i)):
    for x in [-16,16]:line(x,0,x,116,'313047',2.9)
    box(-23,115,46,9,'6d4350',2)
 if q>0:
  with tr():
   clip(110,616-q*455,320,460*q+2)
   cached(homes,107,159,329,464,i)
   if nightwave:silhouette(t)
   elif energy>0:
    for x in [199,313]:
     box(x,508,25,50,alpha('ffca83',.67*energy),3)
     glow(x+13,536,62,82,alpha('ff983d',energy*.5))
 if 0<q<1:
  y=616-442*q
  e=sin(pi*q)**.54
  c='f7b775' if i%2==0 else '7ae1ed'
  glow(270,y,248,104,alpha(c,e*.87))
  glow(270,y,181,12,alpha('f9ffe2',e))
  for j in [-1,1]:
   with tr(270,y,j,0,1):
    wave(alpha('ffda97' if i%2==0 else 'c1faff',.82*e),2.2,(-147,-5),(33,-106,157,64,101,95),(68,123,49,80,79,63))
    for h in range(11):
     with tr(106*cos(h*1.18+q*6),-48*sin(h*1.18+q*6),1,q*290+43*h):
      dot(0,0,3.2,8.3,alpha(c,e*.9))
  for k1 in range(37):
   x=270+sin(k1*61+q*3.4)*(131+30*cos(k1*61))
   v=y+63*sin(k1*2+q*7)
   r=1.3+2*sin(k1)**2
   with tr(x,v,1,39*k1+q*255):box(-r,-3*r,r*2,6*r,alpha(milk if k1%3 else c,e*.76),1)
  wave(alpha(c,e),2,(145,593),(145,328),(270,194),(395,328),(395,593))
def away(t):
 zoom=ease(52.29,55.81,t)
 rec=ease(57.44,60.3,t)
 z=1+.07*ease(51.17,52.59,t)+2.49*zoom-2.41*rec+.1*ease(61,63,t)
 power=1-.71*hit(t,59.805,.05)-ease(59.97,60.16,t)
 q=1-ease(60.19,61.82,t)
 with cam(270+11*sin(t*.7),478-74*zoom+89*rec,z):
  distant(t,0)
  cached(backdrop,-190,94,910,1020,False,True,True)
  change(t,1,q,0,True)
  lamps(381,634,1,power,-1);lamps(42,724,1.44,0)
  haze(t)
  if t<52.83:
   actor(t,68-216*ease(51.13,52.83,t),973,1.73,back=1,ang=5*sin(t*2.1))
  if t>61.17:
   actor(t,-179+274*ease(61.17,63.03,t),957,1.4,back=1)
 box(0,0,540,960,alpha('060d28',hit(t,60.19,.21)*.66))
def vanished(t):
 a=ease(64.63,65.69,t)
 f=ease(66.61,67.92,t)
 with cam(201+125*a+54*f,475,1.34-.25*a):
  distant(t,0)
  cached(backdrop,-190,94,910,1020,False,True,True)
  change(t,1,0,0)
  lamps(381,634,1,0,-1)
  haze(t)
  actor(t,175+62*f,729,1.33,walk=sin(pi*f),phase=3*f,ang=6-9*a,look=.95,up=.41,blink=bl(t,64.36,66.36),mood='confused',mouth=say(t,63.11,64.99),arms=(( -55-26*(1-a),-61-36*(1-a)),(54+21*(1-a),-81-41*(1-a))),wet=.78)
  actor(t,372+106*f,721,1.34,walk=sin(pi*f),phase=5*f,friend=True,look=-.94+1.87*f,ang=-4,up=0,mood='serious',blink=bl(t,63.61,65.31),mouth=say(t,65.45,67.49),arms=((-55-21*f,-64-42*f),None))
def emptybed():
 box(-570,592,2160,512,vert(592,452,'4a5262','303659','121830'))
 for j in range(20):
  y=602+11*j+j*j
  for i in range(33):box(-514+i*61+(j%2)*31,y,56,4+.48*j,'92b4e529',2)
 for y in [602,622,635]:line(-531,y,1371,y,'19243d',4)
def lots(t,ox):
 distant(t,0,ox*.18)
 with tr(ox,0):
  cached(emptybed,-558,592,2020,512)
  for i in range(-3,6):
   x=317*i
   if x+ox>561 or x+ox< -606:continue
   q=ease(73.46+abs(i)*.87,75.77+abs(i)*.91,t)
   energy=sin(q*pi)**.64
   with tr(x,0):
    change(t,i,q,energy)
    glow(260,613,154,83,alpha('61d7f4',energy*.49))
  for i in range(-2,4):
   x=317*i+413
   if i!=0 and -90<x+ox<623:lamps(x,647,1.13,0,-1)
 haze(t)
taps=[71.89,72.32,72.83]
def parkway(t):
 a=ease(67.73,70.9,t);b=ease(70.72,71.84,t)
 ox=303*(1-a)
 z=1.04+b*1.03
 with cam(265+72*b,488+19*b,z):
  lots(t,ox)
  lamps(413,696,1.39,.37+.77*sum(hit(t,f+.04,.09) for f in taps),-1)
  k=sum(hit(t,f,.072) for f in taps)
  actor(t,30+109*a,742,1.16,look=.86,up=.54,walk=sin(pi*a),phase=17*a,mood='thoughtful',blink=bl(t,69.5,71.24,72.75),ang=4+4*k)
  with tr(315,709,1.18):
   actor(t,0,0,1,friend=True,walk=sin(pi*a),phase=13.76*a,look=.93,up=.34,ang=3+3*k,lean=3*k,blink=bl(t,68.43,70.11,72.58),mood='concentrated',arms=(None,(50+32*k,-61-53*b-9*k)))
   if b>.6:
    wave('d16842',15,(46,-92),(63,-80,52+32*k,-61-53*b-9*k))
    mitten(52+32*k,-61-53*b-9*k)
  for f in taps:
   d=t-f
   if 0<d<.48:dot(411,564,6+d*55,6+d*55,alpha('ffdc7f',.72*(1-d/.48)),1.7)
def returnline(t):
 a=ease(73.29,76.25,t)
 b=ease(75.45,81.16,t)
 c=ease(80.32,83.28,t)
 z=1.38-.37*a+.15*b
 ox=85*(1-a)-509*b+181*c
 with cam(306-36*a,481-20*b,z):
  lots(t,ox)
  lamps(413+ox,696,1.39,1-a,-1)
  if t<78.3:
   for i in [0,1]:
    actor(t,(103+237*i)+ox*1.89,838+32*a,1.4,back=1,ang=(5-10*i)*sin(t*1.5),friend=bool(i),wind=2)
  for j in range(3):
   delay=t-(73.36+j*.21)
   if 0<delay<2.1:
    r=delay*299
    dot(343+ox,470,r,r,alpha('ffe6b6',.71*(1-delay/2.1)),2)
  glow(132,559,442,222,alpha('568ee2',.16*a))
def mydoor(t):
 a=ease(83.17,85.92,t)
 z=1.14+2.31*a
 with cam(268,468+73*a,z):
  lots(t,-317)
  r=ease(85.17,85.92,t)
  box(241,514,57*r+.02,79,'100f22',2)
  glow(263,537,59,54,alpha('ffc27e',.18*r))
  actor(t,197+73*a,735-139*a,.72-.46*a,walk=1-.3*a,phase=17*a,back=1,wind=1)
 box(0,0,540,960,alpha('090b1b',ease(85.66,86.33,t)))

