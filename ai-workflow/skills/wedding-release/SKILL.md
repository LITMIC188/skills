---
name: wedding-release
description: >-
  LITMIC188/Wedding 专属发布与双端实机审核流：本地构建 → 桌面/移动双端截图人工审核 → 推送 CI → 腾讯云轻量机拉取重建并验活。仅手动调用。
disable-model-invocation: true
---

# Wedding Release & Visual Verification

## Overview

封装 `LITMIC188/Wedding`（订婚宴筹备平台）从本地改动到线上容器生效的端到端发布协议。采用「**先本地双端实机截图、用户确认后再推送部署**」的强门禁模式，防止布局偏差、构建失败或容器权限坑流入生产环境。

## Dependencies

- **内置 `browser` 子代理**：负责桌面端（1920×1080）与移动端（390×844）实机访问、交互核验与截图。
- **GitHub CLI (`gh`)**：监听 GitHub Actions 镜像构建门禁（`gh run watch`）。
- **MCPHub `lighthouse-mcp-server-execute_command`**：免 SSH 远程更新腾讯云轻量应用服务器容器。

## Quick Start

在 `LITMIC188/Wedding` 项目完成本地开发后，直接输入：
> 使用 `/wedding-release` 审核并发布本次改动。

## Workflow

### 1. 仓库身份硬守卫（不可跳过）

在执行任何构建、提交或远程命令前，必须确认当前工作区属于 `LITMIC188/Wedding`：
1. 定位项目根目录，校验 `git remote -v` 包含 `LITMIC188/Wedding`，且 `package.json` 的 `name` 为 `"wedding"`。
2. 若不匹配，**立即中止并报错**，严禁继续执行任何操作。

**完成标准**：已确认目标路径、当前分支为 `main`（或用户指定的发布分支）且远端为 `LITMIC188/Wedding`。

### 2. 本地类型检查、生产构建与隔离预览

1. 在项目根目录执行类型检查与生产构建（Windows PowerShell 策略受限时使用 `npx.cmd` / `npm.cmd`）：
   - `npx.cmd tsc --noEmit`
   - `npm.cmd run build`
2. 构建通过后，以后台守护进程方式在空闲端口（如 `3032`）启动本地生产预览服务，**必须使用以下精确环境变量名**：
   - `ADMIN_PASSCODE=123456`
   - `HELPER_PASSCODE=654321`
   - `AUTH_SECRET=local-review-secret-key-32-chars-minimum`
   - `DATABASE_PATH=<会话 scratch 目录>/review.db`（隔离测试库，严禁触碰线上或正式库）
   - `PORT=3032`
   - 启动命令：`npx.cmd next start -p 3032`

**完成标准**：`tsc` 与 `next build` 退出码均为 `0`，且预览服务输出 `Ready`。

### 3. 双端实机截图审核（硬停顿门禁）

1. 派发 `browser` 子代理（传 `Model: "flash"`）访问 `http://localhost:3032/login`，以口令 `123456` 登录管理员账号，按本次改动页面完成核验：
   - **桌面端（1920×1080）**：验证宽屏排版、目标组件渲染与关键交互（如点击展开/编辑/联动），并截取视口覆盖截图。
   - **移动端（390×844）**：验证响应式隐藏/折叠与排版无横向溢出，并截取视口截图。
2. 核验完成后**立即停止本地预览服务**。
3. 将关键截图复制到当前会话的 Artifact 目录，亲自用 `read_file` 目视确认无视觉瑕疵，随后创建面向用户的审核 Artifact（`RequestFeedback: true`）嵌入截图与改动摘要。
4. **硬停顿**：向用户汇报验证结论并请其确认，**在用户明确回复“确认上线 / 上线”之前，严禁执行 `git push` 或操作线上服务器**。

**完成标准**：用户已查看实机截图并明确批准上线。

### 4. 推送代码与监听 GitHub Actions

1. 暂存并提交本次改动文件（勿提交 `tsconfig.tsbuildinfo` 或临时文件），推送至 `origin main`。
2. 获取最新 `main` 分支工作流 Run ID 并阻塞监听至结束：
   - `gh run list -R LITMIC188/Wedding -b main -L 1 --json databaseId -q '.[0].databaseId'`
   - `gh run watch <runId> -R LITMIC188/Wedding --exit-status`
3. 若 CI 任意 Job 失败，**立即中止并展示失败日志**，严禁继续更新线上容器。

**完成标准**：GitHub Actions（Quality gate + Build & push image）全绿退出码 `0`。

### 5. 轻量机拉取重建与容器验活

目标实例：腾讯云上海轻量应用服务器 **`lhins-cbnadthm`**（`Region: ap-shanghai`），目录 `/opt/stacks/wedding`，容器名 `wedding-web`。

1. 记录更新前容器的镜像 ID（可选），随后通过 MCPHub `lighthouse-mcp-server-execute_command` 以 **`ubuntu` 用户身份**拉取最新镜像并重建启动：
   ```bash
   sudo -u ubuntu bash -c 'cd /opt/stacks/wedding && docker compose pull && docker compose up -d && docker inspect --format "{{.Image}} {{.Created}}" wedding-web'
   ```
2. **阿里云 ACR 同步延迟处理**：若 `docker compose pull` 显示 `Image is up to date` 且镜像 ID 未更新（阿里云 ACR 自动同步通常比 GitHub Actions 晚 30–60 秒），等待 45 秒后重试一次上述命令；若仍未更新则向用户报告。
3. **容器内验活**（镜像内无 `wget`/`curl`，必须用内置 `node`）：
   ```bash
   sudo -u ubuntu bash -c 'docker ps --filter name=wedding-web --format "{{.Names}} | {{.Status}}" && docker exec wedding-web node -e "fetch(\"http://127.0.0.1:3000/api/health\").then(async r => console.log(r.status, await r.text()))"'
   ```
4. 向用户汇报：提交哈希、CI Run ID、新镜像短 ID、容器 `healthy` 状态及线上地址 `https://wedding-a.rtcwhd0726.top`。

**完成标准**：容器处于 `healthy` 状态，且 `/api/health` 返回 `200 {"status":"ok"}`。

## Common Mistakes

- **写错登录环境变量名**：误用 `ADMIN_PIN` 或 `SESSION_SECRET` 会导致登录接口返回 HTTP 500；必须使用 `ADMIN_PASSCODE` 与 `AUTH_SECRET`。
- **以 `root` 直接执行 `docker compose pull`**：Docker 镜像仓凭证存放在 `/home/ubuntu/.docker/config.json`，直接以 `root` 拉取会报 `pull access denied`，必须套一层 `sudo -u ubuntu bash -c '...'`。
- **在容器内使用 `wget` / `curl` 验活**：生产精简镜像未安装 `wget`/`curl`，直接用 `docker exec wedding-web node -e "fetch(...)"`。
- **忘记保留硬红线**：任何发布改动均不得破坏帮手硬脱敏、`/api/mcp` 接口或零外部 CDN 约定。
