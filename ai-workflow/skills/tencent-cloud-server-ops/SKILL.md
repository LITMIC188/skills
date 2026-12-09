---
name: tencent-cloud-server-ops
description: Manage and control Tencent Cloud servers (CVM, Lighthouse) and execute remote commands via TAT using Tencent Cloud official MCP servers (mcp-server-cvm, mcp-server-tat) and tccli CLI. Use when the user asks to inspect, start, stop, reboot, configure firewall/security groups, deploy apps, or run shell commands on Tencent Cloud servers.
---
# Tencent Cloud Server Operations (MCP + tccli)

Standard operating procedures for controlling Tencent Cloud servers (**CVM** and **Lighthouse**) and executing remote commands via **TAT (TencentCloud Automation Tools)**.

## Tool Priority

1. **Prefer Official MCP Servers** when loaded in the session:
   - `tencent-cvm` (`mcp-server-cvm`): CVM instance & network management.
   - `tencent-tat` (`mcp-server-tat`): Execute Shell/PowerShell commands inside CVM and Lighthouse instances without SSH.
   - `tencent-lighthouse` (if configured via hosted MCP or MCPhub): Lighthouse instance, monitoring, and firewall management.
2. **Fallback / Extended Control via `tccli`**:
   - Use `tccli` for Lighthouse operations, bulk queries, or any API not exposed by loaded MCP tools.
   - Always verify parameters with `tccli <service> <action> --help` before running unfamiliar commands.

## Mandatory Safety Guardrails

- **Query Before Modify**: Always run `Describe*` (e.g., `DescribeInstances`, `DescribeRegions`) first to obtain real `InstanceId` values and current states. Never guess or use placeholder IDs.
- **Confirm Destructive Operations**: Before running `StopInstances`, `RebootInstances`, `TerminateInstances`, firewall rule deletions, or destructive TAT shell commands (`rm -rf`, `systemctl stop`, etc.), explicitly state the target instance ID, region, and impact, and get user confirmation.
- **Do Not Mix CVM and Lighthouse APIs**:
  - CVM uses `tccli cvm ...` (instance IDs like `ins-xxxxxxxx`).
  - Lighthouse uses `tccli lighthouse ...` (instance IDs like `lhins-xxxxxxxx`).
  - TAT (`tccli tat RunCommand`) works on **both** CVM and Lighthouse instances (requires TAT agent running on the instance).
- **Least Privilege Credentials**: Never print, log, or commit `TENCENTCLOUD_SECRET_ID` / `TENCENTCLOUD_SECRET_KEY`. Recommend a CAM sub-account with minimal CVM/Lighthouse/TAT policies.

## Common `tccli` Commands

### 1. Verify Credentials & Regions
```bash
tccli cvm DescribeRegions
tccli lighthouse DescribeRegions
```

### 2. List Instances
```bash
# CVM
tccli cvm DescribeInstances --region ap-guangzhou

# Lighthouse (轻量应用服务器)
tccli lighthouse DescribeInstances --region ap-guangzhou
```

### 3. Remote Command Execution via TAT (No SSH Required)
```bash
# Run a shell command on CVM or Lighthouse (Content must be Base64 encoded or plain depending on CLI version; verify with --help)
tccli tat RunCommand \
  --region ap-guangzhou \
  --InstanceIds '["lhins-xxxxxxxx"]' \
  --CommandType SHELL \
  --Content "$(printf 'uptime && df -h' | base64 -w 0)"

# Check invocation result
tccli tat DescribeInvocationTasks --region ap-guangzhou --Filters '[{"Name":"invocation-id","Values":["inv-xxxxxxxx"]}]'
```

### 4. Firewall / Security Group Inspection
```bash
# Lighthouse firewall rules
tccli lighthouse DescribeFirewallRules --region ap-guangzhou --InstanceId lhins-xxxxxxxx

# CVM security groups
tccli vpc DescribeSecurityGroups --region ap-guangzhou
```

## Credential Setup (`tccli`)

If `tccli` is not yet configured on a machine, guide the user to run:
```bash
tccli configure
```
Or set environment variables:
- `TENCENTCLOUD_SECRET_ID`
- `TENCENTCLOUD_SECRET_KEY`
- `TENCENTCLOUD_REGION` (e.g. `ap-guangzhou`, `ap-shanghai`, `ap-beijing`, `ap-singapore`)
