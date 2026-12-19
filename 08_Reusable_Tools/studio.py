"""Interactive, local launcher. New stories run in an interactive ChatGPT-authenticated Codex session."""
from pathlib import Path
import sys,os,shutil,subprocess as sp,json,re
root=Path(__file__).resolve().parents[1];os.chdir(root)
for folder in ['01_References','02_Scripts','05_Audio','06_Previews','07_Final_Videos','09_Cache','10_Backups','13_Quality_Control','Episodes']:
 Path(folder).mkdir(exist_ok=True)
def run(*args):sp.run([sys.executable,*args],check=True)
def cues(ep):
 c=json.loads(Path('Episodes',ep+'.json').read_text('utf8'))
 def clock(t):
  t=round(t*1000);return f'{t//3600000:02}:{t//60000%60:02}:{t//1000%60:02},{t%1000:03}'
 rows=c['beats'];end=0
 for a,b,txt,_ in rows:
  assert end<=a<b<=c['seconds'] and txt.strip()
  end=b
 srt='\n\n'.join(f'{i+1}\n{clock(a)} --> {clock(b)}\n{s}' for i,(a,b,s,_) in enumerate(rows))
 Path('02_Scripts',ep+'_KA.srt').write_text(srt+'\n',encoding='utf8')
GUIDES=('STORYTELLING_STYLE.md','RETENTION_GUIDE.md','ALBERT_PERSONALITY.md','CINEMATIC_QUALITY_GUIDE.md')
def episode_brief(ep,prompt):
 template=Path('12_Templates/NEW_EPISODE.md').read_text('utf8').replace('{ID}',ep)
 guides=[Path(g).read_text('utf8').strip() for g in GUIDES]
 return '\n\n'.join([template,*guides,'Creative topic supplied by the user',prompt])
def new(prompt,dry=False):
 prompt=prompt.strip()
 if not prompt or len(prompt)>2500:raise ValueError('Enter a short episode idea')
 number=max([int(x.stem) for x in Path('Episodes').iterdir() if x.stem.isdigit() and (x.is_dir() or x.suffix=='.json')]+[0])+1
 ep=f'{number:03}'
 brief=Path('09_Cache',ep+'_request.txt')
 text=episode_brief(ep,prompt)
 if dry:
  assert all(Path(g).read_text('utf8').strip() in text for g in GUIDES)
  assert text.endswith(prompt) and '{ID}' not in text
  print('Ready',ep,len(GUIDES),'guides included');return
 brief.write_text(text,encoding='utf8')
 cli=shutil.which('codex')
 if not cli and os.name=='nt':
  folder=sp.run(['powershell.exe','-NoProfile','-Command',"(Get-AppxPackage -Name OpenAI.Codex).InstallLocation"],text=True,capture_output=True).stdout.strip()
  candidate=Path(folder)/'app/resources/codex.exe'
  if folder and candidate.is_file():cli=str(candidate)
 if not cli:print('Open the studio in Codex and use',brief);return
 status=sp.run([cli,'login','status'],capture_output=True,text=True)
 if status.returncode or 'using chatgpt' not in (status.stderr+status.stdout).lower():
  print('Brief saved at',brief,'Use a ChatGPT sign-in in Codex. API auth is disabled here.');return
 sp.run([cli,'-C',str(root),'--sandbox','workspace-write','-c','analytics.enabled=false','Read '+brief.as_posix()+' and produce the requested episode in this studio. Use the existing subscription only.'],check=True)
def main():
 args=sys.argv[1:]
 if args and args[0]=='--self-test':
  new('A scene about light',True);cues('001');assert shutil.which('ffmpeg') and shutil.which('ffprobe')
  print('Tools and cues OK');return
 if args and args[0]=='cues':
  assert re.fullmatch('[0-9]+',args[1]);cues(args[1]);return
 print('\nWONDERLOOP    /    ASTRA    2.0\n\n1   Watch The Ring Detective (original)\n2   Produce a new episode with Codex\n3   Rebuild or resume episode 001\n4   Mix 05_Audio/Voice.wav into a separate E01 master\n5   Verify E01\n6   Rebuild Albert sheet\n7   Watch Saturn V2\n8   Resume Saturn V2 and verify\n9   Watch Saturn V3 with Georgian narration\nA   Watch Earth Rotation (Episode 02)\nB   Watch the phone copy\nC   Resume Episode 02 and verify\n')
 choice=input('Choose 1-9 or A-C or press Enter to exit  ').strip()
 choice=choice.upper()
 if choice=='A':os.startfile(root/'07_Final_Videos/EP02_EARTH_ROTATION.mp4')
 elif choice=='B':os.startfile(root/'06_Previews/EP02_EARTH_ROTATION_MOBILE.mp4')
 elif choice=='C':
  Path('09_Cache/e02').mkdir(parents=True,exist_ok=True)
  run('Episodes/002/audio.py')
  run('Episodes/002/build.py','master')
  run('08_Reusable_Tools/verify.py','07_Final_Videos/EP02_EARTH_ROTATION.mp4')
 elif choice=='1':os.startfile(root/'07_Final_Videos/FINAL_VIDEO.mp4')
 elif choice=='2':new(input('Your episode idea  '))
 elif choice=='3':
  cues('001');run('04_Animations/render.py','master');run('05_Audio/score.py');run('08_Reusable_Tools/mux.py');run('08_Reusable_Tools/verify.py')
 elif choice=='4':
  if not Path('05_Audio/Voice.wav').is_file():print('Add a timed 60 second recording as 05_Audio/Voice.wav');input('Enter to close');return
  run('04_Animations/render.py','master');run('08_Reusable_Tools/mux.py','--voice');run('08_Reusable_Tools/verify.py','07_Final_Videos/FINAL_VIDEO_VO.mp4')
 elif choice=='5':run('08_Reusable_Tools/verify.py')
 elif choice=='6':run('04_Animations/sheet.py')
 elif choice=='7':os.startfile(root/'07_Final_Videos/FINAL_VIDEO_V2.mp4')
 elif choice=='8':
  run('08_Reusable_Tools/saturn_v2.py','master')
  run('08_Reusable_Tools/verify.py','07_Final_Videos/FINAL_VIDEO_V2.mp4')
 elif choice=='9':os.startfile(root/'07_Final_Videos/FINAL_VIDEO_V3_VOICED.mp4')
 if choice in ('3','4','5','6','8','C'):input('Finished. Enter to close  ')
if __name__=='__main__':main()
