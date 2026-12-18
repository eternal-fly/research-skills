"""Geometry and Hamiltonian regression tests for the illustrative model."""
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from structure_views import Bond, Structure, camera, draw_structure, expand, read_structure
from demo_structure import honeycomb, spectrum, view


class StructureTests(unittest.TestCase):
    def test_unwrapped_fractional_tilted_cell(self):
        cell = np.array([[2., 0., 0.], [.5, 2., 0.], [0., 0., 7.]])
        basis = Structure.fractional([[0., 0., 0.], [1.25, .5, 0.]], cell,
                                     ("a", "b"), (True, True, False))
        cell[:] = 0
        np.testing.assert_allclose(basis.xyz[1], [2.75, 1., 0.])
        edge = Bond(0, 1, (-1, 0, 0))
        np.testing.assert_allclose(basis.displacement(edge), [.75, 1., 0.])
        sites, links = expand(basis, [edge], cells=[(0, 0, 0), (-1, 0, 0)])
        self.assertEqual(len(sites), 4)
        self.assertEqual(links, [((0, (0, 0, 0)), (1, (-1, 0, 0)), "bond")])
        _, cropped = expand(basis, [edge], keep=lambda p, i, c: i == 0)
        self.assertFalse(cropped)

    def test_invalid_basis_and_links(self):
        pbc = (True, True, False)
        for xyz, cell in (([[np.nan, 0., 0.]], np.eye(3)), ([[0., 0., 0.]], np.ones((3, 3)))):
            with self.assertRaises(ValueError):
                Structure(xyz, cell, ["a"], pbc)
        model, _ = honeycomb("AA")
        for edge in (Bond(0, 5), Bond(0, 1, (0, 0, 1)), Bond(2, 2)):
            with self.assertRaises(ValueError):
                expand(model, [edge])
        for shift in ((.5, 0, 0), (1, 0), (True, 0, 0)):
            with self.assertRaises(ValueError):
                Bond(0, 1, shift)
        with self.assertRaises(ValueError):
            expand(model, [Bond(0, 1, (-1, 0, 0)), Bond(1, 0, (1, 0, 0))])

    def test_camera_and_projected_cell(self):
        np.testing.assert_array_equal(camera(), np.eye(3))
        r = camera(32, 48)
        np.testing.assert_allclose(r @ r.T, np.eye(3), atol=1.e-14)
        self.assertAlmostEqual(np.linalg.det(r), 1)
        sample = Structure([[0, 0, 0]], np.eye(3), ["a"], (True, True, True))
        fig, ax = plt.subplots()
        self.addCleanup(plt.close, fig)
        points = draw_structure(ax, sample, [], colors={"a": "#666666"},
                                azimuth=32, elevation=48, show_cell=(0, 1, 2),
                                cells=((0, 0, 0), (1, 1, 1)))
        self.assertEqual(len(ax.lines), 12)
        np.testing.assert_allclose(points[0, (1, 1, 1)], r @ np.ones(3))

    def test_ase_protocol_and_local_path_guard(self):
        standin = SimpleNamespace(info={}, cell=SimpleNamespace(array=np.eye(3)),
                                  pbc=[True, True, False],
                                  get_positions=Mock(return_value=[[1.2, 0., 0.]]),
                                  get_chemical_symbols=lambda: ["C"])
        source = Structure.from_ase(standin)
        standin.get_positions.assert_called_once_with(wrap=False)
        self.assertEqual(source.names, ("C",))
        self.assertEqual(source.pbc, (True, True, False))
        self.assertEqual(source.xyz[0, 0], 1.2)
        reader = Mock(return_value=standin)
        with patch.dict(sys.modules, {"ase.io": SimpleNamespace(read=reader)}), \
                patch.object(Path, "resolve", return_value=Path("fixture.cif")), \
                patch.object(Path, "is_file", return_value=True), \
                patch.object(Path, "open") as opener:
            read_structure("fixture.cif", frame=1)
            opener.assert_called_once_with("rb")
            reader.assert_called_once_with(opener.return_value.__enter__.return_value,
                                           format="cif", index=1)
        standin.info["occupancy"] = {"0": {"C": .7, "Si": .3}}
        with self.assertRaises(ValueError):
            Structure.from_ase(standin)
        for bad in ("https://example.invalid/x.cif", r"\\remote\file.xyz", __file__):
            with self.assertRaises(ValueError):
                read_structure(bad)

    def test_views_fit_final_windows(self):
        fig, axes = plt.subplots(2, 2)
        self.addCleanup(plt.close, fig)
        for row, variant in enumerate(("AA", "AB")):
            model, bonds = honeycomb(variant)
            for col, plan in enumerate((False, True)):
                ax = axes[row, col]
                view(ax, model, bonds, plan)
                self.assertGreater(len(ax.patches), 10)
                for site in ax.patches:
                    x, y = site.center
                    r = site.radius
                    self.assertTrue(ax.get_xlim()[0] < x-r and x+r < ax.get_xlim()[1])
                    self.assertTrue(ax.get_ylim()[0] < y-r and y+r < ax.get_ylim()[1])

    def test_registry_changes_only_vertical_contacts(self):
        for reg, count in (("AA", 2), ("AB", 1)):
            model, bonds = honeycomb(reg)
            self.assertEqual(len(bonds), 6+count)
            for edge in bonds:
                v = model.displacement(edge)
                if edge.role == "vertical":
                    np.testing.assert_allclose(v, [0, 0, 2.1])
                else:
                    self.assertAlmostEqual(np.linalg.norm(v), 1.)
                    self.assertAlmostEqual(v[2], 0.)

    def test_bloch_eigenvalues_against_closed_form(self):
        q = np.linspace(-.285, .285, 601)
        f = 1 + 2*np.cos(2*np.pi/3 + np.sqrt(3)*q/2)
        for g in (0., .25, .8):
            for reg in ("AA", "AB"):
                model, bonds = honeycomb(reg)
                x, y = (f, g) if reg == "AA" else (np.hypot(f, g/2), g/2)
                exact = np.sort(np.array([x+y, x-y, -x+y, -x-y]).T, axis=-1)
                np.testing.assert_allclose(spectrum(model, bonds, q, g), exact,
                                           atol=4.e-14, rtol=0.)


if __name__ == "__main__":
    unittest.main()
