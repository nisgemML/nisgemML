<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/masthead-dark.svg"><img alt="Nishant Gemawat. Trading systems and research, checked against the real market." src="assets/masthead-light.svg" width="100%"></picture></p>

<p align="center">12+ years in software, 8+ in financial services<br>State Street Alpha Frontier and Morgan Stanley (both via TCS)<br>
<a href="https://www.linkedin.com/in/nishant-gemawat-206969118"><b>LinkedIn</b></a> &nbsp;|&nbsp; <a href="mailto:nisgem.ml@gmail.com"><b>nisgem.ml@gmail.com</b></a></p>

<h2><a href="https://github.com/nisgemML/tick-to-trade"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/head-lead-dark.svg"><img alt="An engine that agrees with NASDAQ 99.76% of the time" src="assets/head-lead-light.svg" width="100%"></picture></a></h2>

**[tick-to-trade](https://github.com/nisgemML/tick-to-trade)** is a C++20 trading pipeline for Linux: network packets, order book, matching engine and trading decision. I replayed a full NASDAQ day through it. In AAPL, MSFT and TSLA, its engine picked the same resting order as the exchange in all but 503 trades.

<a href="https://github.com/nisgemML/tick-to-trade"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/facts-lead-dark.svg"><img alt="423 million real messages replayed, 213,331 trades checked, 503 differences, 1 cause behind all of them." src="assets/facts-lead-light.svg" width="100%"></picture></a>

<table>
<tr>
<td width="50%" valign="top">

<h3><a href="https://github.com/nisgemML/pit-research"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/head-backtest-dark.svg"><img alt="Same strategy, same stocks. One could see the future." src="assets/head-backtest-light.svg" width="100%"></picture></a></h3>

<a href="https://github.com/nisgemML/pit-research"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/chart-backtest-dark.svg"><img alt="Total return from 2012 to 2026 of one strategy on two versions of the same data. The version that sees filings too early gains 8.0% a year. The honest one ends where it started." src="assets/chart-backtest-light.svg" width="100%"></picture></a>

**[pit-research](https://github.com/nisgemML/pit-research)** keeps both dates of every number in 67 quarters of SEC filings, so a backtest can't use one too early. It caught all 310 leaks I planted. I [published my predictions](https://github.com/nisgemML/pit-research/blob/main/docs/study.md#results) first, and one was wrong by half. Python.

</td>
<td width="50%" valign="top">

<h3><a href="https://github.com/nisgemML/tick-to-trade/blob/main/docs/mm-study.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/head-maker-dark.svg"><img alt="Market making looks easy. Then the price moves." src="assets/head-maker-light.svg" width="100%"></picture></a></h3>

<a href="https://github.com/nisgemML/tick-to-trade/blob/main/docs/mm-study.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/chart-maker-dark.svg"><img alt="Price move against a passive market maker within one second, for every dollar of spread it earned: MSFT $1.61, AAPL $1.42, TSLA $0.92." src="assets/chart-maker-light.svg" width="100%"></picture></a>

The first second after each trade, from my [market-making study](https://github.com/nisgemML/tick-to-trade/blob/main/docs/mm-study.md) of the same NASDAQ day. In AAPL and MSFT the price moved against the market maker by more than the spread it earned. TSLA lost money later, from holding stock.

</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top">

<h3><a href="https://github.com/nisgemML/lob-engine"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/head-lob-dark.svg"><img alt="My benchmark said 50 ns. The market said 2,000." src="assets/head-lob-light.svg" width="100%"></picture></a></h3>

On a real AAPL book, the engine read about 5,000 price levels to learn that one was missing. Since the fix, at 100x market speed, its slowest 1% takes 14 µs, not 2.1 ms. Measured on a laptop.

**[lob-engine](https://github.com/nisgemML/lob-engine)** · Order book, C++20

</td>
<td width="50%" valign="top">

<h3><a href="https://github.com/nisgemML/fpga-itch-parser"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/head-fpga-dark.svg"><img alt="600,006 checks, no failures" src="assets/head-fpga-light.svg" width="100%"></picture></a></h3>

A market data decoder in Verilog, checked on real NASDAQ data and routed for a Lattice FPGA at 137–141 MHz. Not yet run on a board.

**[fpga-itch-parser](https://github.com/nisgemML/fpga-itch-parser)** · Verilog

</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top">

<h3><a href="https://github.com/nisgemML/mpsc-queue"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/head-queue-dark.svg"><img alt="A queue tested by a model checker" src="assets/head-queue-light.svg" width="100%"></picture></a></h3>

A queue between threads, with its memory ordering verified by a model checker. Tested on x86 and ARM.

**[mpsc-queue](https://github.com/nisgemML/mpsc-queue)** · C++20

</td>
<td width="50%" valign="top">

<h3><a href="https://github.com/nisgemML/udp-multicast-receiver"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/head-udp-dark.svg"><img alt="Drop 10% of packets, lose nothing" src="assets/head-udp-light.svg" width="100%"></picture></a></h3>

A market data receiver that recovers every message with 10% of packets lost.

**[udp-multicast-receiver](https://github.com/nisgemML/udp-multicast-receiver)** · C++

</td>
</tr>
</table>

<h2><picture><source media="(prefers-color-scheme: dark)" srcset="assets/head-work-dark.svg"><img alt="How I work" src="assets/head-work-light.svg" width="100%"></picture></h2>

- **I check against an outside source.** One parser passed every test because the tests shared its mistake. It is now checked against bytes typed by hand from the NASDAQ specification.
- **I write predictions down first,** then publish how they did, including the wrong ones.
- **I say what isn't proven.** Every timing names the machine it ran on, and every project lists its limits.

M.S. Computer Science, Texas A&M University–Commerce · Post-Graduate Certificate in AI/ML, Purdue University
