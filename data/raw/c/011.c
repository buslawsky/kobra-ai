#include <stdbool.h>
#include <stddef.h>
#include <string>
#include <vector>

#include <stddef.h>
size_t count_even(const int *v,size_t n){size_t c=0;for(size_t i=0;i<n;++i)if(v[i]%2==0)++c;return c;}

typedef struct { const char *title; int quantity; } ExtraRow1;
bool extra_valid_1(const ExtraRow1 *row) {
    return row != NULL && row->title != NULL && row->title[0] != '\0'
        && row->quantity >= 0;
}
size_t extra_count_1(const ExtraRow1 *rows, size_t count) {
    size_t accepted = 0;
    if (rows == NULL) return 0;
    for (size_t i = 0; i < count; ++i) if (extra_valid_1(&rows[i])) ++accepted;
    return accepted;
}
