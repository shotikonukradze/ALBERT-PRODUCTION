import re,json
from pathlib import Path
from scipy.io import wavfile
from scipy.signal import resample_poly
ep=Path('Episodes/006');D=Path('09_Cache/e06')
lines=[line.split(' ',1) for line in (ep/'script.txt').read_text('utf-8-sig').splitlines() if line.strip()]
ends=[1.72, 3.43, 6.79, 8.19, 9.73, 11.22, 15.12, 18.47, 21.46, 24.7, 29.75, 31.79, 36.82, 40.27, 44.6, 46.69, 50.51, 52.62, 54.99, 57.28, 60.31, 64.46, 68.57, 71.95, 76.47, 79.17, 81.01, 83.57, 85.89, 89.08, 91.95, 94.57, 96.17, 99.77, 104.92, 106.35, 108.61]
def parts(s):return re.findall('[ა-ჰ]+',s)
def sliceat(i):
 return 0 if i==0 else 109.2 if i==len(lines) else (ends[i-1]+float(lines[i][0]))/2
if __name__=='__main__':
 (D/'input').mkdir(exist_ok=True,parents=True);(D/'mfa').mkdir(exist_ok=True)
 d={s.split()[0]:' '.join(s.split()[1:]) for s in Path('D:/DataLabTools/mfa/pretrained_models/dictionary/georgian_cv.dict').read_text('utf8').splitlines() if s.strip()}
 ipa=dict(zip('აბგდევზთიკლმნოპჟრსტუფქღყშჩცძწჭხჯჰ','ɑ b ɡ d ɛ v z tʰ i kʼ l m n ɔ pʼ ʒ ɾ s tʼ u pʰ kʰ ɣ qʼ ʃ tʃ ts dz tsʼ tʃʼ x dʒ h'.split()))
 words=set(w for _,s in lines for w in parts(s))
 (D/'ka.dict').write_text(''.join(w+'\t'+d.get(w,' '.join(ipa[c] for c in w))+'\n' for w in sorted(words)),'utf8')
 r,y=wavfile.read('05_Audio/Albert/E06/raw.wav')
 print(len(y)/r, len(lines),len(ends))
 for i,(_,s) in enumerate(lines):
  p=D/'input'/f'line{i:02}'
  p.with_suffix('.lab').write_text(' '.join(parts(s)),'utf8')
  wavfile.write(p.with_suffix('.wav'),16000,resample_poly(y[round(sliceat(i)*r):round(sliceat(i+1)*r)].astype(float),1,3).round().astype('int16'))

