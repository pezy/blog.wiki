##为啥在 paintEvent 里面上来就要写一句 QPainter painter(this); , 其作用是什么?

答: 这调用了`QPainter`的构造方法, 并声明了一个局部的painter对象, 构造方法将会调用`begin()`，并在析构的时候自动调用`end()`.
所以:
```cpp
QPainter painter(this);
painter.drawLine(...);
```
相当于:
```cpp
QPainter painter;
painter.begin(this);
painter.drawLine(...);
painter.end();
```