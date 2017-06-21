## 基本知识

- 使sh脚本生效: source .(完全不懂shell的人居然不知道为何sh没生效啊！)

## 常用命令

- 递归查找文件名并改名: `find . -iname "*dbg*" -exec rename _dbg.txt .txt '{}' \;`
