# Bangladesh Economy 2026 Dashboard

**Remittances hit a record $35.56 bn in FY26, but one in three bank loans is non-performing and private credit growth is at a record low.** This interactive dashboard looks at Bangladesh's economy in 2026 from both sides: money coming in from abroad, and the banks and businesses at home. It also covers what forecasters expect for FY27 and the reforms that would help most.

**[Open the live dashboard](https://razwanabdullah.github.io/projects/bangladesh-economy-2026-dashboard/)** · [Project write-up](https://razwanabdullah.github.io/projects/bangladesh-economy-2026/) · [Blog post](https://razwanabdullah.github.io/blog/bangladesh-economy-2026-review/)

**At a glance**

| | |
|---|---|
| **Tools** | Python (data pipeline, build and tests), pytest, D3.js, GitHub Actions |
| **Data** | 71 indicators, 20 FY27 forecasts, 3 credit ratings, each with a source link |
| **Sources** | Bangladesh Bank, BBS, EPB, Finance Division, IMF, World Bank, ADB, Fitch, Moody's, S&P |
| **Period** | Dec 2025–Dec 2026 (FY26 and the first months of FY27) |
| **Tabs** | Overview, prices and rates, external sector, banks and markets, budget, FY27 outlook, findings and outlook |

![Overview tab of the dashboard](screenshots/overview.jpg)

*The Overview tab: GDP growth, inflation, remittances and non-performing loans, with GDP and reserves charts.*

## Key findings

- **Growth stayed near 4% for a third year.** BBS puts FY26 growth at 4.14%; the World Bank estimates 3.4%.
- **Inflation fell below 8%.** It was 7.97% in November 2026, the first reading under 8% in 52 months, but still above the 7.5% target.
- **Remittances hit a record.** $35.56 bn in FY26, up 17.3%. Gross reserves were $34.15 bn on 14 December.
- **Exports were flat, then recovered.** $48.0 bn in FY26 (−0.58%), then +6.34% in Jul–Sep 2026.
- **One in three bank loans is bad.** Non-performing loans reached Tk 6.27 trn, or 33.8% of all loans, in September 2026.
- **Nobody is borrowing.** Private credit growth fell to 4.17% in September, the lowest on record.
- **FY27 looks slow.** The IMF, World Bank, ADB, Fitch and Moody's expect 3.2–4.3% growth, against a 6.5% government target.

## The tabs

![Prices and rates tab](screenshots/prices.jpg)

*Prices and rates: inflation against the 7.5% target, and the first policy rate cut in six years.*

![External sector tab](screenshots/external.jpg)

*External sector: record remittances held reserves near $34 bn while exports stood still.*

![Banks and markets tab](screenshots/banks.jpg)

*Banks and markets: NPLs, record-low private credit and the DSEX.*

![FY27 outlook tab](screenshots/outlook.jpg)

*FY27 outlook: forecasts by institution with a growth/inflation toggle, credit ratings, risks and upside factors.*

![Findings and outlook tab](screenshots/findings.jpg)

*Findings and outlook: five findings, six recommendations and the positive outlook.*

## Interactive features

- Tooltips and a crosshair on every chart
- Shading that splits the interim government period (to 16 Feb 2026) from the BNP government, with a show/hide toggle
- A growth/inflation switch on the FY27 forecast chart, with official targets in a different colour
- Click a line's name in a chart key to highlight it
- Works on a phone, follows light and dark mode, and prints every tab

## Repository

```
data/indicators.csv          71 figures: key, series, label, date, value, unit, source_url
data/forecasts_fy27.csv      20 FY27 forecasts by institution
data/credit_ratings.csv      Moody's, S&P and Fitch ratings and outlooks
scripts/build_data.py        builds data/indicators.csv
scripts/build_dashboard.py   embeds the CSVs into the page and writes dashboard/index.html
tests/                       pytest checks: every figure is numeric, dated and sourced; the dashboard builds
dashboard/page.html          page template: layout, styles and D3 chart code
dashboard/index.html         the finished, self-contained dashboard
screenshots/                 tab images
```

To open the dashboard, download `dashboard/index.html` and open it in a browser. To rebuild it after changing the data, run `python scripts/build_dashboard.py dashboard/index.html` from the repository root.

## Tests

13 pytest checks run on GitHub Actions on every push. They confirm that every figure has a unique key, a numeric value, an ISO date and a source link, that the headline numbers match their sources, and that the built dashboard is up to date with the data.

```
pip install -r requirements-dev.txt
pytest -q
```

## Method

Every figure comes from an official release or a news report of one, and each row links to its source. Only months with a published reading are plotted, and lines run point to point between them. The forecast range is calculated from the IMF, World Bank, ADB, Fitch and Moody's forecasts rather than typed in. The election shading shows when things changed, not why. This project uses public data only and contains no data from any bank or employer.

## Licence

Code: MIT (see `LICENSE`). Data: compiled from public sources; see each row's `source_url`.
