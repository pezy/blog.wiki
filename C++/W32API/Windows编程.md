###Windows编程笔记
###fopen在VS中被认为不安全，应该使用什么函数代替?
最好使用[_fsopen](http://msdn.microsoft.com/zh-cn/library/8f30b0db.aspx)来替代，通过设置第三个参数shflag，可以在操作文件的同时共享文件。如果使用fopen_s，则为独享文件，可能会造成很多后患。注意区分即可。