我们都知道 vector 的初始化是可以给每一个元素赋初始值的，如：
```cpp
std::vector<int> vec(100, 1); // 给 vector 赋了 100 个 int 类型，值皆为 1.
```
问题来了，二维的 vector 如何赋值呢？能像上面那样吗？居然让我有点懵，后来试了试也是可以的：
```cpp
std::vector<std::vector<int> > vec(100, std::vector<int>(100, 1)); // 给vector 赋了 100 * 100 个 int 类型，值为1.
```