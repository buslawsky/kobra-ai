#include <stdbool.h>
#include <stddef.h>
#include <string>
#include <vector>

#include <optional>
#include <vector>
std::optional<size_t> find_index(const std::vector<int>& v,int x){for(size_t i=0;i<v.size();++i)if(v[i]==x)return i;return std::nullopt;}

struct ExtraRow4 { std::string title; int quantity; };
std::vector<ExtraRow4> extra_valid_4(const std::vector<ExtraRow4>& rows) {
    std::vector<ExtraRow4> accepted;
    for (const auto& row : rows)
        if (!row.title.empty() && row.quantity >= 0) accepted.push_back(row);
    return accepted;
}
