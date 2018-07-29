## 基本设施建设

最省心的方式便是使用<https://github.com/amix/vimrc> 了。
为了将来上一些插件方便，建议直接安装 Awesome 模式。

## 代码配色方案

推荐使用<https://github.com/altercation/vim-colors-solarized>，如果正好你也使用 iTerm2 的话，请把你的 iTerm2 也设置成为同样的配色。
下载该插件到 `.vim_runtime/my_plugins` 中，然后在`.vim_runtime/my_configs.vim` 中开启既可，如下：

```sh
syntax enable
set background=dark
colorscheme solarized
```

## 空格替代Tab, 并设置Tab列数

依然是在`.vim_runtime/my_configs.vim` 中设置如下：
```sh
" 已有的 tab 显示为2空格
set tabstop=2
" 输入 tab 时，用2空格宽度
set shiftwidth=2
" 输入 tab 时，用空格替代之
set expandtab
```
