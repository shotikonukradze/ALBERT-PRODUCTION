"""Local bridge for the unmodified Astra releases. No render on setup or verify."""
from pathlib import Path
import sys,os,json,hashlib,subprocess as sp,shutil,importlib.metadata as meta,ast,re,wave,math
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
OLD=Path(os.environ.get('ALBERT_ORIGINAL','D:/Astra_Animation_Studio'))
MF=Path('D:/DataLabTools')
T=Path('12_Templates/illustrated')
def read(p):return Path(p).read_text('utf-8-sig')
def data(p):return json.loads(read(p))
def sha(p):
 with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def require(x,msg):
 if not x:raise SystemExit(str(msg))
def execute(*args,**kw):sp.run([str(a) for a in args],check=True,**kw)
def py(*args):execute(sys.executable,'-B',*args)
def deps():
 require(sys.version_info[:2]==(3,12) and sys.maxsize>2**32,'Use Python 3.12 x64')
 for path in ('requirements.lock','Episodes/003/drawing-requirements.txt'):
  for row in read(path).splitlines():
   name,v=row.split('==')
   try:installed=meta.version(name)
   except meta.PackageNotFoundError:installed=None
   require(installed==v,'Missing pin '+row)
 import skia,moderngl,glcontext,scipy.signal,PIL.Image,yaml,numpy
def external():
 for name,ref in data('TOOLS.json').items():
  p=shutil.which(name) if ref['location']=='PATH' else MF/ref['location']
  require(p and Path(p).is_file(),'Missing '+name+' under '+ref['location'])
  require(sha(p)==ref['sha256'],'Version differs from the workstation: '+name)
 enc=sp.check_output(['ffmpeg','-hide_banner','-encoders'],stderr=sp.STDOUT)
 require(all(k in enc for k in [b'h264_nvenc',b'libx264',b'aac']),'FFmpeg encoder missing')
def paths(i):return Path('Episodes')/i,Path('05_Audio/Albert')/('E'+i[1:]),Path('09_Cache')/('e'+i[1:]),Path('06_Previews')/('E'+i[1:])
def ensure(i):
 for d in paths(i)[1:]:d.mkdir(exist_ok=True,parents=True)
def verify():
 deps();external()
 manifest=data('SOURCE_FILES.json')
 for name,d in manifest.items():require(Path(name).is_file() and sha(name)==d,'Archive drift: '+name)
 mods={Path(p).stem for p in manifest if p.endswith('.py')}|sys.stdlib_module_names|{'skia','moderngl','numpy','PIL','scipy','yaml','glcontext'}
 for name in manifest:
  if name.endswith('.json'):data(name)
  if not name.endswith('.py'):continue
  s=read(name);compile(s,name,'exec')
  for node in ast.walk(ast.parse(s)):
   imports=[a.name for a in node.names] if isinstance(node,ast.Import) else [node.module] if isinstance(node,ast.ImportFrom) else []
   for mod in imports:require(mod.split('.')[0] in mods,(name,mod))
   if isinstance(node,ast.Constant) and isinstance(node.value,str):
    x=node.value
    if re.fullmatch(r'(03_Assets|04_Animations|08_Reusable_Tools|Episodes)/[\w./-]+\.(png|jpg|ttf|glsl|frag|vert|json|py)',x):
     require(Path(x).is_file(),x)
 for item in data('ASSET_MANIFEST.json')['assets']:
  name=Path(item['file'])
  if name.parts[0] in ('03_Assets','13_Quality_Control'):require(name.is_file(),name)
 for n in range(2,7):
  i=f'{n:03}';e,_,cache,_=paths(i);ensure(i)
  target=cache/'aligned';target.mkdir(exist_ok=True)
  for j in (e/'alignment-source').glob('*.json'):
   if not (target/j.name).exists():shutil.copyfile(j,target/j.name)
  if n==2:
   py('-c',"import sys;sys.path.insert(0,'Episodes/002');import stage;assert stage.cfg")
  if n>=3:
   require(len(list((e/'alignment-source').glob('*.json')))==len([s for s in read(e/'script.txt').splitlines() if s.strip()]),i+' alignment count')
   py('-c',f"import sys;sys.path.insert(0,'{e.as_posix()}');import build as b; assert b.N and b.FPS; from paint import font; assert font(29).measureText('ალბერტი')>0; print('{i}',b.N,b.FPS)")
 py('-c',"import sys;sys.path.insert(0,'08_Reusable_Tools');import saturn_v2,voice_finish;assert saturn_v2.C")
 for tag,r in data('RELEASES.json').items():
  require(data(Path('13_Quality_Control')/(Path(r['name']).stem+'.json'))['sha256']==r['sha256'],tag)
 for p in T.glob('*.py'):compile(read(p),str(p),'exec')
 for title,body in adapt('099',60*60).items():compile(body,title,'exec')
 if OLD.is_dir():
  for f,d in data('LOCAL_AUDIO.json').items():require(sha(OLD/f)==d,'Local audio mismatch: '+f)
 py('test_template.py')
 print('Verified',len(manifest),'archive files, required tools, episode imports, fonts, alignment inputs, release receipts and template compilation. No renders.')
def restore(i):
 ensure(i)
 if i=='001':
  for stem in ('FINAL_VIDEO','FINAL_VIDEO_V2'):
   p=Path('07_Final_Videos')/(stem+'.mp4')
   d=data(Path('13_Quality_Control')/(stem+'.json'))['sha256']
   require(sha(p if p.is_file() else OLD/p)==d,'Saturn parent mismatch '+str(p))
   if not p.exists():shutil.copyfile(OLD/p,p)
 prefix='05_Audio/Albert/E'+i[1:]+'/'
 for name,digest in data('LOCAL_AUDIO.json').items():
  if not (name.startswith(prefix) or (i=='001' and ('/E0' not in name))):continue
  p=Path(name)
  if p.exists():require(sha(p)==digest,'Existing audio differs. Keep '+name);continue
  require(sha(OLD/name)==digest,'Local input differs: '+name)
  p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(OLD/name,p)
def between(s,a,b):return s[s.index(a):s.index(b)]
def adapt(i,count):
 # Copy only timeline-dependent entry points. Drawing, environments and actor stay shared.
 e=Path('Episodes/006')
 def src(n):return read(e/(n+'.py'))
 def sub(s):return s.replace('Episodes/006','Episodes/'+i).replace('E06','E'+i[1:]).replace('e06','e'+i[1:])
 build=sub(src('build')).replace('ALBERT_PART_3','ALBERT_'+i).replace('6552',str(count)).replace('გაუჩინარებული ქალაქი · ნაწილი 3','ALBERT '+i)
 build=build[:build.index('  ranges=[(round')]+"  ranges=[(round(a*FPS),round(b*FPS)) for a,b in clips]\n"+build[build.index('  folder=PRE'):]
 build=build[:build.index(' files=[' )]+""" sources=sorted([*EP.glob('*.py'),EP/'timing.json',*[f for d in ['03_Assets/Albert','04_Animations','08_Reusable_Tools','Episodes/003','Episodes/004','Episodes/005','Episodes/006'] for f in Path(d).glob('*.py')],Path('03_Assets/fonts/georgian-bold.ttf')])
 return hashlib.sha256(b''.join(p.read_bytes() for p in sources)).hexdigest()[:14]
"""+build[build.index("if __name__"):]
 film=src('film')
 film="from scenes import *\ntimers=[a for a,f in shots]\ncues=tracks['cues']\n"+between(film,'@lru_cache(None)','def draw')
 film=film.replace('(11,20)','occlusions').replace('(6,8,17)','flashes')+read(T/'draw.py')
 sound=sub(src('sound'))
 sound=between(sound,'"""Original','# Three returns')+between(sound,'def tap','for on,d in')+between(sound,'def tick','for on,h,g in')
 sound=sound.replace('round(R*109.2)','round(R*'+str(count)+'/60)').replace('len(v)==','0<len(v)<=')
 orig=src('sound')
 sound+=read(T/'soundtrack.py')+'\n'+orig[orig.index('x=np.arange(N)/R'):]
 sound=sound[:sound.index('m*=((.8')]+sound[sound.index('for y,name in'):]
 sound=sound.replace('108.71,108.78','cut-.09,cut-.02').replace('108.73,108.79','cut-.02,cut-.005').replace('109.20 second','continuous')
 check=src('check').replace('ALBERT_PART_3','ALBERT_'+i).replace('6552',str(count)).replace('6528','cutframe').replace('6527','cutframe-1')
 check=check.replace('assert frames==',f"cutframe=json.loads(Path('Episodes/{i}/episode.json').read_text('utf8'))['cut_frame']\nassert frames==")
 check=check.replace("=24\n","=frames-cutframe\n").replace("'108.84'","str(cutframe/60+.04)").replace('>67000','>int((frames-cutframe)/60*192000)-11000').replace('=0.4\n','=(frames-cutframe)/60\n')
 return {'build.py':build,'film.py':film,'scenes.py':sub(read(T/'scenes.py')),'sound.py':sound,'check.py':check,'look.py':read(T/'look.py')}

def new(i,script,voice,directions):
 e,a,c,_=paths(i)
 require(int(i)>6 and not any(p.exists() for p in paths(i)), 'Choose an unused ID above 006')
 words=read(script);brief=read(directions)
 require(words.strip() and brief.strip() and Path(voice).is_file(),'Three inputs required')
 e.mkdir();ensure(i)
 # The supplied take stays under the ignored local audio root.
 v=a/('source'+Path(voice).suffix.lower())
 shutil.copyfile(voice,v)
 execute('ffmpeg','-nostdin','-v','error','-n','-i',v,'-vn','-ac','1','-ar','48000','-c:a','pcm_s16le',a/'raw.wav')
 with wave.open(str(a/'raw.wav')) as wav:samples=wav.getnframes()
 count=math.ceil(samples/800)+36
 cfg=dict(episode=i,voice_sha256=sha(v),raw_samples=samples,cut_frame=count-30,frames=count)
 (e/'episode.json').write_text(json.dumps(cfg,indent=2),'utf8')
 (e/'script-original.txt').write_text(words,'utf8')
 (e/'directions.md').write_text(brief,'utf8')
 (e/'phrases.txt').touch()
 for name,s in adapt(i,count).items():(e/name).write_text(s,'utf8')
 print('Prepared',e,'duration',samples/48000,'s. Block phrases.txt, then run align.')
def align(i):
 e,a,c,_=paths(i)
 rows=[s.split(maxsplit=2) for s in read(e/'phrases.txt').splitlines() if s.strip()]
 cfg=data(e/'episode.json');duration=cfg['raw_samples']/48000
 require(rows and all(len(r)==3 for r in rows),'Expected start end text')
 parts=lambda text:re.findall('[ა-ჰ]+',text)
 clean=lambda s:''.join(s.replace('|','').split())
 require(clean(read(e/'script-original.txt'))==clean(' '.join(z for x,y,z in rows)),'Georgian wording or punctuation differs')
 end=0
 for x,y,s in rows:
  require(end<=float(x)<float(y)<=duration and all(parts(g) for g in s.split('|')),s)
  end=float(y)
 sig=hashlib.sha256((e/'phrases.txt').read_bytes()+sha(a/'raw.wav').encode()).hexdigest()
 receipt=c/'alignment.sha256'
 if receipt.exists() and read(receipt)==sig and (e/'timing.json').exists() and (e/'ALBERT_KA.srt').exists():
  print('Reusing verified alignment');return
 tmp=c/sig[:14];tmp.mkdir(exist_ok=True)
 (e/'script.txt').write_text('\n'.join(x+' '+s for x,y,s in rows),'utf8')
 s=read('Episodes/006/align.py').replace('Episodes/006',e.as_posix()).replace('09_Cache/e06',tmp.as_posix()).replace('E06','E'+i[1:]).replace('109.2',str(duration))
 s=s[:s.index('ends=')]+'ends='+str([float(y) for x,y,z in rows])+'\n'+s[s.index('def parts'):]
 (e/'align.py').write_text(s,'utf8')
 t=read('Episodes/006/timing.py').replace('108.70',str(min(end+.14,cfg['cut_frame']/60))).replace('108.7\n',str(min(end+.14,cfg['cut_frame']/60))+'\n')
 (e/'timing.py').write_text(t,'utf8')
 py(e/'align.py')
 mf=MF/'envs/mfa'
 env=os.environ.copy()
 env.update(CONDA_PREFIX=str(mf),MFA_ROOT_DIR=str(MF/'mfa'),OMP_NUM_THREADS='1',PATH=os.pathsep.join(map(str,[mf,mf/'Library/bin',mf/'Scripts',env['PATH']])))
 env.pop('PYTHONPATH',None)
 root=tmp.resolve()
 if len(list((tmp/'aligned').glob('line*.json')))!=len(rows):
  execute(mf/'Scripts/mfa.exe','align',root/'input',root/'ka.dict','georgian_cv',root/'aligned','--single_speaker','--output_format','json','--beam','100','--retry_beam','400','--num_jobs','3','--temporary_directory',root/'mfa',env=env)
 py(e/'timing.py')
 receipt.write_text(sig,'utf8')
def inspect_original():
 # Read-only verification of source archive and local mirrors.
 for name,d in data('SOURCE_FILES.json').items():
  if name.startswith('12_Templates/legacy/'):src=OLD/Path(name).stem
  elif '/alignment-source/' in name:src=OLD/'09_Cache'/('e'+name.split('/')[1][1:])/'aligned'/Path(name).name
  else:src=OLD/name
  if src.is_file():require(sha(src)==d,'Source mismatch '+name)
 for tag,r in data('RELEASES.json').items():require(sha(OLD/'07_Final_Videos'/r['name'])==r['sha256'],tag)
 print('Original studio and master hashes match')
def main(cmd='help',i='',*args):
 if cmd=='dependencies':return deps()
 if cmd=='verify':return verify()
 if cmd=='originals':return inspect_original()
 if cmd=='help':print('originals | setup | verify | restore ID | new ID SCRIPT VOICE DIRECTIONS | align ID | preview ID | mix ID | render ID | check ID');return
 require(re.fullmatch(r'\d{3}',i) and 0<int(i)<100,'ID must be 001..099')
 if cmd=='new':return new(i,*args)
 e,a,c,pre=paths(i)
 if cmd=='restore':
  require(int(i)<=6,'Archive only');return restore(i)
 if i in ('001','002'):
  f=Path('07_Final_Videos')/data('RELEASES.json')['episode-'+i]['name']
  if cmd=='check':return py('08_Reusable_Tools/verify.py',f)
  require(cmd=='render' and not f.exists(),'Use render on a clean destination, or check')
  restore(i)
  if i=='001':return py('08_Reusable_Tools/voice_finish.py')
  py(e/'build.py','master');return py('08_Reusable_Tools/verify.py',f)
 require(e.is_dir(),'Missing episode directory')
 ensure(i)
 if cmd=='align':
  require(int(i)>6,'Archived timing already exists');return align(i)
 if cmd=='preview':
  if i=='003':return py(e/'preview.py',0,4,12,19,28,37,48,62,70,82)
  return py(e/'look.py')
 if cmd=='mix':
  require((a/'raw.wav').exists(),'Restore the local take first')
  return py(e/'sound.py')
 if cmd in ('render','check'):
  master=Path('07_Final_Videos')/(data('RELEASES.json')['episode-'+i]['name'] if int(i)<=6 else 'ALBERT_'+i+'.mp4')
  if cmd=='render':
   require(not master.exists(),'Master already present. Use check or a new ID.')
   if int(i)>6:
    require((e/'timing.json').exists(),'Align the supplied script first')
    py('-c',f"import sys;sys.path.insert(0,'{e.as_posix()}');import film;assert all(film.split(c[2],29,465) for c in film.cues)")
   if int(i)>6 or not (a/'mix.wav').exists():py(e/'sound.py')
   py(e/'build.py','master')
  require(master.is_file(),master)
  if i=='003':py('08_Reusable_Tools/verify.py',master,'--fps30')
  else:py(e/'check.py')
  return
 raise SystemExit('Unknown operation')
if __name__=='__main__':main(*sys.argv[1:])

