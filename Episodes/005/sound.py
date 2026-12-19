"""Original felt-piano miniature in D, city foley, intact narration clock."""
import sys
sys.path.insert(0,'Episodes/003')
from paint import *
from narration import wavfile, rms, db, RATE as R, butter, sosfilt, gaussian_filter1d, maximum_filter1d
import subprocess as sp
A=Path('05_Audio/Albert/E05')
rng=np.random.default_rng(2519)
r,v=wavfile.read(A/'raw.wav');assert r==R and len(v)==round(R*123.12)
N=R*124;v=np.pad(v,(0,N-len(v)));m=np.zeros((N,2));f=np.zeros_like(m)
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
# Reprise of the city motif in the lower octave. Semitone clusters tighten around the journal.
for i,a in enumerate([0,4.7,9.25,13.91,18.7,23.21,27.48,31.66,36.4,41.32,46.0,50.8,55.32,60.01,64.87,69.28,73.4,77.1,81.41,85.13,89.14,93.56,97.13,100.83,104.34,107.42,110.91,114.37,118.22]):
 bass=[38,34,38,39,38,33,38][i%7]
 for j,key in enumerate([bass-12,bass,bass+7,bass+(13 if a>91 else 14)]):
  note(a+j*.14,key,.049*(.84+.19*a/120),6.8,True)
 if i%3!=2:
  for j,key in enumerate([69,70 if i%2 else 72,62]):
   note(a+.18+j*(.88-.0037*a),key-12*(i%2),.044/(1+.34*j),4.3)
for a in np.arange(93,113,.96):
 note(a,50,.017+.001*(a-93),1.37)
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
for a,d in [(0,9),(6.98,14),(16,12),(30.4,21),(43,18),(53,20),(69,16),(77,14),(86,26),(101,19)]:
 noise(a,d,71,423,.010,-.35,.49);noise(a,d,301,1443,.003,.51,.36)
for i,a in enumerate([.15,.53,1.18]):
 thump(a,[.155,.12,.17][i],.12,1+i*.043)
def hinge(a,d,g):
 t=sec(d);h=232+72*np.sin(t*4)+16*np.sin(t*31)
 u=np.cumsum(h)*tau/R
 put(f,a,g*np.sin(t*pi/d)**1.1*(np.sin(u)+.54*np.sin(2.02*u)+.16*np.sin(4.1*u))*(.82+.18*np.sin(74*t)),.25,.16)
 noise(a,d,100,711,g*.67,.31)
for a in [6.14,7.51,7.71,85.19,95.22,122.9]:tap(a,.061)
for a,d in [(7.67,1.52),(85.26,.95),(122.29,.58)]:hinge(a,d,.021)
for a,b,step,g in [(5.16,6.66,.41,.022),(18.26,19.98,.29,.027),(24.37,28.32,.231,.034),(36.38,37.85,.47,.023),(44.56,47.76,.4,.031),(67.97,70.72,.35,.027),(83.92,86.21,.34,.025),(86.68,90.05,.51,.026),(92.24,93.46,.41,.017)]:
 for j,stepat in enumerate(np.arange(a,b,step)):
  foot(stepat,-.19,g)
  if a in (18.26,24.37,67.97):foot(stepat+.11,.35,g*.71)
  if a==44.56:
   foot(stepat+.217,.71,.039)
   thump(stepat+.219,.039,.59,.72)
for j,a in enumerate([71.89,72.32,72.83]):
 thump(a,.103,.39,1.83)
 tap(a,.063,.33)
 for h in (619,1233,1791):chirp(a,.33,h,h-4,.024,.42)
for a in (34.37,55.46,59.78,59.91,60.12,73.26,73.55,74.25,75.01,75.7,76.28,77.1):
 tap(a,.028);noise(a,.21,2348,6666,.009)
 chirp(a,.39,153,59,.028)
for a in [13.91,20.21,31.33,39.82,43.52,49.91,53.72,58.42,60.11,61.81,73.42,76.43,81.42,86.18,93.29,104.82,109.54,115.08]:
 chirp(a-.33,1.65,85,49,.043,.08)
for j in range(12):
 a=73.34+j*.397
 h=[294,349,440,466,587,698][j%6]
 chirp(a,1.87,h,h+3,.016,sin(j)*.62)
 noise(a,.86,85,554,.016,sin(j)*.75)
for a in [11.54,17.89,28.26,49.86,59.98,73.23,84.81,119.97]:noise(a-.22,.61,189,1667,.014)
for a in [94.8,95.44,97.56,100.77,111.43,112.06]:
 for j in range(3):noise(a+.118*j,.26,880+j*275,6517,.009+.003*j,-.61+.42*j)
 noise(a+.26,.36,130,1886,.022,.37)
 tap(a+.47,.02)
thump(122.89,.212,.13,.76)
thump(122.962,.083,.32,1.39)
noise(122.84,.29,53,260,.056)
x=np.arange(N)/R
def ramp(a,b):return np.clip((x-a)/(b-a),0,1)
m*=((1-.993*(ramp(27.48,28.25)-ramp(30.87,31.88)))*(.73+.31*ramp(36,109))*(1-ramp(120.86,122.8)))[:,None]
f*=(1-.87*(ramp(27.54,28.24)-ramp(30.75,31.39)))[:,None]
for y,name in [(m,'piano'),(f,'foley')]:
 y*=(1-ramp(123.17,123.44))[:,None]
 wavfile.write(A/(name+'.wav'),R,y.astype('f4'))
# Dialogue remains one 123.120 second take. Feed original PCM directly to the mix.
v=v.astype(float)/32768
s=sosfilt(butter(2,61,fs=R,btype='highpass',output='sos'),v)
s*=db(-22)/rms(s)
pk=maximum_filter1d(abs(s).reshape(-1,48).max(1),size=39)
env=np.repeat(gaussian_filter1d(np.clip((pk-.006)*26,0,1),76),48)
s*=np.repeat(db(-.63*gaussian_filter1d(np.maximum(0,20*np.log10(pk+1.e-9)+9),9)),48)
music=m*db(-2.3-4.8*env[:,None])
fx=f*db(-1.2-2.5*env[:,None])
print('rms',*[round(20*log10(rms(q)),2) for q in (s,music,fx)])
# A filtered, short reflection of the same spoken call, no second performance.
call=sosfilt(butter(2,[160,3600],fs=R,btype='bandpass',output='sos'),s*(ramp(28.18,28.27)-ramp(30.47,30.51)))
for dt,g,p in [(.143,.153,-.5),(.272,.094,.57),(.402,.05,-.23)]:
 k=round(dt*R)
 fx[k:]+=call[:-k,None]*g*np.sqrt([[1-p,1+p]])
s*=1-ramp(122.88,123.115)
wavfile.write(A/'premix.wav',R,(s[:,None]+music+fx).astype('f4'))
target='loudnorm=I=-16:TP=-2:LRA=9'
cmd=['ffmpeg','-hide_banner','-nostats','-y','-i',str(A/'premix.wav'),'-af']
log=sp.run(cmd+[target+':print_format=json','-f','null','-'],capture_output=True,text=True,check=True).stderr
levels=json.loads(log[log.rfind('{'):log.rfind('}')+1])
filt=target+''.join(':'+k+'='+levels[v] for k,v in [('measured_I','input_i'),('measured_TP','input_tp'),('measured_LRA','input_lra'),('measured_thresh','input_thresh'),('offset','target_offset')])
sp.run(cmd+[filt+':linear=true,aresample=48000','-c:a','pcm_s24le',str(A/'mix.wav')],check=True,stderr=sp.PIPE)
print('Mixed',N,'samples')

