#include <stdbool.h>
#include <stddef.h>
#include <string>
#include <vector>

#include <stdexcept>
#include <string>
struct Product{std::string name;int quantity=0;void restock(int n){if(n<=0)throw std::invalid_argument("positive quantity required");quantity+=n;}};

struct ExtraRow2 { std::string title; int quantity; };
std::vector<ExtraRow2> extra_valid_2(const std::vector<ExtraRow2>& rows) {
    std::vector<ExtraRow2> accepted;
    for (const auto& row : rows)
        if (!row.title.empty() && row.quantity >= 0) accepted.push_back(row);
    return accepted;
}
