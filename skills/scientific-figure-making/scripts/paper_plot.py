"""Paper-size matplotlib helpers. Import from a project script or run --demo-dir DIR.
No network, font downloads, or global style changes at import. Data in demo() are synthetic.
"""
from contextlib import contextmanager
from pathlib import Path
import argparse
import math
import warnings

import matplotlib as mpl
from matplotlib import font_manager
from matplotlib.text import Text
from matplotlib.container import BarContainer

INK = "#483e8c"
BLUE = "#1b76d2"
ORANGE = "#dc8969"


def _positive(x, name):
    if not math.isfinite(x) or x <= 0:
        raise ValueError(name + " must be positive and finite")


@contextmanager
def paper_style(caption_pt=8, fonts=None):
    """Use inside a with-block that includes export. Width and text refer to print size."""
    _positive(caption_pt, "caption_pt")
    choices = fonts or ["Arial", "Helvetica", "HarmonyOS Sans SC", "Microsoft YaHei",
                        "Noto Sans CJK SC", "Source Han Sans SC", "DejaVu Sans"]
    available = {f.name for f in font_manager.fontManager.ttflist}
    stack = [f for f in choices if f in available]
    if not stack:
        raise ValueError("No requested font is installed. Choose an installed family.")
    with mpl.rc_context({
        "font.family": stack, "font.size": caption_pt,
        "axes.labelsize": caption_pt + 0.5, "axes.titlesize": caption_pt + 1,
        "xtick.labelsize": caption_pt, "ytick.labelsize": caption_pt,
        "legend.fontsize": caption_pt, "legend.frameon": False,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.linewidth": 0.7, "lines.linewidth": 1.4, "lines.markersize": 4.5,
        "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "none",
        "savefig.bbox": None, "savefig.facecolor": "white", "text.usetex": False,
    }):
        yield


def panel(width_mm=85, height_mm=60, rows=1, cols=1, **kwargs):
    """Return fig, axes (always 2-D). Choose dimensions from the target template."""
    from matplotlib import pyplot as plt
    _positive(width_mm, "width_mm")
    _positive(height_mm, "height_mm")
    kwargs.setdefault("layout", "constrained")
    return plt.subplots(rows, cols, squeeze=False,
                        figsize=(width_mm / 25.4, height_mm / 25.4), **kwargs)


def inspect_size(fig, *, placed_mm=None, caption_pt=8):
    """Advisory checks on a live canvas. The compiled manuscript still needs inspection."""
    _positive(caption_pt, "caption_pt")
    original_mm = fig.get_figwidth() * 25.4
    width = original_mm if placed_mm is None else placed_mm
    _positive(width, "placed_mm")
    scale = width / original_mm
    problems = []
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        fig.canvas.draw()
    problems.extend(str(w.message) for w in caught)
    renderer = getattr(fig.canvas, "get_renderer", lambda: None)()
    if renderer is None:
        problems.append("Canvas lacks a renderer. Check bounds in the exported file.")
    # Matplotlib often allocates labeled ticks just outside the visible range.
    hidden = set()
    for ax in fig.axes:
        for axis in (ax.xaxis, ax.yaxis):
            lo, hi = sorted(axis.get_view_interval())
            margin = abs(hi - lo) * 1e-9
            for tick in axis.get_major_ticks() + axis.get_minor_ticks():
                if not (ax.get_visible() and ax.axison and axis.get_visible() and
                        tick.get_visible() and lo-margin <= tick.get_loc() <= hi+margin):
                    hidden.update([tick.label1, tick.label2])
    text_sizes = []
    for item in fig.findobj(match=Text):
        label = item.get_text().strip()
        if item in hidden or not item.get_visible() or not label:
            continue
        if item.axes is not None and not item.axes.get_visible():
            continue
        size = item.get_fontsize() * scale
        text_sizes.append(size)
        if renderer is None:
            continue
        bb = item.get_window_extent(renderer)
        if bb.width and bb.height and (bb.x0 < -1 or bb.y0 < -1 or
                bb.x1 > fig.bbox.x1 + 1 or bb.y1 > fig.bbox.y1 + 1):
            problems.append("Possible clipped text: " + label[:60])
    if text_sizes and min(text_sizes) < caption_pt * 0.85:
        problems.append("Small text at placed width: %.2f pt vs %.2f pt caption" %
                        (min(text_sizes), caption_pt))
    for i, ax in enumerate(fig.axes, start=1):
        if not ax.get_visible() or not ax.axison:
            continue
        for group in ax.containers:
            if not isinstance(group, BarContainer):
                continue
            horizontal = group.orientation == "horizontal"
            lim = ax.get_xlim() if horizontal else ax.get_ylim()
            axis_scale = ax.get_xscale() if horizontal else ax.get_yscale()
            if axis_scale != "linear" or min(lim) <= 0 <= max(lim):
                continue
            if any(p.get_visible() and (p.get_x() if horizontal else p.get_y()) == 0
                   for p in group.patches):
                problems.append("Panel %d: zero-based bars clipped by axis limits" % i)
        if renderer is None:
            continue
        for axis, labels in [("x", ax.get_xticklabels()), ("y", ax.get_yticklabels())]:
            bounds = [lab.get_window_extent(renderer) for lab in labels
                      if lab not in hidden and lab.get_visible() and lab.get_text().strip()]
            if any(a.overlaps(b) for a, b in zip(bounds, bounds[1:])):
                problems.append("Panel %d: inspect adjacent %s tick labels" % (i, axis))
        annotations = [t for t in ax.texts if t.get_visible() and t.get_text().strip()]
        if len(annotations) > 200:
            problems.append("Panel %d: check dense annotations visually" % i)
        elif len(annotations) > 1:
            boxes = [t.get_window_extent(renderer).expanded(1.04, 1.10) for t in annotations]
            if any(a.overlaps(b) for j, a in enumerate(boxes) for b in boxes[j+1:]):
                problems.append("Panel %d: inspect spacing of annotations" % i)
    return list(dict.fromkeys(problems))


def export(fig, stem, *, placed_mm=None, caption_pt=8, formats=("pdf", "png"), dpi=300):
    """Keep canvas dimensions. Return paths and warnings. Use a fresh output stem."""
    stem = Path(stem)
    if isinstance(formats, str):
        formats = [formats]
    fmts = list(dict.fromkeys(formats))
    if not fmts or any(f not in {"pdf", "svg", "png", "tiff", "eps"} for f in fmts):
        raise ValueError("Choose from pdf, svg, png, tiff, eps")
    _positive(dpi, "dpi")
    paths = [stem.parent / (stem.name + "." + fmt) for fmt in fmts]
    for path in paths:
        if path.exists():
            raise FileExistsError("Choose a new stem to preserve " + str(path))
    issues = inspect_size(fig, placed_mm=placed_mm, caption_pt=caption_pt)
    stem.parent.mkdir(parents=True, exist_ok=True)
    with mpl.rc_context({"savefig.bbox": None}), warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        for path, fmt in zip(paths, fmts):
            with path.open("xb") as handle:
                fig.savefig(handle, format=fmt, dpi=dpi)
    issues.extend(str(w.message) for w in caught)
    return paths, list(dict.fromkeys(issues))


def demo(directory, chinese=False):
    """Synthetic comparison, including a reversal. The two series use the same conditions."""
    mpl.use("Agg")
    from matplotlib import pyplot as plt
    loads = [0, 25, 50, 75, 100]
    a = [0, 0.10, 0.19, 0.30, 0.43]
    b = [0, 0.07, 0.15, 0.26, 0.48]
    with paper_style():
        fig, grid = panel(85, 64)
        ax = grid[0, 0]
        ax.plot(loads, a, "o-", color=BLUE, label="方案 A" if chinese else "Design A")
        ax.plot(loads, b, "s--", color=INK, markerfacecolor="none", markersize=6, label="方案 B" if chinese else "Design B")
        ax.set(xlabel="载荷 (N)" if chinese else "Load (N)",
               ylabel="位移 (mm)" if chinese else "Displacement (mm)",
               title="示例数据" if chinese else "Illustrative data")
        ax.set_xticks(loads)
        ax.set_yticks([0, .1, .2, .3, .4, .5])
        ax.set_ylim(-.02, .52)
        ax.grid(axis="y", linestyle="--", color="#d8d8d8", linewidth=.5)
        ax.legend(loc="upper left")
        stem = "demo-zh" if chinese else "demo-en"
        paths, issues = export(fig, Path(directory) / stem, formats=("pdf", "svg", "png"))
        plt.close(fig)
    for path in paths:
        print(path)
    for issue in issues:
        print("REVIEW:", issue)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo-dir", type=Path, required=True)
    parser.add_argument("--zh", action="store_true", help="Use Chinese labels")
    args = parser.parse_args()
    demo(args.demo_dir, args.zh)
