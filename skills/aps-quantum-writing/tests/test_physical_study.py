"""Tests cover stated evidence roles. They cannot grade a scientific explanation."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"scripts"))
import check_evidence
import evidence_policy
import figure_sequence
import validate_figure_plan


def example(stem):
    return json.loads((ROOT/"assets"/"planning"/stem).read_bytes())


class PhysicalStudyTests(unittest.TestCase):
    def setUp(self):
        self.plan = example("evidence.example.json")
        self.sequence = example("sequence.example.json")
        self.single = example("figure-plan.template.json")

    def test_keep_phenomenon_and_qualifications_in_prose(self):
        study = self.plan["study"]
        self.assertFalse(evidence_policy.check_study(study))
        study["passages"][1]["place"] = "supplement"
        self.assertIn("qualification", str(check_evidence.audit(self.plan)[1]))

    def test_no_verification_paragraph_in_summary_or_results(self):
        passage = self.sequence["study"]["passages"][-1]
        for section in ("Abstract", "Results", "Discussion", "Report summary", "Conclusion"):
            passage.update(place="main_text", where=section)
            self.assertIn("routine", str(figure_sequence.audit(self.sequence)["review"]))

    def test_no_automatic_story_for_proof_only_work(self):
        del self.plan["study"]
        self.plan["items"] = [self.plan["items"][2]]
        self.assertFalse(check_evidence.audit(self.plan)[0])

    def test_no_invented_interpretation(self):
        study = self.sequence["study"]
        study["interpretation"] = ""
        self.assertIn("study.interpretation", str(figure_sequence.audit(self.sequence)["review"]))
        study["interpretation"] = "The two mechanisms are indistinguishable over the resolved window."
        self.assertFalse(figure_sequence.audit(self.sequence)["errors"])

    def test_diagnostics_cannot_move_from_main_chart_to_main_table(self):
        row = self.plan["items"][0]
        row.update(purpose="diagnostic", evidence_use="routine", changes_answer=True)
        self.assertIn("routine", str(check_evidence.audit(self.plan)[1]))
        del row["form"]
        row["place"] = "main_table"
        for flag in (False, True):
            row["changes_answer"] = flag
            self.assertIn("routine", str(check_evidence.audit(self.plan)[1]))

    def test_critical_physical_lookup(self):
        row = self.plan["items"][0]
        del row["form"]
        row.update(place="main_table")
        self.assertFalse(check_evidence.audit(self.plan)[0])

    def test_actual_diagnostic_as_primary_observable(self):
        row = self.plan["items"][1]
        row.update(purpose="diagnostic", evidence_use="primary", result="A window-dependent doublet.",
                   decision_at_risk="Whether the response resolves two peaks.")
        self.assertIn("decisive_comparison", str(check_evidence.audit(self.plan)[1]))
        row["decisive_comparison"] = "A fixed physical separation versus a separation inversely proportional to window length."
        self.assertFalse(check_evidence.audit(self.plan)[0])

    def test_retain_small_observation_not_entire_check(self):
        row = self.plan["items"][2]
        row.update(purpose="diagnostic", evidence_use="qualification", decision_at_risk="Sign of a current contribution.")
        self.assertFalse(check_evidence.audit(self.plan)[0])
        row.update(place="main_table")
        self.assertIn("qualification", str(check_evidence.audit(self.plan)[1]))

    def test_embedded_validation_and_structural_exception(self):
        panel = self.single["panels"][0]
        panel.update(role="validation", evidence_use="routine")
        self.assertIn("routine", str(validate_figure_plan.validate(self.single, strict=True)))
        self.single["place"] = "supplement"
        self.assertIn("why_axes", str(validate_figure_plan.validate(self.single, strict=True)))
        panel["why_axes"] = "The residual reverses twice as resolution increases."
        self.assertFalse(validate_figure_plan.validate(self.single))
        self.single["place"] = "main_figure"
        panel.update(evidence_use="primary", decision_at_risk="Existence of a stable peak.",
                     decisive_comparison="A second branch tracks inverse acquisition time.")
        self.assertFalse(validate_figure_plan.validate(self.single))

    def test_legacy_diagnostic_label_does_not_decide_figure_placement(self):
        q = self.sequence["destinations"][1]
        q.update(place="main_table")
        self.assertIn("routine", str(figure_sequence.audit(self.sequence)["review"]))
        q["place"] = "supplement"
        fig = self.sequence["figures"][0]
        fig["purpose"] = "diagnostic"
        del fig["evidence_use"]
        self.assertNotIn("routine", str(figure_sequence.audit(self.sequence)["review"]))
        fig["evidence_use"] = "routine"
        self.assertIn("routine", str(figure_sequence.audit(self.sequence)["review"]))

    def test_confidence_table_needs_sampling_not_twists(self):
        d = self.sequence["destinations"][1]
        d.update(interval_kind="confidence", method="Paired bootstrap of preparations",
                 estimand="Mean change in area", units="meV", level=0.95, unit="pair", n=32,
                 sampling_basis="Independent pairs, one aggregate per preparation.")
        self.assertFalse(figure_sequence.audit(self.sequence)["errors"])
        d["source"] = "grid"
        self.assertIn("deterministic", str(figure_sequence.audit(self.sequence)["errors"]))
        d.update(source="samples", n=True, level=95)
        self.assertIn("independent unit count", str(figure_sequence.audit(self.sequence)["errors"]))
        self.assertIn("confidence level", str(figure_sequence.audit(self.sequence)["errors"]))

    def test_support_plot_needs_no_table_comparison_by_default(self):
        item = self.plan["items"][-1]
        item.update(support_display="table",interval_kind="sensitivity",method="Difference between two grids.")
        self.assertFalse(check_evidence.audit(self.plan)[0])
        item["support_display"] = "plot"
        self.assertEqual(check_evidence.audit(self.plan), ([], []))
        self.assertIn("why_axes", str(check_evidence.audit(self.plan, strict=True)[0]))
        item["why_axes"] = "Oscillatory convergence is hidden by the last refinement."
        self.assertFalse(check_evidence.audit(self.plan)[0])

    def test_model_definitions_and_control_overview(self):
        row = self.plan["items"][0]
        del row["form"]
        row.update(place="main_table", purpose="physics", changes_answer=False,
                   result="Physical couplings and lattice geometry definitions.")
        self.assertFalse(check_evidence.audit(self.plan)[0])
        d = self.sequence["destinations"][0]
        d.update(place="main_table", purpose="uncertainty")
        self.assertIn("decision_at_risk", str(figure_sequence.audit(self.sequence)["review"]))

    def test_technical_claim_needs_declared_contrast(self):
        study = self.plan["study"]
        a = study["passages"][0]
        a.update(purpose="diagnostic", evidence_use="primary")
        self.assertIn("decisive_comparison", str(evidence_policy.check_study(study)))
        a.update(decision_at_risk="Are two modes resolved?",
                 decisive_comparison="The apparent separation shrinks with the Fourier window.")
        self.assertFalse(evidence_policy.check_study(study))

    def test_invalid_types_fail_closed(self):
        for x in (None, [], {"passages": [{}]}, {"passages": "bad"}):
            self.assertTrue(evidence_policy.check_study(x))
        self.assertTrue(evidence_policy.check_use({"evidence_use":{}}, "main_figure", "case"))
        self.assertTrue(evidence_policy.check_use({"interval_kind":"confidence","level":[],"n":[]}, "appendix", "case"))


if __name__ == "__main__":
    unittest.main()
