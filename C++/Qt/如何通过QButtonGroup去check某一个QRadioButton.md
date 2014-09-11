You should do like that:

```cpp
  // 为button在group里面编上号。
  buttonGroup->setId(button1,1);
  // 然后就可以通过id找到button了
  buttonGroup->button(1)->setChecked(true);
  // 也可以找到当前被check的那个按钮的id
  buttonGroup->checkedId();
```

more:

- [QButtonGroup](http://qt-project.org/doc/qt-4.8/qbuttongroup.html)