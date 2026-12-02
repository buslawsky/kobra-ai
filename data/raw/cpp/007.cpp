#include <string_view>
bool has_prefix(std::string_view s,std::string_view p){return s.size()>=p.size()&&s.substr(0,p.size())==p;}
