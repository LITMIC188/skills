---
title: Matt-Skills 手动触发提示词速查库
aliases:
- Matt Skills 提示词速查
- 手动触发提示词库
tags:
- 主题/AI/技能
- 工具/Matt-Skills
- 类型/提示词速查
- 触发/手动命令
category: Matt-Skills
stage: 00-总览索引
trigger: manual
has_template: true
created: '2026-12-02'
updated: '2026-12-03'
---

# 1. Matt-Skills 手动触发提示词速查库

> [!abstract] 使用说明
> 本速查库汇总了本机 `mattpocock/skills` 中**全部 24 个需要手动触发（`disable-model-invocation: true`）**的技能模板，并补充了自定义多 Agent 协作技能（`/task-relay-planner`）。
> 每个模板均放在独立代码块中，点击代码块右上角即可一键复制，把 `[方括号]` 替换成你的实际上下文即可使用。
> - **返回总览手册**：[[Matt-Skills-实用手册]]
> - **按条件筛选检索**：[[Matt-Skills-技能检索表.base]]
> - **可视化工作流导图**：[[Matt-Skills-工作流导图.excalidraw]]

| 工作流阶段                      | 包含的手动触发命令            |                                                                                                     |
| :------------------------- | :------------------- | --------------------------------------------------------------------------------------------------- |
| [[#01-路由与初始化（2 个）          | 01-路由与初始化]]          | `/ask-matt`、`/setup-matt-pocock-skills`                                                             |
| [[#02-需求澄清与探索（6 个）         | 02-需求澄清与探索]]         | `/grill-with-docs`、`/grill-me`、`/wait-what`、`/to-questionnaire`、`/wayfinder`、`/triage`              |
| [[#03-方案设计与拆解（2 个）         | 03-方案设计与拆解]]         | `/to-spec`、`/to-tickets`                                                                            |
| [[#04-开发执行与工程防护（5 个）       | 04-开发执行与工程防护]]       | `/implement`、`/implement-spec`、`/improve-codebase-architecture`、`/setup-ts-deep-modules`、`/loop-me` |
| [[#05-验收交付与复盘协作（4 个）       | 05-验收交付与复盘协作]]       | `/retro`、`/handoff`、`/claude-handoff`、`/chief-of-staff`                                             |
| [[#06-写作与教学专项（5 个）         | 06-写作与教学专项]]         | `/teach`、`/writing-fragments`、`/writing-shape`、`/writing-beats`、`/software-factory`                 |
| [[#07-多 Agent 协作与任务派发（1 个） | 07-多 Agent 协作与任务派发]] | `/task-relay-planner`                                                                               |

---

## 1.1. 01-路由与初始化（2 个）

### 1.1.1. [[ask-matt]]（`/ask-matt`）

- **适用触发点**：刚接手新任务、卡在某个阶段，或不确定该调用哪个 Matt Skill 时手动唤起。

**标准提示词模板**：

```text
请调用 ask-matt 技能（/ask-matt），帮我判断当前最合适的工作流和技能路径。
- 我现在要做的事情：[一句话描述目标/任务]
- 当前仓库与上下文状态：[有现成仓库 / 空目录 / 已有 Issue 或 Spec 链接]
- 我目前卡住的疑问：[例如：该直接写还是先拆票？需要建原型吗？]
请先核对相关技能的说明再给建议，明确告诉我下一步先调用哪个技能，以及有哪些步骤不能跳过。
```

**极简实操示例**：

```text
请调用 ask-matt 技能（/ask-matt），帮我判断当前最合适的工作流和技能路径。
- 我现在要做的事情：拆解 my-workbench 仓库里积压的 5 个功能增强 Issue
- 当前仓库与上下文状态：已有 GitHub 仓库与 Issues，尚未配置过 Matt Skills
- 我目前卡住的疑问：应该先用 triage 还是直接用 to-tickets？
```

> [!tip] 衔接建议
> 拿到路由建议后，按指示直接调用 [[setup-matt-pocock-skills]]、[[grill-with-docs]]、[[wayfinder]] 或 [[triage]]。

---

### 1.1.2. [[setup-matt-pocock-skills]]（`/setup-matt-pocock-skills`）

- **适用触发点**：在一个仓库里首次使用 to-spec / to-tickets / triage 等工程技能前，手动运行一次完成建档。

**标准提示词模板**：

```text
请调用 setup-matt-pocock-skills 技能（/setup-matt-pocock-skills），为当前仓库初始化 Matt Skills 工程配置。
- 任务追踪方式偏好：[GitHub Issues / GitLab Issues / 本地 .scratch/ Markdown / 其他]
- 领域文档布局偏好：[单上下文（根目录 GLOSSARY.md + docs/adr/） / Monorepo 多上下文]
请先扫描当前仓库的 git remote、AGENTS.md/CLAUDE.md 和现有文档，再逐项与我确认后写入配置。
```

**极简实操示例**：

```text
请调用 setup-matt-pocock-skills 技能（/setup-matt-pocock-skills），为当前仓库初始化 Matt Skills 工程配置。
- 任务追踪方式偏好：GitHub Issues
- 领域文档布局偏好：单上下文（根目录 GLOSSARY.md + docs/adr/）
```

> [!tip] 衔接建议
> 初始化完成后，即可顺畅进入 [[grill-with-docs]]、[[triage]] 或 [[to-tickets]]。

## 1.2. 02-需求澄清与探索（6 个）

### 1.2.1. [[grill-with-docs]]（`/grill-with-docs`）

- **适用触发点**：在真实代码仓库中启动新功能或重构前，需要彻底聊透需求并同步沉淀术语表与 ADR 时手动唤起。

**标准提示词模板**：

```text
请调用 grill-with-docs 技能（/grill-with-docs），对我下面的想法进行多轮深度追问，并同步维护 GLOSSARY.md 与 ADR。
- 功能/改造目标：[用 1~2 句话说明想做什么]
- 已知约束与前提：[技术栈、兼容性要求、性能或时间限制]
- 相关参考资料：[可选：已有 Issue 编号 / research 笔记路径]
请按决策树一轮一轮提问，每题给出你的推荐答案（➡️）；能从代码库查到的事实请派子代理自己查，不要反问我。
【提问纪律】每次只向我提出 1 个问题（严禁一次抛出多个问题），并必须附上你的推荐选项（➡️ 推荐答案）。
```

**极简实操示例**：

```text
请调用 grill-with-docs 技能（/grill-with-docs），对我下面的想法进行多轮深度追问，并同步维护 GLOSSARY.md 与 ADR。
- 功能/改造目标：为后台订单页增加“按月导出 PDF 报表”功能
- 已知约束与前提：Next.js 服务端生成，需支持超过 1 万行数据的异步队列导出
- 相关参考资料：Issue #24
```

> [!tip] 衔接建议
> 聊透后**不要 `/clear`**，直接在当前窗口接 [[to-spec]]；若中途遇到拿不准的交互或状态机，用 [[handoff]] 切出去做完原型再回来。

---

### 1.2.2. [[grill-me]]（`/grill-me`）

- **适用触发点**：不在代码仓库里（纯头脑风暴、打磨个人计划或方案结构），且不想修改本地文档时手动唤起。

**标准提示词模板**：

```text
请调用 grill-me 技能（/grill-me），对我的想法做无状态的连环追问与压力测试（不要创建或修改本地文件）。
- 我想打磨的主题：[描述方案/计划/设计]
- 核心目标与受众：[做给谁用、解决什么核心问题]
- 我最担心的盲区：[例如：边界情况 / 落地成本 / 逻辑漏洞]
请按决策树分轮提问，每轮列出当前前置条件已清晰的问题，并附上你的推荐选项。
【提问纪律】每次只向我提出 1 个问题（严禁一次抛出多个问题），并必须附上你的推荐选项（➡️ 推荐答案）。
```

**极简实操示例**：

```text
请调用 grill-me 技能（/grill-me），对我的想法做无状态的连环追问与压力测试（不要创建或修改本地文件）。
- 我想打磨的主题：个人 Obsidian 知识库与 AI 自动化同步工作流
- 核心目标与受众：仅自己使用，追求手机端和电脑端低维护成本
- 我最担心的盲区：冲突处理和敏感笔记隔离
```

> [!tip] 衔接建议
> 如果发现已经进入了具体的代码仓库目录，请改用 [[grill-with-docs]] 以沉淀 `GLOSSARY.md`。

---

### 1.2.3. [[wait-what]]（`/wait-what`）

- **适用触发点**：对话中途没听懂 AI 抛出的术语或跳跃逻辑时，随时手动打断让它用大白话重讲。

**标准提示词模板**：

```text
请调用 wait-what 技能（/wait-what），暂停一下，我没太跟上你刚才的表达。
- 没听懂的具体位置：[可选：粘贴刚才那句话或概念名，留空则重讲上一条回复]
请结合当前上下文和项目 GLOSSARY.md 中的统一术语，用最直白的简化语言、加一点背景铺垫重新解释一遍。
```

**极简实操示例**：

```text
请调用 wait-what 技能（/wait-what），暂停一下，我没太跟上你刚才的表达。
- 没听懂的具体位置：你刚才说的“在订单接缝处引入适配器做垂直切片”是什么意思？
```

> [!tip] 衔接建议
> 可插入任何技能对话中随时使用；若频繁听不懂业务词，建议后续用 `domain-modeling` 整理术语表。

---

### 1.2.4. [[to-questionnaire]]（`/to-questionnaire`）

- **适用触发点**：卡住决策的关键信息不在你或代码里，而在同事/业务方/客户脑子里时，手动生成对外调研问卷。

**标准提示词模板**：

```text
请调用 to-questionnaire 技能（/to-questionnaire），帮我把待确认的问题整理成一份发给他人填写的 Markdown 问卷。
- 问卷接收人：[对方角色、专业背景及与我的协作关系]
- 我必须拿回的决定/事实：[列出 2~5 个你答不上来、需要对方拍板或补充的具体问题]
- 期望保存路径：[可选：默认当前目录 to-questionnaire-<slug>.md]
请先和我确认发送对象与需求缺口（不要追问业务本身），再按重要性从高到低输出带“为什么问这题”说明的问卷。
【提问纪律】每次只向我提出 1 个问题（严禁一次抛出多个问题），并必须附上你的推荐选项（➡️ 推荐答案）。
```

**极简实操示例**：

```text
请调用 to-questionnaire 技能（/to-questionnaire），帮我把待确认的问题整理成一份发给他人填写的 Markdown 问卷。
- 问卷接收人：负责财务对账的业务总监（非技术背景）
- 我必须拿回的决定/事实：跨月红冲发票在月度报表里怎么统计、作废发票是否保留导出记录
```

> [!tip] 衔接建议
> 问卷收回答案后，把结果直接喂给 [[grill-with-docs]] 或 [[to-spec]] 继续推进。

---

### 1.2.5. [[wayfinder]]（`/wayfinder`）

- **适用触发点**：面对大到单次会话装不下的全新项目或超大型重构，需要先建“决策地图”逐步驱散迷雾时手动唤起。

**标准提示词模板**：

```text
请调用 wayfinder 技能（/wayfinder），为这个超大型项目建立共享决策地图（只产出决策，暂不写业务代码）。
- 最终目的地（Destination）：[用 1~2 句话描述到达终点时是什么样子]
- 已知范围与约束：[技术背景、已有系统、关键干系人]
- 首批最模糊的未知点：[列出几个你现在完全看不清的大问题]
请按“决策地图 + 子决策工单（wayfinder:research/prototype/grilling/task）”模式推进，每次只认领并解决一个未阻塞的工单。
【提问纪律】每次只向我提出 1 个问题（严禁一次抛出多个问题），并必须附上你的推荐选项（➡️ 推荐答案）。
```

**极简实操示例**：

```text
请调用 wayfinder 技能（/wayfinder），为这个超大型项目建立共享决策地图（只产出决策，暂不写业务代码）。
- 最终目的地（Destination）：把单机版测试台账系统改造为支持多实验室协同的云端平台
- 已知范围与约束：需保留现有本地数据导入能力，预计跨 3 周实施
```

> [!tip] 衔接建议
> 地图全部走通、迷雾散尽后，用 [[to-spec]] 把所有决策工单收拢成可执行规格书，再接 [[to-tickets]]。

---

### 1.2.6. [[triage]]（`/triage`）

- **适用触发点**：处理仓库里堆积的外部 Bug 报告、功能建议或外部 PR，需要查重、验真并打标分流时手动唤起。

**标准提示词模板**：

```text
请调用 triage 技能（/triage），帮我分诊以下 Issue / 外部 PR：
- 处理目标：[例如：列出所有未打标签的新 Issue / 专门分诊 #42]
- 期望动作：[查重并核实能否复现 / 给出分类与状态标签建议 / 为确认有效的问题编写 Agent 任务简报]
注意：所有发到 Issue Tracker 的评论必须带 AI 分诊免责声明；仅分诊外部原始反馈，不要对 to-tickets 生成的工单重复分诊。
```

**极简实操示例**：

```text
请调用 triage 技能（/triage），帮我分诊以下 Issue / 外部 PR：
- 处理目标：列出目前所有未打标签和处于 needs-triage 的 Issue，并优先核实 #42
- 期望动作：先查代码确认是否已实现，再尝试本地复现并给出状态标签建议
```

> [!tip] 衔接建议
> 分诊后标记为 `ready-for-agent` 的单子，可直接交给 [[implement]] 开始修复。

## 1.3. 03-方案设计与拆解（2 个）

### 1.3.1. [[to-spec]]（`/to-spec`）

- **适用触发点**：需求已在当前会话聊透（或 wayfinder 地图已走完），准备零废话合成为正式 Spec 并发布时手动唤起。

**标准提示词模板**：

```text
请调用 to-spec 技能（/to-spec），将我们目前讨论清楚的所有结论直接合成为一份标准 Spec，并发布到配置的 Issue Tracker。
- 关联上下文/来源：[当前对话全部结论 / Wayfinder 地图 #编号 / 原型分支链接]
- 重点关注约束：[例如：核心测试接缝选在哪个模块入口、明确不做的范围（Out of Scope）]
请不要再反问需求细节；仅在生成前与我确认“测试接缝（Seams）”是否合理，且 Spec 中避免写死易过时的具体文件路径。
```

**极简实操示例**：

```text
请调用 to-spec 技能（/to-spec），将我们目前讨论清楚的所有结论直接合成为一份标准 Spec，并发布到配置的 Issue Tracker。
- 关联上下文/来源：当前会话刚完成的 grill-with-docs 讨论结论
- 重点关注约束：测试接缝放在 ExportService 入口，暂不考虑 Excel 格式导出
```

> [!tip] 衔接建议
> 发布 Spec 后保持当前窗口不断档，紧接着调用 [[to-tickets]] 拆成垂直切片工单。

---

### 1.3.2. [[to-tickets]]（`/to-tickets`）

- **适用触发点**：已有 Spec 或复杂 Issue，需要拆成带前后阻塞关系（Blocked by）的“曳光弹”垂直切片任务时手动唤起。

**标准提示词模板**：

```text
请调用 to-tickets 技能（/to-tickets），把下面这份方案拆解为端到端的垂直切片工单（Tracer-bullet tickets）。
- 方案来源：[当前对话刚生成的 Spec / Issue #编号或链接 / Spec 文件路径]
- 拆解偏好：[每张票尽量控制在单个干净上下文窗口内完成；若是全库重命名请采用 expand-contract 模式]
请先列出带序号的清单（标题、Blocked by 依赖、交付的端到端行为）让我确认颗粒度，确认后再发布到 Issue Tracker。
```

**极简实操示例**：

```text
请调用 to-tickets 技能（/to-tickets），把下面这份方案拆解为端到端的垂直切片工单（Tracer-bullet tickets）。
- 方案来源：GitHub Issue #18（PDF 导出功能 Spec）
- 拆解偏好：每张票都能独立跑通测试并演示，先确认依赖关系再建 sub-issues
```

> [!tip] 衔接建议
> 工单落盘后**立刻 `/clear` 清空上下文**，然后选择 [[implement]]（逐个做）或 [[implement-spec]]（并发做）。

## 1.4. 04-开发执行与工程防护（5 个）

### 1.4.1. [[implement]]（`/implement`）

- **适用触发点**：在干净的新窗口里，照着单个 Ticket 或小需求端到端写完代码、跑完 TDD 与代码审查时手动唤起。

**标准提示词模板**：

```text
请调用 implement 技能（/implement），端到端完成以下开发任务：
- 目标任务：[Ticket 编号（如 #21） / .scratch/xxx/issues/01-xxx.md / 具体需求描述]
- 需遵守的接缝与测试要求：[例如：必须通过 tdd 技能在公开接口测试、定期跑 typecheck 和单测]
完成后请提交到当前分支，并自动调用 code-review 做双视角审查且修复发现的问题。
```

**极简实操示例**：

```text
请调用 implement 技能（/implement），端到端完成以下开发任务：
- 目标任务：.scratch/pdf-export/issues/01-export-api.md
- 需遵守的接缝与测试要求：按 tdd 垂直切片实现，完成后运行完整测试套件并自审
```

> [!tip] 衔接建议
> 做完这一个 Ticket 后，建议 `/clear` 再开新窗口做下一张票；整批做完后在收尾会话运行 [[retro]]。

---

### 1.4.2. [[implement-spec]]（`/implement-spec`）

- **适用触发点**：已经用 to-spec + to-tickets 拆出完整任务图，想让多个后台子代理并发把整份 Spec 做完时手动唤起。

**标准提示词模板**：

```text
请调用 implement-spec 技能（/implement-spec），按任务依赖图并发实施整份 Spec，并汇总到一条集成分支。
- Spec 与 Tickets 来源：[Spec 路径 / GitHub Issue #编号]
- 交付方式：[创建集成支路并开启 Draft PR / 全部完成后合并并关闭 Tickets]
请为每个就绪（Unblocked）的 Ticket 派发独立 Worktree 子代理走 TDD 实施，全部合入后对集成分支统一跑一次 code-review 并修复。
```

**极简实操示例**：

```text
请调用 implement-spec 技能（/implement-spec），按任务依赖图并发实施整份 Spec，并汇总到一条集成分支。
- Spec 与 Tickets 来源：GitHub Issue #18 及其所有子 Tickets
- 交付方式：开 Draft PR，全部子任务合入并通过 code-review 后转为 Ready for review
```

> [!tip] 衔接建议
> 执行前确保当前工作区 Git 干净；整份 Spec 落地后，记得运行 [[retro]] 复盘并发过程中的环境摩擦。

---

### 1.4.3. [[improve-codebase-architecture]]（`/improve-codebase-architecture`）

- **适用触发点**：有空余时间整理技术债、想扫描代码库中的“浅模块”并做深模块重构时手动唤起。

**标准提示词模板**：

```text
请调用 improve-codebase-architecture 技能（/improve-codebase-architecture），扫描代码库中的架构摩擦与深化机会。
- 扫描范围：[指定模块/目录（如 src/billing/） / 留空则从 git log 近期高频改动热点入手]
- 关注痛点：[例如：改一处要跳太多文件 / 模块接口太复杂 / 难以通过公开接口测试]
请先用 codebase-design 词汇生成包含 Before/After 图的可视化 HTML 报告（写到系统临时目录），等我挑选后再进入逐轮重构讨论。
【提问纪律】每次只向我提出 1 个问题（严禁一次抛出多个问题），并必须附上你的推荐选项（➡️ 推荐答案）。
```

**极简实操示例**：

```text
请调用 improve-codebase-architecture 技能（/improve-codebase-architecture），扫描代码库中的架构摩擦与深化机会。
- 扫描范围：src/orders/
- 关注痛点：Service 层只是薄薄的透传，测试全靠 mock 内部函数
```

> [!tip] 衔接建议
> 选定候选重构并聊清后，可直接接 [[grill-with-docs]] / [[to-spec]] 正式施工，或用 [[setup-ts-deep-modules]] 固化边界。

---

### 1.4.4. [[setup-ts-deep-modules]]（`/setup-ts-deep-modules`）

- **适用触发点**：想在 TypeScript 仓库中用 dependency-cruiser 硬性约束包边界、禁止跨模块偷瞄内部文件时手动唤起。

**标准提示词模板**：

```text
请调用 setup-ts-deep-modules 技能（/setup-ts-deep-modules），为当前 TypeScript 仓库配置深模块依赖边界检查。
- 包所在根目录：[例如：src/packages 或 packages，留空自动探测]
- 集成脚本要求：[接入现有 check/ci 脚本 / 新增 lint:boundaries 脚本]
请保留并合并已有 .dependency-cruiser 配置（勿直接覆盖），配置好 4 条边界规则并生成一个可参考删除的 example 模板包。
```

**极简实操示例**：

```text
请调用 setup-ts-deep-modules 技能（/setup-ts-deep-modules），为当前 TypeScript 仓库配置深模块依赖边界检查。
- 包所在根目录：src/packages
- 集成脚本要求：接入 package.json 的 check 命令与 typecheck 一起跑
```

> [!tip] 衔接建议
> 配合 `codebase-design` 原则使用；若需要提交前自动拦截，可同时搭配 `setup-pre-commit`。

---

### 1.4.5. [[loop-me]]（`/loop-me`）

- **适用触发点**：想把日常/每周重复出现的机械工作流，通过访谈打磨成标准自动化 Spec（workflows/*.md）时手动唤起。

**标准提示词模板**：

```text
请调用 loop-me 技能（/loop-me），通过多轮访谈帮我把一个重复工作流沉淀为可执行 Spec。
- 想自动化的循环事务：[描述你每天/每周重复做的事情，留空则先帮我挖掘]
- 触发与审批偏好：[事件触发还是定时触发？希望人工卡点（Checkpoint）放在哪一步？]
请用 grilling 的节奏逐轮追问，尽量把人类审批卡点往后推（Push right），直到 Spec 清晰到执行代理无需再问任何问题为止。
【提问纪律】每次只向我提出 1 个问题（严禁一次抛出多个问题），并必须附上你的推荐选项（➡️ 推荐答案）。
```

**极简实操示例**：

```text
请调用 loop-me 技能（/loop-me），通过多轮访谈帮我把一个重复工作流沉淀为可执行 Spec。
- 想自动化的循环事务：每周五自动汇总本周已合并 PR 与关闭的 Issue，生成一份简报供我确认后发团队群
- 触发与审批偏好：每周五下午定时触发，生成简报草稿后留一个人工确认卡点
```

> [!tip] 衔接建议
> 沉淀出的 `workflows/*.md` 可直接交给 [[chief-of-staff]] 或 [[software-factory]] 落地执行。

## 1.5. 05-验收交付与复盘协作（4 个）

### 1.5.1. [[retro]]（`/retro`）

- **适用触发点**：一个功能做完（或刚经历一次痛苦 Debug）后，在 `/clear` 之前手动唤起，用来升级 AI 的工作环境与规则。

**标准提示词模板**：

```text
请调用 retro 技能（/retro），对[当前会话 / 指定历史会话日志路径]进行工程环境复盘。
- 本次遇到的主要卡点或失误：[例如：找文件绕了远路 / AI 漏跑了类型检查 / 某条规范没生效]
请先加载 writing-for-agents 规范，然后从“导航指针、自动化检查、编码标准、工具效率”维度给出按严重程度排序的改进建议（机械错误优先做成确定性 Lint/Hook，而非堆砌文字规则）。
```

**极简实操示例**：

```text
请调用 retro 技能（/retro），对当前会话进行工程环境复盘。
- 本次遇到的主要卡点或失误：AI 两次直接调用了未封装的底层 API，且修改后忘记跑端到端测试
```

> [!tip] 衔接建议
> 产出的改进建议中，自动化检查可交由 `setup-pre-commit` 落地，文档精简可结合 `writing-for-agents`。

---

### 1.5.2. [[handoff]]（`/handoff`）

- **适用触发点**：需要把当前进度带去独立目录做原型、换另一个 AI 工具或转交同事时，手动生成脱敏便携交接单。

**标准提示词模板**：

```text
请调用 handoff 技能（/handoff），将当前会话浓缩为一份便携交接文档保存到系统临时目录。
- 下一段会话的具体用途：[例如：去独立目录做 UI 原型 / 转交同事继续开发后端接口]
- 需重点保留的指针：[关联的 Spec、Issue、Commit 或分支名]
请勿重复抄写已在文件或 Issue 中存在的内容（改用路径/链接引用），务必对密钥与敏感信息脱敏，并附上“建议下一棒调用的技能清单”。
```

**极简实操示例**：

```text
请调用 handoff 技能（/handoff），将当前会话浓缩为一份便携交接文档保存到系统临时目录。
- 下一段会话的具体用途：在临时分支上用 prototype 技能验证多步骤表单的状态回退交互
- 需重点保留的指针：Issue #18 与当前讨论的 3 种状态流转边界
```

> [!tip] 衔接建议
> 若是同仓库正常进入下一张 Ticket，直接 `/clear` 即可，不必 `handoff`；若想一键后台拉起新 Claude 代理，用 [[claude-handoff]]。

---

### 1.5.3. [[claude-handoff]]（`/claude-handoff`）

- **适用触发点**：在 Claude Code CLI 环境下上下文快满，想一键打包交接单并直接在后台启动新代理继续干活时手动唤起。

**标准提示词模板**：

```text
请调用 claude-handoff 技能（/claude-handoff），生成交接摘要并立即启动后台 Claude 代理接力。
- 后台代理任务名称（--name）：[简短清晰的英文/中文任务名，如 Fix login bug]
- 下一棒聚焦目标：[明确说明新代理接手后要完成什么]
请把摘要保存到系统临时目录后通过 `claude --bg --name ...` 启动，确保敏感信息已脱敏，并在摘要中包含建议使用的技能清单。
```

**极简实操示例**：

```text
请调用 claude-handoff 技能（/claude-handoff），生成交接摘要并立即启动后台 Claude 代理接力。
- 后台代理任务名称（--name）：Finish PDF export tests
- 下一棒聚焦目标：根据已确认的 Spec 补全剩余边界单测并修复类型报错
```

> [!tip] 衔接建议
> 启动后可用 `claude agents` 查看后台代理状态；若需人肉审阅或跨工具交接，请改用 [[handoff]]。

---

### 1.5.4. [[chief-of-staff]]（`/chief-of-staff`）

- **适用触发点**：长期推进复杂项目时，让主会话只负责沟通拍板和管 Wiki 记忆、所有重活全派给子代理时手动唤起。

**标准提示词模板**：

```text
请调用 chief-of-staff 技能（/chief-of-staff），进入总管调度与 Wiki 记忆模式。
- 共享 Wiki 目录：[例如：docs/wiki/ 或当前约定路径]
- 本次要推进的目标：[描述需要协调的一项或多项任务]
请先读取 Wiki 的 `index.md` 恢复历史上下文，将具体调研与编码工作通过“上下文指针”派发给干净的子代理；所有新学到的持久结论按日期或 Commit 号记入 Wiki，每次汇报先说结论与需要我拍板的事项。
```

**极简实操示例**：

```text
请调用 chief-of-staff 技能（/chief-of-staff），进入总管调度与 Wiki 记忆模式。
- 共享 Wiki 目录：docs/wiki/
- 本次要推进的目标：排查并修复 #45 性能回退问题，同时整理本周架构变更记录
```

> [!tip] 衔接建议
> 主会话每派发约 5 个子代理后，可结合 [[retro]] 抽查优化代理运行环境。

## 1.6. 06-写作与教学专项（5 个）

### 1.6.1. [[teach]]（`/teach`）

- **适用触发点**：打算在当前目录开一个多会话“私人教室”，系统学习某个新概念或技能时手动唤起。

**标准提示词模板**：

```text
请调用 teach 技能（/teach），把当前目录作为教学工作区，带我系统学习一个新主题。
- 我想学习的主题：[例如：TypeScript 类型体操 / Raft 一致性协议]
- 我目前的背景基础：[例如：熟悉 JS 业务开发，没接触过分布式底层]
- 我的学习目标（Mission）：[为什么想学、学完想用来做什么]
请先帮我确立 MISSION.md 与参考资料，再按我的最近发展区一节一节生成精致的单文件 HTML 课程（./lessons/）并穿插小测验巩固记忆。
```

**极简实操示例**：

```text
请调用 teach 技能（/teach），把当前目录作为教学工作区，带我系统学习一个新主题。
- 我想学习的主题：Playwright 端到端测试架构与稳定性优化
- 我目前的背景基础：写过基础前端单测，经常遇到 E2E 用例偶发超时
- 我的学习目标（Mission）：能为公司后台系统搭一套稳定的发布门禁测试
```

> [!tip] 衔接建议
> 建议专门新建一个空文件夹再运行 `/teach`，避免 `./lessons/` 和 `MISSION.md` 混入业务仓库。

---

### 1.6.2. [[writing-fragments]]（`/writing-fragments`）

- **适用触发点**：想写长文章但还没结构、需要通过被采访把脑子里的灵感碎片全挖出来时手动唤起。

**标准提示词模板**：

```text
请调用 writing-fragments 技能（/writing-fragments），只做探索不列大纲，通过追问帮我挖掘写作碎片。
- 文章初步主题：[你想写的主题]
- 碎片保存路径：[例如：drafts/topic-fragments.md]
- 我目前脑子里的零散想法：[先随便写 2~3 句吐槽、观点或案例]
请从我第一句话开始抓碎片，用 `---` 分隔静默追加到文件里，并帮我提炼能统领全文的核心金词（Leading word）。
【提问纪律】每次只向我提出 1 个问题（严禁一次抛出多个问题），并必须附上你的推荐选项（➡️ 推荐答案）。
```

**极简实操示例**：

```text
请调用 writing-fragments 技能（/writing-fragments），只做探索不列大纲，通过追问帮我挖掘写作碎片。
- 文章初步主题：为什么过度抽象比重复代码更可怕
- 碎片保存路径：drafts/abstraction-fragments.md
- 我目前脑子里的零散想法：上周改一个只有 3 行逻辑的公共组件，因为参数太多改了半天
```

> [!tip] 衔接建议
> 碎片攒够后，把这份文件交给 [[writing-shape]]（逐段塑形）或 [[writing-beats]]（节奏推进）写成成品。

---

### 1.6.3. [[writing-shape]]（`/writing-shape`）

- **适用触发点**：手里已经有一堆写作碎片或杂乱逐字稿，准备和 AI 逐段打磨成逻辑严密的文章时手动唤起。

**标准提示词模板**：

```text
请调用 writing-shape 技能（/writing-shape），帮我把原始素材逐段塑形成一篇正式文章。
- 原始素材路径（只读）：[例如：drafts/topic-fragments.md]
- 成品输出路径：[例如：drafts/topic-article.md]
- 目标读者背景：[读者已经懂什么、需要从哪里开始铺垫]
请先通读全部素材，与我确认读者前置知识（Grounding），然后给出 2~3 个不同立意的候选开头；之后一段一段推进并拷问每一段的必要性，不要一次性生成全文。
【提问纪律】每次只向我提出 1 个问题（严禁一次抛出多个问题），并必须附上你的推荐选项（➡️ 推荐答案）。
```

**极简实操示例**：

```text
请调用 writing-shape 技能（/writing-shape），帮我把原始素材逐段塑形成一篇正式文章。
- 原始素材路径（只读）：drafts/abstraction-fragments.md
- 成品输出路径：drafts/abstraction-article.md
- 目标读者背景：有 2 年以上工程经验的前端/全栈开发者
```

> [!tip] 衔接建议
> 上游素材来自 [[writing-fragments]]；若写偏叙事或科普教程，也可改用 [[writing-beats]]。

---

### 1.6.4. [[writing-beats]]（`/writing-beats`）

- **适用触发点**：要把原始素材写成节奏感极强、像文字冒险游戏一样一拍一拍推进的教程或故事文章时手动唤起。

**标准提示词模板**：

```text
请调用 writing-beats 技能（/writing-beats），把原始素材按“一拍一拍（Beat by beat）”的节奏组装成文章。
- 原始素材路径：[例如：drafts/notes.md]
- 成品输出路径：[例如：drafts/story.md]
- 读者起步前提：[读者走进来前已经知道哪些概念]
请先确认前置概念，然后给出 2~3 个候选开场 Beat；每次我选定后只写这一拍并落盘，确保每拍只依赖已经铺垫过的概念（Grounded），再预览接下来的 2~3 个分支方向。
【提问纪律】每次只向我提出 1 个问题（严禁一次抛出多个问题），并必须附上你的推荐选项（➡️ 推荐答案）。
```

**极简实操示例**：

```text
请调用 writing-beats 技能（/writing-beats），把原始素材按“一拍一拍（Beat by beat）”的节奏组装成文章。
- 原始素材路径：drafts/rag-notes.md
- 成品输出路径：drafts/rag-journey.md
- 读者起步前提：了解基础 HTTP API 调用，但不懂向量检索
```

> [!tip] 衔接建议
> 上游素材同样可由 [[writing-fragments]] 收集；注意每个 Beat 保持短小精悍，不要贪多粘连。

---

### 1.6.5. [[software-factory]]（`/software-factory`）

- **适用触发点**：打算搭建一套“工单进来 → 自动调度 Runner → 自动审 PR”的全自动 Agent 研发流水线时手动唤起。

**标准提示词模板**：

```text
请调用 software-factory 技能（/software-factory），用标准软件工厂词汇帮我设计自动化研发流水线。
- 我们想解决的研发瓶颈：[例如：Bug 积压没人分诊 / PR 审查太慢 / 大规模规则迁移]
- 现有基础设施栈：[例如：GitHub Issues + GitHub Actions / Linear + 自建 VPS]
请从“最小可行刹车机制（自动检查 + 自动审查 + 人工把关）”开始设计，明确填好 Ticket tracker、Git host、Orchestrator、Runner 等槽位，先小流量限流试跑。
```

**极简实操示例**：

```text
请调用 software-factory 技能（/software-factory），用标准软件工厂词汇帮我设计自动化研发流水线。
- 我们想解决的研发瓶颈：客户反馈的简单 Bug 积压较多，希望自动复现并提草稿 PR
- 现有基础设施栈：全套 GitHub（GitHub Issues + GitHub Actions）
```

> [!tip] 衔接建议
> 可配合 [[loop-me]] 细化工厂内单个任务的 Spec，并结合 [[triage]] 与 [[implement-spec]] 作为核心执行组件。

---

## 1.7. 07-多 Agent 协作与任务派发（1 个）

### 1.7.1. [[task-relay-planner]]（`/task-relay-planner`）

- **适用触发点**：希望由 `agy` 担任总策划 + 审核官，通过 NAS 上的 MCPHub `task-relay-mcp` 将任务拆解并派发给执行端 `muse.ai` 执行、查单验收或打回返工（含 UI 设计强制联动 `frontend-design` + `UX Pilot Frontend Design Skill` + `Stitch MCP`）时手动唤起。

**标准提示词模板**：

```text
请调用 task-relay-planner 技能（/task-relay-planner），由你担任本次项目的【总策划 + 审核官（agy）】。不要直接代写具体实现，而是将需求拆解为清晰可执行的步骤，通过 MCPHub 中的 `task-relay-mcp`（仅使用 `dispatch_task`、`list_tasks`、`get_task_result`、`review_task`）派发给执行端 `muse.ai` 执行，并在其提交后严格审核（通过或写明具体意见打回）。

【本次项目需求】
- 项目/页面目标：[一句话说明要做什么，例如：设计并实现一个极简风的 AI 任务协作看板 Web 页面]
- 核心功能/模块：[列出关键点，例如：任务列表、状态筛选、详情抽屉、审核历史时间线]
- 风格/参考偏好：[可选，例如：Linear/Vercel 极简科技风、深色模式、中文界面]
- 期望交付物：[例如：Stitch 设计稿 + 可运行的前端代码 / 单文件 HTML 原型]

【派单与执行硬约束】
1. 凡涉及 UI / 前端页面设计的任务，必须在派发给 `muse.ai` 的任务描述与 `payload` 中强制要求其联动调用：`frontend-design` + `UX Pilot Frontend Design Skill` + `Stitch MCP`。
2. 每个任务必须包含清晰的执行步骤、结构化 `payload`、可量化验收标准，并设置合理的 `max_retries`（默认 3）。
3. 复杂需求请按阶段拆解（如：信息架构与设计规范 → UI 设计与原型 → 前端代码实现），先向我简要确认策划拆解方案，再派发第一批任务。
4. 每次派发任务后，输出任务 ID 及一句我可直接复制发给 `muse.ai` 的领单口令。
```

**极简实操示例**：

```text
请调用 task-relay-planner 技能（/task-relay-planner），由你担任本次项目的【总策划 + 审核官（agy）】。
- 项目/页面目标：设计并实现一个极简风的个人 AI 任务协作看板 Web 页面
- 核心功能/模块：任务列表、状态筛选（PENDING/SUBMITTED/REJECTED/APPROVED）、详情抽屉、审核历史时间线
- 风格/参考偏好：Linear 极简科技风、深色模式、中文界面
- 期望交付物：Stitch 设计稿 + 单文件可交互 HTML 原型
```

**配套常用口令**：

- **发给 `muse.ai` 的领单口令**：

```text
请调用 `claim_next_task`（`worker_id="muse.ai"`）认领待处理任务。严格按任务描述及 `payload` 中的技能要求执行（涉及 UI 设计时必须调用 `frontend-design` + `UX Pilot Frontend Design Skill` + `Stitch MCP`）；若为返工任务（`is_rework=true`），必须结合 `rework_context` 中的上一轮产物与审核意见定向修改。完成后调用 `submit_task_result` 提交产物与交付路径。
```

- **发给 `agy` 的查单与审核口令**：

```text
拉取 `task-relay-mcp` 最新提交的任务结果，对照原任务验收标准逐项审核：
- 达标则执行 `review_task(decision="approve")` 并推进下一阶段任务；
- 不达标则列出具体问题并执行 `review_task(decision="reject")`，同时给我发给 `muse.ai` 的返工口令。
```

- **切换自动审核参考对话口令（`agy-relay-watcher` 方案 A）**：
  - 在任意对话中用 `@` 选出新的目标对话，直接发送：

```text
把自动审核的参考对话换成 @[新对话]，并重启监听。
```

  - 说明：AGY 会自动更新 `agy-relay-watcher/.env` 中的 `AGY_CONTEXT_CONVERSATION_ID` 并以 `-ReplaceExisting -SkipExisting` 重启后台监听脚本，无需手动改文件或敲命令。若只想针对单次派单临时切换，可在派单时补充「这个任务审核时参考 `@[某个对话]`」。

> [!tip] 衔接建议
> 需求尚未明确时，可先用 [[grill-me]] 或 [[to-spec]] 对齐方案，再交给 [[task-relay-planner]] 拆单派发给 `muse.ai` 执行。

