"""Build the README figures from the data files.

Run from the repo root after every merge:

    python3 figures/make_figures.py

Writes figures/state_map.svg and figures/dead_rate.svg.
The per-state table and pages come from tools/make_pages.py.
Standard library only.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "figures"

INK = "#191919"
INK_2 = "#666666"
GRID = "#e7e7e7"
SURFACE = "#ffffff"
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

# Ordinal blue ramp, validated with the dataviz validator (--ordinal, light): steps 250, 400, 550, 700.
BINS = [
    (1, 9, "#84b9f3", INK),
    (10, 19, "#338ced", SURFACE),
    (20, 29, "#1b64be", SURFACE),
    (30, 10_000, "#0e3d7e", SURFACE),
]
BAR = "#1b64be"
FULL_COUNT = {"CA", "NJ", "CO", "IN"}

NAMES = {
    "AK": "Alaska", "AL": "Alabama", "AR": "Arkansas", "AZ": "Arizona", "CA": "California",
    "CO": "Colorado", "CT": "Connecticut", "DC": "District of Columbia", "DE": "Delaware",
    "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "IA": "Iowa", "ID": "Idaho",
    "IL": "Illinois", "IN": "Indiana", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana",
    "MA": "Massachusetts", "MD": "Maryland", "ME": "Maine", "MI": "Michigan", "MN": "Minnesota",
    "MO": "Missouri", "MS": "Mississippi", "MT": "Montana", "NC": "North Carolina",
    "ND": "North Dakota", "NE": "Nebraska", "NH": "New Hampshire", "NJ": "New Jersey",
    "NM": "New Mexico", "NV": "Nevada", "NY": "New York", "OH": "Ohio", "OK": "Oklahoma",
    "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina",
    "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VA": "Virginia",
    "VT": "Vermont", "WA": "Washington", "WI": "Wisconsin", "WV": "West Virginia", "WY": "Wyoming",
}

# Tile grid: (column, row).
TILES = {
    "AK": (0, 0), "ME": (10, 0),
    "VT": (9, 1), "NH": (10, 1),
    "WA": (0, 2), "ID": (1, 2), "MT": (2, 2), "ND": (3, 2), "MN": (4, 2), "IL": (5, 2),
    "WI": (6, 2), "MI": (7, 2), "NY": (8, 2), "RI": (9, 2), "MA": (10, 2),
    "OR": (0, 3), "NV": (1, 3), "WY": (2, 3), "SD": (3, 3), "IA": (4, 3), "IN": (5, 3),
    "OH": (6, 3), "PA": (7, 3), "NJ": (8, 3), "CT": (9, 3),
    "CA": (0, 4), "UT": (1, 4), "CO": (2, 4), "NE": (3, 4), "MO": (4, 4), "KY": (5, 4),
    "WV": (6, 4), "VA": (7, 4), "MD": (8, 4), "DE": (9, 4),
    "AZ": (1, 5), "NM": (2, 5), "KS": (3, 5), "AR": (4, 5), "TN": (5, 5), "NC": (6, 5),
    "SC": (7, 5), "DC": (8, 5),
    "OK": (3, 6), "LA": (4, 6), "MS": (5, 6), "AL": (6, 6), "GA": (7, 6),
    "HI": (0, 7), "TX": (3, 7), "FL": (8, 7),
}


def bin_for(n):
    for lo, hi, fill, ink in BINS:
        if lo <= n <= hi:
            return fill, ink
    raise ValueError(n)


def state_map(per):
    cell, gap = 56, 4
    left, top = 24, 64
    width = left * 2 + 11 * (cell + gap) - gap
    grid_h = 8 * (cell + gap) - gap
    legend_y = top + grid_h + 28
    height = legend_y + 60
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" font-family="{FONT}">',
        "<title>Confirmed dead cross-references per state</title>",
        f'<rect width="{width}" height="{height}" rx="8" fill="{SURFACE}"/>',
        f'<text x="{left}" y="30" font-size="17" font-weight="600" fill="{INK}">'
        "Every state has at least one confirmed example</text>",
        f'<text x="{left}" y="50" font-size="13" fill="{INK_2}">'
        "Confirmed examples per state. A darker tile means we checked more, not that the law is worse."
        "</text>",
    ]
    for st, (c, r) in TILES.items():
        n = per.get(st, 0)
        x = left + c * (cell + gap)
        y = top + r * (cell + gap)
        if n == 0:
            out.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="4" '
                       f'fill="{SURFACE}" stroke="{GRID}" stroke-width="1.5"/>')
            ink = INK_2
        else:
            fill, ink = bin_for(n)
            out.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="4" fill="{fill}">'
                       f"<title>{NAMES[st]}: {n}</title></rect>")
        mark = " *" if st in FULL_COUNT else ""
        out.append(f'<text x="{x + cell / 2}" y="{y + 24}" font-size="14" font-weight="600" '
                   f'text-anchor="middle" fill="{ink}">{st}{mark}</text>')
        out.append(f'<text x="{x + cell / 2}" y="{y + 43}" font-size="13" '
                   f'text-anchor="middle" fill="{ink}">{n}</text>')
    x = left
    out.append(f'<text x="{x}" y="{legend_y + 15}" font-size="13" fill="{INK_2}">Examples</text>')
    x += 72
    for lo, hi, fill, _ in BINS:
        label = f"{lo}+" if hi >= 10_000 else f"{lo}-{hi}"
        out.append(f'<rect x="{x}" y="{legend_y + 2}" width="18" height="18" rx="3" fill="{fill}"/>')
        out.append(f'<text x="{x + 24}" y="{legend_y + 15}" font-size="13" fill="{INK}">{label}</text>')
        x += 82
    out.append(f'<text x="{left}" y="{legend_y + 44}" font-size="13" fill="{INK_2}">'
               "* We also counted every reference in this state's code (see the chart above).</text>")
    out.append("</svg>")
    return "\n".join(out)


def dead_rate(rows):
    label_w, bar_max, right = 150, 420, 150
    left, top, row_h, bar_h = 24, 76, 40, 22
    width = left + label_w + bar_max + right
    height = top + row_h * len(rows) + 30
    top_rate = max(r[1] / r[2] * 10_000 for r in rows)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" font-family="{FONT}">',
        "<title>Dead references per 10,000 references, where every reference was counted</title>",
        f'<rect width="{width}" height="{height}" rx="8" fill="{SURFACE}"/>',
        f'<text x="{left}" y="30" font-size="17" font-weight="600" fill="{INK}">'
        "Dead references per 10,000 references</text>",
        f'<text x="{left}" y="50" font-size="13" fill="{INK_2}">'
        "Only codes where we counted every reference. Federal regulations are left out "
        "because their figure is an estimate.</text>",
    ]
    x0 = left + label_w
    out.append(f'<line x1="{x0}" y1="{top - 8}" x2="{x0}" y2="{top + row_h * len(rows) - 8}" '
               f'stroke="{INK_2}" stroke-width="1"/>')
    for i, (name, dead, refs) in enumerate(rows):
        rate = dead / refs * 10_000
        w = max(2, rate / top_rate * bar_max)
        y = top + i * row_h
        out.append(f'<text x="{x0 - 10}" y="{y + 16}" font-size="14" text-anchor="end" '
                   f'fill="{INK}">{name}</text>')
        # Bar anchored to the baseline, rounded only at the data end.
        r = 4
        out.append(
            f'<path d="M{x0},{y} H{x0 + w - r} Q{x0 + w},{y} {x0 + w},{y + r} '
            f'V{y + bar_h - r} Q{x0 + w},{y + bar_h} {x0 + w - r},{y + bar_h} H{x0} Z" fill="{BAR}">'
            f"<title>{name}: {dead:,} of {refs:,}</title></path>"
        )
        out.append(f'<text x="{x0 + w + 8}" y="{y + 16}" font-size="14" font-weight="600" '
                   f'fill="{INK}">{rate:.0f}</text>')
        out.append(f'<text x="{x0 + w + 16 + 9 * len(f"{rate:.0f}")}" y="{y + 16}" font-size="12" fill="{INK_2}">'
                   f"({dead:,} of {refs:,})</text>")
    out.append("</svg>")
    return "\n".join(out)


def state_table(per):
    lines = ["| State | Confirmed examples |", "| --- | ---: |"]
    for st in sorted(NAMES, key=lambda s: NAMES[s]):
        lines.append(f"| {NAMES[st]} | {per.get(st, 0)} |")
    return "\n".join(lines) + "\n"


def main():
    summary = json.loads((DATA / "summary.json").read_text())
    per_state = {k: v for k, v in summary["per_jurisdiction"].items() if k in NAMES}
    missing = [s for s in NAMES if s not in per_state]
    if missing:
        raise SystemExit(f"no rows for {missing}")

    can = json.loads((DATA / "census_CA_NJ_summary.json").read_text())
    inco = json.loads((DATA / "census_IN_CO_summary.json").read_text())
    usc = {"dead": summary["by_family"]["usc"], "refs": 80_914}  # refs: US Code references measured, see WRITEUP
    rows = [
        ("New Jersey", can["NJ"]["repealed"] + can["NJ"]["absent"], can["NJ"]["refs"]),
        ("California", can["CA"]["repealed"] + can["CA"]["absent"], can["CA"]["refs"]),
        ("US Code", usc["dead"], usc["refs"]),
        ("Colorado", inco["CO"]["dead_total"], inco["CO"]["refs"]),
        ("Indiana", inco["IN"]["dead_total"], inco["IN"]["refs"]),
    ]
    rows.sort(key=lambda r: -r[1] / r[2])

    (OUT / "state_map.svg").write_text(state_map(per_state))
    (OUT / "dead_rate.svg").write_text(dead_rate(rows))
    print("state rows", sum(per_state.values()), "states", len(per_state))
    for r in rows:
        print(r, round(r[1] / r[2] * 10_000, 1))


if __name__ == "__main__":
    main()
