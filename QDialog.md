## `QDialog` 的关闭事件

我们知道对于 `QMainWindow` 来说, 很自然的重载 `closeEvent` 即可, 但对于 `QDialog` 来说, 重载这个却并无法捕捉, "x" 的点击, close 按钮的点击事件.

对于 `QDialog`, 需要重载 `reject`. 虽然有点怪怪的, 但无论是右上角的 "x", 还是 close 按钮事件, 都会在这个 `reject` 槽函数中被捕捉.