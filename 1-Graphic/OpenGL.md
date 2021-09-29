# OpenGL

## 理解Primitive Mode

![image](https://user-images.githubusercontent.com/1147451/27368408-ed21006e-5684-11e7-9a18-2fbf6264d5a3.png)

## GLEW vs GLAD

GLAD 实际上是一个 web 服务，就是用 <https://glad.dav1d.de> 生成一套明确的 OpenGL 版本以及扩展头文件，甚至明确 KHR 的跨平台头，更适合固定化的 OpenGL 使用场景

GLEW 是比较早的一个跨平台扩展框架，封装了各个平台下的 opengl 头文件及实现，更像是一个动态化的统一方案

GL3W 专注于 OpenGL 3 和 4，主要是针对这两个版本的跨平台统一

## 远程桌面无法打开 OpenGL 应用的问题

可能是 libGL 没有找到，需要将 mesa 的 libGL.so 导出到 LD_PRELOAD:

```sh
export LD_PRELOAD=/usr/lib/x86_64-linux-gnu/mesa/libGL.so
```

更多详情请见 <https://www.scm.com/doc/Installation/Remote_GUI.html>
