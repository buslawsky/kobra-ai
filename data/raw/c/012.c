#include <stdbool.h>
#include <stddef.h>
#include <string>
#include <vector>

#include <stdbool.h>
#include <stddef.h>
bool contains(const int *v,size_t n,int x){for(size_t i=0;i<n;++i)if(v[i]==x)return true;return false;}

typedef struct { const char *title; int quantity; } ExtraRow2;
bool extra_valid_2(const ExtraRow2 *row) {
    return row != NULL && row->title != NULL && row->title[0] != '\0'
        && row->quantity >= 0;
}
size_t extra_count_2(const ExtraRow2 *rows, size_t count) {
    size_t accepted = 0;
    if (rows == NULL) return 0;
    for (size_t i = 0; i < count; ++i) if (extra_valid_2(&rows[i])) ++accepted;
    return accepted;
}
