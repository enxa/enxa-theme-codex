# Enxa Theme：Codex CLI 自定义主题

本项目按 Codex CLI **0.171.0** 的实现维护。代码高亮来自已安装的 **xaidozy theme 0.0.11**；Markdown、部分界面和状态栏使用独立的配色规则。Windows Terminal 的深色／浅色方案独立配置。

本文颜色表以项目中的配置文件为准，表示**基色**，不保证最终屏幕像素完全相同。其他 Codex 版本需要重新核对支持范围。

## 1. 项目目录

```text
enxa-theme-codex/
├── README.md                     # 使用方法、当前配色和能力边界
├── PALETTE.md                    # 当前配色、规则联动和支持范围
├── PREVIEW.md                    # 实际 AI 回复的视觉测试内容
├── .gitattributes                # 保证 Bash 脚本使用 LF 换行
├── themes/
│   └── enxa.tmTheme              # Codex 代码、Markdown 和部分 UI 配色
├── terminal/
│   ├── enxa-dark.json            # Windows Terminal：Enxa Dark
│   └── enxa-light.json           # Windows Terminal：Enxa Light
├── scripts/
│   ├── install.sh                # 只安装／更新 Codex 主题
│   └── test-theme.sh             # 启动 Codex 展示完整预览
└── tests/
    └── test_theme_launcher.py    # 安装／启动逻辑检查，使用模拟 Codex
```

隐藏的 `.git/` 保存版本控制数据。日常安装和预览不需要 Python。

## 2. 安装与使用

### 2.1 只安装 Codex 主题

在项目目录的 Git Bash 中运行：

```bash
bash scripts/install.sh
```

在普通 PowerShell 命令行中，也可以调用你的 Git Bash：

```powershell
& "D:\developer\git\Git\usr\bin\bash.exe" "D:/xaidozy/gitz/enxa-theme-codex/scripts/install.sh"
```

脚本根据自身位置定位项目，不要求从项目目录启动；上述 Bash 的相对路径命令仍需在项目目录运行。脚本默认安装到 `CODEX_HOME/themes/enxa.tmTheme`；未设置 `CODEX_HOME` 时使用当前环境的 `HOME/.codex`。Windows 默认路径通常是 `C:\Users\xaido\.codex\themes\enxa.tmTheme`，WSL/Linux 使用对应环境的用户目录。

- 同名副本不同时覆盖，相同时提示已经是最新版本；有自己的同名主题时先备份。
- 添加 `--dry-run` 只打印计划，不写文件；`--help` 查看帮助。
- 安装脚本不启动 Codex，不修改 `config.toml`，不导入终端 JSON，也不自动选择主题。

安装后重启 Codex，通过 `/theme` 选择 **enxa**。也可以在已有的 `config.toml` 的 `[tui]` 段中设置：

```toml
[tui]
theme = "enxa"
```

不要重复添加 `[tui]` 段。配置值 `enxa` 对应文件名 `enxa.tmTheme`；XML 内部名称是 **Enxa Theme**，不是配置值。

临时选择主题，不保存设置：

```powershell
codex.cmd -c 'tui.theme="enxa"'
```

Windows 的 `codex.cmd` 可以避免 npm 的 `codex.ps1` 被 PowerShell 执行策略阻止。修改项目主题后，重新安装并重启 Codex；当前会话不会因保存源文件而自动更新。

### 2.2 安装 Windows Terminal 配色

终端方案与 Codex 主题互不引用。终端不会通过 `.tmTheme` 自动加载 JSON，两个 Bash 脚本也不安装终端方案。

1. 打开 Windows Terminal 设置，再打开其 JSON 配置文件。
2. 将需要的 `terminal/enxa-dark.json` 或 `terminal/enxa-light.json` 的整个对象加入顶层 `schemes` 数组；可以同时添加两份，注意逗号。同名方案已存在时更新原对象，不重复添加。
3. 在实际使用的 PowerShell／CMD profile 的“外观 → 配色方案”中选择 **Enxa Dark** 或 **Enxa Light**；也可将该 profile 的 `colorScheme` 设置为对应名称。
4. 不要用单个配色对象覆盖完整 `settings.json`，也不要编辑安装目录中的 `defaults.json`。

| 字段 | Enxa Dark | Enxa Light |
| --- | --- | --- |
| `background` | `#111111` | `#FFFFFF` |
| `foreground` | `#FFFFFF` | `#111111` |
| `cursorColor` | `#FF5555` | `#FF5555` |
| `selectionBackground` | `#4C4E51` | `#4C4E51` |

深色与浅色方案使用相同的 16 个 ANSI 色槽、光标和选区颜色，背景和默认文字分别采用上表配置。部分亮 ANSI 色在白底上可能偏淡。完整色板见 [PALETTE.md](PALETTE.md)。

传统 PowerShell／CMD 控制台及其他终端不能保证直接导入这个 JSON，需要采用它们自己的配置方式。VS Code 集成终端不读取这两份文件，其背景、默认前景和 ANSI 色板由 VS Code 主题及终端设置决定。

## 3. 当前 Markdown、界面与状态栏配色

以下规则位于 `themes/enxa.tmTheme`，可搜索主题规则名称，修改其 settings 中的 `foreground`／`background`。完整配色参考见 [PALETTE.md](PALETTE.md)。

### 3.1 Markdown 正常回复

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

- “粗体正文”只指 Markdown 的强强调，例如 **文字**；不是 Codex 界面强调色，也不是所有加粗控件的颜色。
- 行内代码的两个查找名称 `markup.inline.raw.string.markdown`、`markup.raw.inline.markdown` 共用一条规则。
- 有序／无序列表颜色只影响标记，不改变列表正文。
- Heading fallback 保留 `#00000001` 终端默认色标记；六级标题有更具体的独立颜色。
- 普通 AI 正文没有独立的本主题颜色项，主要使用终端默认前景色；主题全局 `foreground` `#00FF00` 是代码默认色，不能当成聊天正文色。
- 标题必须在 # 后留空格：# 标题是标题，#标题通常不是标题。

### 3.2 界面强调色与状态栏

Codex 界面强调色：**`#FB7299`**，规则名称 Codex UI accent，scope 为 `codex.accent`。只有调用该取色入口的控件使用它；普通 Markdown 没有“使用界面强调色”的标记，`PREVIEW.md` 不能直接演示这一项。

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

- **模型类别与表格表头联动**：两者采用相同的主题取色入口，不能通过这份主题分别指定颜色。
- **模式／权限类别的基色为 `#FFFF55`**。它与限额类别恰好同色，但仍是两个独立配置项，不是互相联动。
- **`workspace-headline` 是企业工作区通知标题**，不是当前目录或项目名；仅用于 Enterprise 工作区，无可用通知数据时不显示。
- 正常有线程 ID 的 `thread-name`／`thread-title` 根据 ID 生成颜色，不读取这条青色规则；无 ID 时才回退到 Status thread theme。
- 状态栏的主题色会柔化并调整对比度。可用内容缺失时，部分 item 不显示；可通过 `/statusline` 选择要显示的项目。
- UI 规则采用“排除 `source`／`text` 代码上下文”的选择器，避免把状态栏颜色覆盖到正常代码；同等精度时相关覆盖规则放在代码规则之后。
- 任务进度沿用 Diff additions 前景色，未新增独立覆盖；这一项不是 Markdown 表格的模拟内容。

### 3.3 Diff

| 项目 | 主题规则名称 | 前景色 | 背景色 |
| --- | --- | --- | --- |
| 新增 + | `Diff additions` | `#AAFFAA` | `#005500` |
| 删除 - | `Diff deletions` | `#FFAAAA` | `#550000` |

正常文件变更视图主要使用这些 Diff 背景，行内文本可能继续采用代码高亮；`PREVIEW.md` 的 diff 代码块只检查 Diff 语法高亮，不能替代实际文件变更视图的底色验收。

主题默认 `background` 保持 `#111111`，不是整个终端窗口的背景开关。

## 4. 与 xaidozy VS Code 主题的代码高亮对应关系

### 4.1 来源与规则范围

源文件：

```text
C:\Users\xaido\.vscode\extensions\xaidozy.xaidozy-pack-0.0.11\themes\xaidozy theme-color-theme.json
```

源主题有 60 组 `tokenColors`、126 个 scope 条目。本主题包含对应的 **36 组代码规则、85 个选择器条目**，范围限于代码语法高亮。

代码规则的名称、顺序、选择器、标准化前景色和可保留字体样式与源主题对应。VS Code 的 UI、Markdown 和普通正文颜色不属于这部分规则。

- `#5FF` 等短 HEX 展开为 `#55FFFF`，颜色本身不变；HEX 统一写为大写六位 RGB。
- 保留代码规则的顺序、重复选择器和祖先 scope 链，避免改变覆盖关系。
- 代码默认 `foreground` 为 `#00FF00`，对应源 `editor.foreground` 在代码高亮中的默认用途，不影响普通 AI 正文。
- JSON 键保留 Level 0–8 共九级祖先 scope 规则。
- 规则名称保留源名称；名称中即使含有 Markup Heading 字样，已过滤的 Markdown 选择器也不会因这个名称重新生效。

### 4.2 非 JSON 的代码规则

下表列出当前 27 组非 JSON 代码规则。规则名称可在主题中加上 Xaidozy: 前缀搜索；实际命中取决于语法 scope，部分更具体规则会覆盖基础规则。

| 主题规则名称（去掉 Xaidozy: 前缀） | 前景色 | 保留的字体样式 |
| --- | --- | --- |
| `Comment` | `#FFFF55` | 常规 |
| `Variables` | `#55FF55` | 常规 |
| `Colors` | `#55FF55` | 常规 |
| `Invalid` | `#AAAAAA` | 常规 |
| `Keyword, Storage` | `#00AAAA` | 常规 |
| `Operator, Misc` | `#FFFFFF` | 粗体 |
| `Tag` | `#55FFFF` | 常规 |
| `Function, Special Method` | `#55FFFF` | 粗体 |
| `Block Level Variables` | `#55FF55` | 粗体 |
| `Other Variable, String Link` | `#5555FF` | 常规 |
| `Number, Constant, Function Argument, Tag Attribute, Embedded` | `#FF5555` | 常规 |
| `String, Symbols, Inherited Class, Markup Heading` | `#55FFFF` | 常规 |
| `Class, Support` | `#FFAA00` | 粗体 |
| `Entity Types` | `#FFFF55` | 粗体 |
| `CSS Class and Support` | `#FFAA00` | 常规 |
| `Sub-methods` | `#AA0000` | 常规 |
| `Language methods` | `#FFFF55` | 常规 |
| `entity.name.method.js` | `#00AA00` | 常规 |
| `meta.method.js` | `#FFAA00` | 常规 |
| `Attributes` | `#FFFF55` | 常规 |
| `HTML Attributes` | `#FFFF55` | 常规 |
| `CSS Classes` | `#FFAA00` | 常规 |
| `CSS ID's` | `#55FF55` | 常规 |
| `Regular Expressions` | `#89DDFF` | 常规 |
| `Escape Characters` | `#89DDFF` | 常规 |
| `Decorators` | `#82AAFF` | 常规 |
| `ES7 Bind Operator` | `#FF5370` | 常规 |

### 4.3 JSON 键的九级颜色

| JSON 层级 | 主题规则名称 | 前景色 |
| --- | --- | --- |
| 0 | `Xaidozy: JSON Key - Level 0` | `#C792EA` |
| 1 | `Xaidozy: JSON Key - Level 1` | `#FFCB6B` |
| 2 | `Xaidozy: JSON Key - Level 2` | `#F78C6C` |
| 3 | `Xaidozy: JSON Key - Level 3` | `#FF5370` |
| 4 | `Xaidozy: JSON Key - Level 4` | `#C17E70` |
| 5 | `Xaidozy: JSON Key - Level 5` | `#82AAFF` |
| 6 | `Xaidozy: JSON Key - Level 6` | `#F07178` |
| 7 | `Xaidozy: JSON Key - Level 7` | `#C792EA` |
| 8 | `Xaidozy: JSON Key - Level 8` | `#C3E88D` |

如果未显示分层，先检查 Codex JSON 语法是否提供对应祖先 scope；不能仅凭视觉结果认定颜色规则丢失。

### 4.4 有意保留的差异

- Markdown、Diff、Git gutter 和 *url*／*link*／*uri* 通配选择器不属于普通代码规则；非代码配色由第 3 节的独立规则定义。
- Codex 0.171.0 的代码高亮保留粗体，过滤斜体和下划线；源删除线不作为这里的有效字体样式迁移。字体样式范围受客户端能力限制。
- 源主题开启 `semanticHighlighting`，但没有独立 `semanticTokenColors`。本项目不接入 VS Code 语言服务器的语义高亮，不能保证逐字复刻编辑器的最终结果。
- VS Code 与 Codex 的语法分析器可能生成不同 scope；终端的颜色能力、对比度处理和 `DIM` 也可能改变最终显示。

## 5. 视觉测试与启动器逻辑

### 5.1 展示完整预览

在项目目录的 Git Bash 中运行：

```bash
bash scripts/test-theme.sh --install
```

在你的 PowerShell 中运行：

```powershell
& "D:\developer\git\Git\usr\bin\bash.exe" "D:/xaidozy/gitz/enxa-theme-codex/scripts/test-theme.sh" --install
```

默认请求完整展示 [`PREVIEW.md`](PREVIEW.md)：六级标题、内联样式、全部四张表格、多层引用、列表、宽度／换行和 11 个代码块一起输出。没有单独的表格参数。

- `--install` 调用同目录的 `install.sh`；否则要求已安装副本存在且与项目主题一致。
- `--dry-run` 只打印路径、提示词和命令，不写文件、不启动 Codex、不请求模型。
- `--help` 查看帮助；`CODEX_HOME` 指定用户目录，`CODEX_BIN` 可指定可执行程序。
- 真正启动需要该环境的 Codex 已安装并可正常使用，会产生正常的模型请求；若输出受限而中断，在同一会话要求继续。

### 5.2 test-theme.sh 的执行顺序

1. 解析参数，未知参数报错退出。
2. 根据脚本自身位置，计算项目、`PREVIEW.md` 和主题文件的绝对路径，不把项目所在磁盘路径写死。
3. 读取 `CODEX_HOME` 和 `CODEX_BIN`，处理 Git Bash／WSL 路径；检查主题、预览以及真正启动时的 Codex 可执行程序。
4. 构造“读取并完整输出预览、不执行代码、不修改文件”的提示词。
5. 如果是 `--dry-run`，打印计划后退出。
6. 带 `--install` 时执行安装脚本；否则检查已安装副本。
7. 以 `--cd` 指定项目目录，`--sandbox read-only` 使用只读 agent 沙箱，`--no-alt-screen` 保留终端滚动缓冲区，-c 临时指定 `tui.theme="enxa"`，并将提示词作为独立参数传入。
8. Bash 的 exec 把当前脚本进程替换为交互式 Codex；这不是批处理子命令 `codex exec`，也不是用 > 重定向发送提示词。

脚本不改全局主题选择或终端方案。只读 agent 沙箱不代表客户端完全不写日志；Codex 本身仍可能保存会话记录。

### 5.3 检查哪些效果

- 看 Codex 的实际 AI 回复，不用 VS Code Markdown 预览代替验收。
- 对照第 3 节检查标题、粗体、斜体、行内代码、链接、引用与列表标记。
- 表格表头应取 `#55FFFF` 基色并加粗；缩窄窗口，检查列边界、中文／全角／emoji 宽度和长文本换行。
- 检查各语言代码的细分规则，特别是参数、函数、正则、转义和 JSON 键层级，而不是要求所有同名文本都有相同颜色。
- 状态栏和界面强调色需要看实际 UI；有 ID 的线程名称不要求显示企业工作区通知标题的青色。
- Diff 背景通过 `/theme` 的 Diff 预览或独立临时目录中的真实变更检查，不为制造 Diff 修改当前主题或暂存内容。
- 混合粗体、斜体、行内代码与引用的优先级由渲染器控制，没有额外的组合颜色配置项。

## 6. 字体样式、弱化和终端边界

| 内容 | 颜色入口 | 字体／弱化行为 |
| --- | --- | --- |
| 普通代码语法高亮 | 对应代码 scope | 保留主题粗体；不采用主题斜体／下划线 |
| Markdown 粗体、斜体 | 对应 Markdown scope | 由 Markdown 语法决定加粗／斜体 |
| 行内代码 | Inline code | 只读前景色，不能通过 `fontStyle` 强制下划线、粗体或删除线 |
| 标题 | H1–H6 | H1 粗体＋下划线；H2 粗体；H3 粗体＋斜体；H4–H6 斜体 |
| 链接 | Links | 渲染器附加下划线 |
| 删除线 | 沿用上下文 | 无独立删除线颜色入口 |
| 工具输出／部分展开细节 | 输出自己的 ANSI 色或终端默认色 | Codex 经常追加 `DIM` 弱化；不是整个 Ctrl+T 视图统一变色 |

终端支持某种样式，不代表 Codex 会读取主题的对应字段。本主题不提供独立的 Ctrl+T 文字颜色、`DIM` 强度或任意 AI 回复赋色接口。

终端提供普通正文、背景、ANSI 色板、字体和透明度。部分 Markdown／界面色会由 Codex 调整可读性；VS Code 终端还可能按 `terminal.integrated.minimumContrastRatio` 再做对比度处理。亮色背景下输入 HEX 与最终显示不同，不等于主题文件被改写。

## 7. 自动检查与排错

维护时运行：

```powershell
python -B -m unittest discover -s tests -v
```

当前安装／启动逻辑有 **16 项检查**，使用临时目录和模拟 Codex，不发送真实模型请求。它们检查路径、安装范围、完整预览提示词和配置保护，不是 Rust 渲染器或屏幕像素测试。代码规则范围和配色表分别见第 4 节及 [PALETTE.md](PALETTE.md)。

| 现象 | 优先检查 |
| --- | --- |
| `/theme` 中没有 enxa | `CODEX_HOME`、安装路径、扩展名是否为 .tmTheme、是否需要重启 |
| 修改后没有生效 | 是否重新安装；当前启动参数／profile 是否覆盖主题；是否重启 |
| 标题都像正文 | # 后是否有空格；是否整篇包进了外层代码块 |
| 某个代码 token 颜色不同 | 代码块语言、语法 scope 与更具体覆盖规则；不要先改普通正文色 |
| 浅色背景下颜色变深或变淡 | Codex／终端的对比度、`DIM` 和颜色深度 |
| 终端方案已加入但未应用 | 对应 profile 是否选择 Enxa Dark／Enxa Light |
| `workspace-headline` 不显示 | 是否有可用 Enterprise 工作区通知；它不是项目名称 |

## 8. 实现依据

- [Codex 0.171.0 Markdown 样式与代码渲染](https://github.com/openai/codex/blob/rust-v0.171.0/codex-rs/tui/src/markdown_render.rs)
- [主题加载与前景色查找](https://github.com/openai/codex/blob/rust-v0.171.0/codex-rs/tui/src/render/highlight.rs)
- [界面强调色与可读性处理](https://github.com/openai/codex/blob/rust-v0.171.0/codex-rs/tui/src/style.rs)
- [状态栏类别、线程 ID 取色与柔化](https://github.com/openai/codex/blob/rust-v0.171.0/codex-rs/tui/src/bottom_pane/status_line_style.rs)
- [企业工作区通知标题的显示条件](https://github.com/openai/codex/blob/rust-v0.171.0/codex-rs/tui/src/bottom_pane/status_line_setup.rs)
- [文件 Diff 渲染](https://github.com/openai/codex/blob/rust-v0.171.0/codex-rs/tui/src/diff_render.rs)
- [工具输出 `DIM` 处理](https://github.com/openai/codex/blob/rust-v0.171.0/codex-rs/tui/src/exec_cell/render.rs)
- [Syntect 5.3.0 排除选择器](https://docs.rs/crate/syntect/5.3.0/source/src/highlighting/selector.rs)
