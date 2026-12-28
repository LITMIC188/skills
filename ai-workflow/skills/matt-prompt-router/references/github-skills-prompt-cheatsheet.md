---
title: GitHub-Skills-全分类提示词速查库
aliases:
  - GitHub Skills 提示词速查
  - 个人技能库提示词速查
tags:
  - 主题/AI/技能
  - 工具/GitHub-Skills
  - 类型/提示词速查
  - 触发/手动命令
category: GitHub-Skills
stage: 02-专业干活手册
trigger: manual
has_template: true
created: '2026-12-10'
updated: '2026-12-15'
---

# 1. GitHub Skills 全分类提示词速查库（大白话版 · 9 大类 / 107 技能）

> [!abstract] 先搞懂一件事（`wait-what` 简化说明）
> 你的 GitHub 仓库 `LITMIC188/skills` 一共装了 **9 套专业干活手册（107 个技能）**。
> 你不用背技能名，只要知道自己想干哪类活，**复制下面对应的模板、填好 `[方括号]` 发给 AI**，它就会自动按专业流程把活干漂亮。
> - **返回总控工作台**：[[00-提示词库总览与工作台]]
> - **外部工具连接速查**：[[MCPHub-MCP工具提示词速查库]]
> - **Matt 研发 36 技能专册**：[[Matt-Skills-手动触发提示词速查库]]

| 分类插件 | 技能数 | 用大白话讲：它是干嘛的？ | 跳转 |
| :--- | :---: | :--- | :--- |
| `ai-workflow` | 11 | 管 AI 怎么干活：查漏洞、写计划、排 Bug、派单、运维云主机、Wedding 专属发布 | [[#1.1. `ai-workflow`（11 个）\|去看看]] |
| `matt-pocock` | 36 | 从“聊透需求”到“写代码+审查+复盘”的完整软件工程方法论 | [[Matt-Skills-手动触发提示词速查库\|专册]] |
| `obsidian` | 11 | Obsidian 长期记忆工作流（早会/转储/复盘）、规范笔记、Excalidraw/Mermaid/Canvas 画图与 QMD 语义检索 | [[#1.2. `obsidian`（11 个）\|去看看]] |
| `ocr` | 4 | 专啃难搞的 PDF、扫描件、公式表格和本地文档知识库 | [[#ocr（4 个）\|去看看]] |
| `documents` | 6 | 办公与画图：Word、Excel、draw.io 架构图、思维导图、论文精读 | [[#documents（6 个）\|去看看]] |
| `nas-zspace` | 11 | 专治极空间 NAS 和“乱七八糟磁盘目录”的体检、查重与分类归档 | [[#nas-zspace（11 个）\|去看看]] |
| `frontend-ui` | 8 | 治“AI 模板味”丑界面、用现代 Web 新特性、画交互插画、测网页 | [[#frontend-ui（8 个）\|去看看]] |
| `stitch` | 16 | Google Stitch 一条龙：润色想法 → 出高审美设计稿 → 导出 React/视频 | [[#stitch（16 个）\|去看看]] |
| `patent` | 4 | 写中国专利交底书、查现有技术、答复审查意见、分析专利竞争格局 | [[#patent（4 个）\|去看看]] |

---

## 1.1. `ai-workflow`（11 个）

> [!info] 这一类管什么？
> 管**工程质量和流程纪律**：安全审计（`security-audit`）、腾讯云运维（`tencent-cloud-server-ops`）、Wedding 专属发布（`wedding-release` · 手动限定）、多 Agent 派单（`task-relay-planner`）、总控路由（`matt-prompt-router`）、写计划（`writing-plans`）、系统排错（`systematic-debugging`）、测试策略（`testing-strategy`）、风险分析（`fmea-analysis`）、需求追踪（`sdlc-requirements-traceability`）、改提示词（`prompt-optimizer`）。

### 1.1.1. 代码安全体检（`security-audit`）

```text
请用 `security-audit` 技能给这个项目查一遍安全漏洞：
- 检查范围：[只查当前分支新改的代码（Diff 模式） / 全仓库基线扫描（Unit 模式）]
- 重点关注：[例如：登录鉴权、文件上传、接口入参校验、密钥泄露]
每条问题请附上文件和行号，用大白话说明危害有多大、怎么最小改动修好。
```

> [!example]- 点我展开极简实操示例
> ```text
> 请用 `security-audit` 技能，用 Diff 模式审一下我这次新改的接口代码，看看有没有鉴权绕过或注入风险。
> ```

### 1.1.2. 复杂任务先规划 / 报错排错 / 风险排查

```text
请用 `[writing-plans / systematic-debugging / fmea-analysis / testing-strategy / prompt-optimizer]` 技能帮我处理：
- 我现在的卡点或目标：[一句话说清楚]
- 相关文件或报错：[路径或报错信息]
请先用大白话讲清思路和步骤，再输出可直接落地的方案。
```

### 1.1.3. Wedding 项目双端截图审核与轻量机发布（`wedding-release` · 仅手动限定）

```text
请调用 `wedding-release` 技能（/wedding-release），对 `LITMIC188/Wedding` 本次改动执行「本地双端截图审核 → 推送 CI → 轻量机更新验活」完整发布流：
- 本次改动范围与重点验看页面：[例如：首页电脑端甘特图 + 移动端隐藏验证 / 采购清单编辑联动]
- 本地预览口令与隔离库：默认使用 `ADMIN_PASSCODE=123456`、`AUTH_SECRET` 与 scratch 隔离 `review.db`
【硬约束】
1. 必须先校验当前仓库为 `LITMIC188/Wedding`（否则立即中止）；
2. 本地 `tsc` + `next build` 后截桌面端（1920×1080）与移动端（390×844）实机图交我确认，未获我回复「确认上线」前严禁 `git push` 或操作线上服务器；
3. 我确认上线后推送 `origin/main` 并用 `gh run watch` 等 CI 全绿，再在 `lhins-cbnadthm`（`ap-shanghai`）以 `sudo -u ubuntu` 拉取重建 `wedding-web` 并用容器内 `node fetch` 验活 `/api/health` 返回 200。
```

> [!example]- 点我展开极简实操示例
> ```text
> 请用 `/wedding-release` 审核并发布本次 Wedding 首页改动，先在本地截 1920×1080 和 390×844 效果图给我看，我确认后再推 CI 和更新轻量机。
> ```

---

## 1.2. `obsidian`（11 个）

> [!info] 这一类管什么？
> 专门侍候你的 Obsidian 知识库与长期记忆：
> - **长期记忆工作流**：`obsidian-mind`（内置 20 个 `om-*` 命令：早间启动、头脑转储、会议/1:1、周复盘、知识库整理体检）
> - **规范写作与视图**：`obsidian-cli`（命令行读写）、`obsidian-markdown`（专有语法）、`obsidian-bases`（`.base` 数据库表）
> - **可视化画图**：`excalidraw-diagram`（手绘风 Excalidraw 图）、`mermaid-visualizer`（防报错 Mermaid 流程图）、`json-canvas`（`.canvas` 白板）
> - **语义检索与学习**：`qmd`（本地语义搜索，先搜片段省 Token）、`defuddle`（干净剪藏网页）、`tutor-setup` / `tutor`（建学习库与测验）

### 1.2.1. Obsidian 长期记忆与日常工作流（`obsidian-mind`）

```text
请用 `obsidian-mind` 技能帮我执行 Obsidian 长期记忆工作流：
- 本次场景：[早间启动 (`om-standup`) / 会后头脑转储 (`om-dump`) / 会议纪要 (`om-meeting`) / 1:1 准备或记录 (`om-prep-1on1` / `om-capture-1on1`) / 每周复盘 (`om-weekly`) / 知识库整理体检 (`om-tidy` / `om-vault-audit`)]
- 原始素材或背景：[粘贴刚聊完的零散想法、会议要点或留空直接扫描近期笔记]
请先用 `qmd` 或 `obsidian-cli` 检索已有笔记，遵循我当前的 P.A.R.A 目录结构落盘并补齐双链，涉及批量改动先给我确认清单。
```

> [!example]- 点我展开极简实操示例
> ```text
> 请用 `obsidian-mind` 的头脑转储（`om-dump`）帮我把下面这段会议零散想法整理进 Obsidian，自动关联我已有的项目笔记并提炼待办：……
> ```

### 1.2.2. 规范写笔记 + 联动 Obsidian 插件（`obsidian-cli` + `obsidian-markdown` + `obsidian-bases` + `json-canvas`）

```text
请联合使用 `obsidian-cli` 与 `obsidian-markdown` 技能（需要视图或白板时顺带用 `obsidian-bases` / `json-canvas`）帮我整理笔记：
- 目标文件夹或笔记：[例如：P.A.R.A系统文件夹/03-Resource-资源文件/AI/技能/...]
- 我想达到的效果：[例如：把零散内容整理成带 YAML 属性、折叠块和双链的笔记，并配一个 `.base` 检索表或 `.canvas` 导图]
- 表达风格：用大白话写，少堆术语，写完后用 `obsidian` CLI 检查一遍索引和属性有没有报错。
```

> [!example]- 点我展开极简实操示例
> ```text
> 请用 `obsidian-cli` 和 `obsidian-markdown` 把我刚才整理的这份清单写成一篇 Obsidian 笔记，顺手配一个 `.base` 检索表方便我按标签筛选。
> ```

### 1.2.3. 一键画 Excalidraw 手绘图 / Mermaid 图 / 本地语义检索（`excalidraw-diagram` / `mermaid-visualizer` / `qmd`）

```text
请用 `[excalidraw-diagram / mermaid-visualizer / qmd]` 技能：
- 输入内容或搜索问题：[要画成图的文字/流程说明，或想在 Obsidian 里查的历史决策/人物/笔记关键词]
- 输出要求：[生成 Obsidian `.md` 或标准 `.excalidraw` 手绘图 / 输出防报错 Mermaid 图并嵌入笔记 / 先用 QMD 返回相关片段再按需读全文]
```

### 1.2.4. 网页干净剪藏 / 把资料变成互动学习库（`defuddle` / `tutor-setup` / `tutor`）

```text
请用 `[defuddle / tutor-setup / tutor]` 技能：
- 输入源：[网页链接 / PDF 或笔记路径]
- 保存到 Obsidian 的位置：[目标路径]
- 要求：[去掉广告只留干净正文 / 做成带章节和测验题的 StudyVault 学习笔记]
```

---

## 1.3. `ocr`（4 个）

> [!info] 这一类管什么？
> 专啃 PDF 和扫描件：公式表格复杂件用 `mineru`，Word/PPT/图片混合用 `docling`，普通文字提取用 `local-pdf-extraction`，在几十篇本地文档里精准查出处用 `mineru-document-explorer`。

```text
请用 `[mineru / docling / local-pdf-extraction / mineru-document-explorer]` 技能帮我处理文档：
- 文件或目录：[本地路径]
- 我想拿到什么：[完整 Markdown 还原（保留公式表格） / 精准回答某个问题并标出第几页]
```

---

## 1.4. `documents`（8 个）

> [!info] 这一类管什么？
> 日常办公、画图与文本去 AI 味：Word（`docx`）、Excel（`xlsx`）、架构流程图（`drawio`）、中文思维导图（`mindmap-zh`）、模板渲染（`knap`）、arXiv 论文一键拆解（`paper-analysis-assistant`）、通用写作去 AI 味（`unslop-writing`，来自 `theclaymethod/unslop`）、中文学术论文降 AIGC 检测率（`humanizer-zh-academic`）。

### 1.4.1. 画架构图 / 流程图 / 中文思维导图（`drawio` / `mindmap-zh`）

```text
请用 `[drawio / mindmap-zh]` 技能帮我把下面的内容画成图：
- 内容来源：[文件路径 / 网页链接 / 下面这段说明]
- 图表要求：[架构图/泳道图（输出 `.drawio` + 高清图） / 3~4 级中文交互思维导图（`.html`）]
要求一眼能看懂层次，文字精简不堆砌。
```

### 1.4.2. 处理 Word / Excel / 论文精读（`docx` / `xlsx` / `paper-analysis-assistant`）

```text
请用 `[docx / xlsx / paper-analysis-assistant]` 技能：
- 输入文件或 arXiv 编号：[路径或编号]
- 具体要求：[按模板生成或润色 Word / 清洗数据并配公式图表输出 Excel / 生成论文大白话总结、播客脚本与交互网页]
```

### 1.4.3. 通用文章去 AI 味 / 中文学术论文降 AIGC 率（`unslop-writing` / `humanizer-zh-academic`）

> [!tip] 防混淆分流
> - **前端/网页 UI 去 AI 味** → 走 `frontend-ui/skills/unslop`（见 1.6.1）
> - **通用文案/博客/英文写作去 AI 味** → 走 `documents/skills/unslop-writing`（支持 `cleanup` 审查、`rewrite` 改写、`teach` 学个人文风、`mimic` 模仿文风）
> - **中文学术论文/实验报告降 AIGC 检测率** → 走 `documents/skills/humanizer-zh-academic`

```text
请用 `[unslop-writing / humanizer-zh-academic]` 技能帮我去除文本中的 AI 写作痕迹：
- 待处理文本或文件路径：[粘贴文本或本地文件路径]
- 目标场景与模式：[通用文章/技术文档（cleanup 仅审查 / rewrite 改写 / mimic 模仿文风） / 中文学术论文降 AIGC 检测率（保留事实、数据与引用不变）]
请先指出最明显的几处 AI 痕迹，再给出自然、克制的改写版本。
```

---

## 1.5. `nas-zspace`（11 个）

> [!info] 这一类管什么？
> 拯救极空间 NAS 和乱七八糟的硬盘目录：先体检（`nas-report`），再按需查重（`dedup-finder`）、清下载（`download-cleaner`）、分门别类（`file-sorter` / `photo-organizer` / `music-organizer` / `work-organizer` / `portfolio-organizer`）、查备份（`backup-auditor`）、直接操作极空间（`zspace-nas` / `zspace-nas-agent-toolkit`）。

```text
请用 `[nas-report / dedup-finder / download-cleaner / photo-organizer / work-organizer / zspace-nas]` 技能帮我整理文件：
- 目标目录：[NAS 路径或本机路径]
- 安全原则：**先只扫描出方案（Dry-run）**，给我看“打算删/移哪些文件、能腾出多少空间”，我点头后再真正动手。
```

> [!example]- 点我展开极简实操示例
> ```text
> 先用 `nas-report` 扫一下我的下载盘，用大白话告诉我空间都被谁占了，再推荐下一步该用哪个整理技能。
> ```

---

## 1.6. `frontend-ui`（8 个）

> [!info] 这一类管什么？
> 让网页更好看、更快、更稳：治“AI 模板味”用 `unslop` + `frontend-design` + `ui-ux-pro-max`；用最新浏览器原生能力用 `modern-web-guidance`；画炫酷可交互技术剖面图用 `anatomy`；React 性能优化用 `react-best-practices`；组件库用 `shadcn`；自动打开浏览器点测网页用 `webapp-testing`。

### 1.6.1. 界面去“AI 味”翻新（`unslop` + `frontend-design`）

```text
请用 `unslop` 和 `frontend-design` 帮我改造这个页面，去掉廉价的“AI 模板味”：
- 页面路径：[文件或组件路径]
- 我想要的质感：[例如：清爽克制、像专业工具而不是花哨宣传页，不要紫色渐变、不要无意义发光和满屏 Emoji]
先告诉我当前页面最土的 3 个地方，再直接改干净。
```

### 1.6.2. 用现代原生 Web 能力 / 画交互式等距技术插画（`modern-web-guidance` / `anatomy`）

```text
请用 `[modern-web-guidance / anatomy]` 技能：
- 需求或技术概念：[例如：重构弹窗和下拉菜单（优先用原生 Popover / CSS 锚点定位） / 把“消息队列背压机制”画成可交互的等距机械剖面插画]
请输出可直接运行的清爽代码，并附简短说明。
```

---

## 1.7. `stitch`（16 个）

> [!info] 这一类管什么？
> Google 官方 Stitch 全家桶，分三步走：
> 1. **把想法变清晰**：`enhance-prompt`（润色提示词）、`taste-design` / `design-md`（定高级视觉规范）、`site-md`（定整站结构）
> 2. **出稿与反向同步**：`generate-design`（生成/改图）、`manage-design-system`（管设计系统）、`code-to-design` / `extract-static-html` / `upload-to-stitch`（把现有网页倒回 Stitch）
> 3. **导出落地代码或视频**：`react-components`、`react-vite-dashboard`、`react-native`、`shadcn-ui`、`stitch-loop`（循环建站）、`remotion`（做演示视频）

```text
请按 Google Stitch 流程帮我完成从设计到落地：
- 我的目标：[从零出设计稿（`enhance-prompt` → `taste-design` → `generate-design`） / 把已有 Stitch 设计转成 React 或 Dashboard 代码 / 用 `remotion` 生成产品演示视频]
- 页面说明或 Stitch 项目 ID：[一句话描述页面功能，或填 Project/Screen ID]
请先确认设计规范（`DESIGN.md`）再动手生成或写代码。
```

> [!example]- 点我展开极简实操示例
> ```text
> 请用 Stitch 的 `enhance-prompt`、`taste-design` 和 `generate-design`，帮我设计一个清爽浅色风的个人 AI 任务看板首页，出 2 个排版方案对比。
> ```

---

## 1.8. `patent`（4 个）

> [!info] 这一类管什么？
> 写专利、查重与分析竞争格局：中国专利全流程用 `patent-disclosure-skill`，现有技术检索与 FTO 筛查用 `patent`，美国专利权利要求合规体检用 `patent-claims-analyzer`，看行业专利态势用 `read-patent-landscape`。

```text
请用 `[patent-disclosure-skill / patent / patent-claims-analyzer / read-patent-landscape]` 技能协助我：
- 当前要做的事：[挖掘技术交底书专利点 / 现有技术查新与对比 / 辅助答复审查意见 OA / 分析竞争对手专利布局]
- 输入资料：[技术方案文档、代码目录或审查意见路径]
请先用大白话提炼核心创新点（技术问题 → 手段 → 效果），再输出正式专利文档。
```
