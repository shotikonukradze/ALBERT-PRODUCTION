"""Regression test using episode 006 in memory. No episode directory or frames."""
from pathlib import Path
from types import ModuleType
import sys
from unittest.mock import patch
import production as bridge

def run():
 files=bridge.adapt('099',6552)
 # Only substitute existing data and a callable. Nothing in this test draws.
 timing=Path('Episodes/006/timing.json').read_text('utf8')
 read_text=Path.read_text
 def read(self,*args,**kwargs):
  if self.as_posix()=='Episodes/099/timing.json':return timing
  if self.as_posix()=='Episodes/099/episode.json':return '{"cut_frame":6528,"frames":6552}'
  return read_text(self,*args,**kwargs)
 with patch.object(Path,'read_text',read):
  for name in ('scenes','film','build'):
   module=ModuleType(name)
   sys.modules[name]=module
   code=files[name+'.py'].replace('shots=[]','shots=[(0,startle)]')
   exec(compile(code,name,'exec'),module.__dict__)
 b=sys.modules['build']
 assert b.N==6552 and b.FPS==60 and b.EP.as_posix()=='Episodes/099'
 assert str(b.MASTER.name)=='ALBERT_099.mp4'
 assert b.TMP.as_posix()=='09_Cache/e99' and b.PRE.as_posix()=='06_Previews/E99'
 assert len(b.cues)==63 and all(b.split(s,29,465) for l,r,s in b.cues)
 assert 'ALBERT_099.mp4' in files['check.py'] and 'E99' in files['sound.py']
 assert '108.73' not in files['sound.py'] and 'cutframe' in files['check.py']
 print('Template wiring OK against 63 existing cue groups. No new episode or render.')
if __name__=='__main__':run()
