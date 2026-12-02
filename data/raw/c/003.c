#include <stddef.h>
double average(const double *v,size_t n){if(n==0)return 0;double s=0;for(size_t i=0;i<n;++i)s+=v[i];return s/(double)n;}
