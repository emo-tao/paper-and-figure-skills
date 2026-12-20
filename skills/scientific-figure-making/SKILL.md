---
name: scientific-figure-making
description: >-
  Create, revise or audit publication-ready Matplotlib data figures for papers,
  technical reports and slides. 科研绘图、论文数据图、分组柱状图、折线图、散点图、热图、
  多子图排版、矢量导出与印刷尺寸检查。Use with measured or simulated data,
  plotting scripts, or an existing plot. Includes figures4papers style on request.
  Conceptual figure planning belongs to figure-designer. Excludes interactive
  dashboards, GIS, primary 3D rendering and faithful diagram reconstruction.
---

# Scientific figure making

## Match the task

- For review, identify a concrete reading or evidence problem, its location and the smallest fix. For new plots deliver the requested figure, reproducible plotting source and a caption when useful. Respect user choices and target publication rules. The linked lab and repository styles are starting points.
- Identify the single comparison or mechanism each panel supports. Check the input series, units, sample counts, reference case and conditions. Keep observed, simulated, fitted and illustrative values distinct. Ask only about unresolved choices that change the inference. With no data, offer a layout or clearly marked example if appropriate. Never infer exact measurements from an uncalibrated image.
- Retain outliers, missing observations and reversals. Show uncertainty only with a defined source, statistic and sample basis. Never infer significance from a visible gap. For paired comparisons use comparable ranges, units and ordering. Identify changes of scale.

## Design for the final page

- Choose bars for magnitude with a visible zero baseline, dots for small differences, lines for ordered observations, a scatterplot for paired values and a heatmap for a matrix. Use actual numeric x positions for uneven designs. Preserve missing intervals, avoid implying a measured crossing between samples. Mark interpolations and fitted lines.
- Start with the actual column width and caption size. Use readable sans-serif labels with CJK coverage as needed. Use simple, evenly spaced numeric tick values, rectangular bars, restrained gridlines, and markers, line styles or hatches in addition to color. Preserve the correct scale and precision for the measurement. Use a perceptually ordered map for magnitude or a diverging map around a meaningful reference. Avoid red/green-only distinctions.
- Let one row communicate one idea. Align data areas and subcaptions. Keep legends off the data. If a key plot shrinks too far, split secondary analysis or use the available full width. In an assembled paper, check the first mention and inspect labels, legends, units, contrast, clipping and overplotting at 100% in the final PDF.
- Read the figure and caption without the body. A reader should recover the question, conditions, comparison, uncertainty definition if applicable and bounded result. For the example generated with `--demo-dir`: “在 25、50 和 75 N 三个示例载荷下，B 的位移较小。100 N 时 B 为 0.48 mm，超过 A 的 0.43 mm。连线仅引导读图。” Do not generalize to untested loads.

## Local tools

- Prefer the project's plotting environment. Check that the chosen Python environment has Matplotlib and fonts for the requested language. [scripts/paper_plot.py](scripts/paper_plot.py) provides optional `paper_style`, `panel`, `inspect_size` and `export` for Matplotlib 3.6+. See [runnable examples](references/tutorials.md). Copy the helper beside a delivered script that imports it or make the script self-contained.
- Prefer vector PDF for linework and text, optional editable SVG and PNG previews. Use raster for photos or very dense layers where appropriate. Keep axes and labels vector. Check the actual output at its placed width. State which artifacts were inspected and any remaining checks. Avoid claiming layout verification from source alone.
- On request for the original figures4papers style see [design notes](references/design-theory.md), [layout patterns](references/common-patterns.md), [illustrative API](references/api.md) and [upstream examples](references/demos.md). Those example canvas sizes, colors and functions are specific to the upstream demos. Keep valid scales, visible labels and user-specified formats.

Additional guidance from the Zhuang Liu Lab [Figure & Table Guide](https://github.com/zlab-princeton-internal/figure-guide/blob/main/README_CN.md) and [Writing Guide](https://github.com/zlab-princeton-internal/writing-guide/blob/main/README_CN.md).

## Sources and license

Adapted by emo-tao from [Figures for Papers](https://github.com/ChenLiu-1996/figures4papers/tree/daa2833f03878454cb9b6ad3f9ecb68acad36ade/scientific-figure-making) by Chen Liu. The source material is licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).

The two guides by Zhuang Liu are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [sources and changes](https://github.com/emo-tao/paper-and-figure-skills/blob/main/NOTICE.md).
