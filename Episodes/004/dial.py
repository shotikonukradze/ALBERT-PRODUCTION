from city import *
def midnight(x,y,s,t):
 with tr(x,y,s):
  dot(3,5,66,66,'391d3742');dot(0,0,66,66,'43253b');dot(0,0,62,62,'c7894c');dot(0,0,59,59,'ffe7ae')
  dot(0,0,53,53,vert(-54,107,'fff4d6','ffe3b2'))
  for i in range(60):
   with tr(0,0,1,i*6):line(0,-52,0,-47 if i%5 else -43,'733c38',1.2 if i%5 else 3)
  for i in range(1,13):
   a=i*tau/12;letters(str(i),35*sin(a),-35*cos(a)+4,10,'733f36')
  for angle,len1,w,c in [(359,25,5,plum),(358,37,3.6,plum),(6*(t-71.76),43,2,'c24429')]:
   with tr(0,0,1,angle):line(0,6,0,-len1,c,w)
  dot(0,0,5,5,'ad4b2c');dot(0,0,2,2,'ffdc8c')
