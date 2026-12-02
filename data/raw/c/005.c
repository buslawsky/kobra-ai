#include <stdbool.h>
#include <stddef.h>
bool is_sorted(const int *v,size_t n){for(size_t i=1;i<n;++i)if(v[i]<v[i-1])return false;return true;}
