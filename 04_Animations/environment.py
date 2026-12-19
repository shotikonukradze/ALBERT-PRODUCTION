import numpy as np
from pathlib import Path
from scipy.ndimage import gaussian_filter
def cosmos(seed):
 p=Path(f'09_Cache/sky-{seed}.npy')
 if p.exists():return np.load(p)
 rng=np.random.default_rng(seed);n=1536
 def blur(x,s):return gaussian_filter(x,s,mode='wrap')
 field=np.zeros((n,n),'f4')
 for s in (.8,2,5,14,39,85):
  a=blur(rng.normal(size=field.shape).astype('f4'),s);field+=a/a.std()*s**.22
 field=.5+field/field.std()*.17
 def stars(k,sz):
  a=np.zeros_like(field);a[tuple(rng.integers(n,size=(2,k)))]=rng.uniform(.16,1,k)
  return blur(a,sz)*(4*sz*sz)+blur(a,sz*3)*(2*sz*sz)
 hot=stars(110,1.8);hot+=blur(hot,(.3,7))*.57+blur(hot,(7,.3))*.55
 a=np.stack([field,stars(5500,.69),stars(1900,.56),hot],axis=2)
 a=np.clip(a*255,0,255).astype('u1');np.save(p,a);return a

