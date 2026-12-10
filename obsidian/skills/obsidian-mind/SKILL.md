---
name: obsidian-mind
description: >-
  Obsidian 长期记忆与个人知识工作流技能（源自 breferrari/obsidian-mind）。当用户希望在
  Obsidian 中执行早间启动（standup）、会后头脑转储（dump）、会议记录（meeting）、1:1 准备与记录
  （prep-1on1 / capture-1on1）、周复盘（weekly）、收尾归档（wrap-up）、知识库整理与体检
  （tidy / vault-audit）、事件记录（incident-capture）或绩效自评/同行评审（self-review / review-brief）
  时触发。
---

# Obsidian Mind（Obsidian 长期记忆与日常工作流）

本技能封装自开源项目 [`breferrari/obsidian-mind`](https://github.com/breferrari/obsidian-mind)，将 Obsidian 知识库作为 AI Agent 的持久化大脑，通过标准化工作流命令让每次会话都建立在过往项目、决策、人际脉络与目标的基础之上。

## 工作流命令索引（位于 `./commands/`）

当用户提出对应场景需求时，直接读取 `./commands/<命令名>.md` 并结合 `obsidian-cli` + `obsidian-markdown`（若配置了 QMD 则优先用 `qmd` 检索）执行：

| 场景类别 | 命令文件 | 大白话用途 |
| :--- | :--- | :--- |
| **每日节奏** | `commands/om-standup.md` | **早间启动**：汇总活跃项目、今日待办、阻塞点与近期记忆 |
| | `commands/om-dump.md` | **头脑转储**：把刚聊完的想法/决定/零散信息快速结构化落盘并建立双链 |
| | `commands/om-wrap-up.md` | **晚间收尾**：总结今日进展、更新项目状态并准备明日上下文 |
| **会议与协作** | `commands/om-meeting.md` | **会议纪要**：结构化记录会议结论、行动项与责任人 |
| | `commands/om-prep-1on1.md` | **1:1 会前准备**：拉取该同事历史互动与未决事项生成议程 |
| | `commands/om-capture-1on1.md` | **1:1 会后归档**：将 1:1 反馈、承诺与跟进项写入对应人物档案 |
| | `commands/om-intake.md` | **新事项录入**：把新需求/想法分诊到项目、待办或参考资料 |
| **周期复盘** | `commands/om-weekly.md` | **每周复盘**：汇总本周成果、卡点与下周重点 |
| | `commands/om-self-review.md` | **绩效自评**：基于历史记录提炼可量化的成果与影响力证据 |
| | `commands/om-review-brief.md` / `om-review-peer.md` | **评审简报与同行评价**：整理个人或同事的阶段性贡献 |
| **知识库治理** | `commands/om-tidy.md` | **知识库整理**：清理孤立笔记、补全标签/属性与双向链接 |
| | `commands/om-vault-audit.md` | **知识库体检**：审计断链、结构漂移与长期积压项 |
| | `commands/om-project-archive.md` | **项目归档**：将已完成项目提炼经验后安全归档 |
| | `commands/om-incident-capture.md` | **故障复盘记录**：记录线上事件时间线、根因与改进措施 |
| | `commands/om-correct.md` / `om-humanize.md` | **纠错与去 AI 味润色**：修正记忆偏差或把笔记润色得更自然 |

## 执行准则

1. **先检索再写入**：操作用户 Obsidian 知识库前，优先通过 `qmd` 或 `obsidian-cli`（`obsidian search`）查清已有笔记，避免重复建档。
2. **适配用户现有目录**：遵循用户当前 Vault 的真实目录体系（如 P.A.R.A 目录），不要强行套用外部模板覆盖用户已有结构。
3. **写操作安全**：涉及批量归档、重命名或清理前，先输出变更清单供用户确认。
