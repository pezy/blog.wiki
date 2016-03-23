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