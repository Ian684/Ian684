<p align="center">
  <img src="assets/banner.png" alt="Ian684 — RISC-V, FPGA / EDA, Security & Offline Dev Tools" width="100%">
</p>

**RISC-V AI SoCs · FPGA acceleration & zero-dependency EDA · offline-verifiable developer tools** · Taiwan

I build **RISC-V SoCs**, **FPGA acceleration & zero-dependency EDA toolchains**, **offline-verifiable developer/reliability tools**, **security & Edge AI systems**, and **competitive programming / online judge projects** — mostly in **Verilog, Python, and Rust**.

[Portfolio](https://ian684.github.io/) · [All repositories](https://github.com/Ian684?tab=repositories)

[Highlights](#highlights) · [What I work on](#what-i-work-on) · [How I build](#how-i-build) · [RISC-V SoC & ASIC](#risc-v-soc-and-asic) · [FPGA & EDA](#fpga-acceleration-and-eda-toolchain) · [Dev tools](#offline-dev-reliability-and-simulation-tools) · [Security](#security-telemetry-and-ctf) · [Edge AI](#edge-ai-and-online-judge-systems) · [Contact](#contact)

## Highlights

| Project | What it is | Signal |
| --- | --- | --- |
| **[fault-v](https://github.com/Ian684/fault-v)** | RV32I multi-cycle SoC with 12 custom quantized-NN instructions, DMA, a DOT4 accelerator and 36 KiB SRAM — RTL to pre-tapeout layout on open-source SKY130 | **21.2×** INT8 dot product · **5.20×** CNN speedup on PYNQ-Z2 · **744** SoC integration tests · **7,596** live inferences · **432,972** numerical checks · **195** stress rounds · DRC / LVS / STA / IR-EM clean |
| **[fault-v-ecosystem](https://github.com/Ian684/fault-v-ecosystem)** | Full software stack for the Fault-V RISC-V AI SoC — embedded OS, AI compiler, simulator, SDK, NN library, debugger, and IDE | Co-flagship with `fault-v` |
| **[fpga-flow](https://github.com/Ian684/fpga-flow)** | Orchestrates **31** independent, zero-dependency Python EDA tools — run one alone or compose any subset | Feasibility → DSE & quant → RTL → audit → verification → PPA → release |
| **[token-autopsy](https://github.com/Ian684/token-autopsy)** | Local Rust CLI & embedded Web Studio showing where AI coding agent tokens went | **9 crates** (~35K SLoC) · cross-checked vs. `ccusage` (47 Codex + 14 Claude days) · test-enforced zero-network / no prompts stored · EN / 繁中 · crates.io |

**Also featured:** [fpga-hil](https://github.com/Ian684/fpga-hil) · [AccelScope](https://github.com/Ian684/AccelScope) · [StallMap](https://github.com/Ian684/StallMap) · [vcd-diverge](https://github.com/Ian684/vcd-diverge) · [LogRation](https://github.com/Ian684/LogRation) · [AI-security-practicing](https://github.com/Ian684/AI-security-practicing)

<table>
  <tr>
    <td align="center" width="50%">
      <a href="https://github.com/Ian684/fault-v"><img src="https://raw.githubusercontent.com/Ian684/fault-v/main/docs/figures/demo-v1.0.gif" alt="Fault-V — live INT8 CNN inference on PYNQ-Z2" width="100%"></a>
      <br>
      <em><strong>fault-v</strong> — live INT8 CNN inference on PYNQ-Z2 at 50 MHz.</em>
    </td>
    <td align="center" width="50%">
      <a href="https://github.com/Ian684/token-autopsy"><img src="https://raw.githubusercontent.com/Ian684/token-autopsy/main/docs/images/demo.gif" alt="token-autopsy — local AI coding agent token analysis" width="100%"></a>
      <br>
      <em><strong>token-autopsy</strong> — local flame graphs &amp; waste findings, zero network.</em>
    </td>
  </tr>
</table>

## What I work on

- **Hardware & EDA** — Custom RISC-V AI SoCs (SKY130 pre-tapeout), PYNQ-Z2 FPGA accelerators, and 31 standalone zero-dependency EDA tools
- **Verifiable Developer & Ops Tools** — Local-first CLIs focused on counterexamples, crash replay, config drift, and CI/token diagnostics
- **Security & Edge AI** — Security telemetry policy optimization, AI security practice, CTF writeups, and Raspberry Pi computer vision
- **Algorithms & Judging Systems** — Online judge research, adaptive time limits, CPE/APCS tooling, and algorithm writeups

## How I build

- **Zero dependencies (Python EDA/CLI suite)** — Python standard library only; each tool is a standalone repo.
- **Offline-verifiable** — no API keys, deterministic `schema_version: "1.0"` JSON, committed examples.
- **Counterexample-first** — return the smallest failing case or trace, not just a score.
- **One command to check** — every claim ships with a way to reproduce it.

## RISC-V SoC and ASIC

- **[fault-v](https://github.com/Ian684/fault-v)** — RISC-V RV32I multi-cycle SoC extended with 12 custom quantized-NN instructions, DMA, DOT4 accelerator, and 36 KiB SRAM, taken from RTL to pre-tapeout layout on open-source **SKY130** (LibreLane / OpenSTA / KLayout). **21.2×** faster INT8 dot product vs. base RV32I; **5.20×** CNN inference speedup on PYNQ-Z2; DRC/LVS/STA/IR-EM clean.
- **[fault-v-ecosystem](https://github.com/Ian684/fault-v-ecosystem)** — Full software stack for the Fault-V RISC-V AI SoC (embedded OS, AI compiler, simulator, SDK, neural network library, debugger, IDE, and hardware research platform).
- **[verilog](https://github.com/Ian684/verilog)** — Standalone Verilog hardware modules and experiments.

## FPGA Acceleration and EDA Toolchain

<p>
  <a href="https://github.com/Ian684/fpga-flow/actions/workflows/ci.yml"><img src="https://github.com/Ian684/fpga-flow/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/Ian684/fpga-flow/blob/main/LICENSE"><img src="assets/badges/license-mit.svg" alt="License: MIT"></a>
  <a href="https://github.com/Ian684/fpga-flow"><img src="assets/badges/python-3.10.svg" alt="Python 3.10+"></a>
  <a href="https://github.com/Ian684/fpga-flow"><img src="assets/badges/zero-deps.svg" alt="Zero dependencies"></a>
</p>

Every tool is an **independent, zero-dependency Python repository** (MIT License, CI-tested, unified `schema_version: "1.0"` JSON output). [`fpga-flow`](https://github.com/Ian684/fpga-flow) is a thin interface so you can run one tool alone or compose any subset of the **31** tools.

```mermaid
flowchart TB
  subgraph R1["Front-End"]
    direction LR
    S0["S0: Feasibility<br/>accel-roofline"] --> S1["S1: DSE & Quant<br/>conv-tiler · bitwidth-opt<br/>bram-plan · dma-budget<br/>ddr-arbiter · fxp-forge"]
    S1 --> S2["S2: RTL & SoC<br/>systolic-gen · axi-wrap<br/>memmap-lint · csrforge<br/>rtl-link · clk-plan"]
    S2 --> S3["S3: Static Audit<br/>rst-audit · cdc-audit<br/>fsm-audit · sdc-lint<br/>pinconflict"]
  end
  subgraph R2["Back-End & Release"]
    direction LR
    S4["S4: Verification<br/>tb-forge · rv-pipe<br/>rtl-prove · wave-assert"] --> S5["S5: Impl & PPA<br/>tcl-gen · util-budget<br/>sta-digest · pipe-cut<br/>pwr-budget · synth-diff"]
    S5 --> S6["S6: Debug & Release<br/>ila-digest · fpga-bench<br/>bit-manifest"]
  end
  S3 --> S4
```

| Stage | Tools |
| --- | --- |
| **S0 · Feasibility** | [accel-roofline](https://github.com/Ian684/accel-roofline) |
| **S1 · DSE & Quant** | [conv-tiler](https://github.com/Ian684/conv-tiler) · [bitwidth-opt](https://github.com/Ian684/bitwidth-opt) · [bram-plan](https://github.com/Ian684/bram-plan) · [dma-budget](https://github.com/Ian684/dma-budget) · [ddr-arbiter](https://github.com/Ian684/ddr-arbiter) · [fxp-forge](https://github.com/Ian684/fxp-forge) |
| **S2 · RTL & SoC** | [systolic-gen](https://github.com/Ian684/systolic-gen) · [axi-wrap](https://github.com/Ian684/axi-wrap) · [memmap-lint](https://github.com/Ian684/memmap-lint) · [csrforge](https://github.com/Ian684/csrforge) · [rtl-link](https://github.com/Ian684/rtl-link) · [clk-plan](https://github.com/Ian684/clk-plan) |
| **S3 · Static Audit** | [rst-audit](https://github.com/Ian684/rst-audit) · [cdc-audit](https://github.com/Ian684/cdc-audit) · [fsm-audit](https://github.com/Ian684/fsm-audit) · [sdc-lint](https://github.com/Ian684/sdc-lint) · [pinconflict](https://github.com/Ian684/pinconflict) |
| **S4 · Verification** | [tb-forge](https://github.com/Ian684/tb-forge) · [rv-pipe](https://github.com/Ian684/rv-pipe) · [rtl-prove](https://github.com/Ian684/rtl-prove) · [wave-assert](https://github.com/Ian684/wave-assert) |
| **S5 · Impl & PPA** | [tcl-gen](https://github.com/Ian684/tcl-gen) · [util-budget](https://github.com/Ian684/util-budget) · [sta-digest](https://github.com/Ian684/sta-digest) · [pipe-cut](https://github.com/Ian684/pipe-cut) · [pwr-budget](https://github.com/Ian684/pwr-budget) · [synth-diff](https://github.com/Ian684/synth-diff) |
| **S6 · Debug & Release** | [ila-digest](https://github.com/Ian684/ila-digest) · [fpga-bench](https://github.com/Ian684/fpga-bench) · [bit-manifest](https://github.com/Ian684/bit-manifest) |

**Companion interactive / HIL / waveform tools:** [fpga-hil](https://github.com/Ian684/fpga-hil) (PYNQ-Z2 & PYNQ-ZU HIL runner, DMA fuzzer, `bisect` & SVG dashboard, Rust) · [AccelScope](https://github.com/Ian684/AccelScope) (C/C++ loop → RTL/PnR exploration) · [StallMap](https://github.com/Ian684/StallMap) (streaming FIFO sizing & backpressure sim) · [vcd-diverge](https://github.com/Ian684/vcd-diverge) (first-divergence VCD diff CLI)

**Quick try**

```sh
git clone https://github.com/Ian684/fpga-flow.git && cd fpga-flow
python -m fpga_flow setup --profile p0-core
python -m fpga_flow run --profile p0-core --target pynq-z2 --html report.html
```

## Offline Dev, Reliability and Simulation Tools

<p>
  <a href="https://github.com/Ian684/token-autopsy/actions/workflows/ci.yml"><img src="https://github.com/Ian684/token-autopsy/actions/workflows/ci.yml/badge.svg" alt="token-autopsy CI"></a>
  <a href="https://crates.io/crates/token-autopsy"><img src="https://img.shields.io/crates/v/token-autopsy.svg" alt="crates.io"></a>
</p>

```sh
cargo install token-autopsy
```

Local-first, reproducible CLIs built around minimal counterexamples, replay, and zero external dependencies:

| Project | Lang | Description |
| --- | --- | --- |
| [token-autopsy](https://github.com/Ian684/token-autopsy) | Rust | Analyze where AI coding agent tokens went: flame graphs, waste findings, progress — local, no API key. |
| [Confsequence](https://github.com/Ian684/Confsequence) | Rust | Trace config values to their sources, diff effective changes across Git revisions, and verify counterexamples offline. |
| [recovery-cartographer](https://github.com/Ian684/recovery-cartographer) | Python | Bounded workflow recovery auditor with shortest counterexamples, SQLite crash replay, and an interactive recovery atlas. |
| [patch-paradox](https://github.com/Ian684/patch-paradox) | Python | Auditor for order-sensitive JSON patches, minimal conflicts, and reproducible counterexamples. |
| [last-straw](https://github.com/Ian684/last-straw) | Python | Find minimal overload combinations, pivotal contributors, and low-cost ways to restore capacity. |
| [ci-failure-digest](https://github.com/Ian684/ci-failure-digest) | Python | Extract, deduplicate, and summarize CI/CD failure logs into Markdown and JSON reports. |
| [question-budget](https://github.com/Ian684/question-budget) | Python | Rank the next diagnostic question by information gain per unit cost. |
| [metric-trap](https://github.com/Ian684/metric-trap) | Python | Reproducible simulation lab for proxy incentives, metric gaming, and Goodhart-style tradeoffs. |
| [software-evolution-lab](https://github.com/Ian684/software-evolution-lab) | Python | Artificial-life lab for evolving executable scheduling policies, lineages, and adaptation. |

## Security, Telemetry and CTF

| Project | Lang | Description |
| --- | --- | --- |
| [LogRation](https://github.com/Ian684/LogRation) | Python | Offline security telemetry policy optimizer with verifiable replay, counterexamples, and an experimental FPGA accelerator. |
| [AI-security-practicing](https://github.com/Ian684/AI-security-practicing) | — | Exploration and practice in AI security. |
| [CTF_competition_writeups](https://github.com/Ian684/CTF_competition_writeups) | Python | Writeups and scripts from CTF security competitions. |
| [picoctf_writeup](https://github.com/Ian684/picoctf_writeup) | Python | Solutions and notes for picoCTF challenges. |

## Edge AI and Online Judge Systems

| Project | Lang | Description |
| --- | --- | --- |
| [hamster-monitor](https://github.com/Ian684/hamster-monitor) | HTML | Raspberry Pi 5 + YOLO11n AI hamster behavior monitoring system. |
| [adaptive-judge-time-limits](https://github.com/Ian684/adaptive-judge-time-limits) | Python | Empirical research and benchmarking for workload-aware adaptive time limits in multi-language online judges. |
| [pi_oj](https://github.com/Ian684/pi_oj) | JavaScript | Raspberry Pi online judge project. |
| [cpe-monitor](https://github.com/Ian684/cpe-monitor) | Python | Automated CPE exam history monitor. |

<details>
<summary><strong>Competitive Programming, Coursework &amp; Language Practice</strong> (click to expand)</summary>

- **Competitive Programming & Algorithms:** [algorithm](https://github.com/Ian684/algorithm) · [Programming-Competition](https://github.com/Ian684/Programming-Competition) · [apcs](https://github.com/Ian684/apcs) · [cpe_one_star](https://github.com/Ian684/cpe_one_star) · [cpe_two_stars](https://github.com/Ian684/cpe_two_stars) · [cpe_three_stars](https://github.com/Ian684/cpe_three_stars) · [cpe_four_stars](https://github.com/Ian684/cpe_four_stars)
- **Coursework & Personal Site:** [11501_CS203A](https://github.com/Ian684/11501_CS203A) (data structure assignments) · [Ian684.github.io](https://github.com/Ian684/Ian684.github.io)
- **Language Practice:** [rust_project](https://github.com/Ian684/rust_project) · [c_project](https://github.com/Ian684/c_project) · [python-others](https://github.com/Ian684/python-others) · [shell-script](https://github.com/Ian684/shell-script) · [sql](https://github.com/Ian684/sql) · [jshtmlcss](https://github.com/Ian684/jshtmlcss) · [php](https://github.com/Ian684/php)

</details>

## Contact

Based in **Taiwan** — open to collaboration and discussions around **RISC-V SoC, FPGA/EDA, Rust systems tooling, and AI security**.

- Portfolio: [ian684.github.io](https://ian684.github.io/)
- GitHub: [@Ian684](https://github.com/Ian684) (or open an issue in the relevant repo)
