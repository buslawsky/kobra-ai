#include <algorithm>
#include <iostream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>
struct Task{int id;std::string title;int priority;bool done;};
class TaskPlanner{
 std::vector<Task> tasks; int next_id=1;
public:
 void add(std::string title,int priority){if(title.empty())throw std::invalid_argument("title required");if(priority<1||priority>3)throw std::invalid_argument("priority 1..3");tasks.push_back({next_id++,std::move(title),priority,false});}
 bool complete(int id){for(auto& t:tasks)if(t.id==id){t.done=true;return true;}return false;}
 std::vector<Task> open()const{std::vector<Task> result;for(const auto& t:tasks)if(!t.done)result.push_back(t);std::stable_sort(result.begin(),result.end(),[](const auto&a,const auto&b){return a.priority>b.priority;});return result;}
};
int main(){TaskPlanner board;board.add("Prepare workshop",3);board.add("Print handouts",1);for(const auto&t:board.open())std::cout<<t.title<<" P"<<t.priority<<'\n';}
