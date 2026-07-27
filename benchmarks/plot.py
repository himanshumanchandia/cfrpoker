"""Produce a dependency-free SVG of convergence from benchmark JSON."""
import argparse
import html
import json
import math
from pathlib import Path


def chart(report):
    rows = report["rows"]
    if not rows or any(r["iterations"] <= 0 for r in rows):
        raise ValueError("invalid benchmark rows")
    x = [math.log10(r["iterations"]) for r in rows]
    y = [math.log10(max(r["exploitability"], 1e-12)) for r in rows]
    xmin, xmax = math.floor(min(x)), math.ceil(max(x))
    ymin, ymax = math.floor(min(y)), math.ceil(max(y))
    xmax = max(xmax, xmin+1)
    ymax = max(ymax, ymin+1)
    width, height, left, top = 820, 490, 105, 55
    right, bottom = 785, 400
    px = lambda v: left + (v-xmin)/(xmax-xmin)*(right-left)
    py = lambda v: bottom - (v-ymin)/(ymax-ymin)*(bottom-top)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="820" height="490" viewBox="0 0 820 490">',
             '<rect width="820" height="490" fill="white"/>',
             '<g font-family="Arial,sans-serif" font-size="13" fill="#1e293b">',
             f'<text x="410" y="28" text-anchor="middle" font-size="20" font-weight="bold">{html.escape(report["game"].title())} poker convergence</text>']
    for v in range(xmin, xmax+1):
        a=px(v)
        parts += [f'<path d="M{a} {top}V{bottom}" stroke="#e2e8f0"/>',
                  f'<text x="{a}" y="420" text-anchor="middle">10^{v}</text>']
    for v in range(ymin, ymax+1):
        b=py(v)
        parts += [f'<path d="M{left} {b}H{right}" stroke="#e2e8f0"/>',
                  f'<text x="{left-10}" y="{b+4}" text-anchor="end">10^{v}</text>']
    for algorithm, color, legend_x in (("cfr","#64748b",250),("cfr+","#087f8c",445)):
        data = sorted((r for r in rows if r["algorithm"] == algorithm),key=lambda r:r["iterations"])
        points = [(px(math.log10(r["iterations"])),py(math.log10(max(r["exploitability"],1e-12)))) for r in data]
        parts += [f'<polyline points="{" ".join(f"{a:.2f},{b:.2f}" for a,b in points)}" fill="none" stroke="{color}" stroke-width="3"/>']
        for a,b in points:
            parts.append(f'<circle cx="{a}" cy="{b}" r="4" fill="{color}"/>')
        parts.extend([f'<path d="M{legend_x} 465h28" stroke="{color}" stroke-width="3"/>',
                      f'<text x="{legend_x+35}" y="469">{algorithm.upper()}</text>'])
    parts += ['<text x="445" y="442" text-anchor="middle">Iterations (log scale)</text>',
              '<text x="25" y="230" text-anchor="middle" transform="rotate(-90 25 230)">Exploitability (virtual chips/hand)</text>',
              '</g></svg>']
    return "\n".join(parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(chart(json.loads(args.input.read_text())), encoding="utf-8")


if __name__ == "__main__":
    main()
