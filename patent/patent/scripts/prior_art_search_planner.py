#!/usr/bin/env python3
"""Prepare a prior-art search plan from applicant-provided concepts.

The generated expressions are conceptual search prompts. They have not been
executed and require manual syntax adaptation for each database. An explicit
prior_art_cutoff is only a requested publication-date filter; it does not decide
legal prior-art qualification. filing_deadline is planning information only.

Input JSON fields (all optional): invention_title: string; novel_elements:
list[string]; keywords: list[list[string]]; classifications: list[string];
classification_scheme: CPC|IPC (defaults to CPC); jurisdictions: list[string]
(US|EP|JP|CN|WO); filing_deadline and prior_art_cutoff: YYYY-MM-DD;
non_patent_search_areas: list[string]. Unknown jurisdiction codes are retained
as unsupported entries for verification, not silently discarded.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path
from typing import Any


DATABASE_RECOMMENDATIONS = {
    "US": ["USPTO Patent Public Search", "Google Patents (US collection)"],
    "EP": ["EPO Espacenet", "Google Patents (EP collection)"],
    "JP": ["J-PlatPat", "Espacenet"],
    "CN": ["CNIPA patent search", "Espacenet"],
    "WO": ["WIPO PATENTSCOPE"],
}
GLOBAL_DATABASES = ["EPO Espacenet (worldwide collections)", "Google Patents (worldwide collections)"]
SUPPORTED_JURISDICTIONS = set(DATABASE_RECOMMENDATIONS)
CLASSIFICATION_SCHEMES = {"CPC", "IPC"}


def _require_string(value: Any, field: str, *, nonempty: bool = False) -> None:
    if not isinstance(value, str) or (nonempty and not value.strip()):
        raise ValueError(f"{field} must be {'a non-empty ' if nonempty else 'a '}string")


def _validate_date(value: Any, field: str) -> None:
    _require_string(value, field, nonempty=True)
    try:
        parsed_date = date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(f"{field} must be a valid YYYY-MM-DD date") from exc
    if parsed_date.isoformat() != value:
        raise ValueError(f"{field} must use YYYY-MM-DD format")


def validate_input(spec: Any) -> dict[str, Any]:
    if not isinstance(spec, dict):
        raise ValueError("input JSON root must be an object")
    for field in ("invention_title",):
        if field in spec:
            _require_string(spec[field], field)
    for field in ("filing_deadline", "prior_art_cutoff"):
        if field in spec:
            _validate_date(spec[field], field)
    for field in ("novel_elements", "classifications", "jurisdictions", "non_patent_search_areas"):
        if field in spec:
            if not isinstance(spec[field], list):
                raise ValueError(f"{field} must be a list of strings")
            for index, item in enumerate(spec[field]):
                _require_string(item, f"{field}[{index}]", nonempty=True)
    if "keywords" in spec:
        if not isinstance(spec["keywords"], list):
            raise ValueError("keywords must be a list of synonym lists")
        for group_index, group in enumerate(spec["keywords"]):
            if not isinstance(group, list):
                raise ValueError(f"keywords[{group_index}] must be a list of strings")
            for item_index, item in enumerate(group):
                _require_string(item, f"keywords[{group_index}][{item_index}]", nonempty=True)
    if "classification_scheme" in spec:
        _require_string(spec["classification_scheme"], "classification_scheme", nonempty=True)
        if spec["classification_scheme"].upper() not in CLASSIFICATION_SCHEMES:
            raise ValueError("classification_scheme must be CPC or IPC")
    return spec


def build_query_keyword(keywords: list[list[str]]) -> str:
    """Render human-readable keyword concepts, not executable database syntax."""
    return " AND ".join("(" + " OR ".join(group) + ")" for group in keywords if group)


def build_query_classification(classifications: list[str], scheme: str = "CPC") -> str:
    """Render classification concepts without asserting a database query syntax."""
    if not classifications:
        return ""
    return f"{scheme}: " + " OR ".join(classifications)


def _database_entry(database: str, jurisdiction: str, spec: dict[str, Any]) -> dict[str, Any]:
    cutoff = spec.get("prior_art_cutoff")
    filters = {}
    if cutoff:
        filters["publication_date_max_requested"] = cutoff
    return {
        "database": database,
        "for_jurisdiction": jurisdiction,
        "status": "concept plan; manual verification required",
        "primary_query": _conceptual_query(spec),
        "query_mode": "conceptual; manually adapt to this database's syntax",
        "search_executed": False,
        "filters": filters,
    }


def _conceptual_query(spec: dict[str, Any]) -> str:
    keyword_query = build_query_keyword(spec.get("keywords", []))
    class_query = build_query_classification(spec.get("classifications", []),
                                               spec.get("classification_scheme", "CPC").upper())
    parts = [part for part in (keyword_query, class_query) if part]
    return "Concepts to combine: " + ("; ".join(parts) if parts else "keywords/classifications not supplied")


def _warnings(spec: dict[str, Any]) -> list[str]:
    warnings = []
    if not spec.get("classifications"):
        warnings.append("No patent classification concepts supplied; keyword-only concepts can miss differently worded art.")
    if not spec.get("non_patent_search_areas"):
        warnings.append("Non-patent search areas are unknown; consider relevant papers, products, standards, and other disclosures.")
    if not spec.get("jurisdictions"):
        warnings.append("Target jurisdictions are unknown; no default jurisdiction was assumed.")
    else:
        unknown = [j for j in spec["jurisdictions"] if j.upper() not in SUPPORTED_JURISDICTIONS]
        if unknown:
            warnings.append("Unsupported jurisdiction code(s) require verification: " + ", ".join(unknown))
    if not spec.get("filing_deadline"):
        warnings.append("Filing deadline is unknown; search scheduling cannot be calibrated.")
    if not spec.get("prior_art_cutoff"):
        warnings.append("No prior_art_cutoff supplied; no publication-date filter is generated.")
    else:
        warnings.append("Requested publication-date filtering is a search convenience, not a legal prior-art qualification decision.")
    warnings.append("Searches have not been executed; confirm database coverage and adapt each conceptual query to the selected database.")
    return warnings


def build_plan(spec: dict[str, Any]) -> dict[str, Any]:
    spec = validate_input(spec)
    entries = []
    for jurisdiction in spec.get("jurisdictions", []):
        code = jurisdiction.upper()
        if code in DATABASE_RECOMMENDATIONS:
            entries.extend(_database_entry(db, code, spec) for db in DATABASE_RECOMMENDATIONS[code])
        else:
            entries.append({
                "database": None,
                "for_jurisdiction": jurisdiction,
                "status": "unsupported jurisdiction code; verify code and suitable search sources",
                "primary_query": _conceptual_query(spec),
                "query_mode": "conceptual; source and syntax require verification",
                "search_executed": False,
                "filters": ({"publication_date_max_requested": spec["prior_art_cutoff"]}
                            if spec.get("prior_art_cutoff") else {}),
            })
    entries.extend(_database_entry(db, "GLOBAL", spec) for db in GLOBAL_DATABASES)
    return {
        "invention_title": spec.get("invention_title", ""),
        "filing_deadline": spec.get("filing_deadline"),
        "prior_art_cutoff": spec.get("prior_art_cutoff"),
        "date_filter_note": "prior_art_cutoff is a requested publication-date search filter only; it does not determine legal prior-art qualification.",
        "classification_scheme": spec.get("classification_scheme", "CPC").upper(),
        "classification_scheme_note": "CPC is assumed only as the labeling scheme when omitted; confirm classifications and relevance.",
        "jurisdictions": spec.get("jurisdictions"),
        "jurisdiction_status": "unknown" if not spec.get("jurisdictions") else "provided; verify supported codes",
        "novel_elements": spec.get("novel_elements", []),
        "patent_searches": entries,
        "non_patent_searches": [
            {"source": source, "rationale": "Applicant-selected non-patent search area; coverage requires verification."}
            for source in spec.get("non_patent_search_areas", [])
        ],
        "citation_walking": [
            "For relevant hits, review backward and forward citations where the database supports it.",
            "Record non-patent literature and other cited disclosures.",
        ],
        "search_log_template": {
            "date_executed": "YYYY-MM-DD", "database": "", "query_as_run": "", "filters_as_run": "",
            "total_hits": 0, "relevant_hits": 0, "notes_per_relevant_hit": [],
        },
        "warnings": _warnings(spec),
    }


def render_markdown(plan: dict[str, Any]) -> str:
    lines = [f"# Prior-Art Search Plan — {plan.get('invention_title') or '(untitled)'}", "",
             f"**Filing deadline (planning only):** {plan.get('filing_deadline') or 'unknown'}",
             f"**Requested prior-art publication cutoff:** {plan.get('prior_art_cutoff') or 'none'}",
             f"**Classification scheme:** {plan['classification_scheme']}", "",
             f"> {plan['date_filter_note']}", "", "## Novel elements"]
    lines.extend(f"- {item}" for item in plan["novel_elements"])
    lines.extend(["", "## Patent search concepts"])
    for entry in plan["patent_searches"]:
        lines.append(f"### {entry['database'] or 'Unresolved source'} — {entry['for_jurisdiction']}")
        lines.append(f"Status: {entry['status']}")
        lines.extend(["", "```", entry["primary_query"], "```"])
        lines.append("Requested filters: " + (json.dumps(entry["filters"], ensure_ascii=False) if entry["filters"] else "none"))
        lines.append("")
    lines.extend(["## Non-patent search areas"])
    lines.extend(f"- {item['source']}" for item in plan["non_patent_searches"])
    lines.extend(["", "## Citation review"])
    lines.extend(f"- {item}" for item in plan["citation_walking"])
    lines.extend(["", "## Warnings"])
    lines.extend(f"- {warning}" for warning in plan["warnings"])
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Prepare a prior-art search plan")
    parser.add_argument("--input", required=True, help="JSON search-plan specification")
    parser.add_argument("--format", choices=["json", "markdown"], default="json")
    parser.add_argument("--output", help="Write UTF-8 output to this file instead of stdout")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    try:
        raw = Path(args.input).read_bytes()
        spec = json.loads(raw.decode("utf-8-sig"))
        plan = build_plan(spec)
        out = render_markdown(plan) if args.format == "markdown" else json.dumps(plan, indent=2, ensure_ascii=False)
        if args.output:
            Path(args.output).write_text(out + "\n", encoding="utf-8")
            print(f"wrote {args.output}", file=sys.stderr)
        else:
            print(out)
        return 0
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
