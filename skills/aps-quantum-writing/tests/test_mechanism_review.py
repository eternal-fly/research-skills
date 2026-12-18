"""Exercise physical reading, scope and source checks independent of the renderer."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_evidence import audit
from figure_sequence import audit as sequence
from mechanism_review import review_links, review_views
from validate_figure_plan import validate


def sample(name):
    return json.loads((ROOT / "assets/planning" / name).read_text(encoding="utf8"))


class PhysicalReview(unittest.TestCase):
    def setUp(self):
        self.plan = sample("evidence.example.json")
        self.view, self.cut = self.plan["items"][:2]

    def test_explanation_can_leave_answer_unchanged(self):
        self.view.update(form="diagram", source="schematic", purpose="process",
                         changes_answer=False, why_visual="The order of readout matters.",
                         visual_use="relation", visible_relation="Which state reaches the probe.")
        self.view.pop("why_axes")
        self.assertEqual(audit(self.plan)[0], [])
        self.view.pop("visible_relation")
        self.assertIn("visible_relation", str(audit(self.plan)[1]))
        self.assertTrue(audit(self.plan,strict=True)[0])

    def test_precision_is_not_an_explanation(self):
        self.view.update(purpose="diagnostic", evidence_use="routine",
                         visual_use="relation", visible_relation="Terminal tolerances",
                         changes_answer=False)
        self.assertIn("routine", str(audit(self.plan)[1]))

    def test_endpoint_set_and_sparse_phenomenon(self):
        for view in (self.view, self.cut):
            view.update(form="points", source="discrete", mark_meaning="Observation",
                        visual_use="endpoint")
        self.assertIn("endpoint", str(audit(self.plan)[1]))
        self.cut.update(visual_use="relation", visible_relation="The two sectors exchange order.")
        self.assertEqual(audit(self.plan)[0], [])
        for view in (self.view, self.cut):
            view.pop("visual_use")
        # Marker type alone says nothing about the physics the reader can see.
        self.assertEqual(audit(self.plan), ([], []))
        self.assertEqual(review_views([]), ([], []))

    def test_sequence_checks_entire_set_even_across_mixed_shapes(self):
        plan = sample("sequence.example.json")
        for view in plan["figures"]:
            view["visual_use"] = "endpoint"
        self.assertIn("endpoint", str(sequence(plan)["review"]))
        plan["figures"][0].update(visual_use="relation", visible_relation="Phase reversal over time")
        self.assertFalse(sequence(plan)["errors"])

    def test_final_observations_can_reverse_order_across_matched_budgets(self):
        self.plan["items"] = [self.view]
        self.view.update(form="points", source="discrete", purpose="performance",
                         mark_meaning="Final observable at each matched cost",
                         visual_use="relation", visible_relation="The preferred method changes with cost.")
        self.assertEqual(audit(self.plan), ([], []))

    def test_difference_and_common_behavior_need_no_causal_claim(self):
        self.plan["items"] = [self.view]
        for purpose in ("comparison", "system_comparison", "other"):
            self.view.update(purpose=purpose, form="points", source="discrete",
                             mark_meaning="Matched response per volume",
                             visual_use="relation", visible_relation="Responses coincide at fixed density.")
            self.assertEqual(audit(self.plan), ([], []))

    def test_transition_question_does_not_require_a_map(self):
        self.plan["items"] = [self.view]
        self.view.update(purpose="phase_transition", form="trace", source="ordered",
                         ordering="Increasing control field", visual_use="relation",
                         visible_relation="A finite-size crossing shifts with system size.")
        self.assertEqual(audit(self.plan), ([], []))
        self.view.update(form="phase_diagram", phase_criterion="Free energy minimum")
        self.assertTrue(audit(self.plan)[0])

    def test_label_cannot_promote_endpoint_list_or_diagnostic(self):
        self.plan["items"] = [self.view]
        for purpose in ("performance", "system_comparison", "phase_transition"):
            self.view.update(purpose=purpose, visual_use="endpoint", evidence_use="primary")
            self.assertIn("endpoint", str(audit(self.plan)[1]))
            self.view.update(visual_use="relation", visible_relation="Solver residuals",
                             evidence_use="routine")
            self.assertIn("routine", str(audit(self.plan)[1]))

    def test_draft_calculation_is_not_evidence(self):
        plan = sample("figure-plan.template.json")
        panel = plan["panels"][0]
        panel.update(data_status="planned")
        self.assertIn("expected_information", str(validate(plan, strict=True)))
        panel.update(action="Resolve ordering", expected_information="Which branch turns first")
        self.assertFalse(validate(plan))
        plan["status"] = "ready"
        self.assertIn("missing data", str(validate(plan)))

    def test_blocked_and_negative_evidence_require_honest_revision(self):
        row = dict(gap="Origin of attenuation", action="Check attenuation at fixed density",
                   status="blocked", missing="Density calibration")
        self.plan["mechanism_review"] = [row]
        self.assertFalse(audit(self.plan)[0])
        self.plan["status"] = "ready"
        self.assertIn("claim_revision", str(audit(self.plan)[0]))
        row.update(claim_revision="State the change, leave its cause unresolved.")
        self.assertFalse(audit(self.plan)[0])
        row.update(supports_claim=True)
        self.assertIn("unperformed", str(audit(self.plan)[0]))
        row.update(status="examined", outcome="contradicts", basis="Controlled comparison",
                   result="The ordering is reversed")
        self.assertIn("cannot support", str(audit(self.plan)[0]))
        row.update(supports_claim=False)
        self.assertFalse(audit(self.plan)[0])

    def test_explanation_does_not_require_invented_rivals(self):
        row = dict(gap="How does the observable transform?", action="Derive from symmetry",
                   status="examined", outcome="clarifies", basis="Defining relation",
                   result="The response is odd.")
        plan = {"mechanism_review": [row]}
        self.assertFalse(review_links(plan, ready=True))
        row.update(outcome="distinguishes")
        self.assertIn("alternative", str(review_links(plan)))
        row.update(alternative="Even response", contrast="Reverse the field")
        self.assertFalse(review_links(plan))

    def test_optional_records_reject_bad_types(self):
        for obj in [None, [4], [{}], [dict(status="planned", supports_claim="true")]]:
            self.assertTrue(review_links(dict(mechanism_review=obj)))
        self.assertTrue(review_views([dict(visual_use=[])])[0])

    def test_supported_forms_and_basis(self):
        for form, source, keys in [
            ("band", "path", "path_basis energy_reference"),
            ("fat-band", "path", "path_basis energy_reference projection"),
            ("fermi_surface", "mesh", "grid_and_mask energy_reference"),
            ("waterfall", "series", "ordering offset normalization"),
            ("broadened-spectrum", "levels", "kernel width normalization"),
            ("structure", "geometry", "projection geometry_basis"),
            ("phase_diagram", "grid", "grid_and_mask phase_criterion"),
            ("phase-schematic", "schematic", "encoding phase_criterion"),
            ("inset", "samples", "parent encoding"),
            ("other", "other", "encoding")]:
            with self.subTest(form=form):
                plan = sample("evidence.example.json")
                v = plan["items"][0]
                v.update(form=form, source=source)
                v.update({k: "Specified test basis" for k in keys.split()})
                self.assertEqual(audit(plan)[0], [])
                key = keys.split()[-1]
                del v[key]
                self.assertIn(key, str(audit(plan, strict=True)[0]))

    def test_summary_cannot_become_field_or_ordered_spectra(self):
        self.view.update(form="phase_diagram", source="summary", phase_criterion="Symmetry")
        self.assertTrue(audit(self.plan)[0])
        self.view.update(form="waterfall", source="series", ordering="Time", offset="Declared",
                         normalization="Common", broadened=True)
        self.assertIn("kernel", str(audit(self.plan)[0]))
        self.view.update(kernel="Gaussian", width="Specified FWHM")
        self.assertFalse(audit(self.plan)[0])

    def test_fit_band_declares_sampling_or_an_envelope(self):
        self.view.update(form="fit-band", source="analytic", method="Analytic propagation",
                         model="Response function")
        self.assertIn("interval_kind", str(audit(self.plan)[0]))
        self.view.update(interval_kind="bound")
        self.assertFalse(audit(self.plan)[0])
        self.view.update(interval_kind="confidence", estimand="Conditional mean", units="Hz",
                         unit="Run", level=.95, sampling_basis="Independent runs", n=9)
        self.assertIn("deterministic", str(audit(self.plan)[0]))
        self.view.update(source="samples")
        self.assertFalse(audit(self.plan)[0])


if __name__ == "__main__":
    unittest.main()
