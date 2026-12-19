#version 330
in vec3 pos,nor;
in mat4 model;
in vec4 ink;
out vec3 N,P,U;
flat out vec4 tint;
void main(){
 P=(model*vec4(pos,1)).xyz; U=pos;
 N=normalize(transpose(inverse(mat3(model)))*nor);
 tint=ink;float d=6.-P.z;
 gl_Position=vec4(P.xy*vec2(1.7777778,1.)*1.96,d*1.001-.101,d);
}
