"""Verify the decoded deliveries, every caption window and the rendered scene sequence."""
from build import MASTER, FPS, N, shots, timers, cues, EP, PRE, sp, Image, np, Path, json, hashlib, sys
from scipy.io import wavfile
from scipy.signal import correlate
A=Path('05_Audio/Albert/E03');qa=Path('13_Quality_Control')
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
assert digest(A/'source.mp3')=='e1d018f111d5aaef4f323a451312df51e62c51efec32fee5f3dd3ece1aa39a87'
r,ref=wavfile.read(A/'raw.wav')
assert r==48000 and len(ref)==4243200
ref=ref.astype(np.float32)/32768
assert ' '.join(c[2] for c in cues)==' '.join(line.split(' ',1)[1].replace(' | ',' ') for line in (EP/'script.txt').read_text('utf-8-sig').splitlines() if line.strip())
assert all(a[1]<=b[0] for a,b in zip(cues,cues[1:]))
assert cues[-1][2]=='შენ რამდენ ხანს გაუძლებდი გაჩერებულ სამყაროში?'
results={}
for path in [MASTER,Path('06_Previews/ALBERT_STOP_TIME_Mobile_720p.mp4')]:
 if not path.is_file() and '--master' in sys.argv:continue
 info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)]))
 v,a=info['streams'];assert int(v['nb_frames'])==N and v['r_frame_rate']=='30/1'
 assert float(v['duration'])==float(a['duration'])==88.4
 assert 'wonderloop' not in json.dumps(info).lower()
 if path==MASTER:assert info['format']['tags']['artist']=='ALBERT'
 raw=sp.check_output(['ffmpeg','-v','error','-xerror','-i',str(path),'-vn','-ar','48000','-ac','1','-f','f32le','-'])
 buf=np.frombuffer(raw,np.float32)
 offsets=[];strength=[]
 for a,b,line in cues:
  i=max(4800,round(a*r));j=min(len(ref)-4800,round(b*r))
  x=ref[i:j];y=buf[i-4800:j+4800]
  cc=correlate(y,x,mode='valid');lag=int(cc.argmax())
  strength.append(float(cc[lag]/np.sqrt((x*x).sum()*(y[lag:lag+len(x)]**2).sum())))
  offsets.append(lag-4800)
 print(path, max(map(abs,offsets)),min(strength),flush=True)
 assert max(map(abs,offsets))<480 and min(strength)>.65
 with path.open('rb') as f:h=f.read(200000)
 assert 0<h.find(b'moov')<h.find(b'mdat')
 results[path.name]=dict(sha256=digest(path),bytes=path.stat().st_size,faststart=True,windows=len(offsets),max_offset_samples=max(map(abs,offsets)),minimum_correlation=min(strength))
 if path!=MASTER:
  assert path.stat().st_size<15000000
  rec=json.loads((qa/(path.stem+'.json')).read_text())
  assert rec['master_sha256']==digest(MASTER) and rec['sha256']==digest(path)
frames=[.8,3.77,6.98,9.82,11.89,16.27,21.52,25.67,32.49,38.45,44.07,48.7,53.86,59.69,64.53,65.29,67.19,69.22,73.66,76.2,80.55,84.54,86.68,88.25]
assert all(any(start<t<stop for t in frames) for start,stop in zip(timers,timers[1:]+[88.4]))
select='+'.join('eq(n\\,'+str(round(t*FPS))+')' for t in frames)
data=sp.check_output(['ffmpeg','-v','error','-xerror','-i',str(MASTER),'-vf','select='+select+',scale=180:320:in_color_matrix=bt709','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-'])
images=np.frombuffer(data,np.uint8).reshape(-1,320,180,3)
assert len(images)==len(frames)
sheet=Image.new('RGB',(1080,1280))
for i,im in enumerate(images):
 assert im.std()>16
 sheet.paste(Image.fromarray(im),(180*(i%6),320*(i//6)))
sheet.save(PRE/'delivery.jpg',quality=94)
(qa/'ALBERT_SYNC.json').write_text(json.dumps(dict(deliveries=results,shot_count=len(shots),review_frames=frames),indent=2),'utf8',newline='\n')

