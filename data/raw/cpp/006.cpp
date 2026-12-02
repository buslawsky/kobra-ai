#include <fstream>
#include <iterator>
#include <stdexcept>
#include <string>
std::string read_text(const std::string& p){std::ifstream f(p);if(!f)throw std::runtime_error("open failed");return {std::istreambuf_iterator<char>(f),{}};}
