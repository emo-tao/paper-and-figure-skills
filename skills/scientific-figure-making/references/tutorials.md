# Runnable paper figures

Use an existing project script if available. For new Matplotlib figures, [paper_plot.py](../scripts/paper_plot.py) is a small helper for print dimensions, font fallbacks, advisory checks and exports. It requires Matplotlib 3.6+ and its dependencies. The [upstream signatures](api.md) describe a different, optional interface.

From the skill directory, the following renders synthetic data at 85 × 64 mm. Choose an unused output directory. Use a system font with Chinese glyphs or omit `--zh` for English. Results are PDF, SVG and a 300 dpi PNG. Retain the “illustrative” label on demos.

```sh
python scripts/paper_plot.py --demo-dir example-output --zh
```

## How to use the helper

Put a copy of `paper_plot.py` next to the plotting source in the working project. Run the following setup with the selected example. The data below exist only to test the layout. Replace them with traceable inputs before producing real results.

```python
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from paper_plot import BLUE, INK, ORANGE, panel, paper_style, export
```

`panel(width_mm, height_mm, rows=1, cols=1)` returns a figure and a 2-D grid. `export` keeps the canvas width. Use a fresh basename without a file extension. Select formats as needed. `placed_mm` describes the width **after insertion**, not the output size. For a 170 mm PDF inserted at 85 mm, 8 pt labels become 4 pt. Pass the intended caption size to both style and export. The default 8 pt and 85 mm are examples. The optional warning at 85% of caption height is a heuristic. Check the rendered manuscript visually.

### Paired bars

Equal groups for the same conditions. Keep the zero baseline. For narrow differences compare labeled points or plot a clearly defined difference from a reference. For negative values include the negative range as well.

```python
with paper_style(8):
    fig, grid = panel(85, 61)
    ax = grid[0, 0]
    x = np.arange(3)
    for offset, values, name, color, hatch in [
        (-.19, [20, 33, 46], "A", BLUE, ""),
        ( .19, [18, 30, 49], "B", ORANGE, "//"),
    ]:
        assert len(values) == len(x)
        ax.bar(x + offset, values, width=.36, color=color, hatch=hatch,
               linewidth=.55, edgecolor="black", label=name)
    ax.set_xticks(x, ["Low", "Medium", "High"])
    ax.set(ylim=(0, 60), ylabel="Force (N)", title="Illustrative loads")
    ax.legend(ncol=2, loc="upper left")
    paths, issues = export(fig, "figures/demo-bars")
    print(paths, issues)
    plt.close(fig)
```

### Two panels with a shared scale

Keep the same marker, color and series order. Use the actual coordinates. Here the third observation in one series is unavailable. Leave the gap visible. Only add an uncertainty band with defensible lower and upper bounds. Describe its definition and sampling in the caption.

```python
with paper_style(8):
    fig, grid = panel(166, 63, cols=2, sharey=True)
    t = [0, 1, 3, 4, 7]
    for ax, condition, y in zip(grid[0], ["I", "II"],
                                 [[0, 1, 2, 4, 6], [0, 1, np.nan, 3, 4]]):
        ax.plot(t, [0, 2, 3, 3, 5], "o-", color=BLUE, label="A")
        ax.plot(t, y, "s--", color=INK, markerfacecolor="none", markersize=6, label="B")
        ax.set(title="Example " + condition, xlabel="Time (s)", ylim=(-.4, 7))
        ax.set_xticks(t)
        ax.grid(axis="y", color="#ddd", linestyle="--", linewidth=.5)
    grid[0, 0].set_ylabel("Travel (mm)")
    grid[0, 0].legend(loc="upper left")
    paths, issues = export(fig, "figures/demo-panels", placed_mm=166)
    print(paths, issues)
    plt.close(fig)
```

### Signed heatmap

Match units, color limits and midpoint across comparable panels. A signed residual uses a diverging scale with zero centered. Use a sequential map such as `viridis` for unsigned magnitude. Mark missing data separately and never label an arbitrary symmetric matrix as measured correlations.

```python
with paper_style(8):
    fig, grid = panel(85, 64)
    ax = grid[0, 0]
    z = np.array([[-1, .3, .8], [.7, .1, -.3], [0, -.6, .9]])
    heat = ax.imshow(z, vmin=-1, vmax=1, cmap="PuOr", interpolation="nearest")
    ax.set_xticks(range(3), ["A", "B", "C"])
    ax.set_yticks(range(3), ["25", "50", "75"])
    ax.set(xlabel="Specimen", ylabel="Load (N)", title="Illustrative residuals")
    fig.colorbar(heat, ax=ax, label="Measured − fitted (mm)", ticks=[-1, -.5, 0, .5, 1])
    paths, issues = export(fig, "figures/demo-heatmap")
    print(paths, issues)
    plt.close(fig)
```

## Before delivery

1. Trace plotted series to the inputs and confirm units, signs and uncertainty. Verify no ticks, data or annotations are hidden and that the legend works in grayscale.
2. `inspect_size` checks for drawing warnings, potentially clipped text, small effective type, zero-based bars cut off by linear limits and possible collisions between adjacent major tick labels or text annotations on a supported canvas. It cannot establish scientific correctness, detect all collisions or inspect the final manuscript. Resolve warnings and review the exported PDF at final placement. SVG viewers need compatible fonts.
3. For larger layouts see [layout patterns](common-patterns.md). For a requested repository look consult [demos](demos.md) and [design notes](design-theory.md).
