从套接字中接收的buf往往是unsigned char* 类型，当把它赋值给std::string的时候，往往会被默认截断。尤其是在buf中存在空字符时。

例如：std::string my_string("a\0b");
可以很容易的看到 `my_string`仅仅会包含a。那么如何让`my_string`包含后续的全部字符呢？

```cpp
std::string x("pq\0rs",5);  // 5 Characters as the input is now a char array with 5 characters.
```

这种方式叫做以char数组的形式构造std::string。而我们通常用的方式，其实是按照C-String的方式构造std::string。