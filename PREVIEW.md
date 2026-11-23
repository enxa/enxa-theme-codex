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
# 注释应是亮黄色（xaidozy）
class Greeter:
    def greet(self, name: str, count: int = 3) -> str:
        message = f"Hello, {name}!"
        if count > 0:
            print(message)
        return message
```

## JavaScript 代码

```javascript
// 注释应是亮黄色（xaidozy）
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

## xaidozy 精细规则测试

以下测试用于比较源主题的规则粒度，不保证每种 scope 都被 Codex 当前语言语法命中。

### 参数、正则、转义、函数调用

```javascript
class Greeter {
  constructor(name) {
    this.name = name;
  }
  greet(count = 3) {
    const pattern = /[A-Z]+\d?/gi;
    const message = "line one\nline two\t";
    return pattern.test(this.name) ? message : "";
  }
}
const greeter = new Greeter("Enxa");
greeter.greet(3);
```

### HTML 标签、属性、CSS 选择器与属性名

```html
<section id="preview" class="card" data-theme="xaidozy">
  <a href="https://example.com">Theme preview</a>
</section>
```

```css
.card {
  color: #55ffff;
  background-color: #111111;
  padding: 12px;
}
#preview:hover {
  border-color: #ffff55;
}
```

### JSON 键 Level 0–8（九级）

依次期望的源规则颜色为：紫、金、橙、粉红、棕、蓝、浅红、紫、浅绿。若未呈现分层，应先检查 Codex 的 JSON 语法 scope 是否符合这些祖先链，而不是假定 XML 丢失了规则。

```json
{
  "level0": {
    "level1": {
      "level2": {
        "level3": {
          "level4": {
            "level5": {
              "level6": {
                "level7": {
                  "level8": "value"
                }
              }
            }
          }
        }
      }
    }
  }
}
```
