"""Original felt-piano miniature in D, city foley, intact narration clock."""
from paint import *
from narration import wavfile, rms, db, RATE as R, butter, sosfilt, gaussian_filter1d, maximum_filter1d
import subprocess as sp
A=Path('05_Audio/Albert/E03')
rng=np.random.default_rng(1719)
r,v=wavfile.read(A/'raw.wav');assert r==R and len(v)==round(R*88.4)
N=len(v);m=np.zeros((N,2));f=np.zeros_like(m)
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
chords=[(38,45,54,61,64),(35,42,54,57,62),(31,43,54,57,59),(33,45,52,59,62),(40,47,55,59,62),(30,42,52,57,61)]
tune=[[69,73,76,78],[74,73,69,66],[71,69,66,64],[64,69,71,73],[71,67,66,62],[64,66,69,73]]
for i,j in enumerate([0,1,2,3,0,1,2,3,4,1,2,4,1,2,4,3,0,1,2,3,4,0]):
 a=.18+4*i
 calm=8<=i<16
 g=.6 if calm else 1
 for k,p in enumerate(chords[j]):
  if k<4:note(a+.07*k,p,.029*g,5.79,True)
  if not calm or k in [0,3]:note(a+[.01,.54,.98,2.01,2.48][k],p,.062*g)
 if i in [9,10,11,13,15]:continue
 for k,p in enumerate(tune[j]):
  if calm and k%2:continue
  note(a+[.18,1.42,2.18,3.49][k]+rng.random()*.037,p,.068*g*(.81+.19*cos(k)),3.31)
def noise(a,d,low,high,g,pan=0,env=1):
 x=sec(d);y=sosfilt(butter(2,[low,high],fs=R,btype='bandpass',output='sos'),rng.standard_normal(len(x)))
 put(f,a,y/rms(y)*np.sin(pi*x/d)**env*g,pan)
def chirp(a,d,hz,h2,g,pan=0):
 x=sec(d);p=tau*x*(hz+(h2-hz)*x/(2*d))
 put(f,a,g*(np.sin(p)+.18*np.sin(2*p))*np.sin(pi*x/d)**1.8,pan,.075)
for a in [.14,1.32,2.2,64.96,65.46,68.4,72.29,78.45,82.18,84.35]:
 chirp(a,.147,1921,2787,.011,-.38);chirp(a+.128,.16,2626,1831,.009,-.46)
for a,d in [(0,4.01),(64.44,23.96)]:
 noise(a,d,54,248,.018,.26,.39);noise(a,d,204,848,.006,-.41,.45)
for a in [.28,1.64,68.19,69.36,73.06,81.23]:
 noise(a,1.65,97,501,.018,-.31);chirp(a,1.47,179,118,.013,.17)
for a in [0.67,1.67,2.67,3.67,65.46,66.46,67.46,68.46,69.46,70.46]:
 noise(a,.031,539,2134,.021,-.46);chirp(a,.055,1012,687,.022,-.4)
for a in [3.46,64.4]:
 noise(a-.054,.062,1602,7090,.017,.34)
 noise(a,.025,1162,6925,.126,.24,.53);noise(a+.025,.068,614,1835,.066,.27)
 chirp(a,.043,1196,425,.175,.29)
 noise(a+.03,1.54,122,897,.028,-.18)
 for i,h in enumerate([293.66,440.,554.36,659.25,880.]):
  x=sec(3);put(f,a+.06+i*.044,.03*np.sin(x*h*tau)*(1-np.exp(-27*x))*np.exp(-2.4*x),(-1)**i*.36,.174)
for a in [13.22+i*.427 for i in range(13)]+[27.64+i*.39 for i in range(5)]+[55.41+i*.35 for i in range(4)]:
 noise(a,.126,81,404,.026,.11);noise(a+.05,.148,605,1999,.006)
for a in [19.57+i*.62 for i in range(6)]+[50.87,51.96,52.56,80.39]:
 noise(a,.31,770,3605,.009,-.15)
for a in [38.49,39.68]:
 noise(a,.056,678,2500,.037,.33);chirp(a,.068,641,335,.038)
for i in range(6):
 a=66.802+i*.162;noise(a,.117,381,1603,.021,.24)
 chirp(a,.099,523+i*71,1080+i*54,.038,.19)
x=np.arange(N)/R
def ramp(a,b):return np.clip((x-a)/(b-a),0,1)
m*=(.97-.55*ramp(3.41,4.3)+.58*ramp(6,10)-.63*ramp(30,34)+.29*ramp(41,48)+.34*ramp(60,65))[:,None]
m*=(1-.94*ramp(37.61,38.48)+.94*ramp(40.59,42.36))[:,None]
for y,name in [(m,'piano'),(f,'foley')]:
 y*=(1-ramp(87.04,88.37))[:,None]
 wavfile.write(A/(name+'.wav'),R,y.astype('f4'))
# Dialogue remains one 88.400 second take. Feed original PCM directly to the mix.
v=v.astype(float)/32768
s=sosfilt(butter(2,61,fs=R,btype='highpass',output='sos'),v)
s*=db(-22)/rms(s)
pk=maximum_filter1d(abs(s).reshape(-1,48).max(1),size=39)
env=np.repeat(gaussian_filter1d(np.clip((pk-.006)*26,0,1),76),48)
s*=np.repeat(db(-.63*gaussian_filter1d(np.maximum(0,20*np.log10(pk+1.e-9)+9),9)),48)
music=m*db(-2.7-4.6*env[:,None])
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

