## sudo - "user is not in the sudoers file"?

解决方案：
```shell
su -
visudo
```

参考这句话：
```shell
## Allow root to run any commands anywhere
root    ALL = (ALL)    ALL
```
在下面加上你的用户名，如：
```shell
pezy    ALL = (ALL)    ALL
```

参考：[Sofia is not in the sudoers file](https://ask.fedoraproject.org/en/question/9769/sofia-is-not-in-the-sudoers-file/)