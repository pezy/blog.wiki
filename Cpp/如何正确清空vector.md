####如何正确的清空vector
std::vector本身提供了clear()方法，但是这只能清空容器中的内容，却无法释放占用的内存。
经过早期C++程序员的摸索，找到一种折衷的方法：

    std::vector<int> new_vec;
    vec.swap(new_vec);

这种办法利用的是局部变量会在方法结束时被系统销毁，所以置换到new_vec的内存就可以放心的交给系统了。
但上述办法终究是一种丑陋的解决方案，在支持c++11的编译器中我们可以考虑使用shrink_to_fit()方法。
以下是实例程序：
```cpp
#include <iostream>
#include <vector>
 
int main()
{
    std::vector<int> v;
    std::cout << "Default-constructed capacity is " << v.capacity() << '\n';
    v.resize(100);
    std::cout << "Capacity of a 100-element vector is " << v.capacity() << '\n';
    v.clear();
    std::cout << "Capacity after clear() is " << v.capacity() << '\n';
    v.shrink_to_fit();
    std::cout << "Capacity after shrink_to_fit() is " << v.capacity() << '\n';
}
```
看看运行结果，将更有助于理解vector的内存机制。