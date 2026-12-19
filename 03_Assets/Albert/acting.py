"""Albert 2.0 additive performance channels over the original rig. All transforms are radians."""
from geometry import *
from rig import actor,PLUM,DARK
from transitions import ease,hit,pulse,mix,sat
from bisect import bisect_right
from collections import defaultdict

# brow height, tilt, asymmetry, lid aperture, smile, resting jaw, lean
emotion={
 'neutral':(0,0,0,1,.012,0,0),
 'curious':(.014,.01,.103,1.03,.044,0,.052),
 'happy':(.025,0,.008,.95,.109,0,.014),
 'surprised':(.106,.005,0,1.12,.01,.1,-.03),
 'shocked':(.127,.018,-.01,1.16,-.015,.177,-.085),
 'confused':(.027,-.023,-.114,1.01,-.023,.028,-.102),
 'skeptical':(-.045,.06,.132,.78,.003,0,.095),
 'thoughtful':(.033,-.068,.055,.90,-.028,0,.05),
 'concentrated':(-.054,.113,0,.83,.007,0,0),
 'concerned':(.038,-.171,.02,1,-.073,0,-.033),
 'excited':(.089,.02,.023,1.08,.127,.143,.051),
 'serious':(-.014,.062,.013,.94,-.027,0,-.013)}
eyes=['camera','left','right','up','down','track','near','distant','blink','aperture']
# Local half-width, half-opening, teeth, brow inflection
mouth={'rest':(.17,.012,0,0),'open':(.15,.136,.11,0),'round':(.09,.112,0,0),'wide':(.183,.077,.27,0),
 'narrow':(.079,.064,.02,0),'closed':(.158,.009,0,0),'teeth':(.159,.054,.73,0),
 'fricative':(.131,.041,.44,0),'emphasis':(.177,.155,.27,.052),'question':(.128,.078,.16,.093)}
heads=['nod','shake','tilt','over_shoulder','to_camera','to_world','lower','raise']
gestures=['point','explain','open_hands','think','inspect','throw','catch','walk','react','recover']
groups=[list(emotion),eyes,list(mouth),heads,gestures]
names=sum(groups,[])
def weights(a,b,u):return {a:1-u,b:u} if a!=b else {a:1.}
def sequence(t,*keys):
 for (a,left),(b,right) in zip(keys,keys[1:]):
  if t<=b:return weights(left,right,ease(a,b,t))
 return {keys[-1][-1]:1.}
def blended(table,inputs,default):
 total=sum(inputs.values());res=np.array(table[default],float)*max(0,1-total)
 for k,w in inputs.items():res+=w*np.array(table[k])
 return res/max(1,total)
def gaze_target(root,target,camera=(0,0,6)):
 """Provide an explicit world-space point, 'camera', or a callable via follow()."""
 if isinstance(target,str):target=camera
 v=np.linalg.solve(root,np.r_[target,1.])[:3]-[0,.35,.58]
 d=np.linalg.norm(v)
 return np.array([atan2(v[0],max(.025,v[2])),-atan2(v[1],hypot(v[0],v[2])),min(1,1.3/max(.01,d))])
def follow(root,t,target,delay=.115,camera=(0,0,6)):
 at=lambda time:gaze_target(root,target(time) if callable(target) else target,camera)
 eye=at(t);head=at(t-delay)
 y=np.clip(head[0]*.63,-.86,.86);p=np.clip(head[1]*.49,-.50,.50)
 return dict(yaw=y,pitch=p,dx=np.clip((eye[0]-y)*2.5,-1,1),dy=np.clip((p-eye[1])*2.15,-1,1),focus=eye[2])
def viseme(p):
 if p in ('m','b','pʰ','pʼ'):return 'closed'
 if p in ('v','s','ʃ','z','ʒ','x','ɣ','h'):return 'fricative'
 if p in ('d','tʰ','tʼ','ts','tsʼ','dz','tʃ','dʒ','tʃʼ'):return 'teeth'
 return {'ɑ':'open','ɔ':'round','u':'narrow','ɛ':'wide','i':'wide'}.get(p,'question' if p=='qʼ' else 'rest')
class Speech:
 def __init__(self,alignment):
  self.phones=alignment['phones'];self.starts=[p[0] for p in self.phones]
 def sample(self,t,level=1):
  # Phoneme windows overlap for 30–60 ms, predictive closure before bilabials.
  frame=defaultdict(float);idx=bisect_right(self.starts,t)
  for a,b,p,k in self.phones[max(0,idx-4):idx+3]:
   name=viseme(p);w=pulse(a-.042,a+.003,b-.012,b+.037,t)
   if name=='rest' and p!='sil':w*=.44
   if w>0:frame[name]+=w
  return {k:level*v/max(1,sum(frame.values())) for k,v in frame.items()}

def controls(t,root,states=None,phase=None,target=None,camera=(0,0,6),**values):
 st=states or {};q=defaultdict(float,values);u=(t%1) if phase is None else phase
 arc=sin(pi*u);wave=sin(tau*u)
 if target is not None:
  for k,v in follow(root,t,target,camera=camera).items():q[k]+=v
 for name,w in st.items():
  if name not in names:raise KeyError(name)
  if name=='track':
   if target is None:
    for k,v in follow(root,t,lambda z:(1.7*sin(3*z),1.25*cos(3*z),2)).items():q[k]+=v*w
  elif name in ('camera','to_camera'):
   g=follow(root,t,'camera',camera=camera)
   for k,v in g.items():q[k]=mix(q[k],v,w)
  elif name in eyes:
   vals={'left':(-1,0),'right':(1,0),'up':(0,1),'down':(0,-1),'near':(.46,-.52),'distant':(-.44,.32)}.get(name,(0,0))
   q['dx']+=w*vals[0];q['dy']+=w*vals[1]
   if name=='near':q['focus']+=w
   if name=='distant':q['lid']-=.18*w
   if name=='blink':q['blink']+=w*hit(u,.5,.105)
   if name=='aperture':q['lid']+=w*(.20-.67*arc)
  elif name in heads:
   a,b,c={'nod':(0,.24*arc**3,0),'shake':(.33*wave,0,.02*wave),'tilt':(0,0,.21),
      'over_shoulder':(-.96,-.08,.12),'to_world':(.72,-.16,-.07),'lower':(.07,.27,.07),'raise':(0,-.32,-.025)}[name]
   q['yaw']+=a*w;q['pitch']+=b*w;q['tilt']+=c*w
   if name=='over_shoulder':q['turn']-=.52*w
  elif name in gestures:
   reach,lift,lean,drop,tilt={'point':(.98,.17,0,0,0),'explain':(.64+.125*wave,.12,-.07,0,-.04),'open_hands':(.73,.66,0,0,-.08),
    'think':(.04,.63,.07,-.02,.1),'inspect':(.68,.04,.06,0,.05),
    'throw':(.49-.22*hit(u,.22,.13)+.60*hit(u,.61,.21),.15,-.12*wave,-.07*wave,.16*wave),
    'catch':(.74-.31*hit(u,.6,.19),.27,.095*arc,-.12*arc,.12*arc),
    'walk':(.09,.12,.026*wave,.03*arc,0),'react':(.84,.65,-.38*arc,-.06*arc,-.14*arc),
    'recover':(.65-.48*u,.65-.42*u,.2*wave*(1-u),-.13*arc,.1*wave)}[name]
   for k,v in zip(('reach','lift','lean','drop','pitch'),(reach,lift,lean,drop,tilt)):q[k]+=w*v
   if name=='walk':q['gait']+=w
   if name=='think':q['think']+=w
   if name=='point':q['finger']+=w
 return q

class Performance:
 """Delegate body, hat, curl, scarf, limbs and facial surface to rig.actor.
 Replace only the marks on the cream mask. Keep the same material constants."""
 def __init__(self,b,q,states,vis):
  self.b=b;self.q=q;self.inside=False;self.vis=vis
  self.emo=blended(emotion,{k:v for k,v in states.items() if k in emotion},'neutral')
  self.sitting=q['seat'];self.feet=0;self.fold=None;self.arms=0
 def line(self,m,a,z,r,c,mat=0):
  if c=='76371d':self.fold=None;return
  if c=='d77e35':
   self.arms+=1
   if self.arms==1 and self.q['think']:
    self.fold=m@X(-1.62*self.q['think'])@np.linalg.inv(m);m=self.fold@m
  if c==PLUM and r==.059:
   if self.q['finger']<.01:return
   z=np.array(a)+(np.array(z)-a)*self.q['finger']
  self.b.line(m,a,z,r,c,mat)
 def draw(self,m,c,mesh='dot',mat=0):
  if self.fold is not None:m=self.fold@m
  if self.inside and c=='7b3718':self.inside=False
  if self.inside:return
  if self.feet<6:
   m=m.copy();m[:3,3]+=self.sitting*self.q['seatshift']*(.4 if self.feet%3==0 else 1)
   self.feet+=1
  self.b.draw(m,c,mesh,mat)
  if c=='ffd29a' and mesh=='head':
   self.inside=True;self.face(m)
 def face(self,face):
  q=self.q;d=self.b.draw
  def at(x,y,z=.012):
   return face@T(x,y,sqrt(max(.025,1-((x-.12*y)/(1-.17*y))**2-y*y))*(1-.11*y)+z)
  brow,incline,asym,lid,smile,jaw,_=self.emo
  w=min(1,sum(self.vis.values()))
  width,gap,teeth,inflect=blended(mouth,self.vis,'rest')
  gap+=jaw*(1-w);width=mix(width,.11,sat(jaw*7)*(1-w))
  for s in [-1,1]:
   x=.36*s+.074*np.clip(q['dx'],-1,1)-.024*q['focus']*s;y=.126+.077*np.clip(q['dy'],-1,1)
   opening=max(.045,(1-sat(q['blink']))*(lid+q['lid']))
   eye=at(x,y,.018)@Y(.28*s)@Z(.155)@S(1,opening,1)
   d(eye@S(.128,.244,.113),DARK,'orb',2)
   if opening>.15:
    d(eye@T(-.029,.105,.10)@S(.033,.05,.023),'fffdf6','dot',3)
    d(eye@T(.032,-.085,.105)@S(.014,.019,.014),'f4cfdd','dot',3)
   for j in range(19):
    k=j/18;xx=s*(.202+.35*k)
    yy=.484+.114*sin(pi*k)+brow+asym*s*.63+incline*(k-.5)+inflect+max(0,y-.13)*.64
    d(at(xx,yy,.008)@S(.037,.041,.044),DARK,'dot',2)
  for j in range(23):
   k=j/11-1;h=gap*sqrt(max(0,1-k*k))
   y=-.345+smile*k*k*(1-.55*w)+asym*.34*k
   d(at(width*k,y,.014)@S(.023,h+.016,.032),DARK,'dot',2)
   if abs(k)<.8 and h>.03 and teeth>.06:
    d(at(width*k,y+h*.50,.049)@S(.021,h*teeth*.56,.012),'fff1dc','dot',7)
   if abs(k)<.66 and h>.055:
    d(at(width*k,y-h*.56,.049)@S(.021,h*.27,.011),'d9615b','dot',2)

def perform(b,t,root=I,states=None,speech=None,phase=None,target=None,camera=(0,0,6),**kw):
 st=states or {};q=controls(t,root,st,phase,target,camera,**kw)
 vis={k:v for k,v in st.items() if k in mouth}
 if speech:vis.update(speech)
 p=Performance(b,q,st,vis);rigroot=root@T(0,q['drop'],0)@Y(q['turn'])@T(0,-1,0)@Z(q['lean'])@T(0,1,0)
 q['seatshift']=root[:3,:3]@np.array([0,.155,.36])
 # With no glass the left elbow can fold toward the collar.
 if q['think']>0:q['lift']=-.53*q['think']
 _,palm=actor(p,t,rigroot,yaw=q['yaw'],pitch=q['pitch'],tilt=q['tilt']+p.emo[-1],
  reach=q['reach'],lift=q['lift'],blink=0,wind=.54+q['wind'],gait=q['gait'],glass=False)
 return palm


