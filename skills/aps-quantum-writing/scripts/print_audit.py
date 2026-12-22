"""Audit a printed figure slot or measure standalone artwork padding.

The slot must contain only the figure above its first caption line. Coordinates
are millimetres from the top-left of an unrotated PDF page. The 3-6 mm test
is a local design target. A gap flag is advisory unless --strict is used.
"""
import argparse
import json
import math
from pathlib import Path
import re
import statistics

MM = 25.4 / 72
LABEL = re.compile(r"^FIG\.(\d+)[.:]")


def labels(page):
    """Identify line-initial APS labels, including PDF text like FIG.2."""
    chars = [c for c in page.chars if c["upright"] and c["text"].strip()]
    for head in chars:
        if head["text"] != "F":
            continue
        em = float(head["size"])
        if em <= 0:
            continue
        line = sorted((c for c in chars if abs(c["top"] - head["top"]) < 0.2 * em),
                      key=lambda c: c["x0"])
        start = line.index(head)
        if start and head["x0"] - line[start - 1]["x1"] < 1.1 * em:
            continue  # Inline reference, rather than the start of a column.
        token = []
        for c in line[start:start + 12]:
            if token and c["x0"] - token[-1]["x1"] > 1.1 * em:
                break
            token.append(c)
            match = LABEL.match("".join(g["text"] for g in token))
            if match:
                yield dict(page=page.page_number, figure=int(match[1]),
                           left_mm=round(head["x0"] * MM, 3),
                           right_mm=round(c["x1"] * MM, 3),
                           top_mm=round(head["top"] * MM, 3),
                           caption_font_pt=round(statistics.median(
                               g["size"] for g in token), 3),
                           caption_font=head["fontname"].split("+")[-1])
                break


def metrics(ink, pitch):
    """Outer ink margins for a raster crop, using pixel boundaries."""
    import numpy as np
    xs = np.flatnonzero(ink.any(axis=0))
    ys = np.flatnonzero(ink.any(axis=1))
    if not xs.size:
        raise ValueError("No visible artwork in the specified region.")
    left, right = int(xs[0]), ink.shape[1] - 1 - int(xs[-1])
    return dict(left_margin_mm=round(left * pitch, 3),
                right_margin_mm=round(right * pitch, 3),
                center_offset_mm=round((left - right) * pitch / 2, 3),
                top_margin_mm=round(int(ys[0]) * pitch, 3),
                ink_width_mm=round((int(xs[-1] - xs[0]) + 1) * pitch, 3),
                bottom_padding_mm=round((ink.shape[0] - 1 - int(ys[-1])) * pitch, 3))


def measure(ink, dpi, label, left, right, top):
    """Use the text label as a seed and measure the first line's actual ink."""
    import numpy as np
    pitch = 25.4 / dpi
    x0, x1, y0 = (round(v / pitch) for v in (left, right, top))
    local = ink[:, x0:x1]
    row = local.any(axis=1)
    y = round(label["top_mm"] / pitch)
    em = round(label["caption_font_pt"] * dpi / 72)
    a, b = (round(label[k] / pitch) for k in ("left_mm", "right_mm"))
    if (em < 5 or a < x0 - 1 or b > x1 + 1 or y <= y0 or y + em > len(row)):
        raise ValueError("Caption anchor is outside the slot or unresolved.")
    hits = np.flatnonzero(ink[y:y + em, max(a, x0):min(b, x1)].any(axis=1))
    if hits.size < 0.25 * em:
        raise ValueError("Caption text has no reliable matching raster ink.")
    # Start at the middle of the label, avoiding disconnected ink above it.
    anchor = y + int(hits[len(hits) // 2])
    blanks = np.flatnonzero(~row[y0:anchor])
    if not blanks.size:
        raise ValueError("No clear separation between artwork and caption.")
    first = y0 + int(blanks[-1]) + 1
    if abs(first - y) > 0.45 * em:
        raise ValueError("Caption ink may be touching artwork or adjacent text.")
    bounds = metrics(local[y0:first], pitch)
    gap = bounds.pop("bottom_padding_mm")
    problems = []
    if min(bounds["left_margin_mm"], bounds["right_margin_mm"],
           bounds["top_margin_mm"]) == 0:
        problems.append("Ink touches the slot boundary. Check clipping and neighboring columns.")
    if min(abs(gap - 3), abs(gap - 6)) <= pitch + 0.001:
        problems.append("Gap within one raster pixel of a limit. Inspect at higher dpi.")
    status = "unclear" if problems else "pass"
    if not 3 <= gap <= 6:
        problems.append("Visible gap outside the 3-6 mm design target.")
        if status != "unclear":
            status = "flag"
    return dict(**bounds, gap_mm=gap, caption_ink_top_mm=round(first * pitch, 3),
                artwork_ink_bottom_mm=round(first * pitch - gap, 3),
                caption_inset_mm=round(label["left_mm"] - left, 3),
                status=status, issues=problems)


def panel_margins(ink, dpi, bands, left, right, top, bottom):
    """Read separate horizontal strips in absolute page mm, excluding the caption."""
    pitch = 25.4 / dpi
    x0, x1 = round(left / pitch), round(right / pitch)
    rows = []
    for start, end in bands:
        if not top <= start < end <= bottom:
            raise ValueError("Each panel band must lie inside the artwork slot, above the caption.")
        crop = ink[round(start / pitch):round(end / pitch), x0:x1]
        m = metrics(crop, pitch)
        rows.append(dict(top=start, bottom=end, left=m["left_margin_mm"],
                         right=m["right_margin_mm"]))
    spread = {side: round(max(p[side] for p in rows) - min(p[side] for p in rows), 3)
              for side in ("left", "right")}
    return dict(panel_margins_mm=rows, panel_margin_spread_mm=spread)


def audit(args):
    import pdfplumber
    import pypdfium2 as pdfium

    result = dict(status="unclear", issues=[])
    with pdfplumber.open(args.pdf) as pdf:
        if args.page is not None and not 1 <= args.page <= len(pdf.pages):
            raise ValueError("Page outside the PDF.")
        pages = pdf.pages if args.page is None else [pdf.pages[args.page - 1]]
        if args.inventory:
            items = [label for pg in pages for label in labels(pg)]
            if not items:
                raise ValueError("No explicit FIG. n. labels in the selected text layer.")
            return dict(status="inventory", labels=items, issues=[])
        pg = pages[0]
        result.update(page=pg.page_number, dpi=args.dpi, ink_threshold=240,
                      page_width_mm=round(pg.width * MM, 3),
                      page_height_mm=round(pg.height * MM, 3))
        if pg.rotation or any(abs(n) > 0.01 for n in pg.bbox[:2]):
            raise ValueError("Rotated or offset PDF. Inspect page coordinates manually.")
        if not args.art:
            left, right, top = args.left, args.right, args.top
            if not (0 <= left < right <= pg.width * MM + 0.001 and
                    0 <= top < pg.height * MM):
                raise ValueError("Invalid mm slot for the selected page.")
            matches = [lab for lab in labels(pg) if lab["figure"] == args.figure
                       and left - 0.05 <= lab["left_mm"] < right]
            if len(matches) != 1:
                raise ValueError("Need one matching FIG. n. label in the selected column.")
            label = matches[0]
            result.update(label, slot_left_mm=left, slot_right_mm=right, slot_top_mm=top)
        with pdfium.PdfDocument(str(args.pdf)) as doc:
            page = doc[pg.page_number - 1]
            if any(abs(a - b) > 0.02 for a, b in zip(page.get_size(), (pg.width, pg.height))):
                raise ValueError("Raster and text page boxes differ. Inspect the crop manually.")
            bitmap = page.render(scale=args.dpi / 72, grayscale=True)
            ink = bitmap.to_numpy() < 240
            bitmap.close()
            page.close()
        try:
            if args.art:
                result.update(metrics(ink, 25.4 / args.dpi), status="measured")
            else:
                result.update(measure(ink, args.dpi, label, left, right, top))
            if getattr(args, "panel", None):
                if args.art:
                    # Include the partial last pixel of the full PDF page.
                    pitch = 25.4 / args.dpi
                    bounds = 0, ink.shape[1] * pitch, 0, ink.shape[0] * pitch
                else:
                    bounds = left, right, top, result["caption_ink_top_mm"]
                result.update(panel_margins(ink, args.dpi, args.panel, *bounds))
        except ValueError as exc:
            result["status"] = "unclear"
            result["issues"].append(str(exc))
        return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--strict", action="store_true", help="give a nonzero exit code for a design gap flag")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--inventory", action="store_true", help="list caption anchors")
    mode.add_argument("--art", action="store_true", help="measure standalone artwork")
    parser.add_argument("--page", type=int, help="one-based page number")
    parser.add_argument("--figure", type=int, help="numeric FIG. label")
    for key in ("left", "right", "top"):
        parser.add_argument("--" + key, type=float, help="slot " + key + " edge in mm")
    parser.add_argument("--panel", type=float, nargs=2, action="append", metavar=("TOP", "BOTTOM"),
                        help="measure a panel's visible outer margins in mm from the page top, repeat per panel")
    parser.add_argument("--dpi", default=300, type=int, help="raster dpi (150-1200)")
    args = parser.parse_args(argv)
    slot = (args.figure, args.left, args.right, args.top)
    if not 150 <= args.dpi <= 1200:
        parser.error("--dpi must be between 150 and 1200")
    if args.inventory and args.panel:
        parser.error("choose a placed figure or --art for panel measurements")
    if args.inventory or args.art:
        if any(v is not None for v in slot):
            parser.error("omit the figure and slot in inventory or art mode")
        if args.art and args.page is None:
            args.page = 1
    elif args.page is None or None in slot or not all(map(math.isfinite, slot)):
        parser.error("supply --page --figure --left --right --top for a placed figure")
    try:
        report = audit(args)
    except ValueError as exc:
        report = dict(status="unclear", issues=[str(exc)])
    except (ImportError, OSError) as exc:
        report = dict(status="error", issues=[str(exc)])
    print(json.dumps(report, indent=2, allow_nan=False))
    if report["status"] == "error":
        return 2
    return int(report["status"] == "unclear" or (args.strict and report["status"] == "flag"))


if __name__ == "__main__":
    raise SystemExit(main())
