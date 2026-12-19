 if(m>=9){
  vec3 hue=base;
  float fx=dot(n,l);
  float diff=.30+.62*smoothstep(-.47,.88,fx)+.08*n.y;
  float refl=pow(shine,22.);
  if(m==10){
   float w=sin(86.*U.y+4.*sin(4.*U.x)+4.*sin(6.*U.z));
   hue*=1.+w*.038+.052*noise(U*vec3(1.,42.,2.));
  }
  if(m==11){
   hue*=.94+.07*noise(U*98.);
   hue*=1.-.15*pow(abs(U.y*U.x),4.);
  }
  if(m==12){
   float t=fract((P.x+P.y*.45)*.66);
   hue+=.13*smoothstep(.34,.38,t)*(1.-smoothstep(.55,.56,t));
   hue+=vec3(.15,.34,.39)*pow(f,.7);
   refl+=.12*n.y;
  }
  c=hue*(vec3(.71,.69,.87)*diff+vec3(.34,.235,.085)*key)+.058*refl+.09*edge*rim;
  c+=vec3(.20,.105,.042)*pow(sat(dot(n,normalize(vec3(-.92,.3,-.2)))),8.);
  if(m==13)c=base;
 }
 if(location<3){
  c*=vec3(1.046,.995,.944);
  if(m<9)c+=vec3(.19,.098,.046)*pow(sat(-n.x*.78+n.y*.32-n.z*.4),3.);
  float amount=1.-exp(-max(0.,-P.z-2.)*(location==0?.035:.018));
  c=mix(c,vec3(.84,.668,.566),amount*.84);
 }
 float bg=smoothstep(6.3,10.5,6.-P.z);
 if(location==2)bg=smoothstep(.56,2.1,-P.z)+smoothstep(17.8,18.87,time)*(1.-smoothstep(19.26,20.,time))*smoothstep(.16,.29,-P.z);
 frag=vec4(c,clamp(bg,0.,1.));
}
