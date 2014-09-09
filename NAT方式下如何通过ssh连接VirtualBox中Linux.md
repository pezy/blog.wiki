
在VirtualBox中，`设置` -> `网络` -> `端口转发`:

 协议选择TCP, 主机端口随便设(>1024), 如我设置2222, 子系统端口设置为22.

在VirtualBox中的Linux Terminal里：
```ssh
sudo yum install openssh-server
service sshd start
```

然后在Windows中用Putty连接127.0.0.1的2222端口即可。
或在Mac的Terminal里：
```ssh
ssh -p 2222 user@127.0.0.1
```

-----
参考资料:
- [How to SSH to a VirtualBox guest externally through a host?](http://stackoverflow.com/questions/5906441/how-to-ssh-to-a-virtualbox-guest-externally-through-a-host)