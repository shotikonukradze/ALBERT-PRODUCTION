#version 330
in vec2 uv;out vec4 frag;
uniform sampler2D atlas;
uniform float time,roll,speed,diagram;
uniform vec4 planet;
uniform vec2 axis;
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float sat(float x){return clamp(x,0.,1.);}
float gas(vec2 p){return texture(atlas,p).r;}
float hash(float n){return fract(sin(n)*43758.54);}
float bands(float y){
 return .52+.135*sin(y*12.)+.065*cos(y*28.+1.)+.075*sin(y*53.)+.046*cos(y*113.)+.021*sin(y*221.)+.055*cos(y*4.);
}
vec3 sky(vec2 p){
 vec2 s=rot(roll)*p+vec2(.009*time,.11*sin(.21*time));
 vec2 st=s*.48;
 vec4 m=texture(atlas,st);
 float a=smoothstep(.38,.91,m.r);
 float b=smoothstep(.32,.95,gas(st*.6+.43));
 vec3 c=vec3(.016,.029,.086)+vec3(.055,.145,.28)*a+vec3(.19,.056,.15)*b*(1.-.66*a);
 c+=vec3(.08,.32,.46)*pow(a,3.)*b;
 c+=m.g*vec3(.8,.89,1.)*(1.+.17*sin(time*2.3+s.x*23.));
 c+=texture(atlas,st*1.72+vec2(.005*time,.013*time)).b*vec3(.51,.82,1.);
 c+=m.a*vec3(1.,.79,.52);
 if(diagram>0.){
  vec2 f=abs(fract(p*11.)-.5);
  c=mix(c,vec3(.025,.116,.196)+.033*smoothstep(.48,.5,max(f.x,f.y))+m.g*.55,diagram);
 }
 return c*.78;
}
void main(){
 vec2 p=(uv-.5)*vec2(1.125,2.);
 vec3 c=sky(p);
 vec2 q=rot(-axis.x)*(p-planet.xy)/planet.z;
 float r=length(q),sy=sin(axis.y),cy=cos(axis.y);
 vec3 light=normalize(vec3(-.86,.54,.34));
 float d=length(q/vec2(1.,.91));
 float pix=fwidth(d);
 if(d<1.+pix){
  vec3 n=vec3(q.x,q.y/.91,sqrt(max(.0,1.-d*d)));
  float lat=n.y*cy+n.z*sy;
  vec2 pt=vec2(atan(n.x,n.z)/6.28+time*.005,lat);
  float e=gas(pt*vec2(1.,2.));
  float y=lat+.016*(e-.5);
  float a=bands(y)+.115*(gas(pt*vec2(2.,7.))-.5);
  vec3 albedo=mix(vec3(.61,.27,.15),vec3(1.24,1.03,.68),smoothstep(.13,.78,a));
  albedo=mix(albedo,vec3(.45,.64,.71),smoothstep(.58,.98,abs(y))*.68);
  float l=dot(n,light);
  vec3 col=albedo*(vec3(.115,.085,.14)+vec3(1.1,1.06,.98)*pow(sat(l*.9+.11),.62));
  float ds=(lat)/(light.y*cy+light.z*sy);
  float shadow=length(n-ds*light);
  if(ds<0.) col*=1.-.49*smoothstep(1.22,1.31,shadow)*(1.-smoothstep(2.06,2.14,shadow))*planet.w;
  col+=vec3(.28,.45,.65)*pow(1.-n.z,3.)*(.45+sat(l));
  col+=vec3(.86,.45,.14)*pow(1.-n.z,4.)*sat(l*1.5);
  c=mix(c,col,1.-smoothstep(1.-pix,1.+pix,d));
 }else{
  c+=vec3(.9,.47,.19)*exp(-11.*(d-1.))*sat(dot(normalize(q),light.xy))*.46;
 }
 float a=length(vec2(q.x,q.y/sy));
 float fw=fwidth(a);
 if(a>1.17 && a<2.42 && (q.y<0. || d>1.)){
  float opacity=.95*smoothstep(1.18,1.6,a)*(1.-smoothstep(2.33,2.35,a));
  float gap=smoothstep(1.96,1.97,a)*(1.-smoothstep(2.055,2.06,a));
  float encke=smoothstep(2.235,2.241,a)*(1.-smoothstep(2.27,2.276,a));
  float detail=.6+.11*sin(124.*a)+.09*cos(75.*a)+.055*cos(267.*a)*(1.-sat(fw*80.))+.055*sin(620.*a)*(1.-sat(fw*185.));
  vec3 point=vec3(q,-q.y*cy/sy);
  float sun=dot(point,light);
  float block=length(point-light*sun);
  float shade=sun<0.?.22+.78*smoothstep(.93,1.03,block):1.;
  vec3 rc=mix(vec3(.39,.52,.69),vec3(1.,.82,.54),.43+.42*sin(8.*a))*(detail+.47)*shade;
  rc+=vec3(.22,.18,.12)*smoothstep(1.63,1.96,a)*shade;
  c=mix(c,rc,planet.w*opacity*(1.-.87*gap)*(1.-.98*encke));
 }
 frag=vec4(c,1.);
}
