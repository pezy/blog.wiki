日期格式处理
-----

["18-JUL-2002,11:11:39"这样的日期时间格式你会转么？](https://gist.github.com/pezy/9823910)

数学方法
-----

四舍五入: [round](http://www.cplusplus.com/reference/cmath/round/)
向下取整: [floor](http://www.cplusplus.com/reference/cmath/floor/)
向上取整: [ceil](http://www.cplusplus.com/reference/cmath/ceil/)
取绝对值: [fabs](http://www.cplusplus.com/reference/cmath/fabs/)

特殊的宏
-----

- FLT_EPSILON : The smallest x(float)  for which **1.0+x != 1.0.**
- DBL_EPSILON : The smallest x(double) for which **1.0+x != 1.0.**

清除字符串中的空字符
-----

```c
char* deblank(char* input)                                         
{
    char *output=input;
    int j = 0;
    for (int i = 0; i<strlen(input); i++,j++)          
    {
        if (input[i]!=' ')                           
            output[j]=input[i];                     
        els
            j--;                                     
    }
    output[j]=0;
    return output;
}
```
