#include <optional>
#include <vector>
std::optional<size_t> find_index(const std::vector<int>& v,int x){for(size_t i=0;i<v.size();++i)if(v[i]==x)return i;return std::nullopt;}
