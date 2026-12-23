# 文献版本对读（校勘辅助）

并排对比两个文本，高亮差异——古籍校勘/版本比对利器。

## 方法一：使用在线工具

推荐网站：
- **Diffchecker** (diffchecker.com) — 粘贴两个文本，自动对比
- **TextCompare** (textcompare.org) — 支持中文
- **句子迷** — 古籍版本对读

## 方法二：使用命令行

```bash
# 使用系统 diff 命令（macOS / Linux）
diff 版本A.txt 版本B.txt

# 更易读的逐词对比
git diff --no-index --word-diff 版本A.txt 版本B.txt

# 使用 git diff（需要安装 git）
git diff --no-index 版本A.txt 版本B.txt
```

## 方法三：使用 AI 工具

把两个版本的文本发给 AI，提示：
> 请对比以下两个古籍版本的差异，逐句标出不同之处。

## 方法四（Windows）：使用工具软件

- WinMerge (winmerge.org) — 免费开源，图形界面对比
- Notepad++ 的 Compare 插件
