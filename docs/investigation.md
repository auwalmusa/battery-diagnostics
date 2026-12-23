# Did Cell 1 really fall to 0.649 V?

[Overview](../README.md) · [PDF](cell-1.pdf) · [Data provenance](../examples/README.md)

**Decision.** Flag the apparent undervoltage for safety review. Establish whether the logged voltage reflects the cell terminals before attributing the event to cell degradation.

## The evidence

The [source study](https://doi.org/10.1016/j.xcrp.2024.102258) describes eight prismatic cells in series. Table 2 flags lower modelled resistance for Cell 1 in System 14. Figure S23 shows the voltage history. This case asks a separate question about the consistency of the voltage channels in that same system.

The interval runs from noon on 12 August to noon on 13 August 2018, inclusive. Timestamps retain the original clock. The code checks five-second spacing before selecting the first minimum of Cell 1. The four hours from 12:00 to just before 16:00 on the first day provide a descriptive comparison. They do not define an alarm threshold.

| Cell | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Voltage (V) | 0.649 | 3.342 | 3.338 | 3.337 | 3.335 | 3.334 | 3.334 | 3.335 |

At the first minimum, the sum of cells 2 to 8 is 23.355 V. Two calculations make the discrepancy visible.

- **Voltage difference.** The pack reading minus all eight readings gives 26.680 − 24.004 = **2.676 V**.
- **Conditional estimate.** The pack reading minus the seven peer readings gives 26.680 − 23.355 = **3.325 V** for Cell 1.

These calculations reuse the same measurements. Their agreement is algebraic. The second calculation cannot independently verify Cell 1. A common timestamp also cannot prove simultaneous sampling.

## Proposed laboratory checks

The field archive contains no independent terminal measurements for this comparison. These checks describe how a qualified test team could distinguish the hypotheses under an approved safety protocol.

| Possible cause | Evidence that would support it | Check and control |
| --- | --- | --- |
| Cell 1 sense lead, connector or acquisition channel error | Independent Cell 1 voltage stays near its peers while the logged value falls | Compare calibrated, synchronised terminal and logged voltages for Cell 1 and a control channel, Cell 2. Check the sensing path and channel map. |
| Pack channel error or timing mismatch | The independently measured pack voltage follows the cell sum, or the discrepancy changes with time alignment | Compare the pack channel with a calibrated reference at the same measurement points. Check logging delays, channel update rates and terminal definitions. |
| Real Cell 1 undervoltage | Independent terminal measurements confirm a low voltage | Escalate for cell-level safety assessment. Check whether a separate pack measurement issue also exists. Review current, temperature and balancing history. |

Before comparing channels, document calibration uncertainty, timestamp precision and expected voltage drops between measurement points. Treat differences within the combined uncertainty as inconclusive. If the event cannot be observed independently, keep its physical cause open.

## Why the tests matter

A fall in one channel with an unchanged pack reading creates a positive difference. If the cell and pack readings fall together by the same amount, that difference can remain zero. The [tests](../tests/test_voltage.py) include both situations. A consistent voltage sum alone cannot establish cell health.
