"""Run with python -m unittest discover -s tests -p test_spectral_views.py."""

import sys
from pathlib import Path
import unittest

from matplotlib.colors import Normalize
from matplotlib.figure import Figure
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from spectral_views import broaden, offset_spectra, spectral_map, sticks
from demo_spectra import chain


class Kernels(unittest.TestCase):
    def test_peak_width_and_area(self):
        for name, peak in (("lorentzian", 1 / np.pi),
                           ("gaussian", np.sqrt(np.log(2) / np.pi))):
            with self.subTest(kernel=name):
                line = broaden([-1, 0, 1], [0], [2], fwhm=2, kernel=name)
                np.testing.assert_allclose(line.density, peak * np.array([1, 2, 1]))
                self.assertEqual(line.total_weight, 2.)
                self.assertLess(line.window_weight, 2.)
                fine = broaden(np.linspace(-4, 3, 2401), [1, 5], [2, 3],
                               fwhm=[1, 2], kernel=name)
                self.assertAlmostEqual(fine.window_weight, fine.grid_weight, places=6)
                self.assertEqual(fine.total_weight, 5.)

    def test_window_and_quadrature(self):
        line = broaden([-1, 1], [0], [1], fwhm=2)
        self.assertAlmostEqual(line.window_weight, .5)
        self.assertAlmostEqual(line.grid_weight, 1 / np.pi)
        tail = broaden([9, 10], [0], [1], kernel="gaussian",
                       fwhm=np.sqrt(8 * np.log(2)))
        self.assertGreater(tail.fraction_in_window[0], 0)
        self.assertLess(tail.fraction_in_window[0], 1e-18)

    def test_signed_and_invalid_inputs(self):
        signed = broaden([-1, 0, 1], [0, 4], [1, -1], fwhm=1, signed=True)
        self.assertEqual(signed.total_weight, 0)
        self.assertGreater(signed.window_weight, 0)
        for grid, poles, w, width in (([1], [0], [1], 1), ([2, 1], [0], [1], 1),
                                      ([0, 1], [0], [np.nan], 1), ([0, 1], [], [], 1),
                                      ([0, 1], [0], [-1], 1), ([0, 1], [0], [1], 0),
                                      ([0, 1], [0], [1], [1, 2]), ([0, 1], [1], [1j], 1)):
            with self.assertRaises(ValueError):
                broaden(grid, poles, w, fwhm=width)
        with self.assertRaises(ValueError):
            broaden([0, 1], [0], [1], fwhm=1, kernel="other")


class Views(unittest.TestCase):
    def setUp(self):
        self.ax, self.stack = Figure().subplots(1, 2)
        self.norm = Normalize(0, 11)
        self.x = np.array([1, 2, 3, 5])
        self.q = np.array([0, .2, 1.3])
        self.z = np.arange(12.).reshape((3, 4))
        self.z[0, 1] = np.nan

    def test_exact_cuts_masks_and_offsets(self):
        cuts = [0, 2]
        mesh, guides = spectral_map(self.ax, self.x, self.q, self.z, norm=self.norm,
                                    cmap="inferno", cut_indices=cuts)
        self.assertIs(mesh.norm, self.norm)
        np.testing.assert_allclose(mesh.get_coordinates()[0, :, 0], [0, .1, .75, 1.3])
        self.assertEqual(mesh.get_array().count(), 11)
        levels, lines = offset_spectra(self.stack, self.x, self.q, self.z, offset=3,
                                      cut_indices=cuts, label_fmt="{:.1f}")
        np.testing.assert_allclose(levels, [0, 3])
        self.assertEqual([t.get_text() for t in self.stack.get_yticklabels()], ["0.0", "1.3"])
        for guide, line, level, i in zip(guides, lines, levels, cuts):
            np.testing.assert_allclose(guide.get_xdata(), [self.q[i]] * 2)
            np.testing.assert_allclose(line.get_ydata().filled(np.nan), self.z[i] + level)
        bars = sticks(self.ax, [1, 3], [-1, 2], signed=True, baseline=2)
        np.testing.assert_allclose(bars.get_segments(), [[[1, 2], [1, 1]], [[3, 2], [3, 4]]])

    def test_bad_cuts_and_axes(self):
        for bad in ([2, 1], [-1], [3], [1, 1], [0.5]):
            with self.assertRaises(ValueError):
                offset_spectra(self.ax, self.x, self.q, self.z, offset=1, cut_indices=bad)
        with self.assertRaises(ValueError):
            spectral_map(self.ax, self.x, self.q, self.z, norm=Normalize(), cmap="gray")
        with self.assertRaises(ValueError):
            spectral_map(self.ax, self.x, self.q, self.z, norm=self.norm, cmap="gray",
                         control_edges=[0, .1, .15, 1.3])
        with self.assertRaises(ValueError):
            offset_spectra(self.ax, self.x, self.q, self.z, offset=1, label_fmt="{:.0f}")
        with self.assertRaises(ValueError):
            offset_spectra(self.ax, self.x, self.q[::-1], self.z, offset=1)
        self.z[2] = np.nan
        with self.assertRaises(ValueError):
            spectral_map(self.ax, self.x, self.q, self.z, norm=self.norm, cmap="gray",
                         cut_indices=[2])


class Chain(unittest.TestCase):
    def test_repeat_zone_and_projection(self):
        for r in (1.5, 3.0):
            q = np.linspace(0, 2, 201)
            E, area = chain(q, mass_ratio=r)
            np.testing.assert_allclose(E, E[::-1], atol=1e-10)
            np.testing.assert_allclose(E[100], 10 * np.sqrt([2 / r, 2]))
            np.testing.assert_allclose(area.sum(axis=1), 1.)
            np.testing.assert_allclose(area[0], [1., 0.], atol=1e-12)
            self.assertAlmostEqual(area[-1, 1], 4 * r / (1 + r)**2)
            np.testing.assert_allclose(area[100], np.array([r, 1]) / (r + 1))
        with self.assertRaises(ValueError):
            chain([1], mass_ratio=1)


if __name__ == "__main__":
    unittest.main()
