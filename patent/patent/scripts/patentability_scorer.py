#!/usr/bin/env python3
"""Create an evidence and risk checklist from applicant-provided information.

This tool does not determine patentability or provide a filing recommendation.
All supplied assertions are documented as unverified applicant statements.

Input is a UTF-8 or UTF-8-with-BOM JSON object. Optional fields include:
  invention_title: string
  filing_jurisdiction: string (omission remains unknown)
  novel_elements: list[string]
  closest_prior_art: list[{reference: string, discloses_elements: list[string],
                           publication_date: YYYY-MM-DD}]
  would_be_obvious_to_skilled_artisan, useful_for_stated_purpose,
  specification_enables_construction: JSON booleans
  subject_matter_category: method|system|composition|software|diagnostic|business|other
  commercial_success_evidence, long_felt_need_evidence: low|medium|high

Usage: python patentability_scorer.py --input assessment.json [--format json|markdown]
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path
from typing import Any


CATEGORIES = {"method", "system", "composition", "software", "diagnostic", "business", "other"}
EVIDENCE_LEVELS = {"low", "medium", "high"}
BOOLEAN_FIELDS = {
    "would_be_obvious_to_skilled_artisan",
    "useful_for_stated_purpose",
    "specification_enables_construction",
}


def _string(value: Any, field: str, *, nonempty: bool = False) -> None:
    if not isinstance(value, str) or (nonempty and not value.strip()):
        raise ValueError(f"{field} must be {'a non-empty ' if nonempty else 'a '}string")


def validate_input(state: Any) -> dict[str, Any]:
    if not isinstance(state, dict):
        raise ValueError("input JSON root must be an object")
    for field in ("invention_title", "filing_jurisdiction"):
        if field in state:
            _string(state[field], field)
    for field in BOOLEAN_FIELDS:
        if field in state and type(state[field]) is not bool:
            raise ValueError(f"{field} must be a JSON boolean")
    for field in ("novel_elements",):
        if field in state:
            if not isinstance(state[field], list):
                raise ValueError(f"{field} must be a list of strings")
            for index, item in enumerate(state[field]):
                _string(item, f"{field}[{index}]", nonempty=True)
    if "closest_prior_art" in state:
        if not isinstance(state["closest_prior_art"], list):
            raise ValueError("closest_prior_art must be a list")
        for index, ref in enumerate(state["closest_prior_art"]):
            field = f"closest_prior_art[{index}]"
            if not isinstance(ref, dict):
                raise ValueError(f"{field} must be an object")
            for key in ("reference", "publication_number", "source_url", "claim_location"):
                if key in ref:
                    _string(ref[key], f"{field}.{key}", nonempty=True)
            if "discloses_elements" in ref:
                if not isinstance(ref["discloses_elements"], list):
                    raise ValueError(f"{field}.discloses_elements must be a list of strings")
                for item_index, item in enumerate(ref["discloses_elements"]):
                    _string(item, f"{field}.discloses_elements[{item_index}]", nonempty=True)
            if "publication_date" in ref:
                _string(ref["publication_date"], f"{field}.publication_date", nonempty=True)
                try:
                    parsed_date = date.fromisoformat(ref["publication_date"])
                except ValueError as exc:
                    raise ValueError(f"{field}.publication_date must be a valid YYYY-MM-DD date") from exc
                if parsed_date.isoformat() != ref["publication_date"]:
                    raise ValueError(f"{field}.publication_date must use YYYY-MM-DD format")
    if "subject_matter_category" in state:
        _string(state["subject_matter_category"], "subject_matter_category")
        if state["subject_matter_category"].lower() not in CATEGORIES:
            raise ValueError("subject_matter_category must be one of: " + ", ".join(sorted(CATEGORIES)))
    for field in ("commercial_success_evidence", "long_felt_need_evidence"):
        if field in state:
            _string(state[field], field)
            if state[field].lower() not in EVIDENCE_LEVELS:
                raise ValueError(f"{field} must be low, medium, or high")
    return state


def _dimension(name: str, status: str, statement: str, risks: list[str] | None = None) -> dict[str, Any]:
    return {"dimension": name, "status": status, "applicant_statement": statement,
            "risks_or_follow_up": risks or []}


def assess(state: dict[str, Any]) -> dict[str, Any]:
    """Return a non-legal, unverified checklist; preserve unknowns explicitly."""
    state = validate_input(state)
    elements = set(state.get("novel_elements", []))
    references = state.get("closest_prior_art", [])
    dims: list[dict[str, Any]] = []

    # Novelty-related evidence: only a single reference covering every supplied
    # element is flagged as a single-reference disclosure risk.
    if not elements or not references:
        dims.append(_dimension("single-reference disclosure", "unknown",
                               "Insufficient claim-element or prior-art information.",
                               ["Identify claim elements and conduct a documented prior-art search."]))
    else:
        full_refs = [r for r in references if elements.issubset(set(r.get("discloses_elements", [])))]
        if full_refs:
            names = [r.get("reference", "unnamed reference") for r in full_refs]
            dims.append(_dimension("single-reference disclosure", "risk identified",
                                   "Applicant-provided mapping says one reference discloses all listed elements.",
                                   ["Verify the reference, claim construction, disclosure, and applicable law."] + names))
        elif any("discloses_elements" not in r for r in references):
            dims.append(_dimension("single-reference disclosure", "unknown",
                                   "At least one supplied reference has no element mapping.",
                                   ["Complete the missing mappings before interpreting the comparison."]))
        else:
            dims.append(_dimension("single-reference disclosure", "not identified in supplied mapping",
                                   "No supplied reference is mapped to all listed elements.",
                                   ["Search completeness and element mapping have not been independently verified."]))

        union = set().union(*(set(r.get("discloses_elements", [])) for r in references))
        if full_refs:
            dims.append(_dimension("multi-reference combination", "not assessed",
                                   "The single-reference disclosure risk is tracked separately; no combination conclusion is made."))
        elif len(references) > 1 and elements.issubset(union):
            dims.append(_dimension("multi-reference combination", "review lead",
                                   "Listed elements are mapped across multiple references; this is a combination lead, not a novelty conclusion.",
                                   ["Assess motivation to combine, differences, evidence, and jurisdiction-specific standards."]))
        else:
            dims.append(_dimension("multi-reference combination", "unknown",
                                   "The supplied mapping does not cover every listed element across references.",
                                   ["Unmapped elements and search gaps require review."]))

    obvious = state.get("would_be_obvious_to_skilled_artisan")
    if obvious is True:
        dims.append(_dimension("applicant obviousness assessment", "risk identified",
                               "Applicant marked the invention as obvious; this remains an unresolved risk.",
                               ["Secondary evidence does not cancel this risk; evaluate evidence and legal standards separately."]))
    elif obvious is False:
        dims.append(_dimension("applicant obviousness assessment", "applicant assertion only",
                               "Applicant marked the invention as not obvious; no legal conclusion is made.",
                               ["Support with prior-art comparison and a reasoned, jurisdiction-specific analysis."]))
    else:
        dims.append(_dimension("applicant obviousness assessment", "unknown", "No applicant assessment supplied."))

    utility = state.get("useful_for_stated_purpose")
    dims.append(_dimension("stated utility", "applicant assertion only" if utility is True else "risk identified" if utility is False else "unknown",
                           "Applicant states a practical use." if utility is True else "Applicant reports no established practical use." if utility is False else "No utility statement supplied.",
                           [] if utility is None else ["Verify the stated purpose and supporting evidence."]))
    enablement = state.get("specification_enables_construction")
    dims.append(_dimension("implementation detail", "applicant assertion only" if enablement is True else "risk identified" if enablement is False else "unknown",
                           "Applicant states the specification enables construction." if enablement is True else "Applicant reports enablement is not established." if enablement is False else "No enablement statement supplied.",
                           [] if enablement is None else ["Review the actual disclosure against the applicable requirements."]))

    category = state.get("subject_matter_category")
    jurisdiction = state.get("filing_jurisdiction")
    if not category or not jurisdiction or not jurisdiction.strip():
        dims.append(_dimension("subject matter and jurisdiction", "unknown",
                               "Category or filing jurisdiction is missing; no default jurisdiction was assumed.",
                               ["Provide both before jurisdiction-specific review."]))
    else:
        dims.append(_dimension("subject matter and jurisdiction", "review required",
                               f"Applicant categorized the subject matter as {category} for {jurisdiction}; eligibility is not determined.",
                               ["Obtain a jurisdiction-specific eligibility analysis."]))

    return {
        "invention_title": state.get("invention_title", ""),
        "filing_jurisdiction": state.get("filing_jurisdiction") or None,
        "assessment_basis": "Applicant-provided information; not independently verified. This checklist is not a patentability determination or filing recommendation.",
        "dimensions": dims,
        "secondary_evidence_context": {
            "commercial_success": state.get("commercial_success_evidence", "unknown"),
            "long_felt_need": state.get("long_felt_need_evidence", "unknown"),
            "note": "Applicant-provided labels are unverified and do not offset an identified obviousness risk.",
        },
        "supplied_references": references,
        "evidence_gaps": [
            {"reference": ref.get("reference", "unnamed reference"),
             "missing_fields": [key for key in ("reference", "source_url", "claim_location", "publication_date", "discloses_elements")
                                if key not in ref]}
            for ref in references
            if any(key not in ref for key in ("reference", "source_url", "claim_location", "publication_date", "discloses_elements"))
        ],
        "chronology_status": "Publication dates are recorded only; legal prior-art eligibility and the relevant date have not been determined.",
    }


def render_markdown(report: dict[str, Any]) -> str:
    lines = [f"# Evidence and Risk Checklist — {report.get('invention_title') or '(untitled)'}", "",
             f"**Filing jurisdiction:** {report.get('filing_jurisdiction') or 'unknown'}", "",
             f"> {report['assessment_basis']}", "", "## Review items"]
    for item in report["dimensions"]:
        lines.extend([f"### {item['dimension']} — {item['status']}", item["applicant_statement"]])
        lines.extend(f"- {risk}" for risk in item["risks_or_follow_up"])
        lines.append("")
    context = report["secondary_evidence_context"]
    lines.extend(["## Applicant-provided secondary evidence", "",
                  f"- Commercial success: {context['commercial_success']}",
                  f"- Long-felt need: {context['long_felt_need']}", f"- {context['note']}"])
    lines.extend(["", "## Source traceability", report["chronology_status"]])
    for ref in report["supplied_references"]:
        lines.append(f"- {ref.get('reference', 'unnamed reference')}: "
                     f"{ref.get('source_url', 'source unknown')}; "
                     f"{ref.get('claim_location', 'location unknown')}; "
                     f"publication date: {ref.get('publication_date', 'unknown')}")
    for gap in report["evidence_gaps"]:
        lines.append(f"- Missing evidence for {gap['reference']}: {', '.join(gap['missing_fields'])}")
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create a patent evidence and risk checklist")
    parser.add_argument("--input", required=True, help="JSON object with invention and prior-art information")
    parser.add_argument("--format", choices=["json", "markdown"], default="json")
    parser.add_argument("--output", help="Write output to this file instead of stdout")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    try:
        raw = Path(args.input).read_bytes()
        state = json.loads(raw.decode("utf-8-sig"))
        report = assess(state)
        out = render_markdown(report) if args.format == "markdown" else json.dumps(report, indent=2, ensure_ascii=False)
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
