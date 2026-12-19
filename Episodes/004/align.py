import re,json
from pathlib import Path
from scipy.io import wavfile
from scipy.signal import resample_poly
ep=Path('Episodes/004');D=Path('09_Cache/e04')
lines=[line.split(' ',1) for line in (ep/'script.txt').read_text('utf-8-sig').splitlines() if line.strip()]
ends=[2.94,7.46,12.30,17.31,22.77,25.22,27.82,29.72,32.35,37.33,41.29,43.34,46.78,50.35,52.51,56.20,59.24,64.01,66.79,71.43,74.54,78.33,80.91,83.02,84.97,87.59,89.75,92.28,94.81]
def parts(s):return re.findall('[ა-ჰ]+',s)
def sliceat(i):
 return 0 if i==0 else 94.96 if i==len(lines) else (ends[i-1]+float(lines[i][0]))/2
if __name__=='__main__':
 (D/'input').mkdir(exist_ok=True,parents=True);(D/'mfa').mkdir(exist_ok=True)
 d={s.split()[0]:' '.join(s.split()[1:]) for s in Path('D:/DataLabTools/mfa/pretrained_models/dictionary/georgian_cv.dict').read_text('utf8').splitlines() if s.strip()}
 ipa=dict(zip('აბგდევზთიკლმნოპჟრსტუფქღყშჩცძწჭხჯჰ','ɑ b ɡ d ɛ v z tʰ i kʼ l m n ɔ pʼ ʒ ɾ s tʼ u pʰ kʰ ɣ qʼ ʃ tʃ ts dz tsʼ tʃʼ x dʒ h'.split()))
 words=set(w for _,s in lines for w in parts(s))
 (D/'ka.dict').write_text(''.join(w+'\t'+d.get(w,' '.join(ipa[c] for c in w))+'\n' for w in sorted(words)),'utf8')
 r,y=wavfile.read('05_Audio/Albert/E04/raw.wav')
 print(len(y)/r, len(lines),len(ends))
 for i,(_,s) in enumerate(lines):
  p=D/'input'/f'line{i:02}'
  p.with_suffix('.lab').write_text(' '.join(parts(s)),'utf8')
  wavfile.write(p.with_suffix('.wav'),16000,resample_poly(y[round(sliceat(i)*r):round(sliceat(i+1)*r)].astype(float),1,3).round().astype('int16'))

