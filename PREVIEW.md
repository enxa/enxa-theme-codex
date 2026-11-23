# 一级标题：浅蓝色

普通回复正文，颜色来自终端 foreground，而不是主题文件的全局 foreground。

## 二级标题：青绿色

### 三级标题：浅紫色

#### 四级标题：浅金色

##### 五级标题：浅粉色

###### 六级标题：灰蓝色

**粗体强调：浅金色**，*斜体强调：浅紫色*，~~删除线：沿用上下文颜色~~。

行内代码：`codex.cmd -c 'tui.theme="enxa"'`。

[Markdown 链接：浅蓝色](https://developers.openai.com/codex)

> 引用段落：浅绿色。
> 第二行也应属于引用。

1. 有序列表标记：青绿色；列表正文仍是普通正文。
2. 第二项。

- 无序列表标记：浅紫色；列表正文仍是普通正文。
- 第二项。

## Python 代码

```python
# 注释应是灰蓝色
class Greeter:
    def greet(self, name: str, count: int = 3) -> str:
        message = f"Hello, {name}!"
        if count > 0:
            print(message)
        return message
```

## JavaScript 代码

```javascript
// 注释应是灰蓝色
async function greet(name, count = 3) {
  const message = `Hello, ${name}!`;
  if (count > 0) console.log(message);
  return { message, enabled: true, count };
}
```

## JSON 代码

```json
{
  "name": "Enxa Dark",
  "count": 3,
  "enabled": true,
  "optional": null
}
```

## Diff 代码块

```diff
-const theme = "old";
+const theme = "enxa";
```

注意：这个 diff 代码块可测试 diff 语法高亮，但不能替代 Codex 实际文件变更视图的底色测试。

## 表格

| 项目 | 说明 |
| --- | --- |
| 标题颜色 | 来自主题 Markdown scopes |
| 普通正文与背景 | 来自终端配色 |
| 部分 UI 强调色 | 来自 codex.accent |
