"""Render classic axes and test print-size diagnostics independently of the data."""
from pathlib import Path
import sys
import unittest

import matplotlib as mpl
from matplotlib import pyplot as plt
from matplotlib.ticker import NullLocator
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import aps_figure_style as art


class ClassicStyleTests(unittest.TestCase):
    def setUp(self):
        self.addCleanup(plt.close, 'all')

    def test_keep_existing_style_and_override_locally(self):
        with mpl.rc_context({"font.family": "serif", "axes.spines.right": False,
                             "axes.spines.top": True, "lines.linewidth": 2.3}):
            settings = {"axes.spines.top": False,
                        "axes.prop_cycle": mpl.cycler(color=["#145C63", "#A15C23"])}
            with art.style(preset="native", rc=settings):
                fig, ax = plt.subplots()
                curve, = ax.plot([0, 1], [1, 0])
                fig.canvas.draw()
                self.assertFalse(ax.spines["right"].get_visible())
                self.assertFalse(ax.spines["top"].get_visible())
                self.assertEqual(ax.xaxis.label.get_fontfamily(), ["serif"])
                self.assertEqual(curve.get_color(), "#145C63")
                self.assertAlmostEqual(curve.get_linewidth(), 2.3)
            self.assertTrue(mpl.rcParams["axes.spines.top"])

    def test_explicit_legend_can_use_an_exterior_slot(self):
        fig, ax = plt.subplots(figsize=(5, 3))
        fig.subplots_adjust(right=.62)
        ax.plot([0, 1], [1, 0], label="A")
        key = art.data_legend(ax, loc="center left", bbox_to_anchor=(1.03, .5), frameon=True)
        fig.canvas.draw()
        self.assertTrue(key.get_frame_on())
        self.assertGreater(key.get_window_extent().x0, ax.bbox.x1)
        self.assertLess(key.get_window_extent().x1, fig.bbox.x1)

    def test_ticks_text_and_canvas_survive_external_theme(self):
        overrides = {'xtick.bottom': False, 'xtick.minor.top': False,
                     'ytick.major.right': False, 'ytick.labelright': True,
                     'lines.marker': 's', 'axes.spines.top': False}
        with mpl.rc_context(overrides):
            with art.style(preset='classic') as keys:
                self.assertIsNone(keys)
                fig, ax = plt.subplots(figsize=art.size('prb', 112, 68), layout='constrained')
                line, = ax.plot([0, 1], [0, 1])
                ax.set(xlabel=r'$q a$', ylabel=r'$E/J$')
                report = art.layout_report(fig)
                self.assertFalse(report['flags'], report)
                np.testing.assert_allclose(fig.get_size_inches() * 25.4, [112, 68])
                self.assertEqual(line.get_marker(), 'None')
                self.assertFalse(ax.xaxis.label.get_usetex())
                self.assertEqual(ax.xaxis.label.get_fontfamily(), ['DejaVu Serif'])
                self.assertEqual(ax.xaxis.label.get_math_fontfamily(), 'dejavuserif')
                for spine in ax.spines.values():
                    self.assertTrue(spine.get_visible())
                    self.assertLess(spine.get_linewidth(), line.get_linewidth())
                for axis in (ax.xaxis, ax.yaxis):
                    for ticks in (axis.get_major_ticks(), axis.get_minor_ticks()):
                        self.assertTrue(ticks)
                        for tick in ticks:
                            self.assertEqual(tick.get_tickdir(), 'in')
                            self.assertTrue(tick.tick1line.get_visible())
                            self.assertTrue(tick.tick2line.get_visible())
                            self.assertFalse(tick.label2.get_visible())
            for key, value in overrides.items():
                self.assertEqual(mpl.rcParams[key], value)
            with art.style():
                self.assertEqual(mpl.rcParams['font.family'], ['DejaVu Sans'])
                self.assertEqual(mpl.rcParams['lines.marker'], 's')

    def test_explicit_fonts_tex_and_mark_controls(self):
        with art.style(preset='classic', font_family='STIXGeneral', mathtext_fontset='stix',
                       task='pair', roles=['initial', 'final'], marks='points') as keys:
            fig, ax = plt.subplots()
            ax.set_xlabel(r'Path $k$')
            line, = ax.plot([0, 1], [0, 1], **keys['final'])
            ax.xaxis.set_minor_locator(NullLocator())
            fig.canvas.draw()
            self.assertEqual(ax.xaxis.label.get_fontfamily(), ['STIXGeneral'])
            self.assertEqual(ax.xaxis.label.get_math_fontfamily(), 'stix')
            self.assertEqual(line.get_marker(), 'o')
            self.assertEqual(line.get_linestyle(), 'None')
            self.assertFalse(ax.xaxis.get_minor_ticks())
            self.assertTrue(ax.yaxis.get_minor_ticks())
        # Exercise opt-in configuration without requiring a TeX installation.
        with art.style(preset='classic', usetex=True):
            self.assertTrue(mpl.rcParams['text.usetex'])
            self.assertEqual(mpl.rcParams['font.family'], ['serif'])
        for invalid in ({'preset': 'other'}, {'usetex': 'False'}):
            with self.assertRaises(ValueError), art.style(**invalid):
                pass

    def test_shared_spectra_and_inset_legends(self):
        with art.style(preset='classic'):
            fig, panels = plt.subplots(2, 1, sharex=True, figsize=art.size('prb', 140, 115),
                                       layout='constrained')
            x = np.linspace(-4, 4, 121)
            for ax in panels:
                for shift in range(3):
                    ax.plot(x, np.exp(-x*x) + shift)
                ax.set_ylim(0, 7)
            upper = panels[0]
            inset = upper.inset_axes([.12, .60, .55, .35])
            inset.plot(x, np.exp(-x*x), label='Peak')
            inset.set_ylim(0, 3)
            limits = [ax.axis() for ax in (*panels, inset)]
            inset_key = art.data_legend(inset)
            upper.plot([], [], label='Series')
            main_key = art.data_legend(upper, preferred=(.2, .8))
            report = art.layout_report(fig)
            self.assertFalse(report['flags'], report)
            self.assertTrue(inset.bbox.contains(*inset_key.get_window_extent().p0))
            self.assertTrue(inset.bbox.contains(*inset_key.get_window_extent().p1))
            self.assertFalse(main_key.get_window_extent().overlaps(inset.bbox))
            self.assertEqual(limits, [ax.axis() for ax in (*panels, inset)])
            inset_key.get_texts()[0].set_fontsize(6)
            self.assertIn('small_text', art.layout_report(fig)['flags'])
            inset.imshow([[0, 1]], extent=[-5, 5, 0, 3], aspect='auto')
            with self.assertRaisesRegex(ValueError, 'shared legend'):
                art.data_legend(inset)
            self.assertIs(inset.get_legend(), inset_key)

    def test_nested_inset_and_minor_labels_at_insertion_scale(self):
        with art.style(preset='classic'):
            fig, ax = plt.subplots(figsize=art.size('prb', 145, 99))
            ax.set_axis_off()
            parent = ax.inset_axes([.1, .1, .85, .8])
            zoom = parent.inset_axes([.25, .3, .6, .65])
            zoom.set(xticks=[0, 1], yticks=[0, 1])
            zoom.set_xticks([.5, 2], ['A', 'B'], minor=True)
            zoom.set_xlim(0, 1)
            first, outside = zoom.xaxis.get_minor_ticks()
            outside.label1.set_fontsize(5)
            self.assertNotIn('small_text', art.layout_report(fig)['flags'])
            first.label1.set_fontsize(7)
            self.assertEqual(art.layout_report(fig)['text_range_pt'][0], 7)
            reduced = art.layout_report(fig, target_width_mm=72.5)
            self.assertEqual(reduced['text_range_pt'][0], 3.5)
            self.assertIn('small_text', reduced['flags'])
            self.assertIn('tick_frame', reduced['flags'])

    def test_inset_tick_can_cover_a_parent_line_even_if_the_frame_is_clear(self):
        with art.style(preset='classic'):
            fig, ax = plt.subplots(figsize=art.size('prb'))
            ax.set(xlim=(0, 1), ylim=(0, 1))
            inset = ax.inset_axes([.27, .53, .5, .37])
            inset.set(xticks=[.5], yticks=[])
            fig.canvas.draw()
            box = inset.get_xticklabels()[0].get_window_extent()
            y = ax.transData.inverted().transform(box.get_points().mean(axis=0))[1]
            self.assertLess(y, .53)
            trace = ax.axhline(y)
            self.assertIn('inset_line_overlap', art.layout_report(fig)['flags'])
            trace.set_ydata([.18, .18])
            self.assertNotIn('inset_line_overlap', art.layout_report(fig)['flags'])
            trace.set_ydata([.7, .7])
            self.assertIn('inset_line_overlap', art.layout_report(fig)['flags'])
            trace.set_visible(False)
            self.assertNotIn('inset_line_overlap', art.layout_report(fig)['flags'])
