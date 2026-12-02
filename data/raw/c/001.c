#include <stddef.h>
size_t count_even(const int *v,size_t n){size_t c=0;for(size_t i=0;i<n;++i)if(v[i]%2==0)++c;return c;}
