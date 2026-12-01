"""Check legend placement and visible spines in rendered display coordinates."""
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import matplotlib as mpl
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.transforms import Bbox
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import aps_figure_style as appearance
import draw_floquet_example
from draw_data_figures import distribution_page, layers_page


class PlotLayoutTests(unittest.TestCase):
    def setUp(self):
        self.addCleanup(plt.close, 'all')

    def figure(self):
        fig = plt.figure(figsize=(4, 2.6), dpi=100)
        return fig, fig.add_axes([.15, .23, .55, .65])

    def bounds(self, ax, legend):
        ax.figure.canvas.draw()
        return legend.get_window_extent(ax.figure.canvas.get_renderer())

    def test_gallery_and_inset_keep_four_sides_even_in_an_open_frame_theme(self):
        hostile = {'axes.spines.' + side: False for side in ('top', 'right', 'bottom', 'left')}
        original = {key: mpl.rcParams[key] for key in hostile}
        with mpl.rc_context(hostile), appearance.style():
            figs = [distribution_page(), layers_page()]
            with patch.object(draw_floquet_example, 'export', side_effect=lambda fig, *a, **k: figs.append(fig)):
                draw_floquet_example.draw('.')
            for ax in [*figs[0].axes[:4], *[figs[1].axes[i] for i in (0, 2, 3)], figs[2].axes[1]]:
                self.assertTrue(ax.axison)
                self.assertTrue(all(ax.spines[s].get_visible() for s in ('top', 'right', 'bottom', 'left')))
            self.assertFalse(figs[1].axes[1].axison)
            self.assertFalse(figs[2].axes[0].axison)
            self.assertIsNotNone(figs[2].axes[1].get_legend())
        self.assertEqual(original, {key: mpl.rcParams[key] for key in hostile})

    def test_prefers_an_interior_gap_even_with_all_four_corners_occupied(self):
        fig, ax = self.figure()
        for x, y, width, height in [(0, 0, .2, 1), (.8, 0, .2, 1), (0, 0, 1, .2), (0, .8, 1, .2)]:
            ax.add_patch(Rectangle((x, y), width, height, transform=ax.transAxes, color='navy'))
        ax.plot([], [], label='Signal')
        legend = appearance.data_legend(ax)
        box = self.bounds(ax, legend)
        gap = Bbox.from_extents(.2, .2, .8, .8).transformed(ax.transAxes)
        self.assertTrue(gap.fully_contains(*box.p0) and gap.fully_contains(*box.p1))
        self.assertFalse(legend.get_frame_on())

    def test_avoids_error_bars_reference_lines_and_panel_letters(self):
        fig, ax = self.figure()
        ax.set(xlim=(0, 1), ylim=(0, 1))
        ax.errorbar([.85], [.7], yerr=.3, capsize=6, label='Estimate')
        ax.axhline(.8, color='black')
        tag = ax.text(.02, .98, '(a)', va='top', transform=ax.transAxes)
        legend = appearance.data_legend(ax)
        box = self.bounds(ax, legend)
        self.assertTrue(ax.bbox.fully_contains(*box.p0) and ax.bbox.fully_contains(*box.p1))
        self.assertFalse(box.overlaps(tag.get_window_extent(fig.canvas.get_renderer())))
        x, lo = ax.transData.transform((.85, .4))
        _, hi = ax.transData.transform((.85, 1))
        self.assertFalse(box.overlaps(Bbox.from_extents(x-1, lo, x+1, hi)))
        y = ax.transData.transform((0, .8))[1]
        self.assertFalse(box.y0 <= y <= box.y1)

    def test_full_image_and_oversize_key_use_clear_space_outside(self):
        for case in ('occupied', 'oversize'):
            with self.subTest(case=case):
                fig, ax = self.figure()
                if case == 'occupied':
                    ax.imshow(np.ones((6, 6)), extent=(0, 1, 0, 1), aspect='auto', cmap='gray')
                    text = 'Signal'
                else:
                    ax.set_position([.12, .23, .20, .65])
                    text = 'Two independent observations'
                ax.plot([], [], label=text)
                neighbour = fig.add_axes([.88, .68, .09, .19])
                legend = appearance.data_legend(ax)
                box = self.bounds(ax, legend)
                self.assertFalse(box.overlaps(ax.bbox))
                self.assertFalse(box.overlaps(neighbour.bbox))
                self.assertTrue(fig.bbox.fully_contains(*box.p0) and fig.bbox.fully_contains(*box.p1))

    def test_no_room_at_final_size_requests_a_legend_gutter(self):
        fig = plt.figure(figsize=(2, 1.5), dpi=100)
        ax = fig.add_axes([0, 0, 1, 1])
        ax.imshow(np.ones((2, 2)), extent=(0, 1, 0, 1), aspect='auto')
        ax.plot([], [], label='Signal')
        with self.assertRaisesRegex(ValueError, 'gutter|row'):
            appearance.data_legend(ax)
        self.assertIsNone(ax.get_legend())
        self.assertTrue(fig.patch.get_visible() and ax.patch.get_visible())

    def test_crowded_single_subplot_reserves_a_row_at_fixed_canvas_size(self):
        for layout in (None, 'constrained'):
            with self.subTest(layout=layout):
                fig, ax = plt.subplots(figsize=(3.6, 2), layout=layout)
                if layout is None:
                    fig.subplots_adjust(left=.12, right=.98, bottom=.15, top=.98)
                ax.imshow(np.ones((3, 3)), extent=(0, 1, 0, 1), aspect='auto')
                ax.plot([], [], label='Measured response')
                ax.plot([], [], label='Independent reference')
                fig.canvas.draw()
                original_height = ax.bbox.height
                original_limits = ax.axis()
                key = appearance.data_legend(ax)
                box = self.bounds(ax, key)
                self.assertFalse(box.overlaps(ax.bbox))
                self.assertTrue(fig.bbox.fully_contains(*box.p0) and fig.bbox.fully_contains(*box.p1))
                self.assertLess(ax.bbox.height, original_height)
                np.testing.assert_allclose(fig.get_size_inches(), [3.6, 2])
                np.testing.assert_allclose(ax.axis(), original_limits)
