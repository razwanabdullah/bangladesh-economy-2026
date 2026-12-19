"""Builds data/references.csv: one formatted reference per source used in the data files.

Run from the repository root: python scripts/build_references.py
"""
import csv
import re
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent.parent
ACCESSED = "19 December 2026"

OUTLETS = {
    "thedailystar.net": "The Daily Star", "dhakatribune.com": "Dhaka Tribune",
    "thefinancialexpress.com.bd": "The Financial Express", "tbsnews.net": "The Business Standard",
    "unb.com.bd": "United News of Bangladesh (UNB)", "bdnews24.com": "bdnews24.com",
    "bssnews.net": "Bangladesh Sangbad Sangstha (BSS)", "prothomalo.com": "Prothom Alo English",
    "observerbd.com": "The Daily Observer", "asianews.network": "Asia News Network",
    "tradingeconomics.com": "Trading Economics", "cpd.org.bd": "Centre for Policy Dialogue (CPD)",
    "imf.org": "International Monetary Fund", "fxempire.com": "FX Empire",
}

# Headlines for links whose address does not contain them.
TITLES = {
    "bdnews24.com/economy/e13e4c03961d": "Bangladesh's remittance inflow rises 15% in July",
    "bdnews24.com/economy/fg26snac8k": "Loan defaults go up to 33.8% in the quarter",
    "bdnews24.com/economy/861d4ef966d4": "Bangladesh Bank trims benchmark rate for first time in two years",
    "bdnews24.com/economy/83041bf1f23c": "FY2027 budget at a glance",
    "tbsnews.net/node/1443971": "Private sector credit growth drops to all-time low of 4.72%",
    "tbsnews.net/node/1349646": "Remittance inflow hits $3.17b in January, third-highest on record",
    "tbsnews.net/node/1478001": "June exports rebound, but FY26 earnings edge down to $48b",
    "tbsnews.net/node/1477016": "Dhaka bourse shines in regional peer review, ranking second in H1 return",
    "bssnews.net/business/401609": "Remittance inflow hits record $35.56bn in FY26",
    "bssnews.net/business/373618": "Bangladesh records historic $3.75b remittance inflow in March",
    "bssnews.net/business/430410": "Bangladesh's merchandise exports grow 6.34pc in Q1",
    "bssnews.net/business/443836": "Inflation eases slightly in October",
    "bssnews.net/business/453034": "Stocks extend correction for a second session",
    "bssnews.net/special-stories/448104": "DSE market capitalisation rises Tk 3,453 crore in a week, average turnover up 21.48pc",
    "observerbd.com/news/560435": "Forex reserves reach 3-year high as December remittances top $3b",
    "asianews.network/?p=318632": "Bangladesh Bank injects US$400m into banks in a week through currency swaps",
    "unb.com.bd/subcategory/63/Remittance": "Remittance hits record $3.75b in March",
    "en.prothomalo.com/amp/story/business/local/qgylemzmn1": "World Bank Bangladesh Development Update, October 2026: 'Make subsidies and social protection work better for the poor'",
    "en.prothomalo.com/business/local/qgylemzmn1": "World Bank Bangladesh Development Update, October 2026: 'Make subsidies and social protection work better for the poor'",
    "tradingeconomics.com/bangladesh/inflation-cpi/news/507947": "Bangladesh inflation rate picks up in November",
    "cpd.org.bd/resources/2026/06/Bangladesh-Macroeconomic-Pulse_March-2026-May-2026.pdf": "Bangladesh Macroeconomic Pulse, March 2026–May 2026",
    "imf.org/-/media/files/publications/cr/2026/english/1bgdea2026001-source-pdf.pdf": "Bangladesh: 2025 Article IV Consultation (IMF Country Report No. 26/24)",
    "fxempire.com/credit-ratings/bangladesh": "Bangladesh credit ratings",
    "dhakatribune.com/business/419008": "One in every three taka of bank loans now in default",
    "dhakatribune.com/business/banks/420526": "BB decides to keep policy interest rate unchanged",
    "dhakatribune.com/amp/business/412267": "Budget FY27: Record budget, high-stakes test",
    "dhakatribune.com/amp/business/412268": "Budget FY27: What kind of budget is Bangladesh getting?",
    "dhakatribune.com/business/426955": "Inflation eases further in November to 7.97%",
    "dhakatribune.com/business/423630": "Private sector credit growth dips further in September",
    "dhakatribune.com/amp/business/417028": "Private sector credit growth drops to 33-year low",
    "dhakatribune.com/business/banks/397364": "Reforms, mergers remain crucial to solving the banking crisis",
    "thedailystar.net/business/news/adb-cuts-bangladeshs-economic-growth-forecast-45-4219651": "ADB cuts Bangladesh's economic growth forecast to 4.5%",
    "thedailystar.net/business/news/bangladesh-bank-holds-key-rate-10-cuts-deposit-rate-spur-lending-4101786": "Bangladesh Bank holds key rate at 10% but cuts deposit rate to spur lending",
    "thedailystar.net/business/banking/news/bb-cuts-policy-rate-95-after-2-years-4236481": "BB cuts policy rate to 9.5%, first reduction in six years",
    "thedailystar.net/business/news/bb-sticks-tight-monetary-policy-inflation-stays-high-4212646": "BB sticks to tight monetary policy as inflation stays high",
    "thedailystar.net/business/bangladesh-budget-2026-27/news/bnps-first-budget-20-years-cabinet-approves-proposed-budget-4196156": "BNP's first budget in 20 years: Amir Khosru unveils Tk 9.38 lakh crore budget",
    "thedailystar.net/business/economy/news/fitch-revises-bangladesh-outlook-negative-amid-middle-east-fallout-4175171": "Fitch revises Bangladesh outlook to negative amid Middle East fallout",
    "thedailystar.net/business/news/gross-forex-reserves-cross-33b-after-three-years-4071056": "Gross forex reserves cross $33b after three years",
    "thedailystar.net/business/economy/news/sp-revises-bangladesh-outlook-negative-4235001": "S&P revises Bangladesh outlook to negative",
    "thefinancialexpress.com.bd/bangladesh/adb-lowers-bangladeshs-fy27-growth-forecast-to-35pc": "ADB lowers Bangladesh's FY27 growth forecast to 3.5pc",
    "thefinancialexpress.com.bd/economy/adb-lowers-bangladeshs-growth-forecast-to-40-per-cent-in-fy2027": "ADB lowers Bangladesh's growth forecast to 4.0 per cent in FY2027",
    "thefinancialexpress.com.bd/trade/current-account-deficit-this-fiscal-may-redouble": "Current account deficit this fiscal may redouble",
    "thefinancialexpress.com.bd/bangladesh/dhaka-stocks-drive-index-up-in-h1": "Dhaka stocks drive index up in H1 on high hopes of reforms, economic revival",
    "thefinancialexpress.com.bd/economy/easing-non-food-prices-pull-november-inflation-below-8pc": "Easing non-food prices pull November inflation below 8pc",
    "thefinancialexpress.com.bd/economy/imf-further-cuts-bangladeshs-fy27-growth-forecast-to-32pc": "IMF further cuts Bangladesh's FY27 growth forecast to 3.2pc",
    "thefinancialexpress.com.bd/bangladesh/js-passes-tk-938-trillion-budget-for-fy27": "JS passes Tk 9.38 trillion budget for FY27",
    "thefinancialexpress.com.bd/home/private-consumption-may-push-gdp-growth-to-44pc-in-fy27": "Private consumption may push GDP growth to 4.4pc in FY27",
    "thefinancialexpress.com.bd/trade/private-credit-growth-stuck-below-50pc-for-6-months": "Private credit growth stuck below 5.0pc for 6 months",
    "thefinancialexpress.com.bd/economy/bangladesh/remittances-grow-176pc-to-record-3534b-in-fy26": "Remittances grow 17.6pc to record $35.34b in FY26",
    "thefinancialexpress.com.bd/trade/tail-end-upturn-keeps-exports-afloat": "Tail-end upturn keeps exports afloat",
    "unb.com.bd/category/Business/dse-benchmark-index-climbs-to-years-peak/190553": "DSE benchmark index climbs to year's peak",
    "unb.com.bd/category/Business/moodys-upgrades-bangladeshs-outlook-to-stable-from-negative-affirms-b2-rating/195440": "Moody's upgrades Bangladesh's outlook to stable from negative, affirms B2 rating",
    "unb.com.bd/category/Business/over-one-third-of-bank-loans-now-classified-as-bad-as-npls-hit-tk-627-lakh-crore/201090": "Over one-third of bank loans now classified as bad as NPLs hit Tk 6.27 lakh crore",
    "unb.com.bd/category/Business/forex-reserves-climb-to-3415bn-on-steady-fy27-remittance-inflow/202868": "Forex reserves climb to $34.15bn on steady FY27 remittance inflow",
    "bdnews24.com/business/f8a69f4da16f": "Dhaka stocks post biggest gain in weeks before the national election",

    "today.thefinancialexpress.com.bd/print/stocks-gain-amid-major-political-developments-1766767906": "Stocks gain amid major political developments",
}
SMALL = {"a", "an", "and", "as", "at", "by", "for", "in", "of", "on", "or", "the", "to", "vs"}


def outlet(host):
    host = host.removeprefix("www.")
    for dom, name in OUTLETS.items():
        if host == dom or host.endswith("." + dom):
            return name
    return host


def title_from_slug(url):
    path = unquote(urlparse(url).path).rstrip("/")
    slug = path.split("/")[-1]
    slug = re.sub(r"-\d{6,}$", "", slug)          # trailing article ids
    slug = re.sub(r"(\d)pc\b", r"\1%", slug)
    words = slug.replace("-", " ").split()
    return " ".join(w if i == 0 or w.lower() not in SMALL else w.lower() for i, w in enumerate(words)).capitalize()


def key(url):
    p = urlparse(url)
    k = p.netloc.removeprefix("www.").removeprefix("online-d11.").removeprefix("online91.") + p.path
    return k + (("?" + p.query) if p.query else "")


def main():
    used = {}
    for name in ["indicators.csv", "forecasts_fy27.csv", "credit_ratings.csv"]:
        with open(ROOT / "data" / name, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                label = r.get("label") or r.get("agency")
                used.setdefault(r["source_url"], []).append(label)
    merged = {}
    for url, labels in used.items():
        k = key(url).replace("/amp/story/", "/").replace("/amp/", "/")
        title = next((t for p, t in TITLES.items() if k.startswith(p.replace("/amp/story/", "/").replace("/amp/", "/"))), None) or title_from_slug(url)
        ref = merged.setdefault(k, {"outlet": outlet(urlparse(url).netloc), "title": title, "url": url,
                                    "accessed": ACCESSED, "labels": []})
        ref["labels"] += labels
    refs = []
    for ref in merged.values():
        ref["used_for"] = "; ".join(dict.fromkeys(ref.pop("labels")))
        refs.append(ref)
    refs.sort(key=lambda r: (r["outlet"], r["title"]))
    for i, r in enumerate(refs, 1):
        r["id"] = i
    with open(ROOT / "data" / "references.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "outlet", "title", "url", "accessed", "used_for"])
        w.writeheader()
        w.writerows(refs)
    print(len(refs), "references")


if __name__ == "__main__":
    main()


def add_ref_column():
    """Writes each row's reference number into the data files, so every figure cites [n]."""
    with open(ROOT / "data" / "references.csv", newline="", encoding="utf-8") as f:
        refs = list(csv.DictReader(f))
    norm = lambda u: key(u).replace("/amp/story/", "/").replace("/amp/", "/")
    by_key = {norm(r["url"]): r["id"] for r in refs}
    for name in ["indicators.csv", "forecasts_fy27.csv", "credit_ratings.csv"]:
        path = ROOT / "data" / name
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            fields = [c for c in reader.fieldnames if c != "ref"] + ["ref"]
            rows = list(reader)
        for r in rows:
            r["ref"] = by_key[norm(r["source_url"])]
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    add_ref_column()
