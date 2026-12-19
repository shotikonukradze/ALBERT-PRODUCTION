def draw(t):
 canvas().clear(col('000000'))
 if t>=config['cut_frame']/60:return
 ix=bisect_right(timers,t)-1
 shots[ix][1](t)
 finish(t,grade(t))
 for j in [ix,ix+1]:
  if j<len(shots):cross(t,j)
 label(t)

