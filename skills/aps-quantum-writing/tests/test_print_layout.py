"""Physical checks against synthetic examples. Geometry is not a scientific review."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import matplotlib as mpl
from matplotlib import pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import aps_figure_style as appearance
import generate_figure_examples as examples


class PrintLayoutTests(unittest.TestCase):
    def setUp(self):
        self.addCleanup(plt.close, 'all')

    def test_subscript_and_unit_do_not_enlarge_the_whole_title(self):
        with appearance.style():
            fig, ax = plt.subplots(figsize=appearance.size('pra'))
            examples.axes_finish(ax, r'Field $h/J$', r'Population $P_e$')
            self.assertEqual(ax.yaxis.label.get_text(), r'Population $P_e$')
            self.assertLessEqual(ax.yaxis.label.get_size(), ax.xaxis.label.get_size()+0.5)

    def test_audit_at_inserted_size_without_changing_limits(self):
        with appearance.style():
            fig, ax = plt.subplots(figsize=appearance.size('pra'))
            fig.subplots_adjust(left=.32, right=.79, bottom=.28, top=.69)
            ax.plot([1, 3], [-.1, .3])
            ax.set_ylabel('Estimate')
            ax.text(.5, .5, 'B', fontsize=16, transform=ax.transAxes)
            initial = ax.get_position().bounds, ax.axis()
            report = appearance.layout_report(fig)
            self.assertIn('large_text', report['flags'])
            self.assertIn('outer_space', report['flags'])
            self.assertGreater(report['margins_mm']['right'], 15)
            self.assertIn('small_text', appearance.layout_report(fig, target_width_mm=42.5)['flags'])
            self.assertEqual(initial, (ax.get_position().bounds, ax.axis()))

    def test_detects_cutoff_and_separate_gutter(self):
        fig, axs = plt.subplots(1, 2, figsize=(7, 2.8))
        fig.subplots_adjust(wspace=1.1)
        fig.text(-.01, .3, 'outside')
        for ax in axs:
            ax.plot([1, 2], [1, 2])
        flags = appearance.layout_report(fig)['flags']
        self.assertIn('clipped', flags)
        self.assertIn('panel_gap', flags)

    def test_deliberate_blank_data_region_is_not_an_outer_margin(self):
        fig = plt.figure(figsize=(3.5, 2.7))
        ax = fig.add_axes([.13, .14, .83, .80])
        ax.errorbar([1, 2], [1, 1.1], yerr=.05)
        ax.set_ylim(0, 10)
        self.assertNotIn('outer_space', appearance.layout_report(fig)['flags'])
        self.assertEqual(ax.get_ylim(), (0., 10.))

    def test_corner_labels_and_frame_are_checked_separately(self):
        with appearance.style():
            fig, ax = plt.subplots(figsize=appearance.size('pra'))
            for axis in (ax.xaxis, ax.yaxis):
                axis.set_ticks([0, .25, .5, .75, 1])
                axis.set_major_formatter('{x:.2f}')
            ax.tick_params(axis='both', pad=2.4)
            initial = ax.get_position().bounds, ax.axis()
            report = appearance.layout_report(fig)
            self.assertIn('tick_overlap', report['flags'])
            self.assertIn('tick_frame', report['flags'])
            self.assertEqual(initial, (ax.get_position().bounds, ax.axis()))
            ax.tick_params(axis='x', pad=7)
            ax.tick_params(axis='y', pad=4)
            self.assertFalse(set(appearance.layout_report(fig)['flags']) & {'tick_frame', 'tick_overlap'})
            self.assertIn('tick_frame', appearance.layout_report(fig, target_width_mm=42.5)['flags'])

    def test_top_right_reversed_inset_and_hidden_ticks(self):
        with appearance.style():
            fig, ax = plt.subplots(figsize=appearance.size('pra'))
            ax.set(xticks=[], yticks=[])
            inset = ax.inset_axes([.2, .2, .5, .5])
            inset.set(xticks=[0, 1], yticks=[0, 1], xlim=(1, 0), ylim=(1, 0))
            inset.xaxis.tick_top()
            inset.yaxis.tick_right()
            for axis in (inset.xaxis, inset.yaxis):
                axis.set_major_formatter('{x:.2f}')
            inset.tick_params(pad=1)
            self.assertIn('tick_overlap', appearance.layout_report(fig)['flags'])
            inset.tick_params(labeltop=False, labelright=False)
            self.assertFalse(set(appearance.layout_report(fig)['flags']) & {'tick_frame', 'tick_overlap'})

    def test_neighbor_ticks_in_view_only(self):
        with appearance.style():
            fig, ax = plt.subplots(figsize=appearance.size('pra'))
            ax.set(xticks=[0, .01, .5, 1], yticks=[])
            self.assertIn('tick_overlap', appearance.layout_report(fig)['flags'])
            ax.set_xlim(.1, 1)
            self.assertNotIn('tick_overlap', appearance.layout_report(fig)['flags'])

    def test_publication_examples_are_legible_and_aligned(self):
        measured = {}
        def capture(fig, stem, **kwargs):
            if stem.name == 'compact_table':
                return
            report = appearance.layout_report(fig)
            measured[stem.name] = report
            self.assertFalse(report['flags'], (stem.name, report))
            self.assertAlmostEqual(report['width_mm'], 85 if stem.name[:3] in ('prl','pra') else 178)
            if stem.name == 'prx_quantum_multipanel':
                self.assertAlmostEqual(fig.axes[3].bbox.x1, fig.axes[1].bbox.x1, delta=1)
                for axis in (fig.axes[3].xaxis, fig.axes[3].yaxis):
                    labels = [tick.get_text() for tick in axis.get_ticklabels()]
                    self.assertEqual(labels, ['0', '0.25', '0.5', '0.75', '1'])
            if stem.name == 'prb_heatmaps':
                self.assertEqual(fig.axes[0].images[0].get_clim(), fig.axes[1].images[0].get_clim())
                self.assertEqual(fig.axes[0].get_ylim(), fig.axes[1].get_ylim())
            if stem.name == 'pra_errorbars':
                self.assertGreater(report['axes_area_fraction'], .6)
                self.assertEqual(len(fig.axes[0].containers[0].lines[2][0].get_segments()), 7)
        with patch.object(examples, 'export', side_effect=capture), patch.object(examples, 'overview'):
            examples.run(Path('.'))
        self.assertEqual(len(measured), 4)

    def test_colorbar_occupies_gutter_and_inset_text_is_checked(self):
        fig = plt.figure(figsize=(7, 3))
        left = fig.add_axes([.09, .16, .34, .75])
        cax = fig.add_axes([.455, .16, .018, .75])
        right = fig.add_axes([.57, .16, .36, .75])
        im = left.imshow([[0, 1]], aspect='auto')
        fig.colorbar(im, cax=cax, ticks=[0, 1])
        right.plot([0, 1], [0, 1])
        inset = right.inset_axes([.2, .5, .2, .2])
        inset.set_title('Inset', fontsize=6)
        report = appearance.layout_report(fig)
        self.assertIn('small_text', report['flags'])
        self.assertNotIn('panel_gap', report['flags'])
        self.assertAlmostEqual(report['axes_area_fraction'], .525)

    def test_two_independent_scale_lengths_do_not_define_the_panel_gutter(self):
        fig = plt.figure(figsize=(7, 3.5))
        for left in (.07, .55):
            ax = fig.add_axes([left, .14, .41, .64])
            im = ax.imshow([[0, 1]], aspect='auto')
            bar = fig.add_axes([left + .18, .918, .23, .036])
            fig.colorbar(im, cax=bar, orientation='horizontal', ticks=[0, 1])
        report = appearance.layout_report(fig)
        self.assertGreater(max(report['gaps_mm']), 20.)
        self.assertNotIn('panel_gap', report['flags'])

    def test_overlapping_scale_labels_still_count(self):
        fig = plt.figure(figsize=(7, 3.5))
        for left in (.08, .481):
            bar = fig.add_axes([left, .79, .40, .05])
            fig.colorbar(mpl.cm.ScalarMappable(), cax=bar, orientation='horizontal',
                         ticks=[0, 1])
        report = appearance.layout_report(fig)
        self.assertIn('panel_overlap', report['flags'])
        self.assertIn('tick_overlap', report['flags'])

    def test_gallery_colorbars_and_schematic_inset_keep_ticks_clear(self):
        import draw_data_figures as gallery
        import draw_floquet_example as circuit

        def check(fig, *args, **kwargs):
            self.assertFalse(appearance.layout_report(fig)['tick_issues'])

        with appearance.style(), patch.object(circuit, 'export', side_effect=check):
            for page in [gallery.marks_page, gallery.distribution_page, gallery.layers_page,
                         gallery.scalar_page]:
                with self.subTest(page=page.__name__):
                    check(page())
            circuit.draw('.')

    def test_export_does_not_inherit_a_tight_crop(self):
        with tempfile.TemporaryDirectory() as tmp, mpl.rc_context({'savefig.bbox': 'tight'}):
            fig, ax = plt.subplots(figsize=(4, 3))
            ax.plot([0, 1], [0, 1])
            stem = Path(tmp) / 'plot'
            with self.assertWarnsRegex(UserWarning, 'outer_space'):
                appearance.export(fig, stem, formats=('png',), dpi=100)
            self.assertEqual(plt.imread(stem.with_suffix('.png')).shape[:2], (300, 400))
