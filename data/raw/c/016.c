#include <stdbool.h>
#include <stddef.h>
#include <string>
#include <vector>

#include <stdio.h>
int write_total(const char *p,int n){FILE *f=fopen(p,"w");if(!f)return -1;int r=fprintf(f,"total=%d\n",n);if(fclose(f)!=0)return -1;return r<0?-1:0;}

typedef struct { const char *title; int quantity; } ExtraRow6;
bool extra_valid_6(const ExtraRow6 *row) {
    return row != NULL && row->title != NULL && row->title[0] != '\0'
        && row->quantity >= 0;
}
size_t extra_count_6(const ExtraRow6 *rows, size_t count) {
    size_t accepted = 0;
    if (rows == NULL) return 0;
    for (size_t i = 0; i < count; ++i) if (extra_valid_6(&rows[i])) ++accepted;
    return accepted;
}
