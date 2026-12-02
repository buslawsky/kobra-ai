#include <stddef.h>
int max_value(const int *v,size_t n,int *out){if(!n||!out)return 0;int m=v[0];for(size_t i=1;i<n;++i)if(v[i]>m)m=v[i];*out=m;return 1;}
