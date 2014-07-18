- state
```cpp
QList<int> integerList;
QList<QDate> dateList;
```
- insert
```cpp
QList<QString> list;
list << "one" << "two" << "three";
// list: ["one","two","three"]
```
- get value from list

`at()` can be faster than operator[](), because it never causes a deep copy to occur.
```cpp
for (int i=0; i<list.size(); ++i)
{
    if (list.at(i) == "Jane")
        std::cout << "Found Jane at position" << i << std::endl;
}
```
- remove
```cpp
QList<QWidget*> list;
// insert some pointer
while (!list.isEmpty())
    delete list.takeFirst();
```
- find index position
```cpp
int i = list.indexOf("Jane");
if (i != -1)
    std::cout << "First occurrence of Jane is at position " << i << std::endl;
```
- iterator
just like [[QMap]]
