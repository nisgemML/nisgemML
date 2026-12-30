"""Draw the chart on the profile page from the daily returns of the pit-research study.

    ~/pit-research/.venv/bin/python assets/make_chart.py ~/pit-research/data/cache
"""
import sys
from pathlib import Path

import polars as pl

THEMES = {
    "light": {"ink": "#1f2328", "muted": "#59636e", "grid": "#d1d9e0", "naive": "#d9590f", "honest": "#1f6feb"},
    "dark": {"ink": "#f0f6fc", "muted": "#9198a1", "grid": "#3d444d", "naive": "#f0883e", "honest": "#58a6ff"},
}
W, H = 800, 430
LEFT, RIGHT, TOP, BOTTOM = 62, 172, 88, 40
LOW, HIGH = -60, 130


def weekly(cache: Path, version: str) -> tuple[list, list[float]]:
    """Cumulative return of the combined strategy in %, every fifth day and the last one."""
    newest = max((cache / f"run-{version}").glob("*/daily.parquet"), key=lambda p: p.stat().st_mtime)
    d = pl.read_parquet(newest).select("date", (100 * pl.col("composite").cum_sum()).alias("y"))
    d = pl.concat([d[::5], d[-1:]]).unique("date", keep="first").sort("date")
    return d["date"].to_list(), d["y"].to_list()


def draw(naive: tuple, honest: tuple, theme: str) -> str:
    c = THEMES[theme]
    first, last = naive[0][0], naive[0][-1]

    def x(day) -> float:
        return LEFT + (W - LEFT - RIGHT) * (day - first).days / (last - first).days

    def y(v: float) -> float:
        return TOP + (H - TOP - BOTTOM) * (HIGH - v) / (HIGH - LOW)

    def text(px: float, py: float, words: str, size: int, color: str, weight: int = 400, anchor: str = "start") -> str:
        return (f'<text x="{px:.0f}" y="{py:.0f}" font-size="{size}" font-weight="{weight}" fill="{color}" '
                f'text-anchor="{anchor}">{words}</text>')
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" font-family="-apple-system,'
           'BlinkMacSystemFont,Segoe UI,Noto Sans,Helvetica,Arial,sans-serif">',
           '<title>Cumulative return of one strategy on two versions of the same data</title>',
           text(0, 26, "Same strategy, same stocks. One version sees company filings too early.", 21, c["ink"], 600),
           text(0, 54, "Cumulative return after costs, 4,806 US companies, % of capital per side", 16, c["muted"])]
    for v in (-50, 0, 50, 100):
        out.append(f'<line x1="{LEFT}" x2="{W - RIGHT}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="{c["grid"]}" '
                   f'stroke-width="{1.5 if v == 0 else 1}"/>')
        out.append(text(LEFT - 10, y(v) + 5, f"{v}%".replace("-", "−"), 15, c["muted"], anchor="end"))
    for year in range(first.year + 2, last.year + 1, 4):
        out.append(text(x(first.replace(year=year, month=1, day=1)), H - 10, str(year), 15, c["muted"], anchor="middle"))
    for (days, values), color in ((honest, c["honest"]), (naive, c["naive"])):
        points = " ".join(f"{x(d):.1f},{y(v):.1f}" for d, v in zip(days, values, strict=True))
        out.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="2.5" '
                   'stroke-linejoin="round" stroke-linecap="round"/>')
    edge = W - RIGHT + 14
    for (_, values), color, big, small in ((naive, c["naive"], "+8.0% a year", "sees the future"),
                                           (honest, c["honest"], "0.0% a year", "honest data")):
        out.append(f'<circle cx="{W - RIGHT}" cy="{y(values[-1]):.1f}" r="4.5" fill="{color}"/>')
        out.append(text(edge, y(values[-1]) + 4, big, 21, c["ink"], 700))
        out.append(text(edge, y(values[-1]) + 26, small, 16, c["muted"]))
    return "\n".join([*out, "</svg>"]) + "\n"


def main() -> None:
    cache = Path(sys.argv[1]).expanduser()
    naive, honest = weekly(cache, "naive"), weekly(cache, "honest")
    print(f"naive ends at {naive[1][-1]:.1f}%, honest at {honest[1][-1]:.1f}%")
    for theme in THEMES:
        path = Path(__file__).parent / f"backtest-{theme}.svg"
        path.write_text(draw(naive, honest, theme))
        print(f"wrote {path.name}")


if __name__ == "__main__":
    main()
