# System 14 field data

[Back to Battery Diagnostics](../README.md)

The compressed CSV contains 17,281 records at five-second intervals. It retains both endpoints, from 2018-08-12 12:00:00 to 2018-08-13 12:00:00 as logged. The reference interval contains the first 2,880 records.

| Retained columns | Units |
| --- | --- |
| `Timestamp` | Original logged date and time |
| `U_Battery` | V |
| `I_Battery` | A, original sign |
| `U_Cell_1` through `U_Cell_8` | V |

## Rebuild from Zenodo

Download the [source dataset](https://doi.org/10.5281/zenodo.13715694) and extract `data_sys_14.csv` into the local `data` folder. Run from the project root.

```shell
python -m diagnostics.extract data/data_sys_14.csv
python -m diagnostics --input outputs/system14.csv.gz --out outputs/rebuilt
python -m diagnostics --input data/data_sys_14.csv --out outputs/full
```

Compare both summaries with [expected.json](expected.json). The two output directories should also contain identical trace files. The extractor retains the original field values, selects the stated columns and time window, writes UTF-8 with LF line endings, then compresses the result with gzip. It does not smooth, interpolate or replace readings.

| SHA-256 input | Digest |
| --- | --- |
| Original System 14 CSV used here | `901d8e31ccb0ddcd5d8f6f8aa1dd86a6db7cd70d9c0eba046aaa3c49b09f4d7d` |
| Included extract after decompression | `b7ffcc07832065d064ab9ba0ca34b39d8188cf5007a4ad0932677b0d4fe29364` |

## Attribution and terms

Joachim Schaeffer, Eric Lenz, Duncan Gulla, Martin Z. Bazant, Richard D. Braatz and Rolf Findeisen (2024). [Lithium-Ion Battery Field Data: 28 LFP battery systems with 8 cells in series, up to 5 years of operation](https://doi.org/10.5281/zenodo.13715694). Zenodo. The source dataset and its extract are licensed under [Creative Commons Attribution-NonCommercial 4.0 International](https://creativecommons.org/licenses/by-nc/4.0/).

The charts and summary are derived from this extract. The data concern systems returned to the manufacturer. This case cannot establish fleet-wide fault rates.
