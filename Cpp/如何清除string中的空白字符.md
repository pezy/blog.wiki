####如何清除std::string中的所有空字符，如回车、空格、Tab键等？
示例代码如下：
```cpp
#include <algorithm>
#include <string>
#include <iostream>
#include <cctype>

int main()
{
    std::string str2 = "Text\n with\tsome \t  whitespaces\n\n";
    str2.erase(std::remove_if(str2.begin(), 
                          str2.end(),
                          [](char x){return std::isspace(x);}),
           str2.end());
    std::cout << str2 << '\n';
}
```