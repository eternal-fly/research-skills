"""Exercise evidence and width decisions without pretending to judge scientific truth."""
import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from check_evidence import audit, letter_cost


class Allocation(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT/"assets/planning/evidence.example.json").read_text("utf8"))
        self.a, self.b, self.m, self.s = self.data["items"]

    def check(self, key, *, strict=False):
        errors, _ = audit(self.data, strict=strict)
        self.assertTrue(any(key in e for e in errors), errors)

    def test_main_map_and_cut(self):
        self.assertEqual(audit(self.data), ([],[]))

    def test_no_figure(self):
        self.data["items"] = [self.m]
        self.assertFalse(audit(self.data)[0])

    def test_strict_diagnostic_needs_its_declared_comparison_even_if_answer_unchanged(self):
        self.a.update(form="intervals",purpose="diagnostic",changes_answer=False)
        self.check("decisive_comparison", strict=True)
        self.a.update(mark_meaning="Coverage at each noise level", decision_at_risk="Calibration",
                      decisive_comparison="Observed coverage against the nominal level")
        self.assertEqual(audit(self.data, strict=True), ([], []))

    def test_calibration_is_signal(self):
        self.a.update(form="intervals",purpose="uncertainty",mark_meaning="Paired contrasts")
        self.check("decision_at_risk", strict=True)
        self.a["decision_at_risk"]="Simultaneous coverage at the specified threshold"
        self.assertFalse(audit(self.data)[0])

    def test_sparse_is_not_grid(self):
        self.a["source"]="sparse"
        self.check("joint grid")

    def test_sticks_and_lines(self):
        self.a.update(form="trace",source="discrete",ordering="Transition index")
        self.check("discrete states")
        self.a.update(form="sticks",mark_meaning="Individual transition weight at each excitation energy")
        self.assertFalse(audit(self.data)[0])

    def test_cannot_fake_violin(self):
        self.a.update(form="violin",source="summary",n=128,unit="paired instance")
        self.check("raw samples")
        self.a.update(source="samples")
        self.check("density_check", strict=True)
        self.a.update(density_check="Support and bandwidth checked against ECDF")
        self.assertFalse(audit(self.data)[0])

    def test_failure_is_not_supplement_only(self):
        self.s["changes_answer"]=True
        self.check("main paper", strict=True)

    def test_end_matter(self):
        self.s["place"]="end_matter"
        self.check("PRL End Matter")
        self.data["route"]="PRL Letter"
        self.assertFalse(audit(self.data)[0])

    def test_all_wide_needs_reason_but_no_quota(self):
        self.a.update(column="double",figure="X")
        self.b.update(column="double",figure="Y")
        self.check("wide_reason", strict=True)
        self.a.update(wide_reason="Compare aligned fields with long axes",repair_tried="Stack separated a shared border")
        self.b.update(wide_reason="User explicitly specified two columns",user_wide=True)
        errors, notes = audit(self.data)
        self.assertFalse(errors)
        self.assertTrue(notes)

    def test_wide_choice_when_both_versions_fit(self):
        self.a.update(column="double",figure="X",wide_reason="Readers can share an axis.",
                      comparison_gain="The aligned cut stays on the same page as its map.")
        self.assertFalse(audit(self.data)[0])

    def test_two_width_trials_use_independent_heights(self):
        from aps_figure_style import width_trials
        sizes=width_trials("prb",column_mm=86.46,text_mm=179.25,stack_height_mm=96,wide_height_mm=72)
        self.assertAlmostEqual(sizes["double"][0]*25.4,179.25)
        self.assertGreater(sizes["single"][1],sizes["double"][1])
        with self.assertRaises(ValueError):
            width_trials("prb",column_mm=86,text_mm=86,stack_height_mm=96,wide_height_mm=72)

    def test_check_files(self):
        with TemporaryDirectory() as tmp:
            base=Path(tmp)
            self.assertTrue(audit(self.data,base)[0])
            for name in ("avoided_crossing.pdf","plot_examples.py"):
                (base/name).write_text("structural test")
            self.assertFalse(audit(self.data,base)[0])
            self.s["file"]=str(Path(__file__).resolve())
            self.assertTrue(audit(self.data,base)[0])

    def test_letter_cost(self):
        self.assertEqual(letter_cost(85,85,"single"),170)
        self.assertEqual(letter_cost(170,85,"double"),340)
        with self.assertRaises(ValueError):
            letter_cost(0,1,"single")

    def test_seven_journals_start_single(self):
        import aps_figure_style as style
        for j in ["prl","pra","prb","prx","prresearch","prx-quantum","prapplied"]:
            self.assertAlmostEqual(style.size(j)[0]*25.4,85)
            self.assertAlmostEqual(style.size(j,178)[0]*25.4,178)
        with self.assertRaises(ValueError):
            style.size("prb",0)

    def test_demo_calculations(self):
        import numpy as np
        from plot_examples import paired_trials, poles
        for x in [-5,-1,0,1,5]:
            energies, vec = np.linalg.eigh([[x/2,1],[1,-x/2]])
            for i,(energy,weight) in enumerate(poles(x,1)):
                self.assertAlmostEqual(energy,energies[i])
                self.assertAlmostEqual(weight,vec[0,i]**2)
        budgets,rand,grid=paired_trials()
        diff=(rand-grid)[:,budgets==32]
        self.assertEqual(diff.size,128)
        self.assertEqual((diff>0).sum(),84)
        self.assertEqual((diff<0).sum(),44)

    def test_heatmap_centers(self):
        import numpy as np
        from generate_figure_examples import extent_centers
        for start, end, n in [(-1,1,61),(-2,2,81),(0,1,20)]:
            x = np.linspace(start,end,n)
            l,r,b,t=extent_centers(x,x)
            self.assertTrue(np.allclose(l+(np.arange(n)+.5)*(r-l)/n, x))
            self.assertTrue(np.allclose(b+(np.arange(n)+.5)*(t-b)/n, x))
        with self.assertRaises(ValueError):
            extent_centers(np.array([1.,2.,5.]),np.linspace(0,1,8))

    def test_reflected_density(self):
        import numpy as np
        from paired_violin import reflected
        with self.assertRaises(ValueError):
            reflected(np.arange(10),np.ones(5),.2,8)
        z=np.linspace(-1,8,3000)
        f=reflected(z,np.array([-1.,0.,.2,1.,8.]),.24,8)
        self.assertAlmostEqual(np.sum((f[1:]+f[:-1])*np.diff(z)/2),1.,places=5)


if __name__=="__main__":
    unittest.main()
