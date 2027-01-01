"""Draw the masthead, headlines and charts of the profile page in a newspaper style.

    python assets/make_front_page.py ~/tick-to-trade/docs/mm-study-output.txt

GitHub does not let a README choose its fonts, so the display type is drawn as pictures and
turned into outlines. Needs rsvg-convert and the Noto Serif CJK fonts. The backtest line is
read from backtest-light.svg, which make_chart.py draws from the study's daily returns.
"""
import re
import subprocess
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
SERIF, SANS = "Noto Serif CJK JP", "Inter"
THEMES = {
    "light": {"ink": "#111111", "muted": "#59636e", "rule": "#111111", "grid": "#d1d9e0", "bad": "#b3261e", "good": "#1955a5"},
    "dark": {"ink": "#f0f6fc", "muted": "#9198a1", "rule": "#9198a1", "grid": "#3d444d", "bad": "#ff7b72", "good": "#79b8ff"},
}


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


def text(x, y, words, size, color, weight=400, anchor="start", font=SERIF, spacing=0, style="normal"):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{color}" '
            f'text-anchor="{anchor}" letter-spacing="{spacing}" font-style="{style}">{escape(words)}</text>')


def rule(y, w, color, thick=1, x=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{thick}" fill="{color}"/>'


def masthead(c):
    w, h = 800, 178
    return w, h, [rule(0, w, c["rule"], 1),
                  text(0, 23, "NEW YORK CITY AREA", 13, c["muted"], 600, font=SANS, spacing=1.2),
                  text(w, 23, "C++  ·  PYTHON", 13, c["muted"], 600, "end", SANS, 1.2),
                  text(w / 2, 100, "Nishant Gemawat", 78, c["ink"], 900, "middle", spacing=-1.5),
                  text(w / 2, 145, "Trading systems and research, checked against the real market", 21, c["ink"], 400, "middle"),
                  rule(168, w, c["rule"], 4), rule(175, w, c["rule"], 1)]


def headline(lines, size, w, c, anchor="start"):
    step = size * 1.16
    x = w / 2 if anchor == "middle" else 0
    return w, round(step * len(lines) + size * 0.22), [
        text(x, round(size * 0.98 + i * step, 1), line, size, c["ink"], 900, anchor, spacing=-size * 0.012)
        for i, line in enumerate(lines)]


def backtest(c):
    """The two lines of backtest-light.svg, moved to a new frame."""
    source = (HERE / "backtest-light.svg").read_text()
    lines = [[tuple(map(float, p.split(","))) for p in m.split()] for m in re.findall(r'points="([^"]+)"', source)]
    honest, naive = lines
    w, h, left, right, top, bottom = 380, 246, 48, 104, 34, 28
    x0, x1 = honest[0][0], honest[-1][0]
    old = {int(v.replace("−", "-")): float(y) - 5 for y, v in re.findall(r'y="(\d+)"[^>]*text-anchor="end">([−\d]+)%', source)}

    def x(px):
        return left + (w - left - right) * (px - x0) / (x1 - x0)

    def value(py):
        return (old[0] - py) / (old[0] - old[100]) * 100

    def y(v):
        return top + (h - top - bottom) * (130 - v) / 185
    out = [text(0, 18, "Total return of one rule, 2012 to 2026", 16, c["ink"], 600, font=SANS)]
    for v in (-50, 0, 50, 100):
        out.append(rule(round(y(v), 1), w - left - right, c["ink"] if v == 0 else c["grid"], 1.4 if v == 0 else 1, left))
        out.append(text(left - 6, round(y(v) + 5, 1), f"{v}%".replace("-", "−"), 14, c["muted"], 400, "end", SANS))
    for px, year in re.findall(r'x="(\d+)" y="420"[^>]*>(\d{4})<', source):
        out.append(text(round(x(float(px)), 1), h - 6, year, 14, c["muted"], 400, "middle", SANS))
    for points, color in ((honest, c["good"]), (naive, c["bad"])):
        path = " ".join(f"{x(a):.1f},{y(value(b)):.1f}" for a, b in points)
        out.append(f'<polyline points="{path}" fill="none" stroke="{color}" stroke-width="1.8" stroke-linejoin="round"/>')
    for points, color, big, small in ((naive, c["bad"], "+8.0% a yr", "sees the future"),
                                      (honest, c["good"], "0.0% a yr", "honest data")):
        at = y(value(points[-1][1]))
        out.append(f'<circle cx="{w - right}" cy="{at:.1f}" r="4" fill="{color}"/>')
        out.append(text(w - right + 8, round(at + 5, 1), big, 18, color, 900))
        out.append(text(w - right + 8, round(at + 23, 1), small, 13, c["muted"], 400, font=SANS))
    return w, h, out


def maker(c, values):
    w, h, left, scale = 380, 246, 62, 236 / 1.75
    out = [text(0, 18, "Lost to price moves, per $1 of spread earned", 16, c["ink"], 600, font=SANS)]
    for i, (stock, v) in enumerate(sorted(values.items(), key=lambda kv: -kv[1])):
        top = 52 + 52 * i
        color = c["bad"] if v > 1 else c["good"]
        out += [text(0, top + 23, stock, 17, c["ink"], 700, font=SANS),
                f'<rect x="{left}" y="{top}" width="{v * scale:.1f}" height="32" fill="{color}"/>',
                text(w, top + 24, f"${v:.2f}", 22, color, 900, "end")]
    x = left + scale
    out += [f'<line x1="{x:.1f}" x2="{x:.1f}" y1="44" y2="204" stroke="{c["ink"]}" stroke-width="1.5" stroke-dasharray="4 4"/>',
            text(round(x, 1), 230, "$1.00: break even", 16, c["muted"], 400, "middle", SANS)]
    return w, h, out


def facts(c):
    w, h = 800, 92
    out = [rule(0, w, c["ink"], 2), rule(90, w, c["ink"], 1)]
    for i, (big, small) in enumerate((("423 million", "real messages replayed"), ("213,331", "trades checked"),
                                      ("503", "differences"), ("1", "cause behind all of them"))):
        x = (0, 232, 420, 580)[i]
        out += [text(x, 44, big, 36, c["good"], 900, spacing=-0.5), text(x, 72, small, 17, c["ink"], 400, font=SANS)]
    return w, h, out


def main() -> None:
    values = read(Path(sys.argv[1]).expanduser())
    for theme, c in THEMES.items():
        pages = {
            "masthead": masthead(c),
            "chart-backtest": backtest(c),
            "chart-maker": maker(c, values),
            "facts-lead": facts(c),
            "head-work": headline(["How I Work"], 32, 800, c),
            "head-lead": headline(["An Engine That Agrees With", "NASDAQ 99.76% of the Time"], 50, 800, c),
            "head-backtest": headline(["Same Strategy, Same", "Stocks. One Could", "See the Future."], 32, 380, c),
            "head-maker": headline(["Market Making Looks", "Easy. Then the", "Price Moves."], 32, 380, c),
            "head-lob": headline(["My Benchmark Said 50 ns.", "The Market Said 2,000."], 28, 380, c),
            "head-queue": headline(["A Queue Tested by", "a Model Checker"], 28, 380, c),
            "head-fpga": headline(["600,006 Checks,", "No Failures"], 28, 380, c),
            "head-udp": headline(["Drop 10% of Packets,", "Lose Nothing"], 28, 380, c),
        }
        for name, (w, h, body) in pages.items():
            svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{"".join(body)}</svg>'
            done = subprocess.run(["rsvg-convert", "-f", "svg", "--dpi-x", "72", "--dpi-y", "72"], input=svg.encode(),
                                  capture_output=True, check=True).stdout.decode()
            done = re.sub(r'width="[\d.]+(pt|px)?" height="[\d.]+(pt|px)?" viewBox="[^"]+"', f'viewBox="0 0 {w} {h}"', done, count=1)
            (HERE / f"{name}-{theme}.svg").write_text(done)


if __name__ == "__main__":
    main()
