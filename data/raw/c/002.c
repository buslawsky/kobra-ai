#include <stdbool.h>
#include <stddef.h>
bool contains(const int *v,size_t n,int x){for(size_t i=0;i<n;++i)if(v[i]==x)return true;return false;}
