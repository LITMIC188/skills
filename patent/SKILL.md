---
name: patent
description: 专利研究：现有技术检索、权利要求逐要素映射、专利景观统计、可专利性证据整理及实施自由（FTO）初步筛查。用于发明技术或产品相关的专利研究；输出可复核的证据、风险与待核验问题，不办理申请或出具正式法律意见。
license: MIT + Commons Clause
metadata:
  version: "1.1.0"
  author: "borghei"
  upstream: "AYazdan/claude-skills/research/patent"
  category: "research"
  domain: "research"
  updated: "2026-10-14"
  tags: "patent, ip, prior-art, freedom-to-operate, patentability, claims, landscape"
---

# 专利研究

将研究问题转化为检索记录、逐要素证据及待核验风险。遵循当前项目的协作、工具及权限规则；技能不改变已有授权范围。

## 确定任务

从已有材料提取技术问题、方案和拟保护要素。根据任务确定目标辖区、相关日期或商业活动时间、已知文献和产品特征；只追问影响当前分析的缺项。缺失信息保持“未知”，不默认美国规则。区分拟提交截止日、申请/优先权日期、披露日期与检索时间。

按任务读取参考资料，不一次加载全部：

- 现有技术检索：读取 [检索策略](references/prior-art-search-strategy.md)。
- 权利要求映射或景观统计：读取 [映射与景观](references/claim-mapping-and-landscape.md)。
- 可专利性证据或 FTO 初筛：读取 [FTO 与证据审查](references/freedom-to-operate-and-patentability.md)；涉及逐要素比较时再读取映射资料。
- 需要运行脚本：读取 [输入与输出约定](references/script-inputs.md)。普通解释和小规模人工比较无需运行脚本。

## 获取并核验证据

使用当前可用的搜索、浏览或文档提取工具；脚本本身不联网，也不执行数据库检索。数据库表达式按实际站点语法调整，记录实际执行的查询和过滤条件。工具或数据库不可用时说明缺口；把计划、尝试和成功取得的结果分开。

法律规则、期限、费用、数据库语法及法律状态在实际使用时核验官方来源，记录适用辖区和核验日期。优先使用相关专利局、官方登记簿、正式法律文本及官方审查指南；无法核验时保留待核验状态。

每项关键判断关联公开号/文献标识、版本或种类代码、来源链接、权利要求号/段落/页码、披露或公开日期、访问日期。法律状态另附官方查询来源与查询日期。区分原文事实、申请人自述、研究者推断和未知；翻译核对关键原文并标注机器翻译。

## 整理结果

- 检索：保存数据库、实际查询、过滤条件、时间、命中及筛选记录。未命中只说明本次检索结果。
- 映射：逐项列出技术要素与原文位置；单篇文献披露线索和多篇组合线索分别记录。
- 景观：声明数据来源、辖区、检索范围、统计日期和去重规则，分别报告公开号与已知同族数量。低样本量表述为“当前数据集低覆盖”。
- 可专利性/FTO：输出证据缺口、风险和后续核验事项。申请人自评、脚本统计和“未发现”结果不构成法律结论；正式意见由有资质的专利专业人士审阅。

研究授权不包含提交申请、付费购买、联系第三方或公开未公开的发明材料；实施这些动作须有对应的用户授权。报告沿用用户指定的语言、格式和输出目录，不自行扩大交付范围。

## 本地辅助脚本

使用 Python 3.10+，三个脚本仅依赖标准库。输入支持 UTF-8 与 UTF-8 BOM；输出为 UTF-8。成功返回 0，输入/读写错误返回 2。缺项按各脚本约定保留未知或报错。

以下为当前工作目录的 PowerShell 示例。其他安装位置以本次读取的 `SKILL.md` 所在目录为技能根目录；输入和输出文件放在当前任务获准写入的目录。

```powershell
$skillRoot = Join-Path (Get-Location).Path '.agents\skills\知识库\patent'
python -B -X utf8 "$skillRoot\scripts\prior_art_search_planner.py" --input '.\invention.json' --format markdown --output '.\search-plan.md'
python -B -X utf8 "$skillRoot\scripts\claim_landscape_mapper.py" --input '.\patents.json' --format markdown --output '.\landscape.md'
python -B -X utf8 "$skillRoot\scripts\patentability_scorer.py" --input '.\patentability.json' --format markdown --output '.\evidence-review.md'
```

`patentability_scorer.py` 保留原文件名以兼容入口，现输出证据与风险清单；已移除分数、百分比及自动申请建议。检索计划中的 `prior_art_cutoff` 仅是显式请求的公开日期过滤上限，不判断文献的法律资格；`filing_deadline` 只用于计划安排。

修改脚本后在可写工作目录执行回归验证：

```powershell
python -B -X utf8 -m unittest discover -s "$skillRoot\tests" -v
```
