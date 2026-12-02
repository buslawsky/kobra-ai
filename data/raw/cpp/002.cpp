#include <stdexcept>
#include <string>
struct Product{std::string name;int quantity=0;void restock(int n){if(n<=0)throw std::invalid_argument("positive quantity required");quantity+=n;}};
