```cpp
std::vector<int> vec1 = {1,2,3};
std::vector<int> vec2 = {4,5,6};
vec1.insert(vec1.end(), vec2.begin(), vec2.end());
```