"""One-time local alignment preparation. No remote audio service."""
import re,sys,json
from pathlib import Path
from scipy.io import wavfile
from scipy.signal import resample_poly
here=Path('Episodes/002'); tmp=Path('09_Cache/e02')
s=(here/'script.txt').read_text('utf8')
words=re.findall('[ა-ჰ]+',s)
cuts=[(0,0),(2.96,6),(8.67,16),(11.35,21),(14.13,25),(18.24,33),(20.8,39),(26,49),(28.11,53),(32.23,60),(35.89,67),(41.14,75),(44.6,82),(48.99,90),(52.83,99),(54.81,103),(57.68,109)]
if __name__=='__main__':
 d={s.split()[0]:' '.join(s.split()[1:]) for s in Path('D:/DataLabTools/mfa/pretrained_models/dictionary/georgian_cv.dict').read_text('utf8').splitlines() if s.strip()}
 ipa=dict(zip('აბგდევზთიკლმნოპჟრსტუფქღყშჩცძწჭხჯჰ','ɑ b ɡ d ɛ v z tʰ i kʼ l m n ɔ pʼ ʒ ɾ s tʼ u pʰ kʰ ɣ qʼ ʃ tʃ ts dz tsʼ tʃʼ x dʒ h'.split()))
 (tmp/'ep2.dict').write_text(''.join(w+'\t'+d.get(w,' '.join(ipa[c] for c in w))+'\n' for w in sorted(set(words))),'utf8')
 r,y=wavfile.read('05_Audio/Albert/E02/raw.wav')
 (tmp/'input').mkdir(exist_ok=True)
 for i,((a,m),(b,n)) in enumerate(zip(cuts,cuts[1:])):
  p=tmp/'input'/f'line{i:02}'
  p.with_suffix('.lab').write_text(' '.join(words[m:n]),'utf8')
  wavfile.write(p.with_suffix('.wav'),16000,resample_poly(y[round(a*r):round(b*r)].astype(float),1,3).round().astype('int16'))

