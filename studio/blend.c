#include <stdint.h>
void over(uint8_t*restrict d,const uint8_t*restrict s,int w,int h,int ds,int ss,int al){
 for(int y=0;y<h;y++){uint8_t*D=d+(long)y*ds;const uint8_t*S=s+(long)y*ss;
  for(int x=0;x<w;x++){int a=S[4*x+3];if(!a)continue;
   if(al==256){int ia=255-a;if(!ia){D[3*x]=S[4*x];D[3*x+1]=S[4*x+1];D[3*x+2]=S[4*x+2];}
    else for(int c=0;c<3;c++){D[3*x+c]=S[4*x+c]+((D[3*x+c]*ia*257+32768)>>16);}}
   else{int ia=255-((a*al)>>8);for(int c=0;c<3;c++){int v=((S[4*x+c]*al)>>8)+((D[3*x+c]*ia*257+32768)>>16);D[3*x+c]=v>255?255:v;}}
  }}}
