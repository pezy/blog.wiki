- 基本用法

新建一个 dot 文件：1.dot

```sh
digraph d {
  A [label="hello"]
  B [label="world"]
  C [label="pezy"]
  A -> { B C }
}
```

然后通过命令生成 png 图片：

```sh
dot -T png -O 1.dot
```

查看 1.dot.png 如下：

![my1st dot](https://cloud.githubusercontent.com/assets/1147451/14942687/26bac434-0ff7-11e6-94f3-2b8813f08b77.png)
