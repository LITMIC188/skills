"""USPTO 35 USC 112(b) 专利权利要求自动化分析器。

依据 `skills/patent-claims-analyzer/SKILL.md` 定义的接口与输出结构实现：
- 先决基础检查（Antecedent Basis, MPEP 2173.05(e)）
- 明确性检查（Definiteness, 35 USC 112(b) / MPEP 2173.05(b)/(d)/(h)）
- 权利要求结构与从属关系校验（Claim Structure, 35 USC 112(d)/(f)）
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any


# 主观/程度类不明确术语及建议
SUBJECTIVE_TERMS: dict[str, tuple[str, str, str]] = {
    "substantially": (
        "important",
        "MPEP 2173.05(b)",
        "在说明书中为 'substantially' 提供明确量化标准，或改用客观数值范围",
    ),
    "approximately": (
        "important",
        "MPEP 2173.05(b)",
        "明确 'approximately' 的公差范围或参考说明书定义",
    ),
    "about": (
        "minor",
        "MPEP 2173.05(b)",
        "确认说明书给出了 'about' 的容差界限，避免范围模糊",
    ),
    "effectively": (
        "important",
        "MPEP 2173.05(b)",
        "用可测量的客观技术效果或参数替代主观副词 'effectively'",
    ),
    "efficiently": (
        "important",
        "MPEP 2173.05(b)",
        "以具体性能指标替代主观术语 'efficiently'",
    ),
    "aesthetically pleasing": (
        "critical",
        "MPEP 2173.05(b)",
        "删除纯主观审美表述，改为客观结构特征",
    ),
}

# 无参照基准的相对术语
RELATIVE_TERMS: tuple[str, ...] = (
    "large",
    "small",
    "thin",
    "thick",
    "high",
    "low",
    "fast",
    "slow",
    "wide",
    "narrow",
    "strong",
    "weak",
)

# 歧义/可选表述
AMBIGUOUS_PATTERNS: list[tuple[str, str, str, str, str]] = [
    (
        r"\band/or\b",
        "minor",
        "and/or",
        "使用歧义连接词 'and/or'，可能引发范围不清",
        "改写为 'at least one of A and B' 或明确的 Markush 群组表述",
    ),
    (
        r"\boptionally\b",
        "important",
        "optionally",
        "权利要求中使用 'optionally' 可能导致限定范围不明确",
        "将可选特征拆分为从属权利要求",
    ),
    (
        r"\bpreferably\b",
        "important",
        "preferably",
        "权利要求中使用 'preferably' 不具备明确限定力",
        "删除 'preferably' 并将优选特征移至从属权利要求",
    ),
    (
        r"\bsuch as\b",
        "minor",
        "such as",
        "使用示例性短语 'such as' 可能引发限定性争议",
        "明确改写为封闭/开放限定或拆至从属权利要求",
    ),
    (
        r"\be\.g\.\b",
        "important",
        "e.g.",
        "权利要求中不应使用举例缩写 'e.g.'",
        "移除示例性缩写，将具体实施方式写入从属权利要求",
    ),
]

# 常见英文停用词（过滤非技术名词）
STOP_WORDS: set[str] = {
    "a", "an", "the", "said", "of", "in", "to", "for", "with", "on", "at",
    "by", "from", "as", "is", "are", "be", "being", "been", "that", "which",
    "who", "whom", "this", "these", "those", "and", "or", "not", "wherein",
    "whereby", "comprising", "consisting", "having", "including", "further",
    "claim", "claims", "method", "system", "apparatus", "device", "configured",
    "adapted", "operable", "coupled", "connected", "least", "one", "more",
    "first", "second", "third", "plurality", "each", "any", "same", "other",
    "step", "steps", "following", "above", "below", "thereof", "therein",
    "thereto", "thereby", "into", "onto", "over", "under", "between", "through",
    "during", "before", "after", "when", "if", "then", "than", "such", "about",
}

TRANSITION_RE = re.compile(
    r"\b(comprising|consisting\s+essentially\s+of|consisting\s+of|including|having|containing)\b",
    re.IGNORECASE,
)
DEPENDENCY_RE = re.compile(
    r"\b(?:of|according\s+to|as\s+(?:claimed|recited|defined)\s+in)\s+claims?\s+(\d+(?:\s*(?:,|or|and|to|-)\s*\d+)*)",
    re.IGNORECASE,
)
MEANS_RE = re.compile(r"\b(means\s+for|step\s+for)\b", re.IGNORECASE)
CLAIM_START_RE = re.compile(r"(?m)^\s*(\d+)\.\s+")


@dataclass
class ParsedClaim:
    """单条解析后的权利要求结构。"""

    number: int
    text: str
    is_dependent: bool = False
    parent_numbers: list[int] = field(default_factory=list)
    claim_type: str = "unknown"
    introduced_terms: set[str] = field(default_factory=set)


class ClaimsAnalyzer:
    """USPTO 35 USC 112(b) 专利权利要求自动化合规分析器。"""

    def parse_claims(self, claims_text: str) -> list[ParsedClaim]:
        """将权利要求书文本拆分为按编号组织的 ParsedClaim 列表。"""
        matches = list(CLAIM_START_RE.finditer(claims_text or ""))
        claims: list[ParsedClaim] = []
        if not matches:
            stripped = (claims_text or "").strip()
            if stripped:
                claims.append(self._build_claim(1, stripped))
            return claims

        for idx, match in enumerate(matches):
            num = int(match.group(1))
            start = match.end()
            end = matches[idx + 1].start() if idx + 1 < len(matches) else len(claims_text)
            body = claims_text[start:end].strip()
            claims.append(self._build_claim(num, body))
        return claims

    def _build_claim(self, number: int, text: str) -> ParsedClaim:
        parents: list[int] = []
        dep_match = DEPENDENCY_RE.search(text)
        if dep_match:
            parents = [int(n) for n in re.findall(r"\d+", dep_match.group(1))]
        is_dep = bool(parents)
        claim_type = self._detect_claim_type(text)
        introduced = self._extract_introduced_terms(text)
        return ParsedClaim(
            number=number,
            text=text,
            is_dependent=is_dep,
            parent_numbers=parents,
            claim_type=claim_type,
            introduced_terms=introduced,
        )

    @staticmethod
    def _detect_claim_type(text: str) -> str:
        head = text[:160].lower()
        if any(k in head for k in ("method", "process", "computer-implemented method")):
            return "method"
        if any(k in head for k in ("computer-readable", "non-transitory", "storage medium")):
            return "medium"
        if any(k in head for k in ("system", "architecture", "platform")):
            return "system"
        if any(k in head for k in ("apparatus", "device", "assembly", "valve", "regulator")):
            return "apparatus"
        if any(k in head for k in ("composition", "compound", "formulation", "material")):
            return "composition"
        return "other"

    @staticmethod
    def _normalize_term(raw: str) -> str:
        tokens = [t.lower() for t in re.findall(r"[A-Za-z][A-Za-z0-9\-]*", raw)]
        while tokens and tokens[0] in ("first", "second", "third", "at", "least", "one", "plurality", "of"):
            tokens.pop(0)
        return " ".join(tokens).strip()

    def _extract_introduced_terms(self, text: str) -> set[str]:
        terms: set[str] = set()
        # 匹配 "a/an/one/at least one/a plurality of <名词短语>"
        pattern = re.compile(
            r"\b(?:a|an|one|at\s+least\s+one|a\s+plurality\s+of)\s+"
            r"([A-Za-z][A-Za-z0-9\-]*(?:\s+[A-Za-z][A-Za-z0-9\-]*){0,2})",
            re.IGNORECASE,
        )
        for m in pattern.finditer(text):
            phrase = self._normalize_term(m.group(1))
            if not phrase:
                continue
            words = phrase.split()
            # 保留完整短语及末尾核心名词，便于后续匹配
            filtered = [w for w in words if w not in STOP_WORDS]
            if filtered:
                terms.add(" ".join(filtered))
                terms.add(filtered[-1])
        return terms

    def _collect_ancestor_terms(
        self,
        claim: ParsedClaim,
        by_num: dict[int, ParsedClaim],
        visited: set[int] | None = None,
    ) -> set[str]:
        visited = visited or set()
        inherited: set[str] = set()
        for pnum in claim.parent_numbers:
            if pnum in visited or pnum not in by_num:
                continue
            visited.add(pnum)
            parent = by_num[pnum]
            inherited.update(parent.introduced_terms)
            inherited.update(self._collect_ancestor_terms(parent, by_num, visited))
        return inherited

    def analyze_claims(self, claims_text: str) -> dict[str, Any]:
        """执行全面合规检查并返回标准分析结果字典。"""
        claims = self.parse_claims(claims_text)
        by_num = {c.number: c for c in claims}
        issues: list[dict[str, Any]] = []

        # 1. 编号连续性检查
        expected_nums = list(range(1, len(claims) + 1))
        actual_nums = [c.number for c in claims]
        if claims and actual_nums != expected_nums:
            issues.append(
                {
                    "category": "claim_structure",
                    "severity": "important",
                    "claim_number": actual_nums[0],
                    "term": f"numbering {actual_nums}",
                    "description": f"Claim numbering {actual_nums} is not sequential starting from 1",
                    "mpep_cite": "MPEP 608.01(j)",
                    "suggestion": "Renumber claims sequentially starting from 1 without gaps or duplicates",
                }
            )

        for claim in claims:
            self._check_structure(claim, by_num, issues)
            self._check_antecedent_basis(claim, by_num, issues)
            self._check_definiteness(claim, issues)

        critical_cnt = sum(1 for i in issues if i["severity"] == "critical")
        important_cnt = sum(1 for i in issues if i["severity"] == "important")
        minor_cnt = sum(1 for i in issues if i["severity"] == "minor")

        penalty = critical_cnt * 15 + important_cnt * 6 + minor_cnt * 2
        score = max(0, 100 - penalty)

        independent_cnt = sum(1 for c in claims if not c.is_dependent)
        dependent_cnt = sum(1 for c in claims if c.is_dependent)

        return {
            "claim_count": len(claims),
            "independent_count": independent_cnt,
            "dependent_count": dependent_cnt,
            "compliance_score": score,
            "total_issues": len(issues),
            "critical_issues": critical_cnt,
            "important_issues": important_cnt,
            "minor_issues": minor_cnt,
            "claims_summary": [
                {
                    "claim_number": c.number,
                    "type": c.claim_type,
                    "is_dependent": c.is_dependent,
                    "parents": c.parent_numbers,
                }
                for c in claims
            ],
            "issues": issues,
        }

    def _check_structure(
        self,
        claim: ParsedClaim,
        by_num: dict[int, ParsedClaim],
        issues: list[dict[str, Any]],
    ) -> None:
        # 独立权利要求过渡词检查
        if not claim.is_dependent and not TRANSITION_RE.search(claim.text):
            issues.append(
                {
                    "category": "claim_structure",
                    "severity": "important",
                    "claim_number": claim.number,
                    "term": "missing transition",
                    "description": "Independent claim lacks a standard transitional phrase (e.g., 'comprising', 'consisting of')",
                    "mpep_cite": "MPEP 2111.03",
                    "suggestion": "Insert an appropriate transitional phrase such as 'comprising:' after the preamble",
                }
            )

        # 从属权利要求引用合法性检查
        if claim.is_dependent:
            for pnum in claim.parent_numbers:
                if pnum not in by_num or pnum >= claim.number:
                    issues.append(
                        {
                            "category": "claim_structure",
                            "severity": "critical",
                            "claim_number": claim.number,
                            "term": f"claim {pnum}",
                            "description": f"Dependent claim {claim.number} references invalid or non-preceding claim {pnum}",
                            "mpep_cite": "MPEP 608.01(n)",
                            "suggestion": "Ensure each dependent claim refers only to an existing preceding claim",
                        }
                    )
            if len(claim.parent_numbers) > 1:
                for pnum in claim.parent_numbers:
                    parent = by_num.get(pnum)
                    if parent and len(parent.parent_numbers) > 1:
                        issues.append(
                            {
                                "category": "claim_structure",
                                "severity": "critical",
                                "claim_number": claim.number,
                                "term": f"multiple dependent on claim {pnum}",
                                "description": f"Multiple dependent claim {claim.number} depends on another multiple dependent claim {pnum}",
                                "mpep_cite": "MPEP 608.01(n)",
                                "suggestion": "Eliminate chained multiple dependencies (prohibited under 35 USC 112(e))",
                            }
                        )

        # Means-plus-function 提示
        mpf = MEANS_RE.search(claim.text)
        if mpf:
            issues.append(
                {
                    "category": "claim_structure",
                    "severity": "important",
                    "claim_number": claim.number,
                    "term": mpf.group(1),
                    "description": f"Functional language '{mpf.group(1)}' invokes 35 USC 112(f); verify corresponding structure in specification",
                    "mpep_cite": "MPEP 2181",
                    "suggestion": "Replace with structural elements or verify clear algorithmic/structural disclosure in the specification",
                }
            )

    def _check_antecedent_basis(
        self,
        claim: ParsedClaim,
        by_num: dict[int, ParsedClaim],
        issues: list[dict[str, Any]],
    ) -> None:
        ancestor_terms = self._collect_ancestor_terms(claim, by_num)
        seen_terms = set(ancestor_terms)
        flagged: set[str] = set()

        # 按出现顺序扫描引入词（a/an/...）与回指词（said/the）
        token_re = re.compile(
            r"\b(a|an|one|at\s+least\s+one|a\s+plurality\s+of|said|the)\s+"
            r"([A-Za-z][A-Za-z0-9\-]*(?:\s+[A-Za-z][A-Za-z0-9\-]*)?)",
            re.IGNORECASE,
        )
        for m in token_re.finditer(claim.text):
            det = m.group(1).lower()
            raw_phrase = m.group(2)
            norm = self._normalize_term(raw_phrase)
            if not norm:
                continue
            words = [w for w in norm.split() if w not in STOP_WORDS]
            if not words:
                continue
            head_noun = words[-1]
            full_clean = " ".join(words)

            if det in ("said", "the"):
                # 忽略句首对自身权利要求类型的引用，如 "The method of claim 1"
                if claim.is_dependent and m.start() < 40 and head_noun in (
                    "method", "system", "apparatus", "device", "medium", "composition", "process",
                ):
                    continue
                if full_clean not in seen_terms and head_noun not in seen_terms:
                    # 仅对 'said <term>' 判为 critical，对明显未引入的 'the <term>' 判为 important
                    if det == "said" and head_noun not in flagged:
                        flagged.add(head_noun)
                        issues.append(
                            {
                                "category": "antecedent_basis",
                                "severity": "critical",
                                "claim_number": claim.number,
                                "term": f"{det} {raw_phrase}",
                                "description": f"Term '{full_clean}' used with '{det}' before first introduction",
                                "mpep_cite": "MPEP 2173.05(e)",
                                "suggestion": f"Introduce with 'a/an {full_clean}' before referencing '{det} {full_clean}', or verify antecedent in parent claim",
                            }
                        )
                    elif det == "the" and head_noun not in flagged and len(head_noun) > 3:
                        # 避免对常见抽象词误报，聚焦具象元件/参数名
                        if not re.search(r"\bthe\s+" + re.escape(raw_phrase) + r"\s+of\b", claim.text, re.IGNORECASE):
                            flagged.add(head_noun)
                            issues.append(
                                {
                                    "category": "antecedent_basis",
                                    "severity": "important",
                                    "claim_number": claim.number,
                                    "term": f"the {raw_phrase}",
                                    "description": f"Potential missing antecedent basis for 'the {full_clean}'",
                                    "mpep_cite": "MPEP 2173.05(e)",
                                    "suggestion": f"Introduce '{full_clean}' with 'a/an' on first use or confirm antecedent exists in an ancestor claim",
                                }
                            )
            else:
                seen_terms.add(full_clean)
                seen_terms.add(head_noun)

    def _check_definiteness(
        self,
        claim: ParsedClaim,
        issues: list[dict[str, Any]],
    ) -> None:
        text_lower = claim.text.lower()

        # 主观术语
        for term, (severity, mpep, suggestion) in SUBJECTIVE_TERMS.items():
            if re.search(r"\b" + re.escape(term) + r"\b", text_lower):
                issues.append(
                    {
                        "category": "definiteness",
                        "severity": severity,
                        "claim_number": claim.number,
                        "term": term,
                        "description": f"Subjective or degree term '{term}' may render claim indefinite under 35 USC 112(b) without objective standard",
                        "mpep_cite": mpep,
                        "suggestion": suggestion,
                    }
                )

        # 相对术语（未紧跟比较级参照如 "than" 或数值单位时提醒）
        for rterm in RELATIVE_TERMS:
            m = re.search(r"\b" + re.escape(rterm) + r"\b", text_lower)
            if m:
                window = text_lower[m.start() : m.end() + 40]
                if "than" not in window and not re.search(r"\d", window):
                    issues.append(
                        {
                            "category": "definiteness",
                            "severity": "minor",
                            "claim_number": claim.number,
                            "term": rterm,
                            "description": f"Relative term '{rterm}' appears without an explicit reference baseline in claim",
                            "mpep_cite": "MPEP 2173.05(b)",
                            "suggestion": f"Provide an objective reference value or threshold defining '{rterm}'",
                        }
                    )

        # 歧义/可选表达
        for pat, severity, label, desc, suggestion in AMBIGUOUS_PATTERNS:
            if re.search(pat, claim.text, re.IGNORECASE):
                issues.append(
                    {
                        "category": "definiteness",
                        "severity": severity,
                        "claim_number": claim.number,
                        "term": label,
                        "description": desc,
                        "mpep_cite": "MPEP 2173.05(d)",
                        "suggestion": suggestion,
                    }
                )


def main() -> None:
    """命令行入口：支持从文件或标准输入读取权利要求并输出 JSON 分析结果。"""
    import argparse
    import json
    import sys
    from pathlib import Path

    parser = argparse.ArgumentParser(description="USPTO 35 USC 112(b) Patent Claims Analyzer")
    parser.add_argument("input_file", nargs="?", help="权利要求文本文件路径（省略则从 stdin 读取）")
    args = parser.parse_args()

    if args.input_file:
        text = Path(args.input_file).read_text(encoding="utf-8")
    else:
        text = sys.stdin.read()

    analyzer = ClaimsAnalyzer()
    print(json.dumps(analyzer.analyze_claims(text), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
