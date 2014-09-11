osg::Quat
-------
这个东西主要用于旋转，但是用法上颇让人费解。首先它的含义是：[四元数](http://zh.wikipedia.org/zh/%E5%9B%9B%E5%85%83%E6%95%B0%E4%B8%8E%E7%A9%BA%E9%97%B4%E6%97%8B%E8%BD%AC)。这个数学含义看起来比较吓人，所以放出链接，但不深究。关键咱们要知道它是如何影响旋转的。

常规写法：
```cpp
///> Quat (value_type angle, const Vec3d &axis)
osg::ref_ptr<osg::Quat> pQuat = new osg::Quat(osg::inDegrees(90.f), osg::Vec3(0, 1, 0));
```

可以看到，它是由**角度** + **向量轴**决定的。

这里有两个点要注意：

1. 向量轴必须为单位长度的向量(vec3).
2. 其含义代表的是: 绕着向量轴，逆时针旋转某个角度。

![rotation](https://db.tt/azZhjX2s)

为osgText::Text设置旋转
------

使用`void setRotation(const osg::Quat &quat)`方法。

这里要注意的是，该方法**永远**是从这样一个状态开始的：文字在X、Y轴决定的平面内，面对Z轴的正方向。

不要以为你之前设置了`setAxisAlignment (AxisAlignment axis)`，就以为从这个平面开始旋转。看源码可以知道，该方法内部使用的也是`setRotation`方法。

----
参考资料

- [OSG中表征旋转的四元组的问题](http://115.29.176.208/forum.php?mod=viewthread&tid=423&page=1&_dsign=c9ed27f4)