# 脚本输入与输出

运行脚本时读取此文。三个入口均接受 `--input`、`--format json|markdown`（默认 JSON）、`--output`（省略则输出到控制台）。日期使用有效的 `YYYY-MM-DD`；布尔值用 JSON 的 `true`/`false`，不加引号。未知可选字段通过省略表达，不能以 `null` 替代预期类型。写入目录须已存在且属于当前授权范围。

## 检索计划：prior_art_search_planner.py

所有输入字段可选；空对象仍产生带缺口说明的检索计划。

```json
{
  "invention_title": "阀门测试方法",
  "novel_elements": ["要素 A", "要素 B"],
  "keywords": [["pressure regulator", "减压阀"], ["test bench", "试验台"]],
  "classifications": ["G01M13/00"],
  "classification_scheme": "IPC",
  "jurisdictions": ["CN", "EP"],
  "filing_deadline": "2026-12-01",
  "non_patent_search_areas": ["技术标准", "期刊论文"]
}
```

示例分类仅展示格式，需核验实际相关性。`classification_scheme` 只允许 CPC/IPC；缺省 CPC 时报告注明假设。关键词为同义词组的二维字符串列表。已配置辖区为 US/EP/JP/CN/WO，其他字符串代码保留为待核实来源；没有辖区时不默认美国。

`prior_art_cutoff` 是可选的独立日期字段。未提供时不生成日期过滤；不要从计划截止日自动填入。拟申请/优先权日期与适用规则需另行研究，公开日期过滤不能取代法律资格判断。

输出包含 `patent_searches`、`non_patent_searches`、`warnings` 和 `search_log_template`。每个专利搜索项含 `database`、`for_jurisdiction`、概念式 `primary_query`、`query_mode`、`search_executed: false` 及 `filters`。上限在过滤项中名为 `publication_date_max_requested`。实际检索后另存查询日志，不能将生成计划标成已执行。

## 景观统计：claim_landscape_mapper.py

必填 `as_of`（数据报告日期）和 `patents`（列表，可为空）；每条记录必填非空的公开号 `id`。其余可选。

```json
{
  "landscape_name": "演示样本",
  "as_of": "2026-10-14",
  "scope": {
    "jurisdictions": ["CN"],
    "sources": ["演示数据，未检索"],
    "search_query": "示例查询"
  },
  "patents": [
    {
      "id": "DEMO-1",
      "title": "示例记录，非真实专利",
      "assignee": "示例权利人",
      "family_id": "DEMO-FAMILY",
      "primary_classification": "示例分类",
      "status": "unknown"
    }
  ]
}
```

`scope` 可含字符串列表 `jurisdictions`/`sources`、字符串 `search_query`、日期 `date_from`/`date_to`；起日不得晚于止日。缺失或空的辖区、来源及查询报告为未提供。该范围描述输入样本，脚本不会联网核验或据此过滤记录；`as_of` 也不是自动状态核验时间。

记录可含字符串 `title`、`assignee`、`family_id`、`primary_classification`；日期 `filing_date`/`publication_date`；布尔 `issued`；字符串列表 `classifications`；非负整数 `independent_claim_count`/`citation_count`/`family_size`。`claim_type` 为 method/system/apparatus/composition/use/combination；`status` 为 active/expired/pending/abandoned/unknown，均是提供者填写的值。缺失法律状态保留未知。

相同公开号且内容一致只计一次；相同公开号内容冲突报错。输入前统一公开号格式与同族体系，确认同族归属；没有 `family_id` 的记录不假设为独立发明。

输出 `summary` 统计公开号，`family_statistics` 独立统计已知同族与未知同族记录；`low_dataset_coverage`（样本计数 ≤2）和 `high_dataset_density`（样本计数 ≥5）只是本样本的提示阈值。`scope`、`coverage_limits` 保留研究范围和限制。少量或空样本不代表技术空白、没有竞争或 FTO 已通过。

## 证据与风险清单：patentability_scorer.py

所有输入字段可选，缺失保持未知；保留旧文件名，输出已改变。

```json
{
  "invention_title": "演示发明",
  "filing_jurisdiction": "CN",
  "novel_elements": ["要素 A", "要素 B"],
  "closest_prior_art": [
    {
      "reference": "演示文献 R1",
      "discloses_elements": ["要素 A"],
      "publication_date": "2025-03-15",
      "source_url": "https://example.org/reference",
      "claim_location": "示例段落 12"
    }
  ],
  "would_be_obvious_to_skilled_artisan": true,
  "useful_for_stated_purpose": true,
  "specification_enables_construction": true,
  "subject_matter_category": "system",
  "commercial_success_evidence": "high",
  "long_felt_need_evidence": "low"
}
```

文献示例与链接仅用于格式说明。`reference`、`publication_number`、`source_url`、`claim_location` 为可选非空字符串；`publication_date` 为日期；`discloses_elements` 为非空字符串组成的列表。文献日期只记录，不自动判断法律上的现有技术资格。报告保留 `supplied_references` 并列出 `evidence_gaps`。

三个自评字段必须是布尔值；`subject_matter_category` 为 method/system/composition/software/diagnostic/business/other；两项次要证据为 low/medium/high。这些值是申请人陈述，不能抵消已有风险，也不证明法律条件满足。

输出含 `assessment_basis`、`dimensions`、`secondary_evidence_context`、`supplied_references`、`evidence_gaps` 和 `chronology_status`。审查项含 `dimension`、`status`、`applicant_statement`、`risks_or_follow_up`。单篇全要素披露和多篇组合线索分开；缺少映射或文献时保持未知。

旧输出字段 `total_score`、`max_score`、`patentability_pct`、`recommendation` 已删除。景观旧字段 `white_space_candidates`/`crowded_zones` 也已由上述样本描述字段替代。依赖旧 JSON 的下游程序须改读新字段；命令入口保持兼容。
