###参考资料

-----

- [Git参考手册 - 提供最重要的命令索引](http://gitref.org/zh/index.html)

###How to set proxy in windows git?

-----

use `git config -l` can show all the configuration of your git.

- set
```sh
    git config --global http.proxy http://10.22.98.21:8080
```
- remove
```sh
    git config --global (or --system or --local) --unset http.proxy
```
- remove all
```sh
    git config --global (or --system or --local) --unset-all http.proxy
```
