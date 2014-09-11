###设置当前值

```cpp
QString textToFind = "abc";
int index = ui->comboBox->findText(textToFind);
if (index != -1)
  ui->comboBox->setCurrentIndex(index);
```

[findText](http://qt-project.org/doc/qt-4.8/qcombobox.html#findText)函数如果找不到的话，会返回-1.