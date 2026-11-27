# 一级标题：红色 #FF5555

普通回复正文，颜色来自终端 foreground，而不是主题文件的全局 foreground。

本文件标注的是配置基色，不是最终像素保证；浅色背景下的对比度调整、终端色深和 DIM 可能改变显示。Windows Terminal 选用 Enxa Dark 时默认正文为 #FFFFFF，选用 Enxa Light 时为 #111111；VS Code 集成终端仍用自己的默认正文色。

## 二级标题：橙色 #FFAA00

### 三级标题：绿色 #00AA00

#### 四级标题：青色 #00AAAA

##### 五级标题：蓝色 #5555FF

###### 六级标题：亮紫红色 #FF55FF

**Markdown 粗体正文：绿色 #00AA00**，*Markdown 斜体正文：蓝色 #5555FF*，~~删除线：沿用上下文颜色~~。

行内代码：`codex.cmd -c 'tui.theme="enxa"'`。

行内代码应使用亮绿色 #55FF55。Codex 0.171.0 只读取该规则的颜色；主题不能强制给它加下划线、粗体或删除线。链接的下划线以及正文的粗体/斜体/删除线仍由 Markdown 渲染决定。

[Markdown 链接：青色 #00AAAA](https://developers.openai.com/codex)

> 引用段落：亮紫红色 #FF55FF。
> 第二行也应属于引用。

1. 有序列表标记：青色 #00AAAA；列表正文仍是普通正文。
2. 第二项。

- 无序列表标记：青色 #00AAAA；列表正文仍是普通正文。
- 第二项。

## Python 代码

代码注释基色为 #FFFF55；代码默认前景为 #00FF00，字符串基色为 #FFAA00。具体 token 还可能匹配更细规则，代码块颜色与普通正文、行内代码是不同入口。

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
  "name": "Enxa Theme",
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

Diff additions 的前景／背景为 #AAFFAA／#005500，Diff deletions 为 #FFAAAA／#550000。这个 diff 代码块可测试 Diff 语法高亮，但不能替代 Codex 实际文件变更视图的底色测试。

## 表格

表头基色应为 #55FFFF 并加粗，与状态栏模型类别联动；普通代码类型颜色不变。

| 项目 | 说明 |
| --- | --- |
| 标题颜色 | 来自主题 Markdown scopes |
| 普通正文与背景 | 来自终端配色 |
| 界面强调色（此表不直接演示） | 来自 codex.accent，基色 #FB7299 |

Codex 界面强调色 #FB7299 只由读取该入口的真实控件使用，不能用普通 Markdown 粗体或本表模拟。状态栏模式／权限的基色为 #FFFF55，模型与表头为 #55FFFF；状态栏需看实际底部 UI，不是这四张 Markdown 表格。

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

依次期望的源规则基色为：Level 0 `#C792EA`、Level 1 `#FFCB6B`、Level 2 `#F78C6C`、Level 3 `#FF5370`、Level 4 `#C17E70`、Level 5 `#82AAFF`、Level 6 `#F07178`、Level 7 `#C792EA`、Level 8 `#C3E88D`。若未呈现分层，应先检查 Codex 的 JSON 语法 scope 是否符合这些祖先链，而不是假定 XML 丢失了规则。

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

## 表格专项测试

这些表格用于观察实际 AI 回复渲染，不要只看 VS Code 的 Markdown 预览。表头基色是 #55FFFF 并加粗；组合样式与换行优先级以当前 Codex 渲染器表现为准。

### 表格一：单元格中的不同 Markdown 内容

| 测试项 | 示例内容 | 观察重点 |
| --- | --- | --- |
| 普通正文 | 中文 English 123 | 沿用终端默认正文色 |
| 粗体 | **粗体文字** | 基色 #00AA00，显示粗体 |
| 斜体 | *斜体文字* | 基色 #5555FF，显示斜体 |
| 行内代码 | `sample_name = 42` | 基色 #55FF55，不强制下划线 |
| 显式链接 | [OpenAI Codex](https://developers.openai.com/codex) | 基色 #00AAAA，链接下划线与目标 |
| 删除线 | ~~已删除内容~~ | 显示删除线，沿用上下文颜色 |
| 转义竖线 | `left\|right` | 检查单元格边界，不应意外增加列 |
| 空单元格 |  | 列数与对齐保持完整 |
| 宽字符 | 中文、全角ＡＢＣ、🙂 | 列宽与字符截断是否正常 |

### 表格二：左右对齐与数字

| 左对齐文本 | 居中标记 | 右对齐数字 |
| :--- | :---: | ---: |
| 短文本 | A | 1 |
| 中文与 English | B | 12.50 |
| 全角ＡＢＣ | C | 123456 |
| 混合宽字符🙂 | D | 0.125 |

宽度较小时，Codex 可能改变表格布局或使用逐条记录显示。这不是主题颜色配置失效。

### 表格三：长内容与窄终端压力测试

| 名称 | 长内容 | 标记 |
| --- | --- | --- |
| 长中文 | 这段中文故意写得较长，用于观察窄终端里单元格怎样换行、表格是否保持可读、边界是否被截断。 | **长文本** |
| 长英文 | This sentence intentionally contains several words to exercise wrapping inside a narrow terminal table cell without relying on a browser layout. | *English* |
| 长标识符 | `very_long_identifier_for_terminal_table_width_and_wrapping_validation_0123456789` | `code` |
| 链接 | [带有较长可见文字的官方 Codex 文档链接](https://developers.openai.com/codex) | link |

## 格式组合与转义测试

普通正文 → **粗体** → *斜体* → `行内代码` → [链接](https://example.com) → ~~删除线~~ → 普通正文。

**外层粗体，内部包含 *斜体* 和 `行内代码`。**

*外层斜体，内部包含 **粗体** 和 `行内代码`。*

***粗体与斜体组合***。组合颜色由 Markdown 嵌套顺序和渲染器决定，不新增独立组合颜色。

双反引号包裹的内容：``literal ` backtick``。这里仍是行内代码，不是另一种主题颜色项。

以下应作为普通字符显示，而不是被当成强调标记：\*星号\*、\_下划线\_、\`反引号\`。

行内代码里的符号不应再触发正文格式：`a * b + _name_ + **literal**`。

## 多层引用测试

> 第一层普通引用，基色 #FF55FF。
>
> 第二段引用，检查空行与缩进是否保留。
>
> **引用中的粗体**、*引用中的斜体*、`引用中的代码`、[引用中的链接](https://example.com)。
>
> > 第二层引用，观察缩进和引用标记。
> >
> > - 引用中的无序列表第一项。
> > - 引用中的无序列表第二项。

## 嵌套列表与任务列表测试

1. 一级有序列表，数字标记基色 #00AAAA。
   1. 二级有序列表。
   2. 二级有序列表中的 **粗体** 与 `行内代码`。
2. 第二个一级项目。
   - 有序列表中嵌套无序列表。
   - 嵌套无序列表中的 *斜体* 与 [链接](https://example.com)。

- 一级无序列表，标记基色 #00AAAA。
  - 二级无序列表。
    - 三级无序列表，检查缩进是否仍能区分层级。
- 另一项，后面跟随一段较长说明，用来观察列表换行后正文是否仍与该项目的内容对齐，而不是跑到标记所在的最左侧。

- [ ] 未完成任务。
- [x] 已完成任务。

任务复选框的具体显示方式由客户端决定，本测试不为它新增颜色规则。

## 长段落与换行测试

这是一段用于观察普通正文自动换行的长文本。它混合了中文、English words、数字 0123456789、全角标点（逗号，句号。括号），以及宽字符🙂。请在不同终端宽度下重新输出这一段，观察文字是否被截断、是否正确换行，并确认它没有因为附近的代码或强调样式而意外改变整段正文颜色。

这里是软换行的第一行，
这里是软换行的第二行，渲染时可能与上一行合并为同一段落。

这里是明确硬换行的第一行\
这里是明确硬换行的第二行。

水平分隔线如下，颜色与形态沿用 Codex 自己的渲染方式：

---

分隔线之后的普通正文。

## 链接形态测试

显式链接：[官方文档](https://developers.openai.com/codex)。

裸 URL：https://example.com/docs。自动识别的形态由客户端决定，不把它误认为另一个已配置的独立颜色项。

引用式链接：[引用式文档链接][codex-docs]。

相同文字的普通正文、[链接](https://example.com)和 `行内代码` 应按各自规则显示，不要混为一项。

## PowerShell 与 Rust 代码测试

这些内容只用于语法高亮观察，不要求运行。

```powershell
param([string]$Name = "Enxa")

# 注释应使用 xaidozy 的亮黄色
function Get-Greeting {
    param([string]$User, [int]$Count = 3)
    if ($Count -gt 0) {
        Write-Output "Hello, $User!"
    }
}

$options = @{ Name = $Name; Count = 3; Enabled = $true }
Get-Greeting -User $options.Name -Count $options.Count
```

```rust
// 注释、类型、函数、关键字、字符串与数字使用原 xaidozy 代码规则
struct Greeter {
    name: String,
}

impl Greeter {
    fn greet(&self, count: usize) -> String {
        if count > 0 {
            format!("Hello, {}!", self.name)
        } else {
            String::new()
        }
    }
}
```

## 同一内容的格式隔离测试

普通文字中的 name。

行内代码中的 `name`。

粗体中的 **name**，斜体中的 *name*，链接中的 [name](https://example.com)。

```text
这段在 text 代码块中：**不会变成正文粗体**，*不会变成正文斜体*。
反引号 `name` 和表格符号 | --- | 是代码内容，不应展开成外层 Markdown。
```

[codex-docs]: https://developers.openai.com/codex
