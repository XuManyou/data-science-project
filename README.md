# US Tariff Exposure and Import Value by Product Sector in 2026

CISC7204 (Class D), University of Macau. Team semester project by Xu Manyou and He Zhuoyan. The Jan–Aug 2026 descriptive analysis is completed for the supplied snapshot. This portfolio presents the shared research with team attribution.

## Research question
Which US two-digit Harmonized System (HS) chapters combine large imports for consumption with high calculated duties per dollar of imports during January–August 2026?

## Data sources and permissions
- [US Census Bureau, USA Trade Online](https://usatradeonline.census.gov/), export accessed 25 October 2026 at 2:54 AM. World Total, all districts, country subcodes and rate provisions; 98 chapters, eight monthly observations and one cumulative observation per chapter. The included CSV is aggregate government trade statistics; the [Census USA Trade Online FAQ](https://www.census.gov/foreign-trade/statistics/dataproducts/uto-help/faq.html) states that permission is not required to use or publish these data. [Measure definitions](https://www.census.gov/foreign-trade/reference/definitions/). No individual or firm records.
- [USITC HTS 2026 Revision 21](https://www.usitc.gov/2026_hts_revision_21) provided classification context in the team analysis. This repository reproduces the Census trade results from the included CSV.
- The Census export was validated for its structure and arithmetic; an independent authenticated API download was not performed.

## Methods and tools
Python, pandas, NumPy and Matplotlib. Parse the transposed export, preserve leading zeros, verify monthly sums equal YTD figures, and retain HS 01–97 excluding reserved 77. Exclude special chapters 98 and 99. Calculate burden as 100 × calculated duty / imports for consumption and duty share as 100 × chapter duty / included total duty. The original notebook also matched chapters to HTS rate-format counts.

## Findings
Recomputed from the supplied CSV:
- Across 96 included chapters, imports total USD 2.274 trillion and calculated duties USD 173.497 billion; the overall calculated burden is 7.63%.
- Vehicles (HS 87) have the largest calculated duties, USD 28.02 billion, followed by machinery (HS 84), USD 27.05 billion, and electrical machinery (HS 85), USD 22.93 billion.
- The ten largest duty amounts account for 72.03% of included calculated duties.
- Articles of iron or steel (HS 73) and aluminium (HS 76) show high calculated burdens of 40.17% and 40.14%, respectively.

![Ten largest calculated duty amounts](top_duties.png)

The ranking compares dollar exposure and shows the concentration of calculated duties.

![Import scale and duty burden](scale_and_burden.png)

The log-scale horizontal axis shows import value; vertical position represents the calculated burden. Larger bubbles indicate larger calculated duties, and highlighted points are the five largest duty amounts.

## Limitations
Calculated duties may differ from amounts actually collected. Chapter-level world totals hide product and partner variation, omit special chapters, and cannot identify causal policy effects or consumer costs. The snapshot covers eight months; the October HTS revision is later than the trade period.

## Reproduce
Using Python 3.12, from this repository root:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python analysis.py
```

The included Census CSV is all that is needed for the core analysis. The script writes two charts, chapter_results.csv and results_summary.json. It was successfully run against the supplied CSV during portfolio preparation and the figures match the saved notebook summary. No credentials are required.

## Files
- analysis.py — runnable trade-only reconstruction of the original workflow
- Census CSV and result tables — aggregate input and reproduced results
- PNG files — regenerated visualizations
- requirements.txt — core dependencies tested in Python 3.12

The public repository contains a standalone reproduction of the trade analysis. The team notebook is shared separately.
