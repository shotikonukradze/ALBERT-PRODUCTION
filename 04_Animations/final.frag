#version 330
in vec2 uv;out vec4 frag;
uniform sampler2D scene,caption,portal;
uniform vec4 optics;
uniform vec3 flare;
uniform float time,opacity,zoom;
vec3 sampleAt(vec2 p){return texture(scene,p).rgb;}
void main(){
 vec2 coord=mix(uv,optics.xy,1.-1./zoom);vec2 r=(coord-optics.xy)*vec2(.5625,1.);
 float d=length(r);
 vec2 xy=coord;
 float lens=1.-smoothstep(optics.z*.925,optics.z,d);
 if(optics.z>0.)xy-=lens*(coord-optics.xy)*.17;
 vec3 c=sampleAt(xy);
 if(optics.w>.001){
  vec2 delta=(uv-optics.xy)*optics.w;
  for(int i=1;i<=5;i++)c+=sampleAt(xy+delta*(float(i)/5.-.5));
  c/=6.;
 }
 if(time>8.5 && time<10.45 && lens>0.){
  vec2 m=r/optics.z;float w=smoothstep(8.5,9.44,time);
  vec2 p=.5+m*vec2(.61,.345)*mix(.84,1.19,w);
  float pass=smoothstep(10.04,10.439,time);p=mix(p,uv,pass);vec3 field=texture(portal,p).rgb;
  c=mix(c,field+vec3(.03,.16,.2)*pow(length(m),4.),lens*w);
 }
 vec2 q=(coord-flare.xy)*vec2(.5625,1.);
 float v=length(q);
 c+=flare.z*vec3(1.,.72,.32)*(.18*exp(-5.*v)+.57*exp(-31.*v)+.63*exp(-abs(q.y)*440.-abs(q.x)*9.)+.35*exp(-abs(q.x)*430.-abs(q.y)*22.));
 if(optics.z>0. && time<10.15)c+=lens*vec3(.064,.133,.173)*(.25+.7*pow(d/optics.z,3.));
 if(time>10.04 && time<10.45)c=mix(c,texture(portal,uv).rgb,smoothstep(10.22,10.445,time));vec2 z=(uv-.5)*vec2(1.33,1.);
 c*=1.047-.38*dot(z,z);
 c=c*(1.07-.055*c)+vec3(.0,.004,.014);
 float grain=fract(52.982*fract(dot(gl_FragCoord.xy+mod(time,30.),vec2(.06711,.005838))));
 c+=(grain-.5)*.012;
 vec2 textUV=(vec2(uv.x,1.-uv.y)-vec2(.0,.74))*vec2(1.,8.);
 if(textUV.y>0. && textUV.y<1.){
  vec4 s=texture(caption,textUV);
  c=mix(c,s.rgb,opacity*s.a*smoothstep(.0,.105,textUV.y)*smoothstep(.0,.105,1.-textUV.y));
 }
 frag=vec4(c,1.);
}



