import json
import subprocess
import sys
import unittest
import uuid
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "patentability_scorer.py"


class AssessmentTests(unittest.TestCase):
    def assess(self, payload):
        from importlib.util import module_from_spec, spec_from_file_location

        spec = spec_from_file_location("patentability_scorer", SCRIPT)
        module = module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        return module.assess(payload)

    def test_no_prior_art_is_unknown_not_a_positive_score(self):
        result = self.assess({"novel_elements": ["A"]})
        self.assertEqual(result["dimensions"][0]["status"], "unknown")
        self.assertNotIn("patentability_pct", result)
        self.assertNotIn("recommendation", result)

    def test_single_reference_all_elements_is_risk(self):
        result = self.assess({"novel_elements": ["A", "B"], "closest_prior_art": [
            {"reference": "R1", "discloses_elements": ["A", "B"]}]})
        self.assertEqual(result["dimensions"][0]["status"], "risk identified")

    def test_obviousness_risk_survives_high_secondary_evidence(self):
        result = self.assess({"would_be_obvious_to_skilled_artisan": True,
                              "commercial_success_evidence": "high",
                              "long_felt_need_evidence": "high"})
        obvious = next(d for d in result["dimensions"] if d["dimension"] == "applicant obviousness assessment")
        self.assertEqual(obvious["status"], "risk identified")
        self.assertIn("does not cancel", obvious["risks_or_follow_up"][0])

    def test_split_references_are_a_combination_lead_not_single_reference_risk(self):
        result = self.assess({"novel_elements": ["A", "B"], "closest_prior_art": [
            {"reference": "R1", "discloses_elements": ["A"]},
            {"reference": "R2", "discloses_elements": ["B"]}]})
        self.assertEqual(result["dimensions"][0]["status"], "not identified in supplied mapping")
        self.assertEqual(result["dimensions"][1]["status"], "review lead")

    def test_missing_fields_and_jurisdiction_stay_unknown(self):
        result = self.assess({})
        self.assertIsNone(result["filing_jurisdiction"])
        item = next(d for d in result["dimensions"] if d["dimension"] == "subject matter and jurisdiction")
        self.assertEqual(item["status"], "unknown")

    def test_string_false_is_rejected_as_boolean(self):
        with self.assertRaisesRegex(ValueError, "JSON boolean"):
            self.assess({"would_be_obvious_to_skilled_artisan": "false"})

    def test_root_list_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "root must be an object"):
            self.assess([])

    def test_blank_jurisdiction_remains_unknown(self):
        result = self.assess({"filing_jurisdiction": "  ", "subject_matter_category": "system"})
        item = next(d for d in result["dimensions"] if d["dimension"] == "subject matter and jurisdiction")
        self.assertEqual(item["status"], "unknown")

    def test_single_reference_is_not_a_multi_reference_lead(self):
        result = self.assess({"novel_elements": ["A"], "closest_prior_art": [
            {"reference": "R1", "discloses_elements": ["A"]}]})
        item = next(d for d in result["dimensions"] if d["dimension"] == "multi-reference combination")
        self.assertNotEqual(item["status"], "review lead")

    def test_invalid_date_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "valid YYYY-MM-DD"):
            self.assess({"closest_prior_art": [{"publication_date": "2024-02-30"}]})

    def test_unmapped_reference_stays_unknown(self):
        result = self.assess({"novel_elements": ["A"], "closest_prior_art": [{"reference": "R1"}]})
        self.assertEqual(result["dimensions"][0]["status"], "unknown")

    def test_iso_week_date_is_rejected_for_calendar_date_field(self):
        with self.assertRaisesRegex(ValueError, "YYYY-MM-DD format"):
            self.assess({"closest_prior_art": [{"publication_date": "2025-W01-1"}]})

    def test_source_metadata_is_preserved_and_gaps_are_reported(self):
        ref = {"reference": "R1", "discloses_elements": ["A"],
               "source_url": "https://example.org/source", "claim_location": "claim 1"}
        result = self.assess({"novel_elements": ["A"], "closest_prior_art": [ref]})
        self.assertEqual(result["supplied_references"], [ref])
        self.assertIn("publication_date", result["evidence_gaps"][0]["missing_fields"])

    def test_markdown_contains_checklist_language_without_score(self):
        from importlib.util import module_from_spec, spec_from_file_location

        spec = spec_from_file_location("patentability_scorer_markdown", SCRIPT)
        module = module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        rendered = module.render_markdown(module.assess({}))
        self.assertIn("Evidence and Risk Checklist", rendered)
        self.assertIn("not independently verified", rendered)
        self.assertNotIn("patentability_pct", rendered)


class CliTests(unittest.TestCase):
    def run_cli(self, payload_bytes, *args):
        path = Path.cwd() / f".patent-cli-{uuid.uuid4().hex}.json"
        try:
            path.write_bytes(payload_bytes)
            return subprocess.run([sys.executable, str(SCRIPT), "--input", str(path), *args],
                                  capture_output=True, text=True, encoding="utf-8")
        finally:
            path.unlink(missing_ok=True)

    def test_markdown_cli_and_utf8_bom_input(self):
        payload = json.dumps({"invention_title": "测试", "filing_jurisdiction": "CN"}).encode("utf-8-sig")
        result = self.run_cli(payload, "--format", "markdown")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Evidence and Risk Checklist", result.stdout)
        self.assertIn("测试", result.stdout)

    def test_cli_validation_error_exits_two_without_traceback(self):
        result = self.run_cli(b"[]")
        self.assertEqual(result.returncode, 2)
        self.assertIn("root must be an object", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_cli_output_write_error_exits_two_without_traceback(self):
        payload = b"{}"
        temp = Path.cwd()
        input_path = temp / f".patent-cli-{uuid.uuid4().hex}.json"
        try:
            input_path.write_bytes(payload)
            output_path = temp / f"missing-{uuid.uuid4().hex}" / "out.json"
            result = subprocess.run([sys.executable, str(SCRIPT), "--input", str(input_path),
                                     "--output", str(output_path)], capture_output=True, text=True, encoding="utf-8")
        finally:
            input_path.unlink(missing_ok=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn("error:", result.stderr)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
