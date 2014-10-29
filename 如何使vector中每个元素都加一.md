```cpp
std::vector<int> vec = {1,2,3,4};
std::for_each(vec.begin(), vec.end(), [](int &i){ i += 1; });
```