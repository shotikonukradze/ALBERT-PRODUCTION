#version 330
in vec3 N,P,U; flat in vec4 tint;
out vec4 frag;
uniform float time;
float sat(float x){return clamp(x,0.,1.);}
float hash(vec3 p){p=fract(p*.1031);p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
float noise(vec3 p){
 vec3 f=fract(p),i=floor(p);f=f*f*(3.-2.*f);
 vec2 a=vec2(0,1);
 return mix(mix(mix(hash(i),hash(i+a.yxx),f.x),mix(hash(i+a.xyx),hash(i+a.yyx),f.x),f.y),mix(mix(hash(i+a.xxy),hash(i+a.yxy),f.x),mix(hash(i+a.xyy),hash(i+1.),f.x),f.y),f.z);
}
void main(){
 vec3 n=normalize(N),v=normalize(vec3(0,0,6)-P);
 if(dot(n,v)<0.) n=-n;
 vec3 l=normalize(vec3(-.62,.84,.7)),h=normalize(l+v);
 float key=sat(dot(n,l)*.66+.44),f=1.-sat(dot(n,v)),rim=pow(f,2.6),shine=sat(dot(n,h));
 vec3 base=tint.rgb;
 int m=int(tint.a+.5);
 vec3 edge=mix(vec3(1.,.50,.18),vec3(.18,.8,1.),smoothstep(-.7,.55,n.x));
 if(m==4){
  vec2 p=vec2(atan(U.x,U.z)*2.1,U.y*4.);
  vec2 line=smoothstep(.405,.475,abs(fract(p)-.5));
  base*=1.-.32*max(line.x,line.y)-.13*step(.5,fract(p.x*.5));
 }
 vec3 c=base*(vec3(.43,.35,.54)+vec3(.64,.67,.54)*key+.09*n.y)+.32*rim*edge;
 c+=pow(shine,32.)*.065+pow(sat(dot(n,normalize(vec3(.9,.4,-.43)))),4.)*vec3(.08,.3,.4);
 c+=pow(sat(dot(n,normalize(vec3(-.83,.32,-.48)))),5.)*vec3(.55,.26,.08);
 if(m==1)c=base*(.47+.65*key+.23*sin(n.y*7.+n.x*3.))+.42*rim*edge+pow(shine,45.)*.85+vec3(.35,.24,.1)*pow(sat(dot(n,normalize(vec3(.65,.7,.42)))),26.);
 if(m==2)c=base*(.65+.38*key)+.08*rim*edge;
 if(m==3)c=base;
 if(m==5){
  float layer=noise(U*5.)*.54+noise(14.*U)*.29+noise(52.*U)*.17;
  float crack=1.-smoothstep(.0,.032,abs(layer-.47));
  c=base*(.26+.69*key+.4*(layer-.5)) + vec3(.18,.4,.46)*(rim+.26*crack)+pow(shine,64.)*.9;
  c+=pow(sat(dot(n,normalize(vec3(.55,.18,-.8)))),3.)*vec3(.35,.4,.5);
 }
 if(m==6){
  float g=noise(U*6.)*.48+noise(U*23.)*.3+noise(U*65.)*.15+noise(U*162.)*.07;
  c=base*(vec3(.14,.14,.25)+vec3(1.,.96,.89)*sat(dot(n,l)+.08))*(.42+g*1.16)+rim*edge*.28;
 }
 if(m==7)c=base*(.71+.31*key+.055*n.y)+vec3(.11,.23,.25)*rim;
 if(m==7 && U.y>.39 && U.x>.05)c*=1.-.18*smoothstep(.39,.95,U.y)*smoothstep(.05,.32,U.x);
 if(m==8)c=base*(.31+.69*key);
 c=mix(c,vec3(.065,.12,.24),smoothstep(5.,38.,-P.z)*.91);
 frag=vec4(c,1.);
}

