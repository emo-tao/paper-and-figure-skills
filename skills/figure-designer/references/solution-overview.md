# Solution Overview (Methodology) figure design

## Table of contents

1. Why the Overview matters
2. Paradigm A: Pipeline
3. Paradigm B: System Architecture
4. Paradigm C: Multi-layer
5. Design principles
6. Tool recommendations

## 1. Why the Overview matters

Place the overview near the first explanation of the method. Start with
the smallest diagram that shows the key relation, input and output. Put
implementation details, full pipelines and parameters in later figures or
the appendix when they distract from this relation.

For a feedback system, retain the return path and label the signal. A
simplification that omits the sensor-to-controller path can change the
mechanism. When two versions differ by one operation, align their common
paths and show the change in the same position.

## 2. Paradigm A: Pipeline

The most common paradigm. A left-to-right (or top-to-bottom)
sequence of named stages from input to output.

### Layout

- Choose a wide canvas for a short horizontal flow, or stack the stages
  if that keeps labels legible in the available column.
- Include submodules only when needed to explain the key mechanism.
- Label arrows when the transferred quantity or direction is ambiguous.
- Inputs enter at one end and outputs leave at the other.

### When to use

- The method is a multi-stage data transformation.
- Each stage is independent of the others and can be understood
  separately.
- Text-to-SQL methods, data cleaning pipelines, agent workflows.

### Canonical example

For a search algorithm, show the search space, selection rule and
selected result. Keep the full optimisation schedule in the methods.

## 3. Paradigm B: System Architecture

Use this for interacting components. A boundary can separate internal
components from external inputs. Use distinguishable arrows to show
data and control flows.

### Layout

- Group interacting components by responsibility. Show external actors
  only if needed to explain interactions.
- Label feedback, measurement or actuation links. Use a concise legend
  for distinct line styles. Keep the same encoding in paired diagrams.
- Make interactions legible without relying on colour alone.

### When to use

- The paper presents a system with multiple interacting agents,
  modules, or services.
- Components run concurrently rather than sequentially.
- Feedback loops matter (the output of one component feeds back to
  another).

### Canonical example

In a feedback-controlled test rig, label the actuator input, specimen
response and sensor return signal. Use a branch label to distinguish
the measurement sent to the recorder.

## 4. Paradigm C: Multi-layer

Used when the method has hierarchical structure or multiple phases
that differ fundamentally (offline versus online, training versus
inference, macro versus micro).

### Layout

- Divide the canvas into the phases that matter for this argument.
- Each layer represents one phase or abstraction level.
- Arrows between layers show how outputs of one layer feed into
  another.
- Layers are labelled (for example, "Offline" and "Online", or
  "Training" and "Inference").

### When to use

- The method separates preprocessing from runtime execution.
- Different components run at different frequencies.
- The method has a training phase and an inference phase with
  different behaviours.

### Canonical example

A calibration workflow can put offline parameter estimation above
online measurement. Label the arrow with the transferred parameters.

## 5. Design principles

- Keep shared names and symbols consistent with the manuscript. Label a
  quantity on the relevant link or boundary when that is clearer than a box.
- Route arrows directly. Use thin, high-contrast strokes and compact gaps
  so the reading order survives reduction. Distinguish signal flow from a
  callout or leader line. Remove redundant separators, badges and shadows.
- Use position, grouping and restrained colour for hierarchy. Keep related
  panels visually aligned. Label endpoints and explain any branch conditions.
- For a mechanical setup, show the few physical features that determine
  the boundary conditions, loads and observed response. A section view or
  annotated specimen photo may communicate this more directly than a pipeline.

## 6. Tool recommendations

Use editable vectors in draw.io, PowerPoint, SVG or TikZ as appropriate.
For uncertain layouts, compare a few small sketches with identical content
before detailing one. Check signal direction, alignment and type after
export. Keep the editable source with the submitted format.
