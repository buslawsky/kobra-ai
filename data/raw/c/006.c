#include <stdio.h>
int write_total(const char *p,int n){FILE *f=fopen(p,"w");if(!f)return -1;int r=fprintf(f,"total=%d\n",n);if(fclose(f)!=0)return -1;return r<0?-1:0;}
