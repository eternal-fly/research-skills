"""Geometry, missing samples, projection semantics and the worked analytic model."""
from pathlib import Path
import sys
import tempfile
import unittest
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from numpy.testing import assert_allclose

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import band_views as bv
import demo_bands as demo


class BandViews(unittest.TestCase):
    def setUp(self):
        self.fig, self.ax = plt.subplots()

    def tearDown(self):
        plt.close(self.fig)

    def test_reduced_coordinates_use_reciprocal_metric_and_split_axis(self):
        basis = np.array([[2., 0., 0.], [-1., 3., 0.]])
        path = bv.k_path([[[0,0],[1,0]], [[1,0],[1,1]], [[0,1],[1,2]]],
                         [("G","X"), ("X","M"), ("Y","Z")], reciprocal=basis)
        # The last segment measures |b1+b2|. No M-Y distance enters the axis.
        r = np.sqrt(10)
        assert_allclose(path.ticks, [0,2,2+r,2+2*r])
        assert_allclose(path.distance, [0,2,2,2+r,2+r,2+2*r])
        self.assertEqual(path.labels, ("G","X","M | Y","Z"))
        path.decorate(self.ax)
        self.assertEqual([t.get_text() for t in self.ax.get_xticklabels()], list(path.labels))
        E = [0,1,1,2,-5,-4]
        artists = bv.plot_bands(self.ax, path, E)
        self.assertEqual(len(artists), 3)
        assert_allclose(artists[-1].get_ydata(), [-5,-4])
        fat = bv.plot_fat_bands(self.ax, path, E, np.ones(6), orbital="A")
        self.assertEqual([len(line.get_segments()) for line in fat], [1,1,1])

    def test_invalid_path_inputs(self):
        pair = [("a","b")]
        for bad in ([[0,0],[0,0]], [[0,0],[np.nan,1]], [[0,0]], [0,1]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                bv.k_path([bad], pair)
        for basis in ([[1,1],[2,2]], [[1,1]], [[1,0],[0,np.inf]]):
            with self.subTest(basis=basis), self.assertRaises(ValueError):
                bv.k_path([[[0,0],[1,0]]], pair, reciprocal=basis)
        with self.assertRaises(ValueError):
            bv.k_path([[[0,0],[1,0]]], [("a","")])

    def test_masked_and_missing_weights_never_look_like_zero_projection(self):
        path = bv.k_path([np.arange(7)[:, None]], [("L","R")])
        E = np.ma.array([1.,0.,3.,2.,1.,2.,3.], mask=[0,0,0,0,0,1,0])
        P = [0.,.25,np.nan,.5,.5,.75,1.]
        line = bv.plot_bands(self.ax, path, E)[0]
        self.assertTrue(np.isnan(line.get_xydata()[5,1]))
        art, = bv.plot_fat_bands(self.ax, path, E, P, orbital="A", base_pt=1, extra_pt=4)
        assert_allclose(art.get_linewidths(), [1.5,3.])
        assert_allclose(np.asarray(art.get_segments())[:,:,0], [[0,1],[3,4]])

    def test_invalid_projections_and_shapes(self):
        path = bv.k_path([[[0],[1]]], [("L","R")])
        for P in ([0,1.1], [-.1,0], [0,1j], [1], [[0,1],[0,1]], [np.nan,.5]):
            with self.subTest(P=P), self.assertRaises(ValueError):
                bv.plot_fat_bands(self.ax, path, [0,1], P, orbital="A")
        with self.assertRaises(ValueError):
            bv.plot_fat_bands(self.ax, path, [0,1], [0.,1.], orbital="")
        with self.assertRaises(ValueError):
            bv.plot_bands(self.ax, path, [[0,1],[1,2]], colors=["k"])

    def test_plane_axes_and_mask_hole(self):
        x, y = np.arange(4), np.arange(7)
        z = np.meshgrid(x,y)[0].astype(float)
        z[3,1] = np.nan
        left, right = bv.isoenergy_contours(self.ax, x, y, np.stack((z,z+4),-1), level=1.5)
        self.assertIsNone(right)
        parts = bv.contour_segments(left)
        self.assertEqual(len(parts), 2)
        assert_allclose(np.concatenate(parts)[:,0], 1.5)
        self.assertTrue(all(np.abs(a[:,1]-3).min() >= 1 for a in parts))
        self.assertEqual(sorted((min(v[:,1]),max(v[:,1])) for v in parts), [(0,2),(4,6)])
        self.assertEqual(self.ax.get_aspect(), 1.)
        for xs, ys, vals in ((x[::-1],y,z),(x,y,z.T),(x,y,z[:,0])):
            with self.assertRaises(ValueError):
                bv.isoenergy_contours(self.ax, xs, ys, vals, level=1.5)
        self.assertEqual(bv.isoenergy_contours(self.ax, x, y, z, level=3.), [None])
        self.assertEqual(bv.isoenergy_contours(self.ax, x, y, np.ma.masked_all(z.shape),
                                              level=1.5), [None])

    def test_contour_components_survive_a_masked_gap(self):
        from types import SimpleNamespace
        self.assertEqual(bv.contour_segments(None), [])
        xs = np.arange(6)
        z = np.tile(xs, (4, 1)).astype(float)
        z[:,2:4] = np.nan
        self.assertEqual(bv.isoenergy_contours(self.ax, xs, np.arange(4), z, level=2.5),
                         [None])
        # The older interface supplies distinct arrays directly.
        pieces = [np.array([[1., 0.], [1., 1.]]), np.array([[1., 4.], [1., 5.]])]
        old = SimpleNamespace(levels=[1.], allsegs=[pieces])
        assert_allclose(bv.contour_segments(old), pieces)
        with self.assertRaises(ValueError):
            bv.contour_segments(SimpleNamespace(levels=[1., 2.]))

    def test_analytic_probabilities_agree_with_diagonalization(self):
        x = np.linspace(-np.pi,np.pi,17)
        E,P,bare = demo.spectrum(*np.meshgrid(x,x))
        H = np.full(E.shape+(2,),demo.V)
        H[...,0,0],H[...,1,1] = bare[...,0],bare[...,1]
        e,u = np.linalg.eigh(H)
        assert_allclose(E,e,atol=1e-14)
        assert_allclose(P,np.abs(u[...,0,:])**2,atol=1e-14)
        assert_allclose(P.sum(axis=-1),1.)
        assert_allclose(demo.spectrum(np.pi/2,np.pi/2)[0],[-demo.V,demo.V])
        self.assertTrue(np.all(np.isnan(demo.spectrum(0.,0.,v=0.)[1])))
        # The direct split at the crossing coexists with zero-energy states elsewhere.
        self.assertTrue(np.all(E.min(axis=(0,1)) < 0))
        self.assertTrue(np.all(E.max(axis=(0,1)) > 0))

    def test_demo_exports_plot_and_vector_pdf(self):
        with tempfile.TemporaryDirectory() as tmp:
            demo.draw(tmp)
            pdf = (Path(tmp)/"bands.pdf").read_bytes()
            self.assertTrue(pdf.startswith(b"%PDF-"))
            self.assertNotIn(b"/Subtype /Image",pdf)
            self.assertTrue((Path(tmp)/"bands.png").read_bytes().startswith(b"\x89PNG"))


if __name__ == "__main__":
    unittest.main()
