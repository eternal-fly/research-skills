"""Render reference samples next to their labels and check the occupied area."""
from contextlib import ExitStack
import sys
from pathlib import Path
import unittest
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.transforms import Bbox
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import aps_figure_style as art


class InsideKeyTest(unittest.TestCase):
    def column(self):
        stack=ExitStack()
        self.addCleanup(stack.close)
        stack.enter_context(art.style(preset='paper'))
        fig=plt.figure(figsize=art.size('prb',86.46,61),dpi=180)
        self.addCleanup(plt.close,fig)
        ax=fig.add_axes([.16,.19,.80,.77],xlim=(0,1),ylim=(0,1))
        ax.set(xlabel='Control',ylabel='Signal')
        return fig,ax

    def rows(self,ax):
        lines=[]
        for name,marker,ls,color,v in [('First','o','-','#101720',.10),('Second','s','--','#b33116',.3)]:
            lines.extend(ax.plot([.1,.4,.85],[v,.12+v,.1+v],lw=1,ms=3.85,
                         marker=marker,mec=color,mfc='white',color=color,label=name,ls=ls))
        return lines

    def test_actual_samples_printed_type_and_frame(self):
        fig,ax=self.column()
        samples=self.rows(ax)
        key=art.data_legend(ax,ncols='auto',inside_only=True)
        fig.canvas.draw()
        box=key.get_window_extent(fig.canvas.get_renderer())
        self.assertTrue(ax.bbox.fully_contains(*box.p0) and ax.bbox.fully_contains(*box.p1))
        self.assertFalse(key.get_frame_on())
        self.assertEqual([t.get_text() for t in key.get_texts()],['First','Second'])
        self.assertEqual([t.get_fontsize() for t in key.get_texts()],[9.25]*2)
        self.assertEqual(len(key.get_lines()),2)
        for s,k in zip(samples,key.get_lines()):
            for fn in ('get_marker','get_color','get_markeredgecolor','get_markerfacecolor',
                       'get_linestyle','get_linewidth','get_markersize'):
                self.assertEqual(getattr(s,fn)(),getattr(k,fn)())
        self.assertFalse(art.layout_report(fig)['flags'])

    def test_clear_strip_wide_key_preserves_series_order_and_limits(self):
        fig,ax=self.column()
        lines=self.rows(ax)
        for y,h in [(0,.405),(.60,.4)]:
            ax.add_patch(Rectangle((0,y),1.,h,color='#e0f0f5'))
        before=np.r_[ax.get_position().bounds,ax.axis()]
        with self.assertRaisesRegex(ValueError,'inside the frame'):
            art.data_legend(ax,inside_only=True,ncols=1)
        key=art.data_legend(ax,inside_only=True,ncols='auto',
                            handles=iter(lines),labels=iter(['One','Two']))
        fig.canvas.draw()
        renderer=fig.canvas.get_renderer()
        box=key.get_window_extent(renderer)
        gap=Bbox.from_extents(0,.405,1,.60).transformed(ax.transAxes)
        self.assertTrue(gap.fully_contains(*box.p0) and gap.fully_contains(*box.p1))
        self.assertEqual([t.get_text() for t in key.get_texts()],['One','Two'])
        a,b=key.get_texts()
        self.assertAlmostEqual(a.get_window_extent(renderer).y0,b.get_window_extent(renderer).y0)
        np.testing.assert_allclose(before,np.r_[ax.get_position().bounds,ax.axis()])
        # A paper key should make the same choice without an explicit option.
        key.remove()
        key=art.data_legend(ax)
        fig.canvas.draw()
        placed=key.get_window_extent(fig.canvas.get_renderer())
        self.assertTrue(gap.fully_contains(*placed.p0) and gap.fully_contains(*placed.p1))

    def test_no_room_preserves_old_key_and_inset(self):
        fig,ax=self.column()
        self.rows(ax)
        last=ax.legend(loc='upper left')
        ax.imshow(np.ones((4,5)),extent=(0,1,0,1),aspect='auto',alpha=.1)
        left=ax.inset_axes([.05,.03,.25,.22])
        fig.canvas.draw()
        old=np.r_[ax.get_position().bounds,left.get_position().bounds,ax.axis()]
        with self.assertRaisesRegex(ValueError,'shared key'):
            art.data_legend(ax,ncols='auto',inside_only=True)
        fig.canvas.draw()
        self.assertIs(last,ax.get_legend())
        self.assertTrue(last.get_visible())
        np.testing.assert_allclose(old,np.r_[ax.get_position().bounds,left.get_position().bounds,ax.axis()])

    def test_manual_location_and_exterior_still_available(self):
        fig,ax=self.column()
        self.rows(ax)
        with self.assertRaisesRegex(ValueError,'explicit anchor'):
            art.data_legend(ax,inside_only=True,loc='best')
        with self.assertRaisesRegex(ValueError,'ncols'):
            art.data_legend(ax,ncols='auto',ncol=1)
        ax.imshow(np.ones((4,5)),extent=(0,1,0,1),aspect='auto')
        ax.set_position([.15,.20,.52,.70])
        k=art.data_legend(ax,ncols='auto',fontsize=8.5)
        fig.canvas.draw()
        self.assertFalse(ax.bbox.overlaps(k.get_window_extent(fig.canvas.get_renderer())))
