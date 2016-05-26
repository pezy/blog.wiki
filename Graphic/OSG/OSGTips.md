## OSG 几个常用的环境变量

使用OSG:
- `OSGINCLUDE` : D:\OSG\include
- `OSGLIB` : D:\OSG\lib

使用OSG Examples:
- `OSG_FILE_PATH` : D:\OSG\Data

调试窗口，方便查看问题:
- `OSG_NOTIFY_LEVEL` : [DEBUG](https://github.com/pezy/blog/wiki/OSGTips#osg-debug-mode)

窗口化，防止死机，方便截图 :sweat: 
- `OSG_WINDOW` : 80 80 800 400

##如何将osg::Group中的某个osg::Geode复制并平移，且渲染不同颜色？

总体思路是在Group里增加一个MatrixTransform，实现平移操作。然后在MatrixTransform中对StateSet属性设置Material，在Material中就可以方便的设置Color了。

代码如下：

-----

```cpp
// make translate
osg::ref_ptr<osg::MatrixTransform> mt = new osg::MatrixTransform;
osg::Matrix m;
m.makeTranslate(osg::Vec3(5.f, 5.f, 5.f));  // x -> 5, y -> 5, z -> 5
mt->setMatrix(m);

// add geode on MatrixTransform
mt->addChild(geode.get());  // geode is the osg::ref_ptr<osg::Geode>.

// set color through Material and StateSet
osg::ref_ptr<osg::StateSet> stateset = mt->getOrCreateStateSet();
osg::ref_ptr<osg::Material> material = new osg::Material;

material->setColorMode(osg::Material::OFF);
material->setAmbient(Material::FRONT_AND_BACK, osg::Vec4(0.0,0.0f,0.0f,1.0f));
material->setDiffuse(Material::FRONT_AND_BACK, osg::Vec4(0.0,0.0f,0.0f,1.0f));
stateset->setAttribute(material,osg::StateAttribute::OVERRIDE|osg::StateAttribute::ON);
mt->setStateSet(stateset);

// add MatrixTransform on Group
group->addChild(mt.get());  // group is the osg::Group. osg::Node is also ok.
```

----

参考资料：

- [osgscribe example](http://trac.openscenegraph.org/projects/osg//browser/OpenSceneGraph/trunk/examples/osgscribe/osgscribe.cpp)
- [this post](http://forum.openscenegraph.org/viewtopic.php?t=9323)

*Thanks them.*

## OSG Debug Mode

对于一些疑难杂症，最好的方式就是查看日志信息。OSG中也有这样的工具。

需要做以下设置：

设置系统环境变量：`OSG_NOTIFY_LEVEL` == `DEBUG`

可能需要重启电脑，再次运行OSG程序时，在CMD窗口中就可以看到日志信息了。

**注意**: 在 OSG 与 Qt 结合的代码中, 使用 DEBUG 的 Mode 可能存在问题: 在程序退出时, 出现**指针越界错误**, 恰恰出现在 `osg::Notify` 类中. 这是由于该全局单例在 3D 窗口关闭时已经析构. 而在整个应用程序退出时, 仍有 context data 的对象需要析构, 析构时会调用早已不存在的 `osg::Notify` 单例. 造成 crash.

-----

参考资料：

- [Tips And Tricks](http://trac.openscenegraph.org/projects/osg/wiki/Support/TipsAndTricks)

*Thanks them.*

## QImage to osg::Image

```cpp
QImage& image = _qimages[i];
unsigned char* data = image.bits();

OSG_INFO<<"assignImage("<<i<<") image = "<<&image<<" size = ("<<image.width()<<","<<image.height()<<") data = "<<(void*)data<<std::endl;

// _image is osg::observer_ptr<osg::Image>
_image->setImage(image.width(), image.height(), 1,
                     4, GL_RGBA, GL_UNSIGNED_BYTE,
                     data, osg::Image::NO_DELETE, 1);
```

参考自：QGraphicsViewAdapter.assignImage of osgQt 源码。

## osg::Image to QImage

```cpp
QImage image(m_image->data(), width, height, pixelFormat == GL_RGB ? 3 : 4, QImage::Format_RGB32);
image = image.mirrored(true, true);
image.save(fileName, "png");
```