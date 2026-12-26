"""Paper profile behavior and the two printed demonstrations."""
import sys
from pathlib import Path
import unittest

import matplotlib as mpl
from matplotlib import pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from alignment import column_report
from aps_figure_style import layout_report, panel, style
from demo_print_choices import draw, synthetic_spectrum
from figure_sequence import audit
from validate_figure_plan import validate


class PaperArtwork(unittest.TestCase):
    def setUp(self):
        self.addCleanup(plt.close, 'all')

    def test_local_identity_and_nested_legacy(self):
        with mpl.rc_context({"lines.marker": "^", "axes.spines.right": False}):
            with style(preset="paper"):
                fig, ax = plt.subplots()
                self.assertTrue(all(spine.get_visible() for spine in ax.spines.values()))
                self.assertEqual(ax.yaxis.label.get_fontfamily(), ["STIXGeneral"])
                self.assertEqual(ax.yaxis.label.get_math_fontfamily(), "stix")
                self.assertEqual(ax.yaxis.label.get_size(), 9.95)
                self.assertEqual(ax.get_xticklabels()[0].get_size(), 9.25)
                self.assertEqual(ax.plot([1, 2], [2, 0])[0].get_marker(), "None")
                self.assertEqual(panel(ax, 'a').get_size(), 9.45)
                with style():
                    self.assertEqual(panel(ax, 'b').get_size(), 8.5)
                self.assertEqual(panel(ax, 'c', x=.7).get_position()[0], .7)
                self.assertEqual(panel(ax, 'd').get_size(), 9.45)
            self.assertEqual(mpl.rcParams["lines.marker"], "^")
            self.assertFalse(mpl.rcParams["axes.spines.right"])

    def test_samples_and_intentional_override(self):
        with style(preset="paper", task="pair", palette="lagoon",
                   roles=["one", "two"], marks="samples") as keys:
            _, ax = plt.subplots()
            self.assertEqual([x["marker"] for x in keys.values()], ["o", "o"])
            line = ax.plot([1, 3], [2, 1], **dict(keys["two"], marker='s',
                                                   markerfacecolor="none"))[0]
            self.assertEqual(line.get_marker(), "s")
            self.assertEqual(line.get_markerfacecolor(), "none")

    def test_number_on_line_and_scatter_but_not_empty_label_or_arrow(self):
        with style(preset="paper"):
            fig, ax = plt.subplots()
            ax.set(xlim=(0, 1), ylim=(0, 1))
            ax.plot([.1, .8], [.4, .4])
            ax.scatter([.7], [.85])
            ax.text(.34, .4, "7", va="center")
            ax.text(.7, .85, "3%", ha="center", va="center")
            ax.annotate("Away", (.3,.4), (.35,.7), arrowprops=dict(arrowstyle="->"))
            ax.annotate("", (.5,.4), (.5,.1), arrowprops=dict(arrowstyle="->"))
            report = layout_report(fig)
            self.assertIn("label_on_data", report["flags"])
            self.assertEqual({a["text"] for a in report["label_conflicts"]}, {"7", "3%"})
            self.assertNotIn("label_on_data", layout_report(fig, check_labels=False)["flags"])

    def test_marker_clearance_and_hidden_artist(self):
        fig, ax = plt.subplots()
        ax.set(xlim=(0, 1), ylim=(0, 1))
        item, = ax.plot([.5], [.5], "o", ms=6)
        ax.text(.5,.5,"Hit",va="center")
        self.assertTrue(layout_report(fig,check_labels=True)["label_conflicts"])
        item.set_visible(False)
        self.assertFalse(layout_report(fig,check_labels=True)["label_conflicts"])

    def test_same_width_titles_clear_other_figures_ticks_on_both_sides(self):
        # Identical frames and labelpad. Each figure alone clears its own ticks.
        for side in ("left", "right"):
            with self.subTest(side=side), style(preset="paper"):
                axes = []
                for dpi, ticks in ((150, [0, 3, 6]), (175, [-.05, 0, .10])):
                    fig = plt.figure(figsize=(86.46/25.4, 56/25.4), dpi=dpi)
                    left = 15 if side == "left" else .4
                    ax = fig.add_axes([left/86.46, .18, 1-15.4/86.46, .70])
                    ax.set(xticks=[], ylim=(ticks[0], ticks[-1]), yticks=ticks, ylabel=r"$J\rho_0$")
                    if side == "right":
                        ax.yaxis.tick_right()
                        ax.yaxis.set_label_position(side)
                    axes.append(ax)
                    solo = column_report([ax])
                    self.assertGreater(solo["sides"][side]["title_to_ticks_mm"], 0)
                a, b = axes
                review = column_report([a], [b])
                self.assertIn(side + ".title_tick_overlap", review["warnings"])
                info = review["sides"][side]
                self.assertEqual((info["title_panel"], info["tick_panel"]), ("1.1", "2.1"))
                self.assertLess(info["title_to_ticks_mm"], 0)
                self.assertIn(side + ".title_drift", review["warnings"])
                scaled = column_report([a], [b], width_mm=43.23)
                self.assertAlmostEqual(scaled["sides"][side]["title_to_ticks_mm"],
                                       info["title_to_ticks_mm"]/2, delta=.002)
                # Allow an optical difference between labels at the same column edge.
                for j, ax in enumerate(axes):
                    pos = (4.2 + .22*j)/86.46
                    ax.yaxis.set_label_coords(pos if side == "left" else 1-pos, .53,
                                              transform=ax.figure.transFigure)
                report = column_report([a], [b])
                self.assertGreater(report["sides"][side]["title_to_ticks_mm"], 0)
                self.assertNotIn(side + ".title_tick_overlap", report["warnings"])
                self.assertNotIn(side + ".title_drift", report["warnings"])

    def test_column_frame_review_is_independent_and_nonmutating(self):
        with style(preset="paper"):
            chart = draw(synthetic_spectrum(), wide=False)
            main, cut = chart.axes
            # Exclude the inset scale and an invisible out-of-range tick.
            cut.set_yticks([0, .5, 1, 100000])
            cut.set_ylim(0, 1.22)
            chart.canvas.draw()
            geometry = [(ax.get_position().bounds, ax.axis()) for ax in chart.axes]
            report = column_report((main, cut))
            self.assertEqual(len(report["panels"]), 2)
            self.assertEqual(len(report["panels"][1]["ticks_mm"]["left"]), 3)
            self.assertFalse(report["warnings"], report)
            self.assertEqual(geometry, [(ax.get_position().bounds, ax.axis()) for ax in chart.axes])
            for ax in chart.axes:
                self.assertTrue(all(spine.get_linewidth() == .66 for spine in ax.spines.values()))
            left, y, width, height = cut.get_position().bounds
            cut.set_position([left, y, width-.002, height])
            bad = column_report((main, cut))
            self.assertIn("stack1.frame", bad["warnings"])
            self.assertAlmostEqual(bad["frame_spread_mm"][0]["right"], .002*86.46)
            self.assertAlmostEqual(bad["frame_spread_mm"][0]["left"], 0)
            wide = draw(synthetic_spectrum(), wide=True)
            with self.assertRaises(ValueError):
                column_report([main], [wide.axes[0]])
            with self.assertRaises(ValueError):
                column_report([main, wide.axes[0]])

    def test_column_reserves_space_for_taller_bottom_labels(self):
        # Simulate extra vertical space used by a different type renderer.
        with style(preset="paper"), mpl.rc_context({"xtick.major.pad": 9.0}):
            fig = draw(synthetic_spectrum())
            report = layout_report(fig)
            self.assertFalse(report["flags"], report)
            self.assertGreaterEqual(report["margins_mm"]["bottom"], .2)
            self.assertFalse(column_report(fig.axes)["warnings"])

    def test_same_samples_in_aligned_and_stacked_prints(self):
        q, energy, response, index = data = synthetic_spectrum()
        with style(preset="paper"):
            for wide, width in ((True, 179.25), (False, 86.46)):
                fig = draw(data, wide)
                main, cut = fig.axes
                trace = cut.lines[0]
                actual = trace.get_xdata() if wide else trace.get_ydata()
                np.testing.assert_array_equal(actual, response[:, index])
                self.assertEqual(main.lines[0].get_xdata()[0], q[index])
                np.testing.assert_allclose(trace.get_ydata() if wide else trace.get_xdata(), energy)
                np.testing.assert_allclose(fig.get_figwidth() * 25.4, width)
                report = layout_report(fig)
                self.assertFalse(report["flags"], report)
                self.assertEqual(report["text_range_pt"], [9.25, 9.95])
                if wide:
                    self.assertEqual(cut.get_ylim(), main.get_ylim())
                    self.assertAlmostEqual(cut.bbox.y0, main.bbox.y0)
                    self.assertAlmostEqual(cut.bbox.y1, main.bbox.y1)


class PaperReview(unittest.TestCase):
    def test_wide_figure_note_is_local_to_ready_choices(self):
        for case, expected in [({}, True), ({"single_column_check": "passes"}, True),
                               ({"single_column_check": "user_specified_double"}, False),
                               ({"single_column_check": "comparison_prefers_double",
                                 "reason": "align energy with the projection"}, False)]:
            notes = []
            plan = dict(status="ready", layout=dict(column="double", **case),
                        panels=[dict(raw_source="Eq. 2", data_kind="theory", data_status="available")])
            self.assertFalse(validate(plan, notes=notes))
            self.assertEqual(bool(notes), expected)

    def test_width_run_and_grid_spelling(self):
        figs = [dict(id=str(i), width="double", layout=layout, reviewed=True)
                for i, layout in enumerate(["2 x 2", "2×2", "2X2"])]
        answer = audit(dict(figures=figs+[dict(width="single", reviewed=True)], proof="checked"))
        self.assertFalse(answer["errors"])
        self.assertEqual(len(answer["review"]), 2)
        self.assertFalse(audit(dict(figures=[dict(reviewed=True, id=str(i))
                                             for i in range(5)], proof="checked"))["review"])

    def test_palette_reassignment_and_legitimate_repetition(self):
        carriers = dict(hole="blue", electron="red")
        cutoffs = dict(low="BLUE", high="red")
        figure = dict(reviewed=True, panel_colors=[carriers, carriers, cutoffs])
        plan = dict(figures=[figure], proof="checked")
        self.assertEqual(len(audit(plan)["review"]), 1)
        figure.update(color_reason="Distinct local legend by the two cutoff traces")
        self.assertFalse(audit(plan)["review"])
        ab = dict(figures=[dict(colors=m, reviewed=True) for m in [carriers, cutoffs]], proof="checked")
        self.assertEqual(len(audit(ab)["review"]), 1)
        self.assertFalse(audit(dict(figures=[dict(colors=carriers, reviewed=True)]*2,
                                    proof="checked"))["review"])

    def test_invalid_mapping_is_a_structural_error(self):
        for x in [None, 4, {}, [1], [{"name": []}]]:
            self.assertTrue(audit({"figures": [{"panel_colors": x}]})["errors"])
