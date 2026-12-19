#version 330
in vec2 uv;out vec4 frag;
uniform sampler2D atlas,scene,caption,labels,gauge;
uniform float cap,label,meter,time,veil,speed,window,shade,glass,streak,lab,match;
uniform int mode;
uniform vec2 origin;
float sat(float x){return clamp(x,0.,1.);}
float cloud(vec2 p){return texture(atlas,p).r;}
void main(){
 vec2 p=(uv-.5)*vec2(.5625,1.);
 vec2 cr=uv-origin;
 vec4 pix=texture(scene,uv);
 vec3 c=pix.rgb;
 if(mode<3 && pix.a>.025){
  float macro=smoothstep(17.8,18.87,time)*(1.-smoothstep(19.26,20.,time));
  vec2 radius=vec2(1.,.5625)*(.0038+.013*macro)*pix.a;
  if(mode==2)radius.x*=1.+1.4*(1.-smoothstep(38.22,39.3,time));
  float w=1.;
  for(int i=1;i<15;i++){
   float a=float(i)*2.4;
   vec4 sampleP=texture(scene,uv+radius*sqrt(float(i)/15.)*vec2(sin(a),cos(a)));
   c+=sampleP.rgb*sampleP.a;w+=sampleP.a;
  }
  c/=w;
 }
 if(speed>.0001){
  for(int i=1;i<=6;i++)c+=texture(scene,uv+cr*speed*(float(i)/6.-.5)).rgb;
  c/=7.;
 }
 if(mode<3){
  vec2 sun=p-vec2(-.23,.272);
  c+=vec3(.28,.139,.04)*exp(-length(sun)*5.);
  c+=vec3(.071,.037,.013)*exp(-abs(sun.y)*37.);
 }
 if(glass>0.){
  float x=fract(p.x*1.65+p.y*.56+.06*sin(time*1.36));
  c+=glass*vec3(.13,.19,.23)*smoothstep(.56,.58,x)*(1.-smoothstep(.702,.72,x))*smoothstep(.04,.35,uv.y)*smoothstep(.359,.51,uv.y);
 }
 if(veil>0.){
  vec2 a=p*(.82-.49*veil)+vec2(time*.034,-time*.195);
  float h=cloud(a)*.61+cloud(a*2.44)*.24+cloud(a*6.)*.15;
  float m=smoothstep(.39,.76,h+veil*1.08-.38);
  vec3 fog=mix(vec3(.49,.674,.87),vec3(1.05,.963,.857),smoothstep(.26,.71,h));
  c=mix(c,fog,m);
 }
 if(window>0.){
  float w=window*(.98+cloud(p*.32+time*.014)*.52);
  c=mix(c,vec3(.154,.43,.55)+.27*cloud(p*.27+time*.027)+vec3(.59,.41,.19)*exp(-abs(p.x+p.y*.22+1.37*(time-(time<20.?14.56:36.12)))*13.),min(1.,w));
 }
 if(streak>0.){
  float dy=abs(p.y-.015);
  float spread=smoothstep(11.14,11.72,time);
  vec2 q=p-vec2(0.,.015);
  float track=abs(abs(q.x)-(.042-.67*q.y));
  float strips=exp(-track*127.)*(1.-smoothstep(-.15,.014,q.y));
  c+=strips*vec3(1.,.85,.42)*spread*(1.-smoothstep(11.54,12.05,time));
  c=mix(c,vec3(.88,.6,.28),.94*exp(-pow(abs(time-11.5)*10.,2.)));
  c+=streak*vec3(1.,.65,.23)*(.58*exp(-dy*17.)+1.36*exp(-dy*130.)+.28);
 }
 if(lab>0.)c=mix(c,vec3(.12,.9,1.)*1.09,lab);
 c+=vec3(1.,.76,.32)*match*(.45+exp(-length(p)*3.55));
 if(time>25.48&&time<26.68){
  vec2 q=p*2.-vec2(0.,.069);
  float d=length(q);
  float a=1.-smoothstep(.0,.53,abs(time-26.05));
  float arc=exp(-abs(d-.437)*96.);
  c*=1.-a*smoothstep(.425,.495,d)*.83;
  c+=vec3(1.,.66,.21)*a*(arc+.29*exp(-abs(d-.437)*13.));
 }
 c*=1.035-.38*dot(p,p);
 c=clamp(c*(1.045-.051*c),0.,1.);
 c+=(fract(52.982*fract(dot(gl_FragCoord.xy+time,vec2(.06711,.005838))))-.5)*.008;
 vec2 v=vec2(uv.x,1.-uv.y);
 vec4 tit=texture(labels,v),sc=texture(gauge,v);
 c=mix(c,tit.rgb,tit.a*label);c=mix(c,sc.rgb,sc.a*meter);
 vec2 sub=(v-vec2(0,.74))*vec2(1.,8.);
 if(sub.y>0.&&sub.y<1.){
  vec4 s=texture(caption,sub);
  c=mix(c,s.rgb,cap*s.a*smoothstep(0.,.09,sub.y)*smoothstep(0.,.09,1.-sub.y));
 }
 frag=vec4(c*(1.-shade),1.);
}
