# 配色参考

本文列出 Enxa Theme 的当前配色、规则联动和支持范围。配置文件分别为 `themes/enxa.tmTheme`、`terminal/enxa-dark.json` 和 `terminal/enxa-light.json`。表中的颜色为配置基色，最终显示可能受终端色深、对比度和样式处理影响。

## 1. 文件与名称

| 项目 | 文件／配置 | 名称 |
| --- | --- | --- |
| Codex 主题 | `themes/enxa.tmTheme`；`tui.theme="enxa"` | Enxa Theme |
| Windows Terminal 深色方案 | `terminal/enxa-dark.json` | Enxa Dark |
| Windows Terminal 浅色方案 | `terminal/enxa-light.json` | Enxa Light |

Codex 配置值以主题文件名 enxa 为标识，内部显示名称为 Enxa Theme。两份终端 JSON 是独立配色对象，不由 Codex 主题引用。

## 2. Markdown、界面与 Diff 配色

### 2.1 Markdown

| 项目 | 主题规则名称 | 基色 |
| --- | --- | --- |
| 一级标题 | `H1` | `#FF5555` |
| 二级标题 | `H2` | `#FFAA00` |
| 三级标题 | `H3` | `#00AA00` |
| 四级标题 | `H4` | `#00AAAA` |
| 五级标题 | `H5` | `#5555FF` |
| 六级标题 | `H6` | `#FF55FF` |
| 粗体正文 | `Bold reply text` | `#FF5555` |
| 斜体正文 | `Italic reply text` | `#5555FF` |
| 行内代码 | `Inline code` | `#55FF55` |
| 链接文字 | `Links` | `#00AAAA` |
| 引用段落 | `Block quotes` | `#FF55FF` |
| 有序列表标记 | `Ordered list markers` | `#00AAAA` |
| 无序列表标记 | `Unordered list markers` | `#00AAAA` |

- 六级标题各有独立配色规则。
- 粗体正文与 Codex 界面强调色是两项；粗体、斜体等外观由 Markdown 语法和渲染器决定。
- 行内代码两个兼容查找名共用 `#55FF55`，不是行内代码与代码块共用一个前景色。
- 正常 Markdown 链接使用 Links 规则，没有单独的链接描述／锚点配色入口。
- 有序／无序列表配色只影响标记，不改变列表正文。
- Heading fallback 保留 `#00000001` 终端默认色标记。普通 AI 正文由终端默认前景色决定，没有独立的主题取色规则。

### 2.2 界面强调色

| 项目 | 主题规则名称 | 基色 |
| --- | --- | --- |
| Codex 界面强调色 | Codex UI accent | `#FB7299` |

scope 为 `codex.accent`，仅影响调用该入口的界面控件。普通 Markdown 无法指定此界面样式，因此预览文档不能直接演示这一项。

### 2.3 Diff 与默认设置

| 项目 | 主题规则名称 | 前景色 | 背景色 |
| --- | --- | --- | --- |
| 新增 + | `Diff additions` | `#AAFFAA` | `#005500` |
| 删除 - | `Diff deletions` | `#FFAAAA` | `#550000` |

实际文件 Diff 主要使用这些背景，前景可能继续采用语法高亮；代码块 Diff 不替代实际变更视图。

| 默认设置 | 当前值 | 含义 |
| --- | --- | --- |
| 主题默认 `foreground` | `#00FF00` | xaidozy 的代码默认色；不是普通 AI 正文色 |
| 主题默认 `background` | `#111111` | 渲染背景基准；不是整个终端窗口的背景 |

## 3. 状态栏配色与联动

| 类别 | 包含内容 | 主题规则名称 | 基色 |
| --- | --- | --- | --- |
| 模型类别、表格表头 | 模型、推理强度、提供方；Markdown 表头 | `Status model and table header` | `#55FFFF` |
| 路径类别 | 当前目录、项目根目录 | `Status path` | `#FF55FF` |
| 分支类别 | Git 分支、PR 编号、分支变更 | `Status branch` | `#FF5555` |
| 运行状态 | `run-state` | `Status state` | `#FFAA00` |
| 用量类别 | 上下文、Token、积分、预计费用 | `Status usage` | `#55FF55` |
| 限额类别 | 五小时／每周限额 | `Status limit` | `#FFFF55` |
| 信息类别 | 版本、主机名、会话 ID、profile | `Status metadata` | `#55FF55` |
| 模式／权限类别 | `permissions`、`approval-mode`、Fast、`raw-output`、Daybreak | `Status mode` | `#FFFF55` |
| 企业工作区通知标题 | `workspace-headline`；线程名称／标题无 ID 时的回退 | `Status thread theme` | `#00AAAA` |
| 任务进度 | 可用时显示；沿用 Diff 新增前景 | `Diff additions` | `#AAFFAA` |

### 3.1 模型与表头联动

- 两者使用同一组类型 scope 查找，因此不能通过当前主题分别着色，基色均为 `#55FFFF`。
- UI 规则为 `entity.name.type - source - text`，排除标准代码上下文，保留原代码类型颜色。
- 表头加粗由 Markdown 渲染器决定；状态栏还会柔化、调整对比度，基色不保证等于最终像素。

### 3.2 独立类别

- 路径、分支、运行状态、用量、限额、信息、模式类别各有自己的主题规则；均排除 `source`／`text` 代码上下文。
- 状态栏覆盖规则按需要放在代码规则之后，以赢得相同精度的非代码取色，不改原代码字符串、函数、关键字、数字和注释。
- 模式／权限类别与限额类别的基色均为 `#FFFF55`，规则相互独立。
- 任务进度前景取自 Diff additions，基色为 `#AAFFAA`。

### 3.3 企业工作区通知与线程名称

- `workspace-headline` 是 Enterprise 工作区通知标题，不是当前目录或项目名称；无通知数据时不显示。
- 它使用 Status thread theme 的 `#00AAAA`；H1–H6 仍有更具体的独立颜色。
- 正常有线程 ID 的 `thread-name`／`thread-title` 使用 ID 生成色，不使用此青色；没有 ID 时才回退到主题色。
- 线程 ID 生成色和无数据时的隐藏行为不提供独立主题覆盖入口。

## 4. 终端方案

### 4.1 背景、正文、光标和选区

| 字段 | Enxa Dark | Enxa Light |
| --- | --- | --- |
| `background` | `#111111` | `#FFFFFF` |
| `foreground` | `#FFFFFF` | `#111111` |
| `cursorColor` | `#FF5555` | `#FF5555` |
| `selectionBackground` | `#4C4E51` | `#4C4E51` |

深色与浅色方案分别采用上表的背景和默认文字，光标及选区颜色相同。

### 4.2 ANSI 色板

| ANSI 色槽 | Enxa Dark | Enxa Light |
| --- | --- | --- |
| `black` | `#333333` | `#333333` |
| `red` | `#D10F1B` | `#D10F1B` |
| `green` | `#54C600` | `#54C600` |
| `yellow` | `#FBCC30` | `#FBCC30` |
| `blue` | `#3A6FF4` | `#3A6FF4` |
| `purple` | `#8C6BC8` | `#8C6BC8` |
| `cyan` | `#56ADBC` | `#56ADBC` |
| `white` | `#E3E3DD` | `#E3E3DD` |
| `brightBlack` | `#666666` | `#666666` |
| `brightRed` | `#F92672` | `#F92672` |
| `brightGreen` | `#A6E22E` | `#A6E22E` |
| `brightYellow` | `#E2E22E` | `#E2E22E` |
| `brightBlue` | `#819AFF` | `#819AFF` |
| `brightPurple` | `#AE81FF` | `#AE81FF` |
| `brightCyan` | `#66D9EF` | `#66D9EF` |
| `brightWhite` | `#F8F8F2` | `#F8F8F2` |

深色与浅色方案使用相同的 16 个 ANSI 色槽。ANSI black 是色槽，不是窗口背景；亮 ANSI 色在浅色背景上可能偏淡。

Windows Terminal 必须在 schemes 中加入对象并在 profile 中选用名称才应用；两个 Bash 脚本不安装终端方案。VS Code 集成终端不读取这些 JSON。PowerShell／CMD 是 shell，最终默认色与 `DIM` 的显示取决于宿主终端。

## 5. 代码高亮规则范围

代码高亮来自 xaidozy theme 0.0.11，包含 36 组规则和 85 个选择器条目。规则名称、顺序、选择器、标准化前景色和可保留字体样式与源主题对应；代码默认前景为 `#00FF00`。

普通字符串的基色为 `#FFAA00`，对应 `Xaidozy: String, Symbols, Inherited Class, Markup Heading` 规则。该规则也覆盖符号常量、部分键名和继承类名；正则表达式、字符串占位符和链接字符串仍使用各自更具体的规则。

- 短 HEX 展开为大写六位 RGB；JSON 键使用 Level 0–8 共九级祖先 scope 规则。
- Markdown、Diff、Git gutter 和 URL 通配选择器不属于代码规则；正常 AI 正文和界面配色由独立规则或终端设置控制。
- Codex 0.171.0 的代码高亮保留粗体，不采用主题斜体、下划线或删除线。
- Codex 不运行 VS Code 的语言服务器语义高亮。语法 scope、对比度、DIM 和终端色深可能使实际显示不同。

完整代码颜色表见 [README.md 第 4 节](README.md)。

## 6. 支持范围

| 内容 | 当前处理 |
| --- | --- |
| 反引号、围栏标点、围栏语言标记 | 属于 Markdown 解析／代码语法，不新增正常回复 UI 颜色项 |
| 粗体与斜体组合 | 组合现有样式，颜色优先级由嵌套和渲染器决定 |
| 行内代码下划线、粗体、删除线 | 当前 Markdown 入口只读前景，不能通过 `fontStyle` 强制添加 |
| 链接描述、链接锚点 | 不把源主题名称冒充独立正常回复入口 |
| Markdown 分隔线、任务复选框 | 沿用客户端排版，不编造配色 key |
| 工具输出／Ctrl+T 细节 | 部分内容固定追加 `DIM`；不虚构独立弱化强度配置 |
| 线程 ID 生成色 | 正常 `thread-name`／`thread-title` 的内部取色，不冒充主题可控项 |
| Diff Changed | 当前只单独配置新增／删除，不凭名称新增 Changed 配色 |

本主题仅使用现有配置入口，客户端的固定渲染行为不由主题覆盖。实现链接和安装／测试方式见 [README.md](README.md)。
