"""Original felt-piano miniature in D, city foley, intact narration clock."""
import sys
sys.path.insert(0,'Episodes/003')
from paint import *
from narration import wavfile, rms, db, RATE as R, butter, sosfilt, gaussian_filter1d, maximum_filter1d
import subprocess as sp
A=Path('05_Audio/Albert/E04')
rng=np.random.default_rng(1719)
r,v=wavfile.read(A/'raw.wav');assert r==R and len(v)==round(R*94.96)
N=R*96;v=np.pad(v,(0,N-len(v)));m=np.zeros((N,2));f=np.zeros_like(m)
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
# A three-note question. In the second street sequence its last note never arrives.
for a,bass,top,level in [(0,43,71,.93),(4.2,38,69,.74),(8,40,67,.63),(12.68,35,66,.56),(17.7,36,67,.83),(22.93,40,71,.7),(27.7,38,69,.49),(31,35,66,.64),(34.9,40,67,.51),(37.61,43,71,.98),(41.37,36,67,.96),(45.86,38,69,.65),(50.67,40,67,.61),(54,35,66,.62),(57,40,71,.83),(60.74,36,67,.87),(64.48,35,66,.56),(67.22,40,67,.58),(71.61,35,66,.58),(75.13,33,64,.4),(82.92,43,71,.38),(86.29,35,66,.47)]:
 for i,key in enumerate([bass-12,bass,bass+7,bass+14]):note(a+i*.08,key,.048*level,5.8,True)
 for j,key in enumerate([top,top+3,top-2]):
  if a>70 and j>0:break
  note(a+.12+j*(.78 if a<55 else .57),key,.062*level/(1+.26*j),3.9)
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
for a,d,g in [(0,7.59,.019),(8.8,23.78,.012),(38.03,17.23,.017),(67.63,10.93,.014)]:
 noise(a,d,57,320,g,-.28,.41);noise(a,d,364,1608,g*.29,.43,.38)
for a in [.13,1.33,3.25,38.17,39.12,42.45,43.42,46.08]:
 chirp(a,.17,1941,2708,.011,-.56);chirp(a+.187,.19,2465,1743,.009,-.5)
for a in [9.11,12.83,18.45,22.56,25.88,27.3,67.72,70.23,72.5]:
 for j in range(3):chirp(a+.085*j,.063,3183,3090,.004,.58)
for a in [1.59,2.61,5.81,6.04,32.98,57.3,68.66,69.66,70.66]:tap(a)
for a in [2.26,5.77,32.78,38.55,56.51,58.61,60.23,62.3,64.03,86.19]:
 noise(a-.23,.56,224,1573,.017,-.08)
thump(6.07,.048,.17,1.58)
for a in [10.08,10.42,11.17]:
 noise(a,.43,165,570,.025,.27)
 chirp(a,.38,398,287,.018,.3)
for a in [1+i*.4 for i in range(7)]+[11.38+i*.338 for i in range(4)]+[30.37+i*.4 for i in range(5)]+[38.15+i*.34 for i in range(9)]+[83.52+i*.243 for i in range(11)]:
 foot(a,rng.uniform(-.34,.34),.02 if a<83 else .032)
for times in [[14.21,14.93,15.62,16.31,17.03],[71.98,72.52,73.08,73.67,74.26]]:
 for j,a in enumerate(times):
  tap(a,.035,-.62+j*.28);chirp(a,.144,424-22*j,103,.034,-.62+j*.28)
  noise(a+.019,.211,58,373,.031,-.62+j*.26)
for a in [19.66,23.66,31.19,43.61,51.11,55.6,61.4,65.57,76.69]:
 chirp(a-.46,1.74,96,53,.029,.15)
for j in range(8):chirp(60.33+.438*j,.43,[660,588,494,440][j%4],540-j*30,.014,.2*sin(j))
for a,gain,p in [(79.90,.103,.986),(80.24,.086,1.057),(80.84,.124,1.008)]:thump(a,gain,.29,p)
noise(87.91,2.95,66,159,.006,-.2)
noise(90.72,2.25,111,418,.005,.34)
x=np.arange(N)/R
def ramp(a,b):return np.clip((x-a)/(b-a),0,1)
m*=(1-ramp(76.8,78.59)+ramp(82.9,83.72)-ramp(86.59,88.08))[:,None]


for y,name in [(m,'piano'),(f,'foley')]:
 y*=(1-ramp(93.58,94.78))[:,None]
 wavfile.write(A/(name+'.wav'),R,y.astype('f4'))
# Dialogue remains one 94.960 second take. Feed original PCM directly to the mix.
v=v.astype(float)/32768
s=sosfilt(butter(2,61,fs=R,btype='highpass',output='sos'),v)
s*=db(-22)/rms(s)
pk=maximum_filter1d(abs(s).reshape(-1,48).max(1),size=39)
env=np.repeat(gaussian_filter1d(np.clip((pk-.006)*26,0,1),76),48)
s*=np.repeat(db(-.63*gaussian_filter1d(np.maximum(0,20*np.log10(pk+1.e-9)+9),9)),48)
music=m*db(-2.3-4.8*env[:,None])
fx=f*db(-1.2-2.5*env[:,None])
print('rms',*[round(20*log10(rms(q)),2) for q in (s,music,fx)])
wavfile.write(A/'premix.wav',R,(s[:,None]+music+fx).astype('f4'))
target='loudnorm=I=-16:TP=-2:LRA=9'
cmd=['ffmpeg','-hide_banner','-nostats','-y','-i',str(A/'premix.wav'),'-af']
log=sp.run(cmd+[target+':print_format=json','-f','null','-'],capture_output=True,text=True,check=True).stderr
levels=json.loads(log[log.rfind('{'):log.rfind('}')+1])
filt=target+''.join(':'+k+'='+levels[v] for k,v in [('measured_I','input_i'),('measured_TP','input_tp'),('measured_LRA','input_lra'),('measured_thresh','input_thresh'),('offset','target_offset')])
sp.run(cmd+[filt+':linear=true,aresample=48000','-c:a','pcm_s24le',str(A/'mix.wav')],check=True,stderr=sp.PIPE)
print('Mixed',N,'samples')

