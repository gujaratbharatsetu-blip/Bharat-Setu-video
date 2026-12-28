// original procedural golden-hour sky: raymarched cumulus layer, upper hemisphere (u=azimuth, v=elevation)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <omp.h>
static unsigned h3(int x,int y,int z){unsigned h=x*374761393u+y*668265263u+z*2147483647u*3u+z*1274126177u;h=(h^(h>>13))*1274126177u;return h^(h>>16);}
static float vn(float x,float y,float z){int X=floorf(x),Y=floorf(y),Z=floorf(z);float a=x-X,b=y-Y,c=z-Z;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);
#define G(i,j,k) ((h3(X+i,Y+j,Z+k)&0xffff)*(1.f/65535))
 float l=G(0,0,0)+(G(1,0,0)-G(0,0,0))*a,m=G(0,1,0)+(G(1,1,0)-G(0,1,0))*a,n=G(0,0,1)+(G(1,0,1)-G(0,0,1))*a,o=G(0,1,1)+(G(1,1,1)-G(0,1,1))*a;
 l+=(m-l)*b;n+=(o-n)*b;return l+(n-l)*c;}
static float fbm(float x,float y,float z,int o){float s=0,a=.5;for(;o--;){s+=a*vn(x,y,z);x=x*2.03f+17;y=y*2.03f+5;z=z*2.03f+9;a*=.5f;}return s;}
#define B0 1100.f
#define B1 2300.f
static float dens(float x,float y,float z,int o){float h=(y-B0)/(B1-B0);if(h<0||h>1)return 0;
 float cov=fbm(x/3400+3,z/3400+7.3,1.7,3); float sh=h<.12f?h/.12f:powf(1-(h-.12f)/.88f,.55f);
 float d=fbm(x/620,y/480,z/620,o)-.02f; float v=(cov*1.15f+d*1.0f-1.055f)*1.0f; v=v+ (sh-1)*.42f; return v>0?fminf(v*5,1):0;}
int main(){int W=6144,H=1536;unsigned char*im=malloc(W*H*3);
 float sx=-.55,sy=.30,sz=.78,l=sqrtf(sx*sx+sy*sy+sz*sz);sx/=l;sy/=l;sz/=l;
#pragma omp parallel for schedule(dynamic,8)
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){float el=(j+.5f)/H*M_PI/2,az=((i+.5f)/W-.5f)*2*M_PI;
  float dx=cosf(el)*cosf(az),dy=sinf(el),dz=cosf(el)*sinf(az),mu=dx*sx+dy*sy+dz*sz;
  float e=1-powf(1-dy,4.2f); float c[3]={.93f+(.085f-.93f)*e,.70f+(.23f-.70f)*e,.50f+(.56f-.50f)*e};
  float g=powf(fmaxf(mu,0),6)*.45f*(1-e*.6f)+powf(fmaxf(mu,0),60)*.55f; c[0]+=g*.9f;c[1]+=g*.58f;c[2]+=g*.25f;
  // high cirrus
  {float k=6500/fmaxf(dy,.04f);float q=fbm(dx*k/5200+2,dz*k/1500,3,5);q=fmaxf(0,q-.5f)*1.5f*fminf(1,dy*5);c[0]+=(1.0f-c[0])*q;c[1]+=(.86f-c[1])*q;c[2]+=(.78f-c[2])*q;}
  if(dy>.012f){float t0=B0/dy,t1=B1/dy;if(t1>45000)t1=45000;if(t0<t1){int N=56;float st=(t1-t0)/N,T=1,r[3]={0,0,0};float o=(h3(i,j,1)&255)/255.f;
   float ph=.55f+1.5f*powf(fmaxf(mu,0),5)+3.5f*powf(fmaxf(mu,0),40);
   for(int n=0;n<N&&T>.02f;n++){float t=t0+(n+o)*st,x=dx*t,y=dy*t,z=dz*t;float d=dens(x,y,z,6);if(d<=0)continue;
     float s=0;for(int m=1;m<=5;m++){float u=m*m*16.f+20;s+=dens(x+sx*u,y+sy*u,z+sz*u,4)*(m*32-16+10);}
     float L=.75f*expf(-s*.011f)+.25f*expf(-s*.0025f);float hh=(y-B0)/(B1-B0);float a=1-expf(-d*fminf(st,120)*.03f);
     float P=1-.6f*expf(-d*4);
     float R=L*ph*P*2.1f; float col[3]={R*1.0f+.17f+.16f*hh,R*.74f+.19f+.17f*hh,R*.52f+.28f+.20f*hh};
     float hz=1-expf(-t/16000);float hc[3]={.90f,.68f,.52f};
     for(int q=0;q<3;q++)r[q]+=T*a*(col[q]+(hc[q]-col[q])*hz);T*=1-a;}
   float f=fminf(1,(dy-.012f)/.05f);for(int q=0;q<3;q++){float n=c[q]*T+r[q];c[q]+=(n-c[q])*f;}}}
  for(int q=0;q<3;q++){float v=c[q];v=v>1.6f?1.6f:v;v=v/1.6f;v=v<=.0031308f?12.92f*v:1.055f*powf(v,1/2.4f)-.055f;im[((H-1-j)*W+i)*3+q]=v*255+.5f;}}
 fwrite(im,1,W*H*3,stdout);}
