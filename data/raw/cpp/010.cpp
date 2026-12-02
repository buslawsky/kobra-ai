#include <string>
#include <vector>
struct Note{std::string title;bool archived;};
std::vector<Note> active(const std::vector<Note>& v){std::vector<Note> r;for(const auto& n:v)if(!n.archived)r.push_back(n);return r;}
