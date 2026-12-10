# Water ion balance

Batch-check the charge sums of measured major ions in freshwater samples. Give the command a UTF-8 CSV with one row per sample and ion. It writes a CSV summary you can join to your sample table. Requires Python 3.8+ with the standard library.

```sh
python ion_balance.py samples.csv
python -m unittest -v test_balance
```

| Example | Cations (meq/L) | Anions (meq/L) | Signed balance |
|---|---:|---:|---:|
| 22.990 mg/L Na, 35.45 mg/L Cl | 1 | 1 | 0% |
| 40.078 mg/L Ca, 122.032 mg/L HCO3 | 2 | 2 | 0% |
| 45.980 mg/L Na, 35.45 mg/L Cl | 2 | 1 | +33.3333% |

### Input and calculation

The [field worksheet](FIELD_GUIDE.md) includes a charge conversion table, a calculation by hand and a troubleshooting checklist.

The header is `sample,ion,mg_l`. Supported ion labels are `Ca Mg Na K Cl SO4 HCO3 CO3 NO3`. Supply the concentration as mg/L of the whole ion for the same sample. The script multiplies mg/L by the absolute charge and divides by the ion's formula mass in g/mol to obtain meq/L. The formula masses and charges are listed in `IONS`. For each sample, the signed percentage is 100 × (cation sum − anion sum) / (cation sum + anion sum).

Missing species are unmeasured. A missing charge group or a zero total leaves the percentage blank. An explicit measured zero is accepted. Review censored values, nitrogen-basis reports and alkalinity before import. Counting both alkalinity and its bicarbonate contribution would overstate the anion sum. Duplicates or invalid values fail the input with a line number before any output is written. A close balance alone cannot establish completeness or suitability for drinking.

For the hydrochemical interpretation see [USGS Water-Supply Paper 2254](https://pubs.usgs.gov/wsp/wsp2254/). To check a single sample interactively, use the [cation–anion balance calculator](https://waterhabitsguide.com/resources/practical-guides/water-analysis-cation-anion-balance-calculator.html). The [ion equivalents calculator](https://waterhabitsguide.com/resources/practical-guides/ion-equivalents-calculator-for-a-water-analysis.html) shows the concentration conversion. Code and synthetic examples are MIT licensed.

This is the initial public release. To report a calculation issue, open a GitHub issue with a synthetic row, the expected result and the reporting basis. Corrections to constants or examples are welcome as pull requests with a source and an updated test. Contributors receive credit in Git history. To reuse the parser, pass an open text stream to `ion_balance.summarize(stream)`, which yields rows in the order shown by `ion_balance.OUTPUT`.
