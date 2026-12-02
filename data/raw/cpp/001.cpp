#include <vector>
#include <algorithm>
std::vector<int> positives(const std::vector<int>& v){std::vector<int> r;std::copy_if(v.begin(),v.end(),std::back_inserter(r),[](int n){return n>0;});return r;}
