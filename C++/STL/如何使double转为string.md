标准做法：

```cpp
#include <sstream>
#include <iomanip>

double dValue;
std::ostringstream oss;
oss << dValue;
// if you want to setprecision or fixed it:
// oss << std::fixed << std::setprecision(2) << dValue;
std::cout << oss.str() << std::endl;
```

c++11的做法：

```cpp
double dValue;
std::string str = std::to_string(dValue);
```

参考[这里](http://zh.cppreference.com/w/cpp/string/basic_string/to_string)