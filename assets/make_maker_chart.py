"""Draw the market-making chart from the published output of the tick-to-trade study.

    python assets/make_maker_chart.py ~/tick-to-trade/docs/mm-study-output.txt
"""
import re
import sys
from pathlib import Path

from make_chart import THEMES

W, H = 800, 268
LEFT, RIGHT, TOP, ROW, BAR = 70, 200, 92, 50, 26
TOP_VALUE = 1.75


def read(path: Path) -> dict[str, float]:
    """For each stock: price move against the maker one second after a fill, per $1 of spread earned.
    From the rows without inventory skew at a 10 us reaction."""
    out, stock = {}, None
    for line in path.read_text().splitlines():
        if m := re.match(r"(\w+): [\d,]+ shares traded", line):
            stock = m[1]
        cells = line.split()
        if stock and stock not in out and len(cells) == 8 and cells[:2] == ["no", "10us"] and "+" in cells[7]:
            out[stock] = -float(cells[4]) / float(cells[7])
    return out


def draw(values: dict[str, float], theme: str) -> str:
    c = THEMES[theme]

    def x(v: float) -> float:
        return LEFT + (W - LEFT - RIGHT) * v / TOP_VALUE

    def text(px: float, py: float, words: str, size: int, color: str, weight: int = 400, anchor: str = "start") -> str:
        return (f'<text x="{px:.0f}" y="{py:.0f}" font-size="{size}" font-weight="{weight}" fill="{color}" '
                f'text-anchor="{anchor}">{words}</text>')
    bottom = TOP + ROW * len(values)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" font-family="-apple-system,'
           'BlinkMacSystemFont,Segoe UI,Noto Sans,Helvetica,Arial,sans-serif">',
           '<title>Price move against a passive market maker per dollar of spread earned</title>',
           text(0, 26, "For every $1.00 of spread a market maker earns, how much is lost again?", 21, c["ink"], 600),
           text(0, 54, "Price move against it within one second of each fill. One real NASDAQ day", 16, c["muted"])]
    for i, (stock, v) in enumerate(sorted(values.items(), key=lambda kv: -kv[1])):
        y = TOP + ROW * i
        color = c["naive"] if v > 1 else c["honest"]
        out.append(text(0, y + 20, stock, 17, c["ink"], 600))
        out.append(f'<path d="M{LEFT} {y}H{x(v) - 4:.1f}q4 0 4 4V{y + BAR - 4}q0 4 -4 4H{LEFT}z" fill="{color}"/>')
        out.append(text(W - RIGHT + 14, y + 20, f"${v:.2f}", 19, c["ink"], 700))
        out.append(text(W - RIGHT + 74, y + 20, "a loss" if v > 1 else "a small gain", 16, c["muted"]))
    out.append(f'<line x1="{x(1):.1f}" x2="{x(1):.1f}" y1="{TOP - 10}" y2="{bottom - 10}" stroke="{c["ink"]}" '
               'stroke-width="1.5" stroke-dasharray="4 4"/>')
    out.append(text(x(1), bottom + 10, "$1.00: break even", 15, c["muted"], anchor="middle"))
    return "\n".join([*out, "</svg>"]) + "\n"


if __name__ == "__main__":
    found = read(Path(sys.argv[1]).expanduser())
    print({k: round(v, 3) for k, v in found.items()})
    for name in THEMES:
        (Path(__file__).parent / f"maker-{name}.svg").write_text(draw(found, name))
