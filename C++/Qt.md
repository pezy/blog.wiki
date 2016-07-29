##读写文件时，如何定义字符编码？如UTF-8

    in.setCodec("UTF-8");

##[Mac OS]Could not resolve SDK path for 'macosx10.8'

本机是10.9, 但目前最新的 Qt 5.3.2安装包默认的是10.8
1. 修改 Qt5.3.2/5.3/clang_64/mkspecs/macx-clang/qmake.conf
将10.6改为10.9
```sh
QMAKE_MACOSX_DEPLOYMENT_TARGET = 10.9
```
2. 修改 Qt5.3.2/5.3/clang_64/clang_64/mkspecs/qdevice.pri (关键是这步)
将10.8改为10.9
```sh
!host_build:QMAKE_MAC_SDK = macosx10.9
```

-----
参考资料: 
- [Qt5 on OSX 10.6](http://stackoverflow.com/a/25903719/1155235)
- [Qt5 Target conditionals not found](http://stackoverflow.com/a/25962088/1155235)

##[Mac OS]dyld: library not loaded…image not found

解决方案：在 Qt Creator 里面设置环境变量 `DYLD_LIBRARY_PATH`，把 dylib 所在路径设置上。

----
参考资料：
- [qt mac osx 10.8 dyld: library not loaded…image not found](http://stackoverflow.com/questions/13611740/qt-mac-osx-10-8-dyld-library-not-loaded-image-not-found/13615557#13615557)

## Getter and Setter Macro

```cpp
#define KE_PROPERTY_MEMBER(type, name) \
	private: type m_##name; \
	public: Q_PROPERTY(type name MEMBER m_##name) \
	const type& Get##name() const { return m_##name; } \
	void Set##name(const type& v) { setProperty(#name, QVariant::fromValue<type>(v)); }
```

## How to define the processing order of the sub-project?

```sh
CONFIG += ordered
```

## 如何保证弹出的对话框永远保持一个?(单例状态)

在父类窗口中记录该对话框对象的指针, 为了回收方便, 可直接定义为 `QPointer<QDialog>`.
然后在弹出对话框的地方, 对该指针进行判断, 不存在, 则 `new` 一个出来, 如存在, 则 `show()`.

```cpp
// .h
QPointer<QDialog> m_dialog;

// .cpp
if (m_dialog.isNull()) {
    m_dialog = new QDialog;
}

m_dialog.show();
```

## Qt: can't find -IGL
- centos:
```sh
yum install mesa-libGL-devel
```
- ubuntu
```sh
sudo apt-get install libgl1-mesa-dev
```

## Linux上编译 Qt 动态链接库, 如何用后缀`d`标识 debug 版本?

在 `.pro` 文件中做如下编辑:
```
CONFIG += debug_and_release

CONFIG(debug, debug|release) {
    TARGET = $$join(TARGET,,,d)
}
```

注: `join(variable_name, glue, before, after)`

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

## `QDialog` 的关闭事件

我们知道对于 `QMainWindow` 来说, 很自然的重载 `closeEvent` 即可, 但对于 `QDialog` 来说, 重载这个却并无法捕捉, "x" 的点击, close 按钮的点击事件.

对于 `QDialog`, 需要重载 `reject`. 虽然有点怪怪的, 但无论是右上角的 "x", 还是 close 按钮事件, 都会在这个 `reject` 槽函数中被捕捉.

## 如何通过QButtonGroup去check某一个QRadioButton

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
