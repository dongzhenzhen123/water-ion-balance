# A freshwater ion balance, by hand

Use this worksheet when a lab report lists major dissolved ions from a single sampling event. The signed balance can reveal a transcription error, a concentration expressed on the wrong basis, or a sizeable unmeasured charge contribution.

## 1. Set up the sample

Match the sample ID, collection time, dissolved/total fraction and units across rows. Keep reporting-limit flags alongside the original observations. Convert concentrations to mg/L of the named ion before using the table. For example, nitrate reported as mg/L N needs a whole-ion factor of 62.004 / 14.007. If alkalinity as CaCO3 is used as an estimate for carbonate-system charge, record that assumption. Adding both that alkalinity and the bicarbonate derived from it double-counts the same charge.

## 2. Convert each measured ion to charge

Divide mg/L by the divisor below to obtain **meq/L**. The divisor is the ion's formula mass divided by its absolute valence. Divalent calcium therefore contributes twice as much charge per mole as sodium.

| Ion | Charge | Divisor (mg/meq) |
|---|---:|---:|
| Calcium (Ca) | +2 | 20.039 |
| Magnesium (Mg) | +2 | 12.1525 |
| Sodium (Na) | +1 | 22.990 |
| Potassium (K) | +1 | 39.098 |
| Chloride (Cl) | −1 | 35.45 |
| Sulfate (SO4) | −2 | 48.028 |
| Bicarbonate (HCO3) | −1 | 61.016 |
| Carbonate (CO3) | −2 | 30.004 |
| Nitrate (NO3) | −1 | 62.004 |

## 3. Add each sign separately

Use positive magnitudes in both sums. In a synthetic example, 40.078 mg/L of calcium contributes 2.000 meq/L. A bicarbonate result of 122.032 mg/L contributes 2.000 meq/L. The signed balance is **100 × (cations − anions) / (cations + anions)**, or 0% here. If the bicarbonate result had been entered as 61.016 mg/L, the result would be +33.33%. The positive sign identifies a cation excess among the reported ions.

## 4. Decide what can be interpreted

| Observation | Follow-up |
|---|---|
| A charge group has no measured value | Leave the percentage blank and request or locate the missing measurements |
| Both measured sums are zero | The denominator is zero, so the percentage is undefined |
| Some species are below reporting limits | Keep the qualifiers and assess plausible bounds before interpreting the residual |
| The sample has a substantial residual | Check concentrations, charge, reporting basis and omitted species against the original report |
| The residual is close to zero | Check completeness independently because opposing omissions may cancel |

The appropriate review criterion depends on the analytical method, ionic strength and sampling purpose. For batch use, the [sample CSV](samples.csv) and [Python implementation](ion_balance.py) reproduce the worked examples. Hydrochemical background is available in [USGS Water-Supply Paper 2254](https://pubs.usgs.gov/wsp/wsp2254/).

This original worksheet is offered under the repository's MIT license or, at your option, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Attribute the water-ion-balance contributors.
