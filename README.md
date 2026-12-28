# 个人 AI Skills 技能库（插件化分级版）

这是一个把常用 AI 技能（Skills）按用途分门别类整理好的仓库，**一共 9 个大类、107 个技能**。  
每个大类都已经做成了标准的 **Antigravity 插件（Plugin）** 结构（里面有 `plugin.json` 和 `skills/`），既可以一整套全装，也可以按项目需要只挑某几类来用。

---

## 一、仓库结构长啥样？

```text
skills/
├── ai-workflow/      # 1. AI 协作、提示词、安全审计与工程流程（11 个）
├── matt-pocock/      # 2. Matt Pocock 研发方法论全家桶（36 个）
├── obsidian/         # 3. Obsidian 笔记、画布、长期记忆与学习库（11 个）
├── ocr/              # 4. PDF 解析与 OCR 文字识别（4 个）
├── documents/        # 5. Word/Excel/流程图/思维导图/论文（6 个）
├── nas-zspace/       # 6. 极空间 NAS 与文件整理（11 个）
├── frontend-ui/      # 7. 前端开发、UI 设计、交互插画与网页测试（8 个）
├── patent/           # 8. 专利检索、分析与交底书（4 个）
├── stitch/           # 9. Google Stitch 设计系统与代码生成套件（16 个）
├── plugins.json      # Antigravity 插件总清单（一次性引入全部 9 类）
├── skills.json       # 兼容旧版：按目录直接扫描全部 107 个技能
├── upstream.json     # 上游开源仓库映射表（用于自动同步更新）
└── scripts/          # 上游巡检同步脚本（配合 GitHub Actions 每日提 PR）
```

---

## 二、9 个分类目录 & 107 个技能大白话清单

### 1. `ai-workflow/` —— AI 协作、提示词、安全审计与工程流程（11 个）
> 管“AI 怎么干活、怎么拆任务、怎么查 Bug、怎么写测试计划”的总控与流程工具。

| 技能名 | 大白话说明（它是干嘛的） |
| :--- | :--- |
| `matt-prompt-router` | **【自研全局总控路由】** 内置 Matt-Skills、MCPHub（8 服务/167 工具）与 GitHub Skills 全分类三套提示词速查库，自动匹配模板、预填上下文并按安全护栏自动调度对应 Skill 或 MCP 工具 |
| `task-relay-planner` | **【自研多 Agent 派单】** 让 AGY 当总策划和审核官，通过 `task-relay-mcp` 把任务拆好派给 `muse.ai` 去干，干完再验收或打回返工 |
| `tencent-cloud-server-ops` | **【自研腾讯云运维】** 通过腾讯云官方 MCP（CVM/TAT）与 `tccli` 管理 CVM / 轻量应用服务器，支持免 SSH 远程执行命令与安全防误操作护栏 |
| wedding-release | **【自研项目专属发布（手动限定）】** 绑定 LITMIC188/Wedding 身份守卫：本地构建 → 双端实机截图人工审核 → 推送监听 CI → 轻量机 sudo -u ubuntu 拉取重建并验活 |
| `prompt-optimizer` | 帮你把写得比较糙的提示词改写、补全上下文，变成高质量指令 |
| `writing-plans` | 遇到多步骤复杂开发任务时，先写清楚分步实施计划再动手写代码 |
| `systematic-debugging` | 遇到 Bug 或测试报错先别瞎猜，按系统化排错步骤定位根因 |
| `testing-strategy` | 帮你设计测试策略（测什么、怎么测、用单测还是集成测试） |
| `sdlc-requirements-traceability` | 建立和审计“需求 → 设计 → 任务 → 代码 → 测试”的全链路追踪关系（RTM） |
| `fmea-analysis` | 做失效模式与影响分析（FMEA），提前排查系统或流程里可能出事的风险点 |
| `security-audit` | Cloudflare 开源代码安全审计框架：支持全库分片审查、PR Diff 审查与六阶段深度安全验证 |

---

### 2. `matt-pocock/` —— Matt Pocock 研发方法论全家桶（36 个）
> 著名开发者 Matt Pocock 开源的一整套 AI 编程、需求澄清、重构与写作工作流。

| 技能名 | 大白话说明（它是干嘛的） |
| :--- | :--- |
| `ask-matt` | 导航员：不知道当前该用 Matt 系列哪个技能时，问它就对了 |
| `setup-matt-pocock-skills` | 初始化向导：首次在一个仓库里用 Matt 流程前，帮你配好 Issue 追踪和文档目录 |
| `grill-with-docs` | **需求深挖（带存档）**：在代码仓库里连续追问你的想法，顺手帮你把术语表（`GLOSSARY.md`）和架构决策（ADR）写下来 |
| `grill-me` | **需求深挖（不改文件）**：纯头脑风暴、打磨方案，不在本地建文件 |
| `grilling` | 底层追问引擎：一轮轮向你提问、做压力测试的核心方法 |
| `wait-what` | “等下我没听懂”：AI 讲得太绕或术语太多时，叫它停下来用大白话重讲 |
| `to-questionnaire` | 需要问同事或业务方拿决策时，帮你把缺口整理成一份清晰问卷 |
| `wayfinder` | **超大项目探路**：项目大到一次聊不完时，先画“决策地图”，一个一个工单把迷雾扫清 |
| `triage` | Issue 分诊台：把外部提交的 Bug、需求分类、查重、验真并打标签 |
| `to-spec` | 把前面聊透的需求直接浓缩成一份正式规格说明书（Spec） |
| `to-tickets` | 把一份大 Spec 拆成一个个端到端可运行、带前后依赖关系的“垂直切片工单” |
| `implement` | 照着单个工单或需求，按 TDD 写完代码、跑完测试并自我审查 |
| `implement-spec` | 并发总包工：照着 `to-tickets` 拆好的任务图，派多个子代理并行把整份 Spec 做完 |
| `tdd` | 测试驱动开发：先写失败测试，再写最少代码让它变绿，最后重构 |
| `code-review` | 代码审查：从代码规范和 Spec 符合度两个维度审视改动 |
| `pr` | 帮你写出清晰、有重点、带前后验证证据的 Pull Request 描述 |
| `diagnosing-bugs` | 疑难杂症排查：先造出稳定复现的失败命令，再定位并加回归测试 |
| `domain-modeling` | 统一项目术语：梳理业务名词，防止同一个词在不同代码里意思打架 |
| `codebase-design` | 深模块设计词典：教你把复杂逻辑藏在简单接口后面 |
| `improve-codebase-architecture` | 扫描代码库里“接口太碎、改一处动全身”的浅模块，出可视化报告并帮你重构 |
| `setup-ts-deep-modules` | 给 TypeScript 项目配上 `dependency-cruiser`，硬性禁止跨模块乱引用内部文件 |
| `migrate-to-shoehorn` | 把测试代码里偷懒用的 `as` 类型断言迁移成更安全的 `@total-typescript/shoehorn` |
| `setup-pre-commit` | 一键配置 Husky + lint-staged + Prettier + 类型检查的提交前拦截 |
| `scaffold-exercises` | 批量生成编程练习题的目录结构（题目、答案、解析并过 Lint） |
| `prototype` | 快速做个一次性小原型，用来验证某个交互或状态设计到底行不行 |
| `research` | 派后台代理去查一手资料，整理成带引用出处的 Markdown 调研报告 |
| `retro` | 工程复盘：做完一波开发后回顾踩过的坑，反过来升级你的规则和工具环境 |
| `handoff` | 打包一份脱敏的进度交接单，方便切去新目录、换工具或转交别人继续做 |
| `chief-of-staff` | “参谋长”模式：主会话只负责拍板和管 Wiki 记忆，重活全派给子代理 |
| `loop-me` | 通过访谈把你每周/每天重复做的机械活，沉淀成自动化执行规范 |
| `wizard` | 遇到必须人工点网页/填密钥的步骤时，生成交互式引导脚本一步步带你走完 |
| `teach` | 私人教室模式：在指定目录里建课程和测验，分节带你学一个新概念 |
| `writing-for-agents` | 教你如何写出 AI 最容易看懂、不浪费 Token 的 `SKILL.md` 和 `AGENTS.md` |
| `writing-fragments` | 写文章前先把脑子里的灵感碎片全挖出来存好（先不列大纲） |
| `writing-shape` | 把零散素材一段一段打磨成逻辑严密的正式文章 |
| `writing-beats` | 像讲故事/文字冒险一样，按“一拍一拍”的节奏组装教程或文章 |

---

### 3. `obsidian/` —— Obsidian 笔记、画布、长期记忆与学习库（11 个）
> 专门读写、管理 Obsidian 知识库、长期记忆工作流、画图与辅助学习的工具。

| 技能名 | 大白话说明（它是干嘛的） |
| :--- | :--- |
| `obsidian-cli` | 通过官方 Obsidian CLI 直接读写、搜索、管理本地笔记、任务和属性 |
| `obsidian-markdown` | 按 Obsidian 专有语法写笔记（双链 `[[xxx]]`、Callout 折叠块、YAML 属性等） |
| `obsidian-bases` | 创建和编辑 Obsidian Bases（`.base` 数据库视图、筛选、公式和汇总） |
| `json-canvas` | 创建和编辑 Obsidian 白板画布文件（`.canvas` 节点、连线、分组） |
| `excalidraw-diagram` | 将文字内容一键生成 Obsidian `.md`、标准 `.excalidraw` 或带动画顺序的手绘风格图表 |
| `mermaid-visualizer` | 将文字内容转化为专业 Mermaid 流程图/架构图/时序图，内置防语法报错校验 |
| `qmd` | 基于 QMD 对 Obsidian 知识库执行本地语义检索，先搜片段再读全文，极省 Token |
| `obsidian-mind` | **【Obsidian 长期记忆工作流】** 内置 20 个 `om-*` 命令，支持早间启动、头脑转储、1:1 准备、周复盘与知识库体检 |
| `defuddle` | 把网页正文干净地抓取成 Markdown（去掉广告和侧边栏杂音） |
| `tutor` | 在 Obsidian StudyVault 学习库里带你做交互式测验、查漏补缺 |
| `tutor-setup` | 把 PDF、网页或文本资料自动转化成一套 Obsidian StudyVault 学习笔记库 |

---

### 4. `ocr/` —— PDF 解析与 OCR 文字识别（4 个）
> 用来啃 PDF、扫描件、论文和复杂排版文档的技能。

| 技能名 | 大白话说明（它是干嘛的） |
| :--- | :--- |
| `mineru` | 用 MinerU 高精度解析 PDF / 扫描件（公式、表格、双栏排版都能还原成 Markdown） |
| `mineru-document-explorer` | 基于 MinerU 的本地文档知识库检索引擎，支持在大量文档里精准查找并引用出处 |
| `docling` | 用 Docling 解析 PDF、Word、PPT、图片等多种文档格式 |
| `local-pdf-extraction` | 轻量级本地 PDF 文本提取助手（自动调用 `pdftotext` / `pypdf` / `PyMuPDF` 等） |

---

### 5. `documents/` —— 文档处理、图表、论文与写作去 AI 味（8 个）
> 日常办公文档、表格、画图、学术论文处理，以及通用文本/中文学术写作去 AI 味。

| 技能名 | 大白话说明（它是干嘛的） |
| :--- | :--- |
| `docx` | 读写、创建和编辑 Word 文档（`.docx`）及套用模板 |
| `xlsx` | 创建、读取、清洗和分析 Excel 表格（`.xlsx`）及公式图表 |
| `drawio` | 用纯文本/YAML 工作流生成、修改和导出 draw.io 架构图、流程图、网络拓扑图 |
| `mindmap-zh` | 把文件、网页或一段话一键生成可交互的 Markmap 思维导图（中文版） |
| `knap` | 用 Knap 模板引擎把结构化数据渲染成规范的 Markdown 文档 |
| `paper-analysis-assistant` | 一键下载 arXiv 论文，自动生成词频分析、双人播客脚本、交互网页、PPT 与总结图 |
| `unslop-writing` | 通用文章/文案去 AI 味（来自 `theclaymethod/unslop`，支持 `cleanup`/`rewrite`/`teach`/`mimic`，已重命名以区别于前端 `unslop`） |
| `humanizer-zh-academic` | 中文学术论文/毕业论文降 AIGC 检测率与去 AI 机器腔专项润色技能（保留事实、数据与引用） |

---

### 6. `nas-zspace/` —— 极空间 NAS 与文件整理（11 个）
> 专门管理极空间（ZSpace）NAS 和拯救“乱七八糟磁盘目录”的整理工具。

| 技能名 | 大白话说明（它是干嘛的） |
| :--- | :--- |
| `zspace-nas` | 通过 `zspace-cli` 对极空间 NAS 做文件列举、重命名、移动、复制、搜索等操作 |
| `zspace-nas-agent-toolkit` | 极空间全功能工具箱（含相册、影视库、下载、Docker、系统状态与安全管理） |
| `nas-report` | NAS 整体存储体检：扫描看看空间都被谁占了、冷热数据分布，并推荐该用哪个整理技能 |
| `backup-auditor` | 备份体检：查备份是不是最新的、有没有挂掉的备份任务或空备份 |
| `dedup-finder` | 精准查重：用“文件大小 → 头部 64KB → 全量哈希”三级指纹找重复文件，防止误删 |
| `download-cleaner` | 清理下载目录：把未完成残留、种子、安装包、压缩包和已下完的视频分类分诊 |
| `file-sorter` | 杂乱目录救星：把混在一堆的图纸、文档、图片按类型自动分类归档 |
| `music-organizer` | 整理音乐库：去水印、补封面和编号，按“歌手 / 专辑 / 曲目”整理 |
| `photo-organizer` | 整理照片和视频：按日期归档手机备份、微信图片、截图，并挑出多余连拍 |
| `portfolio-organizer` | 整理设计作品集：拆分源文件与成品、清理体积过大的旧版本工程文件 |
| `work-organizer` | 整理办公目录：清理“最终版/final/副本”混乱命名，按项目或年份归档 |

---

### 7. `frontend-ui/` —— 前端开发、UI 设计、交互插画与网页测试（8 个）
> 做网页、选组件、调 UI 审美、采用现代 Web 标准、绘制交互式等距技术插画与自动化测试网页。

| 技能名 | 大白话说明（它是干嘛的） |
| :--- | :--- |
| `frontend-design` | 提升前端审美，避免做出千篇一律的“AI 模板味”界面 |
| `ui-ux-pro-max` | 全方位 UI/UX 设计智能库（配色、字体、布局、多端交互规范） |
| `unslop` | 专治“AI 模板味/vibecoded”界面，清理廉价发光、紫色渐变与堆砌文案，打磨成克制的专业 UI |
| `modern-web-guidance` | Google Chrome 联合 MDN 等团队维护的现代 Web 平台最佳实践（269 项现代 HTML/CSS/JS 原生特性） |
| `anatomy` | 把技术概念转化为交互式等距机械剖面插画（纯 SVG + WebGL 着色器 + 动态 3D 效果） |
| `react-best-practices` | Vercel 出品的 React / Next.js 性能优化宝典（40+ 条消除请求瀑布与包体积优化规则） |
| `shadcn` | 管理 shadcn/ui 组件库（搜索、安装、定制样式与排错） |
| `webapp-testing` | 用 Playwright 自动打开本地网页点一点、测功能、抓报错和截图验证 |

---

### 8. `patent/` —— 专利检索、分析与交底书（4 个）
> 写专利交底书、查现有技术、做 FTO 风险筛查和审查分析。

| 技能名 | 大白话说明（它是干嘛的） |
| :--- | :--- |
| `patent` | 综合专利研究：现有技术检索、权利要求逐要素对比、专利地图与 FTO 初步筛查 |
| `patent-disclosure-skill` | 中国专利全流程助手：挖掘专利点、写交底书、改写申请四件套、查公布公告、辅助答复审查意见 |
| `patent-claims-analyzer` | 美国专利权利要求合规检查（自动排查 35 USC 112(b) 先前基础与表述歧义） |
| `read-patent-landscape` | 读一批专利族数据，分析竞争格局（集中度 HHI/CR4、申请趋势、技术空白点） |

---

### 9. `stitch/` —— Google Stitch 设计系统与代码生成套件（16 个）
> 来自官方 `google-labs-code/stitch-skills`，覆盖“提示词增强 → Stitch 界面生成/设计系统管理 → React / RN / Dashboard / Remotion 代码导出”全链路。

| 技能名 | 大白话说明（它是干嘛的） |
| :--- | :--- |
| `generate-design` | 通过 Stitch MCP 从文本或参考图生成新界面、按设计 Token 编辑界面并输出多版本变体 |
| `code-to-design` | 把现有前端代码（Vite/React/Vue/Angular）提取为静态 HTML 与设计系统并反向导入 Stitch |
| `extract-static-html` | 从已构建的 Web 应用或 React 组件提取内联 CSS/图片的自包含静态 HTML |
| `extract-design-md` | 从现有项目或设计稿中提取并生成结构化的 `DESIGN.md` 设计规范 |
| `manage-design-system` | 通过 Stitch MCP 创建、更新、检索并将 Design System 应用到具体界面 |
| `upload-to-stitch` | 将本地图片、原型稿、静态 HTML 或设计文档上传到 Stitch 项目 |
| `react-components` | 将 Stitch 设计稿转化为模块化 Vite + React 组件，或同步更新既有组件 |
| `react-native` | 将 Stitch HTML 设计稿转化为 React Native（StyleSheet）原生组件 |
| `react-vite-dashboard` | 将 Stitch 设计稿转化为生产级 React + Vite 仪表盘（含 TanStack Query 与设计 Token） |
| `shadcn-ui` | 结合 Stitch 工作流集成与定制 shadcn/ui 组件库的专项指南 |
| `remotion` | 基于 Stitch 项目用 Remotion 自动生成带转场、缩放与字幕的产品演示视频 |
| `design-md` | 分析 Stitch 项目并沉淀为语义化的 `DESIGN.md` 设计系统文档 |
| `site-md` | 将项目需求与页面架构汇总为 Stitch Build Loop 使用的 `SITE.md` 站点宪章 |
| `enhance-prompt` | 把模糊的 UI 想法润色为 Stitch 优化提示词，补齐 UI/UX 关键词与设计上下文 |
| `stitch-loop` | 用自主接力循环（baton-passing loop）在 Stitch 中持续迭代构建完整网站 |
| `taste-design` | 为 Google Stitch 生成高审美、去模板化的 `DESIGN.md`（严格字体与视觉规范） |

---

## 三、各平台安装方案（Antigravity / Claude Code / Codex / Cursor）

### 零动手：直接发给 AI 帮你自动安装（复制即用）

如果你懒得自己敲命令，直接把下面对应的一段话**发给你的 AI 助手**，让它自己帮你克隆并配置好全局环境：

#### 发给本机 Antigravity（AGY）的一键安装口令
```text
请帮我全局安装 https://github.com/LITMIC188/skills.git 里的全部插件：
1. 将仓库克隆到我本机的 ~/code/skills（如果目录已存在则执行 git pull 更新到最新 main）；
2. 读取或更新我本机的 ~/.gemini/config/plugins.json，在 inherits 中接入 ~/code/skills/plugins.json（保留原有其他配置，不要直接覆盖）；
3. 核对 9 个分类插件（ai-workflow、matt-pocock、obsidian、ocr、documents、nas-zspace、frontend-ui、patent、stitch）和 SKILL.md 是否完整可用，最后告诉我怎么按需禁用暂时不用的插件。
```

#### 发给本机 Claude Code / Codex / Cursor 的一键安装口令
```text
请帮我全局安装 https://github.com/LITMIC188/skills.git 里的全部 Skills：
1. 将仓库克隆到我本机的 ~/code/skills（如果已存在则 git pull 更新）；
2. 把 ~/code/skills/*/skills/* 下的所有技能目录软链接到你当前客户端的全局 skills 目录（Claude Code 为 ~/.claude/skills/，Codex 为 ~/.codex/skills/，Cursor 为 ~/.cursor/skills/）；
3. 统计并确认全部 106 个技能都已正确链接、可被自动发现。
```

#### 发给 AI 挂载到当前项目（Git Submodule）的口令
```text
请帮我把 https://github.com/LITMIC188/skills.git 以 Git Submodule 方式挂载到当前项目的 .agents/plugins 目录，提交变更；如果是 Codex/Cursor 项目，再把需要启用的分类技能软链接到 .agents/skills/。
```

---

> [!NOTE] 手动安装先看懂一条核心原则
> Antigravity 可以直接识别本仓库的 **Plugin 插件结构**（`<分类>/plugin.json` + `<分类>/skills/<技能>`）；  
> 而 **Claude Code / Codex / Cursor** 默认只扫一层 `<技能名>/SKILL.md`。所以跨平台最省心的做法是：**把本仓库克隆到一个固定位置，再用一行命令把 9 个分类里的技能“软链接”过去**（软链接不占双份空间，`git pull` 后全平台同步更新）。

### 第 0 步：先找个固定目录把仓库拉下来

**macOS / Linux：**
```bash
git clone https://github.com/LITMIC188/skills.git ~/code/skills
```

**Windows (PowerShell)：**
```powershell
git clone https://github.com/LITMIC188/skills.git "$HOME\code\skills"
```

---

### 方案 A：Antigravity（AGY）—— 原生插件接入（最推荐）

**方式 1：全局生效（所有项目自动加载全部 9 个插件）**  
编辑本机 `~/.gemini/config/plugins.json`（Windows 在 `C:\Users\<你的用户名>\.gemini\config\plugins.json`）：
```json
{
  "inherits": [
    {
      "path": "~/code/skills/plugins.json"
    }
  ]
}
```
> 如果某个插件暂时用不上（例如 `patent`），可以在 `~/.gemini/config/config.json` 里关掉：
> `{"plugins": {"patent": {"enabled": false}}}`

**方式 2：只装某几个分类插件（通过 `agy` CLI）**
```bash
# 示例：只装 ai-workflow 和 obsidian
agy plugin install ~/code/skills/ai-workflow
agy plugin install ~/code/skills/obsidian
```

---

### 方案 B：Claude Code 安装方案

Claude Code 支持全局目录 `~/.claude/skills/`（也支持在启动时用 `--plugin-dir` 加载单个插件）。

**1. 一次性把全部 106 个技能软链接到全局（macOS / Linux）：**
```bash
mkdir -p ~/.claude/skills
for d in ~/code/skills/*/skills/*/; do
  ln -sfn "${d%/}" ~/.claude/skills/"$(basename "${d%/}")"
done
```

**2. Windows (管理员 PowerShell 或开启了开发者模式)：**
```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Get-ChildItem "$HOME\code\skills\*\skills\*" -Directory | ForEach-Object {
  $target = Join-Path "$HOME\.claude\skills" $_.Name
  if (Test-Path $target) { Remove-Item $target -Recurse -Force }
  New-Item -ItemType SymbolicLink -Path $target -Target $_.FullName | Out-Null
}
```

**3. 只临时挂载某一个分类插件启动：**
```bash
claude --plugin-dir ~/code/skills/matt-pocock
```

---

### 方案 C：OpenAI Codex CLI 安装方案

Codex CLI 默认从 `~/.codex/skills/`（全局）或项目下的 `.agents/skills/` 加载技能。

**macOS / Linux 一键软链接到 `~/.codex/skills/`：**
```bash
mkdir -p ~/.codex/skills
for d in ~/code/skills/*/skills/*/; do
  ln -sfn "${d%/}" ~/.codex/skills/"$(basename "${d%/}")"
done
```

**Windows (PowerShell)：**
```powershell
New-Item -ItemType Directory -Force "$HOME\.codex\skills" | Out-Null
Get-ChildItem "$HOME\code\skills\*\skills\*" -Directory | ForEach-Object {
  $target = Join-Path "$HOME\.codex\skills" $_.Name
  if (Test-Path $target) { Remove-Item $target -Recurse -Force }
  New-Item -ItemType SymbolicLink -Path $target -Target $_.FullName | Out-Null
}
```

---

### 方案 D：Cursor / Windsurf 安装方案

Cursor 支持全局 `~/.cursor/skills/` 或项目级 `.agents/skills/`：

```bash
# macOS / Linux 全局安装到 Cursor
mkdir -p ~/.cursor/skills
for d in ~/code/skills/*/skills/*/; do
  ln -sfn "${d%/}" ~/.cursor/skills/"$(basename "${d%/}")"
done
```

---

## 四、怎么 Git Submodule 到别的仓库与本地项目？

使用 **Git Submodule** 的好处是：业务仓库里**不会复制一份技能文件**，只存一个指向本仓库的指针，既干净又能随时同步最新技能。

### 1. 给新项目挂载本仓库（以 Antigravity 插件模式为例）
在你的目标项目根目录执行：
```bash
git submodule add https://github.com/LITMIC188/skills.git .agents/plugins
git commit -m "chore: mount LITMIC188/skills plugins as submodule"
git push
```
> 挂载到 `.agents/plugins` 后，Antigravity 打开该项目时会自动识别里面的 9 个插件（云端和本机都能直接用）。

### 2. 在其他电脑拉取已经挂好 Submodule 的项目
如果直接 `git clone`，`.agents/plugins` 目录默认是空的，记得加 `--recursive`：
```bash
# 新克隆项目时：
git clone --recursive https://github.com/<你的用户名>/<你的项目>.git

# 如果已经克隆了项目、发现 .agents/plugins 是空的，补跑这句：
git submodule update --init --recursive
```

### 3. 日常更新项目里的 Skills 到最新版本
当本仓库（`LITMIC188/skills`）合并了上游更新后，在业务项目根目录运行：
```bash
git submodule update --remote .agents/plugins
git add .agents/plugins
git commit -m "chore: update skills submodule"
```

### 4. 如果目标项目用的是 Codex / Cursor（只扫 `.agents/skills`）
如果某个项目只用 Codex 或 Cursor，可以同样把 Submodule 挂到 `.agents/plugins`，或者在项目根目录建一个软链接指向你想启用的分类：
```bash
# 示例：只把 ai-workflow 和 frontend-ui 的技能暴露给当前项目的 .agents/skills
mkdir -p .agents/skills
for d in .agents/plugins/ai-workflow/skills/*/ .agents/plugins/frontend-ui/skills/*/; do
  ln -sfn "../../${d%/}" ".agents/skills/$(basename "${d%/}")"
done
```

---

## 五、上游自动镜像更新说明

本仓库已配置 GitHub Actions（[.github/workflows/sync-upstream.yml](.github/workflows/sync-upstream.yml)）：
- 每天北京时间 `10:00` 自动检查 [upstream.json](upstream.json) 中登记的 15 个上游开源仓库；
- 有更新时会自动提 Pull Request 到 `main`，审核点一下 Merge 即可完成同步；
- 自研技能（如 `matt-prompt-router`、`task-relay-planner`、`tencent-cloud-server-ops`）已列入 `protected` 保护名单，不会被上游覆盖。

---

## 六、安全合规与定期扫描说明

本仓库定期使用 NVIDIA [SkillSpector](https://github.com/NVIDIA/SkillSpector) 对全部分类技能进行静态安全体检（提示词注入、敏感凭证访问、危险命令与依赖 CVE）：

- **最近一次全库体检**：2026-12-10（覆盖全部 9 个分类 / 102 个技能），未发现恶意后门或提示词投毒；
- **依赖漏洞治理**：已通过 `npm audit fix --package-lock-only` 修复 `documents/skills/mindmap-zh` 中的高危依赖 CVE（`markdown-it`、`undici`、`hono`）；
- **日常准入建议**：新增第三方技能前，建议先运行 `skillspector scan <目标路径或GitHub URL> --no-llm` 做基线体检。
