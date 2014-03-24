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