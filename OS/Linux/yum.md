##"Cannot retrieve metalink for repository: fedora/20/x86_64"

这是由于网络问题，我遇到这个问题的时候主要是因为代理设置有误，仅仅给当前用户设置代理是不够的，要为yum设置全局代理。

具体方法请进一步查看[[Linux下代理设置方法]]中为yum设置代理一节。

##"Transaction check error:" in installing vim?

这是因为fedora自带的vim-minimal的版本与vim的版本不匹配的缘故。先卸载掉vim-minimal，然后再安装vim即可。
```shell
su - root
yum remove vim-minimal
yum install vim
```
可是这样有一个麻烦之处，卸载vim-minimal的时候，会顺便将sudo给卸载掉。很尴尬。不如直接更新vim-minimal：
```shell
su - root
yum update vim-minimal
yum install vim
```
参考：[Transaction check error in installing vim?](http://unix.stackexchange.com/questions/119310/transaction-check-error-in-installing-vim)

## 查询依赖包

```shell
rpm -ql package-name
```
