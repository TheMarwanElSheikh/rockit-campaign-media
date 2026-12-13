# Research desk: Egypt and MEA region (Mon 7 December to Sun 13 December 2026)

Prepared Sunday 13 December 2026 for The Rockit Manifest, Issue 005 ("Voyage 005", publishes Monday 14 December).

**Baseline.** Last week's file (`newsletter/issues/2026-12-07/research/research_egypt.md`, Issue 004) is the baseline. Items from it are repeated only where something changed, and each such item says what changed.

**Method.** Stories were found through publisher WordPress JSON feeds (EnterpriseAM Egypt and Infrastructure editions, gCaptain, Hellenic Shipping News), Zawya's own sitemaps (English December article sitemap and news sitemap), and WebSearch (used only to find pages, never as a source of a figure). Every figure below was read on a page fetched with plain `curl -sL --max-time 30` through the environment proxy, and text was extracted with `python3 -I` (scripts kept in a separate folder). Raw files are in `/tmp/claude-0/-home-user-rockit-campaign-media/e409c415-98de-5b00-884f-7e656e00fd5a/scratchpad/research_egypt_005/raw/`, and file names are given per item. Arithmetic of our own is marked "derived". No RTSL customer data is used.

## Hosts that did not work this week

- **Changed since last week: suezcanal.gov.eg is now blocked.** The SCA news index and a guessed 10 Dec release URL both returned a Cloudflare "Attention Required!" page (HTTP 403, 4,552 bytes; raw `sca/index.html`, `sca/t.html`). Last week the SCA site was our primary source for canal figures. **No SCA release could be read this week.**
- **Changed since last week: container-news.com no longer works.** Its JSON API and feed now return HTTP 307 redirect loops through a `__sentry/transparent/` path (curl exit 47). Last week it was the main source for service changes (EMED2, WAX, Folk, ESL/Wan Hai). Service-level news this week therefore comes from Hellenic Shipping News and EnterpriseAM only.
- **Refused by the proxy (HTTP 403 at connect):** imf.org, foodbusinessmea.com, aircargoweek.com, ajot.com, cbsnews.com.
- **Blocked by a WAF or Cloudflare:** cbe.org.eg ("Request Rejected", 269 bytes, unchanged); seatrade-maritime.com (HTTP 403).
- **Not retried (refused last week, Issue 004 list):** english.ahram.org.eg, egypttoday.com, dailynewsegypt.com, arabfinance.com, sis.gov.eg, sczone.eg, customs.gov.eg, nafeza.gov.eg, goeic.gov.eg, capmas.gov.eg, mof.gov.eg, lloydslist.com, eur-lex.europa.eu, and Egyptian bank sites. Daily News Egypt and Arab Finance were read through their Zawya syndication.

**Sources that worked:** enterpriseam.com WordPress JSON, Egypt edition (`eam/eam_eg.json`, `eam/eam_eg2.json`; text `eam/eam_eg.txt`, `eam/eam_eg2.txt`) and Infrastructure edition (`eam/eam_infra.json`, `eam/eam_infra.txt`); zawya.com articles found through its sitemaps (raw `zw/`, combined text `zw/zw_all.txt`); gcaptain.com JSON (`gc/gc1.json`, `gc/gc1.txt`); hellenicshippingnews.com JSON, five pages back to 6 Dec (`misc/hsn1.json`–`misc/hsn5.json`, text `misc/hsn.txt`); open.er-api.com (FX aggregator only, item 4).

**Context.** The fetched pages still describe the US–Iran war around Hormuz and the Saudi–Houthi war, which has now reached central Riyadh (item 12). Suez container traffic keeps recovering: Drewry counts a one-year record week (item 8).

---

## 1. Fuel prices up about 10% on 10 December, three weeks early; diesel now EGP 22.50/litre; new industrial gas prices from 16 December

**What changed since last week.** New this week. Last week's file noted only the IMF's call for "timely fuel price adjustments" (Issue 004, item 2). The fuel pricing committee had frozen prices in mid-October until end-December. It moved early.

**Summary.**
- **Pump prices (Reuters via Zawya, 10 Dec).** The Petroleum Ministry raised prices in the early hours of Wednesday 10 December, effective immediately. Increases ranged from 9% to 10% across a wide range of products. This is the second rise this year, after a hike of up to 17% in March.
  - Diesel: up EGP 2 to **EGP 22.50 per litre** (so EGP 20.50 before, derived; about +9.8%, derived)
  - Gasoline 80-octane: EGP 22.75; 92-octane: EGP 24.50; 95-octane: EGP 26.50
  - EnterpriseAM's own math: gasoline and diesel about +10%, cooking gas about +9%, natural gas for cars about +19%
- **Reasons given.** Pricier crude, a weaker pound, and a gap between the oil price and exchange rate assumed in the FY2026/27 budget and actual levels. EnterpriseAM adds that the fuel subsidy bill is now expected to overshoot its allocation.
- **Next review.** The committee is due to meet again at the end of March (Reuters).
- **Industrial gas (PM decree in the Official Gazette, via EnterpriseAM, 13 Dec).** From **16 December** gas for industry costs:
  - USD 14 per mmbtu for cement
  - USD 8.75 for iron and steel, non-nitrogenous fertilisers and petrochemicals
  - USD 7.75 for all other industrial activities
  - gas used for ethane and propane for petrochemicals: a monthly ICIS-linked price with a USD 7.75 floor

  The decree does not apply to contracts that carry their own pricing formulas.
- **Nitrogen fertilisers.** Separately, EnterpriseAM (7 Dec) says seven nitrogen-fertiliser producers agreed to pay 50% more for gas (USD 12.75 per mmBtu against USD 8.50) under a 45-day arrangement from 16 November, on top of volume cuts of 20–40% earlier in November. Forty-five days from 16 November ends on about 31 December (derived).
- **Knock-on.** The supply minister said subsidised bread stays at the same price, but the fuel rise adds more than EGP 1 bn in bread subsidy costs (Reuters via Zawya, 10 Dec). Petroleum Minister Badawi said securing fuel and gas cost USD 28 bn this year, against about USD 18 bn without the regional crisis (EnterpriseAM, 13 Dec).

**Key figures**
- Diesel EGP 22.50/l (+EGP 2). Gasoline 80/92/95: EGP 22.75 / 24.50 / 26.50.
- Industrial gas from 16 Dec: USD 14 (cement), USD 8.75 (steel, non-nitrogen fertiliser, petrochemicals), USD 7.75 (others).
- Next pricing committee: end-March 2027.

**Date:** 10 Dec 2026 (pump prices); decree published by 13 Dec, effective 16 Dec 2026.

**Sources**
- Zawya (Reuters), "Egypt raises fuel prices by around 10% amid global energy market pressures", 10 Dec 2026. https://www.zawya.com/en/business/consumer-retail/egypt-raises-fuel-prices-by-around-10-amid-global-energy-market-pressures-2900825 (raw: `zw/egypt-raises-fuel-prices-…-2900825.html`) [R-FUEL]
- EnterpriseAM Egypt, "The Fed's latest hike puts the CBE in a tight spot as fuel prices go up at home", 10 Dec 2026. https://enterpriseam.com/egypt/2026/12/10/the-feds-latest-hike-puts-the-cbe-in-a-tight-spot-as-fuel-prices-go-up-at-home/ (raw: `eam/eam_eg.json`) [EAM-FUEL]
- EnterpriseAM Egypt, "Inflation roars back to 14.3% in November, before fuel hikes even hit", 13 Dec 2026 (industrial gas decree section). https://enterpriseam.com/egypt/2026/12/13/inflation-roars-back-to-14-3-in-november-before-fuel-hikes-even-hit/ (raw: `eam/eam_eg.json`) [EAM-CPI]
- EnterpriseAM Egypt, "EGX30 gains 3.14% in November…" (fertiliser gas section), 7 Dec 2026. https://enterpriseam.com/egypt/2026/12/07/egx30-gains-3-14-in-november-ending-its-only-back-to-back-monthly-loss-of-2026/ (raw: `eam/eam_eg2.json`) [EAM-FERT]
- Zawya (Reuters), "Egypt faces extra bread subsidy costs after fuel price hikes", 10 Dec 2026. https://www.zawya.com/en/economy/egypt-faces-extra-bread-subsidy-costs-after-fuel-price-hikes-2904813 (raw: `zw/egypt-faces-extra-bread-…-2904813.html`) [R-BREAD]
- EnterpriseAM Egypt, "Saudi crude is loading again at Sidi Kerir…" (Data point), 13 Dec 2026. https://enterpriseam.com/egypt/2026/12/13/saudi-crude-is-loading-again-at-sidi-kerir-terminal-after-ten-days-without-a-cargo/ (raw: `eam/eam_eg.json`) [EAM-SK]

**Verbatim quotes**
- "The ministry raised diesel prices, one of the most widely used fuels in the country, by 2 Egyptian pounds to 22.50 Egyptian pounds ($0.4159) per litre." [R-FUEL]
- "A separate prime ministerial decree sets the price of natural gas supplied to industry at USD 14 per mmbtu for cement, USD 8.75 for iron and steel, non-nitrogenous fertilizers, and petrochemicals, and USD 7.75 for all other industrial activities" [EAM-CPI]
- "The fuel pricing committee is due to meet again at the end of March, the ministry said." [R-FUEL]

**Why it matters for Egypt shippers (analysis).** Diesel is the main cost in Egyptian trucking. Expect hauliers to pass through roughly 10% on fuel-linked road rates (port–Cairo, Sokhna–10th of Ramadan, Upper Egypt) from now on, and expect EGP local charges to be re-quoted. Prices should then hold until the end-March review. Cement, steel and fertiliser exporters face new gas costs from 16 December, which affects ex-works pricing and possibly export programmes from Alexandria, Damietta and Sokhna. Nitrogen-fertiliser makers also face the end of their 45-day gas deal around 31 December.

**Status: VERIFIED.** Pump prices are from the ministry via Reuters, and the decree is as reported by EnterpriseAM, which saw it in the Gazette. The Official Gazette itself was not read.

---

## 2. Inflation: November urban CPI jumps to 14.3% (from 12.7%), above every forecast; core also 14.3%; nationwide 14.1%; fuel hike not yet included

**What changed since last week.** Last week November CPI was "not released in the window" (Issue 004, Not verified). It came out on 10 December.

**Summary.**
- **Urban headline (CAPMAS, via EnterpriseAM, 10 and 13 Dec).** Annual urban headline inflation rose to **14.3%** in November from 12.7% in October. This is the first acceleration since July and the highest since August (14.5%).
  - Monthly: +1.7%, against +0.7% in October, the fastest since March
  - A Reuters poll of 16 analysts had a median of 13.1% and a high of 14%
- **Core (CBE statement, via EnterpriseAM).** Core inflation rose to 14.3% from 13.1%, with core prices +1.9% m-o-m (+1.2% in October).
- **Nationwide (CAPMAS via Arab Finance/Zawya, 10 Dec).** Headline inflation was **14.1%**, against 10% in November 2025. The index was 301 points, +1.7% m-o-m. By group: food and beverages +12.8% y-o-y; housing, water, electricity, gas and fuel +22.2%; transport +14.8%.
- **Drivers (EnterpriseAM).**
  - Urban food rose 2.4% m-o-m, and annual food inflation went to 12.6% from 7.1%. Vegetables rose 6.7% m-o-m.
  - Al Ahly Pharos' Hany Genena says manufacturers had run down cheap pre-war inventory and went back to world markets for raw materials, with packaging (plastics) a common complaint.
  - The pound slid from about 52 per USD in late September to 56 in late October, before recovering to about 54.
- **Before the fuel hike.** Urban transport prices rose only 0.1% m-o-m in November, and the annual transport rate fell to 14.8% from 25.8%. All of this was before fuel prices rose on 10 December.
- **Outlook.**
  - Deutsche Bank raised its December forecast to about 15% y-o-y, from 14.1%
  - The IMF expects inflation to rise temporarily to around 15% by end-2026 (item 3)
  - Economist Iten El Marghoushy estimates the fuel rise could add about 50 bp to average urban inflation in 2027

**Key figures**
- Urban CPI, November: 14.3% y-o-y (October 12.7%); +1.7% m-o-m. Core: 14.3% (October 13.1%).
- Nationwide CPI, November: 14.1% y-o-y.
- Real overnight deposit rate: 20.0% − 14.3% = 5.7 pp (EnterpriseAM's math).

**Date:** Released 10 Dec 2026.

**Sources**
- EnterpriseAM Egypt, "Inflation accelerates for the first time since July", 10 Dec 2026. https://enterpriseam.com/egypt/2026/12/10/inflation-accelerates-for-the-first-time-since-july/ (raw: `eam/eam_eg.json`) [EAM-CPI1]
- EnterpriseAM Egypt, "Inflation roars back to 14.3% in November…", 13 Dec 2026 (link in item 1). [EAM-CPI]
- Zawya / Arab Finance, "Egypt's annual headline inflation records 14.1% in November 2026: CAPMAS", 10 Dec 2026. https://www.zawya.com/en/economy/egypts-annual-headline-inflation-records-14.1-in-november-2026-capmas-2902071 (raw: `zw/egypts-annual-headline-inflation-…-2902071.html`) [AF-CPI]

**Verbatim quotes**
- "Annual urban headline inflation jumped to 14.3% in November from 12.7% in October, ending a three-month slowdown and reaching its highest level since August's 14.5%, according to Capmas data" [EAM-CPI]
- "It's a lagged response to the depletion of low-cost inventory post-war, Al Ahly Pharos Head of Research Hany Genena tells EnterpriseAM." [EAM-CPI]
- "The general consumer price index for the entire republic reached 301 points for November, up 1.7% from October 2026." [AF-CPI]

**Why it matters for Egypt shippers (analysis).** Manufacturers are now restocking imported raw materials at post-war prices and a weaker pound, which supports import volumes of inputs (plastics, packaging, chemicals) even while the PMI shows weak demand (Issue 004, item 3). December's figure will include the fuel rise, which makes a rate hike at the 17 December MPC more likely and importer credit dearer. Keep EGP-denominated quotes short-dated.

**Status: VERIFIED** as reported by EnterpriseAM (CAPMAS and CBE data) and Arab Finance. The CAPMAS release itself was not read (capmas.gov.eg refused last week). **Note:** the urban rate (14.3%) and the nationwide rate (14.1%) are different series. Use "urban" with 14.3%.

---

## 3. IMF: Board approves the final reviews on 11 December, releasing about USD 2.3 bn; programme totals about USD 9.5 bn; post-IMF plan pushed to 24 December

**What changed since last week.** Last week the Board was **scheduled** for 11 December. It has now **approved** the eighth (final) EFF review and the third RSF review. The total disbursed is about **USD 9.5 bn**, per the IMF statement as reported by EnterpriseAM; last week's pre-meeting estimate was about USD 9.6 bn. The Cairo University launch of the economic transformation programme moved from **12 to 24 December**.

**Summary.**
- **Approval (EnterpriseAM, 13 Dec).** The IMF signed off on Friday 11 December, releasing about USD 2.3 bn (USD 1.5 bn EFF plus USD 0.8 bn RSF) four days before the EFF expires on 15 December.
- **IMF assessment (Deputy MD and acting chair Nigel Clarke, via EnterpriseAM):**
  - Real GDP grew 5.1% in FY2025/26 and 4.9% in Q1 FY2026/27; the IMF expects 4.7% for FY2026/27
  - Gross reserves were about 118% of the IMF's reserve adequacy metric at end-October
  - The current account deficit widened to 5.1% of GDP in FY2025/26, on higher imports of oil, gas and gold
  - Clarke called the 10 December fuel rise "an important step toward maintaining cost recovery"
  - Inflation is expected around 15% by end-2026, converging on the 7% (±2 pp) target in Q4 2027
  - "An escalation of regional conflicts could disrupt trade and investment"
  - Unfinished business: the state's footprint, including bringing the Future of Egypt Authority under the State Ownership Policy
- **After the programme.** The government plans to lean on IMF technical assistance rather than a new programme (EnterpriseAM). The Cabinet postponed the unveiling of the final 2027–2030 National Economic Transformation Programme from 12 to **24 December**, to study "important notes" on implementation mechanisms and timetables (Cabinet statement via EnterpriseAM, 10 Dec; Zawya headline 10 Dec). New IMF resident representative Selim Cakir has taken up his post (EnterpriseAM, 7 Dec).

**Key figures**
- Disbursed on approval: about USD 2.3 bn (USD 1.5 bn EFF + USD 0.8 bn RSF). Programme total: about USD 9.5 bn.
- Current account deficit: 5.1% of GDP (FY2025/26). GDP growth forecast: 4.7% (FY2026/27).
- EFF expiry: Tue 15 Dec 2026. NETP launch: Thu 24 Dec 2026.

**Date:** Board 11 Dec 2026; reported 13 Dec 2026.

**Sources**
- EnterpriseAM Egypt, "IMF releases our last USD 2.3 bn, with a list of what's still unfinished", 13 Dec 2026. https://enterpriseam.com/egypt/2026/12/13/imf-releases-our-last-usd-2-3-bn-with-a-list-of-whats-still-unfinished/ (raw: `eam/eam_eg.json`) [EAM-IMF]
- EnterpriseAM Egypt, "Nigeria's Dangote picks Egypt for a 700k bpd refinery…" (section "Twelve days of homework"), 10 Dec 2026. https://enterpriseam.com/egypt/2026/12/10/nigerias-dangote-picks-egypt-for-a-700k-bpd-refinery-in-a-usd-68-bn-african-plan/ (raw: `eam/eam_eg.json`) [EAM-NETP]
- Zawya, "Egypt reschedules National Program for Economic Transformation launch to December 24", 10 Dec 2026. https://www.zawya.com/en/economy/egypt-reschedules-national-program-for-economic-transformation-launch-to-december-24-2898181 (raw: `zw/egypt-reschedules-…-2898181.html`; headline used for corroboration only) [ZW-NETP]
- EnterpriseAM Egypt, "Selim Cakir takes up post as IMF's resident representative in Egypt", 7 Dec 2026. https://enterpriseam.com/egypt/2026/12/07/selim-cakir-takes-up-post-as-imfs-resident-representative-in-egypt/ (raw: `eam/eam_eg2.json`) [EAM-CAKIR]

**Verbatim quotes**
- "The IMF signed off on the last two reviews of our program on Friday, releasing about USD 2.3 bn four days before it expires on 15 December." [EAM-IMF]
- "An escalation of regional conflicts could disrupt trade and investment," (IMF, as quoted) [EAM-IMF]
- "the Cabinet pushed its unveiling at Cairo University from 12 December to 24 December to study "important notes" on implementation mechanisms and timetables" [EAM-IMF]

**Why it matters for Egypt shippers (analysis).** The approval removes the main near-term FX risk flagged last week, and USD 2.3 bn of inflows supports dollar availability for import payments into Q1. From 15 December Egypt has no IMF programme. The policy anchor shifts to the 24 December plan, so watch it for customs, trade-facilitation and state-ownership commitments. The IMF's warning about the current account and imports of oil, gas and gold means FX allocation to non-priority imports could tighten if the war escalates.

**Status: VERIFIED** as reported by EnterpriseAM, which quotes the IMF statement. The IMF press release itself was not read (imf.org refused). **Small discrepancy:** EnterpriseAM gave about USD 9.6 bn total before the meeting (Issue 004) and about USD 9.5 bn "the IMF says" after it. Use USD 9.5 bn.

---

## 4. CBE, pound and rates: net reserves at a record USD 57.57 bn; MPC on Thursday 17 December after the Fed's 9 December hike; Gulf and Jordan follow the Fed; Reuters converts at 54.10 and 53.96 per USD

**What changed since last week.** New this week:
- end-November reserves
- the Fed hike, and the Gulf and Jordanian hikes that followed it
- a dated Reuters conversion rate. Last week only an undated EnterpriseAM figure and an aggregator rate were available.

The MPC date is unchanged. The November PMI (46.4) was repeated by EnterpriseAM on 7 Dec with no new data.

**Summary.**
- **Reserves (CBE data via EnterpriseAM, 9 Dec).** Net international reserves reached a record **USD 57.57 bn** at end-November, up USD 69.9 mn from about USD 57.5 bn in October. The EFF required a buffer of USD 55–56 bn.
- **Policy rate.** The overnight deposit rate is 20% after October's 100 bp hike (29 Oct), the first since March 2024. The MPC meets on **Thursday 17 December**, its last meeting of 2026. EnterpriseAM is polling analysts this week on a hold or another hike.
- **Fed and region.**
  - The US Fed raised rates by 25 bp to 4.00–4.25% on 9 December, its second hike this year, and its median forecast points to two more in 2027 (EnterpriseAM, 10 Dec)
  - Gulf central banks followed on Wednesday 9 December (Investing.com via HSN, 11 Dec): Saudi repo 4.75%; UAE overnight deposit base rate 4.15%; Qatar, Bahrain and Oman +25 bp; Kuwait +50 bp to 4.00%
  - The Central Bank of Jordan raised all rates by 25 bp, effective 13 December. Jordan's reserves were USD 26.3 bn at end-November (Petra via Zawya, 11 Dec).
- **Exchange rate.** Still no CBE or bank rate could be read (cbe.org.eg WAF). Dated readings on fetched pages:
  - Reuters conversion, 10 Dec (fuel story, about 04:22 UTC): **USD 1 = EGP 54.10**
  - Reuters conversion, 10 Dec (bread story, about 11:22 UTC): **USD 1 = EGP 53.96**
  - ExchangeRate-API aggregator mid-rate: **54.242194**, last updated Sun 13 Dec 2026 00:02:32 UTC (aggregator, not a bank rate)
  - EnterpriseAM: the pound recovered to "around 54" after touching 56 in late October

**Key figures**
- NIR end-November: USD 57.57 bn (record).
- CBE overnight deposit rate: 20%. MPC: Thu 17 Dec.
- Fed: 4.00–4.25% (9 Dec). Saudi repo: 4.75%. UAE: 4.15%.
- USD/EGP: 54.10 and 53.96 (Reuters conversions, 10 Dec); 54.2422 (aggregator, 13 Dec 00:02 UTC).

**Date:** 7–13 Dec 2026.

**Sources**
- EnterpriseAM Egypt, "Short selling returns to the EGX on 17 December…" (Data point), 9 Dec 2026. https://enterpriseam.com/egypt/2026/12/09/short-selling-returns-to-the-egx-on-17-december-with-three-brokers-cleared/ (raw: `eam/eam_eg.json`) [EAM-NIR]
- EnterpriseAM Egypt, "Fed, US inflation data, and IMF board all report this week, ahead of CBE's last meeting of the year", 8 Dec 2026. https://enterpriseam.com/egypt/2026/12/08/fed-us-inflation-data-and-imf-board-all-report-this-week-ahead-of-cbes-last-meeting-of-the-year/ (raw: `eam/eam_eg2.json`) [EAM-WEEK]
- EnterpriseAM Egypt, [EAM-FUEL] (link in item 1).
- Hellenic Shipping News (Investing.com), "Gulf central banks raise rates after Fed hike", 11 Dec 2026. https://www.hellenicshippingnews.com/gulf-central-banks-raise-rates-after-fed-hike/ (raw: `misc/hsn1.json`) [HSN-GCC]
- Zawya (Petra), "The Central Bank of Jordan raises key interest rates by 25 basis points", 11 Dec 2026. https://www.zawya.com/en/economy/the-central-bank-of-jordan-raises-key-interest-rates-by-25-basis-points-2908348 (raw: `zw/the-central-bank-of-jordan-…-2908348.html`) [ZW-CBJ]
- [R-FUEL] and [R-BREAD] (links in item 1) for the Reuters conversion rates.
- ExchangeRate-API open endpoint, USD base, last update 13 Dec 2026 00:02:32 UTC. https://open.er-api.com/v6/latest/USD (raw: `misc/erapi.json`) [ERAPI]

**Verbatim quotes**
- "USD 57.57 bn — that's where our net international reserves stood at the end of November, a new high, up USD 69.9 mn from USD 57.5 bn in October, according to data from the Central Bank of Egypt." [EAM-NIR]
- "US policymakers voted unanimously yesterday to raise rates by a quarter point to a target range of 4.00-4.25%, their second hike this year, with their median forecast pointing to two more in 2027." [EAM-FUEL]
- "($1 = 54.1000 Egyptian pounds)" [R-FUEL]

**Why it matters for Egypt shippers (analysis).** Record reserves plus the IMF tranche mean the pound enters the MPC from a position of relative strength, at about 54. A Fed hike and November's inflation overshoot together make a CBE hike on 17 December a live possibility. That would raise the cost of financing imports and of carrying stock in bonded warehouses. Quote EGP for short validity and invoice USD-based freight in USD.

**Status: PARTIAL.** Reserves, rates and the MPC date are VERIFIED (EnterpriseAM citing CBE data). **No CBE or bank USD/EGP rate was read.** The 54.10 and 53.96 figures are Reuters conversion rates, and 54.24 is an aggregator mid-rate. Label them as such.

---

## 5. Customs: ACID waiver for transit cargo extended to 8 December 2027; Nafeza to add live sea-cargo tracking; bilingual advance rulings pilot

**What changed since last week.** Last week: "no customs, ACI or Nafeza decree found". This week the Egyptian Customs Authority (ECA) issued a new transit circular and announced two Nafeza and website features.

**Summary.**
- **ACID transit waiver (ECA statement of Sat 5 Dec, via EnterpriseAM, 7 Dec).**
  - Transit cargo from **any country** can keep moving through Egyptian ports without an ACID number until **8 December 2027**.
  - The waiver started in March for Gulf-bound cargo via Nuweiba, Ain Sokhna and Safaga, and was extended in June to several East African countries.
  - Conditions are unchanged: both importer and exporter must be foreign, and shipping documents must show a final destination outside Egypt.
  - The new circular replaces the four transit circulars issued this year. Guarantees, inspections, electronic seals and no-tampering certificates carry over.
  - A WebSearch result names it Procedures Circular No. 19 of 2026. That number was **not** read on a fetched page.
- **Nafeza live tracking (ECA statement via EnterpriseAM, 7 Dec).** Importers will "soon" be able to follow sea cargo live on Nafeza, from the export port until clearance starts in Egypt: vessel position, ETA and schedule changes. No launch date was given.
- **Advance rulings.** Customs is piloting a bilingual advance-rulings service on its website, giving classification and rules-of-origin decisions before import. EnterpriseAM puts national release times at about 5.8 days in August against a two-day target (its September reporting).

**Key figures**
- ACID transit waiver: to 8 Dec 2027; applies to all origins.
- Clearance time: about 5.8 days (August 2026) against a 2-day target.

**Date:** ECA statement Sat 5 Dec 2026; reported Mon 7 Dec 2026.

**Sources**
- EnterpriseAM Egypt, "Customs Authority extends its ACID waiver for transit cargo until December 2027", 7 Dec 2026. https://enterpriseam.com/egypt/2026/12/07/customs-authority-extends-its-acid-waiver-for-transit-cargo-until-december-2027/ (raw: `eam/eam_eg2.json`) [EAM-ACID]
- EnterpriseAM Egypt, "Importers will soon track their sea cargo live on Nafeza", 7 Dec 2026. https://enterpriseam.com/egypt/2026/12/07/importers-will-soon-track-their-sea-cargo-live-on-nafeza/ (raw: `eam/eam_eg2.json`) [EAM-NAF]

**Verbatim quotes**
- "Transit cargo from any country can keep moving through Egyptian ports without an Advance Cargo Information Declaration (ACID) number until 8 December 2027, the Egyptian Customs Authority said in a statement on Saturday." [EAM-ACID]
- "to qualify, both the importer and the exporter must be foreign, and the shipping documents must show a final destination outside Egypt." [EAM-ACID]
- "Importers will soon be able to follow their sea cargo live on Nafeza, from the moment it leaves the export port until clearance starts in Egypt" [EAM-NAF]

**Why it matters for Egypt shippers (analysis).** Agents moving transit cargo (Gulf-bound via Sokhna, Safaga or Nuweiba; East Africa; and now any origin) have a full year of certainty on the ACID exemption. Egypt land-bridge routings to Saudi Arabia, Jordan and the Gulf can be offered on longer contracts. Live Nafeza tracking, when it launches, will make vessel ETAs visible to importers directly. Forwarders should expect clients to compare carrier ETAs against Nafeza. Advance rulings are useful before first-time imports of new HS codes.

**Status: VERIFIED** as reported by EnterpriseAM from ECA statements. The circular text was not read (customs.gov.eg and nafeza.gov.eg refused last week). The circular number is unverified.

---

## 6. Customs valuation: court throws out about EGP 1 bn in royalty-based customs claims against a multinational (non-final)

**What changed since last week.** New.

**Summary.**
- **Ruling (law firm statement via EnterpriseAM, 8 Dec).** On 27 November the Administrative Judiciary Court (29th Circuit) cleared an unnamed multinational food and beverage manufacturer of about EGP 1 bn in Customs Authority claims. Customs had added the foreign trademark royalties the company pays to the customs value of its imported raw materials. The firm is ADSERO – Ragy Soliman & Partners. The court found:
  - Customs "forfeits its right to reassess the customs value" once goods are released
  - there was no link between the royalties (paid on finished goods made in Egypt) and the imported "standard, non-patented raw materials"
- **Not final.** Customs can appeal to the Supreme Administrative Court; an Appeals Screening Circuit decides first. Former customs official Badawy Ibrahim says a ruling applies only to the company concerned and cannot be enforced for later periods.
- **The wider problem.**
  - Customs issued similar retroactive claims to other multinationals, and some settled
  - Collection has been suspended since 2021, but the bills remain as outstanding debts
  - Customs treats an unanswered royalty question on the value declaration form as "fraud and deception". Ibrahim says this contradicts the Customs Valuation Agreement and the Customs Law, and it has been used to deny free-trade (Gafta, EU, Agadir) preferential rates.

**Key figures**
- Claim: about EGP 1 bn. Ruling dated 27 Nov 2026; reported 8 Dec 2026. Collection suspended since 2021.

**Date:** 8 Dec 2026 (reported).

**Sources**
- EnterpriseAM Egypt, "A non-final court ruling against EGP 1 bn in Customs royalty claims could help other multinationals that manufacture here", 8 Dec 2026. https://enterpriseam.com/egypt/2026/12/08/a-non-final-court-ruling-against-egp-1-bn-in-customs-royalty-claims-could-help-other-multinationals-that-manufacture-here/ (raw: `eam/eam_eg.json`) [EAM-ROY]

**Verbatim quotes**
- "The court found that Customs lost its right to revalue the goods once it released them" [EAM-ROY]
- "The fraud charge rests on one question on the value declaration form, where importers or their clearing agents have to state whether the company pays royalties abroad" [EAM-ROY]

**Why it matters for Egypt shippers (analysis).** Clearing agents should make sure the royalty question on the value declaration is always answered. An unanswered box is what Customs has used to allege fraud and to strip free-trade preferences after clearance. Manufacturers importing inputs under licence agreements should keep the evidence that royalties relate to locally made products, not to the imported goods.

**Status: VERIFIED** as reported by EnterpriseAM. Based on a law-firm statement; Customs did not comment. The ruling is non-final.

---

## 7. Sokhna port: President inaugurates the upgraded port and Red Sea Container Terminal on 7 December; rail link to the high-speed line; two new national-fleet vessels

**What changed since last week.** New. Last week's Red Sea network item (Issue 004, item 7) covered services into Sokhna. This week the port's development project was formally inaugurated.

**Summary.**
- **Inauguration (Presidency release via Zawya, 7 Dec; DNE via Zawya, 8 Dec).**
  - President El-Sisi inaugurated the Sokhna Port development project. Speeches came from SCZone chairman "Mr. Sheikhon" (Mostafa Sheikhoun per EnterpriseAM), Hutchison Ports Group MD Eric Ip and Transport Minister Kamel El-Wazir.
  - The President met the CEOs of Hutchison Ports, COSCO and CMA CGM Egypt.
  - He toured the **Red Sea Container Terminal** (operations and crane control) and was briefed on "the new railway network and its connection to the High-Speed Electric Train inside the port".
  - The flag was raised on two vessels, **Wadi Al-Nile and Wadi Al-Qamar**, "signaling their official entry into the maritime transport fleet". He was also briefed on the Egyptian Ports Marine Terminal and a regasification vessel.
- **Statements.**
  - Investments to make Egypt a trade and logistics hub exceed EGP 2 trillion (Presidency)
  - Sokhna "does not mark the end of the road"; there is room for services and maintenance for the "23,000 to 24,000 vessels" transiting Suez
  - The Taba–Arish axis in Sinai is among "the most vital corridors", alongside grain silos and strategic storage
- **No capacity figures** (TEU, berth length, draught) were given in either fetched article. The DNE headline says "Egypt invests $37bln in transport infrastructure", but that figure does not appear in the article body.

**Key figures**
- Hub investment cited: more than EGP 2 trillion. Two vessels added to the national fleet: Wadi Al-Nile, Wadi Al-Qamar.

**Date:** 7 Dec 2026.

**Sources**
- Zawya (Presidency press release), "Egypt: President El-Sisi Witnesses the Inauguration of Sokhna Port Development Project", 7 Dec 2026. https://www.zawya.com/en/press-release/africa-press-releases/egypt-president-el-sisi-witnesses-the-inauguration-of-sokhna-port-development-project-2856953 (raw: `zw/egypt-president-el-sisi-witnesses-…-2856953.html`) [PRES-SOK]
- Zawya / Daily News Egypt, "Al-Sisi inaugurates upgraded Sokhna Port as Egypt invests $37bln in transport infrastructure", 8 Dec 2026. https://www.zawya.com/en/business/construction/al-sisi-inaugurates-upgraded-sokhna-port-as-egypt-invests-37bln-in-transport-infrastructure-2857259 (raw: `zw/al-sisi-inaugurates-…-2857259.html`) [DNE-SOK]

**Verbatim quotes**
- "The President then proceeded to the Red Sea Container Terminal, where he was briefed by the Minister of Transport on the port's main components, and by terminal specialists on the operations sector and the terminal's crane control system." [PRES-SOK]
- "During his visit, Al-Sisi toured the Red Sea Container Terminal, where he reviewed its operational systems and crane controls and received a briefing on the new railway network connecting the port to Egypt's high-speed electric railway system." [DNE-SOK]

**Why it matters for Egypt shippers (analysis).** Sokhna is now formally open as Egypt's main Red Sea container gateway, with Hutchison, COSCO and CMA CGM as named partners and a rail connection to the high-speed line. That gives a future rail option Sokhna–Cairo–Alexandria beside trucking, just as diesel costs rise (item 1). Sokhna's Jeddah relay links (Issue 004, item 7) now feed an upgraded terminal. Ask carriers for Sokhna terminal handling and free-time terms in 2027 contracts.

**Status: VERIFIED** (event and statements). **Not verified:** the USD 37 bn figure (headline only), and terminal capacity or start-of-operations dates. The rail link's operating date was not given.

---

## 8. Suez traffic and Asia–Med rates: Drewry counts a one-year record of 68 containership transits in the week to 6 December; Maersk/Hapag complete Gemini's Asia–Europe return; Shanghai–Genoa spot at USD 5,793/40'

**What changed since last week.**
- Last week's canal data was the SCA's full-month November (1,550 transits, USD 780 mn). The SCA site is blocked this week, so no new SCA figure was read.
- New: Drewry's weekly count.
- Maersk confirms the Gemini Asia–Europe network has fully switched to Suez. Last week only Hapag-Lloyd's Q1 2027 timetable was available.
- Spot Shanghai–Genoa moved from USD 4,802 (26 Nov, Issue 004) to USD 5,577 (3 Dec) and USD 5,793 (10 Dec).

**Summary.**
- **Drewry Red Sea Diversion Tracker (via HSN, 9 Dec).**
  - Week ended 6 December: 68 containerships transited Suez in either direction, a one-year record and +162% y-o-y
  - Latest three weeks: an average of 62 a week (+15% on the previous three weeks)
  - Cape of Good Hope transits fell to 110 over the same three weeks (−20%)
- **Maersk Europe market update (via HSN, 8 Dec).** "Maersk and Hapag-Lloyd announced that the AE1, AE2, and AE3 Gemini services will now sail via the Suez Canal". This completes "the Suez transition for our Asia-Europe network". No dates per service were given on the fetched page.
- **Clarksons (Bloomberg via gCaptain, 9 Dec).** More than 300 containerships have returned to Red Sea routes. The global fleet is expected to grow 9.6% in 2027. DNB Carnegie's Jorgen Lian calls it "probably the worst fundamentally oversupplied shipping market that has probably ever been seen".
- **Spot rates (Drewry WCI via HSN):**
  - 3 Dec: Shanghai–Genoa +16% to USD 5,577/40'; Shanghai–Rotterdam +15% to USD 3,994
  - 10 Dec: Shanghai–Genoa +4% to **USD 5,793/40'**; Shanghai–Rotterdam +6% to USD 4,244; WCI composite USD 4,358
  - Drewry says carriers are pushing FAK rises in mid-December before contract season and the pre-CNY surge. The main risk from the faster Suez return is bunching of arrivals at European ports, as Suez and Cape routings overlap. Drewry "expects rates to rise further in the coming weeks."
- **Rebates.** No new SCA rebate circular was found. The SCA site was blocked.

**Key figures**
- Suez containership transits: 68 (week to 6 Dec, +162% y-o-y); 3-week average 62. Cape: 110 over 3 weeks (−20%).
- WCI 10 Dec: Shanghai–Genoa USD 5,793/40'; Shanghai–Rotterdam USD 4,244. The Med premium over North Europe is about USD 1,549 (derived).
- Containership fleet growth 2027: 9.6% (Clarksons).

**Date:** 8–12 Dec 2026 (publications); Drewry data to 6 Dec and 10 Dec.

**Sources**
- Hellenic Shipping News (Drewry), "Drewry: Suez Canal Crossings on the Rise", 9 Dec 2026. https://www.hellenicshippingnews.com/drewry-suez-canal-crossings-on-the-rise/ (raw: `misc/hsn*.json`) [DRW-SUEZ]
- Hellenic Shipping News (Maersk), "Maersk Europe Market Update December 2026", 8 Dec 2026. https://www.hellenicshippingnews.com/maersk-europe-market-update-december-2026/ (raw: `misc/hsn*.json`) [MSK-EU]
- gCaptain (Bloomberg), "Container Shipping Windfall Year Set to Give Way to Vessel Glut", 9 Dec 2026. https://gcaptain.com/container-shipping-windfall-year-set-to-give-way-to-vessel-glut/ (raw: `gc/gc1.json`) [GC-GLUT]
- Hellenic Shipping News (Drewry), "Drewry: World Container Index Up 7%", 7 Dec 2026. https://www.hellenicshippingnews.com/drewry-world-container-index-up-7/ (raw: `misc/hsn*.json`) [DRW-WCI1]
- Hellenic Shipping News (Drewry), "Drewry: World Container Index Slightly Higher Last Week", 12 Dec 2026. https://www.hellenicshippingnews.com/drewry-world-container-index-slightly-higher-last-week/ (raw: `misc/hsn1.json`) [DRW-WCI2]

**Verbatim quotes**
- "During the week ended 6 Dec, a one-year record total of 68 containerships transited the Suez Canal (in either direction), up 162% when compared with the number in the same week of 2025" [DRW-SUEZ]
- "The announced changes to the three services complete the Suez transition for our Asia-Europe network" [MSK-EU]
- "rates from Shanghai to Genoa increased 4% to $5,793 per 40ft container." [DRW-WCI2]

**Why it matters for Egypt shippers (analysis).** Weekly Suez container transits are at their highest for a year, and the whole Gemini Asia–Europe network now runs past Port Said. In the short term, rates on Asia–Med are still rising (+20% in two weeks to Genoa, derived from 4,802 to 5,793), because carriers are pricing ahead of contract season and European ports are bunching. The 2027 glut (+9.6% fleet) is the medium-term relief. Egyptian importers negotiating 2027 Asia–Egypt contracts should push for short tenors or index-linked terms rather than locking in December's peak.

**Status: PARTIAL.** Drewry, Maersk and Clarksons data are VERIFIED. **No SCA December traffic, revenue or rebate data was read** (site behind Cloudflare). The Genoa figure is a proxy for East Med; Drewry publishes no Egypt port pair on the fetched page.

---

## 9. SCZone and port-side industry: USD 1.4 bn in Sokhna contracts led by Sailun's USD 1 bn second tyre plant (EU duties on Chinese tyres a factor); USD 500 mn phosphate fertiliser plant; Gargoub port plot for Italy's Irem

**What changed since last week.** Last week covered Jushi weighing USD 1.4 bn at Sokhna (still "weighing"; no update) and the East Port Said ship-waste contract. EnterpriseAM repeated the waste contract on 7 Dec with no new figures. These projects are new.

**Summary.**
- **Sokhna contracts, Wed 9 Dec (Cabinet via Reuters/Zawya and EnterpriseAM).** Three contracts worth about USD 1.4 bn were signed in the presence of PM Madbouly:
  - **Senro Tyre (Sailun Group):** USD 1 bn second tyre complex on about 850k m² in the TEDA zone, up to 24 mn tyres a year, about 3,000 jobs. Its first plant started production in October and targets 18 mn a year by June 2027, giving a combined 42 mn.
  - **Nantong Taihe Chemical:** USD 274 mn first phase of a 320k m² complex: caustic soda 100k t a year, the herbicide 2,4-D 50k t, phenoxy herbicides 10k t, methylphenol 3k t.
  - **Ecobat:** USD 120 mn, 100k m², prefabricated wall panels, 2 mn t in two phases.
- **EU duties angle (Reuters).** The EU imposed anti-subsidy duties of 23.89–24.01% on Chinese-made car, bus and light-lorry tyres on 4 December, on top of July's anti-dumping duties (revised to 0–27.99%). Chinese companies can avoid these by manufacturing in SCZone. EnterpriseAM notes that 42 mn tyres a year is more than four times Egypt's consumption, so "the output is for export".
- **Phosphate fertiliser (Oil Ministry via EnterpriseAM, 9 Dec).** MRMIA and Wadico signed a rock-supply agreement for a USD 500 mn Ain Sokhna plant. It will make 500k t a year of phosphate fertilisers from 2030. El Sewedy Capital is the developer and IFC the financing partner. Rock comes from El Shaghab near Edfu (Aswan).
- **Gargoub port (Transport Ministry via EnterpriseAM, 10 Dec).** Italy's Irem signed a 15-year usufruct with the Alexandria Port Authority for about 200k m² at Gargoub, about 83 km west of Marsa Matrouh. Planned activities include oil and gas pipeline systems, heavy steel structures, ship parts, and receiving, shipping and re-exporting metal units.

**Key figures**
- Sokhna: USD 1.4 bn (Senro USD 1 bn / 24 mn tyres; Nantong Taihe USD 274 mn; Ecobat USD 120 mn).
- EU anti-subsidy duty on Chinese tyres: 23.89–24.01% (from 4 Dec).
- Phosphate plant: USD 500 mn; 500k t a year from 2030. Gargoub: about 200k m², 15 years.

**Date:** 9–10 Dec 2026.

**Sources**
- Zawya (Reuters), "Egypt signs $1.4bln in Suez zone deals, led by Chinese tyre projects", 9 Dec 2026. https://www.zawya.com/en/business/industry/egypt-signs-1.4bln-in-suez-zone-deals-led-by-chinese-tyre-projects-2889676 (raw: `zw/egypt-signs-1.4bln-…-2889676.html`) [R-SCZ]
- EnterpriseAM Egypt, "Sokhna lands USD 1.4 bn in industrial investments, led by Sailun's second tire complex", 10 Dec 2026. https://enterpriseam.com/egypt/2026/12/10/sokhna-lands-usd-1-4-bn-in-industrial-investments-led-by-sailuns-second-tire-complex/ (raw: `eam/eam_eg.json`) [EAM-SCZ]
- EnterpriseAM Egypt, "Mining authority and Wadico sign rock supply deal for USD 500 mn Ain Sokhna fertilizer plant", 9 Dec 2026. https://enterpriseam.com/egypt/2026/12/09/mining-authority-and-wadico-sign-rock-supply-deal-for-usd-500-mn-ain-sokhna-fertilizer-plant/ (raw: `eam/eam_eg.json`) [EAM-PHOS]
- EnterpriseAM Egypt, "Credit Agricole Egypt lined up…" ("Industry heads to Gargoub" section), 10 Dec 2026. https://enterpriseam.com/egypt/2026/12/10/credit-agricole-egypt-lined-up-for-up-to-usd-8-5-mn-in-ebrd-green-finance/ (raw: `eam/eam_eg.json`) [EAM-GARG]

**Verbatim quotes**
- "For Chinese companies, manufactured there could avoid anti-subsidy duties the European Union has imposed." [R-SCZ] (sic)
- "Sailun's 42 mn tires a year is more than four times the roughly 10 mn Egypt consumed in FY 2021/22, when 15% were made here, so the output is for export." [EAM-SCZ]

**Why it matters for Egypt shippers (analysis).** Sokhna is becoming an export base for tyres (Sailun, ZC Rubber, Chaoyang, Prometeon in Alexandria), aimed at the EU now that Chinese-origin tyres face duties of about 24%. Expect large, steady export container volumes from Sokhna to the Med and Europe from 2027. Rules-of-origin documentation (EUR.1 under the EU Association Agreement) will be central. Project cargo and machinery imports for these plants come first. The Gargoub plot adds a heavy-lift and steel-structure site on the western North Coast.

**Status: VERIFIED.** The plants are contracted. Production dates beyond Sailun's first plant are not given.

---

## 10. Energy and SUMED: Saudi crude loading resumes at Sidi Kerir on 10 December after a 10-day halt; Dangote plans a 700k b/d refinery in Egypt; oil and gas import bill about USD 20 bn in January–August

**What changed since last week.** Last week covered the 2027 gas-supply planning and the Harmattan field. **New:** the Sidi Kerir pause and restart, the Dangote refinery plan, and import-bill data.

**Summary.**
- **Sidi Kerir / SUMED (Bloomberg via gCaptain, 11 Dec; EnterpriseAM, 13 Dec).**
  - No crude had loaded at Sidi Kerir since 30 November, and about 18 empty tankers were waiting at anchor.
  - One tanker finished loading on Thursday 10 December, carrying about 700k bbl to Trieste. Three more were moored by Friday morning, two of them VLCCs.
  - Saudi crude travels from Yanbu by tanker up the Red Sea to Ain Sokhna, then through SUMED (up to 2.5 mn b/d) to Sidi Kerir.
  - No cause for the pause was given.
- **Dangote (Reuters/CNBC Africa via EnterpriseAM and DNE/Zawya, 10 Dec).**
  - Dangote Group plans a 700k b/d refinery in Egypt as part of at least USD 68 bn of African investment by 2030.
  - No site, cost, timeline, crude supply or partner was given.
  - Egypt's eight main refineries total about 833k b/d (Egypt Oil & Gas, via EnterpriseAM).
  - Aliko Dangote met President El-Sisi on Sunday 6 December.
- **Import bill (EnterpriseAM, 9–10 Dec, its math from CAPMAS bulletins).**
  - Oil and gas imports came to nearly USD 20 bn in January–August, about USD 6 bn more than usual
  - US LNG received: 495.8 bcf in January–September, against 435.2 bcf in all of 2025
  - The gas import bill nearly doubled y-o-y in September

**Key figures**
- Sidi Kerir: no loadings from 30 Nov to 10 Dec; about 18 tankers waited. SUMED capacity: up to 2.5 mn b/d.
- Dangote Egypt refinery: 700k b/d (planned; no date).
- Oil and gas imports Jan–Aug 2026: about USD 20 bn. Fuel and gas cost 2026: USD 28 bn (Badawi; item 1).

**Date:** 6–13 Dec 2026.

**Sources**
- gCaptain (Bloomberg), "Oil Loading Resumes at Key Mediterranean Port for Saudi Crude", 11 Dec 2026. https://gcaptain.com/oil-loading-resumes-at-key-mediterranean-port-for-saudi-crude/ (raw: `gc/gc1.json`) [GC-SK]
- EnterpriseAM Egypt, [EAM-SK] (link in item 1).
- EnterpriseAM Egypt, [EAM-NETP] (Dangote section; link in item 3). [EAM-DAN]
- Zawya / Daily News Egypt, "Dangote plans 700,000-barrel-a-day refinery in Egypt", 10 Dec 2026. https://www.zawya.com/en/projects/energy/dangote-plans-700000-barrel-a-day-refinery-in-egypt-2900916 (raw: `zw/dangote-plans-…-2900916.html`) [DNE-DAN]
- EnterpriseAM Egypt, "As the war at sea drives up our energy bill, delayed solar plants may be our quickest relief", 9 Dec 2026. https://enterpriseam.com/egypt/2026/12/09/as-the-war-at-sea-drives-up-our-energy-bill-delayed-solar-plants-may-be-our-quickest-relief/ (raw: `eam/eam_eg.json`) [EAM-NRG]

**Verbatim quotes**
- "Until Thursday, there had been no crude loadings from Sidi Kerir since Nov. 30 and about 18 empty tankers were anchored near the terminal, the tracking data showed." [GC-SK]
- "The group did not give a location, cost or timeline for the Egyptian project." [DNE-DAN]

**Why it matters for Egypt shippers (analysis).** The SUMED corridor (Sokhna in, Sidi Kerir out) is now a key route for Saudi crude to Europe and Asia while Hormuz and Bab al-Mandab are dangerous. A 10-day halt shows how fragile it is. Tanker congestion at Sokhna and Sidi Kerir affects port and anchorage planning, not container flows directly. Dangote is a headline only, with no project cargo yet. The energy import bill is the main drain on FX, which links back to items 3 and 4.

**Status: VERIFIED** (Bloomberg tracking data via gCaptain and EnterpriseAM). The cause of the Sidi Kerir pause is not reported.

---

## 11. Trade data and exports: September deficit +42% y-o-y as gas imports surge 87.6%; chemicals and fertiliser exports top USD 11 bn; 2026 export figures due by end-December

**What changed since last week.** Last week covered garment exports and trade missions. New: CAPMAS September trade data and sector export figures.

**Summary.**
- **CAPMAS September (Arab Finance via Zawya, 8 Dec).**
  - The trade deficit widened 42% y-o-y
  - Imports +21.2% to USD 10.6 bn (from USD 8.8 bn), led by natural gas (+87.6%) and petroleum products (+37.8%)
  - Exports +5.6% to USD 5.3 bn (from USD 5.0 bn), helped by petroleum products (+89.2%), ready-made garments (+9.2%) and crude oil (+156.8%)
  - The deficit is about USD 5.3 bn (derived, 10.6 − 5.3). August's deficit was USD 6.4 bn (+29% y-o-y).
- **Chemicals and fertilisers (DNE via Zawya, 8 Dec).** Exports topped USD 11 bn so far this year (+33%), and are expected to exceed USD 12 bn by year-end (Chemical and Fertilisers Export Council).
- **Machinery (DNE via Zawya, 8 Dec).** Exports of industrial machinery and equipment reached USD 103 mn in January–October 2026; they were USD 160 mn in 2025 and USD 57 mn in 2022. A buyers' mission at Interpack MEA brought 35 buyers from 15 Arab and African countries. GOEIC chairman Essam El-Naggar said the Ministry of Investment and Foreign Trade will announce 2026 export figures **by end-December**.
- **Africa and Indian Ocean.**
  - Egypt and Mauritius signed an investment MoU on 9 Dec, are finalising a joint trade committee, and plan a business council (Arab Finance via Zawya)
  - The Egyptian–Iraqi Business Council and Kenya garment mission flagged last week: no update found

**Key figures**
- September 2026: imports USD 10.6 bn (+21.2%); exports USD 5.3 bn (+5.6%); deficit +42% y-o-y (about USD 5.3 bn, derived).
- Chemicals and fertiliser exports: more than USD 11 bn year to date (+33%); target USD 12 bn.
- Machinery exports: USD 103 mn (Jan–Oct 2026).

**Date:** 8–9 Dec 2026.

**Sources**
- Zawya / Arab Finance, "Egypt's trade deficit surges 42% YoY in September: CAPMAS", 8 Dec 2026. https://www.zawya.com/en/economy/egypts-trade-deficit-surges-42-yoy-in-september-capmas-2862121 (raw: `zw/egypts-trade-deficit-…-2862121.html`) [AF-TRD]
- Zawya / Daily News Egypt, "Egypt's chemical, fertiliser exports exceed $11bln, target $12bln by year-end", 8 Dec 2026. https://www.zawya.com/en/projects/egypts-chemical-fertiliser-exports-exceed-11bln-target-12bln-by-year-end-2857257 (raw: `zw/egypts-chemical-…-2857257.html`) [DNE-CHEM]
- Zawya / Daily News Egypt, "Egypt targets 15 markets through machinery, equipment buyers' mission", 8 Dec 2026. https://www.zawya.com/en/projects/egypt-targets-15-markets-through-machinery-equipment-buyers-mission-2857261 (raw: `zw/egypt-targets-15-…-2857261.html`) [DNE-MACH]
- Zawya / Arab Finance, "Egypt, Mauritius sign deal to boost cooperation in trade, capital market", 9 Dec 2026. https://www.zawya.com/en/economy/egypt-mauritius-sign-deal-to-boost-cooperation-in-trade-capital-market-2884803 (raw: `zw/egypt-mauritius-…-2884803.html`) [AF-MU]

**Verbatim quotes**
- "The country's imports rose by 21.2% YoY to $10.6 billion during the month, up from $8.8 billion." [AF-TRD]
- "Egypt's chemical and fertiliser exports have exceeded $11bn so far this year, with shipments expected to surpass $12bn by year-end" [DNE-CHEM]
- "The GOEIC chairperson said the Ministry of Investment and Foreign Trade is expected to announce Egypt's export divs by the end of December" [DNE-MACH] (sic: "divs")

**Why it matters for Egypt shippers (analysis).** Energy is driving the import surge, not general cargo, so container import volumes are not rising as fast as the headline import bill. On the export side, chemicals and fertilisers are the growth story (+33%). That is mostly bulk and bagged cargo, now exposed to the new gas prices from 16 December (item 1). Expect the full-year export figures in the last week of December.

**Status: VERIFIED** (CAPMAS via Arab Finance; council statements via DNE).

---

## 12. Red Sea security: Houthi strikes reach central Riyadh (Faisaliah Tower 6 Dec, Kingdom Tower 9 Dec, 13 injured); Farasan port pier hit; coalition launches a "decisive military response"; no Jeddah port damage reported

**What changed since last week.** Last week: a Houthi-claimed attack on Jeddah port (unconfirmed) and strikes on gas sites. This week:
- the campaign hit Riyadh landmarks, with confirmed injuries
- a Saudi Red Sea port pier was struck (Farasan, confirmed by the coalition)
- the coalition announced a new offensive

There is still no confirmation of damage at Jeddah.

**Summary.**
- **Farasan (Arab News via HSN, 6 Dec; event Sat 5 Dec).** The coalition said a Houthi ballistic missile hit the marine pier at Farasan port off Saudi Arabia's Red Sea coast, causing limited damage and no injuries. A power station on Farasan Island was also targeted. The coalition announced a "decisive military response" and told civilians to evacuate Yemen Oil Company's Al-Sabaha station in Sanaa.
- **Riyadh.**
  - A drone hit Faisaliah Tower on Sun 6 Dec, the fifth strike on a Riyadh office tower since November (Reuters via Zawya, 7 Dec)
  - A projectile damaged Kingdom Tower in the early hours of Wed 9 Dec, injuring 13 (Saudi Civil Defence, via Reuters/Zawya)
  - A Houthi drone hit a gas plant at Khamis Mushait on Tue 8 Dec (coalition, via Reuters/Zawya, 9 Dec)
- **Strategic context (Reuters).** "Hostilities have intensified since the Houthis captured strategic areas along Yemen's Red Sea coast in September and advanced towards the Bab el-Mandeb Strait". The 2022 truce has unravelled.
- **Commercial shipping.** No new Houthi attack on a merchant ship in the Red Sea was found in the window. No carrier suspension of Jeddah calls was found. US Treasury added sanctions on Houthi financial networks (HSN, 11 Dec, headline only, not used).

**Key figures**
- Kingdom Tower strike: 13 injured (9 Dec). Riyadh towers hit since November: six tall buildings (Reuters).
- Farasan port pier: hit by a ballistic missile; limited damage (coalition).

**Date:** 5–9 Dec 2026.

**Sources**
- Hellenic Shipping News (Arab News), "Coalition Launches Military Operation Against Houthis Amid Escalating Hostilities", 6 Dec 2026. https://www.hellenicshippingnews.com/coalition-launches-military-operation-against-houthis-amid-escalating-hostilities/ (raw: `misc/hsn5.json`) [AN-FAR]
- Zawya (Reuters), "Riyadh's iconic Faisaliah Tower struck by drone in Houthi attack", 7 Dec 2026. https://www.zawya.com/en/world/riyadhs-iconic-faisaliah-tower-struck-by-drone-in-houthi-attack-2825783 (raw: `zw/riyadhs-iconic-…-2825783.html`) [R-FAIS]
- Zawya (Reuters), "Saudi Kingdom Tower damaged, 13 injured in latest Houthi attack on a Riyadh landmark", 9 Dec 2026. https://www.zawya.com/en/world/saudi-kingdom-tower-damaged-13-injured-in-latest-houthi-attack-on-a-riyadh-landmark-2884394 (raw: `zw/saudi-kingdom-tower-…-2884394.html`) [R-KT]
- Zawya (Reuters), "Mideast Stocks: Most Gulf markets fall after Houthis attack Riyadh landmark", 9 Dec 2026. https://www.zawya.com/en/capital-markets/mideast-stocks-most-gulf-markets-fall-after-houthis-attack-riyadh-landmark-2895845 (raw: `zw/mideast-stocks-…-2895845.html`) [R-MS9]

**Verbatim quotes**
- "The marine pier at Farasan port off Saudi Arabia's Red Sea coast was attacked by Houthis with a ballistic missile, Major General Turki Al-Malki, the spokesperson for the coalition said." [AN-FAR]
- "Hostilities have intensified since the Houthis captured strategic areas along Yemen's Red Sea coast in September and advanced towards the Bab el-Mandeb Strait, a key global shipping route for Gulf oil producers." [R-KT]

**Why it matters for Egypt shippers (analysis).** A confirmed hit on a Saudi Red Sea port pier (Farasan) makes the threat to Jeddah, Sokhna's main relay partner, more concrete than last week's unconfirmed claim. Carriers have not changed Jeddah calls, and container transits through Suez are still rising (item 8). Shippers using Jeddah relays into Sokhna or Safaga should confirm war-risk clauses and keep a direct-call or Port Said relay alternative for January.

**Status: VERIFIED** for reported attacks and casualties. **Not verified:** any damage at Jeddah port.

---

## 13. Red Sea and Saudi networks: Maersk launches "Blue Nile" India–Jeddah (first sailing 6 January, no Egypt call); Saudi ports +23% in November as transshipment falls

**What changed since last week.** Last week's network item came mostly from Container News, which was unreachable this week. ESL/Wan Hai's mid-December IRC2/IRX start and the Folk slot charters could **not** be updated. Maersk Blue Nile and the Mawani November figures are new.

**Summary.**
- **Maersk Blue Nile (Maersk via HSN, 10 Dec).** A new direct weekly service links Nhava Sheva and Mundra with Jeddah. The first vessel, GSL Melina, sails Nhava Sheva 6 Jan 2027, Mundra 9 Jan and Jeddah 17 Jan, "subject to operational readiness". It targets rice and reefer cargo from India and petrochemicals from Saudi Arabia. No Egyptian call.
- **Saudi ports November (Mawani via EnterpriseAM Infrastructure, 10 Dec).**
  - Throughput rose 23% to 872.3k TEU (from 708.5k), while transshipment fell 11.8% to 180k TEU
  - Imports rose 18.9% to 294.9k TEU and exports 13.1% to 289.7k TEU
  - Vessel calls fell 7.4% to about 1.5k
  - Red Sea ports are now starting points for overland routes around Hormuz. DP World's Jeddah South Container Terminal handled a record 242.1k TEU in October.

**Key figures**
- Blue Nile: weekly; first sailing 6 Jan 2027 (Nhava Sheva).
- Saudi ports, November: 872.3k TEU (+23%); transshipment 180k TEU (−11.8%).

**Date:** 10 Dec 2026.

**Sources**
- Hellenic Shipping News (Maersk), "Maersk to strengthen India-Saudi Arabia trade connectivity with a new ocean service", 10 Dec 2026. https://www.hellenicshippingnews.com/maersk-to-strengthen-india-saudi-arabia-trade-connectivity-with-a-new-ocean-service/ (raw: `misc/hsn*.json`) [MSK-BN]
- EnterpriseAM Infrastructure, "Saudi ports handle 23% more containers in November as transshipment falls", 10 Dec 2026. https://enterpriseam.com/infrastructure/2026/12/10/saudi-ports-handle-23-more-containers-in-november-as-transshipment-falls/ (raw: `eam/eam_infra.json`) [EAM-MAW]

**Verbatim quotes**
- "The first vessel on this service will be the GSL Melina, with sailings from Nhava Sheva on 06 January 2027, from Mundra on 09 January 2027, and from Jeddah on 17 January 2027, subject to operational readiness." [MSK-BN]
- "Saudi Arabia's Red Sea ports have become starting points for overland routes that take cargo around Hormuz to the Gulf." [EAM-MAW]

**Why it matters for Egypt shippers (analysis).** More direct India–Jeddah capacity strengthens Jeddah as the Red Sea hub, and adds relay options for India–Egypt cargo through Jeddah into Sokhna. Falling Saudi transshipment while gateway volumes grow shows Saudi ports are being used for Saudi and overland-Gulf cargo, not relay. Egypt-origin cargo bound for the Gulf can use the same Jeddah–overland route, which complements the ACID transit waiver (item 5).

**Status: VERIFIED.** **Not updated:** ESL/Wan Hai IRC2/IRX start, Folk/Yang Ming/Arkas start dates, and Sokhna–Aden (Container News unreachable).

---

## 14. EU carbon rules: Parliament's ENVI committee adopts its ETS report (7 Dec) widening the neighbouring-transshipment-port list; the EP plenary vote slips to January–February; EU states fail to agree ETS reform

**What changed since last week.** Last week: Damietta and Abu Qir join the ETS neighbouring-transshipment list from 10 December (EnterpriseAM). This week the EU is debating **extending** that mechanism. No fetched page confirmed or reported on the 10 December implementation itself.

**Summary.**
- **ENVI report (FEPORT statement via HSN, 11 Dec).** On 7 December the European Parliament's ENVI committee adopted its report on the ETS revision.
  - It follows the Commission's proposal of criteria that allow the list of "neighbouring container transhipment ports" to be expanded.
  - It adds a "transhipment factor" with five fixed bands, and a full exemption once more than 60% of unloaded containers qualify as transshipment.
  - EU ports and T&E object that this could favour hub-and-spoke routings over direct EU calls.
- **Timing.** The EP has delayed its plenary vote on ETS reform to January or February (spokesperson, via HSN, 10 Dec, headline). EU countries also failed to agree changes to the carbon market after Italy, with Romania and Greece, rejected the plan (FT via EnterpriseAM, 13 Dec). That reform would have extended the ETS to 2040 and widened it to shipping and waste; talks restart in the new year.

**Key figures**
- ENVI adoption: 7 Dec 2026. Proposed full-exemption threshold: more than 60% transshipment of unloaded boxes (ENVI amendment).
- Damietta and Abu Qir listing effective 10 Dec 2026 (Issue 004; not re-verified).

**Date:** 7–13 Dec 2026.

**Sources**
- Hellenic Shipping News (FEPORT), "ETS Review: Port and maritime logistics sector stakeholders and NGO T&E call for meaningful action to prevent relay transhipment relocation…", 11 Dec 2026. https://www.hellenicshippingnews.com/ets-review-port-and-maritime-logistics-sector-stakeholders-and-ngo-te-call-for-meaningful-action-to-prevent-relay-transhipment-relocation-maintain-the-environmental-integrity-of-eu-ets-and-preserve/ (raw: `misc/hsn1.json`) [FEP-ETS]
- Hellenic Shipping News, "EU Parliament delays ETS reform vote to January or February: spokesperson", 10 Dec 2026. https://www.hellenicshippingnews.com/eu-parliament-delays-ets-reform-vote-to-january-or-february-spokesperson/ (raw: `misc/hsn*.json`; headline used) [HSN-ETS]
- EnterpriseAM Egypt, [EAM-SK] ("The big story abroad" section; link in item 1).

**Verbatim quotes**
- "On December 7, the ENVI Committee of the European Parliament adopted its report on the ETS revision. The text acknowledges the risk that ports face: shipping lines could relocate certain activities to non-EU ports to avoid ETS exposure." [FEP-ETS]
- "EU countries failed to agree on changes to Europe's carbon market following a late push against the measure by Italian Prime Minister Giorgia Meloni, who persuaded Romania and Greece to reject the plan" [EAM-SK]

**Why it matters for Egypt shippers (analysis).** Brussels is moving to list more non-EU transshipment hubs, which supports last week's expert view that more Egyptian ports (Alexandria, Dekheila) could follow. Nothing is decided before the January–February plenary. For now, Europe-bound cargo relayed at Damietta, Abu Qir or East Port Said carries the larger ETS charge. Ask carriers for the ETS line on post-10 December sailings.

**Status: PARTIAL.** The ENVI adoption and the delay are VERIFIED (FEPORT and HSN). **Not verified:** how carriers applied the Damietta and Abu Qir listing from 10 December, and the EU implementing act (eur-lex not tried; refused last week).

---

## 15. Hormuz and Gulf, for Egypt–Gulf cargo: six tankers attacked in four days; Gulf of Oman raised to SUBSTANTIAL; Qatari LNG carrier hit; Gulf oil exports back to 88% of the 2025 average

**What changed since last week.** Last week: IMO counted 151 incidents (to 3 Dec), with Hormuz traffic about 65% below pre-war. This week:
- attacks spread to the anchorages off Fujairah, Dibba and Khor Fakkan
- JMIC raised the Gulf of Oman to SUBSTANTIAL
- a Qatari Q-Max LNG carrier was hit
- Goldman says exports are recovering

**Summary.**
- **Gulf of Oman (gCaptain, 7 Dec).**
  - Five tankers were attacked off the UAE between Friday 4 and Sunday 6 Dec, and another in Hormuz on Mon 7 Dec
  - JMIC raised the Gulf of Oman to SUBSTANTIAL and keeps Hormuz at SEVERE
  - About 33 US-assisted transits a day on 3–5 Dec
  - One seafarer was reportedly killed (Nave Andromeda; not independently confirmed by gCaptain)
- **LNG.** The Qatari Q-Max Umm Slal was hit on Mon 7 Dec (Nakilat, via EnterpriseAM). Qatar blamed Iran (Reuters via Zawya, 9 Dec).
- **CENTCOM (gCaptain, 9 Dec).** About 4,500 commercial vessels have transited Hormuz under US protection; the period was not specified.
- **Exports (Goldman via Reuters/Zawya, 9 Dec).** Gulf oil exports in November were 88% of the 2025 daily average, at 20.4 mn b/d. The first week of December averaged 25.2 mn b/d.

**Key figures**
- 6 tankers attacked from 4 to 7 Dec. JMIC: Gulf of Oman SUBSTANTIAL; Hormuz SEVERE. About 33 US-assisted transits a day.
- Gulf oil exports: 20.4 mn b/d (November, 88% of the 2025 average).

**Date:** 4–9 Dec 2026.

**Sources**
- gCaptain, "Six Tankers Attacked in Four Days as U.S. Disables Blockade Runner and Loses F-16 Near Hormuz", 7 Dec 2026. https://gcaptain.com/six-tankers-attacked-in-four-days-as-u-s-disables-blockade-runner-and-loses-f-16-near-hormuz/ (raw: `gc/gc1.json`) [GC-6T]
- gCaptain, "CENTCOM Says 4,500 Ships Have Transited Hormuz Under U.S. Military Protection", 9 Dec 2026. https://gcaptain.com/centcom-says-4500-ships-have-transited-hormuz-under-u-s-military-protection/ (raw: `gc/gc1.json`) [GC-CENT]
- Zawya (Reuters), "Gulf oil exports adapting to shipping attacks, says Goldman Sachs", 9 Dec 2026. https://www.zawya.com/en/projects/energy/gulf-oil-exports-adapting-to-shipping-attacks-says-goldman-sachs-2884436 (raw: `zw/gulf-oil-exports-…-2884436.html`) [R-GS]
- EnterpriseAM Egypt, [EAM-NRG] (link in item 10). [R-MS9] (link in item 12).

**Verbatim quotes**
- "The Joint Maritime Information Center (JMIC) on Sunday raised its maritime threat assessment for the Gulf of Oman to SUBSTANTIAL, citing six Iranian attacks in the region over the preceding two weeks." [GC-6T]
- "Gulf oil exports last month were at 88% of their 2025 daily average, suggesting that shipping companies were adapting to attacks in the Strait of Hormuz" [R-GS]

**Why it matters for Egypt shippers (analysis).** The safe alternatives around Hormuz are narrowing: Fujairah and Khor Fakkan, used to bypass the strait, are now targets. Egypt–Gulf cargo is better routed via Jeddah or Dammam overland (item 13) or via Oman's Sohar and Salalah than by sea into the Gulf. Price war-risk accordingly.

**Status: VERIFIED.** Iranian attribution of attacks is per the sources cited.

---

## 16. Corridors south and west: Egypt–Sudan rail consultant "weeks" away; Greece–Egypt EEZ talks; Italy–Libya logistics tie-up; digital trucking (Winch) scales up

**What changed since last week.** New items. Last week's Iraq truck-entry and FTA talks have no update on fetched pages.

**Summary.**
- **Egypt–Sudan rail (Deputy Transport Minister Hossam El Din Mostafa to Al Borsa, via EnterpriseAM, 8 Dec).** Five all-Egyptian consortia are competing for the technical and feasibility studies. The selection is "weeks" away. Route alternatives run from Abu Simbel via Wadi Halfa to Abu Hamad. The studies are funded by a KWD 750k Kuwait Fund grant; construction cost and financing are to be determined.
- **Greece–Egypt EEZ (Reuters via Zawya, 8 Dec).** Greece will start technical talks with Egypt "in the coming months" to extend their 2020 EEZ eastwards and westwards, amid disputes with Türkiye and Libya.
- **Libya (Samawat via HSN, 8 Dec).** Libya's Samawat Maritime and Genoa's H.T. Agenzia Marittima are partnering for Italy–Libya logistics via Tripoli, Misurata and Benghazi. No Egypt link.
- **Trucking (DNE via Zawya, 9 Dec).** Digital freight platform Winch Logistics targets 15,000 trips a month, 20,000 drivers and 5,000 corporate clients by end-2027. It cites "mounting pressure from higher fuel, maintenance and operating costs".
- **Commercial vehicles (AMIC via EnterpriseAM, 9 Dec).** 25.3k trucks were sold in January–September (+26%), mostly pickups. Imported trucks rose 83.2%, against 19.7% for local assembly.

**Key figures**
- Egypt–Sudan rail study grant: KWD 750k. Winch target: 15,000 trips a month by end-2027. Trucks sold 9M 2026: 25.3k (+26%).

**Date:** 8–9 Dec 2026.

**Sources**
- EnterpriseAM Egypt, "The Treasury will take an automatic annual cut of Mostakbal Misr's development zone surplus…" ("The southern corridors" section), 8 Dec 2026. https://enterpriseam.com/egypt/2026/12/08/the-treasury-will-take-an-automatic-annual-cut-of-mostakbal-misrs-development-zone-surplus-and-sovereign-fund-returns/ (raw: `eam/eam_eg.json`) [EAM-SDN]
- Zawya (Reuters), "Greece to start talks on extending its EEZ with Egypt in coming months", 8 Dec 2026. https://www.zawya.com/en/economy/greece-to-start-talks-on-extending-its-eezwith-egypt-in-coming-months-greek-foreign-minister-2866235 (raw: `zw/greece-to-start-…-2866235.html`) [R-GR]
- Hellenic Shipping News, "Samawat and HT partner to offer full logistics services between Italy and Libya", 8 Dec 2026. https://www.hellenicshippingnews.com/samawat-and-ht-partner-to-offer-full-logistics-services-between-italy-and-libya/ (raw: `misc/hsn*.json`) [HSN-LY]
- Zawya / Daily News Egypt, "Egypt: Winch Logistics targets 15,000 monthly shipments, 20,000 drivers by end-2027", 9 Dec 2026. https://www.zawya.com/en/business/egypt-winch-logistics-targets-15000-monthly-shipments-20000-drivers-by-end-2027-2884361 (raw: `zw/egypt-winch-logistics-…-2884361.html`) [DNE-WIN]
- EnterpriseAM Egypt, "Egypt's bus and truck growth comes from the bottom of the range while investment goes to the top", 9 Dec 2026. https://enterpriseam.com/egypt/2026/12/09/egypts-bus-and-truck-growth-comes-from-the-bottom-of-the-range-while-investment-goes-to-the-top/ (raw: `eam/eam_eg.json`) [EAM-TRK]

**Verbatim quotes**
- "Egypt and Sudan are weeks from picking the consultant for their rail link, as five all-Egyptian engineering consortia are competing to conduct technical and feasibility studies for the railway" [EAM-SDN]
- "The company's expansion comes as Egypt's road freight market faces mounting pressure from higher fuel, maintenance and operating costs." [DNE-WIN]

**Why it matters for Egypt shippers (analysis).** The Egypt–Sudan rail link is years away, but it is moving from talk to studies. Road via Qustul/Argeen remains the only land route south. Digital truck platforms are growing as fuel costs rise. Use them for spot domestic capacity, but check insurance and liability terms.

**Status: VERIFIED** (statements and plans only).

---

## Also noted (verified, shorter)

- **AGL / Egytrans Nosco:** EnterpriseAM (7 Dec) repeated the ECA's unconditional clearance; no new facts. The MTO deadline of 21 Dec stands (Issue 004). Raw `eam/eam_eg2.json`.
- **Ras Shokeir 900 MW wind farm** signed USD 588 mn of financing on 9 Dec; first 300 MW to be commissioned in January 2028. Equipment imports via Red Sea ports continue. EnterpriseAM, 10 Dec (raw `eam/eam_eg.json`).
- **Mining:** the first 27 blocks under the open-sector system went to 11 companies (12 gold, 15 phosphate). One awardee ships phosphate from Sokhna, Adabiya and Damietta. EnterpriseAM, 9–10 Dec (raw `eam/eam_eg.json`).
- **Road safety:** EnterpriseAM's analysis (10 Dec) notes that a 2018 decree bars trucks over 5 t from the Ring Road from 6am to midnight, but fuel tankers are exempt. Speed limiters on heavy trucks and cameras in fuel tankers are under consideration. No new rule was issued. Raw `eam/eam_eg.json`.
- **EU anti-subsidy duties on Chinese tyres** (from 4 Dec): see item 9 (Reuters via Zawya).
- **EU Deforestation Regulation** applies from 30 Dec 2026 for large and medium operators. Relevant to Egyptian exporters of wood, coffee, cocoa, rubber and cattle products to the EU. Source: Maersk Europe update via HSN, 8 Dec [MSK-EU].
- **Potatoes:** retail prices hit EGP 40–50/kg in some markets because of a seasonal supply gap (Arab Finance via Zawya, 9 Dec). Watch for any export curbs; none was reported.

---

## Upcoming events (verified)

| Date | Event | Source (fetched) |
|---|---|---|
| 14–18 Dec 2026 | IMO Maritime Safety Committee (MSC 112) | HSN, 9 Dec (headline) |
| 15 Dec 2026 | IMF EFF expires (final reviews approved 11 Dec) | EnterpriseAM calendar, 13 Dec |
| 16 Dec 2026 | New industrial natural-gas prices take effect (USD 14 / 8.75 / 7.75 per mmbtu) | EnterpriseAM, 13 Dec |
| 17 Dec 2026 | CBE MPC (eighth and last meeting of 2026) | EnterpriseAM calendar, 13 Dec |
| 17 Dec 2026 | EGX short selling goes live | EnterpriseAM, 9 Dec |
| 17–20 Dec 2026 | Handling Expo, MacTech Egypt, Airtech Cairo, EIEC Cairo; EVs Electrify Egypt 17–19 Dec | EnterpriseAM calendar, 13 Dec |
| 21 Dec 2026 | Deadline for AGL's mandatory tender offer for Egytrans Nosco (Issue 004) | EnterpriseAM, 6 Dec |
| 24 Dec 2026 | Final 2027–2030 National Economic Transformation Programme unveiled at Cairo University (postponed from 12 Dec) | EnterpriseAM calendar, 13 Dec; Cabinet via EnterpriseAM, 10 Dec |
| By end-Dec 2026 | Ministry of Investment and Foreign Trade to announce 2026 export figures | GOEIC chairman via DNE/Zawya, 8 Dec |
| About 31 Dec 2026 | End of the 45-day nitrogen-fertiliser gas price arrangement from 16 Nov (derived) | EnterpriseAM, 7 Dec |
| 30 Dec 2026 | EU Deforestation Regulation applies (large and medium operators) | Maersk via HSN, 8 Dec |
| End-2026 | EU's first non-OECD waste-recipient list (scrap) due (Issue 004) | EnterpriseAM, 1 Dec |
| Dec 2026 to Mar 2027 | Northeast monsoon piracy season, Gulf of Aden (JMIC; Issue 004) | gCaptain, 30 Nov |
| 1 Jan 2027 | Private-sector minimum wage EGP 8.5k; EU baby-food contaminant limits | EnterpriseAM calendar, 13 Dec |
| 6 Jan 2027 | Maersk Blue Nile first sailing (Nhava Sheva; Jeddah 17 Jan) | Maersk via HSN, 10 Dec |
| 9–12 Jan 2027 | Afro Plast, EIEC Cairo | EnterpriseAM calendar, 13 Dec |
| Jan–Feb 2027 | European Parliament plenary vote on ETS reform | HSN, 10 Dec |
| 20 Jan – 7 Feb 2027 | Egypt hosts the African Games | EnterpriseAM calendar, 13 Dec |
| 23 Jan 2027 | Baghdad International Fair opens (Egypt participating; Issue 004) | Arab Finance via Zawya, 3 Dec |
| 29 Jan 2027 | EU MRLs for benomyl, carbendazim and thiophanate-methyl lowered | EnterpriseAM calendar, 13 Dec |
| 1–3 Feb 2027 | Agri Expo, CICC Cairo | EnterpriseAM calendar, 13 Dec |
| About 8 Feb 2027 | Ramadan expected to begin (moon sighting) | EnterpriseAM, 11 Dec |
| Q1 2027 | Hapag-Lloyd full Suez return (Issue 004); Saipem to drill three Burullus wells | Reuters via Zawya, 1 Dec; EnterpriseAM calendar |
| End-Mar 2027 | Next fuel pricing committee meeting | Reuters via Zawya, 10 Dec |
| 30 Mar – 1 Apr 2027 | EGYPES Egypt Energy Show | EnterpriseAM calendar, 13 Dec |
| Apr 2027 | Tenth of Ramadan dry port to begin operations | EnterpriseAM calendar, 13 Dec |
| 21 May 2027 | EU stops waste exports to non-OECD countries unless listed (Issue 004) | EnterpriseAM, 1 Dec |
| 8 Dec 2027 | End of the ACID waiver for transit cargo | EnterpriseAM, 7 Dec |

---

## Not verified / dropped

**Not verified (do not publish as fact):**
- **SCA December data, releases and rebates.** suezcanal.gov.eg is behind Cloudflare this week. No SCA weekly or December transit, revenue or rebate figure was read. WebSearch surfaced only the November figures already in Issue 004, on refused hosts (Ahram).
- **Official CBE or bank USD/EGP rate.** cbe.org.eg WAF. Only Reuters conversion rates (54.10 and 53.96 on 10 Dec) and an aggregator mid-rate (54.2422, 13 Dec) were read.
- **IMF press release itself** (imf.org refused). Board approval rests on EnterpriseAM quoting the statement.
- **"USD 37 bn in transport infrastructure"** in the DNE Sokhna headline: not in the article body. Also not read: terminal capacity, start date of the Sokhna port rail link.
- **Customs circular number** (Procedures Circular No. 19 of 2026 per a WebSearch snippet) and its text. Customs and Nafeza sites not reachable. No Nafeza live-tracking launch date.
- **Damietta and Abu Qir ETS listing in practice from 10 Dec:** no fetched page reported on carrier surcharges after the date.
- **Maersk AE1/AE2/AE3 individual Suez switch dates.** A Rio Times search snippet gave AE2 from 4 Dec, AE3 from 20 Dec and AE1 from 14 Jan 2027. Not fetched; the Maersk update read gives no dates.
- **ESL/Wan Hai IRC2/IRX mid-December start, Folk/Yang Ming/Arkas slot charter start dates, Sokhna–Aden service:** no update. Container News was unreachable.
- **Damage at Jeddah port** (Issue 004 claim): still unconfirmed. No carrier suspension found.
- **Cause of the Sidi Kerir loading halt** (30 Nov – 10 Dec): not reported.
- **Seatrade Maritime "Full Suez return for container carriers expected by Q1 2027"** (BIMCO): HTTP 403, not read.
- **Iraq FTA, truck entry and business council; Kenya garment mission** (Issue 004): no update found.
- **Export rebate (EDF) payouts or rules:** none found on fetched pages.

**Dropped (verified but not material for freight, or outside scope):**
- EGX short-selling broker approvals, Dsquares and Mo Group IPO plans, Mogamma El Tahrir financing, Amelia Hub/ISSC, the ECA chairman interview, Matouk Bassiouny AI, FRA valuation and real-estate fund rules, Treasury cut of Mostakbal Misr surpluses, Qalaa/ARC valuation, Telecom Egypt subsea cable (Sharm–Ras Ghareb), Alam El Roum golden licence (2% duty on machinery noted), Credit Agricole EBRD line, Cailora, the CBE cyber framework and post-quantum letter, lifestyle and sports content, the human-rights strategy meeting (Presidency, 12 Dec), the Egypt–Japan industrial talks (headline only), Saudi PIF logistics company (not read in detail), Jordan export and tourism data, Gulf aviation items, and Panama Canal and US port stories.
