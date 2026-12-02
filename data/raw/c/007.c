#include <stddef.h>
void reverse_ints(int *v,size_t n){for(size_t i=0;i<n/2;++i){int t=v[i];v[i]=v[n-i-1];v[n-i-1]=t;}}
