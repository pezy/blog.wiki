1. 安装 XCode (并注意安装**Command Line Tools**), 自备 Clang 稳定版本.
2. 通过 homebrew 安装 gcc 4.9 (4.8同理)

        brew tap homebrew/versions
        brew install gcc49
3. 由于 Mac 下默认的 g++ 命令实际调用的是 clang++, 所以需要在 `~/.bash_profile` 里面更正别名:
        
        alias g++=g++-4.9
4. Qt 的安装请参考 [这个问题](https://github.com/pezy/QtLab/issues/3)