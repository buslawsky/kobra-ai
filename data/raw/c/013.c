#include <stdbool.h>
#include <stddef.h>
#include <string>
#include <vector>

#include <stddef.h>
double average(const double *v,size_t n){if(n==0)return 0;double s=0;for(size_t i=0;i<n;++i)s+=v[i];return s/(double)n;}

typedef struct { const char *title; int quantity; } ExtraRow3;
bool extra_valid_3(const ExtraRow3 *row) {
    return row != NULL && row->title != NULL && row->title[0] != '\0'
        && row->quantity >= 0;
}
size_t extra_count_3(const ExtraRow3 *rows, size_t count) {
    size_t accepted = 0;
    if (rows == NULL) return 0;
    for (size_t i = 0; i < count; ++i) if (extra_valid_3(&rows[i])) ++accepted;
    return accepted;
}
