#include <numeric>
#include <vector>
double mean(const std::vector<double>& v){if(v.empty())return 0;return std::accumulate(v.begin(),v.end(),0.0)/v.size();}
