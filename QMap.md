- state
```cpp
QMap<QString, int> map;
```
- insert
```cpp
map["one"] = 1;
map["three"] = 3;
map["seven"] = 7;

map.insert("twelve", 12);
```
- get value by key
```cpp
int num1 = map["thirteen"];
int num2 = map.value("thirteen");
```
if there is no item with the specified key in the map, return a default value(example: 0).
you also can set the default value by that:
```cpp
int timeout = map.value("TIMEOUT", 30);  // 30 is default value
``` 
- check contain
```cpp
int timeout = 30;
if (map.contains("TIMEOUT"))
    timeout = map.value("TIMEOUT");
```
In general, we recommend that you can use `contains()` and `value()` rather than operator[]() for looking up a key in the map. The reason is that operator[]() silently inserts an item into the map if no item exists with the same key(unless the map is const).
-  navigate through the map
```cpp
// Java-style
QMapIterator<QString, int> i(map);
while (i.hasNext())
{
    i.next();    // you should go next firstly.
    std::cout << i.key() << ":" << i.value() << std::endl;
}

// STL-style
QMap<QString, int>::const_iterator i = map.constBegin();
while (i != map.constEnd()) 
{
    std::cout << i.key() << ":" << i.value() << std::endl;
    ++i;
}
```
- multiple values per key
yes, you can use `QMultiMap`, but you also can do that by using `insertMulti()` instead of `insert()`.
    - retrieve all the values for a single key
```cpp
QList<int> values = map.values("plenty");
for (int i=0; i<values.size(); ++i)
{
    std::cout << values.at(i) << std::endl;
}

QMap<QString, int>::iterator i = map.find("plenty");
while (i != map.end() && i.key() == "plenty")
{
    std::cout << i.value() << std::endl;
    ++i;
}
```
- extract the values from a map
```cpp
QMap<QString, int> map;
foreach(int value, map)
    std::cout << value << endl;
```
- remove item
  `remove(key);` 

- clear
  `clear();`

