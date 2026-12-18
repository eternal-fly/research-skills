"""Independent checks on declared sampling, support and physical normalization."""
from pathlib import Path
import sys
import unittest
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
from numpy.testing import assert_allclose
from scipy.stats import t

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import response_views as rv
import demo_response as demo


class GaussianMean(unittest.TestCase):
    def setUp(self):
        self.x = np.arange(6.)
        self.y = np.array([1.1, 1.3, 2.4, 2.25, 3.3, 3.8])
        self.grid = np.linspace(0., 5., 21)
        self.basis = lambda v: np.column_stack([np.ones_like(v), v])
        self.args = dict(x=self.x, observations=self.y, grid=self.grid, basis=self.basis,
                         independent_unit="one independent draw", noise_model="iid_gaussian")

    def test_pointwise_mean_and_covariance(self):
        fit = rv.gaussian_mean_fit(**self.args, level=.9)
        self.assertEqual(fit.df, 4)
        self.assertEqual(fit.independent_unit, self.args["independent_unit"])
        X, Z = self.basis(self.x), self.basis(self.grid)
        b = np.linalg.solve(X.T @ X, X.T @ self.y)
        cov = np.linalg.inv(X.T @ X) * np.sum((self.y - X @ b)**2) / 4
        radius = t.ppf(.95, 4) * np.sqrt(np.diag(Z @ cov @ Z.T))
        assert_allclose(fit.coefficients, b)
        assert_allclose(fit.covariance, cov)
        assert_allclose(fit.mean, Z @ b)
        assert_allclose(fit.upper, Z @ b + radius)
        assert_allclose(fit.lower, Z @ b - radius)
        self.assertLess(radius[len(radius)//2], radius[0])

    def test_unsupported_estimates(self):
        for params in (dict(noise_model="deterministic"), dict(independent_unit="  "),
                       dict(basis=lambda v: np.column_stack([v, v])),
                       dict(basis=lambda v: v), dict(x=[0.,1.], observations=[0.,1.], grid=[0.,1.]),
                       dict(observations=self.x), dict(observations=self.y[:-1]),
                       dict(grid=[0.,6.]), dict(grid=[1.,1.]), dict(grid=[1.,np.inf]),
                       dict(observations=np.ma.masked_equal(self.y, 1.1)),
                       dict(level=0.), dict(level=1.), dict(level=np.nan)):
            with self.subTest(change=tuple(params)), self.assertRaises(ValueError):
                rv.gaussian_mean_fit(**{**self.args, **params})


class SupportedFigures(unittest.TestCase):
    def setUp(self):
        self.fig, self.ax = plt.subplots()

    def tearDown(self):
        plt.close(self.fig)

    def test_measured_window_and_support(self):
        fit = demo.field_fit()
        draw = lambda a: rv.plot_mean_fit(a, fit)
        pts, line, band = draw(self.ax)
        self.assertIn("pointwise mean", band.get_label())
        self.ax.set(xlim=(-.2,6.2), ylim=(0.,4.))
        zoom = rv.linked_zoom(self.ax, draw, bounds=[.1,.6,.35,.35], xlim=[0.,2.], ylim=[1.,2.])
        assert_allclose(zoom.get_xlim(), [0.,2.])
        assert_allclose(zoom.get_ylim(), [1.,2.])
        assert_allclose(zoom.lines[0].get_data(), line.get_data())
        assert_allclose(zoom.collections[-1].get_offsets(), pts.get_offsets())
        window = next(p for p in self.ax.patches if isinstance(p, Rectangle))
        assert_allclose(window.get_bbox().bounds, (0.,1.,2.,1.))
        for limits in (dict(bounds=[0.,.7,.5,.6]), dict(xlim=[0.,7.]), dict(ylim=[2.,1.]),
                       dict(connect="other")):
            args = dict(bounds=(.5,.55,.4,.4), xlim=(0.,1.), ylim=(1.,2.))
            with self.assertRaises(ValueError):
                rv.linked_zoom(self.ax, draw, **{**args, **limits})

    def test_missing_cells_categories_and_orientation(self):
        field = np.ma.array([[2, 8, 8], [8, 2, 2]], mask=[[0, 1, 0],[0, 0, 0]])
        mesh, keys = rv.phase_grid(self.ax, [0,1,3,5], [-1,0,1], field,
                                   categories={8: ("A","red"), 2: ("B","blue")})
        data = mesh.get_array().reshape(2,3)
        assert_allclose(data.compressed(), [1,0,0,1,1])
        assert_allclose(data.mask, field.mask)
        assert_allclose(mesh.get_coordinates()[0,:,0], [0,1,3,5])
        self.assertEqual([k.get_label() for k in keys], ["A","B","Unresolved"])

    def test_invalid_grid_or_boundary(self):
        for field in ([[0,1]], [[np.nan]], [[2]], [[1j]]):
            with self.assertRaises(ValueError):
                rv.phase_grid(self.ax, [0,1], [0,1], field, categories={0:("A","red")})
        with self.assertRaises(ValueError):
            rv.phase_grid(self.ax, [1,0], [0,1], [[0]])
        for fn in (lambda x: 0., lambda x: [1.,np.nan]):
            with self.assertRaises(ValueError):
                rv.analytic_boundary(self.ax, [0,1], fn)
        l = rv.analytic_boundary(self.ax, [-2,-1], demo.transition)
        r = rv.analytic_boundary(self.ax, [0,1], demo.transition)
        self.assertEqual(len(self.ax.lines), 2)
        assert_allclose(l.get_ydata(), [.75,.1875])
        assert_allclose(r.get_ydata(), [0.,0.])

    def test_schematic_is_a_separate_view(self):
        args = dict(curves=[[(0.,0.),(.5,.25),(1.,.8)]], regions=[("A",.3,.7),("B",.7,.2)],
                    xlabel="Coupling", ylabel="Temperature")
        rv.schematic_phase(self.ax, **args)
        self.assertIn("Schematic", [txt.get_text() for txt in self.ax.texts])
        self.assertEqual(self.ax.get_xticks().size+self.ax.get_yticks().size, 0)
        with self.assertRaises(ValueError):
            rv.analytic_boundary(self.ax, [0,1], lambda x: x)
        with self.assertRaises(ValueError):
            rv.phase_grid(self.ax, [0,1], [0,1], [[0]])
        self.ax.clear()
        rv.analytic_boundary(self.ax, [0,1], lambda x: x)
        with self.assertRaises(ValueError):
            rv.schematic_phase(self.ax, **args)


class PhysicsExamples(unittest.TestCase):
    def test_landau_stationarity_and_global_minimum(self):
        u = np.array([-2., -.8, 0., 1., 2.])
        rc = demo.transition(u)
        assert_allclose(demo.stable_m(u,rc), 0.)
        assert_allclose(demo.stable_m(u,rc+.01), 0.)
        r = rc - .015
        q = demo.stable_m(u,r)**2
        assert_allclose(r+u*q+q**2, 0., atol=1e-14)
        self.assertTrue(np.all(2*q*(u+2*q) > 0.))
        self.assertTrue(np.all(r*q/2 + u*q**2/4 + q**3/6 < 0.))
        qjump = -.75 * u[:2]
        assert_allclose(rc[:2]*qjump/2 + u[:2]*qjump**2/4 + qjump**3/6, 0., atol=1e-15)
        assert_allclose(demo.stable_m(1.,-1e-24), 1e-12, atol=0.)

    def test_final_size_and_visible_labels(self):
        with plt.rc_context(demo.STYLE):
            for factory in (demo.response, demo.phase):
                fig = factory()
                try:
                    assert_allclose(fig.get_size_inches()*25.4, [86.46,81.])
                    fig.canvas.draw()
                    bb = fig.get_tightbbox(fig.canvas.get_renderer())
                    self.assertTrue(bb.x0 >= 0 and bb.y0 >= 0)
                    self.assertTrue(np.all(bb.max <= fig.get_size_inches()))
                finally:
                    plt.close(fig)


if __name__ == "__main__":
    unittest.main()
