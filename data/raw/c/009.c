#include <stddef.h>
size_t copy_bounded(char *d,size_t cap,const char *s){if(!cap)return 0;size_t i=0;while(i+1<cap&&s[i]){d[i]=s[i];++i;}d[i]=0;return i;}
