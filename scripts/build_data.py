"""Builds data/indicators.csv: one row per figure, with its date, unit and source link.
Run from the repository root: python scripts/build_data.py, then python scripts/build_references.py to add reference numbers."""
import csv
S={
'bss_infl':'https://www.dhakatribune.com/business/426955/inflation-eases-further-in-november-to-7.97%25',
'te_infl':'https://tradingeconomics.com/bangladesh/inflation-cpi/news/507947',
'cpd':'https://cpd.org.bd/resources/2026/06/Bangladesh-Macroeconomic-Pulse_March-2026-May-2026.pdf',
'bss_oct':'https://www.bssnews.net/business/443836',
'fe_nov':'https://thefinancialexpress.com.bd/economy/easing-non-food-prices-pull-november-inflation-below-8pc',
'dt_hold':'https://www.dhakatribune.com/business/banks/420526/bb-decides-to-keep-policy-interest-rate-unchanged',
'ds_cut':'https://www.thedailystar.net/business/banking/news/bb-cuts-policy-rate-95-after-2-years-4236481',
'ds_hold':'https://online-d11.thedailystar.net/business/news/bangladesh-bank-holds-key-rate-10-cuts-deposit-rate-spur-lending-4101786',
'bdn_cut':'https://bdnews24.com/economy/861d4ef966d4',
'pc_tbs':'https://www.tbsnews.net/node/1443971',
'pc_fe':'https://thefinancialexpress.com.bd/trade/private-credit-growth-stuck-below-50pc-for-6-months',
'pc_sep':'https://www.dhakatribune.com/business/423630/private-sector-credit-growth-dips-further-in',
'pc_tgt':'https://www.dhakatribune.com/amp/business/417028/private-sector-credit-growth-drops-to-33-year-low',
'npl_mar25':'https://www.dhakatribune.com/business/banks/397364/reforms-mergers-remain-crucial-to-solving-our',
'npl':'https://unb.com.bd/category/Business/over-one-third-of-bank-loans-now-classified-as-bad-as-npls-hit-tk-627-lakh-crore/201090',
'npl_dec':'https://online91.thedailystar.net/business/bangladesh-budget-2026-27/news/bnps-first-budget-20-years-cabinet-approves-proposed-budget-4196156',
'npl_jun':'https://www.dhakatribune.com/business/419008/bangladesh-ranks-1-globally-for-npls',
'npl_bdn':'https://bdnews24.com/economy/fg26snac8k',
'res_dec25':'https://www.thedailystar.net/business/news/gross-forex-reserves-cross-33b-after-three-years-4071056',
'res_obs':'https://observerbd.com/news/560435',
'res_mar':'https://unb.com.bd/subcategory/63/Remittance',
'res_jun':'https://thefinancialexpress.com.bd/economy/bangladesh/remittances-grow-176pc-to-record-3534b-in-fy26',
'res_nov':'https://asianews.network/?p=318632',
'res_dec':'https://unb.com.bd/category/Business/forex-reserves-climb-to-3415bn-on-steady-fy27-remittance-inflow/202868',
'rem':'https://www.bssnews.net/business/401609',
'rem_jan':'https://www.tbsnews.net/node/1349646',
'rem_mar':'https://www.bssnews.net/business/373618',
'rem_jul':'https://bdnews24.com/economy/e13e4c03961d',
'exp':'https://www.tbsnews.net/node/1478001',
'exp_rmg':'https://thefinancialexpress.com.bd/trade/tail-end-upturn-keeps-exports-afloat',
'exp_q1':'https://www.bssnews.net/business/430410',
'gdp_wb':'https://en.prothomalo.com/amp/story/business/local/qgylemzmn1',
'gdp_adb':'https://www.thedailystar.net/business/news/adb-cuts-bangladeshs-economic-growth-forecast-45-4219651',
'gdp_imf':'https://www.tbsnews.net/economy/bangladeshs-economy-grow-47-fy26-slow-further-43-fy27-imf-1411496',
'gdp_imf_hist':'https://www.imf.org/-/media/files/publications/cr/2026/english/1bgdea2026001-source-pdf.pdf',
'budget':'https://thefinancialexpress.com.bd/bangladesh/js-passes-tk-938-trillion-budget-for-fy27',
'budget_g':'https://bdnews24.com/economy/83041bf1f23c',
'dse_dec25':'https://today.thefinancialexpress.com.bd/print/stocks-gain-amid-major-political-developments-1766767906',
'dse_feb':'https://bdnews24.com/business/f8a69f4da16f',
'dse_jun':'https://thefinancialexpress.com.bd/bangladesh/dhaka-stocks-drive-index-up-in-h1-on-high-hopes-of-reforms-economic-revival',
'dse_nov':'https://www.bssnews.net/special-stories/448104',
'dse_dec':'https://www.bssnews.net/business/453034',
'dse_peak':'https://unb.com.bd/category/Business/dse-benchmark-index-climbs-to-years-peak/190553',
'dse_h1':'https://www.tbsnews.net/node/1477016',
}
R=[]
def r(key,series,label,date,value,unit,src): R.append(dict(key=key,series=series,label=label,date=date,value=value,unit=unit,source_url=S[src]))
# inflation
for k,d,v,s in [('infl_2025_11','2025-11-30',8.29,'fe_nov'),('infl_2025_12','2025-12-31',8.49,'te_infl'),('infl_2026_04','2026-04-30',8.59,'cpd'),('infl_2026_09','2026-09-30',8.34,'bss_oct'),('infl_2026_10','2026-10-31',8.27,'bss_oct'),('infl_2026_11','2026-11-30',7.97,'bss_infl')]:
    r(k,'Inflation','Point-to-point inflation',d,v,'%',s)
r('infl_target','Inflation target','Bangladesh Bank FY27 inflation target','2026-07-01',7.5,'%','dt_hold')
r('infl_avg12','Inflation 12m avg','12-month average inflation (Dec 2025–Nov 2026)','2026-11-30',8.63,'%','fe_nov')
r('wage_2026_11','Wage growth','Wage rate index growth','2026-11-30',7.71,'%','fe_nov')
# policy rate
for k,d,v,s in [('rate_2025_12','2025-12-31',10,'ds_hold'),('rate_2026_02','2026-02-09',10,'ds_hold'),('rate_2026_06','2026-06-30',10,'bdn_cut'),('rate_2026_08','2026-08-02',9.5,'ds_cut'),('rate_2026_09','2026-09-23',9.5,'dt_hold'),('rate_2026_12','2026-12-15',9.5,'dt_hold')]:
    r(k,'Policy rate','Repo rate',d,v,'%',s)
# private credit
for k,d,v,s in [('pc_2025_11','2025-11-30',6.58,'pc_tbs'),('pc_2025_12','2025-12-31',6.20,'pc_tbs'),('pc_2026_01','2026-01-31',6.03,'pc_tbs'),('pc_2026_02','2026-02-28',6.03,'pc_tbs'),('pc_2026_03','2026-03-31',4.72,'pc_fe'),('pc_2026_04','2026-04-30',4.75,'pc_fe'),('pc_2026_05','2026-05-31',4.98,'pc_fe'),('pc_2026_06','2026-06-30',4.47,'pc_fe'),('pc_2026_07','2026-07-31',4.62,'pc_fe'),('pc_2026_08','2026-08-31',4.75,'pc_fe'),('pc_2026_09','2026-09-30',4.17,'pc_sep')]:
    r(k,'Private credit growth','Private sector credit growth, year on year',d,v,'%',s)
r('pc_target','Private credit target','Bangladesh Bank target for Dec 2026','2026-12-31',6.8,'%','pc_tgt')
# NPL
for k,d,v,s in [('npl_2025_03','2025-03-31',24.13,'npl_mar25'),('npl_2025_09','2025-09-30',35.73,'npl_bdn'),('npl_2025_12','2025-12-31',30.60,'npl_dec'),('npl_2026_06','2026-06-30',32.78,'npl_jun'),('npl_2026_09','2026-09-30',33.80,'npl_bdn')]:
    r(k,'NPL ratio','Non-performing loans, share of all loans',d,v,'%',s)
r('npl_amt_2026_09','NPL amount','Non-performing loans','2026-09-30',6.27,'Tk trn','npl')
# reserves
for k,d,v,s in [('resg_2025_12','2025-12-30',33.18,'res_obs'),('resg_2026_03','2026-03-29',33.99,'res_mar'),('resg_2026_06','2026-06-28',36.31,'res_jun'),('resg_2026_12','2026-12-14',34.15,'res_dec')]:
    r(k,'Gross reserves','Gross foreign exchange reserves',d,v,'$ bn',s)
for k,d,v,s in [('resb_2025_12','2025-12-30',28.51,'res_dec25'),('resb_2026_03','2026-03-29',29.29,'res_mar'),('resb_2026_11a','2026-11-10',30.12,'res_nov'),('resb_2026_11b','2026-11-24',29.53,'res_nov'),('resb_2026_12','2026-12-14',29.23,'res_dec')]:
    r(k,'Reserves (BPM6)','Reserves under IMF BPM6 method',d,v,'$ bn',s)
# remittance, exports
r('rem_fy25','Remittances','FY25','2025-06-30',30.33,'$ bn','rem')
r('rem_fy26','Remittances','FY26','2026-06-30',35.56,'$ bn','rem')
r('rem_growth_fy26','Remittance growth','FY26 growth','2026-06-30',17.3,'%','rem')
r('rem_2026_03','Remittance month','March 2026, record month','2026-03-31',3.75,'$ bn','rem_mar')
r('exp_fy25','Exports','FY25','2025-06-30',48.28,'$ bn','exp')
r('exp_fy26','Exports','FY26','2026-06-30',48.00,'$ bn','exp')
r('exp_growth_fy26','Export growth','FY26 growth','2026-06-30',-0.58,'%','exp')
r('rmg_fy26','RMG exports','FY26 garment exports','2026-06-30',38.70,'$ bn','exp_rmg')
r('expq1_fy26','Exports Q1','Q1 FY26 (Jul–Sep 2025)','2025-09-30',12.31,'$ bn','exp_q1')
r('expq1_fy27','Exports Q1','Q1 FY27 (Jul–Sep 2026)','2026-09-30',13.09,'$ bn','exp_q1')
r('expq1_growth','Export growth Q1','Q1 FY27 growth','2026-09-30',6.34,'%','exp_q1')
# GDP
r('gdp_fy23','GDP growth','FY23','2023-06-30',5.8,'%','gdp_imf_hist')
r('gdp_fy24','GDP growth','FY24','2024-06-30',4.2,'%','gdp_imf_hist')
r('gdp_fy25','GDP growth','FY25','2025-06-30',3.7,'%','gdp_imf_hist')
r('gdp_fy26_bbs','GDP FY26 estimate','BBS (provisional)','2026-06-30',4.14,'%','gdp_adb')
r('gdp_fy26_adb','GDP FY26 estimate','ADB','2026-06-30',3.7,'%','gdp_adb')
r('gdp_fy26_wb','GDP FY26 estimate','World Bank','2026-06-30',3.4,'%','gdp_wb')
# budget
r('bud_spend','FY27 budget','Total spending','2027-06-30',9.38,'Tk trn','budget')
r('bud_rev','FY27 budget','Revenue target','2027-06-30',6.95,'Tk trn','budget')
r('bud_nbr','FY27 budget','Of which NBR','2027-06-30',6.04,'Tk trn','budget')
r('bud_def','FY27 budget','Deficit','2027-06-30',2.43,'Tk trn','budget')
r('bud_def_gdp','Budget deficit','Deficit, share of GDP','2027-06-30',3.6,'%','budget')
# DSEX
for k,d,v,s in [('dse_2025_12','2025-12-26',4883,'dse_dec25'),('dse_2026_02','2026-02-10',5399,'dse_feb'),('dse_2026_06','2026-06-30',5763,'dse_jun'),('dse_2026_11','2026-11-19',5505.64,'dse_nov'),('dse_2026_12','2026-12-03',5571,'dse_dec')]:
    r(k,'DSEX','DSEX index close',d,v,'points',s)
r('dse_peak','DSEX peak','2026 high','',5866,'points','dse_peak')
r('dse_h1','DSEX H1 return','Jan–Jun 2026 return','2026-06-30',18.45,'%','dse_h1')
with open('data/indicators.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['key','series','label','date','value','unit','source_url']); w.writeheader(); w.writerows(R)
print(len(R))
