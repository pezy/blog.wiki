## 如何将Sqlite 的查询结果存为csv 文件？

```sh
sqlite> .mode csv
sqlite> .output test.csv
sqlite> select * from tb;
sqlite> .output stdout
```


