import colorsys
import json
import re
from pathlib import Path
import sys
import unittest

from matplotlib import pyplot as plt
from matplotlib import rcParams
import numpy as np

P=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(P/"scripts"))
import figure_theme as ft
import aps_figure_style as st
from alignment import alignment
from render_themes import chart


class SemanticColors(unittest.TestCase):
    def setUp(self):
        self.addCleanup(plt.close,"all")

    def test_ledger(self):
        data=json.loads((P/"evidence/palette-studies/records.json").read_bytes())
        self.assertEqual(len(data),100)
        for k in ("id","url","title","doi"):
            vals=[re.sub(r"[\W_]+","",v[k].casefold()) for v in data if v[k]]
            self.assertEqual(len(vals),len(set(vals)))
        self.assertEqual(sum(len(v["colors"]) for v in data),456)
        self.assertTrue(all(v["version"]=="published" and v["url"].startswith("https://") for v in data))
        self.assertEqual(sum(v["doi"] is None for v in data),9)
        old={r["doi"].lower() for r in json.loads((P/"evidence/papers.json").read_bytes())}
        self.assertEqual(sum((r["doi"] or "").lower() in old for r in data),20)
        both=[]
        for v in data:
            self.assertTrue(all(v.get(k) for k in ("venue","meaning","method","layout","lesson","figure")))
            self.assertTrue(all(n>0 for n in v["raster"]["matching_pixels"]))
            self.assertEqual(len(v["colors"]),len(v["raster"]["matching_pixels"]))
            self.assertRegex(v["raster"]["sha256"],r"^[a-f0-9]{64}$")
            hls=[colorsys.rgb_to_hls(*[a/255 for a in bytes.fromhex(c[1:])]) for c in v["colors"]]
            h=[x*360 for x,l,s in hls if .12<=l<=.88 and s>=.25]
            if any(175<=x<260 for x in h) and any(x>=345 or x<55 for x in h):
                both.append(v["kind"])
        self.assertEqual((len(both),both.count("categorical"),both.count("sequential")),(65,26,4))
        catalog=json.loads((P/"assets/figure-themes.json").read_bytes())
        self.assertEqual(catalog["tasks"],{k:list(v) for k,v in ft.TASKS.items()})
        self.assertEqual(set(catalog["choices"]),set(ft.LINES)|set(ft.FILLS)|set(ft.MAPS))
        self.assertEqual(len(catalog["choices"]),18)
        for n,r in catalog["choices"].items():
            self.assertEqual(list(ft.samples(n)),r["roles_or_samples"])
            self.assertTrue(set(r["cases"]) <= {x["id"] for x in data})
            self.assertIn(n,ft.options(r["primary_task"]))

    def test_same_paper_reordered_or_omitted_role(self):
        orig=rcParams["axes.prop_cycle"]
        roles=["one","two","three","four"]
        with st.style(task="algorithms",roles=roles) as d:
            fig,(a,b)=plt.subplots(1,2)
            for ax,names in ((a,roles),(b,roles[::-1][1:])):
                for k in names:
                    ax.plot([0,1],[1,2],**d[k])
            self.assertEqual(a.lines[2].get_color(),b.lines[0].get_color())
            self.assertEqual(a.lines[2].get_marker(),b.lines[0].get_marker())
        self.assertEqual(orig,rcParams["axes.prop_cycle"])
        with st.style(task="sizes",roles=roles) as by_size:
            self.assertNotEqual(by_size["one"]["color"],d["one"]["color"])
        with self.assertRaises(ValueError):
            with st.style(task="pair",palette="depth",roles=roles[:2]): pass
        with self.assertRaises(ValueError): ft.registry("lagoon",roles)
        with self.assertRaises(ValueError): ft.registry("lagoon",["a","a"])
        with self.assertRaises(ValueError): ft.options("algorithms",6)
        self.assertEqual(ft.options("algorithms",5),("iris",))

    def test_loss_of_color(self):
        for k in ft.LINES:
            r=ft.check(k)
            self.assertGreaterEqual(min(r["white_contrast"]),3)
            self.assertFalse(any(r["review"].values()),k)
        self.assertTrue(ft.check("fjord")["close_gray_pairs"])
        for v in ("normal","gray",*ft.TRANSFORM):
            out=ft.proof(np.eye(3),v)
            self.assertTrue(np.all((out>=0)&(out<=1)))
        self.assertTrue(np.allclose(ft.proof(np.eye(3),"gray").std(axis=1),0))

    def test_scale_validity(self):
        for k,v in ft.MAPS.items():
            if v=="cyclic":
                self.assertTrue(ft.check(k)["seam_equal"])
            else: self.assertLessEqual(ft.check(k)["max_step_back_L"],.001,k)
        params=ft.field("RdBu_r",-2,1,center=0)
        self.assertAlmostEqual(params["norm"](0),.5)
        self.assertFalse(np.allclose(params["cmap"](np.ma.masked),params["cmap"](.5)))
        with self.assertRaises(ValueError): ft.field("magma",0,2,log=True)
        with self.assertRaises(ValueError): ft.field("twilight",0,1,period=2*np.pi)
        with self.assertRaises(ValueError): ft.field("RdBu_r",-1,1)
        with self.assertRaises(ValueError): ft.field("Blues",0,1,center=0)
        with self.assertRaises(ValueError): ft.field("viridis",0,float("inf"))

    def test_actual_render(self):
        with st.style():
            for n in list(ft.LINES)+list(ft.MAPS)+list(ft.FILLS):
                fig=chart(n)
                if n!="circuit": self.assertFalse(st.layout_report(fig)["flags"],n)
                plt.close(fig)

    def test_alignment_declaration(self):
        fig=plt.figure(figsize=(4,4))
        a=fig.add_axes([.14,.59,.72,.36])
        b=fig.add_axes([.14,.11,.72,.36])
        c=fig.add_axes([.88,.59,.035,.36])
        self.assertFalse(alignment(fig,stacks=[(a,b)],vertical_keys=[(a,c)])["warnings"])
        b.set_position([.19,.11,.72,.36])
        c.set_position([.88,.56,.035,.36])
        flags=alignment(fig,stacks=[(a,b)],vertical_keys=[(a,c)])["warnings"]
        self.assertIn("stack1.frame",flags)
        self.assertIn("vbar1.frame",flags)
        with self.assertRaises(ValueError): alignment(fig)
