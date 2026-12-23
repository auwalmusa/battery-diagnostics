<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
    <img src="assets/header-light.svg" width="880" alt="Battery Diagnostics. Investigating cell and pack voltage discrepancies in lithium-ion batteries. Auwal Musa, PhD.">
  </picture>
</p>

[![Case study PDF](https://img.shields.io/badge/Case_study-PDF-b33f19.svg)](docs/cell-1.pdf) [![Python 3.12](https://img.shields.io/badge/Python-3.12-1663ac.svg)](#quick-start) [![Zenodo data](https://img.shields.io/badge/Zenodo-13715694-16766e.svg)](https://doi.org/10.5281/zenodo.13715694) [![Validation plan](https://img.shields.io/badge/Validation-test_plan-42546a.svg)](docs/investigation.md#proposed-laboratory-checks)

---

**Did Cell 1 really fall to 0.649 V?** In a returned lithium iron phosphate battery, seven cells stayed close to 3.34 V while one voltage reading fell sharply. At the first minimum, the pack read **26.680 V** and the eight cells added up to **24.004 V**. Where did the **2.676 V** difference come from?

<p align="center">
  <img src="assets/system14.png" width="800" alt="Top chart shows Cell 1 falling to 0.649 V as the other seven cells stay near 3.34 V. Below, the sum of eight cell readings separates from the pack reading by 2.676 V at the marked time.">
</p>

The two plots share a time axis. The upper plot identifies the unusual channel. The lower plot tests whether the pack reading supports that voltage drop. The disagreement makes an independent voltage check the first priority before assigning a physical cause.

[Read the three-page case study](docs/cell-1.pdf) · [Examine the hypotheses](docs/investigation.md) · [Inspect the reference result](examples/expected.json)

## Quick start

With Git and Python 3.12 installed, run these commands in PowerShell or a terminal. The calculation uses the Python standard library and the [included 24-hour extract](examples/README.md).

```shell
git clone https://github.com/auwalmusa/battery-diagnostics.git
cd battery-diagnostics
python -m diagnostics
```

The command writes a [summary](examples/expected.json) to `outputs/summary.json` and all 17,281 calculated rows to `outputs/trace.csv`. Voltages in these files use millivolts. The table below converts them to volts.

## Field result

System 14, 13 August 2018 at 03:01:15 in the source log. Pack current was 0.017 A, rounded to three decimal places.

| Quantity | Value | Basis |
| :-- | --: | :-- |
| Cell 1 | 0.649 V | Recorded channel |
| Median of cells 2 to 8 | 3.335 V | Seven peer readings |
| Pack | 26.680 V | Recorded pack channel |
| Sum of all cells | 24.004 V | Eight series readings |
| **Pack minus cell sum** | **+2.676 V** | Signed voltage difference |
| Implied Cell 1 | 3.325 V | Pack minus cells 2 to 8 |

The median absolute difference during the first four hours was **0.001 V**. The implied 3.325 V depends on the pack and seven peer channels being accurate, time-aligned and measured across compatible points. Only an independent measurement can resolve the conflict.

## Reproduce the figure and tests

The figure requires Matplotlib. The tests run without it.

```shell
python -m unittest discover -s tests -v
python -m pip install -r requirements-plot.txt
python -m diagnostics --plot
```

Open `outputs/system14.png` to see the figure. To repeat the analysis from the original System 14 CSV, follow the [source data instructions](examples/README.md#rebuild-from-zenodo).

## Scope

This is a retrospective investigation of one field event. The event time is selected from the lowest recorded Cell 1 value in the displayed day. The analysis does not estimate fault probabilities or establish a root cause. The [laboratory checks](docs/investigation.md#proposed-laboratory-checks) are proposed experiments.

## Citation and data credit

This case uses the public data behind [BattGP](https://github.com/JoachimSchaeffer/BattGP). The Python calculations and figures here examine voltage consistency. Schaeffer and colleagues analysed resistance using Gaussian processes.

- Schaeffer, J., Lenz, E., Gulla, D., Bazant, M. Z., Braatz, R. D. and Findeisen, R. (2024). [Lithium-ion battery field data, 28 LFP battery systems](https://doi.org/10.5281/zenodo.13715694). Zenodo. [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). [Extract and changes](examples/README.md).
- Schaeffer et al. (2024). [Gaussian process-based online health monitoring and fault analysis of lithium-ion battery systems from field data](https://doi.org/10.1016/j.xcrp.2024.102258). *Cell Reports Physical Science*, 5, 102258. See Table 2 and Figure S23.
