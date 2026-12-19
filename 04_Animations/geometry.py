"""World +Y up. Camera looks along -Z. Column-vector transforms."""
import numpy as np, moderngl as gl
from math import *
from functools import lru_cache
I=np.eye(4)
def T(x=0,y=0,z=0):
 a=I.copy();a[:3,3]=(x,y,z);return a
def S(x,y=None,z=None):
 return np.diag([x,x if y is None else y,x if z is None else z,1])
def R(a,i,j):
 m=I.copy();c,s=cos(a),sin(a);m[i,i]=m[j,j]=c;m[j,i]=s;m[i,j]=-s;return m
def X(a):return R(a,1,2)
def Y(a):return R(a,2,0)
def Z(a):return R(a,0,1)
def unit(a):return a/max(1.e-8,np.linalg.norm(a))
@lru_cache(None)
def rgb(c):return tuple(int(c[i:i+2],16)/255 for i in (0,2,4))
def grid(f,m=36,n=24):
 p=np.array([[f(i/m,j/n) for i in range(m+1)] for j in range(n+1)])
 dv,du=np.gradient(p,axis=(0,1))
 if np.max(abs(p[:,0]-p[:,-1]))<.00001:du[:,0]=du[:,-1]=.5*(du[:,0]+du[:,-1])
 if np.max(abs(p[0]-p[-1]))<.00001:dv[0]=dv[-1]=.5*(dv[0]+dv[-1])
 normal=np.cross(du,dv);normal/=np.maximum(np.linalg.norm(normal,axis=2,keepdims=True),1e-10)
 idx=np.arange((m+1)*(n+1)).reshape(n+1,m+1)[:-1,:-1].reshape(-1,1)
 return np.concatenate([p,normal],2).astype('f4'),(idx+[0,1,m+1,1,m+2,m+1]).astype('i4')
def sphere(u,v):
 a,b=tau*u,pi*(v-.5)*.99999;return cos(b)*sin(a),sin(b),cos(b)*cos(a)
def torus(r):
 return lambda u,v:((1+r*cos(tau*v))*cos(tau*u),(1+r*cos(tau*v))*sin(tau*u),r*sin(tau*v))
def meshlib():
 meshes={'orb':grid(sphere,52,36),'dot':grid(sphere,24,16),'ring':grid(torus(.09),64,12),'thread':grid(torus(.018),72,8),'collar':grid(torus(.24),52,14)}
 def head(u,v):
  x,y,z=sphere(u,v);return x*(1-.17*y)+.12*y,y,z*(1-.11*y)
 meshes['head']=grid(head,76,48)
 def coat(u,v):
  a=tau*u;r=1-.43*v+.04*sin(pi*v);return r*sin(a),v,r*cos(a)
 meshes['coat']=grid(coat,54,14)
 def curl(u,v):
  a=-.64+5.84*u;r=.175+.044*cos(a+1);return (.495+r*cos(tau*v))*cos(a),(.51+r*cos(tau*v))*sin(a),r*1.5*sin(tau*v)
 meshes['curl']=grid(curl,72,24)
 def gold(u,v):
  a=.04+2.65*u;r=.14*sin(pi*u)**.66;return (.432+r*cos(tau*v))*cos(a),(.438+r*cos(tau*v))*sin(a),.13+.147*sin(tau*v)*sin(pi*u)**.6
 meshes['flash']=grid(gold,52,22)
 def pan(u,v):
  x,y,z=sphere(u,v);r=1+.31*exp(-abs(y)*7)+.025*sin(7*x+6*y)*sin(10*z);return x*r,y*.84,z*r
 meshes['pan']=grid(pan,90,68)
 for i in range(5):
  def rock(u,v):
   x,y,z=sphere(u,v);r=1+.18*sin(5*x+2*z+i)*cos(4*y+i)+.09*cos(8*z+3*x+i);return x*r,y*r,z*r
  p,idx=grid(rock,10+i,7+i)
  a=p.reshape(-1,6)[idx,:3].reshape(-1,3,3)
  n=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);n/=np.maximum(1e-14,np.linalg.norm(n,axis=1,keepdims=True))
  meshes['ice'+str(i)]=np.concatenate([a,np.repeat(n[:,None,:],3,axis=1)],2).astype('f4'),None
 return meshes
class Batch:
 def __init__(self,c):
  self.ctx=c; self.p=c.program(vertex_shader=open('04_Animations/mesh.vert').read(),fragment_shader=open('04_Animations/mesh.frag').read())
  self.parts={};self.queue={}
  for k,(v,i) in meshlib().items():
   inst=c.buffer(reserve=80*4000,dynamic=True)
   vao=c.vertex_array(self.p,[(c.buffer(v),'3f 3f','pos','nor'),(inst,'16f 4f /i','model','ink')],c.buffer(i) if i is not None else None)
   self.parts[k]=(vao,inst);self.queue[k]=[]
 def draw(self,m,c,mesh='dot',mat=0):
  self.queue[mesh].append((*m.T.flat,*rgb(c),mat))
 def line(self,m,a,b,r,c,mat=0):
  a=np.array(a);b=np.array(b);d=b-a;l=np.linalg.norm(d)
  self.draw(m@T(*((a+b)*.5))@Y(atan2(d[0],d[2]))@X(-atan2(d[1],hypot(d[0],d[2])))@S(r,r,l*.56+r*.58),c,'dot',mat)
 def flush(self,t):
  
  for k,q in self.queue.items():
   if not q:continue
   vao,b=self.parts[k];b.write(np.asarray(q,'f4'));vao.render(instances=len(q));q.clear()

