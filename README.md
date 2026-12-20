<p align="center">
  <img src="assets/banner.png" alt="Ian684 — RISC-V, FPGA Acceleration & Zero-Dependency EDA" width="100%">
</p>

I build **hardware-accelerated systems**, **RISC-V SoCs**, and **zero-dependency, offline-verifiable EDA & developer tools** in Verilog, Python, and Rust.

---

### Flagship Hardware Project

- **[fault-v](https://github.com/Ian684/fault-v)** — RISC-V RV32I multi-cycle SoC extended with 12 custom quantized-NN instructions, DMA, DOT4 accelerator, and 36 KiB SRAM, taken from RTL to pre-tapeout layout on open-source **SKY130** (LibreLane / OpenSTA / KLayout). **21.2×** faster INT8 dot product vs. base RV32I; **5.20×** CNN inference speedup on PYNQ-Z2; DRC/LVS/STA/IR-EM clean.

---

### FPGA Acceleration & EDA Ecosystem (`31` Standalone Tools via [`fpga-flow`](https://github.com/Ian684/fpga-flow))

Every tool is an **independent, zero-dependency Python repository** (MIT License, CI-tested, unified `schema_version: "1.0"` JSON output). [`fpga-flow`](https://github.com/Ian684/fpga-flow) acts as a thin, flexible interface so you can run a single tool or compose any subset.

```mermaid
flowchart LR
  S0["S0: Feasibility<br/>accel-roofline"] --> S1["S1: DSE & Quant<br/>conv-tiler · bitwidth-opt<br/>bram-plan · dma-budget<br/>ddr-arbiter · fxp-forge"]
  S1 --> S2["S2: RTL & SoC<br/>systolic-gen · axi-wrap<br/>memmap-lint · csrforge<br/>rtl-link · clk-plan"]
  S2 --> S3["S3: Static Audit<br/>rst-audit · cdc-audit<br/>fsm-audit · sdc-lint<br/>pinconflict"]
  S3 --> S4["S4: Verification<br/>tb-forge · rv-pipe<br/>rtl-prove · wave-assert"]
  S4 --> S5["S5: Impl & PPA<br/>tcl-gen · util-budget<br/>sta-digest · pipe-cut<br/>pwr-budget · synth-diff"]
  S5 --> S6["S6: Debug & Release<br/>ila-digest · fpga-bench<br/>bit-manifest"]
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

> **Quick try:**
> ```sh
> git clone https://github.com/Ian684/fpga-flow.git && cd fpga-flow
> python -m fpga_flow setup --profile p0-core
> python -m fpga_flow run --profile p0-core --target pynq-z2 --html report.html
> ```

Also check out interactive/companion hardware tools: [AccelScope](https://github.com/Ian684/AccelScope) · [StallMap](https://github.com/Ian684/StallMap) · [vcd-diverge](https://github.com/Ian684/vcd-diverge)

---

### Other Featured Projects

| Project | Lang | Description |
| --- | --- | --- |
| [token-autopsy](https://github.com/Ian684/token-autopsy) | Rust | Local analysis of AI coding agent token usage: flame graphs, waste findings, no API key required. |
| [Confsequence](https://github.com/Ian684/Confsequence) | Rust | Trace configuration values to their sources, diff effective changes across Git revisions, and verify counterexamples offline. |
| [LogRation](https://github.com/Ian684/LogRation) | Python | Offline security telemetry policy optimizer with verifiable replay, counterexamples, and an experimental FPGA accelerator. |
| [hamster-monitor](https://github.com/Ian684/hamster-monitor) | HTML | Raspberry Pi 5 + YOLO11n AI hamster behavior monitoring system. |
| [AI-security-practicing](https://github.com/Ian684/AI-security-practicing) | — | Exploration and practice in AI security. |
