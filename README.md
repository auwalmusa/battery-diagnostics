<a href="docs/cell-1.pdf"><img src="assets/battery-diagnostics.png" width="100%" alt="Battery Diagnostics by Auwal Musa, PhD. Did Cell 1 really fall to 0.649 V? Open the five-page field investigation."></a>

*Cover illustration only. System 14 uses prismatic cells.*

[**Read the five-page report**](docs/cell-1.pdf) · [Test plan](docs/investigation.md) · [Run the analysis](#quick-start) · [Field data](examples/README.md)

## The voltages don’t add up

At 03:01:15 on 13 August 2018, the battery management system logged **0.649 V** for Cell 1. The other seven cells were close to **3.34 V**. If one cell had fallen that far, why was the pack still reading **26.680 V**?

I compared the pack voltage with the sum of all eight cell readings every five seconds. When Cell 1 first reached its minimum, the pack read 26.680 V and the cells added up to 24.004 V, a difference of **2.676 V**. During the first four hours, the median absolute difference was just **0.001 V**.

![System 14 over 24 hours. Cell 1 falls in two stages while its peers stay near 3.34 V. At the first minimum, the pack reads 26.680 V and the eight cells sum to 24.004 V.](assets/system14.png)

*System 14, an eight-cell lithium iron phosphate battery. Both plots use the same clock. The markers identify the first minimum for Cell 1. [Source and extract](examples/README.md).*

## What would settle it?

| Cell 1 at 03:01:15 | Voltage | How it was obtained |
| :-- | --: | :-- |
| Logged | **0.649 V** | Cell 1 channel |
| Implied by the pack | **3.325 V** | 26.680 V pack reading minus 23.355 V from cells 2 to 8 |
| Peer median | 3.335 V | Middle reading among cells 2 to 8 |

The implied voltage assumes accurate, synchronised readings at compatible measurement points. It cannot independently confirm the voltage at the cell terminals.

**My first step would be to flag the apparent undervoltage for safety review.** I would then compare the log against independent terminal readings under an approved laboratory protocol. If only the log reads low, I would check the sensing circuit and timing. If the terminal reading is also low, I would investigate genuine undervoltage and check the pack channel as well.

The [proposed laboratory checks](docs/investigation.md#proposed-laboratory-checks) have yet to be carried out. The physical cause remains open.

## Quick start

Run these commands in PowerShell or a terminal with Git and Python 3.12. The calculation uses the standard library and the included [24-hour extract](examples/system14.csv.gz).

```shell
git clone https://github.com/auwalmusa/battery-diagnostics.git
cd battery-diagnostics
python -m diagnostics
```

Compare `outputs/summary.json` with the [expected result](examples/expected.json). The full trace in `outputs/trace.csv` contains 17,281 records, including both endpoints. The output files express voltages in millivolts.

### Run the tests and reproduce the figure

```shell
python -m unittest discover -s tests -v
python -m pip install -r requirements-plot.txt
python -m diagnostics --plot
```

The [plotting code](diagnostics/plot.py) writes `outputs/system14.png` using Matplotlib and the bundled [DM Sans fonts](assets/fonts/OFL.txt). To repeat the calculation with the original CSV, follow the [Zenodo instructions](examples/README.md#rebuild-from-zenodo).

### Verification and releases

[GitHub Actions](https://github.com/auwalmusa/battery-diagnostics/actions/workflows/verify.yml) runs the [voltage tests](tests/test_voltage.py) and compares the regenerated summary with the published JSON. These checks verify the calculation. Independent measurements are still needed to establish the cause.

For reproducible comparisons, record the commit and the data source. Before tagging a release, check the tests, figure, five-page report and expected result against the same extract. Document any change in the time window, units or interpretation.

## Data and study

Auwal Musa, PhD · Battery Diagnostics · Field investigation 01

This investigation examines voltage consistency in one field record from the [BattGP](https://github.com/JoachimSchaeffer/BattGP) dataset. Schaeffer and colleagues studied resistance using Gaussian processes. The voltage checks and proposed validation plan here address a separate question.

- Schaeffer et al. (2024). [Lithium-ion battery field data, 28 LFP battery systems](https://doi.org/10.5281/zenodo.13715694). Zenodo. [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). [Attribution and changes](examples/README.md#attribution-and-terms).
- Schaeffer et al. (2024). [Gaussian process-based online health monitoring and fault analysis of lithium-ion battery systems from field data](https://doi.org/10.1016/j.xcrp.2024.102258). *Cell Reports Physical Science*, 5, 102258. See Table 2 and Figure S23.

## Licence

The Python code is available under the [MIT License](LICENSE). The field data extract remains under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/), as described in the [attribution and terms](examples/README.md#attribution-and-terms). The DM Sans fonts use the [SIL Open Font License](assets/fonts/OFL.txt).
