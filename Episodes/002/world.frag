#version 330
in vec2 uv;
out vec4 frag;
uniform sampler2D atlas,day;
uniform float time,road,spin,schematic,stop;
uniform int mode;
uniform vec4 planet;
uniform vec2 tilt;
const float PI=3.14159265;
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float sat(float x){return clamp(x,0.,1.);}
float gas(vec2 s){return texture(atlas,s).r;}
float hash(vec2 p){vec3 p3=fract(vec3(p.xyx)*.1031);p3+=dot(p3,p3.yzx+33.33);return fract((p3.x+p3.y)*p3.z);}
vec3 ridge(vec3 c,vec2 p,float depth,float y,float s,vec3 color){
 float x=p.x*s+road*depth;
 float mountain=.18*sin(x*4.1)+.077*sin(x*7.4)+.031*cos(x*21.)+.017*sin(x*57.)+.008*sin(x*106.);
 float h=p.y-y-mountain;
 float v=gas(vec2(x*.32,p.y*.28));
 vec3 rock=mix(color,color*1.38,sat(v+h*1.9));
 return mix(c,rock,smoothstep(-.002,.002,-h));
}
vec3 valley(vec2 p){
 float space=float(mode==0);
 float rise=smoothstep(1.9,4.75,time)*space;
 p.y-=.11+rise*.48;
 vec2 sun=vec2(-.305,.432);
 vec3 c=mix(vec3(1.,.676,.436),vec3(.153,.571,.807),smoothstep(-.06,.92,p.y));
 float f=gas(vec2(p.x*.18+time*.002,p.y*.51));
 float w=gas(vec2(p.x*.5+.15,p.y*1.9));
 c=mix(c,vec3(1.,.897,.777),smoothstep(.45,.77,.76*f+.24*w)*.88);
 float d=length(p-sun);
 c+=vec3(.82,.57,.28)*exp(-d*4.)+vec3(.82,.78,.65)*(1.-smoothstep(.086,.09,d));
 c=ridge(c,p,.011,.13,.74,vec3(.575,.471,.549));
 c=ridge(c,p+vec2(.89,0),.029,-.054,.99,vec3(.274,.465,.525));
 c=ridge(c,p+vec2(1.8,0),.058,-.218,1.31,vec3(.107,.336,.329));
 if(p.y<-.308){
  float y=-p.y-.308;
  float field=smoothstep(-.005,.005,.046*cos(p.x*6.+road*.61)-.19+y);
  vec3 water=mix(vec3(.489,.767,.794),vec3(.198,.526,.678),y*3.);
  water+=vec3(.54,.38,.25)*pow(gas(vec2(p.x*1.7+road*.27,p.y*54.)),3.)*exp(-abs(p.x+.3)*5.);
  c=mix(water,mix(vec3(.361,.53,.203),vec3(.096,.261,.197),sat(y)),field);
 }
 return c;
}
vec3 space(vec2 p){
 vec2 s=rot(.06*sin(.22*time))*p*.41+vec2(.004*time,.38);
 vec4 a=texture(atlas,s);
 vec3 v=vec3(.008,.021,.067)+vec3(.035,.155,.23)*pow(a.r,2.)+vec3(.133,.049,.098)*pow(gas(s+.43),2.4);
 v+=a.g*vec3(.75,.86,1.)*(.82+.18*sin(2.*time+p.x*16.))+a.a*vec3(1.,.76,.48);
 v+=vec3(.12,.54,.72)*exp(-length(p-vec2(-.47,.69))*4.7);
 return v;
}
float band(float x,float w){return 1.-smoothstep(w,w+max(fwidth(x),.001),abs(x));}
void main(){
 vec2 p=(uv-.5)*vec2(1.125,2.);
 if(mode==0 || mode==1 || mode==2){frag=vec4(valley(p),1.);return;}
 vec3 c=space(p);
 float r=planet.z;
 vec2 q=rot(-tilt.x)*(p-planet.xy)/r;
 float d=length(q);
 float feather=max(fwidth(d),.0002);
 vec3 light=normalize(vec3(-.84,.61,.48));
 float edge=sat(dot(normalize(q),light.xy)+.37);
 float glow=exp(-max(0.,d-1.)*22.);
 c+=vec3(.05,.376,.91)*glow*(.32+edge);
 c+=vec3(.38,.97,1.)*exp(-abs(d-1.)*115.)*edge;
 if(d<1.+feather){
  vec3 n=vec3(q,sqrt(max(0.,1.-d*d)));
  vec3 v=n;v.yz=rot(tilt.y)*n.yz;
  float lon=atan(v.x,v.z)/6.283185-.5*spin/PI;
  float lat=asin(clamp(v.y,-1.,1.))/PI;
  vec2 st=vec2(lon+.5,.5-lat);
  vec3 tex=texture(day,st).rgb;
  float ocean=smoothstep(.014,.101,tex.b-tex.r);
  float ndl=dot(n,light);
  float diffuse=smoothstep(-.18,.54,ndl);
  vec3 land=tex*vec3(1.18,1.29,1.09)+vec3(.022,.063,.02);
  vec3 sea=vec3(.021,.119,.331)+vec3(.014,.286,.375)*sat(tex.b*1.7-.35);
  vec3 base=mix(land,sea,ocean);
  vec2 wind=st*vec2(3.,1.7)+vec2(-.001*time,.003);
  wind.y+=.045*sin(wind.x*11.+wind.y*12.)+.054*gas(st*3.);
  float f=gas(wind)*.63+gas(wind*2.17)*.25+gas(wind*6.5)*.12;
  float cloud=smoothstep(.533,.729,f)*.83;
  base=mix(base,vec3(.96,.99,1.),cloud);
  vec3 sphere=base*(.112+diffuse*.995)+vec3(.016,.036,.095);
  float glint=pow(sat(dot(n,normalize(light+vec3(0,0,1)))),48.);
  sphere+=vec3(.92,.89,.67)*glint*ocean*(1.-cloud)*.53;
  float city=pow(hash(floor(st*vec2(1570,785))),12.)*smoothstep(.18,.4,tex.r)*(1.-ocean);
  sphere+=vec3(.92,.45,.12)*city*(1.-diffuse)*.83;
  sphere+=vec3(.06,.44,.91)*pow(1.-n.z,2.6)*(.58+.95*edge);
  sphere+=vec3(.84,.61,.34)*pow(1.-n.z,5.)*edge;
  float grid=band(sin(lon*PI*18.),.009)+band(sin(lat*PI*12.),.009);
  vec3 graph=mix(vec3(.014,.087,.173),vec3(.09,.55,.59),1.-ocean)*(.65+.36*diffuse)+vec3(.065,.27,.34)*grid;
  sphere=mix(sphere,graph,schematic*.82);
  float equator=planet.w;
  float width=.0053+.009*smoothstep(10.8,11.5,time)*(1.-step(15.,time));
  sphere+=equator*vec3(1.,.644,.162)*(band(v.y,width)*1.22+.35*exp(-abs(v.y)*33.));
  float moving=band(sin(PI*lon*14.),.052);
  sphere+=equator*vec3(1.,.96,.56)*moving*band(v.y,.019);
  sphere=mix(sphere,sphere*vec3(1.28,.72,.6),stop*.64);
  c=mix(c,sphere,1.-smoothstep(1.-feather,1.+feather,d));
 }
 float sun=length(q-vec2(-.76,.66));
 c+=vec3(.98,.58,.22)*(.83*exp(-sun*18.)+.26*exp(-sun*5.));
 c+=vec3(.45,.81,1.)*schematic*band(d-1.087,.002);
 frag=vec4(c,1.);
}
