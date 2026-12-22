"""Regression tests for a local column crop and text-anchored caption audit."""
from contextlib import redirect_stdout
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "print_audit.py"
SPEC = importlib.util.spec_from_file_location("print_audit", SCRIPT)
audit = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit)
READY = all(importlib.util.find_spec(p) for p in ("numpy", "pdfplumber", "pypdfium2"))


def fixture(bottom=80, caption="FIG.2. Local caption"):
    """Two columns in PDF points. The left block crosses the right caption."""
    stream = (f"10 20 100 150 re f\n150 {bottom} 80 80 re f\n"
              "BT /F1 9 Tf 10 10 Td (See FIG. 1. in text.) Tj ET\n"
              f"BT /F1 9 Tf 140 62 Td ({caption}) Tj ET\n").encode("ascii")
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 260 200] "
        b"/Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        b"<< /Length %d >>\nstream\n" % len(stream) + stream + b"endstream",
    ]
    data = bytearray(b"%PDF-1.4\n")
    offsets = []
    for i, obj in enumerate(objects, 1):
        offsets.append(len(data))
        data.extend(b"%d 0 obj\n" % i + obj + b"\nendobj\n")
    start = len(data)
    data.extend(b"xref\n0 6\n0000000000 65535 f \n")
    for offset in offsets:
        data.extend(b"%010d 00000 n \n" % offset)
    data.extend(b"trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % start)
    return data


@unittest.skipUnless(READY, "requires numpy, pdfplumber and pypdfium2")
class TestPrintAudit(unittest.TestCase):
    slot = "--page 1 --figure 2 --left 49 --right 88 --top 9"

    def run_pdf(self, options, **kwargs):
        with tempfile.TemporaryDirectory() as directory:
            pdf = Path(directory) / "example.pdf"
            pdf.write_bytes(fixture(**kwargs))
            result = io.StringIO()
            with redirect_stdout(result):
                code = audit.main([str(pdf), *options.split()])
        report = json.loads(result.getvalue())
        self.assertEqual(code, int(report["status"] == "unclear" or
                                   ("--strict" in options and report["status"] == "flag")))
        return report

    def test_inventory_skips_inline_references(self):
        for caption in ("FIG.2. Local caption", "FIG. 2. Local caption"):
            data = self.run_pdf("--inventory", caption=caption)
            self.assertEqual([label["figure"] for label in data["labels"]], [2])

    def test_column_gap_and_alignment(self):
        data = self.run_pdf(self.slot)
        self.assertEqual(data["status"], "pass", data)
        # Helvetica cap height is about 0.72 em. Allow for antialiasing at both edges.
        expected = (80 - 62 - 0.72 * 9) * audit.MM
        self.assertAlmostEqual(data["gap_mm"], expected, delta=3 * 25.4 / data["dpi"])
        self.assertEqual(data["caption_font_pt"], 9.0)
        self.assertAlmostEqual(data["left_margin_mm"], 150 * audit.MM - 49, delta=0.12)
        self.assertAlmostEqual(data["right_margin_mm"], 88 - 230 * audit.MM, delta=0.12)
        self.assertAlmostEqual(data["center_offset_mm"], 190 * audit.MM - 68.5, delta=0.12)

    def test_panel_bands_use_column_coordinates_and_exclude_neighbors(self):
        data = self.run_pdf(self.slot + " --panel 13 22 --panel 24 40")
        self.assertEqual(data["status"], "pass")
        self.assertEqual(len(data["panel_margins_mm"]), 2)
        for band in data["panel_margins_mm"]:
            self.assertAlmostEqual(band["left"], data["left_margin_mm"])
            self.assertAlmostEqual(band["right"], data["right_margin_mm"])
        self.assertEqual(data["panel_margin_spread_mm"], {"left": 0, "right": 0})
        invalid = self.run_pdf(self.slot + " --panel 40 58")
        self.assertEqual(invalid["status"], "unclear")

    def test_panel_bands_reveal_insets_hidden_by_combined_bounds(self):
        import numpy as np
        ink = np.zeros((200, 900), dtype=bool)
        ink[10:75, 35:895] = True
        ink[110:180, 98:879] = True
        report = audit.panel_margins(ink, 254, [(0, 9), (10, 19)], 0, 90, 0, 20)
        self.assertEqual(report["panel_margin_spread_mm"], {"left": 6.3, "right": 1.6})
        self.assertEqual(report["panel_margins_mm"][1]["left"], 9.8)
        with self.assertRaises(ValueError):
            audit.panel_margins(ink, 254, [(8, 10)], 0, 90, 0, 20)

    def test_full_width_band_includes_the_last_partial_pixel(self):
        data = self.run_pdf("--art --dpi 300 --panel 0 70")
        panel = data["panel_margins_mm"][0]
        self.assertEqual(panel["left"], data["left_margin_mm"])
        self.assertEqual(panel["right"], data["right_margin_mm"])

    def test_bad_gaps(self):
        for bottom in (72, 91):
            data = self.run_pdf(self.slot, bottom=bottom)
            self.assertEqual(data["status"], "flag", data)

    def test_gap_flag_is_advisory_by_default(self):
        self.assertEqual(self.run_pdf(self.slot, bottom=91)["status"], "flag")
        self.assertEqual(self.run_pdf(self.slot + " --strict", bottom=91)["status"], "flag")

    def test_missing_or_clipped_figure(self):
        for options in (self.slot.replace("--figure 2", "--figure 3"),
                        self.slot.replace("--top 9", "--top 30"),
                        self.slot.replace("--right 88", "--right 76")):
            data = self.run_pdf(options)
            self.assertEqual(data["status"], "unclear", data)
            self.assertTrue(data["issues"])

    def test_artwork_has_no_caption_verdict(self):
        data = self.run_pdf("--art")
        self.assertEqual(data["status"], "measured")
        self.assertGreater(data["bottom_padding_mm"], 0)
        self.assertNotIn("gap_mm", data)


if __name__ == "__main__":
    unittest.main()
