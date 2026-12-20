"""Exercise the public plotting helper without a GUI or network access."""
import csv
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import matplotlib as mpl

mpl.use("Agg")
from matplotlib import pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/scientific-figure-making/scripts"))
import paper_plot as plot


class FigureTests(unittest.TestCase):
    def tearDown(self):
        plt.close("all")

    def test_demo_matches_csv(self):
        with (ROOT / "examples/load-displacement.csv").open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        with patch.object(plot, "export", return_value=([], [])) as render:
            plot.demo("unused")
        fig = render.call_args.args[0]
        ax = fig.axes[0]
        self.assertAlmostEqual(fig.get_figwidth() * 25.4, 85)
        self.assertAlmostEqual(fig.get_figheight() * 25.4, 64)
        self.assertEqual(len(ax.lines), 2)
        for line, key in zip(ax.lines, ["A_mm", "B_mm"]):
            self.assertEqual(list(line.get_xdata()), [float(r["load_N"]) for r in rows])
            self.assertEqual(list(line.get_ydata()), [float(r[key]) for r in rows])
        delta = [round(float(r["B_mm"]) - float(r["A_mm"]), 2) for r in rows]
        self.assertEqual(delta, [0, -0.03, -0.04, -0.04, 0.05])

    def test_scale_and_style(self):
        before = mpl.rcParams["font.size"]
        with plot.paper_style(caption_pt=9):
            fig, axes = plot.panel(170, 72)
            axes[0, 0].plot([0, 20, 55, 100], [0, .1, .2, .4])
            issues = plot.inspect_size(fig, placed_mm=85, caption_pt=9)
            self.assertTrue(any("4.50 pt" in issue for issue in issues), issues)
        self.assertEqual(mpl.rcParams["font.size"], before)

    def test_export_and_file_protection(self):
        with TemporaryDirectory() as folder, plot.paper_style():
            stem = Path(folder) / "test"
            fig, axes = plot.panel()
            axes[0, 0].plot([0, 1], [1, 2])
            paths, _ = plot.export(fig, stem, formats=("png", "svg", "pdf"))
            self.assertEqual({p.suffix for p in paths}, {".png", ".svg", ".pdf"})
            for path in paths:
                self.assertGreater(path.stat().st_size, 500)
            old = stem.with_suffix(".png").read_bytes()
            with self.assertRaises(FileExistsError):
                plot.export(fig, stem, formats=["tiff", "png"])
            self.assertFalse(stem.with_suffix(".tiff").exists())
            self.assertEqual(stem.with_suffix(".png").read_bytes(), old)
            with self.assertRaises(ValueError):
                plot.export(fig, stem, formats=["bmp"])
            with self.assertRaises(ValueError):
                plot.inspect_size(fig, placed_mm=0)
            with self.assertRaises(ValueError):
                plot.panel(width_mm=-85)

    def test_truncated_bars(self):
        for horizontal in (True, False):
            with self.subTest(horizontal=horizontal), plot.paper_style():
                fig, grid = plot.panel()
                ax = grid[0, 0]
                draw, limit = (ax.barh, ax.set_xlim) if horizontal else (ax.bar, ax.set_ylim)
                draw([0, 1], [.82, .87])
                self.assertFalse(any("zero-based" in v for v in plot.inspect_size(fig)))
                limit(.7, 1)
                self.assertTrue(any("zero-based" in v for v in plot.inspect_size(fig)))

    def test_overlap_and_clipping(self):
        with plot.paper_style():
            fig, grid = plot.panel()
            ax = grid[0, 0]
            ax.set_xticks([0, .015, 1], ["First label", "Second label", "Last"])
            ax.text(.5, .4, "A")
            ax.text(.501, .4, "B")
            fig.text(.99, .25, "Out of the figure")
            issues = plot.inspect_size(fig)
            for warning in ("spacing of annotations", "adjacent", "clipped text"):
                self.assertTrue(any(warning in v for v in issues), issues)


if __name__ == "__main__":
    unittest.main()
