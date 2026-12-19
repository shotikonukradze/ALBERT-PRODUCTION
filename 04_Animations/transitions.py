from math import *
def sat(x):return min(1,max(0,x))
def ease(a,b,t):
 x=sat((t-a)/(b-a));return x*x*(3-2*x)
def pulse(a,b,c,d,t):return ease(a,b,t)*(1-ease(c,d,t))
def hit(t,k,w):return exp(-((t-k)/w)**2)
def mix(a,b,x):return a+(b-a)*x
def track(t,*keys):
 for a,b in zip(keys,keys[1:]):
  if t<=b[0]:return tuple(mix(x,y,ease(a[0],b[0],t)) for x,y in zip(a[1:],b[1:]))
 return keys[-1][1:]
def project(point):
 x,y,z=point;r=.98/(6-z);return (.5+x*r*16/9,.5+y*r,r)
def lens_pass(point,radius,speed):
 x,y,r=project(point);return (x,y,radius*r,speed)
def eclipse(b,t,centre,duration,mesh='ice2',color='93dff4'):
 from geometry import T,Y,Z,S
 u=(t-centre)/duration
 if abs(u)<1:b.draw(T(u*7,.24*sin(u*3),4.1)@Z(.36+u)@Y(.67*u)@S(1.36,2.3,1.17),color,mesh,5)
def orbital_wipe(t,k,width):
 return (ease(k-width,k+width,t),hit(t,k,width*.46))

