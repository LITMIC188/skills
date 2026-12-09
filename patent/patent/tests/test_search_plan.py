import json
import subprocess
import sys
import unittest
import uuid
from pathlib import Path
from importlib.util import module_from_spec, spec_from_file_location

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "prior_art_search_planner.py"
SPEC = spec_from_file_location("prior_art_search_planner_test", SCRIPT)
MODULE = module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class SearchPlanTests(unittest.TestCase):
    def test_filing_deadline_and_prior_art_cutoff_are_separate(self):
        plan = MODULE.build_plan({"filing_deadline": "2026-12-01", "prior_art_cutoff": "2025-06-30",
                                  "jurisdictions": ["US"]})
        self.assertEqual(plan["filing_deadline"], "2026-12-01")
        self.assertEqual(plan["prior_art_cutoff"], "2025-06-30")
        for entry in plan["patent_searches"]:
            if entry["for_jurisdiction"] != "GLOBAL" or entry["database"]:
                self.assertEqual(entry["filters"].get("publication_date_max_requested"), "2025-06-30")
        self.assertIn("does not determine legal prior-art qualification", plan["date_filter_note"])

    def test_no_cutoff_generates_no_date_filter(self):
        plan = MODULE.build_plan({"filing_deadline": "2026-12-01"})
        self.assertIsNone(plan["prior_art_cutoff"])
        self.assertTrue(all("publication_date_max_requested" not in e["filters"]
                            for e in plan["patent_searches"]))
        self.assertTrue(any("no publication-date filter" in w for w in plan["warnings"]))

    def test_unknown_jurisdiction_is_retained_as_unresolved(self):
        plan = MODULE.build_plan({"jurisdictions": ["ZZ"]})
        unresolved = next(e for e in plan["patent_searches"] if e["for_jurisdiction"] == "ZZ")
        self.assertIsNone(unresolved["database"])
        self.assertIn("unsupported", unresolved["status"])
        self.assertTrue(any("ZZ" in warning for warning in plan["warnings"]))

    def test_query_is_a_concept_and_not_asserted_as_executed(self):
        plan = MODULE.build_plan({"keywords": [["neural model", "classifier"]],
                                  "classifications": ["G06N3/04"], "classification_scheme": "IPC",
                                  "jurisdictions": ["US"]})
        entry = plan["patent_searches"][0]
        self.assertIn("IPC:", entry["primary_query"])
        self.assertFalse(entry["search_executed"])
        self.assertIn("manually adapt", entry["query_mode"])
        self.assertNotIn('CPC="', entry["primary_query"])

    def test_missing_jurisdiction_is_unknown_and_not_defaulted(self):
        plan = MODULE.build_plan({})
        self.assertIsNone(plan["jurisdictions"])
        self.assertEqual(plan["jurisdiction_status"], "unknown")
        self.assertFalse(any(e["for_jurisdiction"] == "US" for e in plan["patent_searches"]))
        self.assertTrue(any(e["for_jurisdiction"] == "GLOBAL" for e in plan["patent_searches"]))

    def test_invalid_dates_enum_and_types_raise_clear_errors(self):
        cases = [
            ({"prior_art_cutoff": "2026-02-30"}, "valid YYYY-MM-DD"),
            ({"filing_deadline": "tomorrow"}, "valid YYYY-MM-DD"),
            ({"prior_art_cutoff": "2025-W01-1"}, "YYYY-MM-DD format"),
            ({"classification_scheme": "XYZ"}, "must be CPC or IPC"),
            ({"keywords": ["not-a-list"]}, "must be a list of strings"),
            ({"jurisdictions": "US"}, "must be a list of strings"),
            ([], "root must be an object"),
        ]
        for payload, message in cases:
            with self.subTest(payload=payload), self.assertRaisesRegex(ValueError, message):
                MODULE.build_plan(payload)

    def run_cli(self, payload, *args):
        temp = Path.cwd() / f"_search_plan_test_{uuid.uuid4().hex}"
        temp.mkdir()
        path = temp / "input.json"
        try:
            path.write_bytes(payload)
            return subprocess.run([sys.executable, str(SCRIPT), "--input", str(path), *args],
                                  capture_output=True, text=True, encoding="utf-8")
        finally:
            path.unlink(missing_ok=True)
            temp.rmdir()

    def test_cli_json_markdown_and_bom_chinese_input(self):
        payload = json.dumps({"invention_title": "中文检索", "jurisdictions": ["CN"]},
                             ensure_ascii=False).encode("utf-8-sig")
        json_result = self.run_cli(payload)
        self.assertEqual(json_result.returncode, 0, json_result.stderr)
        self.assertEqual(json.loads(json_result.stdout)["invention_title"], "中文检索")
        md_result = self.run_cli(payload, "--format", "markdown")
        self.assertEqual(md_result.returncode, 0, md_result.stderr)
        self.assertIn("中文检索", md_result.stdout)
        self.assertIn("Searches have not been executed", md_result.stdout)

    def test_cli_validation_error_exits_two_without_traceback(self):
        result = self.run_cli(b"{\"prior_art_cutoff\": \"tomorrow\"}")
        self.assertEqual(result.returncode, 2)
        self.assertIn("valid YYYY-MM-DD", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_cli_output_error_exits_two_without_traceback(self):
        temp = Path.cwd() / f"_search_plan_test_{uuid.uuid4().hex}"
        temp.mkdir()
        input_path = temp / "input.json"
        try:
            input_path.write_text("{}", encoding="utf-8")
            output_path = temp / "missing-directory" / "result.json"
            result = subprocess.run([sys.executable, str(SCRIPT), "--input", str(input_path),
                                     "--output", str(output_path)], capture_output=True, text=True, encoding="utf-8")
        finally:
            input_path.unlink(missing_ok=True)
            temp.rmdir()
        self.assertEqual(result.returncode, 2)
        self.assertIn("error:", result.stderr)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
