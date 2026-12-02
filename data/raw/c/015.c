#include <stdbool.h>
#include <stddef.h>
#include <string>
#include <vector>

#include <stdbool.h>
#include <stddef.h>
bool is_sorted(const int *v,size_t n){for(size_t i=1;i<n;++i)if(v[i]<v[i-1])return false;return true;}

typedef struct { const char *title; int quantity; } ExtraRow5;
bool extra_valid_5(const ExtraRow5 *row) {
    return row != NULL && row->title != NULL && row->title[0] != '\0'
        && row->quantity >= 0;
}
size_t extra_count_5(const ExtraRow5 *rows, size_t count) {
    size_t accepted = 0;
    if (rows == NULL) return 0;
    for (size_t i = 0; i < count; ++i) if (extra_valid_5(&rows[i])) ++accepted;
    return accepted;
}
