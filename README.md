# Nishant Gemawat

**I build trading and research systems in C++ and Python, and check them against the real thing.**

12+ years in software, 8+ in financial services. Now at State Street Alpha Frontier, before that at Morgan Stanley (both via TCS). New York City area.

[**LinkedIn**](https://www.linkedin.com/in/nishant-gemawat-206969118) &nbsp;·&nbsp; [**nisgem.ml@gmail.com**](mailto:nisgem.ml@gmail.com)

<table>
<tr>
<td align="center" width="50%"><h3>99.76%</h3>of 213,331 real NASDAQ trades: <a href="https://github.com/nisgemML/tick-to-trade">my matching engine</a> picks the same order as the exchange</td>
<td align="center" width="50%"><h3>8.0% → 0.0% a year</h3>what a strategy seems to earn, and what is left once <a href="https://github.com/nisgemML/pit-research">my backtester</a> hides the future</td>
</tr>
<tr>
<td align="center"><h3>309 ns</h3>median from order in to fill report out of <a href="https://github.com/nisgemML/lob-engine">my order book</a>, on a laptop</td>
<td align="center"><h3>600,006 checks</h3>of <a href="https://github.com/nisgemML/fpga-itch-parser">my Verilog decoder</a> on real market data, with 0 failures</td>
</tr>
</table>

## A backtest that can't cheat

<a href="https://github.com/nisgemML/pit-research">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/backtest-dark.svg">
<img alt="Cumulative return from 2012 to 2026 of one strategy on two versions of the same data. The version that sees filings too early gains 8.0% a year. The honest one ends where it started." src="assets/backtest-light.svg" width="100%">
</picture>
</a>

[**pit-research**](https://github.com/nisgemML/pit-research) · Python, Polars, Numba, DuckDB

Companies publish their numbers weeks after a quarter ends, and sometimes correct them later. Many backtests ignore that. This platform keeps both dates of every number in 67 quarters of SEC filings, and refuses a signal that uses one too early. It caught all 310 leaks I planted. I [published my predictions](https://github.com/nisgemML/pit-research/blob/main/docs/study.md#results) before the first run, and one was wrong by half.

## A full NASDAQ day, replayed

<a href="https://github.com/nisgemML/tick-to-trade/blob/main/docs/mm-study.md">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/maker-dark.svg">
<img alt="Price move against a passive market maker within one second, for every dollar of spread it earned: MSFT $1.61, AAPL $1.42, TSLA $0.92." src="assets/maker-light.svg" width="100%">
</picture>
</a>

[**tick-to-trade**](https://github.com/nisgemML/tick-to-trade) · C++20, Linux

From network packets to order book to matching engine to trading decision, run on 423 million real messages. The engine picks the same resting order as NASDAQ in 99.76% of trades in AAPL, MSFT and TSLA, and all 503 differences have one known cause. The chart is from a [market-making study](https://github.com/nisgemML/tick-to-trade/blob/main/docs/mm-study.md) on the same day. In TSLA the spread did cover the first second, and the loss came later, from holding stock.

## The parts, built and tested on their own

| | What it is | Worth a look |
|---|---|---|
| [**lob-engine**](https://github.com/nisgemML/lob-engine) | Order book and matching engine, C++20 | A hidden hash bug that made one cancel take 3.5 ms. It now takes about 55 ns |
| [**mpsc-queue**](https://github.com/nisgemML/mpsc-queue) | Queue between threads, C++20 | Its memory ordering is verified with a model checker. Tested on x86 and ARM |
| [**fpga-itch-parser**](https://github.com/nisgemML/fpga-itch-parser) | Market data decoder in Verilog | Routed for a Lattice FPGA at 137–141 MHz. Not yet run on a board |
| [**udp-multicast-receiver**](https://github.com/nisgemML/udp-multicast-receiver) | Market data receiver, C++ | Recovers every message with 10% of packets lost |

## How I work

- **I check against an outside source.** One parser passed every test because the tests shared its mistake. It is now checked against bytes typed by hand from the NASDAQ specification.
- **I write predictions down first,** then publish how they did, including the wrong ones.
- **I say what isn't proven.** Every timing names the machine it ran on, and every project lists its limits.

<sub>M.S. Computer Science, Texas A&M University–Commerce · Post-Graduate Certificate in AI/ML, Purdue University</sub>
