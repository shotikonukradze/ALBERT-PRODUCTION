"""ALBERT | 540 x 960 logical stage, resolution independent Skia artwork."""
from pathlib import Path
import sys, random, json, os
from contextlib import contextmanager
from functools import lru_cache
from math import *
import numpy as np
sys.path[:0]=['09_Cache/e03/lib','04_Animations','08_Reusable_Tools','03_Assets/Albert']
import skia as k
from cinematic import ease,hit,pulse,mix,sat,curve
from acting import emotion,blended,sequence
EP=Path('Episodes/003');PRE=Path('06_Previews/E03');TMP=Path('09_Cache/e03')
@lru_cache(24)
def plate(fn,x,y,w,h,r,*args):
 global cv
 previous=cv;layer=k.Surface(round(w*r),round(h*r));cv=layer.getCanvas();cv.clear(0);cv.scale(r,r);cv.translate(-x,-y)
 try:fn(*args)
 finally:cv=previous
 return layer.makeImageSnapshot()
def cached(fn,x,y,w,h,*args):
 blit(plate(fn,x,y,w,h,res,*args),x,y,w,h)
def start(w):
 global surface,cv,res
 res=w/540
 surface=k.Surface(w,w*16//9);cv=surface.getCanvas();cv.scale(res,res)
def canvas():return cv
def pixels():return surface.makeImageSnapshot().tobytes()
@contextmanager
def tr(x=0,y=0,s=1,rot=0,sy=None):
 cv.save();cv.translate(x,y)
 if rot:cv.rotate(rot)
 if s!=1 or sy!=None:cv.scale(s,s if sy==None else sy)
 try:yield
 finally:cv.restore()
def rect(x,y,w,h):return k.Rect.MakeXYWH(x,y,w,h)
def clip(x,y,w,h,r=0):
 if r:cv.clipRRect(k.RRect.MakeRectXY(rect(x,y,w,h),r,r),doAntiAlias=True)
 else:cv.clipRect(rect(x,y,w,h))
def ovalclip(x,y,w,h):cv.clipPath(k.Path().addOval(rect(x-w,y-h,2*w,2*h)),doAntiAlias=True)
@lru_cache(4000)
def col(c):
 return int(('ff'+c) if len(c)==6 else (c[-2:]+c[:6]),16)
def alpha(c,z):return c[:6]+'%02x'%int(255*sat(z))
@lru_cache(650)
def gradient(x,y,u,v,cs):
 return k.GradientShader.MakeLinear([(x,y),(u,v)],[col(c) for c in cs])
def grad(x,y,u,v,*cs):return (x,y,u,v,cs)
@lru_cache(300)
def swatch(c):
 a=k.Surface(2,2);a.getCanvas().clear(col(c));return a.makeImageSnapshot()
@lru_cache(300)
def fillmap(c,h):
 a=k.Surface(3,384);p=k.Paint();p.setShader(gradient(0,0,0,h,c))
 a.getCanvas().scale(1,384/h);a.getCanvas().drawRect(rect(0,0,3,h),p);return a.makeImageSnapshot()
@lru_cache(140)
def lightmap(cs):
 a=k.Surface(312,312);p=k.Paint();p.setShader(radial(156,156,156,*cs));a.getCanvas().drawPaint(p);return a.makeImageSnapshot()
def blit(tex,x,y,w,h,op=1.):
 cv.drawImageRect(tex,rect(x,y,w,h),k.SamplingOptions(k.FilterMode.kLinear),k.Paint(Alphaf=op))
def vert(y,h,*cs):return grad(0,y,0,y+h,*cs)
def radial(x,y,r,*cs):return k.GradientShader.MakeRadial((x,y),r,[col(c) for c in cs])
@lru_cache(8192)
def solid(c,w):
 p=k.Paint(AntiAlias=True,Color=col(c))
 if w:
  p.setStyle(k.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(k.Paint.kRound_Cap);p.setStrokeJoin(k.Paint.kRound_Join)
 return p
def paint(c,w=0):
 if type(c)==str:return solid(c,w)
 p=k.Paint(AntiAlias=True);p.setShader(gradient(*c) if type(c)==tuple else c)
 if w:p.setStyle(k.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(k.Paint.kRound_Cap);p.setStrokeJoin(k.Paint.kRound_Join)
 return p
def box(x,y,w,h,c,r=0,sw=0):
 if not r and not sw and w*h>4800:
  if type(c)==str and len(c)==8:
   cv.drawImageRect(swatch(c),rect(x,y,w,h));return
  if type(c)==tuple and c[0]==c[2] and c[3]>c[1]:
   with tr():
    clip(x,y,w,h);height=c[3]-c[1]
    blit(fillmap(c[4],height),x,c[1],w,height)
    if y<c[1]:box(x,y,w,c[1]-y,c[4][0])
    if y+h>c[3]:box(x,c[3],w,y+h-c[3],c[4][-1])
   return
 if r:cv.drawRoundRect(rect(x,y,w,h),r,r,paint(c,sw))
 else:cv.drawRect(rect(x,y,w,h),paint(c,sw))
def dot(x,y,w,h,c,sw=0):cv.drawOval(rect(x-w,y-h,2*w,2*h),paint(c,sw))
def glow(x,y,w,h,c):
 blit(lightmap((c[:6],c[:6]+'38',c[:6]+'00')),x-w,y-h,2*w,2*h,int(c[6:] or 'ff',16)/255)
def line(x,y,u,v,c,w=1):cv.drawLine(x,y,u,v,paint(c,w))
def path(c,w,*pts):
 a=k.Path().moveTo(*pts[0])
 for q in pts[1:]:
  if len(q)==2:a.lineTo(*q)
  elif len(q)==4:a.quadTo(*q)
  elif len(q)==6:a.cubicTo(*q)
 if not w:a.close()
 cv.drawPath(a,paint(c,w))
def poly(c,*p):path(c,0,*p)
def wave(c,w,*p):path(c,w,*p)
def img(image,x,y,w,h,a=1):
 p=k.Paint(Alphaf=sat(a),AntiAlias=True)
 cv.drawImageRect(image,rect(x,y,w,h),k.SamplingOptions(k.FilterMode.kLinear),p)
@lru_cache(1)
def grain():
 rnd=np.random.default_rng(8439)
 plane=rnd.normal(126,38,(1200,810)).clip(0,255).astype('uint8')
 rgba=np.empty((1200,810,4),np.uint8);rgba[:,:,:3]=plane[:,:,None];rgba[:,:,3]=255
 g=k.Surface(810,1200);g.getCanvas().drawImage(k.Image.fromarray(rgba,colorType=k.ColorType.kBGRA_8888_ColorType),0,0)
 return g.makeImageSnapshot()
@lru_cache(4)
def vignette():
 a=k.Surface(540,960);p=k.Paint();p.setShader(radial(274,389,630,'ffce7d00','ffe0b002','27133869'));a.getCanvas().drawPaint(p);return a.makeImageSnapshot()
def finish(t,cold):
 if cold>.001:
  box(0,0,540,960,vert(0,960,alpha('4466ac',.19*cold),alpha('303265',.12*cold),alpha('201c4c',.28*cold)))
 blit(vignette(),0,0,540,960)
 img(grain(),-int(t*6%3),-2,547,968,.089)
def dust(t,count=27,amount=.6):
 for i in range(count):
  x=(i*117.93+24*sin(i+t*.63)+t*6)%580-20
  y=(i*87.25-8*t+16*cos(i+t*.35))%940
  r=1.16+.9*cos(i*3.1)
  dot(x,y,r,r,alpha('fff7c8',amount*(.53+.45*sin(i+t*.94))))
@lru_cache(70)
def font(size):
 f=k.Font(k.Typeface.MakeFromFile('03_Assets/fonts/georgian-bold.ttf'),size)
 f.setSubpixel(True);f.setEdging(k.Font.Edging.kAntiAlias);return f
def letters(s,x,y,size,c,stroke=0,align=.5):
 f=font(size);cv.drawString(s,x-f.measureText(s)*align,y,f,paint(c,stroke))
def ribs(x,y,w,h,c,step=9):
 for i in range(int(h/step)):line(x,y+i*step,x+w,y+i*step,c,.8)
def polar(a,r):return cos(a)*r,sin(a)*r
def sh(x,y,s=1,col='392239'):
 dot(x,y,79*s,10*s,alpha(col,.13));dot(x,y,64*s,8*s,alpha(col,.19));dot(x,y,41*s,6*s,alpha(col,.24))

