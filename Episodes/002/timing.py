from align import *
# Onsets and offsets checked at the waveform. MFA sometimes assigns the room tone to a word.
audible=[(.16,2.73),(3.12,8.34),(8.91,10.94),(11.69,13.79),(14.45,17.95),(18.51,20.51),(21.07,25.73),(26.21,27.86),(28.26,31.93),(32.49,35.56),(36.19,40.89),(41.39,44.41),(44.77,48.58),(49.30,52.69),(52.97,54.44),(55.0,57.48)]
W=[];P=[]
for i,((a,k),(b,l)) in enumerate(zip(cuts,cuts[1:])):
 t=json.loads((tmp/'aligned'/f'line{i:02}.json').read_text('utf8'))['tiers']
 ws=t['words']['entries'];phones=t['phones']['entries']
 assert [w[2] for w in ws]==words[k:l]
 for j,(start,end,w) in enumerate(ws):
  left=audible[i][0] if j==0 else start+a
  right=audible[i][1] if j==len(ws)-1 else end+a
  W.append([round(left,3),round(right,3),w])
  for x,y,p in phones:
   if start<=(x+y)*.5<end and p not in ('sil','sp',''):
    def remap(offset):return round(left+(right-left)*(offset-start)/(end-start),3)
    P.append([remap(x),remap(y),p,k+j])
(here/'alignment.json').write_text(json.dumps(dict(words=W,phones=P),ensure_ascii=False,separators=(',',':')),'utf8')
chunks=[0,3,6,9,12,16,21,25,28,30,33,36,39,41,44,49,53,57,60,64,67,69,72,75,78,82,85,88,90,94,96,99,103,105,109]
spoken=s.split();assert len(spoken)==109
from datetime import timedelta
def fmt(t):
 ms=round(t*1000);return f'00:00:{ms//1000:02},{ms%1000:03}'
beats=[]
for k,l in zip(chunks,chunks[1:]):
 t=max(0,W[k][0]-.07)
 end=min(W[l-1][1]+.18,W[l][0]-.07 if l<109 else 58.36)
 if k==105:end=58.54
 txt=' '.join(spoken[k:l])
 if len(txt)>28:
  half=min(range(k+1,l),key=lambda j:abs(len(' '.join(spoken[k:j]))-len(' '.join(spoken[j:l]))))
  txt=' '.join(spoken[k:half])+'\n'+' '.join(spoken[half:l])
 beats.append([round(t,3),round(end,3),txt,k])
assert ' '.join(a[2].replace('\n',' ') for a in beats)==' '.join(s.split())
(here/'episode.json').write_text(json.dumps(dict(id='002',seconds=60,fps=60,seed=2046,accent='ffcb67',beats=beats),ensure_ascii=False,indent=1),'utf8')
(here/'KA.srt').write_text('\n\n'.join(f'{i+1}\n{fmt(a)} --> {fmt(b)}\n{c}' for i,(a,b,c,k) in enumerate(beats))+'\n','utf8')
print(len(P),'phones',len(W),'words',len(beats),'captions')
for a,b,c,k in beats:print(a,b,c.replace('\n','/'))

