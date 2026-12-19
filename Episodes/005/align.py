import re,json
from pathlib import Path
from scipy.io import wavfile
from scipy.signal import resample_poly
ep=Path('Episodes/005');D=Path('09_Cache/e05')
lines=[line.split(' ',1) for line in (ep/'script.txt').read_text('utf-8-sig').splitlines() if line.strip()]
ends=[1.53, 4.77, 6.92, 9.94, 13.64, 15.39, 17.59, 19.94, 21.85, 24.07, 27.8, 30.47, 31.5, 33.66, 35.59, 38.21, 41.13, 43.96, 46.22, 48.95, 51.05, 52.51, 55.48, 58.19, 62.67, 64.99, 67.49, 70.93, 73.13, 76.04, 80.13, 82.84, 86.11, 88.86, 91.53, 93.01, 95.02, 97.36, 100.51, 103.98, 107.14, 110.9, 114.68, 119.34, 122.75]
def parts(s):return re.findall('[ა-ჰ]+',s)
def sliceat(i):
 return 0 if i==0 else 123.12 if i==len(lines) else (ends[i-1]+float(lines[i][0]))/2
if __name__=='__main__':
 (D/'input').mkdir(exist_ok=True,parents=True);(D/'mfa').mkdir(exist_ok=True)
 d={s.split()[0]:' '.join(s.split()[1:]) for s in Path('D:/DataLabTools/mfa/pretrained_models/dictionary/georgian_cv.dict').read_text('utf8').splitlines() if s.strip()}
 ipa=dict(zip('აბგდევზთიკლმნოპჟრსტუფქღყშჩცძწჭხჯჰ','ɑ b ɡ d ɛ v z tʰ i kʼ l m n ɔ pʼ ʒ ɾ s tʼ u pʰ kʰ ɣ qʼ ʃ tʃ ts dz tsʼ tʃʼ x dʒ h'.split()))
 words=set(w for _,s in lines for w in parts(s))
 (D/'ka.dict').write_text(''.join(w+'\t'+d.get(w,' '.join(ipa[c] for c in w))+'\n' for w in sorted(words)),'utf8')
 r,y=wavfile.read('05_Audio/Albert/E05/raw.wav')
 print(len(y)/r, len(lines),len(ends))
 for i,(_,s) in enumerate(lines):
  p=D/'input'/f'line{i:02}'
  p.with_suffix('.lab').write_text(' '.join(parts(s)),'utf8')
  wavfile.write(p.with_suffix('.wav'),16000,resample_poly(y[round(sliceat(i)*r):round(sliceat(i+1)*r)].astype(float),1,3).round().astype('int16'))

