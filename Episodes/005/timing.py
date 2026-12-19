from align import *
word=[];cues=[];phones=[]
for i,((on,txt),end) in enumerate(zip(lines,ends)):
 tiers=json.loads((D/'aligned'/f'line{i:02}.json').read_text())['tiers']
 ws=tiers['words']['entries'];index=len(word);offset=sliceat(i)
 assert [w for _,_,w in ws]==parts(txt),(i,ws,txt)
 for j,(a,b,w) in enumerate(ws):
  x=float(on) if j==0 else a+offset
  y=end if j==len(ws)-1 else b+offset
  word.append([round(x,3),round(y,3),w])
  for u,v,p in tiers['phones']['entries']:
   if p in ['sil','sp',''] or not a<(u+v)/2<b:continue
   f=lambda q:round(x+(y-x)*(q-a)/(b-a),3)
   phones.append([f(u),f(v),p,index+j])
 for group in txt.split(' | '):
  stop=index+len(parts(group))
  cues.append([max(0,round(word[index][0]-.053,3)),round(word[stop-1][1]+.162,3),group])
  index=stop
for a,b in zip(cues,cues[1:]):a[1]=min(a[1],b[0])
cues[-1][1]=122.97
(ep/'timing.json').write_text(json.dumps(dict(words=word,phones=phones,cues=cues),ensure_ascii=False,separators=(',',':')),'utf8')
def stamp(t):
 n=round(t*1000);return f'00:{n//60000:02}:{n//1000%60:02},{n%1000:03}'
(ep/'ALBERT_KA.srt').write_text('\n\n'.join(f'{i+1}\n{stamp(a)} --> {stamp(b)}\n{txt}' for i,(a,b,txt) in enumerate(cues))+'\n','utf8')
print(len(word),len(phones),len(cues));print([w for w in word if w[2] in ('ფარდა','კაკუნი','გამიღე','მომკიდა','ნიკა','ფარანი')])
print([c for c in cues if c[1]-c[0]<.84])

