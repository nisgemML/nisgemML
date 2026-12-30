### Nishant Gemawat

Senior software engineer with 14+ years of experience, the recent ones in financial services. I'm currently at State Street Alpha Frontier (via TCS). Before that I spent four years at Morgan Stanley (via TCS). I work in C++, C# and Python on Linux and Windows.

Five of the pinned repositories form one trading pipeline, from bytes on the wire to a decision. The sixth, pit-research, is the research side in Python:

```
 UDP multicast ──► ITCH decode ──► order book ──► matching ──► decision
 (gap recovery)    (C++ / FPGA)    (deep books)  (one thread)
```

| Repository | What it is | What it has been checked against |
|---|---|---|
| [**tick-to-trade**](https://github.com/nisgemML/tick-to-trade) | End-to-end C++ pipeline: MoldUDP64 feed → ITCH 5.0 → matching engine → strategy | **A full NASDAQ main-venue day** (2020-01-30, 423M messages): the engine trades the same resting order as NASDAQ on **99.76% of 213,331 executions** in AAPL, MSFT and TSLA, and all 503 differences have one identified cause. The rebuilt books equal an independent reference at all 12 checkpoints. A [market-making study](https://github.com/nisgemML/tick-to-trade/blob/main/docs/mm-study.md) on the same day, with predictions committed first, shows a passive maker losing its spread to adverse selection on AAPL and MSFT |
| [**lob-engine**](https://github.com/nisgemML/lob-engine) | Limit order book and matching engine: struct-of-arrays levels, AVX2 search, no allocation on the matching path | Fill-by-fill equality with a reference model on 5 × 1M random events under ASan/UBSan/TSan. Found and fixed an order-index collapse: cancel went from **3.5 ms to ~55 ns**, flat to 60,000 live orders. A new best price went from **2,968 ns to 30 ns** at 4,000 levels |
| [**fpga-itch-parser**](https://github.com/nisgemML/fpga-itch-parser) | Synthesizable Verilog ITCH 5.0 decoder | **600,006 checks on real NASDAQ messages** against a third-party parser, 0 failures. 8/8 injected RTL bugs caught. Places and routes on a Lattice ECP5 at 137–141 MHz after two timing fixes (open-source flow, no board) |
| [**mpsc-queue**](https://github.com/nisgemML/mpsc-queue) | Vyukov MPSC queue with a written memory-model proof | **Model-checked with GenMC** for up to 3 producers and 6 pushes; weakening any required ordering makes it fail. CI on x86-64 **and AArch64**. The seq_cst cost is measured, not assumed (8.8 → 20.6 ns per push). States plainly that the queue is *not* lock-free or linearizable |
| [**udp-multicast-receiver**](https://github.com/nisgemML/udp-multicast-receiver) | MoldUDP64 receiver: gap detection, UDP re-request recovery, A/B line arbitration | ITCH layout pinned by test vectors typed from the spec. Recovers every message over real UDP on loopback with 10% loss. Detects the kernel silently clamping its receive buffer |
| [**pit-research**](https://github.com/nisgemML/pit-research) | Point-in-time equity research platform in Python: SEC filings with both of their dates, a guard that refuses future data, backtester, risk model, task graph | **4,806 US companies, 2012 to 2026.** A strategy that earns 0.0% a year on honest data shows **+8.0%** when it sees filings too early (95% interval 6.5 to 9.6), with predictions committed first. 310 planted leaks caught, no false alarms on 192 honest features |

#### How I work

Every repository documents the bugs I found in my own work, how each was caught, and the test that now pins it. A few that shaped how I test:

- **A test can agree with itself.** An ITCH parser passed every test because its fixtures shared its wrong byte layout. Golden vectors typed by hand from the NASDAQ spec now catch it, and they fail 11 checks against the old parser.
- **Realistic data can miss the worst case.** A hash bug that made cancels over 60,000× slower survived every correctness test, including a replay of a real exchange day, because none of them built a deep book with consecutive order IDs. The fix is pinned by a structural test (longest probe cluster), not a timing threshold.
- **Statistics need the same scrutiny as code.** In an earlier [signal study](https://github.com/nisgemML/quant-signal-research), bootstrap intervals at a Bonferroni level, built from 300 resamples, were measurably too narrow. Fixing them reclassified one borderline result from "detectable" to "not". I published that change rather than keep the stronger-looking claim.
- **Say what isn't proven.** Benchmarks are labelled with the machine they ran on (laptop under WSL2, or a one-vCPU container), and each repo says what is *not* claimed: no FPGA board run, no co-location latency, no claim of a profitable strategy.
- **A prediction can be right for the wrong reason.** The market-making study predicted TSLA would be the worst stock because its spread would not cover its price moves. Per share, it was the worst. But over one second the spread did cover them, and the loss came from inventory. The pit-research study predicted that averaging seven factors would water down the effect of seeing the future. It made the effect twice as large as predicted.

#### Background

M.S. in Computer Science, Texas A&M University–Commerce · Post-Graduate Certificate in AI/ML, Purdue University. Earlier work spans payments (Worldpay), where I built a C++ serial-comms subsystem called from .NET that removed ~300 ms garbage-collection latency spikes from card-terminal processing.

#### Contact

[LinkedIn](https://www.linkedin.com/in/nishant-gemawat-206969118) · nisgem.ml@gmail.com
