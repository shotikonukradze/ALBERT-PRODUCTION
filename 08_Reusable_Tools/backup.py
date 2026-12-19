"""Snapshot approved E01 inputs, deliverables and lightweight licensed media on the studio drive."""
import hashlib,json,shutil,sys
from pathlib import Path
from datetime import datetime
def sha(f):
 with f.open('rb') as h:return hashlib.file_digest(h,'sha256').hexdigest()
root=Path('10_Backups')/datetime.now().strftime('E01-%Y%m%d-%H%M%S')
root.mkdir(parents=True,exist_ok=False)
items=[]
for pattern,rights in [('03_Assets/Albert/*.png','WonderLoop private references or studio rendition. Keep local.'),('03_Assets/fonts/*','DejaVu Sans Bold, see font-license.txt'),('05_Audio/Music.wav','Original score'),('05_Audio/Effects.wav','Original synthesis'),('05_Audio/Mix.wav','Original music and effects mix'),('07_Final_Videos/FINAL_VIDEO.mp4','Private WonderLoop master'),('13_Quality_Control/FINAL_VIDEO.jpg','Private contact proof')]:
 for p in sorted(Path('.').glob(pattern)):
  out=root/p;out.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,out)
  h=sha(p);assert h==sha(out)
  items.append(dict(file=p.as_posix(),bytes=p.stat().st_size,sha256=h,rights=rights))
data=dict(root='D:/Astra_Animation_Studio',backup=root.as_posix(),assets=items,
         source='Approved model and matching detective sprite strip from local WonderLoop. Environments, geometry, rig, audio and character poses regenerate from tracked sources. Study footage remains external and excluded.')
for folder in [Path('.'),root]:(folder/'ASSET_MANIFEST.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')
print(root,len(items),'verified files')

