## 如何正确的清空vector

`std::vector` 本身提供了`clear()` 方法，但是这只能清空容器中的内容，却无法释放占用的内存。
经过早期C++程序员的摸索，找到一种折衷的方法：

```cpp
std::vector<int> new_vec;
vec.swap(new_vec);
```

这种办法利用的是局部变量会在方法结束时被系统销毁，所以置换到`new_vec` 的内存就可以放心的交给系统了。
但上述办法终究是一种丑陋的解决方案，在支持c++11 的编译器中我们可以考虑使用`shrink_to_fit()` 方法。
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

## 如何比较vector内容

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

```
Vector v1 contains: 1 2 3 4 5 6 7 8 9 10
Vector v2 contains: 1 2 3 4 5 6 7 8 9 10
Vector v3 contains: 1 2 3 4 9 6 7 8 9 10
There is a mismatch between v1 and v3 at location 4
where v1 contains 5 and v3 contains 9
```

若`v1` 与`v2` 相同，那么`location` 的`first` 和`second` 将分别指向`v1.end()` 和`v2.end()`。若遇到不同处，则分别指向其不同处的迭代器。

## 如何连接两个vector

```cpp
std::vector<int> vec1 = {1,2,3};
std::vector<int> vec2 = {4,5,6};
vec1.insert(vec1.end(), vec2.begin(), vec2.end());
```

## 如何让string 包含空字符

从套接字中接收的`buf` 往往是`unsigned char*` 类型，当把它赋值给`std::string` 的时候，往往会被默认截断。尤其是在`buf` 中存在空字符时。

例如：`std::string my_string("a\0b");`
可以很容易的看到 `my_string` 仅仅会包含`a`。那么如何让`my_string` 包含后续的全部字符呢？

```cpp
std::string x("pq\0rs",5);  // 5 Characters as the input is now a char array with 5 characters.
```

这种方式叫做以`char` 数组的形式构造`std::string` 。而我们通常用的方式，其实是按照`C-String` 的方式构造`std::string`。

##如何清除std::string中的所有空字符，如回车、空格、Tab键等？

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

## 十进制与二进制的互转

```cpp
// 十进制 -> 二进制
std::string binary = std::bitset<8>(128).to_string(); // 10000000
// 二进制 -> 十进制
unsigned long decimal = std::bitset<8>(binary).to_ulong(); // 128
```

references: [C++ - Decimal to binary converting](http://stackoverflow.com/questions/22746429/c-decimal-to-binary-converting)

## 读取文件

对于小于2G的文件，都可以考虑下述解决思路：

1. 读取全部文件到内存
2. 解析内存字符串
3. 释放内存

## STL的方法

仅记录常规步骤：
```cpp
#include <iostream>
#include <fstream>
#include <sstream>

int main()
{
    std::ifstream is("data.txt", std::ifstream::in);
    if (is)
    {
        // read into memory
        is.seekg (0, is.end);
        int length = is.tellg();
        is.seekg (0, is.beg);

        char *buffer = new char[length];
        is.read(buffer, length);
        is.close();

        // parse buffer.

        delete [] buffer;
    }

    return 0;
} 
```

-----

参考我的[这个答案](http://segmentfault.com/q/1010000000753128/a-1020000000753444)。
