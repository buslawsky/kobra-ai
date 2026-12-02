#include <queue>
#include <vector>
std::vector<int> sorted_values(std::vector<int> v){std::priority_queue<int,std::vector<int>,std::greater<int>> q(v.begin(),v.end());std::vector<int> r;while(!q.empty()){r.push_back(q.top());q.pop();}return r;}
