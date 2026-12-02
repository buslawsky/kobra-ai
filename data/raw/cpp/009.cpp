#include <vector>
int at_or_default(const std::vector<int>& v,size_t i,int d){return i<v.size()?v[i]:d;}
