"""Check the actual Matplotlib artists for all three data supports."""
from pathlib import Path
import sys
import unittest

import matplotlib as mpl
from matplotlib import pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import aps_figure_style as st
import figure_theme as ft
from render_themes import chart


class MarkerIntent(unittest.TestCase):
    def setUp(self):
        self.addCleanup(plt.close, "all")

    def test_named_lines_have_strokes_without_shape_cycles(self):
        for name, colors in ft.LINES.items():
            with self.subTest(name=name):
                roles = tuple("ABCDE"[:len(colors)])
                defaults = ft.registry(name, roles)
                self.assertEqual(defaults, ft.registry(name, roles, marks="line"))
                self.assertEqual([s["color"] for s in defaults.values()], list(colors))
                self.assertEqual([s["linestyle"] for s in defaults.values()],
                                 list(ft.STROKES[:len(roles)]))
                with mpl.rc_context({"lines.marker": "^"}):
                    fig, ax = plt.subplots()
                    for key in defaults.values():
                        line, = ax.plot([0, 1], [1, 0], **key)
                        self.assertEqual(line.get_marker(), "None")
                        self.assertNotEqual(line.get_linestyle(), "None")
                    plt.close(fig)

    def test_samples_and_points_keep_their_coordinates(self):
        x, y = [0, 3, 5], [2, 1, 4]
        roles = ["a", "b", "c", "d", "e"]
        for mode in ("line", "samples", "points"):
            with self.subTest(mode=mode), st.style(task="algorithms", roles=roles, marks=mode) as key:
                fig, ax = plt.subplots()
                self.assertEqual(key, ft.registry("iris", roles, marks=mode))
                for role in reversed(roles):
                    line, = ax.plot(x, y, **key[role])
                    self.assertEqual(line.get_marker(), "None" if mode == "line" else "o")
                    self.assertEqual(line.get_linestyle() == "None", mode == "points")
                    self.assertEqual(list(line.get_xdata()), x)
                    self.assertIsNone(line.get_markevery())
                incidental, = ax.plot(x, y)
                self.assertEqual(incidental.get_marker(), "None" if mode == "line" else "o")
                self.assertEqual(incidental.get_linestyle() == "None", mode == "points")
                fig.canvas.draw()
                plt.close(fig)

    def test_manual_override_and_legacy_style(self):
        with mpl.rc_context({"lines.marker": "s"}):
            with st.style(task="pair", roles=["reference", "probe"]) as key:
                _, ax = plt.subplots()
                manual = dict(key["reference"], marker="s", linestyle="none")
                point, = ax.plot([0], [1], **manual)
                self.assertEqual(point.get_marker(), "s")
                self.assertEqual(point.get_linestyle(), "None")
                self.assertEqual(key["reference"]["marker"], "None")
            with st.style() as legacy:
                self.assertIsNone(legacy)
                self.assertEqual(mpl.rcParams["lines.marker"], "s")
                self.assertEqual(mpl.rcParams["axes.prop_cycle"], st.RC["axes.prop_cycle"])

    def test_fill_palettes_and_invalid_modes(self):
        spec = ft.registry("terrane", ["phase"])
        self.assertEqual(set(spec["phase"]), {"facecolor", "edgecolor"})
        with self.assertRaises(ValueError):
            ft.registry("terrane", ["phase"], marks="points")
        with self.assertRaises(ValueError):
            with st.style(task="pair", roles=["a", "b"], marks="cycle"):
                pass

    def test_analytic_gallery(self):
        with st.style():
            for name, colors in ft.LINES.items():
                with self.subTest(name=name):
                    fig = chart(name)
                    ax = fig.axes[0]
                    self.assertEqual(len(ax.lines), len(colors))
                    self.assertTrue(all(line.get_marker() == "None" for line in ax.lines))
                    if len(colors) == 2:
                        self.assertEqual([t.get_text() for t in ax.texts], ["A", "B"])
                    else:
                        self.assertIsNotNone(ax.get_legend())
                    plt.close(fig)


if __name__ == "__main__":
    unittest.main()
