# Bangladesh Economy 2026 Dashboard

**Remittances hit a record $35.56 bn in FY26, but one in three bank loans is non-performing and private credit growth is at a record low.** This interactive dashboard looks at Bangladesh's economy in 2026 from both sides: money coming in from abroad, and the banks and businesses at home. It also covers what forecasters expect for FY27 and the reforms that would help most.

**[Open the live dashboard](https://razwanabdullah.github.io/projects/bangladesh-economy-2026-dashboard/)** · [Project write-up](https://razwanabdullah.github.io/projects/bangladesh-economy-2026/) · [Blog post](https://razwanabdullah.github.io/blog/bangladesh-economy-2026-review/)

**At a glance**

| | |
|---|---|
| **Tools** | Python (data pipeline, build and tests), pytest, D3.js, GitHub Actions |
| **Data** | 71 indicators, 20 FY27 forecasts, 3 credit ratings, each numbered against 52 references |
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
data/references.csv          52 references: outlet, headline, link, access date, figures it supports
scripts/build_references.py  builds the reference list and numbers every row with its reference
scripts/build_data.py        builds data/indicators.csv
scripts/build_dashboard.py   embeds the CSVs into the page and writes dashboard/index.html
tests/                       pytest checks: every figure is numeric, dated, sourced and cited; the dashboard builds
dashboard/page.html          page template: layout, styles and D3 chart code
dashboard/index.html         the finished, self-contained dashboard
screenshots/                 tab images
```

To open the dashboard, download `dashboard/index.html` and open it in a browser. To rebuild it after changing the data, run `python scripts/build_dashboard.py dashboard/index.html` from the repository root.

## Tests

14 pytest checks run on GitHub Actions on every push. They confirm that every figure has a unique key, a numeric value, an ISO date and a source link, that every row cites a reference, that the headline numbers match their sources, and that the built dashboard is up to date with the data.

```
pip install -r requirements-dev.txt
pytest -q
```

## Method

Every figure comes from an official release or a news report of one. Each row in the data carries a `ref` number that points to the References list below, and the dashboard shows that number in each chart's tooltip. Only months with a published reading are plotted, and lines run point to point between them. The forecast range is calculated from the IMF, World Bank, ADB, Fitch and Moody's forecasts rather than typed in. The election shading shows when things changed, not why. This project uses public data only and contains no data from any bank or employer.

## References

All pages accessed 19 December 2026. Figures are cited as reported by these outlets from Bangladesh Bank, BBS, EPB, the Finance Division, the IMF, the World Bank, ADB, Fitch, Moody's and S&P.

1. Asia News Network. *Bangladesh Bank injects US$400m into banks in a week through currency swaps*. <https://asianews.network/?p=318632>. Accessed 19 December 2026.
2. Bangladesh Sangbad Sangstha (BSS). *Bangladesh records historic $3.75b remittance inflow in March*. <https://www.bssnews.net/business/373618>. Accessed 19 December 2026.
3. Bangladesh Sangbad Sangstha (BSS). *Bangladesh's merchandise exports grow 6.34pc in Q1*. <https://www.bssnews.net/business/430410>. Accessed 19 December 2026.
4. Bangladesh Sangbad Sangstha (BSS). *DSE market capitalisation rises Tk 3,453 crore in a week, average turnover up 21.48pc*. <https://www.bssnews.net/special-stories/448104>. Accessed 19 December 2026.
5. Bangladesh Sangbad Sangstha (BSS). *Inflation eases slightly in October*. <https://www.bssnews.net/business/443836>. Accessed 19 December 2026.
6. Bangladesh Sangbad Sangstha (BSS). *Remittance inflow hits record $35.56bn in FY26*. <https://www.bssnews.net/business/401609>. Accessed 19 December 2026.
7. Bangladesh Sangbad Sangstha (BSS). *Stocks extend correction for a second session*. <https://www.bssnews.net/business/453034>. Accessed 19 December 2026.
8. Centre for Policy Dialogue (CPD). *Bangladesh Macroeconomic Pulse, March 2026–May 2026*. <https://cpd.org.bd/resources/2026/06/Bangladesh-Macroeconomic-Pulse_March-2026-May-2026.pdf>. Accessed 19 December 2026.
9. Dhaka Tribune. *BB decides to keep policy interest rate unchanged*. <https://www.dhakatribune.com/business/banks/420526/bb-decides-to-keep-policy-interest-rate-unchanged>. Accessed 19 December 2026.
10. Dhaka Tribune. *Budget FY27: Record budget, high-stakes test*. <https://www.dhakatribune.com/amp/business/412267/budget-fy27-record-budget-high-stakes-test-for>. Accessed 19 December 2026.
11. Dhaka Tribune. *Budget FY27: What kind of budget is Bangladesh getting?*. <https://www.dhakatribune.com/amp/business/412268/budget-fy27-what-kind-of-budget-is-bangladesh>. Accessed 19 December 2026.
12. Dhaka Tribune. *Inflation eases further in November to 7.97%*. <https://www.dhakatribune.com/business/426955/inflation-eases-further-in-november-to-7.97%25>. Accessed 19 December 2026.
13. Dhaka Tribune. *One in every three taka of bank loans now in default*. <https://www.dhakatribune.com/business/419008/bangladesh-ranks-1-globally-for-npls>. Accessed 19 December 2026.
14. Dhaka Tribune. *Private sector credit growth dips further in September*. <https://www.dhakatribune.com/business/423630/private-sector-credit-growth-dips-further-in>. Accessed 19 December 2026.
15. Dhaka Tribune. *Private sector credit growth drops to 33-year low*. <https://www.dhakatribune.com/amp/business/417028/private-sector-credit-growth-drops-to-33-year-low>. Accessed 19 December 2026.
16. Dhaka Tribune. *Reforms, mergers remain crucial to solving the banking crisis*. <https://www.dhakatribune.com/business/banks/397364/reforms-mergers-remain-crucial-to-solving-our>. Accessed 19 December 2026.
17. FX Empire. *Bangladesh credit ratings*. <https://www.fxempire.com/credit-ratings/bangladesh>. Accessed 19 December 2026.
18. International Monetary Fund. *Bangladesh: 2025 Article IV Consultation (IMF Country Report No. 26/24)*. <https://www.imf.org/-/media/files/publications/cr/2026/english/1bgdea2026001-source-pdf.pdf>. Accessed 19 December 2026.
19. Prothom Alo English. *World Bank Bangladesh Development Update, October 2026: 'Make subsidies and social protection work better for the poor'*. <https://en.prothomalo.com/amp/story/business/local/qgylemzmn1>. Accessed 19 December 2026.
20. The Business Standard. *Dhaka bourse shines in regional peer review, ranking second in H1 return*. <https://www.tbsnews.net/node/1477016>. Accessed 19 December 2026.
21. The Business Standard. *June exports rebound, but FY26 earnings edge down to $48b*. <https://www.tbsnews.net/node/1478001>. Accessed 19 December 2026.
22. The Business Standard. *Private sector credit growth drops to all-time low of 4.72%*. <https://www.tbsnews.net/node/1443971>. Accessed 19 December 2026.
23. The Daily Observer. *Forex reserves reach 3-year high as December remittances top $3b*. <https://observerbd.com/news/560435>. Accessed 19 December 2026.
24. The Daily Star. *ADB cuts Bangladesh's economic growth forecast to 4.5%*. <https://www.thedailystar.net/business/news/adb-cuts-bangladeshs-economic-growth-forecast-45-4219651>. Accessed 19 December 2026.
25. The Daily Star. *BB cuts policy rate to 9.5%, first reduction in six years*. <https://www.thedailystar.net/business/banking/news/bb-cuts-policy-rate-95-after-2-years-4236481>. Accessed 19 December 2026.
26. The Daily Star. *BB sticks to tight monetary policy as inflation stays high*. <https://www.thedailystar.net/business/news/bb-sticks-tight-monetary-policy-inflation-stays-high-4212646>. Accessed 19 December 2026.
27. The Daily Star. *BNP's first budget in 20 years: Amir Khosru unveils Tk 9.38 lakh crore budget*. <https://online91.thedailystar.net/business/bangladesh-budget-2026-27/news/bnps-first-budget-20-years-cabinet-approves-proposed-budget-4196156>. Accessed 19 December 2026.
28. The Daily Star. *Bangladesh Bank holds key rate at 10% but cuts deposit rate to spur lending*. <https://online-d11.thedailystar.net/business/news/bangladesh-bank-holds-key-rate-10-cuts-deposit-rate-spur-lending-4101786>. Accessed 19 December 2026.
29. The Daily Star. *Fitch revises Bangladesh outlook to negative amid Middle East fallout*. <https://online-d11.thedailystar.net/business/economy/news/fitch-revises-bangladesh-outlook-negative-amid-middle-east-fallout-4175171>. Accessed 19 December 2026.
30. The Daily Star. *Gross forex reserves cross $33b after three years*. <https://www.thedailystar.net/business/news/gross-forex-reserves-cross-33b-after-three-years-4071056>. Accessed 19 December 2026.
31. The Daily Star. *S&P revises Bangladesh outlook to negative*. <https://www.thedailystar.net/business/economy/news/sp-revises-bangladesh-outlook-negative-4235001>. Accessed 19 December 2026.
32. The Financial Express. *ADB lowers Bangladesh's FY27 growth forecast to 3.5pc*. <https://thefinancialexpress.com.bd/bangladesh/adb-lowers-bangladeshs-fy27-growth-forecast-to-35pc>. Accessed 19 December 2026.
33. The Financial Express. *ADB lowers Bangladesh's growth forecast to 4.0 per cent in FY2027*. <https://thefinancialexpress.com.bd/economy/adb-lowers-bangladeshs-growth-forecast-to-40-per-cent-in-fy2027>. Accessed 19 December 2026.
34. The Financial Express. *Current account deficit this fiscal may redouble*. <https://thefinancialexpress.com.bd/trade/current-account-deficit-this-fiscal-may-redouble>. Accessed 19 December 2026.
35. The Financial Express. *Dhaka stocks drive index up in H1 on high hopes of reforms, economic revival*. <https://thefinancialexpress.com.bd/bangladesh/dhaka-stocks-drive-index-up-in-h1-on-high-hopes-of-reforms-economic-revival>. Accessed 19 December 2026.
36. The Financial Express. *Easing non-food prices pull November inflation below 8pc*. <https://thefinancialexpress.com.bd/economy/easing-non-food-prices-pull-november-inflation-below-8pc>. Accessed 19 December 2026.
37. The Financial Express. *IMF further cuts Bangladesh's FY27 growth forecast to 3.2pc*. <https://thefinancialexpress.com.bd/economy/imf-further-cuts-bangladeshs-fy27-growth-forecast-to-32pc>. Accessed 19 December 2026.
38. The Financial Express. *JS passes Tk 9.38 trillion budget for FY27*. <https://thefinancialexpress.com.bd/bangladesh/js-passes-tk-938-trillion-budget-for-fy27>. Accessed 19 December 2026.
39. The Financial Express. *Private consumption may push GDP growth to 4.4pc in FY27*. <https://thefinancialexpress.com.bd/home/private-consumption-may-push-gdp-growth-to-44pc-in-fy27>. Accessed 19 December 2026.
40. The Financial Express. *Private credit growth stuck below 5.0pc for 6 months*. <https://thefinancialexpress.com.bd/trade/private-credit-growth-stuck-below-50pc-for-6-months>. Accessed 19 December 2026.
41. The Financial Express. *Remittances grow 17.6pc to record $35.34b in FY26*. <https://thefinancialexpress.com.bd/economy/bangladesh/remittances-grow-176pc-to-record-3534b-in-fy26>. Accessed 19 December 2026.
42. The Financial Express. *Stocks gain amid major political developments*. <https://today.thefinancialexpress.com.bd/print/stocks-gain-amid-major-political-developments-1766767906>. Accessed 19 December 2026.
43. The Financial Express. *Tail-end upturn keeps exports afloat*. <https://thefinancialexpress.com.bd/trade/tail-end-upturn-keeps-exports-afloat>. Accessed 19 December 2026.
44. Trading Economics. *Bangladesh inflation rate picks up in November*. <https://tradingeconomics.com/bangladesh/inflation-cpi/news/507947>. Accessed 19 December 2026.
45. United News of Bangladesh (UNB). *DSE benchmark index climbs to year's peak*. <https://unb.com.bd/category/Business/dse-benchmark-index-climbs-to-years-peak/190553>. Accessed 19 December 2026.
46. United News of Bangladesh (UNB). *Forex reserves climb to $34.15bn on steady FY27 remittance inflow*. <https://unb.com.bd/category/Business/forex-reserves-climb-to-3415bn-on-steady-fy27-remittance-inflow/202868>. Accessed 19 December 2026.
47. United News of Bangladesh (UNB). *Moody's upgrades Bangladesh's outlook to stable from negative, affirms B2 rating*. <https://unb.com.bd/category/Business/moodys-upgrades-bangladeshs-outlook-to-stable-from-negative-affirms-b2-rating/195440>. Accessed 19 December 2026.
48. United News of Bangladesh (UNB). *Over one-third of bank loans now classified as bad as NPLs hit Tk 6.27 lakh crore*. <https://unb.com.bd/category/Business/over-one-third-of-bank-loans-now-classified-as-bad-as-npls-hit-tk-627-lakh-crore/201090>. Accessed 19 December 2026.
49. United News of Bangladesh (UNB). *Remittance hits record $3.75b in March*. <https://unb.com.bd/subcategory/63/Remittance>. Accessed 19 December 2026.
50. bdnews24.com. *Bangladesh Bank trims benchmark rate for first time in two years*. <https://bdnews24.com/economy/861d4ef966d4>. Accessed 19 December 2026.
51. bdnews24.com. *Dhaka stocks post biggest gain in weeks before the national election*. <https://bdnews24.com/business/f8a69f4da16f>. Accessed 19 December 2026.
52. bdnews24.com. *Loan defaults go up to 33.8% in the quarter*. <https://bdnews24.com/economy/fg26snac8k>. Accessed 19 December 2026.

## Licence

Code: MIT (see `LICENSE`). Data: compiled from public sources; see each row's `source_url`.
