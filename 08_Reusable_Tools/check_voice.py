"""Check the entire original take survives placement and all cues start near their spoken onsets."""
from pathlib import Path
import json, numpy as np
from scipy.io import wavfile
from narration import samples,schedule,stamp,RATE
root=Path('05_Audio/Albert/V3')
cfg=json.loads(Path('Episodes/001_v3_sync.json').read_text('utf8'))
rows=cfg['phrases']
r,source=wavfile.read(root/'original_48k.wav')
q,placed=wavfile.read(root/'dialogue_raw.wav')
assert q==r==RATE and placed.size==samples(cfg['duration'])
bounds=[0]+[samples((a[1]+b[0])/2) for a,b in zip(rows,rows[1:])]+[source.size]
last=0
cues=schedule(cfg)
srt=Path('02_Scripts/001_v3_KA.srt').read_text('utf8').strip().split('\n\n')
assert len(srt)==len(rows)
for i,(a,b,d,text) in enumerate(rows):
    l,h=bounds[i:i+2]
    start=l+samples(d)-samples(a)
    assert start>=last and not np.any(placed[last:start])
    assert np.array_equal(source[l:h],placed[start:start+h-l])
    last=start+h-l
    ti,to,line=cues[i]
    assert 0<=d-ti<=.11 and 0<=to-(d+b-a)<=.28 and line==text
    assert srt[i]==f'{i+1}\n{stamp(ti)} --> {stamp(to)}\n{text}'
assert not np.any(placed[last:])
print(len(rows),'cues OK. All',source.size,'source samples intact.',(placed.size-source.size)/RATE,'seconds of additional silence.')

