from geometry import *
PLUM='381438';DARK='250e2a';GOLD='ffb232';COAT='bf6929';TEAL='00c4bc'
def actor(b,t,root=I,yaw=0,pitch=0,tilt=0,gaze=(0,0),mood='happy',reach=0,lift=0,gait=0,blink=0,speech=0,wind=1,glass=True,wink=0):
 """All angles in radians. Returns glass centre and free palm in world space."""
 d=b.draw;ln=b.line
 step=sin(t*(13 if gait>1 else 8))
 breath=.018*sin(3.6*t)
 hips=root@T(0,breath+.056*abs(step)*gait,0)@Z(.037*step*gait)
 for s in [-1,1]:
  leg=root@T(.272*s,-1.025,0)@X(.6*s*step*gait)
  d(leg@T(0,-.1,0)@S(.15,.21,.15),DARK)
  d(leg@T(.02*s,-.26,.07)@Y(.17*s)@S(.213,.157,.261),PLUM,'orb')
  d(leg@T(.02*s,-.346,.07)@S(.207,.072,.255),'1e0c26')
 d(hips@T(0,-1.065,0)@S(.603,.057,.416),'71311d','orb')
 d(hips@T(0,-1.06,0)@S(.61,.95,.42),COAT,'coat')
 d(hips@T(0,-.73,0)@X(pi/2)@S(.552,.38,.82),'6d301e','ring')
 d(hips@T(0,-.725,.39)@S(.131,.09,.04),GOLD,'dot',1)
 d(hips@T(0,-.725,.424)@S(.076,.044,.018),'692f20')
 for s in [-1,1]:
  ln(hips,(.325*s,-.338,.20),(.025*s,-.6,.35),.07,'f4a450')
  for yy,w in [(-.55,.333),(-.89,.39)]:
   d(hips@T(.15*s,yy,w)@S(.05),GOLD,'dot',1)
  ln(hips,(.32*s,-.85,.349),(.49*s,-.88,.22),.045,'f39b3c')
  ln(hips,(.27*s,-.83,.344),(.29*s,-1.04,.364),.015,'8b401e')
  sh=hips@T(.346*s,-.39,0)@Z(s*(.54+1.54*(lift if s<0 else reach)))@X(-.25+.43*s*gait*step)
  elbow=sh@T(0,-.315,.014)@X(-1.09-.52*lift if s<0 else -1.05+.92*reach)
  ln(sh,(0,0,0),(0,-.33,0),.14,COAT)
  ln(elbow,(0,0,0),(0,-.29,0),.14,'d77e35')
  d(elbow@T(0,-.25,0)@S(.161,.08,.151),'8e461e')
  d(elbow@T(0,-.245,-.149)@S(.04),GOLD,'dot',1)
  hand=elbow@T(0,-.38,0)
  d(hand@S(.149,.16,.14),PLUM)
  d(hand@T(-s*.11,0,-.08)@S(.074,.101,.083),PLUM)
  if s<0:
   g=hips.copy();g[:3,3]=hand[:3,3];g=g@Y(-yaw*.45)@Z(.22-.25*lift)
   ln(g,(0,-.08,-.05),(0,.28,.05),.049,'76371d')
   g=g@T(-.046,.468,.217)
   if glass:
    d(g@S(.249),GOLD,'ring',1);d(g@T(0,0,.009)@S(.219),'833e20','thread')
    for j in range(7):
     a=1.8+j*.115;d(g@T(.185*cos(a),.184*sin(a),.025)@Z(a)@S(.013,.017,.012),'ffffdc','dot',3)
  else:
   palm=hand[:3,3]
   if reach>.35:ln(hand,(.031,-.048,0),(.07,-.08-.184*min(1,(reach-.35)*2),-.07),.059,PLUM)
 # Satin tail with a travelling wave
 a=hips@T(.194,-.245,.261)
 for j in range(9):
  a=a@Z(.08*wind+.127*sin(5*t-.53*j))@X(.06*sin(4*t-.7*j))@T(.013,-.051,.012)
  d(a@S(.105,.077,.045),TEAL if j!=7 else '048995')
 d(hips@T(0,-.253,0)@X(pi/2)@S(.401,.356,.505),TEAL,'collar')
 d(hips@T(.237,-.26,.301)@S(.152,.123,.104),'009f9c')
 h=hips@T(0,.335+breath,0)@Z(tilt)@Y(yaw)@X(pitch)
 d(h@S(.787,.625,.62),PLUM,'head')
 curl=h@T(-.518,.593,-.099)@Z(.16)@S(.856,.83,.824)
 d(curl,PLUM,'curl');d(curl@T(0,0,.029),GOLD,'flash',7)
 # Warm mask, brows, pinpoint eye highlights and mouth follow a common surface
 face=h@T(.072,-.024,.214)@Z(.106)@S(.637,.505,.472)
 d(face,'ffd29a','head',7)
 def surface(x,y,z=0):
  return face@T(x,y,sqrt(max(.025,1-((x-.12*y)/(1-.17*y))**2-y*y))*(1-.11*y)+z)
 for s in [-1,1]:
  x=.36*s+.052*gaze[0];y=.126+.06*gaze[1]
  closed=max(blink,wink if s>0 else 0)
  eye=surface(x,y,.018)@Y(.28*s)@Z(.155)@S(1,max(.045,1-closed),1)
  d(eye@S(.128,.244,.113),DARK,'orb',2)
  if closed<.65:
   d(eye@T(-.029,.105,.1)@S(.033,.05,.023),'fffdf6','dot',3)
   d(eye@T(.032,-.085,.105)@S(.014,.019,.014),'f4cfdd','dot',3)
  for j in range(20):
   k=j/19;xx=s*(.202+.35*k);yy=.485+.114*sin(pi*k)+(.103 if mood=='surprised' or (mood=='curious' and s==1) else 0)+(.125-.246*k if mood=='worried' else 0)
   d(surface(xx,yy,.008)@S(.036,.042,.042),DARK,'dot',2)
 if mood in ['surprised','talk'] or speech>0:
  o=.116 if mood=='surprised' else .064+.088*speech
  d(surface(0,-.346,.012)@S(.096,o,.049),DARK)
  d(surface(0,-.346-o*.52,.053)@S(.062,o*.31,.018),'ed7860')
 else:
  for j in range(25):
   k=j/12-1;y=-.358+(.091 if mood=='happy' else -.082 if mood=='worried' else .023)*k*k+(.04*k if mood=='curious' else 0)
   d(surface(k*.177,y,.012)@S(.021,.026,.026),DARK,'dot',2)
 hat=h@T(.35,.557,.225)@Z(-.32)
 d(hat@T(0,0,.061)@S(.418,.074,.437),'7b3718','orb')
 d(hat@T(0,.02,.105)@S(.425,.065,.435),'d98b3a','orb',4)
 d(hat@T(0,.035,0)@S(.355,.223,.344),'e59841','orb',4)
 d(hat@T(0,.26,0)@S(.071,.048,.067),'773216')
 for s in [-1,1]:d(hat@T(.08*s,.281,0)@Z(s*.45)@S(.113,.045,.05),'93451d','dot',4)
 return g[:3,3],palm



