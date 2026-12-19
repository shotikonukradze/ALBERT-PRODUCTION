"""Camera, physical match geometry and transition primitives for the studio's portrait gate."""
from geometry import *
from transitions import *
def camera(eye,look,roll=0):
 eye=np.array(eye);z=unit(eye-look);x=unit(np.cross([0.,1.,0.],z));y=np.cross(z,x)
 m=I.copy();m[:3,:3]=[x,y,z]
 return T(0,0,6)@Z(roll)@m@T(*(-eye))
def street_ascent(t):
 e=ease(1.64,4.86,t);a=e**2
 return camera((.34-.36*ease(0,1.9,t)-.72*e,.42+14*a,3.24+.63*ease(0,2.2,t)+6.9*e),np.array([-.095+.14*e,.28-4*a,-10*e]),-.095*e)
def atmosphere(t,centre=4.42):return pulse(centre-.92,centre-.095,centre+.07,centre+1.02,t)
def disc_match(t,start,end):return ease(start,end,t)
def rail_match(t):return pulse(10.57,11.42,11.62,12.06,t)
def window_pass(t,at,width=.42):return hit(t,at,width)
def instrument(t):return pulse(27.6,29.42,35.12,36.3,t)
def brake(t,begin,duration):
 """Distance and speed at unit initial speed, constant deceleration."""
 local=t-begin;u=min(duration,max(0,local))
 return (min(0,local)+u-.5*u*u/duration,1-u/duration)
def curve(t,*keys):
 # cubic Hermite with velocity carried across keys, no hard camera stops
 if t<=keys[0][0]:return keys[0][1:]
 if t>=keys[-1][0]:return keys[-1][1:]
 for i,(a,b) in enumerate(zip(keys,keys[1:])):
  if t>b[0]:continue
  prev=keys[max(0,i-1)];nxt=keys[min(len(keys)-1,i+2)]
  dt=b[0]-a[0];u=(t-a[0])/dt
  return tuple(mix(x,y,u*u*(3-2*u))+dt*u*(1-u)*((1-u)*(y-l)/(b[0]-prev[0])-u*(r-x)/(nxt[0]-a[0])) for l,x,y,r in zip(prev[1:],a[1:],b[1:],nxt[1:]))
def coin_flight(t,start=17.62,catch=22.72):
 # Cinematic slow motion. A 0.78 s toss under gravity, shown over 5.10 s.
 u=sat((t-start)/(catch-start))
 return u,4*u*(1-u)*(.78**2*9.81/8)

