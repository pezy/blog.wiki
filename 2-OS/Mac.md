## 修改终端中计算机名称

    sudo scutil --set HostName [你想要的新hostname]

## 清除右键菜单中“打开方式”列表里的重复项：

```shell
/System/Library/Frameworks/CoreServices.framework/Versions/A/Frameworks/LaunchServices.framework/Versions/A/Support/lsregister -kill -r -domain local -domain system -domain user 
```
