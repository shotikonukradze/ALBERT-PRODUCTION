"""Score and Foley. No external sound libraries or voice services."""
import sys,json
sys.path.insert(0,'08_Reusable_Tools')
from narration import process,RATE as R,wavfile,butter,sosfilt,Path,np
T=2*np.pi
home=Path('05_Audio/Albert/E02')
here=Path('Episodes/002')
rng=np.random.default_rng(862)
score=np.zeros((R*60,2));fx=score.copy()
def sec(n):return np.arange(round(n*R))/R
def lay(bus,t,x,pan=0,echo=0):
 for k,d in enumerate([0,.103,.217,.35,.57,.74,1.04]):
  s=round((t+d)*R);p=pan*(-1)**k
  bus[s:s+len(x)]+=x[:,None]*np.sqrt([[1-p,1+p]])*(1 if k==0 else echo*.63**(k-1))
  if not echo:break
def chord(t,n,note,lvl,pan,pluck=False):
 x=sec(n);f=440*2**((note-69)/12);p=T*f*x
 if pluck:
  v=np.sin(p)+.3*np.sin(2.003*p)*np.exp(-4*x)+.17*np.sin(3.006*p)*np.exp(-7*x)
  env=np.exp(-2.7*x)*(1-np.exp(-127*x))*np.minimum((n-x)*9,1)
 else:
  v=.57*np.sin(p)+.36*np.sin(p*1.0021+.8)+.33*np.sin(p*.9984)+.22*np.sin(2*p+.13*np.sin(x*T*4.1))+.086*np.sin(3*p)
  env=np.minimum(1,x/.67)*np.minimum(1,(n-x)/1.08)*(.84+.16*np.sin(3*x))
 lay(score,t,lvl*env*v,pan,.155)
for i,tones in enumerate([(38,45,53,60,64),(34,41,50,57,60),(41,48,52,57,60),(36,43,52,55,62),(38,45,53,57,64),(33,40,52,55,60),(34,41,53,57,62),(36,43,50,55,64),(38,45,53,57,60),(31,38,50,57,58),(34,41,50,57,64),(33,40,52,58,61),(38,45,53,57,64),(36,43,52,55,62),(34,41,53,57,60),(33,40,52,58,62)]):
 a=i*3.28
 for j,v in enumerate(tones):chord(a+.026*j,4.26,v,[.043,.032,.025,.022,.015][j],[0,.25,-.43,.53,-.26][j])
 for j,k in enumerate([2,4,3,1,2,3,4,3]):
  if (i<3 and j%3) or i in (5,6,11):continue
  chord(a+j*.41,1.93,tones[k]+(12 if j%4==1 else 0),.043 if i<14 else .057,.42*np.sin(j*2),True)
def wind(t,n,f1,f2,vol,pan=0,shape=1,rate=0):
 x=sec(n);a=sosfilt(butter(2,[f1,f2],btype='bandpass',fs=R,output='sos'),rng.standard_normal(len(x)))
 a=a/np.std(a)*vol*np.sin(np.pi*x/n)**shape
 if rate:a*=.52+.48*np.sin(T*x*rate)
 lay(fx,t,a,pan)
def sweep(t,n,f,end,vol,pan=0,power=1):
 x=sec(n);p=T*x*(f+(end-f)*x/(2*n))
 lay(fx,t,(np.sin(p)+.28*np.sin(p*2.007))*vol*np.sin(np.pi*x/n)**power,pan,.126)
def thud(t,f=80,v=.15):
 x=sec(1.94)
 lay(fx,t,v*np.sin(T*(.49*f*x+f*.092*(1-np.exp(-12*x))))*(1-np.exp(-174*x))*np.exp(-3.7*x),0,.13)
def ring(t,f,v=.058):
 x=sec(1.82);p=T*x*f
 lay(fx,t,(np.sin(p)+.42*np.sin(2.617*p)+.15*np.sin(4.11*p))*np.exp(-4.44*x)*v*np.minimum(1,x*615),.26,.17)
wind(0,3.9,120,580,.012,-.4,.25);wind(0,4,68,204,.021,.21,.4)
for a in [.5,1.3,2.8]:
 sweep(a,.18,1764,2140,.01,-.62);sweep(a+.21,.166,2120,1482,.008,-.52)
for a in [4.42,11.5,14.54,26.05,36.12,41.28,49.23]:
 wind(a-.91,1.68,96,759,.044,-.46,2);wind(a-.56,1.18,510,3111,.019,.42,2)
 thud(a,102,.149)
sweep(3.5,1.6,142,590,.044);ring(5.76,880,.036)
sweep(11.75,2.3,260,193,.038,-.36);sweep(11.75,2.24,386,295,.031,.2)
for a,n in [(11.47,14.52),(35.81,3.58)]:
 wind(a,n,49,163,.038,0,.3);wind(a,n,179,961,.015,-.46,.37,6.6)
 j=.09
 while j<n-.34:
  wind(a+j,.082,90,421,.031,.35);wind(a+j+.084,.063,248,716,.015,-.27)
  j+=.346*(1+max(0,a+j-38.2)*2+np.clip(min(a+j-17.62,22.72-a-j),0,1)*4)
wind(12.92,1.93,170,1522,.038,.32);ring(16.62,1108)
wind(17.34,.49,460,3741,.031,.21,2);ring(17.61,1318,.081)
sweep(17.6,2.52,319,738,.023,.47);sweep(20.3,2.38,744,341,.018,.26)
for j in [18.87,20.144,21.42]:ring(j,1760,.019)
wind(22.685,.116,206,2422,.069,.32);thud(22.72,237,.131);ring(22.72,1182,.061)
for j,a in enumerate([23.49,26.04,28.42,29.66,30.27,32.81,43.03,45.46,47.7]):
 ring(a,[523.25,659.25,783.99,1046.5][j%4],.043)
wind(38.08,1.46,601,2493,.033,.46);sweep(38.18,1.25,1150,628,.036,-.31);thud(38.43,139,.217);wind(38.34,.283,132,793,.05)
for a in [49.45,50.39,51.05,51.53,51.94,52.23]:thud(a,135,.155)
sweep(49.2,3.94,61,403,.055,.22);wind(49.01,4.95,80,718,.049,0,1.5)
for bus,name in [(score,'score'),(fx,'foley')]:
 bus*=np.clip((52.526-sec(60))/.016,0,1)[:,None]
 assert np.max(abs(bus))<1
 wavfile.write(home/(name+'.wav'),R,np.round(bus*32767).astype(np.int16))
cfg={'fps':60,'source_seconds':57.68,'duration':60,'phrases':[[.16,57.48,.16,(here/'script.txt').read_text('utf8')]]}
process(cfg,home/'narration.mp3',home/'score.wav',home/'foley.wav',home,Path('09_Cache/e02/phrase_markers.srt'))
raw=wavfile.read(home/'original_48k.wav')[1]
assert np.array_equal(raw,wavfile.read(home/'dialogue_raw.wav')[1][:len(raw)])
print('PCM matches source',len(raw))

