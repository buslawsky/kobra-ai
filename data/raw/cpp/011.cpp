#include <stdbool.h>
#include <stddef.h>
#include <string>
#include <vector>

#include <vector>
#include <algorithm>
std::vector<int> positives(const std::vector<int>& v){std::vector<int> r;std::copy_if(v.begin(),v.end(),std::back_inserter(r),[](int n){return n>0;});return r;}

struct ExtraRow1 { std::string title; int quantity; };
std::vector<ExtraRow1> extra_valid_1(const std::vector<ExtraRow1>& rows) {
    std::vector<ExtraRow1> accepted;
    for (const auto& row : rows)
        if (!row.title.empty() && row.quantity >= 0) accepted.push_back(row);
    return accepted;
}
