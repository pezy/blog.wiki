## Warning: Could not find plugin to read objects from file ...\fonts\arial.ttf

如果出现以上警告，可以打开[调试模式](OSGTips#osg-debug-mode)，查看详尽的原因。 一般都会告知你找不到某dll，如上述错误，会提示找不到`osgdb_freetype.dll`。这是第三方插件中的内容，负责字体的加载。同样类似的还包括图片加载的dll，如`osgdb_pngd.dll`等。那么问题出在哪里呢？

是编译OSG时遗漏了对3rdParty的配置。重新打开当时编译OSG的CMark，务必勾选上**Advanced**. 如下图所示：

![CMark](https://db.tt/ImNWNOGZ)

然后找到`FREETYPE_`开头的配置，也要填写正确，需要注意的是，引入目录要**选择ft2build.h所在的目录**。如下图所示：

![FreeType](https://db.tt/GvV0SCx8)

这样就基本解决了上述警告、以及字体无法加载的问题。

若为PNG等图片加载的dll缺失，则又要注意另一点。即要先配置zlib。如下图所示：

![ZLIB](https://db.tt/h67GKBba)

如果不配置这个，CMake是不会出现`PNG_`开头的一系列配置的。待配置完成、CMake刷新后，可找到`PNG_`开头的配置，填写即可。如下图所示：

![PNG](https://db.tt/u1ZMyxgq)

OK,上述过程皆完成后，可再次点击Configure，并点击Generate。重新打开相应的项目，再次编译即可。

------

参考资料：

- [Building from CMAKE on Windows - missing PNG_PNG_INCLUDE_DIR](http://forum.openscenegraph.org/viewtopic.php?t=1850)
- [Compiling with Visual Studio](http://www.openscenegraph.org/index.php/documentation/platform-specifics/windows/37-visual-studio)

*Thanks them.*

##error LNK2001: unresolved external symbol "public: bool __cdecl osg::Object::getUserValue<int>

这个居然仅仅是缺了一个头文件:

```cpp
#include <osg/ValueObject> 
```

很不解, 这明显是一个链接错误. 缺少头文件不是应该在编译期检查出来么...

参考自: [Unresolved External on set/getUserValue](http://forum.openscenegraph.org/viewtopic.php?t=14760&view=next)

