"""Before/after comparison for the topology-optimised bracket.

Reads the baseline and optimised FEA/mass results, prints a Markdown table
of the changes, and writes a dependency-free SVG bar chart (results.svg).

    python analysis/results.py
"""
from pathlib import Path

# Results from the CAD mass properties and the FEA validation study.
# The comparison assumes both designs were evaluated under the same load case.
BASELINE = {"mass_g": 48.69, "max_stress_mpa": 149.7, "max_disp_mm": 0.0404}
OPTIMISED = {"mass_g": 23.77, "max_stress_mpa": 178.1, "max_disp_mm": 0.0088}
VOLUME_CHANGE_PCT = -57.0  # reported directly by the CAD tool

LABELS = {
    "mass_g": "Mass (g)",
    "max_stress_mpa": "Max stress (MPa)",
    "max_disp_mm": "Max displacement (mm)",
}


def pct(before: float, after: float) -> float:
    return (after - before) / before * 100.0


def specific_stiffness_gain() -> float:
    """Stiffness-per-unit-mass ratio, optimised vs baseline.

    Same load case, so stiffness is proportional to 1 / displacement.
    """
    stiffness_ratio = BASELINE["max_disp_mm"] / OPTIMISED["max_disp_mm"]
    mass_ratio = BASELINE["mass_g"] / OPTIMISED["mass_g"]
    return stiffness_ratio * mass_ratio


def markdown_table() -> str:
    rows = ["| Metric | Baseline | Optimised | Change |", "|---|---:|---:|---:|"]
    for key, label in LABELS.items():
        b, o = BASELINE[key], OPTIMISED[key]
        rows.append(f"| {label} | {b:g} | {o:g} | {pct(b, o):+.1f}% |")
    rows.append(f"| Volume | | | {VOLUME_CHANGE_PCT:+.0f}% |")
    rows.append(f"| Stiffness per unit mass | 1.0× | {specific_stiffness_gain():.1f}× | |")
    return "\n".join(rows)


def svg_chart(path: Path) -> None:
    """Grouped bars, each metric normalised to its baseline (= 100%)."""
    w, h, left, top, bar_h, gap = 640, 250, 220, 50, 22, 26
    scale = (w - left - 60) / 120.0  # 0..120 % axis
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" font-family="Helvetica, Arial, sans-serif" font-size="13">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        '<text x="20" y="28" font-size="15" font-weight="bold" fill="#1f2328">'
        "Optimised vs baseline (baseline = 100%)</text>",
    ]
    y = top
    for key, label in LABELS.items():
        rel = OPTIMISED[key] / BASELINE[key] * 100.0
        parts.append(f'<text x="20" y="{y + 15}" fill="#1f2328">{label}</text>')
        parts.append(f'<rect x="{left}" y="{y}" width="{100 * scale:.1f}" height="{bar_h / 2 - 1:.1f}" fill="#b6c2cf"/>')
        parts.append(f'<rect x="{left}" y="{y + bar_h / 2:.1f}" width="{rel * scale:.1f}" height="{bar_h / 2 - 1:.1f}" fill="#2f8f9d"/>')
        parts.append(f'<text x="{left + rel * scale + 6:.1f}" y="{y + bar_h - 2:.1f}" fill="#1f2328">{rel:.0f}%</text>')
        y += bar_h + gap
    ax = left + 100 * scale
    parts.append(f'<line x1="{ax:.1f}" y1="{top - 8}" x2="{ax:.1f}" y2="{y - gap + 6}" stroke="#57606a" stroke-dasharray="4 3"/>')
    ly = h - 22
    parts.append(f'<rect x="{left}" y="{ly - 10}" width="12" height="10" fill="#b6c2cf"/>')
    parts.append(f'<text x="{left + 18}" y="{ly}" fill="#1f2328">Baseline</text>')
    parts.append(f'<rect x="{left + 100}" y="{ly - 10}" width="12" height="10" fill="#2f8f9d"/>')
    parts.append(f'<text x="{left + 118}" y="{ly}" fill="#1f2328">Optimised</text>')
    parts.append("</svg>")
    path.write_text("\n".join(parts) + "\n", encoding="utf-8")


if __name__ == "__main__":
    print(markdown_table())
    out = Path(__file__).with_name("results.svg")
    svg_chart(out)
    print(f"\nChart written to {out}")
