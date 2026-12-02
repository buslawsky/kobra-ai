#include <stdbool.h>
#include <stddef.h>
#include <string>
#include <vector>

#include <fstream>
#include <iterator>
#include <stdexcept>
#include <string>
std::string read_text(const std::string& p){std::ifstream f(p);if(!f)throw std::runtime_error("open failed");return {std::istreambuf_iterator<char>(f),{}};}

struct ExtraRow6 { std::string title; int quantity; };
std::vector<ExtraRow6> extra_valid_6(const std::vector<ExtraRow6>& rows) {
    std::vector<ExtraRow6> accepted;
    for (const auto& row : rows)
        if (!row.title.empty() && row.quantity >= 0) accepted.push_back(row);
    return accepted;
}
