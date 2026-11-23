# Enxa Dark：Codex CLI 自定义主题起步模板

本模板根据 OpenAI Codex CLI **0.171.0** 对应版本的官方源码制作。它包含代码语法高亮、AI 回复 Markdown 配色、部分界面强调色，以及配套 Windows Terminal 配色。其他版本的能力可能不同。

## 文件

- `themes/enxa.tmTheme`：Codex 主题，修改各项 `foreground` / `background` 的十六进制颜色即可。
- `terminal/enxa-dark.json`：Windows Terminal 的单个配色对象，不是完整的终端 settings.json。
- `PREVIEW.md`：标题、正文、代码、列表等测试样例，包含 JSON 九层、HTML/CSS、正则与转义。
- `scripts/import_xaidozy_theme.py`：把 xaidozy 的代码规则转换到本主题，不负责安装或修改全局配置。
- `tests/test_theme_import.py`：转换器的自动化测试。

## 代码颜色来源与粒度

当前版本是组合主题：**代码高亮采用本机已安装的 xaidozy theme，AI 回复 Markdown、Diff 与 UI 强调色保留 Enxa 原有方案**。主题文件名和内部名称仍是 `enxa.tmTheme` / `Enxa Dark`。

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
- 原主题的 Markdown/Diff/gutter 规则不导入，避免覆盖 Enxa 的 AI 回复与变更视图颜色。
- `*url*`、`*link*`、`*uri*` 这类通配选择器不迁移；不把它们当作可直接在 Codex 命中的规则。
- Codex 0.171.0 的代码高亮保留粗体，过滤斜体和下划线；源主题的删除线也没有迁移。Markdown 自身的斜体不受本次处理影响。
- 背景、`codex.accent`、六级标题、行内代码、粗体/斜体正文、链接、引用、列表及 Diff 配色均保留原值。Windows Terminal 的 JSON 文件也未修改，在 VS Code 集成终端中不需要使用它。

### 重新转换与检查（可选）

这里只是维护源码的工具，不是使用主题的必需步骤。今后更新源主题后，可手动重新转换；请先备份自己对代码规则的修改，因为转换会替换整个代码规则段。

```powershell
python -B scripts/import_xaidozy_theme.py --source 'C:\Users\xaido\.vscode\extensions\xaidozy.xaidozy-pack-0.0.11\themes\xaidozy theme-color-theme.json'
python -B -m unittest discover -s tests -v
```

转换后仍需按下文复制安装并重启 Codex；本工具不自动安装，不改 VS Code、Windows Terminal 或用户的 Codex 配置。

## 一、先安装 Codex 主题

下面的命令需要你在自己的 PowerShell 中运行。它会把主题复制到 Codex 用户目录；同名文件存在时会覆盖，若你已经有自己的 enxa 主题，请先备份或换名。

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

不要重复添加 `[tui]` 段。`enxa` 对应文件名 `enxa.tmTheme`，不是 XML 内部的显示名称 `Enxa Dark`。

想只试一次、不保存主题选择，可以运行：

```powershell
codex.cmd -c 'tui.theme="enxa"'
```

Windows 使用 `codex.cmd` 可以避免 npm 的 `codex.ps1` 启动脚本被 PowerShell 执行策略阻止。

## 二、配套设置终端

如果你使用 Windows Terminal：

1. 打开终端设置，再打开 JSON 配置文件。
2. 把 `terminal/enxa-dark.json` 的整个对象添加到顶层 `schemes` 数组中；注意前后对象之间的逗号。
3. 在运行 Codex 的配置文件（profile）的外观设置里选择 `Enxa Dark`；也可在该 profile 中设置 `"colorScheme": "Enxa Dark"`。
4. 不要拿这个配色对象覆盖完整的终端配置，也不要修改 Windows Terminal 安装目录内的 defaults.json。
5. 如果你使用其他终端，需要在那个终端中设置背景 `#12171E`、正文 `#DCE5F1`，并按需导入/设置 ANSI 色板。

终端负责窗口背景、普通 AI 回复正文的默认颜色、字体、透明度，以及 ANSI 颜色。
主题文件里的全局 `foreground` / `background` 不是整套聊天界面的颜色开关。

## 三、自定义哪些项目

在 `themes/enxa.tmTheme` 中搜索每个 `<key>name</key>` 后面的名称，修改紧接着的 `settings` 即可。

| 项目 | scope | 初始颜色 |
| --- | --- | --- |
| 一级标题 `# 标题` | `markup.heading.1.markdown` | `#8BC4FF` |
| 二级标题 `## 标题` | `markup.heading.2.markdown` | `#65DCC8` |
| 三级标题 | `markup.heading.3.markdown` | `#D4B0FF` |
| 四级标题 | `markup.heading.4.markdown` | `#FFD18A` |
| 五级标题 | `markup.heading.5.markdown` | `#FFABC5` |
| 六级标题 | `markup.heading.6.markdown` | `#A8B8CB` |
| 粗体正文 | `markup.bold.markdown` | `#FFD18A` |
| 斜体正文 | `markup.italic.markdown` | `#D4B0FF` |
| 行内代码 | `markup.inline.raw.string.markdown` | `#FFBA82` |
| Markdown 链接 | `markup.underline.link.markdown` | `#86BBFF` |
| 引用 | `markup.quote.markdown` | `#92D3A2` |
| 有序列表标记 | `markup.list.numbered.markdown` | `#65DCC8` |
| 无序列表标记 | `markup.list.unnumbered.markdown` | `#D4B0FF` |
| 部分 UI 强调色 | `codex.accent` | `#65DCC8` |
| 注释 | `comment` | `#FFFF55` |
| 字符串 | `string` | `#55FFFF` |
| 通用关键字／存储修饰符 | `keyword, storage.type, storage.modifier` | `#00AAAA`；控制关键字另用白色粗体 |
| 数字／语言常量／参数 | `constant.numeric, constant.language, variable.parameter` 等 | `#FF5555` |
| 函数 | `entity.name.function, support.function` 等 | `#55FFFF`，粗体 |
| 类型 | `entity.name` / `support.type` 等 | 名称通用规则 `#FFAA00`；support.type 特例 `#FFFF55` |
| Diff 新增行底色 | `markup.inserted` 的 `background` | `#19382B` |
| Diff 删除行底色 | `markup.deleted` 的 `background` | `#43242D` |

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

## 官方实现依据

- [0.171.0 Markdown 样式映射](https://github.com/openai/codex/blob/rust-v0.171.0/codex-rs/tui/src/markdown_render.rs#L142-L211)
- [0.171.0 自定义主题加载和 Diff scope](https://github.com/openai/codex/blob/rust-v0.171.0/codex-rs/tui/src/render/highlight.rs)
- [0.171.0 界面强调色](https://github.com/openai/codex/blob/rust-v0.171.0/codex-rs/tui/src/style.rs#L137-L151)

当前已核对上述官方实现，并通过转换器单元测试、XML 结构和源规则对应关系检查；尚未在你的交互式 Codex CLI 窗口中完成实际加载与视觉验收。
