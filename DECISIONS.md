# 配色决定记录

## 工作规则

- 所有非代码高亮配色由用户确认；默认每次只问一个待定项。用户已批量确认终端方案全部当前值和名称，终端类不再逐项询问。
- 不自动补色，不把近似映射或计算色当作用户已确认的颜色。
- 只询问当前 Codex 实际读取的配置入口；不适用的源主题规则不再逐项问颜色。共享代码高亮规则的项目，先说明连带影响。
- 未确认项保留文件现值，避免丢失；保留不代表认可，后续逐项询问。
- 原 xaidozy 代码规则仍保留；每轮只修改用户明确确认的项目。
- 一次性的代码导入和配色提案工具已清理；今后直接维护主题文件，不自动同步或覆盖用户已确认的配色。

## 已确认

| 项目 | 前景色 | 背景色 / 说明 |
| --- | --- | --- |
| Diff 新增 + | #AAFFAA | #005500 |
| Diff 删除 - | #FFAAAA | #550000；按用户要求交换新增色的 R/G 通道 |
| 链接文字 | #00AAAA | 当前 Codex 链接样式已确认；不另设源主题描述/锚点字段 |
| 引用段落文字 | #FF55FF | 用户将之前的 #AA00AA 更新为本值 |
| 有序列表数字标记 | #00AAAA | 只影响数字标记，不改变列表正文 |
| 无序列表标记 | #00AAAA | 只影响列表标记，不改变列表正文 |
| Codex 界面强调色 | #FB7299 | 已由用户确认 |
| Codex 主题内部名称 | — | Enxa Theme；文件名仍为 enxa.tmTheme，配置值仍为 enxa；终端方案名称 Enxa Dark 不变 |
| 状态栏模型类别 | #55FFFF | 用户确认基色；模型、推理强度、提供方等同类 item 共用，显示时会柔化 |
| 状态栏路径类别 | #FF55FF | 用户确认；当前目录、项目根目录共用，不改代码字符串或正文链接 |
| 状态栏分支类别 | #FF5555 | 用户确认；Git 分支、PR 编号、分支变更共用，不改代码函数颜色 |
| 状态栏运行状态 | #FFAA00 | 用户确认；run-state 基色，不改代码控制关键字 |
| 状态栏用量类别 | #55FF55 | 用户确认；上下文、Token 数、积分、预计费用共用，不改代码数字 |
| 状态栏限额类别 | #FFFF55 | 用户确认；五小时限额、每周限额共用，不改代码语言常量 |
| 状态栏信息类别 | #55FF55 | 用户更新；版本、主机名、会话 ID、配置 profile 共用，不改代码注释 |
| 状态栏模式类别 | #FFFF55 | 用户更新；权限、审批模式、Fast、raw-output、Daybreak 共用，不改代码修饰符 |
| 状态栏企业工作区通知标题 | #00AAAA | workspace-headline，仅用于 Enterprise 工作区，无通知数据时不显示；不是当前项目名。无 ID 的线程名回退同色，正常有 ID 的线程色不变 |
| 状态栏任务进度 | #AAFFAA | 用户确认保持当前基色与既有 Diff 新增前景取色，不添加进度专用覆盖 |
| Markdown 表格表头 | #55FFFF | 用户明确允许与状态栏模型联动；渲染器附加粗体 |
| Markdown 粗体正文 | #FF5555 | 不改变代码块中的粗体语法规则 |
| Markdown 斜体正文 | #5555FF | 用户更新此色，不改变代码块语法规则 |
| 行内代码 | #55FF55 | 两个兼容查找名称共用此色，不改变代码块语法规则 |
| 主题默认背景 | — | #111111，按用户要求暂时保留当前值 |
| Windows Terminal 方案背景 | — | #111111，用户确认保持当前值；VS Code 不读取此方案 |
| Windows Terminal 默认文字 | #FFFFFF | 用户确认，不改变 Codex 代码高亮或 VS Code 设置 |
| Windows Terminal 光标 | #FF5555 | 用户确认保持当前值 |
| Windows Terminal 选区背景 | — | #4C4E51，用户临时保留现有不透明颜色，不重新合成 |
| Windows Terminal ANSI black | #333333 | 用户确认保持当前值，不是窗口背景 |
| Windows Terminal ANSI red | #D10F1B | 用户批量确认保持当前值 |
| Windows Terminal ANSI green | #54C600 | 用户批量确认保持当前值 |
| Windows Terminal ANSI yellow | #FBCC30 | 用户批量确认保持当前值 |
| Windows Terminal ANSI blue | #3A6FF4 | 用户批量确认保持当前值 |
| Windows Terminal ANSI purple | #8C6BC8 | 用户批量确认保持当前值 |
| Windows Terminal ANSI cyan | #56ADBC | 用户批量确认保持当前值 |
| Windows Terminal ANSI white | #E3E3DD | 用户批量确认保持当前值 |
| Windows Terminal ANSI brightBlack | #666666 | 用户批量确认保持当前值 |
| Windows Terminal ANSI brightRed | #F92672 | 用户批量确认保持当前值 |
| Windows Terminal ANSI brightGreen | #A6E22E | 用户批量确认保持当前值 |
| Windows Terminal ANSI brightYellow | #E2E22E | 用户批量确认保持当前值 |
| Windows Terminal ANSI brightBlue | #819AFF | 用户批量确认保持当前值 |
| Windows Terminal ANSI brightPurple | #AE81FF | 用户批量确认保持当前值 |
| Windows Terminal ANSI brightCyan | #66D9EF | 用户批量确认保持当前值 |
| Windows Terminal ANSI brightWhite | #F8F8F2 | 用户批量确认保持当前值 |
| Windows Terminal 配色名称 | — | Enxa Dark，用户确认保持当前名称 |
| Windows Terminal 浅色方案背景 | — | #FFFFFF，用户逐项确认 |
| Windows Terminal 浅色方案默认文字 | #111111 | 用户逐项确认，与深色版的背景／正文对调 |
| Windows Terminal 浅色方案名称 | — | Enxa Light；文件为 terminal/enxa-light.json，独立于深色方案 |
| Windows Terminal 浅色方案其余配色 | — | 16 个 ANSI 色槽、光标 #FF5555 和选区 #4C4E51 沿用深色版；没有另选颜色 |
| 一级标题 | #FF5555 | 保留 H1 独立规则 |
| 二级标题 | #FFAA00 | 保留 H2 独立规则 |
| 三级标题 | #00AA00 | 保留 H3 独立规则 |
| 四级标题 | #00AAAA | 保留 H4 独立规则 |
| 五级标题 | #5555FF | 保留 H5 独立规则 |
| 六级标题 | #FF55FF | 保留 H6 独立规则 |

六级标题现在均使用用户分别指定的 RGB 颜色，各级保留独立规则。
通用标题 fallback 仍使用 #00000001 终端默认色标记，它不再是 H4-H6 的实际颜色。
今后可分别修改任何一级规则的 foreground。

## 状态栏模型与表头联动（已确认）

用户指定模型基色 #55FFFF，并明确允许表头一起改成 #55FFFF。
此前“仅表头独立设 #00AA00”的条件未满足；以最新允许联动的决定为准。

新增规则 Status model and table header，选择器为 entity.name.type - source - text。

- 模型项和表头查询单个 entity.name.type，没有 source/text 代码上下文，因此可匹配这条更具体的规则。
- 普通代码解析带 source.* 或 text.* 上下文，排除条件让这条 UI 规则不匹配；原代码类型规则仍保留 #FFAA00。
- 两个 UI 使用完全相同的取色入口，因此模型与表头仍不能互相独立。用户本次允许的就是二者联动。
- 状态栏 Model 类包含模型名、模型+推理强度、提供方、推理强度；这些 item 共享此基色。
- 状态栏显示还会柔化并调整对比度，#55FFFF 是主题基色，不保证最终像素完全一致；表头仍由渲染器加粗。
- 若以后添加不以 source/text 为根的新自定义语法，需重新检查排除条件。

校验覆盖固定选择器的前缀/排除逻辑、标准代码上下文及代码规则保持不变；尚未启动交互式 Codex 做视觉验收。

依据：[表头取色](https://github.com/openai/codex/blob/rust-v0.171.0/codex-rs/tui/src/markdown_render.rs#L1548-L1553)、[模型类别取色](https://github.com/openai/codex/blob/rust-v0.171.0/codex-rs/tui/src/bottom_pane/status_line_style.rs#L52-L100)以及[Syntect 排除选择器](https://docs.rs/crate/syntect/5.3.0/source/src/highlighting/selector.rs)。

## 后续状态栏配色

路径类别已由用户确认 #FF55FF。规则 string - source - text 放在代码规则之后：无代码上下文的 string 取色匹配该规则；同等精度按主题顺序覆盖，标准代码上下文被排除。
分支类别已由用户确认 #FF5555。规则 entity.name.function - source - text 仅覆盖非代码上下文的取色，置于代码规则之后，不改原函数语法高亮。
运行状态类别已由用户确认 #FFAA00。规则 keyword.control - source - text 后置并排除代码上下文，原代码控制关键字仍按原主题渲染。
用量类别已由用户确认 #55FF55。规则 constant.numeric - source - text 后置并排除代码上下文，代码数字仍使用原主题颜色。
限额类别已由用户确认 #FFFF55。规则 constant.language - source - text 后置并排除代码上下文，代码语言常量仍按原主题显示。
信息类别已由用户更新为 #55FF55。规则 comment - source - text 后置并排除代码上下文，代码注释仍使用原主题颜色。
模式类别已由用户更新为 #FFFF55。规则 storage.modifier - source - text 后置并排除代码上下文，代码修饰符颜色不变。
workspace-headline 已由用户确认 #00AAAA；准确含义是企业工作区通知标题，仅用于 Enterprise 工作区，无通知数据时不显示，不是当前目录或项目名称。规则 markup.heading - source - text 覆盖它的主题取色；六级标题有更具体的独立规则，正常代码上下文被排除。
有线程 ID 的线程名/标题仍按 ID 生成色；没有 ID 时的主题回退也使用该 Thread 类规则。
任务进度类别已由用户确认保持 #AAFFAA，沿用既有 markup.inserted 取色，不添加新的覆盖规则。
已核对 diff_render.rs：正常文件 Diff 渲染只从主题取新增/删除背景；未来如用户要求可单独覆盖 UI 进度前景，但本次保持现状，不改 Diff 或代码。
当前已核实支持的 Markdown、状态栏分组配色和终端方案均已确认。固定渲染样式、线程 ID 生成色等不冒充独立颜色入口。未来若增加实际可配项或改变联动，先核实并由用户确认。

## 已核实的源主题细分规则处理

| 源主题项目 | 在当前 Codex 正常回复中的处理 |
| --- | --- |
| 行内代码反引号标点 | 外侧标记不输出，没有独立颜色入口；不再询问 |
| 粗体与斜体组合 | 由 Markdown 语法组合现有样式；已有粗体/斜体颜色均已确认，不新增组合字段 |
| 独立下划线、引用字体样式 | 由渲染器决定，不通过这些源 fontStyle 字段控制 |
| 链接描述、链接锚点 | 使用现有链接样式；不将源主题名称当作新增独立入口 |
| 原始块、围栏、围栏标点/变量/语言标记 | 不作为独立的正常 AI 回复颜色项；代码内容继续采用已导入语法高亮 |
| Markdown 分隔线 | 现有渲染样式处理，不编造 separator 颜色字段 |
| Markdown 表格 | 用户允许与模型项联动为 #55FFFF；用非代码上下文排除规则避免改动正常代码类型色 |
| Diff Changed | 当前只单独配置新增/删除，不凭源规则名称新增独立 Changed 颜色项 |
| URL 通配表达式 | 不是已核实的直接配色入口，不盲目导入 |

以上说明针对正常 AI 回复和当前客户端。若将 Markdown 原文放进代码块，其语法高亮 scope 是另一层问题，不等于新增回复 UI 配色。

终端方案全部现值和名称已确认，不重复询问；主题文件名和内部名称未经用户要求不更改。
没有修改或替换 Codex 程序，也没有新加虚构的字体样式或颜色入口。
