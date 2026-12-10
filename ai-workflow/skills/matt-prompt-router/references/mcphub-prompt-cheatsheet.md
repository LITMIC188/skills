---
title: MCPHub-MCP工具提示词速查库
aliases:
  - MCPHub 提示词速查
  - MCPHub 工具提示词库
tags:
  - 主题/AI/MCP
  - 工具/MCPHub
  - 类型/提示词速查
  - 触发/手动命令
category: MCPHub
stage: 01-外部工具连接
trigger: manual
has_template: true
created: '2026-12-10'
updated: '2026-12-10'
---

# MCPHub MCP 工具提示词速查库（大白话版）

> [!abstract] 先搞懂一件事（`wait-what` 简化说明）
> **MCPHub 就是 AI 的“统一插座”**——你把 8 个常用外部服务（共 **167 个工具**）都插在上面，AI 就能直接帮你发微信、看邮箱、查服务器、管 GitHub。
> 用法很简单：**复制下面代码块，把 `[方括号]` 换成你的需求发给 AI**。
> - **返回总控工作台**：[[00-提示词库总览与工作台]]
> - **技能手册速查库**：[[GitHub-Skills-全分类提示词速查库]]
> - **可视化决策白板**：[[Skills与MCPHub-决策地图.canvas]]

| 你想让 AI 连什么？ | 对应服务 | 工具数 | 一句话人话说明 |
| :--- | :--- | :---: | :--- |
| [[#多 Agent 任务派单与审核\|派单给 muse.ai]] | `task-relay-mcp` | 4 | 你只管提需求，AGY 拆完任务派给 `muse.ai` 做，做完再验收 |
| [[#微信实时推送与健康检查\|发微信通知]] | `wechat-notify-mcp` | 2 | 把重要结果或告警直接推到你个人微信 |
| [[#QQ 邮箱读写与附件处理\|看/发 QQ 邮件]] | `qq-email` | 21 | 帮你找邮件、读正文、下附件、存草稿或归档 |
| [[#腾讯云轻量应用服务器运维\|管上海轻量服务器]] | `lighthouse-mcp-server` | 57 | 免开 SSH，直接查容器、看日志、改防火墙、打快照 |
| [[#腾讯云 CVM 与 TAT 远程运维\|管标准云服务器 CVM]] | `tencent-cvm` + `tencent-tat` | 37 | 查 CVM 监控、安全组，并免 SSH 跑排查命令 |
| [[#GitHub 仓库与协作管理\|管 GitHub 仓库]] | `github` | 45 | 查代码、读 Issue/PR、提改动、扫密钥泄露 |
| [[#AI 技能安全扫描体检\|给新技能杀毒体检]] | `skillspector` | 1 | 装新技能前先扫描，防止混入恶意指令或漏洞 |

---

## 多 Agent 任务派单与审核

> [!info] 一句话说明
> `task-relay-mcp` 就像“包工头派单系统”：AGY 当总策划和质检员，把活拆成工单放进队列，让 `muse.ai` 领单干活，干完再审核通过或打回重做。

**什么时候用**：想把前端页面、独立脚本或调研任务外包给 `muse.ai` 并行做，自己不想手动来回传话。

**标准提示词模板（派单）**：

```text
请用 MCPHub 的 `task-relay-mcp` 帮我拆任务并派单给 `muse.ai`：
- 我要的最终结果：[用一句话说清楚]
- 验收标准：[写 2~3 条怎么算合格]
- 是否涉及画界面/前端：[是（要求它联动 frontend-design + UX Pilot + Stitch MCP） / 否]
请先把拆好的任务和验收标准给我看一眼，我点头后再调用 `dispatch_task` 派单，并给我一句发给 `muse.ai` 的领单口令。
```

**标准提示词模板（查单验收）**：

```text
请用 MCPHub 的 `task-relay-mcp` 查一下 `muse.ai` 交上来的作业：
- 任务 ID：[留空则列出全部待审核（SUBMITTED）任务]
对照原定验收标准核对：合格就直接通过（approve）；不合格就写清哪里不行、打回返工（reject）并给我返工口令。
```

> [!example]- 点我展开极简实操示例
> ```text
> 请用 MCPHub 的 `task-relay-mcp` 查看所有待审核的任务，读最新一条的交付物并告诉我合不合格。
> ```

---

## 微信实时推送与健康检查

> [!info] 一句话说明
> `wechat-notify-mcp` 就是“微信小喇叭”，适合在长任务跑完或服务器出异常时，把 3 行核心结论推到你手机上。

**标准提示词模板**：

```text
请用 MCPHub 的 `wechat-notify-mcp` 给我发一条微信提醒：
- 标题：[简短标题，例如：服务器每日体检结果]
- 正文要点：[3~5 行大白话总结，写清需不需要我处理]
发送前先检查网关是否正常，注意不要把任何密码或密钥写进消息里。
```

> [!example]- 点我展开极简实操示例
> ```text
> 请检查 `wechat-notify-mcp` 网关是否健康，然后把刚才扫描 skills 仓库的结论精简成 3 行发到我微信。
> ```

---

## QQ 邮箱读写与附件处理

> [!info] 一句话说明
> `qq-email` 让 AI 直接帮你翻邮箱、提账单、下附件、写回复草稿，省得自己在几十封未读里肉眼找。

**标准提示词模板（只读找邮件）**：

```text
请用 MCPHub 的 `qq-email` 帮我找邮件（只看不删不改）：
- 查找范围：[收件箱 / 最近 7 天 / 仅未读]
- 关键词或发件人：[例如：发票 / 腾讯云 / 某联系人]
先给我列一张清单（时间、发件人、主题），需要看哪封我再让你读正文或下载附件。
```

**标准提示词模板（起草发送）**：

```text
请用 MCPHub 的 `qq-email` 帮我写一封邮件：
- 发给谁：[邮箱地址]
- 主题：[主题]
- 要说的事：[2~3 点大白话内容 + 语气要求]
先存成草稿（`save_draft`）并把全文给我看，我确认后再真正发出去。
```

> [!example]- 点我展开极简实操示例
> ```text
> 请用 MCPHub 的 `qq-email` 查一下最近 14 天包含“账单”或“发票”的邮件，按时间列出清单并汇总金额。
> ```

---

## 腾讯云轻量应用服务器运维

> [!info] 一句话说明
> `lighthouse-mcp-server` 专门管你的腾讯云轻量服务器（比如跑着 `mcphub`、`caddy`、`cloudflared`、`dockge` 的上海机），不用开终端输 SSH 密码就能查容器、看日志、改防火墙。

**标准提示词模板（只读体检与查日志）**：

```text
请用 MCPHub 的 `lighthouse-mcp-server` 帮我给轻量服务器做个检查（只查不改）：
- 服务器：[默认 ap-shanghai 上海轻量机]
- 想看什么：[所有 Docker 容器状态 / 某个容器最近 50 行日志 / CPU 内存磁盘占用 / 防火墙开放端口]
请用大白话告诉我有没有异常，如果有异常再给修复方案，不要直接重启。
```

> [!example]- 点我展开极简实操示例
> ```text
> 请用 MCPHub 的 `lighthouse-mcp-server` 看一下上海轻量服务器上所有 Docker 容器是不是都正常跑着，顺便查一下 `mcphub` 最近有没有报错。
> ```

> [!warning] 安全护栏
> 涉及重启容器、改防火墙、删快照前，要求 AI **先展示将要执行的命令**，等你确认后再动手。可搭配 [[GitHub-Skills-全分类提示词速查库#ai-workflow（10 个）]] 中的 `tencent-cloud-server-ops` 一起用。

---

## 腾讯云 CVM 与 TAT 远程运维

> [!info] 一句话说明
> `tencent-cvm` 管标准云服务器硬件与安全组，`tencent-tat` 负责免 SSH 远程发命令，两者合起来等于标准云服务器的“远程遥控器”。

**标准提示词模板**：

```text
请用 MCPHub 的 `tencent-cvm` 和 `tencent-tat` 帮我排查 CVM 服务器：
- 地域与实例：[例如：ap-shanghai / 留空先列出全部实例]
- 排查内容：[运行状态与负载 / 安全组端口检查 / 通过 TAT 执行只读诊断命令]
涉及关机、重启或放通公网端口前，必须先列改动清单让我确认。
```

> [!example]- 点我展开极简实操示例
> ```text
> 请用 MCPHub 的 `tencent-cvm` 查一下我名下所有 CVM 实例的状态和近期 CPU/内存负载。
> ```

---

## GitHub 仓库与协作管理

> [!info] 一句话说明
> `github` 让 AI 不用把仓库拖到本地，就能直接查远程代码、看提交记录、审 Pull Request、建 Issue 或查密钥有没有误提交。

**标准提示词模板**：

```text
请用 MCPHub 的 `github` 帮我处理这个仓库的事：
- 仓库名：[例如：LITMIC188/skills]
- 要做什么：[看最近提交和未合并 PR / 查某段代码在哪里 / 帮我建分支提 PR / 扫一遍有没有泄露密钥]
如果涉及合并 PR 或删文件，先列清单给我确认。
```

> [!example]- 点我展开极简实操示例
> ```text
> 请用 MCPHub 的 `github` 看看 `LITMIC188/skills` 最近有没有自动同步提上来的 PR，用大白话告诉我改了哪些技能。
> ```

---

## AI 技能安全扫描体检

> [!info] 一句话说明
> `skillspector` 是英伟达开源的“AI 技能杀毒软件”：装网上新找的技能前先扫一遍，看看里面有没有藏恶意指令、偷密码脚本或老版本漏洞包。

**标准提示词模板**：

```text
请用 MCPHub 的 `skillspector`（`scan_skill`）帮我给这个新技能做安全体检：
- 目标链接或路径：[GitHub 链接或本地文件夹]
- 体检要求：返回风险分和结论，并用大白话帮我分辨哪些是“真风险”、哪些是“关键词误报”。
```

> [!example]- 点我展开极简实操示例
> ```text
> 请用 `skillspector` 扫一下 `https://github.com/heydamir/unslop`，用大白话告诉我能不能放心装进我的技能仓库。
> ```

> [!tip] 超时备选方案
> 上海服务器直连 GitHub 偶尔会超时；遇到 `Git ref listing exceeded its time limit` 时，可以直接让 AI 改用本机已安装的 `skillspector.exe` 离线扫描。
