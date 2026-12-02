#include <ctype.h>
#include <stddef.h>
void lowercase_ascii(char *s){for(size_t i=0;s[i]!=0;++i)s[i]=(char)tolower((unsigned char)s[i]);}
