# Enxa Theme：Codex CLI 自定义主题

本模板根据 OpenAI Codex CLI **0.171.0** 对应版本的官方源码制作。它包含代码语法高亮、AI 回复 Markdown 配色、部分界面强调色，以及配套 Windows Terminal 配色。其他版本的能力可能不同。

## 项目目录

```text
enxa-theme-codex/
├── README.md                     # 使用方法、目录说明与能力边界
├── DECISIONS.md                  # 用户确认的配色及联动限制
├── PREVIEW.md                    # Markdown 和代码高亮视觉样例
├── .gitattributes                # 保证 Bash 脚本使用 LF 换行
├── themes/
│   └── enxa.tmTheme              # Codex 主题：代码、Markdown 和部分 UI 配色
├── terminal/
│   ├── enxa-dark.json            # Windows Terminal 深色方案：Enxa Dark
│   └── enxa-light.json           # Windows Terminal 浅色方案：Enxa Light
├── scripts/
│   ├── install.sh                # 只安装／更新主题，不启动 Codex
│   └── test-theme.sh             # 启动 Codex 展示完整预览，可先调用安装脚本
└── tests/
    └── test_theme_launcher.py    # 安装与启动逻辑的自动检查（模拟 Codex）
```

另有隐藏的 `.git/` 保存版本历史和暂存状态，不属于临时文件，不应清理。

- **日常使用**：安装用 `scripts/install.sh`；实际看效果用 `scripts/test-theme.sh` 和 `PREVIEW.md`。
- **修改颜色**：编辑 `themes/enxa.tmTheme`，配色依据记录在 `DECISIONS.md`；修改后重新安装并重启 Codex。
- **可选终端设置**：`terminal/enxa-dark.json` 与 `terminal/enxa-light.json` 分别提供深色／浅色方案，只供 Windows Terminal 导入，不由 Codex 或 VS Code 集成终端读取。
- **维护验证**：`tests/` 不参与日常启动；它检查安装与启动边界，不发送真实模型请求，不能替代视觉验收。

一次性的导入、配色提案脚本及其关联测试已清理；主题内容不依赖它们，也不需要 Python 才能使用。

## 代码颜色来源与粒度

代码规则继续采用已安装的 **xaidozy theme**。标题和 Diff 现在采用用户明确确认的配色；所有其他非代码高亮配色均须逐项确认，即使直接取自 VS Code 主题也不例外；未确认项保留现值但不再自动决定。以 `DECISIONS.md` 为准，后续每次只确认一个项目。Codex 主题文件名为 `enxa.tmTheme`，内部显示名称为 `Enxa Theme`；配套 Windows Terminal 方案分别叫 `Enxa Dark` 和 `Enxa Light`。

来源是 `xaidozy.xaidozy-pack` **0.0.11** 的 `themes/xaidozy theme-color-theme.json`。整个源主题有 110 个 VS Code UI 颜色字段、60 组 tokenColors 规则和 126 个 scope 选择器。UI 字段没有迁入。

| 范围 | 原 Enxa | 本次导入后 |
| --- | --- | --- |
| 代码规则组 | 9 | 36 |
| 代码 scope 选择器条目 | 17 | 85 |
| 通用分类 | 注释、字符串、关键字、常量、函数、类型、变量、标点、运算符 | 保留源主题的分类和覆盖顺序 |
| 进一步细分 | 没有专用规则 | 参数、块内变量、内置变量、调用、JS 方法/构造器、HTML/CSS、正则、转义等 |
| JSON 键 | 没有独立分层规则 | Level 0–8，共九级的祖先 scope 规则 |
| 字体样式 | 没有单独设置 | 保留粗体，其他样式按 Codex 0.171.0 的代码渲染限制省略 |

规则条目数不是独立颜色数量，也不是保证能命中的语法数量。选择器可以包含祖先上下文；不同语言以及 VS Code 和 Codex 的语法分析器可能给出不同的 scope 栈。

### 迁移边界

- 代码默认前景色跟随源主题的 `editor.foreground`：`#00FF00`；这不是普通 AI 回复正文的颜色。
- 代码规则中短 HEX 值展开为六位 HEX，例如 `#5ff` 展开为 `#55FFFF`，颜色本身不改变。
- 原规则顺序、重复选择器和 JSON 祖先链保留，以免改变源主题覆盖关系。
- 源主题启用了 `semanticHighlighting`，但没有单独的 `semanticTokenColors`；Codex 不运行 VS Code 的语言服务器语义高亮，因此不能保证逐字复刻编辑器的最终效果。
- 导入代码规则时已排除 Markdown/Diff/gutter 规则；非代码高亮配色使用 Codex 实际读取的 scope，并按用户确认值设置，而不是直接复制 VS Code 的 Markdown 上下文选择器。
- `*url*`、`*link*`、`*uri*` 这类通配选择器不迁移；不把它们当作可直接在 Codex 命中的规则。
- Codex 0.171.0 的代码高亮保留粗体，过滤斜体和下划线；源主题的删除线也没有迁移。Markdown 自身的斜体不受本次处理影响。
- 标题与 Diff 已按用户确认值覆盖；其他近似映射、终端回退值仍待确认，不继续自动应用。Windows Terminal JSON 在 VS Code 集成终端中不被读取。本项目不修改任何全局配置。

代码规则已写入主题。一次性的导入、配色提案工具及其关联测试已清理，使用主题不需要 Python；以后直接编辑 `themes/enxa.tmTheme`。

## 一、先安装 Codex 主题

优先使用安装脚本。在项目目录的 Git Bash 中运行：

```bash
bash scripts/install.sh
```

也可以在普通 PowerShell 命令行中调用你的 Git Bash：

```powershell
& "D:\developer\git\Git\usr\bin\bash.exe" "D:/xaidozy/gitz/enxa-theme-codex/scripts/install.sh"
```

默认安装到 `CODEX_HOME/themes/enxa.tmTheme`；未设置 CODEX_HOME 时使用当前环境的 `HOME/.codex`。脚本只复制主题，不选择主题、不启动 Codex，也不需要 Codex 可执行程序或 PREVIEW.md。已有同名副本不同时会覆盖，相同时提示已经是最新版本；若有自己的同名主题，请先备份。添加 `--dry-run` 只查看目标路径和复制计划，`--help` 查看帮助。WSL/Linux 使用对应环境的用户目录。

也可以手工复制。下面的命令需要你在自己的 PowerShell 中运行，会覆盖同名主题：

```powershell
$codexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
$themeDir = Join-Path $codexHome 'themes'
New-Item -ItemType Directory -Path $themeDir -Force | Out-Null
Copy-Item -LiteralPath 'D:\xaidozy\gitz\enxa-theme-codex\themes\enxa.tmTheme' -Destination (Join-Path $themeDir 'enxa.tmTheme') -Force
```

退出并重新启动 Codex，在 Codex 输入框中输入 `/theme`，找到 `enxa` 并按 Enter 确认。确认会保存到配置。

也可以在 `$CODEX_HOME/config.toml`（默认 `$HOME/.codex/config.toml`）已有的 `[tui]` 段中设置：

```toml
[tui]
theme = "enxa"
```

不要重复添加 `[tui]` 段。`enxa` 对应文件名 `enxa.tmTheme`，不是 XML 内部的显示名称 `Enxa Theme`。

想只试一次、不保存主题选择，可以运行：

```powershell
codex.cmd -c 'tui.theme="enxa"'
```

Windows 使用 `codex.cmd` 可以避免 npm 的 `codex.ps1` 启动脚本被 PowerShell 执行策略阻止。

## 二、配套设置终端

**两个配置互不引用：** enxa.tmTheme 不记录终端 JSON 的路径，Codex 不负责读取该 JSON。Windows Terminal 通过自己的设置加载配色对象，profile 按名称 Enxa Dark 或 Enxa Light 选择；其他终端需要自己的格式。Git Bash/WSL 是 shell 环境，其背景由宿主终端负责。


如果你使用 Windows Terminal：

1. 打开终端设置，再打开 JSON 配置文件。
2. 把需要的 `terminal/enxa-dark.json` 或 `terminal/enxa-light.json` 的整个对象添加到顶层 `schemes` 数组中，也可以同时添加两种方案；注意前后对象之间的逗号。
3. 在运行 Codex 的配置文件（profile）的外观设置里选择 `Enxa Dark` 或 `Enxa Light`；也可在该 profile 中将 `colorScheme` 设置为对应名称。
4. 不要拿这个配色对象覆盖完整的终端配置，也不要修改 Windows Terminal 安装目录内的 defaults.json。
5. 如果你使用其他终端，可以参照深色方案设置背景 `#111111`、正文 `#FFFFFF`，或参照浅色方案设置背景 `#FFFFFF`、正文 `#111111`，并按需设置 ANSI 色板；其他终端不一定能直接导入 Windows Terminal 的 JSON 格式。

浅色版的背景 `#FFFFFF` 和默认正文 `#111111` 已由用户逐项确认。其余 16 个 ANSI 色槽、光标 `#FF5555`、选区 `#4C4E51` 沿用深色版，没有另外选择颜色。部分亮 ANSI 色在白底上仍可能偏淡；本次不擅自调整。两个 Bash 脚本均不自动安装这些终端方案。

终端负责窗口背景、普通 AI 回复正文的默认颜色、字体、透明度，以及 ANSI 颜色。
主题文件里的全局 `foreground` / `background` 不是整套聊天界面的颜色开关。

## 三、自定义哪些项目

在 `themes/enxa.tmTheme` 中搜索每个 `<key>name</key>` 后面的名称，修改紧接着的 `settings` 即可。

| 项目 | scope | 初始颜色 |
| --- | --- | --- |
| 一级标题 `# 标题` | `markup.heading.1.markdown` | `#FF5555` |
| 二级标题 `## 标题` | `markup.heading.2.markdown` | `#FFAA00` |
| 三级标题 | `markup.heading.3.markdown` | `#00AA00` |
| 四级标题 | `markup.heading.4.markdown` | `#00AAAA` |
| 五级标题 | `markup.heading.5.markdown` | `#5555FF` |
| 六级标题 | `markup.heading.6.markdown` | `#FF55FF` |
| 粗体正文 | `markup.bold.markdown` | `#FF5555` |
| 斜体正文 | `markup.italic.markdown` | `#5555FF` |
| 行内代码 | `markup.inline.raw.string.markdown` | `#55FF55` |
| Markdown 链接 | `markup.underline.link.markdown` | `#00AAAA` |
| 引用 | `markup.quote.markdown` | `#FF55FF` |
| 有序列表标记 | `markup.list.numbered.markdown` | `#00AAAA` |
| 无序列表标记 | `markup.list.unnumbered.markdown` | `#00AAAA` |
| 部分 UI 强调色 | `codex.accent` | `#FB7299` |
| 状态栏模型类别与表格表头 | `entity.name.type - source - text` | `#55FFFF`，用户允许联动 |
| 状态栏路径类别 | `string - source - text` | `#FF55FF`，不改代码字符串 |
| 状态栏分支类别 | `entity.name.function - source - text` | `#FF5555`，不改代码函数 |
| 状态栏运行状态 | `keyword.control - source - text` | `#FFAA00`，不改代码控制关键字 |
| 状态栏用量类别 | `constant.numeric - source - text` | `#55FF55`，不改代码数字 |
| 状态栏限额类别 | `constant.language - source - text` | `#FFFF55`，不改代码语言常量 |
| 状态栏信息类别 | `comment - source - text` | `#55FF55`，不改代码注释 |
| 状态栏模式类别 | `storage.modifier - source - text` | `#FFFF55`，不改代码修饰符 |
| 状态栏企业工作区通知标题 | `markup.heading - source - text` | `#00AAAA`；`workspace-headline` 仅用于 Enterprise 工作区，无通知数据时不显示；保留 H1-H6 的更具体颜色 |
| 状态栏任务进度 | 既有 `markup.inserted` 取色 | `#AAFFAA`，用户确认保持现状 |
| 注释 | `comment` | `#FFFF55` |
| 字符串 | `string` | `#55FFFF` |
| 通用关键字／存储修饰符 | `keyword, storage.type, storage.modifier` | `#00AAAA`；控制关键字另用白色粗体 |
| 数字／语言常量／参数 | `constant.numeric, constant.language, variable.parameter` 等 | `#FF5555` |
| 函数 | `entity.name.function, support.function` 等 | `#55FFFF`，粗体 |
| 类型 | `entity.name` / `support.type` 等 | 名称通用规则 `#FFAA00`；support.type 特例 `#FFFF55` |
| Diff 新增行底色 | `markup.inserted` 的 `background` | `#005500` |
| Diff 删除行底色 | `markup.deleted` 的 `background` | `#550000` |

例如把二级标题改成橙色，只改 H2 规则中的颜色：

```xml
<dict>
  <key>name</key><string>H2</string>
  <key>scope</key><string>markup.heading.2.markdown</string>
  <key>settings</key><dict>
    <key>foreground</key><string>#FFAA66</string>
  </dict>
</dict>
```

注意：`# 1`、`## 1` 才是标题；`#1`、`##1` 没有空格，通常只是普通文本，不会应用标题规则。

## 当前已确认的配色

- Diff +：前景 #AAFFAA，背景 #005500。
- Diff -：前景 #FFAAAA，背景 #550000（交换 + 的 R/G 通道）。
- H1：#FF5555；H2：#FFAA00；H3：#00AA00；H4：#00AAAA；H5：#5555FF；H6：#FF55FF。
- 链接文字：#00AAAA，已由用户确认。
- 引用段落文字：#FF55FF，已由用户确认（替换之前的 #AA00AA）。
- 界面强调色：#FB7299，已由用户确认。
- Markdown 粗体正文：#FF5555，已由用户确认。
- Markdown 斜体正文：#5555FF，已由用户确认。
- 行内代码：#55FF55，两个查找名称共用，已由用户确认。
- 主题默认背景：#111111，用户要求暂时保留当前值；不覆盖终端整体背景。
- Windows Terminal 深色方案背景：#111111，用户确认保持当前值；浅色方案背景 #FFFFFF 已另行确认。VS Code 不读取这些方案。
- Windows Terminal 深色方案默认文字：#FFFFFF，用户确认；浅色方案默认文字 #111111 已另行确认。不改变 Codex 代码高亮或 VS Code 设置。
- Windows Terminal 光标：#FF5555，用户确认保持当前值。
- Windows Terminal 选区背景：#4C4E51，用户临时保留现有不透明颜色，不重新合成。
- Windows Terminal ANSI black：#333333，用户确认保持当前值；它是色槽，不是窗口背景。
- 用户已批量确认终端方案其余 ANSI 色槽、全部现有颜色和名称 Enxa Dark 都保持当前值，不再逐项询问终端类。
- 有序列表数字标记：#00AAAA，已由用户确认；列表正文不变。
- 无序列表标记：#00AAAA，已由用户确认；列表正文不变。
- 六级标题均保留独立规则，今后可分别修改。
- 只有通用标题 fallback 保留 #00000001 终端默认色标记；六级标题当前均使用明确 RGB 颜色。
- 不适用于当前 Codex 的源主题细分规则已从待配色清单排除；仅实际入口需要确认，详见 DECISIONS.md。
- 用户最新确认：状态栏模型类别与表格表头联动，基色均为 #55FFFF。
- 状态栏路径类别：#FF55FF；UI 规则后置并排除 source/text 代码上下文，代码字符串和正文链接不变。
- 状态栏分支类别：#FF5555；Git 分支、PR 编号、分支变更共用，排除代码上下文，函数语法高亮不变。
- 状态栏运行状态：#FFAA00；排除代码上下文，控制关键字语法高亮不变。
- 状态栏用量类别：#55FF55；上下文、Token 数、积分、预计费用共用，代码数字不变。
- 状态栏限额类别：#FFFF55；五小时限额、每周限额共用，代码语言常量不变。
- 状态栏信息类别：#55FF55；版本、主机名、会话 ID、配置 profile 共用，代码注释不变。
- 状态栏模式类别：#FFFF55；权限、审批模式、Fast、raw-output、Daybreak 共用，代码修饰符不变。
- workspace-headline：#00AAAA；这是企业工作区通知标题，不是当前目录／项目名称，无通知数据时不显示。六级标题规则更具体，代码上下文排除；正常有 ID 的线程名仍采用 ID 生成色。
- 状态栏任务进度：#AAFFAA，用户确认保持现有取色，不新增覆盖。当前已核实的可配项确认完成；固定样式和 ID 生成色不作为可填写颜色的新配置项。
- 新增 entity.name.type - source - text 排除规则，只匹配无 source/text 代码上下文的 UI 取色；普通代码类型仍用原规则。模型与表头彼此仍不能独立。
- 状态栏会柔化和调整对比度，#55FFFF 是基色；规则逻辑与代码保留已校验，交互式视觉效果尚待验证。详见 DECISIONS.md。

## 能否通过主题强制粗体、斜体、删除线、下划线？

**终端支持这些效果，不代表 Codex 会读取主题中的 fontStyle。** 对已核对的 Codex CLI 0.171.0：

| 内容 | 颜色能否配置 | 字体样式由谁决定 |
| --- | --- | --- |
| 普通代码语法高亮 | 可以 | 主题粗体有效；代码渲染过滤斜体/下划线，删除线未迁移 |
| 行内代码 | 可以 | Markdown 渲染只读取前景色，忽略主题 fontStyle |
| Markdown 粗体、斜体 | 可以 | Markdown 语法和渲染器决定加粗/斜体 |
| Markdown 删除线 | 沿用上下文颜色，没有独立入口 | 删除线语法和渲染器决定 |
| Markdown 链接 | 可以 | 渲染器固定加下划线 |
| 标题 | 可以 | H1 固定粗体+下划线；H2 粗体；H3 粗体+斜体；H4–H6 斜体 |

因此，在行内代码规则中添加 fontStyle=underline，不能在当前官方 CLI 中强制加下划线；添加 bold、italic 或 strikethrough 也不能达成强制样式。模板没有写入这些无效选项。

如果必须让每段反引号包裹的行内代码都带下划线，需要修改并构建 Codex 的 Markdown 渲染器，让它读取主题字体样式，或直接对行内代码样式加下划线。本项目目前没有修改或替换 Codex 可执行程序。

实现依据：[Markdown 行内代码样式](https://github.com/openai/codex/blob/rust-v0.171.0/codex-rs/tui/src/markdown_render.rs#L165-L211)及[只返回前景色的查找函数](https://github.com/openai/codex/blob/rust-v0.171.0/codex-rs/tui/src/render/highlight.rs#L370-L376)。

## 四、做好主题的工作顺序

1. 先确定深色或浅色。本模板是深色，不要直接搭配白色终端背景。
2. 先定背景、正文、强调色，再定六级标题、链接和代码颜色。
3. 如果使用配套终端颜色，它与代码配色不会自动同步；VS Code 用户可保留自己的终端配色。
4. 一次只调整少数颜色，避免多个语义项目全部变成相同颜色。
5. 修改本项目里的主题后，重新运行复制命令，再重启 Codex。不要假定编辑文件后当前会话自动热重载。
6. 在 Codex 中输入：

   `请读取当前目录的 PREVIEW.md，将其内容作为你的 Markdown 回复直接输出，不要把整篇内容放进代码块，不要省略各级标题或代码块。`

7. `/theme` 的内置预览主要检查代码/Diff；完整 Markdown 效果要看实际 AI 回复。
8. 用真实文件变更视图检查 Diff 背景，不能只依靠回复里的 diff 代码块。
9. 保存主题与终端配色文件，升级 Codex 后重测。

## 五、能力边界和排错

- Markdown renderer 主要读取这些规则的 **foreground**。不能靠随意添加 `background` 或 `fontStyle` 来改变标题的整个背景、取消 H1 下划线或重定义全部排版；0.171.0 的 H1 固定加粗且带下划线，H2 固定加粗，H3 固定加粗且斜体，H4-H6 固定斜体。
- `codex.accent` 只影响调用这个强调色样式的 UI 控件，不代表所有按钮、边框、状态提示都能单独配置。源码会对某些表面自动混色，部分颜色/排版仍由客户端实现控制。
- 没有经过确认的 `codex.prompt.background`、`codex.error` 等 scope 不应当被当作受支持配置。需要精确修改尚未开放的 UI 样式时，要改 Codex 源码并自行构建；不建议作为第一步。
- 普通 AI 正文目前没有在这份 Markdown 样式实现中通过独立主题 scope 设置；它主要使用终端默认前景色。删除线也没有独立颜色入口。
- 不同语言的语法分析器决定哪些文本是函数、变量、类型；某些变量可能仍用默认色。代码块必须标注正确语言，例如 python、javascript、json。
- Codex 为保持对比度会调整部分 Markdown 颜色；256 色终端也会近似颜色。不要保证屏幕最终像素一定和输入 HEX 完全一致，优先使用支持 TrueColor 的现代终端。
- 主题未出现在列表：检查 CODEX_HOME、文件位置、扩展名大小写（应是 `.tmTheme`）、文件是否被保存成 `.tmTheme.txt`、是否需要重启。
- 主题加载警告：检查 XML 结构、颜色是否为合法十六进制值。
- 所有标题看起来一样：检查是否真的启用了 enxa、标题是否有空格、是否被包在外层代码块、当前 CLI 是否支持这些 Markdown scope。
- 修改没有生效：确认修改的是已安装文件，或修改源文件后已重新复制，并重启 Codex。
- 配色对象已加入但终端没变：还需在正在使用的终端 profile 中选择该配色。

## 六、如何在 Codex CLI 做实际视觉测试

### 可选：用 Bash 脚本启动测试

脚本使用交互式 Codex，而不是批处理 `codex exec`，并使用只读 agent 沙箱和终端滚动历史模式。它定位项目根目录和 PREVIEW.md 的绝对路径，把读取/渲染要求作为初始提示词传入。

在项目目录的 Git Bash 中运行；WSL/Linux 需要该环境自己的 Codex 安装：

```bash
bash scripts/test-theme.sh --install
```

默认请求展示完整 `PREVIEW.md`，四张表格与标题、内联格式、多语言代码块等一起展示，无需另加表格参数。

在 Windows PowerShell 的普通命令行中，也可以直接调用已安装的 Git Bash（不是在 Codex 聊天输入框里运行）：

```powershell
& "D:\developer\git\Git\usr\bin\bash.exe" "D:/xaidozy/gitz/enxa-theme-codex/scripts/test-theme.sh" --install
```

`--install` 会覆盖当前 CODEX_HOME/themes/enxa.tmTheme 这一个文件。默认 CODEX_HOME 是该环境的用户目录下 .codex，不改 config.toml，也不导入 Windows Terminal 配色。脚本仅临时用命令行选择 enxa；Codex 正常启动仍可能记录自己的会话日志。

只查看计划、不复制文件也不启动 Codex：

```bash
bash scripts/test-theme.sh --install --dry-run
```

省略 --install 时，已安装副本必须存在且与项目主题相同，否则脚本停止并提示更新。--help 查看参数；CODEX_BIN 可指定可执行文件。脚本不执行测试样例代码，安装后启动的 agent 使用只读沙箱。

`>` 是 shell 输出重定向，不是发送提示词；不能写成“codex >请读取某文件”。提示词应作为 Codex 的命令行参数传入。脚本已处理空格、路径转换和参数引用。

### 启动器内部流程

1. 解析 `--install`、`--dry-run`、`--help`，未知参数报错退出。
2. 根据脚本自己的位置定位项目根目录、主题文件和 PREVIEW.md，不要求从项目目录启动。
3. 读取 CODEX_HOME（默认 HOME/.codex），处理 Git Bash/WSL 路径；CODEX_BIN 可以指定 Codex 可执行程序。
4. 检查主题和预览文件。真正启动时还检查 Codex 是否存在。
5. 构造完整预览提示词，并把路径和提示词作为独立参数传给 Codex；不是用 `>` 重定向。
6. `--dry-run` 到这里打印计划并退出，不安装、不启动、不请求模型。
7. 带 `--install` 时调用 `install.sh`；否则要求已安装主题存在且与项目副本一致，避免误测旧主题。
8. 启动交互式 Codex：`--cd` 指定项目目录，`--sandbox read-only` 使用只读 agent 沙箱，`--no-alt-screen` 保留终端滚动历史，`-c 'tui.theme="enxa"'` 临时选择主题，提示词要求读取并完整输出 PREVIEW.md。
9. Bash 的 `exec` 把当前脚本进程替换为 Codex，退出码由 Codex 返回；这不是批处理子命令 `codex exec`。

脚本不修改全局配置或导入终端 JSON。真正启动 Codex 会发送正常模型请求，并可能记录会话日志；沙箱只读不代表客户端完全不写日志。预览里的样例代码不要求执行。

### 先确认当前 CLI 真正在使用 Enxa

1. 把本项目最新的 `themes/enxa.tmTheme` 复制到 Codex 用户目录的 `themes` 文件夹，覆盖旧副本。
2. 默认位置是 `C:\Users\xaido\.codex\themes\enxa.tmTheme`；如果设置过 CODEX_HOME，使用那个目录。WSL/远程终端要放进对应环境，不能假定读取 Windows 的用户目录。
3. 重启 Codex，在其输入框打开 `/theme`，选择 `enxa`。如果列表没有它，先排查安装位置和扩展名。
4. 确认没有启动参数或 profile 覆盖主题。项目源文件不是已安装副本，保存源文件不会自动同步。

### Markdown 与表格测试

在 Codex 中请求：

> 请读取当前目录 PREVIEW.md，把文件内容直接作为 Markdown 回复输出，不要总结，不要改写，不要把整篇包在一个外层代码块里；保留文件原本的代码块、表格、各级标题、列表、引用和转义。不要执行示例代码，不要修改文件。

启动脚本默认请求完整展示，不再区分表格模式。若实际回复因模型输出限制而中断，可在同一会话要求从中断处继续，不要省略后面的内容。

检查重点：

- H1-H6：#FF5555、#FFAA00、#00AA00、#00AAAA、#5555FF、#FF55FF。
- 粗体 #FF5555；斜体 #5555FF；行内代码 #55FF55；链接 #00AAAA。
- 引用 #FF55FF；有序与无序列表标记 #00AAAA。
- 表头基色 #55FFFF 并加粗；正文单元格与内联样式是否分明。
- PowerShell/Python/JavaScript/Rust 等代码是否仍使用原 xaidozy 的语法细分，而不是被 UI 覆盖规则染成一种颜色。
- 普通正文仍跟随实际终端设置，不保证是终端 JSON 中的白色，因为 VS Code 不读取该 JSON。
- 组合样式、任务框、分隔线等按客户端表现检查，不为它们假造额外颜色入口。

### 宽度与显示位置测试

先用较宽终端输出三张表格，再把终端调窄，重新请求输出同一节。观察换行、列边界、中文/全角/emoji 宽度和长标识符。Codex 可能自动切换表格布局，不要求与浏览器像素一致。

VS Code 的 Markdown 预览使用 VS Code 自己的渲染器，不能证明 Codex 主题生效；要看 Codex 的实际 AI 回复。标题必须带空格，整节不能套进外层代码块。

### 状态栏与 Diff 单独检查

- MD 文件里的表格不是 statusline 模拟器。查看 CLI 实际底部状态栏；需要时打开 `/statusline`，启用要观察的内置 item。
- 模型 #55FFFF；路径 #FF55FF；分支 #FF5555；运行状态 #FFAA00；用量 #55FF55；限额 #FFFF55；信息 #55FF55；模式 #FFFF55；企业工作区通知标题 workspace-headline #00AAAA（无数据不显示）；任务进度保持 #AAFFAA。
- 这些是状态栏基色，显示时会柔化并调整对比度，不要求最终像素等于原始 HEX。线程名有 ID 时仍使用 ID 生成色，部分 item 没有数据时不显示。
- `/theme` 的 Diff 预览可用于检查新增/删除底色；最终再通过一项小的真实文件修改检查实际变更视图。可在独立临时目录做测试，不要为制造 Diff 修改当前主题或暂存内容。
- PREVIEW.md 里的 diff 代码块只是 Diff 语法高亮，不能替代真实文件变更视图。新增底色 #005500、删除底色 #550000；行中代码仍可能使用语法颜色。

### 判断失败原因

若整体仍像旧主题，先检查安装副本和当前主题选择；若只有某种语法不符合预期，检查代码块语言和该语言的 scope；若只是颜色稍有差异，考虑对比度调整或终端颜色能力。

保留的 `tests/test_theme_launcher.py` 只检查安装脚本、启动脚本、完整预览提示词和安装边界，使用模拟 Codex，不发送真实模型请求，也不能代替终端视觉验收。维护时可运行 `python -B -m unittest discover -s tests -v`，日常使用主题无需运行它。

## 官方实现依据

- [0.171.0 Markdown 样式映射](https://github.com/openai/codex/blob/rust-v0.171.0/codex-rs/tui/src/markdown_render.rs#L142-L211)
- [0.171.0 自定义主题加载和 Diff scope](https://github.com/openai/codex/blob/rust-v0.171.0/codex-rs/tui/src/render/highlight.rs)
- [0.171.0 界面强调色](https://github.com/openai/codex/blob/rust-v0.171.0/codex-rs/tui/src/style.rs#L137-L151)

主题制作时已核对上述官方实现、XML 结构和源规则对应关系；尚未在你的交互式 Codex CLI 窗口中完成实际加载与视觉验收。
