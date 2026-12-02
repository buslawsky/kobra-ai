#include <map>
#include <string>
#include <vector>
auto count_tags(const std::vector<std::string>& xs){std::map<std::string,int> m;for(const auto& x:xs)++m[x];return m;}
