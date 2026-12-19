"""Physics and plotting checks confined to the optional two-state tutorial."""
from pathlib import Path
import sys
import unittest

import numpy as np
from matplotlib import pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from aps_figure_style import style, layout_report
from demo_gap_control import (CUTS, D, ENERGY, G, GAMMA, components, plot,
                              poles, scan, check_scan, map_figure)


class CrossingPhysics(unittest.TestCase):
    def test_matches_numerical_eigensystem_and_sum_rule(self):
        (lower, wm), (upper, wp) = poles(D, G)
        h = np.zeros((len(D),2,2))
        h[:,0,0], h[:,1,1] = D/2, -D/2
        h[:,0,1]=h[:,1,0]=G
        eigenvalues, states = np.linalg.eigh(h)
        np.testing.assert_allclose(eigenvalues, np.column_stack((lower,upper)), atol=2e-14)
        np.testing.assert_allclose(states[:,0,:]**2,np.column_stack((wm,wp)),atol=2e-14)
        np.testing.assert_allclose(wm+wp, 1., atol=2e-14)
        self.assertAlmostEqual((upper-lower).min(), 2*abs(G))
        self.assertEqual(D[(upper-lower).argmin()], 0.)
        self.assertGreater(wm[0],wp[0])
        self.assertLess(wm[-1],wp[-1])

    def test_drawn_bands_projections_and_all_cuts(self):
        with style(preset='paper'):
            f = plot()
            self.addCleanup(plt.close, f)
            bands, strengths, spectra = f.axes
            for e, w in poles(D,G):
                for axis,reference in ((bands,e),(strengths,w)):
                    self.assertTrue(any(np.array_equal(line.get_xdata(),D) and
                                        np.allclose(line.get_ydata(),reference)
                                        for line in axis.lines))
            displayed=[line.get_ydata() for line in spectra.lines
                       if np.array_equal(line.get_xdata(),ENERGY)]
            self.assertEqual(len(displayed),4)
            for i,v in enumerate(CUTS):
                np.testing.assert_allclose(displayed[i]-(2-i)*1.66,sum(components(v)),atol=1.e-14)
            np.testing.assert_allclose(displayed[3]-1.66, (GAMMA/np.pi)/(ENERGY**2+GAMMA**2),atol=1.e-14)
            self.assertFalse(layout_report(f)['flags'])

    def test_full_response_and_refinement(self):
        fields = scan()
        stats = check_scan(fields)
        self.assertEqual(stats['grid'], [len(D), len(ENERGY)])
        self.assertEqual(stats['refined_grid'], [2*len(D)-1, 2*len(ENERGY)-1])
        for field, name in zip(fields, ['uncoupled', 'coupled']):
            self.assertEqual(field.shape, (len(D), len(ENERGY)))
            self.assertTrue(np.all(np.isfinite(field) & (field >= 0)))
            q = stats[name]
            self.assertLess(q['refined_max_window_error'], .26*q['max_window_error'])
        # Independent resolvent -Im [(z-H)^(-1)]_11 / pi at every sample.
        z = ENERGY[None,:] + 1j*GAMMA
        half = D[:,None]/2
        for g, field in zip([0, G], fields):
            projected = (z+half) / (z*z-half*half-g*g)
            np.testing.assert_allclose(field, -projected.imag/np.pi, atol=3.e-14, rtol=0)

    def test_same_scale_full_grid_and_guides(self):
        fields = scan()
        with style(preset='paper'):
            f = map_figure(fields)
            self.addCleanup(plt.close, f)
            bare, mixed, colorbar = f.axes
            for a, field in zip([bare,mixed],fields):
                mesh = a.collections[0]
                self.assertEqual(mesh.get_clim(), (0.,1.5))
                self.assertLessEqual(field.max(), mesh.get_clim()[1])
                np.testing.assert_array_equal(mesh.get_array().reshape(field.T.shape), field.T)
                np.testing.assert_allclose(a.get_xlim(), D[[0,-1]])
                np.testing.assert_allclose(a.get_ylim(), ENERGY[[0,-1]])
            np.testing.assert_allclose([line.get_xdata()[0] for line in mixed.lines], CUTS)
