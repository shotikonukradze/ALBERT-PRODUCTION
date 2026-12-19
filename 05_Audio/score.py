"""The Ring Detective. Original 96 BPM celesta, strings, glass and foley."""
import numpy as np,json,sys
from scipy.io.wavfile import write
from scipy.signal import butter,sosfilt,fftconvolve
from pathlib import Path
from math import pi
R=48000
conf=json.loads(Path('Episodes/001.json').read_text(encoding='utf8'))
N=R*conf['seconds'];rand=np.random.default_rng(conf['seed'])
music=np.zeros((N,2));fx=music.copy()
def grid(length):return np.arange(round(R*length))/R
def env(t,a,d):return np.minimum(1,t/a)**1.4*np.clip((t[-1]-t)/d,0,1)**1.5
def put(track,when,wave,pan=0):
 i=round(when*R);j=min(N,i+len(wave))
 if i>=j:return
 if i<0:wave=wave[-i:];pan=pan[-i:] if np.ndim(pan) else pan;i=0
 p=np.asarray(pan);l=np.sqrt(.5-p*.46);r=np.sqrt(.5+p*.46)
 track[i:j,0]+=(wave*l)[:j-i];track[i:j,1]+=(wave*r)[:j-i]
def hz(note):return 440*2**((note-69)/12)
def sine(a):return np.sin(2*pi*a)
def note(when,n,length,vol,kind='glass',pan=0,track=music):
 t=grid(length);f=hz(n);ph=t*f
 if kind=='glass':
  wave=sine(ph+.135*np.exp(-t*6)*sine(ph*2.001))+.26*sine(2.002*ph)*np.exp(-t*4)+.12*sine(3.997*ph)*np.exp(-t*11)
  wave*=np.exp(-t*3/length)*env(t,.008,length*.38)
 if kind=='bow':
  wave=(sine(ph-.53*t+.011*sine(t*4.6))+sine(ph+.63*t)+.52*sine(ph*2)+.18*sine(ph*3+.02*sine(4*t)))*.42*env(t,.76,1.46)
 if kind=='cello':
  wave=(sine(ph)+.32*sine(2*ph+.021*sine(t*4.3))+.13*sine(ph*3))*env(t,.065,length*.76)
 if kind=='pluck':
  wave=sine(ph+.28*np.exp(-t*8)*sine(ph))*np.exp(-6*t)*env(t,.008,.23)
 put(track,when,vol*wave,pan)
def noise(t,lo,hi):
 wave=sosfilt(butter(3,[lo,hi],btype='bandpass',fs=R,output='sos'),rand.normal(size=len(t)))
 return wave/wave.std()
def sweep(at,duration,vol,way=1,low=120):
 t=grid(duration);q=t/duration
 body=noise(t,low,low*4)*.46+noise(t,1050,5500)*q**3*.32
 body+=sine((110+low*.25)*t-31*t*q)*.46
 put(fx,at-duration*.62,vol*body*np.sin(q*pi)**3,np.tanh((q-.6)*6)*way)
def impact(at,amp):
 t=grid(1.64)
 put(fx,at,amp*(sine(49*t+5*(1-np.exp(-23*t)))*np.exp(-3.5*t)+.28*noise(t,75,230)*np.exp(-8*t))*env(t,.006,.57))
def chime(at,notes,pan=0,amp=.11):
 for j,n in enumerate(notes):note(at+j*.088,n,1.57,amp/(1+.28*j),'glass',pan*(-1)**j,fx)
chords=[(38,57,62,65,69),(34,53,57,62,65),(41,57,60,65,69),(36,55,60,62,64),
 (38,57,62,65,69),(41,57,60,65,72),(34,53,57,62,65),(36,55,60,64,67),
 (31,55,58,62,65),(34,53,57,62,65),(38,53,57,62,64),(33,55,57,61,64),
 (38,53,57,62,65),(38,52,57,60,64),(34,53,57,62,65),(33,52,55,61,64),
 (41,57,60,65,69),(36,55,60,64,67),(31,53,55,58,62),(34,57,62,65,69),
 (38,53,57,62,65),(33,52,55,61,64),(34,53,57,62,65),(38,53,57,62,69)]
for bar,ch in enumerate(chords):
 base=2.5*bar;dark=12<=bar<=15
 for j,n in enumerate(ch[1:]):note(base+j*.032,n,3.52,.055 if dark else .073,'bow',(-1)**j*.57)
 note(base,ch[0],2.71,.136,'cello')
 for j in range(8):
  at=base+.3125*j
  if (bar in (3,7,11,15,21,23) and j>=5) or dark and j%2:continue
  k=[1,3,2,4,2,3,4,3][j]
  note(at,ch[k]+(0 if dark else 12),.86,.055 if j%2 else .076,'pluck',.48*np.cos(j*1.7))
  if j%4==0 and bar<23:
   t=grid(.52);put(music,at,.136*sine(t*58+2.3*(1-np.exp(-t*32)))*np.exp(-8*t)*env(t,.005,.21))
  if bar in (4,5,6,9,10,13,14,18,19,20) and j%2:
   t=grid(.175);put(music,at,.021*noise(t,3400,8700)*np.exp(-t*33)*env(t,.003,.075),.33*(-1)**(j//2))
for at,ns in [(0,[74,81,77,76]),(5,[72,79,77,81]),(10.625,[81,86,89,88]),(15,[77,81,84,86]),(22.5,[74,81,77,72]),(26.25,[69,74,76]),(32.5,[69,72,76]),(40,[77,84,81,79]),(45,[74,77,79,82]),(50,[81,86,89,88]),(55,[77,81,84,86])]:
 for j,n in enumerate(ns):note(at+[0,.625,.9375,1.875][j],n,1.73,.101 if j in [0,3] else .069,'glass',(-1)**j*.23)
for at,vol in [(.02,.31),(10.43,.34),(21.36,.32),(30.54,.27),(38.73,.22),(40.02,.28),(50.21,.21),(56.7,.31)]:impact(at,vol)
for i,(at,d,v) in enumerate([(.72,1.66,.18),(5.51,.73,.078),(8.59,.78,.08),(10.22,2.1,.29),(12.3,1.35,.125),(15.39,.98,.09),(20.99,2.35,.31),(29.98,1.85,.18),(32.43,1.4,.1),(36.33,1.23,.091),(39.9,1.76,.18),(45.79,1.2,.12),(49.88,1.14,.13),(51.64,1.21,.17),(56.39,1.92,.23)]):sweep(at,d,v,(-1)**i,78 if d>1 else 340)
for at,ns in [(1.47,[86,93]),(8.55,[88,93]),(10.43,[74,81,86,93]),(15.72,[89,93,98]),(18.25,[91,96]),(21.71,[74,81]),(25.72,[84,89]),(27.51,[81]),(38.63,[76,81]),(40.28,[81,84,89]),(46.3,[79,86]),(50.13,[81,86,89]),(53.21,[88,93]),(57.47,[74,81,86]),(59.16,[86,93])]:chime(at,ns,.42)
for start,end in [(10.7,20),(30.5,38.4),(46,53)]:
 for j in range(32):
  at=rand.uniform(start,end);note(at,rand.choice([86,89,93,98,101])+rand.uniform(-.15,.15),rand.uniform(.15,.71),rand.uniform(.007,.037),'glass',rand.uniform(-1,1),fx)
def room(a):
 for ch in (0,1):
  t=grid(1.84);ir=noise(t,240,7300)*np.exp(-t*3.6)*env(t,.031,.62)
  ir*=.31/np.linalg.norm(ir);ir[round((.187+ch*.06)*R)]+=.147
  a[:,ch]+=fftconvolve(a[:,1-ch],ir)[:N]
 a*=env(grid(N/R),.017,1.09)[:,None]
for a in (music,fx):room(a)
def export(name,a):
 write('05_Audio/'+name+'.wav',R,(np.clip(a,-1,1)*32767).astype('int16'))
export('Music',music);export('Effects',fx);export('Mix',np.tanh((music+fx)*1.39)*.92)


