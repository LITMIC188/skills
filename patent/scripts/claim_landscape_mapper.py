#!/usr/bin/env python3
"""Summarize a supplied patent dataset without inferring legal conclusions.

Input JSON requires ``patents`` (a list of records with unique publication
``id`` values) and ``as_of`` (an ISO date). Optional ``scope`` fields are
``jurisdictions`` and ``sources`` (lists of strings), ``search_query``,
``date_from``, and ``date_to``. Missing scope fields are reported explicitly.
Record fields are optional except ``id``. Status is the provider-reported
value and is not independently verified.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from typing import Any

CLAIM_TYPES = {"method", "system", "apparatus", "composition", "use", "combination"}
STATUSES = {"active", "expired", "pending", "abandoned", "unknown"}
SCOPE_FIELDS = {"jurisdictions", "sources", "search_query", "date_from", "date_to"}


class InputError(ValueError):
    pass


def _date(value: Any, where: str) -> str:
    if not isinstance(value, str):
        raise InputError(f"{where} must be an ISO date string (YYYY-MM-DD)")
    try:
        parsed = date.fromisoformat(value)
    except ValueError as exc:
        raise InputError(f"{where} must be a valid ISO date (YYYY-MM-DD)") from exc
    if parsed.isoformat() != value:
        raise InputError(f"{where} must use YYYY-MM-DD format")
    return value


def _string(value: Any, where: str, *, nonempty: bool = False) -> str:
    if not isinstance(value, str) or (nonempty and not value.strip()):
        raise InputError(f"{where} must be {'a non-empty ' if nonempty else 'a '}string")
    return value


def _count(value: Any, where: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise InputError(f"{where} must be a non-negative integer")
    return value


def validate_input(state: Any) -> dict[str, Any]:
    if not isinstance(state, dict):
        raise InputError("root must be an object")
    if "as_of" not in state:
        raise InputError("as_of is required")
    _date(state["as_of"], "as_of")
    if "landscape_name" in state:
        _string(state["landscape_name"], "landscape_name")
    if "scope" in state and not isinstance(state["scope"], dict):
        raise InputError("scope must be an object")
    scope = dict(state.get("scope", {}))
    for key, value in scope.items():
        if key in ("jurisdictions", "sources"):
            if not isinstance(value, list) or any(not isinstance(v, str) or not v.strip() for v in value):
                raise InputError(f"scope.{key} must be a list of non-empty strings")
            if not value:
                scope[key] = "not provided"
        elif key in ("search_query",):
            _string(value, f"scope.{key}")
            if not value.strip():
                scope[key] = "not provided"
        elif key in ("date_from", "date_to"):
            _date(value, f"scope.{key}")
    if scope.get("date_from") not in (None, "not provided") and scope.get("date_to") not in (None, "not provided"):
        if scope["date_from"] > scope["date_to"]:
            raise InputError("scope.date_from must be on or before scope.date_to")
    if "patents" not in state or not isinstance(state["patents"], list):
        raise InputError("patents must be a list")

    seen: dict[str, dict[str, Any]] = {}
    for index, record in enumerate(state["patents"]):
        where = f"patents[{index}]"
        if not isinstance(record, dict):
            raise InputError(f"{where} must be an object")
        if "id" not in record:
            raise InputError(f"{where}.id is required")
        _string(record["id"], f"{where}.id", nonempty=True)
        for key in ("title", "assignee", "primary_classification", "family_id"):
            if key in record:
                _string(record[key], f"{where}.{key}", nonempty=(key in ("id", "family_id")))
        for key in ("filing_date", "publication_date"):
            if key in record:
                _date(record[key], f"{where}.{key}")
        if "issued" in record and not isinstance(record["issued"], bool):
            raise InputError(f"{where}.issued must be a boolean")
        if "classifications" in record:
            value = record["classifications"]
            if not isinstance(value, list) or any(not isinstance(v, str) or not v.strip() for v in value):
                raise InputError(f"{where}.classifications must be a list of non-empty strings")
        if "claim_type" in record:
            _string(record["claim_type"], f"{where}.claim_type")
            if record["claim_type"] not in CLAIM_TYPES:
                raise InputError(f"{where}.claim_type must be one of: {', '.join(sorted(CLAIM_TYPES))}")
        if "status" in record:
            _string(record["status"], f"{where}.status")
            if record["status"] not in STATUSES:
                raise InputError(f"{where}.status must be one of: {', '.join(sorted(STATUSES))}")
        for key in ("independent_claim_count", "citation_count", "family_size"):
            if key in record:
                _count(record[key], f"{where}.{key}")
        ident = record["id"]
        if ident in seen and seen[ident] != record:
            raise InputError(f"conflicting records for publication id {ident!r}")
        seen.setdefault(ident, record)
    # Exact duplicate publication IDs represent one publication record.
    return {**state, "scope": scope, "patents": list(seen.values())}


def cluster_by(patents: list[dict[str, Any]], key: str) -> dict[str, list[dict[str, Any]]]:
    out: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for p in patents:
        out[str(p.get(key) or "(unknown)")].append(p)
    return dict(out)


def by_year(patents: list[dict[str, Any]]) -> dict[str, int]:
    counts: Counter[str] = Counter()
    for p in patents:
        counts[p.get("filing_date", "")[:4] or "(unknown)"] += 1
    return dict(counts)


def heatmap(patents: list[dict[str, Any]]) -> list[dict[str, Any]]:
    cells: Counter[tuple[str, str]] = Counter()
    for p in patents:
        cells[(p.get("primary_classification") or "(unknown)", p.get("assignee") or "(unknown)")] += 1
    return [{"classification": cls, "assignee": assignee, "count": count}
            for (cls, assignee), count in sorted(cells.items())]


def coverage_by_classification(patents: list[dict[str, Any]], threshold: int = 5) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    counts = Counter(p.get("primary_classification") for p in patents if p.get("primary_classification"))
    low = [{"classification": cls, "publication_count": n,
            "note": "low_dataset_coverage; sample count only, not a technical white-space or patentability conclusion"}
           for cls, n in sorted(counts.items()) if n <= 2]
    high = [{"classification": cls, "publication_count": n,
             "note": "high_dataset_density; sample count only, not an FTO or infringement conclusion"}
            for cls, n in sorted(counts.items(), key=lambda x: (-x[1], x[0])) if n >= threshold]
    return low, high


def _coverage_limits(state: dict[str, Any], patents: list[dict[str, Any]]) -> dict[str, Any]:
    scope = state.get("scope", {})
    result = {field: scope.get(field, "not provided") for field in sorted(SCOPE_FIELDS)}
    result["recorded_publications"] = len(patents)
    result["limits"] = ["Counts reflect only supplied records and declared scope.",
                        "No completeness, legal status, validity, infringement, or technical white-space conclusion is made.",
                        "Status values are provider-reported and have not been officially verified."]
    return result


def map_landscape(state: dict[str, Any]) -> dict[str, Any]:
    state = validate_input(state)
    patents = state["patents"]
    status_counts = Counter(p.get("status", "unknown") for p in patents)
    low, high = coverage_by_classification(patents)
    family_members: dict[str, set[str]] = defaultdict(set)
    for p in patents:
        if p.get("family_id"):
            family_members[p["family_id"]].add(p["id"])
    return {
        "landscape_name": state.get("landscape_name", "not provided"),
        "as_of": state["as_of"],
        "scope": {field: state.get("scope", {}).get(field, "not provided") for field in sorted(SCOPE_FIELDS)},
        "coverage_limits": _coverage_limits(state, patents),
        "summary": {"total_publications": len(patents), "active_publications": status_counts["active"],
                    "expired_publications": status_counts["expired"], "pending_publications": status_counts["pending"],
                    "abandoned_publications": status_counts["abandoned"], "unknown_status_publications": status_counts["unknown"],
                    "status_source": "provider-reported; not officially verified"},
        "by_year": by_year(patents),
        "top_assignees": [{"assignee": a, "publication_count": n} for a, n in
                           Counter(p.get("assignee") for p in patents if p.get("assignee")).most_common(10)],
        "by_claim_type": dict(Counter(p.get("claim_type", "unknown") for p in patents)),
        "heatmap": heatmap(patents),
        "low_dataset_coverage": low,
        "high_dataset_density": high,
        "family_statistics": {"known_family_count": len(family_members),
                              "publications_with_known_family": sum(map(len, family_members.values())),
                              "publications_with_unknown_family": sum(1 for p in patents if not p.get("family_id")),
                              "publications_per_family": [{"family_id": fid, "publication_count": len(ids)}
                                                           for fid, ids in sorted(family_members.items())],
                              "counting_note": "Families are a separate grouping; publication counts remain distinct."}
    }


def render_markdown(report: dict[str, Any]) -> str:
    lines = [f"# Patent Landscape — {report['landscape_name']}", "",
             f"_as of {report['as_of']}_", "", "## Scope"]
    for field, value in report["scope"].items():
        lines.append(f"- {field}: {', '.join(value) if isinstance(value, list) else value}")
    lines.extend(["", "## Coverage limits"])
    lines.extend(f"- {limit}" for limit in report["coverage_limits"]["limits"])
    lines.extend([f"- Status source: {report['summary']['status_source']}", "", "## Summary",
                  f"- Publications in supplied data: {report['summary']['total_publications']}",
                  f"- Active / expired / pending / abandoned / unknown status: {report['summary']['active_publications']} / {report['summary']['expired_publications']} / {report['summary']['pending_publications']} / {report['summary']['abandoned_publications']} / {report['summary']['unknown_status_publications']}",
                  f"- Known families: {report['family_statistics']['known_family_count']}; publications with unknown family: {report['family_statistics']['publications_with_unknown_family']}", "",
                  "## Filings by year", "| Year | Publications |", "|---|---:|"])
    lines.extend(f"| {year} | {count} |" for year, count in sorted(report["by_year"].items()))
    for key, title in (("low_dataset_coverage", "Low dataset coverage"), ("high_dataset_density", "High dataset density")):
        lines.extend(["", f"## {title}"])
        entries = report[key]
        lines.extend([f"- {x['classification']}: {x['publication_count']} publications ({x['note']})" for x in entries] or ["- No classifications meet this sample-count threshold."])
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Summarize a supplied patent landscape dataset")
    parser.add_argument("--input", required=True)
    parser.add_argument("--format", choices=["json", "markdown"], default="json")
    parser.add_argument("--output")
    return parser.parse_args()


def main() -> int:
    # Keep CLI diagnostics and reports readable on Windows regardless of the
    # active console code page (including paths containing non-ASCII text).
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    args = parse_args()
    try:
        raw = Path(args.input).read_text(encoding="utf-8-sig")
        state = json.loads(raw)
        report = map_landscape(state)
        output = render_markdown(report) if args.format == "markdown" else json.dumps(report, indent=2, ensure_ascii=False)
        if args.output:
            Path(args.output).write_text(output, encoding="utf-8")
            print(f"wrote {args.output}", file=sys.stderr)
        else:
            sys.stdout.write(output)
        return 0
    except (OSError, UnicodeError, json.JSONDecodeError, InputError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
