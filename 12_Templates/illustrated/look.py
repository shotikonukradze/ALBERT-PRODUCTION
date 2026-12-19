from film import *
import test
test.PRE=PRE
for a,b,s in cues:split(s,29,465)
ends=timers[1:]+[config['cut_frame']/60]
test.sheet([(a+b)*.5 for a,b in zip(timers,ends)],draw,144,6)

