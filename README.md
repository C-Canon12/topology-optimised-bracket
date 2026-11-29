# Topology-Optimised Lightweight Bracket

Simulation-driven redesign of a structural bracket: topology optimisation to remove material, then FEA to confirm the new geometry still carries the load. The goal was lower mass and material use while keeping the load paths and a geometry that can be manufactured, specifically by additive manufacturing.

![Baseline vs topology-optimised bracket](images/geometry-comparison.jpg)

*Left: baseline bracket, 48.69 g. Right: topology-optimised bracket, 23.77 g. Material is concentrated into a truss along the main load paths and removed from low-stress zones.*

## Results

![Optimised vs baseline](analysis/results.svg)

| Metric | Baseline | Optimised | Change |
|---|---:|---:|---:|
| Mass (g) | 48.69 | 23.77 | −51.2% |
| Volume | | | −57% |
| Max stress (MPa) | 149.7 | 178.1 | +19.0% (within limits) |
| Max displacement (mm) | 0.0404 | 0.0088 | −78.2% |
| Stiffness per unit mass | 1.0× | 9.4× | |

Stiffness per unit mass assumes both designs were checked under the same load case, so stiffness ∝ 1 / displacement.

## FEA validation

![FEA comparison: stress distribution and displacement, baseline vs optimised](images/fea-comparison.jpg)

*Stress distribution and displacement plots for both designs, with the summary results table.*

## Workflow

1. **Baseline:** model the original bracket in CAD and run FEA to get reference mass, peak stress and displacement.
2. **Optimise:** define the design space, preserved regions, loads and constraints, then run a topology study with a mass-reduction target.
3. **Reinterpret:** rebuild the optimiser's output as clean, smooth CAD geometry that can actually be manufactured, here as an AM-ready part.
4. **Validate:** re-run FEA on the rebuilt part and compare against the baseline.

## Engineering notes

- **Peak stress went up, deflection went down.** Topology optimisation moves material onto the main load paths. Material is used harder, which raises peak stress, but it sits where it does the most for stiffness, so deflection drops. The trade only works while peak stress stays below the allowable, which it does here.
- **Why AM:** optimised geometry has organic, variable-section members that are expensive or impossible to machine. Additive manufacturing turns that into a cost advantage instead of a problem.
- **What to check next for production:** fatigue at the new stress concentrations, build orientation and support strategy, and a physical load test against the FEA prediction.

## Repository contents

| Path | What it is |
|---|---|
| `analysis/results.py` | Recomputes the comparison table and regenerates `results.svg` (Python 3, no dependencies) |
| `analysis/results.svg` | Before/after chart used above |
| `images/geometry-comparison.jpg` | Baseline vs optimised geometry (CAD) |
| `images/fea-comparison.jpg` | FEA stress and displacement comparison |

```bash
python analysis/results.py
```

**Tools:** SOLIDWORKS (CAD), FEA, topology optimisation · **Skills:** design for additive manufacturing, simulation-driven design, design validation
