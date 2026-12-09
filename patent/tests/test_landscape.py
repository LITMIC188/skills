import json
import shutil
import subprocess
import sys
import uuid
import unittest
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "claim_landscape_mapper.py"
spec = spec_from_file_location("claim_landscape_mapper", SCRIPT)
mapper = module_from_spec(spec)
sys.modules[spec.name] = mapper
spec.loader.exec_module(mapper)


def record(ident, **extra):
    return {"id": ident, **extra}


class LandscapeTests(unittest.TestCase):
    def test_empty_data_is_unknown_coverage_not_clearance(self):
        report = mapper.map_landscape({"as_of": "2026-10-14", "patents": []})
        self.assertEqual(report["summary"]["total_publications"], 0)
        self.assertEqual(report["summary"]["unknown_status_publications"], 0)
        self.assertTrue(all(v == "not provided" for v in report["scope"].values()))
        self.assertIn("No completeness", " ".join(report["coverage_limits"]["limits"]))

    def test_identical_publication_id_is_deduplicated(self):
        p = record("US1", primary_classification="A")
        report = mapper.map_landscape({"as_of": "2026-10-14", "patents": [p, dict(p)]})
        self.assertEqual(report["summary"]["total_publications"], 1)

    def test_conflicting_publication_id_errors(self):
        with self.assertRaisesRegex(mapper.InputError, "conflicting records"):
            mapper.map_landscape({"as_of": "2026-10-14", "patents": [record("US1"), record("US1", title="other")]})

    def test_family_is_separate_statistic_from_publication_counts(self):
        report = mapper.map_landscape({"as_of": "2026-10-14", "patents": [
            record("US1", family_id="F1"), record("EP1", family_id="F1"), record("US2")]})
        self.assertEqual(report["summary"]["total_publications"], 3)
        self.assertEqual(report["family_statistics"]["known_family_count"], 1)
        self.assertEqual(report["family_statistics"]["publications_per_family"][0]["publication_count"], 2)
        self.assertEqual(report["family_statistics"]["publications_with_unknown_family"], 1)

    def test_unknown_status_and_family_are_explicit(self):
        report = mapper.map_landscape({"as_of": "2026-10-14", "patents": [record("US1")]})
        self.assertEqual(report["summary"]["unknown_status_publications"], 1)
        self.assertIn("not officially verified", report["summary"]["status_source"])
        self.assertEqual(report["family_statistics"]["publications_with_unknown_family"], 1)

    def test_scope_and_low_sample_labels_are_bounded(self):
        report = mapper.map_landscape({"as_of": "2026-10-14", "scope": {
            "jurisdictions": ["US"], "sources": ["example"], "search_query": "widget"},
            "patents": [record("US1", primary_classification="A")]})
        self.assertEqual(report["scope"]["jurisdictions"], ["US"])
        self.assertEqual(report["scope"]["date_from"], "not provided")
        self.assertEqual(report["low_dataset_coverage"][0]["note"].split(";")[0], "low_dataset_coverage")
        self.assertIn("not a technical white-space", report["low_dataset_coverage"][0]["note"])
        md = mapper.render_markdown(report)
        self.assertIn("High dataset density", md)
        self.assertIn("sample count only", md)

    def test_empty_scope_values_are_not_reported_as_coverage(self):
        report = mapper.map_landscape({"as_of": "2026-10-14", "scope": {
            "jurisdictions": [], "sources": [], "search_query": "  "}, "patents": []})
        self.assertEqual(report["scope"]["jurisdictions"], "not provided")
        self.assertEqual(report["scope"]["sources"], "not provided")
        self.assertEqual(report["scope"]["search_query"], "not provided")

    def test_input_is_not_mutated_by_scope_normalization(self):
        payload = {"as_of": "2026-10-14", "scope": {"sources": []}, "patents": []}
        first = mapper.map_landscape(payload)
        self.assertEqual(payload["scope"]["sources"], [])
        self.assertEqual(mapper.map_landscape(payload), first)

    def test_type_enum_and_date_validation(self):
        invalid = [
            {"as_of": "2026-02-30", "patents": []},
            {"as_of": "2026-10-14", "patents": [record("US1", issued="false")]},
            {"as_of": "2026-10-14", "patents": [record("US1", status="granted")]},
            {"as_of": "2026-10-14", "patents": [record("US1", status=[])]},
            {"as_of": "2026-10-14", "patents": [record("US1", claim_type={})]},
            {"as_of": "2026-10-14", "patents": [record("US1", citation_count=True)]},
            {"as_of": "2026-10-14", "scope": {"sources": "web"}, "patents": []},
            {"as_of": "2026-10-14", "scope": {"date_from": "2026-10-15", "date_to": "2026-10-14"}, "patents": []},
            [],
        ]
        for payload in invalid:
            with self.subTest(payload=payload), self.assertRaises(mapper.InputError):
                mapper.map_landscape(payload)

    def test_cli_bom_stdout_and_clean_exit_two(self):
        tmp = Path.cwd() / f"landscape-test-{uuid.uuid4().hex}"
        tmp.mkdir()
        try:
            source = tmp / "input.json"
            source.write_text('\ufeff{"as_of":"2026-10-14","patents":[]}', encoding="utf-8")
            ok = subprocess.run([sys.executable, str(SCRIPT), "--input", str(source)], capture_output=True,
                                text=True, encoding="utf-8")
            self.assertEqual(ok.returncode, 0, ok.stderr)
            self.assertEqual(json.loads(ok.stdout)["summary"]["total_publications"], 0)
            source.write_text('{"as_of":"bad","patents":[]}', encoding="utf-8")
            bad = subprocess.run([sys.executable, str(SCRIPT), "--input", str(source)], capture_output=True,
                                 text=True, encoding="utf-8")
            self.assertEqual(bad.returncode, 2)
            self.assertIn("error:", bad.stderr)
            self.assertNotIn("Traceback", bad.stderr)
            source.write_bytes(b"\xff\xfe")
            malformed = subprocess.run([sys.executable, str(SCRIPT), "--input", str(source)], capture_output=True,
                                       text=True, encoding="utf-8")
            self.assertEqual(malformed.returncode, 2)
            self.assertNotIn("Traceback", malformed.stderr)
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()
