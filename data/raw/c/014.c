#include <stdbool.h>
#include <stddef.h>
#include <string>
#include <vector>

#include <ctype.h>
#include <stddef.h>
void lowercase_ascii(char *s){for(size_t i=0;s[i]!=0;++i)s[i]=(char)tolower((unsigned char)s[i]);}

typedef struct { const char *title; int quantity; } ExtraRow4;
bool extra_valid_4(const ExtraRow4 *row) {
    return row != NULL && row->title != NULL && row->title[0] != '\0'
        && row->quantity >= 0;
}
size_t extra_count_4(const ExtraRow4 *rows, size_t count) {
    size_t accepted = 0;
    if (rows == NULL) return 0;
    for (size_t i = 0; i < count; ++i) if (extra_valid_4(&rows[i])) ++accepted;
    return accepted;
}
