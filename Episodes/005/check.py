"""Full picture and sound decode. Store an auditable receipt, including motion after downsampling."""
import hashlib,json,subprocess as sp,sys
from pathlib import Path
import numpy as np
from PIL import Image
file=Path(sys.argv[1] if len(sys.argv)>1 else '07_Final_Videos/ALBERT_VANISHING_CITY_PART_2.mp4')
fps=30 if '--fps30' in sys.argv[2:] else 60
qa=Path('13_Quality_Control');qa.mkdir(exist_ok=True)
def probe(*cmd):return sp.check_output(cmd,text=True,encoding='utf8')
v,a=json.loads(probe('ffprobe','-loglevel','error','-show_entries','stream=width,height,r_frame_rate,nb_frames,sample_rate,codec_name,duration,bit_rate,pix_fmt,channels,color_space','-of','json',str(file)))['streams']
assert (v['width'],v['height'],v['r_frame_rate'],v['codec_name'],v['pix_fmt'])==(1080,1920,f'{fps}/1','h264','yuv420p')
assert a['codec_name']=='aac' and a['sample_rate']=='48000' and abs(float(a['duration'])-float(v['duration']))<.03
frames=int(v['nb_frames'])
assert frames==round(fps*float(v['duration']))
raw=sp.check_output(['ffmpeg','-xerror','-loglevel','error','-i',str(file),'-vf','scale=90:160:flags=area,format=gray','-an','-fps_mode','passthrough','-f','rawvideo','-'])
y=np.frombuffer(raw,np.uint8).reshape(-1,160,90)
assert len(y)==frames
delta=np.mean(np.abs(np.diff(y.astype(np.int16),axis=0)),axis=(1,2))
stats={'frames_decoded':len(y),'identical_neighbors_at_90x160':int((delta==0).sum()),'change_min':float(delta.min()),'change_mean':float(delta.mean()),'strongest_changes_s':[round((i+1)/fps,3) for i in np.argsort(delta)[-10:].tolist()],'min_mean_luma':float(y.mean((1,2)).min())}
assert frames==7440 and y[7410:].max()<8 and y[7409].mean()>10
stats['black_hold_frames']=30
stats['exact_repeats_before_cut']=int((delta[:7410]==0).sum())
print('Motion before cut',stats['exact_repeats_before_cut'],flush=True)
assert not stats['exact_repeats_before_cut']
loud=sp.run(['ffmpeg','-hide_banner','-xerror','-i',str(file),'-vn','-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True,check=True).stderr
levels=json.loads(loud[loud.rfind('{'):loud.rfind('}')+1])
assert float(levels['input_tp'])<-1
silence=sp.check_output(['ffmpeg','-v','error','-ss','123.5','-i',str(file),'-vn','-f','s16le','-'])
assert len(silence)>90000 and max(silence)==0
stats['silent_black_tail_s']=0.5
receipt=dict(video=v,audio=a,motion=stats,levels={k:v for k,v in levels.items() if k.startswith('input')},sha256=hashlib.sha256(file.read_bytes()).hexdigest())
(qa/(file.stem+'.json')).write_text(json.dumps(receipt,indent=2))
print(json.dumps(receipt))
sp.run(['ffmpeg','-v','error','-y','-i',str(file),'-vf',f"fps=24/{v['duration']},scale=180:320,tile=6x4",'-frames:v','1','-q:v','2',str(qa/(file.stem+'.jpg'))],check=True)

# Every verified full-size master also gets an independently checked phone copy.
sys.path.insert(0,'08_Reusable_Tools')
from mobile import export
export(file)
