#include <stdbool.h>
#include <stddef.h>
#include <string>
#include <vector>

#include <map>
#include <string>
#include <vector>
auto count_tags(const std::vector<std::string>& xs){std::map<std::string,int> m;for(const auto& x:xs)++m[x];return m;}

struct ExtraRow5 { std::string title; int quantity; };
std::vector<ExtraRow5> extra_valid_5(const std::vector<ExtraRow5>& rows) {
    std::vector<ExtraRow5> accepted;
    for (const auto& row : rows)
        if (!row.title.empty() && row.quantity >= 0) accepted.push_back(row);
    return accepted;
}
