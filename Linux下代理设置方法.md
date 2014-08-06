##Linux下代理设置方法

(这里以fedora为例)

###为单个用户设置代理：
```shell
vi ~/.bash_profile
```
然后加入以下语句
```shell
# proxy settings
http_proxy="http://mycache.mydomain.com:3128"
export http_proxy
```

###为yum设置代理
```shell
vi /etc/yum.conf
```

然后加入以下语句
```shell
# proxy settings - proxy server:port number
proxy=http://mycache.mydomain.com:3128
# proxy username and password (optional)
proxy_username=yum-user
proxy_password=qwerty
```

###CentOS设置代理及IP的方法
请参考这里：[How To Configure Static IP On CentOS 6](https://gist.github.com/fernandoaleman/2172388)