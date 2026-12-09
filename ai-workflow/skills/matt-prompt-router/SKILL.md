---
name: matt-prompt-router
description: >-
  Matt Skills 与 task-relay-planner 总控路由与标准提示词引导技能。当用户提及或要求调用任意
  Matt Skills（如 ask-matt、setup-matt-pocock-skills、grill-with-docs、grill-me、wait-what、
  to-questionnaire、wayfinder、triage、to-spec、to-tickets、implement、implement-spec、
  improve-codebase-architecture、setup-ts-deep-modules、loop-me、retro、handoff、
  claude-handoff、chief-of-staff、teach、writing-fragments、writing-shape、writing-beats、
  software-factory、tdd、code-review）或 task-relay-planner，或面对复杂多步骤研发任务不确定该走
  哪条技能路径时触发。负责先定位标准提示词模板、智能预填参数、按单题提问纪律补全缺失上下文，再叠加
  执行对应的子技能 SKILL.md。
---

# Matt Prompt Router（总控路由与模板引导）

本技能将《Matt-Skills 手动触发提示词速查库》内化为跨设备（云端 + 本机）可直接读取的仓库参考资料，确保在未连接本地 Obsidian 时也能完整执行标准提示词模板与提问纪律。

## 触发与路由规则

只要用户要求调用上述任意技能，**除非用户已经直接粘贴了完整的速查库标准提示词**，否则**严禁跳过模板并盲目直接执行目标 `SKILL.md`**，必须按以下 3 步流程执行：

### 1. 定位并读取标准模板（不可跳过）
- 直接读取本技能内置的速查库文件：[references/prompt-cheatsheet.md](./references/prompt-cheatsheet.md)。
- 精准定位目标技能所在章节，提取其 **「标准提示词模板」** 代码块（**完整保留模板内的所有硬约束，如 `【提问纪律】`、`【派单与执行硬约束】`**），不要将无关章节全部复述给用户。
- 如果用户未指定具体技能名（只描述了任务目标），先根据下表判断阶段并推荐最合适的技能，再读取对应模板：

| 阶段 | 覆盖技能 |
| :--- | :--- |
| 01-路由与初始化 | `ask-matt`、`setup-matt-pocock-skills` |
| 02-需求澄清与探索 | `grill-with-docs`、`grill-me`、`wait-what`、`to-questionnaire`、`wayfinder`、`triage` |
| 03-方案设计与拆解 | `to-spec`、`to-tickets` |
| 04-开发执行与工程防护 | `implement`、`implement-spec`、`improve-codebase-architecture`、`setup-ts-deep-modules`、`loop-me` |
| 05-验收交付与复盘协作 | `retro`、`handoff`、`claude-handoff`、`chief-of-staff` |
| 06-写作与教学专项 | `teach`、`writing-fragments`、`writing-shape`、`writing-beats`、`software-factory` |
| 07-多 Agent 协作与任务派发 | `task-relay-planner` |

> 可选同步：如果当前环境已连接 **Obsidian MCP** 或 **Obsidian CLI**，且用户明确要求以本地 Obsidian 最新修订版为准，可优先读取 `P.A.R.A系统文件夹/03-Resource-资源文件/AI/技能/Matt-Skills/Matt-Skills-手动触发提示词速查库.md`；否则直接使用内置的 [references/prompt-cheatsheet.md](./references/prompt-cheatsheet.md)。

### 2. 智能预填与交互式引导填空
- 扫描模板中所有 `[方括号]` 占位符。
- 若当前对话或工作区上下文已包含部分或全部信息，**先自动预填**，不要重复向用户提问。
- 对仍缺失的关键 `[占位符]`，用**简洁编号列表**逐项提问，并为每项附 1 句极简填写示例，**等待用户回复后再继续**，严禁替用户脑补关键业务需求。

### 3. 拼装并叠加执行子技能
- 所有必填占位符补齐后（或已全部自动预填时），拼装出最终提示词并简短展示确认。
- 立即加载对应的子技能 `SKILL.md`（位于 `matt-pocock/<skill>/SKILL.md` 或 `ai-workflow/task-relay-planner/SKILL.md`），并**严格叠加执行模板中的所有约束指令**。

## 提问纪律（最高优先级，覆盖子技能默认规则）

- 当执行任何需要多轮交互澄清的技能（包括但不限于 `wayfinder`、`grill-me`、`grill-with-docs`、`grilling`、`wait-what`、`to-questionnaire`、`improve-codebase-architecture`、`loop-me`、`writing-*` 等）时，**本纪律优先级高于子技能 `SKILL.md` 中的多题轮询规则（例如 `grilling` 的 "Ask the whole frontier in one round"）**。
- **每次只能向用户提出 1 个问题（严禁一次抛出多个问题或 Q1~Qn 列表）**，并且必须附上推荐选项（`➡️ 推荐答案`），等待用户确认后再进入下一个问题。
- **唯一例外**：仅在步骤 2「交互式引导填空」阶段补全缺失的 `[方括号]` 模板参数时，可使用简洁编号列表一次对齐。
