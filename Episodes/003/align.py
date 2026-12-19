import re,json
from pathlib import Path
from scipy.io import wavfile
from scipy.signal import resample_poly
ep=Path('Episodes/003');D=Path('09_Cache/e03')
lines=[line.split(' ',1) for line in (ep/'script.txt').read_text('utf-8-sig').splitlines() if line.strip()]
ends=[3.46,5.63,8.46,10.5,12.61,14.81,17.04,18.86,22.83,25.77,27.16,31.28,33.14,37.10,40.63,45.71,49.65,52.55,54.78,57.17,58.87,61.55,64.40,66.24,67.92,70.20,75.01,76.32,81.12,82.31,85.,88.06]
def parts(s):return re.findall('[ა-ჰ]+',s)
def sliceat(i):
 return 0 if i==0 else 88.4 if i==len(lines) else (ends[i-1]+float(lines[i][0]))/2
if __name__=='__main__':
 (D/'input').mkdir(exist_ok=True,parents=True);(D/'mfa').mkdir(exist_ok=True)
 d={s.split()[0]:' '.join(s.split()[1:]) for s in Path('D:/DataLabTools/mfa/pretrained_models/dictionary/georgian_cv.dict').read_text('utf8').splitlines() if s.strip()}
 ipa=dict(zip('აბგდევზთიკლმნოპჟრსტუფქღყშჩცძწჭხჯჰ','ɑ b ɡ d ɛ v z tʰ i kʼ l m n ɔ pʼ ʒ ɾ s tʼ u pʰ kʰ ɣ qʼ ʃ tʃ ts dz tsʼ tʃʼ x dʒ h'.split()))
 words=set(w for _,s in lines for w in parts(s))
 (D/'ka.dict').write_text(''.join(w+'\t'+d.get(w,' '.join(ipa[c] for c in w))+'\n' for w in sorted(words)),'utf8')
 r,y=wavfile.read('05_Audio/Albert/E03/raw.wav')
 print(len(y)/r, len(lines),len(ends))
 for i,(_,s) in enumerate(lines):
  p=D/'input'/f'line{i:02}'
  p.with_suffix('.lab').write_text(' '.join(parts(s)),'utf8')
  wavfile.write(p.with_suffix('.wav'),16000,resample_poly(y[round(sliceat(i)*r):round(sliceat(i+1)*r)].astype(float),1,3).round().astype('int16'))

