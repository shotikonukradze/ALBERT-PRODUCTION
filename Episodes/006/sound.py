"""Original felt-piano miniature in D, city foley, intact narration clock."""
import sys
sys.path.insert(0,'Episodes/003')
from paint import *
from narration import wavfile, rms, db, RATE as R, butter, sosfilt, gaussian_filter1d, maximum_filter1d
import subprocess as sp
A=Path('05_Audio/Albert/E06')
rng=np.random.default_rng(3607)
r,v=wavfile.read(A/'raw.wav');assert r==R and len(v)==round(R*109.2)
N=round(R*109.2);v=np.pad(v,(0,N-len(v)));m=np.zeros((N,2));f=np.zeros_like(m)
def sec(d):return np.arange(round(R*d))/R
def put(bus,a,y,pan=0,tail=0):
 for i,dt in enumerate([0,.071,.127,.199,.292,.43,.55,.74,.911,1.338,1.57]):
  j=round((a+dt)*R)
  if j>=N:break
  w=pan if not i else (-1)**i*.67
  n=min(N-j,len(y));bus[j:j+n]+=y[:n,None]*np.sqrt([[1-w,1+w]])*(1 if i==0 else tail*.79**(i-1))
  if not tail:break
def note(a,key,g,d=3.6,pad=False):
 hz=440*2**((key-69)/12);x=sec(d);p=tau*hz*x
 if pad:
  y=.42*np.sin(p*.998)+.32*np.sin(p*1.003+.35)+.25*np.sin(p)+.1*np.sin(p*1.999)
  y*=np.minimum(1,x/1.12)*np.minimum(1,(d-x)/1.52)
 else:
  h=1.1*(1+max(0,key-65)*.025)
  y=np.zeros(len(x))
  for j,vol in enumerate([.85,.37,.154,.088,.032,.022,.013],1):
   y+=vol*np.sin(j*p*sqrt(1+.00013*j*j)+.18*j)*np.exp(-x*h*(.81+j*.274))
  y+=.25*np.sin(p*.9984)*np.exp(-1.6*x)
  y+=.03*rng.standard_normal(len(x))*np.exp(-190*x)
  y*=(1-np.exp(-195*x))*np.minimum(1,(d-x)*6)
 put(m,a,y*g,np.clip((key-60)/49,-.52,.52),.22)
def noise(a,d,low,high,g,pan=0,env=1):
 x=sec(d);y=sosfilt(butter(2,[low,high],fs=R,btype='bandpass',output='sos'),rng.standard_normal(len(x)))
 put(f,a,y/rms(y)*np.sin(pi*x/d)**env*g,pan)
def chirp(a,d,hz,h2,g,pan=0):
 x=sec(d);p=tau*x*(hz+(h2-hz)*x/(2*d))
 put(f,a,g*(np.sin(p)+.18*np.sin(2*p))*np.sin(pi*x/d)**1.8,pan,.075)
# Three returns, with the third tone delayed until the old photograph.
for i,on in enumerate([0,4.2,8.41,12.63,16.92,21.14,25.42,29.61,33.92,38.14,42.3,46.6,50.7,54.98,59.24,63.5,67.7,71.95,76.15,80.4,84.62,88.9,93,97.3,101.6,105.73]):
 base=[38,34,33,39,38,31][i%6]
 for j,key in enumerate([base-12,base,base+7,base+(13 if i in (4,7,12,21,24) else 14)]):
  note(on+.109*j,key,.045 if i<20 else .055,6.54,True)
 if i in [0,2,4,5,7,8,9,10,13,14,15,16,17,18,20,23,24]:
  for j,key in enumerate([62,65,61] if on<58 or on>76 else [69,65,62]):
   note(on+.12+j*(.84 if on<80 else .54),key,.049/(1+j*.21),4.22)
def tap(a,g=.04,pan=.1):
 noise(a,.041,334,2354,g,pan)
 chirp(a,.046,980,643,g*.7,pan)
def foot(a,pan=0,g=.022):
 noise(a,.142,57,339,g,pan);noise(a+.037,.175,430,1853,g*.31,pan)
def thump(a,v,pan,pitch):
 # Hand impact excites a wooden panel. Early corridor reflections and a small latch rattle.
 z=sec(.72);q=rng.standard_normal(len(z))
 y=.31*q*np.exp(-z*192)+.54*sosfilt(butter(2,1650,fs=R,output='sos'),q)*np.exp(-z*45)
 for hz,w,k1 in [(116,.53,18),(194,.61,22),(277,.31,31),(453,.22,39),(741,.19,49),(1211,.075,72)]:
  y+=w*np.sin(tau*hz*pitch*z+.91)*np.exp(-z*k1)
 y*=np.minimum(1,z*1530)
 put(f,a,y*v,pan,.177)
 noise(a+.036,.075,2620,4133,.006,pan)
def hinge(a,d,g):
 t=sec(d);h=232+72*np.sin(t*4)+16*np.sin(t*31)
 u=np.cumsum(h)*tau/R
 put(f,a,g*np.sin(t*pi/d)**1.1*(np.sin(u)+.54*np.sin(2.02*u)+.16*np.sin(4.1*u))*(.82+.18*np.sin(74*t)),.25,.16)
 noise(a,d,100,711,g*.67,.31)
for on,d in [(0,16),(12,19),(26,21),(39,12),(44,22),(54,20),(71,24),(90,19)]:
 noise(on,d,76,392,.010,-.34,.5);noise(on,d,317,1226,.002,.44,.43)
for on in [.59,1.68,13.87,24.98,28.15,40.66,44.57,55.33,57.6,70.13,79.98,95.65,100.88]:
 noise(on-.24,.64,169,1633,.014,.1)
for on in [4.74,13.85,14.31,18.97,33.82,61.47,62.87,64.16,69.83,70.51,72.22]:
 for j in range(3):noise(on+.097*j,.25,670,5811,.008,-.5+.35*j)
thump(5.05,.114,-.16,1.46);tap(5.105,.036)
for on in [7.25,10.18,18.96,21.23,25.37,27.52,30.61,36.67,43.28,45.12,51.34,54.15,59.08,68.78,72.52,76.44,83.86,89.54,96.24,101.43,105.24]:
 chirp(on-.42,1.95,102,49,.037,.09)
for on in [25.21,26.93,28.74,40.87,44.17,55.54]:
 hinge(on,.73,.012)
for on in [25.88,27.64,29.47]:thump(on,.05,-.26,.92)
for on,step,n in [(.43,.29,2),(2.48,.46,2),(41.04,.36,10),(45.12,.57,4),(51.08,.49,3),(57.98,.41,3),(79.79,.35,2),(84.18,.39,6),(95.43,.43,2),(100.42,.62,4)]:
 for j in range(n):
  foot(on+j*step,-.24,.036)
  if 40<on<54 or 83<on<85:foot(on+.136+j*step,.4,.025)
for on in [65.87,66.14,66.49]:
 thump(on,.065,.41,1.63);tap(on,.051)
 for hz in (1431,2304):chirp(on,.162,hz,hz+3,.009,.24)
# The clock wall stays still until the word 'simultaneously'.
def tick(on,pitch,g,pan):
 u=sec(.22);q=rng.standard_normal(len(u))
 y=.24*q*np.exp(-330*u)
 for hz,gain,k in [(288,.72,52),(570,.37,86),(1843,.45,102),(2439,.35,86),(3987,.19,123)]:
  y+=np.sin(tau*hz*pitch*u)*np.exp(-u*k)*gain
 put(f,on,y*g,pan,.16)
 noise(on+.027,.041,1130,6520,g*.24,pan)
def toll(on,h,g):
 u=sec(4.4);y=np.zeros(len(u))
 for j,(r,vol) in enumerate([(1,1),(2,.47),(2.41,.29),(3.02,.26),(4.04,.15),(5.33,.14),(6.05,.094)]):
  y+=np.sin(tau*h*r*u)*np.exp(-(1.17+.3*j)*u)*vol
 put(f,on,y*g*np.minimum(u*191,1),.32,.29)
for on,h,g in [(87.54,146.83,.083),(89.54,110,.056),(96.54,146.83,.058),(100.54,110,.069),(105.54,146.83,.079),(107.54,73.41,.05)]:toll(on,h,g)
for j in range(43):
 on=87.54+j*.5
 amp=.78 if 91.75<on<95.1 else 1.1 if on<100 else 1.25
 tick(on,[1.11,.83][j%2],.102*amp,.06)
 if j%2==0:thump(on,.077*amp,-.07,.88)
 for i in range(4):
  tick(on+.02+.082*i+rng.uniform(0,.049),.6+rng.random(),amp*(.027 if on<96 else .043),(-1)**i*.71)
for on in np.arange(87.54,108.6,1.):
 noise(on,.46,91,664,.017,.42)
x=np.arange(N)/R
def ramp(a,b):return np.clip((x-a)/(b-a),0,1)
m*=((.8-.42*(ramp(44,45.4)-ramp(50.55,52))-.58*(ramp(91.61,92.57)-ramp(94.7,96.72))+.12*ramp(96,104))*(1-ramp(108.42,108.76)))[:,None]
for y,name in [(m,'piano'),(f,'foley')]:
 y*=(1-ramp(108.71,108.78))[:,None]
 wavfile.write(A/(name+'.wav'),R,y.astype('f4'))
# Dialogue remains one 109.20 second take. Feed original PCM directly to the mix.
v=v.astype(float)/32768
s=sosfilt(butter(2,61,fs=R,btype='highpass',output='sos'),v)
s*=db(-22)/rms(s)
pk=maximum_filter1d(abs(s).reshape(-1,48).max(1),size=39)
env=np.repeat(gaussian_filter1d(np.clip((pk-.006)*26,0,1),76),48)
s*=np.repeat(db(-.63*gaussian_filter1d(np.maximum(0,20*np.log10(pk+1.e-9)+9),9)),48)
music=m*db(-2.3-4.8*env[:,None])
fx=f*db(-1.2-2.5*env[:,None])
print('rms',*[round(20*log10(rms(q)),2) for q in (s,music,fx)])
s*=1-ramp(108.73,108.79)
wavfile.write(A/'premix.wav',R,(s[:,None]+music+fx).astype('f4'))
target='loudnorm=I=-16:TP=-2:LRA=9'
cmd=['ffmpeg','-hide_banner','-nostats','-y','-i',str(A/'premix.wav'),'-af']
log=sp.run(cmd+[target+':print_format=json','-f','null','-'],capture_output=True,text=True,check=True).stderr
levels=json.loads(log[log.rfind('{'):log.rfind('}')+1])
filt=target+''.join(':'+k+'='+levels[v] for k,v in [('measured_I','input_i'),('measured_TP','input_tp'),('measured_LRA','input_lra'),('measured_thresh','input_thresh'),('offset','target_offset')])
sp.run(cmd+[filt+':linear=true,aresample=48000','-c:a','pcm_s24le',str(A/'mix.wav')],check=True,stderr=sp.PIPE)
print('Mixed',N,'samples')

