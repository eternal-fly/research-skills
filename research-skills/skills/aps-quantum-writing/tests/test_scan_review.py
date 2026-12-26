"""No prescribed physics, sampling density, number of panels or chart family."""
import sys
from pathlib import Path
from unittest import TestCase

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from scan_review import coverage, compare_cuts

class ScanReview(TestCase):
    def test_coordinate_marginals_can_hide_missing_pair(self):
        a = [('hot',1),('cold',1),('cold',2)]
        self.assertEqual(coverage(a,[a[0],a[2],a[2]]),
                         dict(missing=[a[1]],extra=[],repeated={a[2]:2}))
        self.assertEqual(coverage(a,a)['missing'], [])

    def test_extrema_and_double_visit(self):
        r = compare_cuts([1,1.5,2,4,10],[5,3,-2,1,6],[0,4],threshold=0)
        self.assertEqual(r['intervals'][0]['dip'],(2,-2))
        self.assertEqual(r['intervals'][0]['threshold_intervals'],[(1.5,2),(2,4)])

    def test_known_uncertainty(self):
        self.assertFalse(compare_cuts([0,1,2],[.1,.101,.1],[0,2],tolerance=.002)['intervals'])

    def test_independent_identity(self):
        r = compare_cuts(range(4),[8]*4,[0,3],identity=['a','b','b','a'])
        self.assertEqual(r['intervals'][0]['identity_intervals'],[(0,1),(2,3)])

    def test_missing_is_neither_zero_nor_crossing(self):
        for z in [None,float('nan'),float('inf')]:
            r = compare_cuts([0,1,2],[1,z,-1],[0,2],threshold=0)
            self.assertEqual(r['missing'],[1])
            self.assertEqual(r['intervals'],[dict(between=(0,2),interrupted=True)])

    def test_boundary_coverage(self):
        r = compare_cuts([1,5,6,8,9],[1,1,1,2,3],[1,3])
        self.assertEqual(r['unshown'],[(1,5),(8,9)])
        self.assertFalse(r['intervals'])

    def test_no_chart_or_count_rule(self):
        self.assertFalse(compare_cuts([0],[1],[0])['intervals'])
        self.assertFalse(compare_cuts([0,2],[1,4],[0,1])['intervals'])

    def test_explicit_tolerance_and_plateau(self):
        r = compare_cuts(range(6),[0,1,2,2,2,3],[0,5],threshold=2)
        self.assertEqual(r['intervals'][0]['threshold_intervals'],[(1,2),(4,5)])

    def test_malformed_inputs(self):
        for x,y,k in [([],[],[0]),([0,0],[1,1],[0,1]),([0],[1],[1]),
                       ([0],[1],[]),([1],[0,1],[0]),([float('inf')],[0],[0])]:
            with self.assertRaises(ValueError):compare_cuts(x,y,k)
        for args in [dict(identity=[]),dict(tolerance=-1),dict(threshold=float('nan'))]:
            with self.assertRaises(ValueError):compare_cuts([0],[1],[0],**args)
