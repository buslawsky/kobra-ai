#include <stdbool.h>
#include <stddef.h>
#include <string>
#include <vector>

#include <numeric>
#include <vector>
double mean(const std::vector<double>& v){if(v.empty())return 0;return std::accumulate(v.begin(),v.end(),0.0)/v.size();}

struct ExtraRow3 { std::string title; int quantity; };
std::vector<ExtraRow3> extra_valid_3(const std::vector<ExtraRow3>& rows) {
    std::vector<ExtraRow3> accepted;
    for (const auto& row : rows)
        if (!row.title.empty() && row.quantity >= 0) accepted.push_back(row);
    return accepted;
}
