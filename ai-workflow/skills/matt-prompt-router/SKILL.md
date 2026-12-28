---
name: matt-prompt-router
description: >-
  全局总控路由、提示词模板引导与 MCP/Skills 自动调度技能。当用户提及或要求调用任意
  Matt Skills（如 ask-matt、setup-matt-pocock-skills、grill-with-docs、grill-me、wait-what、
  to-questionnaire、wayfinder、triage、to-spec、to-tickets、implement、implement-spec、
  improve-codebase-architecture、setup-ts-deep-modules、loop-me、retro、handoff、
  claude-handoff、chief-of-staff、teach、writing-fragments、writing-shape、writing-beats、
  software-factory、tdd、code-review）、task-relay-planner、MCPHub 外部工具
  （task-relay-mcp、wechat-notify-mcp、qq-email、lighthouse-mcp-server、tencent-cvm/tat、
  github、skillspector），或 GitHub Skills 全分类技能（ai-workflow、obsidian、ocr、
  documents/写作去AI味/unslop-writing/论文降AIGC/humanizer-zh-academic、nas-zspace、
  frontend-ui/前端去AI模板味/unslop、stitch、patent），或面对复杂任务不确定该调哪个技能/MCP 时触发。
  负责自动匹配内置三套提示词速查库、智能预填上下文，并通过本地或 GitHub MCP 远程直读执行对应子技能 SKILL.md 或 MCP 工具。
---

# Matt Prompt Router（全局总控路由 · 提示词与 MCP 自动调度）

本技能将 Obsidian 中的三套核心提示词速查库内化为跨设备（云端 + 本机零依赖）可直接读取的参考资料，统一调度 **Matt Skills**、**GitHub Skills 全分类（9 大类 / 107 技能）** 与 **MCPHub 外部工具（8 服务 / 167 工具）**：

1. **研发方法论专册**：[references/prompt-cheatsheet.md](./references/prompt-cheatsheet.md)（Matt Skills + `task-relay-planner`）
2. **MCPHub 外部工具速查库**：[references/mcphub-prompt-cheatsheet.md](./references/mcphub-prompt-cheatsheet.md)（微信、QQ 邮箱、腾讯云轻量/CVM/TAT、GitHub、派单、SkillSpector）
3. **GitHub Skills 全分类速查库**：[references/github-skills-prompt-cheatsheet.md](./references/github-skills-prompt-cheatsheet.md)（安全审计、Obsidian、OCR、文档画图、NAS、前端去 AI 味、Stitch、专利）

---

## 一、三路自动分流路由表

当用户提出需求（无论是否点名技能或 MCP），先按此表定位对应速查库与执行目标：

| 路由路线 | 适用场景（大白话） | 对应内置速查库 | 自动调用目标 |
| :--- | :--- | :--- | :--- |
| **路线 A：MCPHub（AI 的手脚）** | 派单给 `muse.ai`、发微信、查/发 QQ 邮件、查上海轻量服务器或 CVM/TAT、查 GitHub、安装前安全扫毒 | [mcphub-prompt-cheatsheet.md](./references/mcphub-prompt-cheatsheet.md) | 直接调用 `mcphub` 对应 MCP 工具（`task-relay-mcp-*`、`wechat-notify-mcp-*`、`qq-email-*`、`lighthouse-mcp-server-*`、`tencent-cvm-*`、`tencent-tat-*`、`github-*`、`skillspector-*`） |
| **路线 B：GitHub Skills（专业干活手册）** | 代码安全审计、Obsidian 笔记/Bases/Canvas、PDF OCR、画架构图/思维导图、整理极空间 NAS、前端去 AI 味/现代 Web/等距插画、Google Stitch 设计转代码、专利交底书 | [github-skills-prompt-cheatsheet.md](./references/github-skills-prompt-cheatsheet.md) | 自动加载对应分类下的 `<category>/skills/<skill>/SKILL.md` 并执行 |
| **路线 C：Matt-Skills（研发方法论）** | 需求深挖、建决策地图、写 Spec、拆工单、TDD 编码、代码审查、架构重构、复盘、交接、写作与教学、`wait-what` 大白话重讲 | [prompt-cheatsheet.md](./references/prompt-cheatsheet.md) | 自动加载 `matt-pocock/skills/<skill>/SKILL.md` 或 `ai-workflow/skills/task-relay-planner/SKILL.md` |

> 可选实时同步：若当前环境已连接 **Obsidian MCP** 或 **Obsidian CLI**，且用户明确要求以本地 Obsidian 最新修订版为准，可优先读取 `P.A.R.A系统文件夹/03-Resource-资源文件/AI/技能/Skills与MCPHub提示词库/` 下的对应笔记；否则直接使用内置 `references/*.md`。

---

## 二、标准执行流程（自动调用提示词与 MCP）

### 1. 定位并提取标准模板（不可跳过）
- 按上方三路分流表读取对应内置速查库，精准定位目标技能或 MCP 服务的 **「标准提示词模板」**（**完整保留模板内的所有硬约束，如 `【提问纪律】`、`【派单与执行硬约束】`、`只读优先/高危确认护栏`**），不复述无关章节。

### 2. 智能预填与按需确认
- 扫描模板中所有 `[方括号]` 占位符，优先用当前对话和工作区上下文**自动预填**。
- **信息已齐备（自动调用模式）**：若所有必填信息已从上下文自动填齐，且本次操作为**只读查询或安全本地操作**，无需反复打断用户，简短说明所选模板与目标后，**立即自动调用对应 MCP 工具或加载执行子技能 `SKILL.md`**。
- **存在缺失或高危写操作**：
  - 缺失关键业务参数时，用简洁编号列表逐项列出缺失项（每项附 1 句极简示例），等待用户补全；
  - 涉及**对外发送/删除邮件、删除文件、重启/关机云主机、放通防火墙端口、合并 PR、派发外部任务**等高危写操作时，必须先展示预览/Dry-run 清单，经用户确认后再调用写接口。

### 2.5 远程按需拉取子技能本体（零本地挂载模式）
- 当命中 **路线 B（GitHub Skills）** 或 **路线 C（Matt-Skills）**，但当前环境未本地挂载对应子技能目录时，**禁止脑补技能内容或直接放弃**，按以下顺序远程拉取并执行：
  1. **优先**：调用 `github` MCP 的 `get_file_contents`，参数 `owner: "LITMIC188"`、`repo: "skills"`、`ref: "refs/heads/main"`（或省略 `ref` 默认主分支）、`path: "<category>/skills/<skill>/SKILL.md"`（注意区分防混淆：前端 UI 去 AI 味走 `frontend-ui/skills/unslop/SKILL.md`，通用文章去 AI 味走 `documents/skills/unslop-writing/SKILL.md`，中文学术降 AIGC 率走 `documents/skills/humanizer-zh-academic/SKILL.md`）。
  2. **备选**：若直连 `github` MCP 不可用，改调 `mcphub` 的 `github-get_file_contents`（参数相同）。
  3. **按需补读参考文件**：若 `SKILL.md` 中引用了同目录下的 `references/*.md`（如 `unslop` 的 `references/signs.md`、`references/cjk.md`、`references/tokens.md`），用同一接口按需远程拉取后再执行。

### 3. 联动执行（Skills + MCP 组合拳）
- 当任务同时需要“专业手册”与“外部手脚”时，允许自动串联执行，例如：
  - 查/写 Obsidian 笔记 → 联合加载 `obsidian-cli` + `obsidian-markdown`（按需追加 `obsidian-bases` / `json-canvas`）；
  - 腾讯云服务器排查 → 加载 `tencent-cloud-server-ops` + 自动调用 `mcphub` 的 `lighthouse-mcp-server-*` / `tencent-cvm-*` / `tencent-tat-*`；
  - Wedding 项目审核发布 → 手动加载 `wedding-release`（仅手动触发 + 仓库身份硬守卫）+ `browser` 双端实机截图确认 + `gh run watch` + `mcphub` 的 `lighthouse-mcp-server-execute_command`；
  - 多 Agent 派单 → 加载 `task-relay-planner` + 自动调用 `mcphub` 的 `task-relay-mcp-*`；
  - 接入新技能前体检 → 自动调用 `mcphub` 的 `skillspector-scan_skill`（若云端连 GitHub 超时则自动降级为本机 `skillspector` CLI）；
  - 任务完成需要提醒 → 自动调用 `mcphub` 的 `wechat-notify-mcp-send_wechat_notification`。

---

## 三、提问纪律（最高优先级，覆盖子技能默认规则）

- 当执行任何需要多轮交互澄清的技能（包括但不限于 `wayfinder`、`grill-me`、`grill-with-docs`、`grilling`、`wait-what`、`to-questionnaire`、`improve-codebase-architecture`、`loop-me`、`writing-*` 等）时，**本纪律优先级高于子技能 `SKILL.md` 中的多题轮询规则**。
- **每次只能向用户提出 1 个问题（严禁一次抛出多个问题或 Q1~Qn 列表）**，并且必须附上推荐选项（`➡️ 推荐答案`），等待用户确认后再进入下一个问题。
- **唯一例外**：仅在步骤 2 补全缺失的 `[方括号]` 模板参数时，可使用简洁编号列表一次对齐。
