###STL
####自定义std::vector的查找函数
这里假设vector中存储的是自定义对象，那么如何能够快速查找某一特定对象呢？
这要求自定义的对象已经可以被某种key唯一标识，我们假定key的类型为const char *。

首先我们需要自定义一个结构体: compare，然后继承std::binary_function模板。
需要重载操作符()，参数即为MyClass对象的引用，和key。
最后在该方法中实现自定义的比较逻辑即可。
```cpp
struct compare : std::binary_function<MyClass, const char *, bool> 
{  
  bool operator() (MyClass & c, const char* key) const  
  {  
    if (!strcmp(c.key, key))  return true;  
    else  return false;
  }  
};
 
std::vector<MyClass>::iterator iter;
iter = std::find_if(v.begin(), v.end(), std::bind2nd(compare(), v_key));
```
此时，迭代器iter指向的就是要查找的对象了，若没有找到则指向v.end()。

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

####如何对比vector内容
不多说，见代码:
```cpp
#include <iostream>
using std::cout;
using std::endl;
 
#include <algorithm>
#include <vector>
#include <iterator>
 
int main()
{
   int a1[ 10 ] = { 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 };
   int a2[ 10 ] = { 1, 2, 3, 4, 9, 6, 7, 8, 9, 10 };
   std::vector< int > v1( a1, a1 + 10 );
   std::vector< int > v2( a1, a1 + 10 );
   std::vector< int > v3( a2, a2 + 10 );
   std::ostream_iterator< int > output( cout, " " );
 
   cout << "Vector v1 contains: ";
   std::copy( v1.begin(), v1.end(), output );
   cout << "\nVector v2 contains: ";
   std::copy( v2.begin(), v2.end(), output );
   cout << "\nVector v3 contains: ";
   std::copy( v3.begin(), v3.end(), output );
 
   std::pair< std::vector< int >::iterator, std::vector< int >::iterator > location;
 
   location = std::mismatch( v1.begin(), v1.end(), v3.begin() );
   cout << "\nThere is a mismatch between v1 and v3 at location "
      << ( location.first - v1.begin() ) << "\nwhere v1 contains "
      << *location.first << " and v3 contains " << *location.second;
 
   return 0;
}
```
输出结果:

    Vector v1 contains: 1 2 3 4 5 6 7 8 9 10
    Vector v2 contains: 1 2 3 4 5 6 7 8 9 10
    Vector v3 contains: 1 2 3 4 9 6 7 8 9 10
    There is a mismatch between v1 and v3 at location 4
    where v1 contains 5 and v3 contains 9

若v1与v2相同，那么location的first和second将分别指向v1.end()和v2.end()。若遇到不同处，则分别指向其不同处的迭代器。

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