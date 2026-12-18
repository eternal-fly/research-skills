"""Editorial freedom, in both Python and the command-line tools."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))
from check_evidence import audit
from figure_sequence import audit as sequence
from validate_figure_plan import validate


class AdvisoryDefaults(unittest.TestCase):
    def test_process_and_views_of_one_result_need_no_extra_claim(self):
        data = {"question": "How does the echo return?", "items": [
            dict(place="main_figure", form="diagram", source="schematic",
                 result="The reversal acts only on the system.", changes_answer=False),
            dict(place="main_figure", form="trace", source="ordered", ordering="Elapsed time",
                 result="The excitation retraces the outward path.", changes_answer=False),
            dict(place="main_figure", form="points", source="discrete",
                 mark_meaning="Populations at the reversal", changes_answer=False),
        ]}
        self.assertEqual(audit(data), ([], []))

    def test_plots_of_discrete_observations_need_no_evidence_labels(self):
        row = dict(form="points", source="discrete", place="main_figure",
                   mark_meaning="Resolved levels", reviewed=True)
        self.assertEqual(audit({"items": [row]}), ([], []))
        self.assertFalse(sequence({"figures": [row], "proof": "Inspected."})["review"])

    def test_diagnostic_as_observable_without_classification(self):
        row = dict(place="main_figure", form="trace", source="ordered",
                   ordering="Noise strength", purpose="diagnostic",
                   result="Logical failure probability across noise strengths.")
        self.assertEqual(audit({"items": [row]}), ([], []))
        self.assertFalse(sequence({"figures": [dict(row, reviewed=True)], "proof": "Inspected."})["review"])
        notes = []
        panel = dict(role="validation", data_kind="simulation", data_status="available",
                     raw_source="Logical error counts by noise strength")
        self.assertFalse(validate(dict(status="ready", panels=[panel]), notes=notes))
        self.assertFalse(notes)

    def test_unassigned_layout_is_not_a_repeated_layout(self):
        figures = [dict(show=view, reviewed=True) for view in
                   ("Wave front", "Local population", "Return after reversal")]
        self.assertFalse(sequence({"figures": figures, "proof": "Inspected."})["review"])

    def test_no_layout_trial_form_or_role_vocabulary_needed(self):
        item = dict(place="main_figure", source="geometry", form="reciprocal_section",
                    purpose="correspondence", column="page", encoding="Registered coordinates")
        for width in ("single", "double", "page", "asymmetric spread"):
            item["column"] = width
            self.assertEqual(audit({"items": [item]}), ([], []))
        self.assertTrue(audit({"items": [item]}, strict=True)[0])

    def test_summary_and_routine_content_receive_help_not_a_veto(self):
        row = dict(place="main_figure", purpose="diagnostic", source="summary",
                   form="points", visual_use="endpoint", evidence_use="routine")
        errors, notes = audit({"items": [row]})
        self.assertEqual(errors, [])
        self.assertIn("endpoint", str(notes))
        self.assertIn("routine", str(notes))
        result = sequence({"figures": [row]})
        self.assertFalse(result["errors"])
        self.assertIn("endpoint", str(result["review"]))

    def test_short_sequence_can_use_an_original_arrangement(self):
        plan = {"figures": [{"show": "A coupled response", "width": "unequal strips"},
                            {"show": "Support of a matrix element"}]}
        self.assertFalse(sequence(plan)["errors"])
        self.assertTrue(sequence(plan, strict=True)["errors"])

    def test_scope_is_independent_of_editorial_mode(self):
        for strict in (False, True):
            item = dict(form="map", source="summary", place="supplement")
            self.assertIn("joint grid", str(audit({"items": [item]}, strict=strict)[0]))
            item = dict(place="main_figure", source="grid", interval_kind="confidence")
            self.assertIn("deterministic", str(audit({"items": [item]}, strict=strict)[0]))
            plan = dict(status="ready", panels=[dict(data_kind="simulation", data_status="planned",
                                                      raw_source="A proposed calculation")])
            self.assertIn("missing data", str(validate(plan, strict=strict)))

    def test_tools_accept_short_records_without_silencing_integrity_failures(self):
        with tempfile.TemporaryDirectory() as scratch:
            f = Path(scratch) / "input.json"
            for script, flag, key in (("check_evidence.py", [], "items"),
                                      ("figure_sequence.py", ["--audit"], "figures")):
                cmd = [sys.executable, "-B", str(SCRIPTS / script), *flag, str(f)]
                row = dict(place="main_figure", visual_use="endpoint",
                           form="points", source="discrete", purpose="comparison")
                f.write_text(json.dumps({key: [row]}), encoding="utf8")
                result = subprocess.run(cmd, capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("endpoint", result.stdout)
                self.assertEqual(subprocess.run(cmd + ["--strict"], capture_output=True).returncode, 1)
                row.update(source="grid", interval_kind="confidence")
                f.write_text(json.dumps({key: [row]}), encoding="utf8")
                failed = subprocess.run(cmd, capture_output=True, text=True)
                self.assertEqual(failed.returncode, 1, failed.stderr)
                self.assertIn("deterministic", failed.stdout)

    def test_explicit_file_verification_stays_effective(self):
        plan = dict(items=[dict(place="main_figure", form="diagram", source="schematic",
                                file="absent.pdf")])
        with tempfile.TemporaryDirectory() as root:
            for strict in (False, True):
                self.assertIn("unavailable file", str(audit(plan, root, strict=strict)[0]))


if __name__ == "__main__":
    unittest.main()
