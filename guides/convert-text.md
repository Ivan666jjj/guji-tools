# 文本转换工具

繁简转换、竖排转横排、文言断句

## 方法一：在线工具

| 功能 | 推荐工具 | 网址 |
|------|---------|------|
| 繁简转换 | 繁简转换器 | jianfan.vercel.app |
| 文言断句 | 使用 AI 或 `classical-chinese-skills` 的 `/juandu` | — |
| 竖排转横排 | 文本编辑器替换 | 见下方 |

## 方法二：AI 工具

把文本发给 AI，提示：
> - "请把这段繁体中文转换为简体中文"
> - "请给这段文言文加上现代标点符号"
> - "请把这段竖排文字转换为横排格式"

## 方法三：Python 脚本

```python
# 繁简转换（需要安装 opencc）
# pip install opencc-python
import opencc
converter = opencc.OpenCC('t2s.json')
simplified = converter.convert('繁體字')
print(simplified)
```
