# Research desk: Egypt and MEA region (Tue 22 December to Sun 27 December 2026)

Prepared Sunday 27 December 2026 for The Rockit Manifest, Issue 007 ("Voyage 007", dated Monday 28 December 2026).

**Baseline.** Last week's file (`newsletter/issues/2026-12-21/research/research_egypt.md`, Issue 006) is the baseline. Items from it are repeated only where something changed, and each such item says what changed. Material dated 22 December that Issue 006 already used (Egytrans delisting EGM, Russian Industrial Zone, CBAM default values, Gargoub, Winch) is not repeated.

**Method.** Stories were found through publisher WordPress JSON feeds (EnterpriseAM Egypt, Infrastructure, MENA+ and Saudi editions, including the Egypt edition's "Hardhat" and "Going Green" verticals; gCaptain; Hellenic Shipping News) and Zawya's own sitemaps on the `www` host (English December article sitemap and news sitemap). WebSearch was used only to locate pages; nothing below rests on a search snippet. Every figure was read on a page fetched with plain `curl -sL --max-time 30` through the environment proxy, and text was extracted with `python3 -I` (scripts kept in a separate folder: `/tmp/claude-0/s/864160072066/scratchpad/research_egypt_007/scripts/`). Raw files are in `/tmp/claude-0/s/864160072066/scratchpad/research_egypt_007/raw/`, and file names are given per item. Arithmetic of our own is marked "derived". No RTSL customer data is used.

## Hosts that did not work this week

- **suezcanal.gov.eg and cbe.org.eg: not retried** (Cloudflare and WAF blocks in Issues 004–006). The canal surcharge circulars (item 2) and the CBE exchange rate (item 4) are as reported by EnterpriseAM.
- **New this week, refused by the proxy (HTTP 403 at connect):**
  - `ent.news` (EnterpriseAM's document host). This blocked the **programme document itself** (item 1), the CBE rate sheet and the Customs Law text.
  - `www.cabinet.gov.eg` (Cabinet statement on the programme and the 23 December meeting).
  - `meobserver.news`, `www.wam.ae`, `www.riotimesonline.com` (found by search for the customs bill and the programme).
- **New this week, blocked by the sites themselves (Cloudflare "Just a moment", HTTP 403):** `splash247.com` and `theloadstar.com` WordPress JSON.
- **Not retried (refused or blocked in Issues 004–006):** bare `zawya.com`, imf.org, container-news.com, seatrade-maritime.com, english.ahram.org.eg, egypttoday.com, dailynewsegypt.com, arabfinance.com, sis.gov.eg, sczone.eg, customs.gov.eg, nafeza.gov.eg, goeic.gov.eg, capmas.gov.eg, mof.gov.eg, lloydslist.com, eur-lex.europa.eu, Egyptian bank sites. Daily News Egypt and Arab Finance were read through their Zawya syndication.
- **Thin coverage because of the holidays.** Hellenic Shipping News published nothing after 24 December, so **no Drewry World Container Index for 24 December** could be read. Zawya's sitemap had almost nothing dated 26–27 December. EnterpriseAM did not publish on Saturday 26 December.

**Sources that worked:** enterpriseam.com WordPress JSON: Egypt edition 22–27 Dec (`eam/eg1.json`, `eam/eg2.json`; text `eam/eg.txt`), Hardhat and Going Green verticals (`eam/hardhat.json`, `eam/goinggreen.json`; text `eam/hh.txt`, `eam/gg.txt`, `eam/gg15.txt`), Infrastructure (`eam/infra1.json`; text `eam/infra.txt`), MENA+ (`eam/menaplus.json`; text `eam/menaplus.txt`) and Saudi (`eam/ksa.json`; text `eam/ksa.txt`); www.zawya.com articles found through its sitemaps (`zw/en_dec.xml`, `zw/news.xml`; URL lists `zw/urls_dec.txt`, `zw/cand.txt`; articles `zw/*.html`; combined text `zw/zw_all.txt`); gcaptain.com JSON (`gc/gc1.json`; text `gc/gc.txt`); hellenicshippingnews.com JSON, three pages back to 22 Dec (`misc/hsn1.json`–`misc/hsn3.json`; text `misc/hsn.txt`); taxation-customs.ec.europa.eu CBAM pages (`misc/taxud_*.html`); open.er-api.com (FX aggregator only, item 4; raw `misc/erapi.json`).

**Context.** The government launched its post-IMF programme on Thursday 24 December (item 1). The Suez Canal Authority raised its surcharges from March 2027 (item 2). The war around Hormuz set another weekly record for ship attacks, and the Houthi–Saudi war continued on the Red Sea coast: a tanker was hit alongside the Jizan oil terminal on 20 December and missile debris killed two people in Riyadh (items 11 and 12). The week was otherwise quiet because of Christmas.

---

## 1. National Economic Transformation Programme 2027–2030 launched 24 December: 6.8% growth by FY2029/30, no new taxes, 19-law agenda, 14 investment zones; trade and customs detail not readable this week

**What changed since last week.** Last week the launch was **upcoming** (Issue 006, item 12 and events table). It happened on Thursday 24 December at Cairo University. The numbers below are new. The programme document itself could not be read (document host refused by the proxy), so **its trade, customs, export and port chapters are not verified** and are listed under "Not verified".

**Summary.**
- **Headline targets, end point June 2030 (programme document, via EnterpriseAM, 27 Dec).**
  - Real GDP growth 6.8% in FY2029/30, from 5.1%
  - Average inflation 5% (±2 pp), from 13.3%
  - Unemployment 5.5%, from 5.8%
  - Current-account deficit 2.1% of GDP, from 5.2%
  - Investment 19.6% of GDP, from 12.7%; private share of investment 67%, from 60.8%
  - Tax revenue 15.1% of GDP, from 13%, **with no new taxes**. Revenue is to come from a wider base: amendments to the VAT, income and property tax laws, fewer exemptions, a top-up tax on multinationals and a unified digital portal.
  - Interest payments 43.1% of revenues, from 67.8%; budget-sector debt 69.5% of GDP, from 81.9%
  - USD 78 bn cumulative net FDI over four years; 3 mn jobs in manufacturing, agriculture, tourism, ICT and energy
- **The figures differ between sources.** The Prime Minister's speech and the Cabinet statement (via WAM/Zawya, Arab Finance/Zawya and EnterpriseAM's 24 Dec afternoon edition) give "around 7%" growth, **inflation falling to 7%**, private share from **58%**, current-account deficit from 5.1% to 2.3%, tax from 13% to 15%, interest from 68% to 43%. EnterpriseAM's 27 Dec piece reads the document and gives the more precise set above (6.8%; inflation 5% ±2 pp). Arab Finance's report of the planning minister gives 6.8% growth but inflation "from 13.3% to 7%". **Use 6.8% for growth and flag the inflation target as reported two ways (5% ±2 pp or 7%).**
- **Growth drivers (Planning Minister Ahmed Rostom, via Arab Finance/Zawya, 25 Dec).** Manufacturing is to contribute 2.23 points of growth, telecoms and IT 0.76, tourism 0.72 and agriculture 0.41.
- **Investment zones (Investment and Foreign Trade Minister Mohamed Farid, via Arab Finance/Zawya, 25 Dec).** 14 new investment zones are to create more than 523,000 jobs over three years: nine run by government entities (about 47,000 jobs) and five larger ones run by private developers (about 476,000 jobs; studies being finalised). More than 70% of companies are in Cairo, Giza and Alexandria.
- **Logistics items in the programme (EnterpriseAM, 27 Dec).**
  - The Administrative Capital airport becomes a privately run **cargo airport and logistics city**. 11 airports are offered for private management; the state keeps ownership.
  - Local car output is to rise to 80k vehicles a year, with 10k electric vehicles introduced or swapped in.
  - Agriculture: 12.5 mn feddans in cultivation, from 10.5 mn; wheat self-sufficiency of 55–60%.
- **Governance.** Binding ceilings on public debt, external debt, sovereign guarantees and public investment; a **19-law legislative agenda**; progress reports every six months from the Planning Ministry and the Cabinet's information centre, with an independent advisory committee.
- **Debt rules.** Commercial issuance capped at USD 3–4 bn a year; at least 60% of new foreign borrowing on concessional or semi-concessional terms; budget-sector external debt cut by USD 1–2 bn a year.
- **Fuel.** The Prime Minister said there will be **no fuel price rise in January**; the pricing committee meets at the end of March (item 6).
- **IMF comment.** The Fund called the programme "an important roadmap for accelerating these reforms" (via EnterpriseAM).

**Key figures**
- Growth 6.8% by FY2029/30 (from 5.1%); investment 19.6% of GDP; private share 67%; tax 15.1% of GDP with no new taxes.
- 14 investment zones, 523,000 jobs; USD 78 bn net FDI over four years; 19 laws.
- Launch: Thu 24 Dec 2026. Public-sector minimum wage first rises 1 July 2027 (item 5).

**Date:** Launched Thu 24 Dec 2026; reported 24–27 Dec 2026.

**Sources**
- EnterpriseAM Egypt, "Gov't's post-IMF program: 6.8% growth by 2030, a EGP 15k wage floor and debt ceilings", 27 Dec 2026. https://enterpriseam.com/egypt/2026/12/27/govts-post-imf-program-6-8-growth-by-2030-a-egp-15k-wage-floor-and-debt-ceilings/ (raw: `eam/eg1.json`; text `eam/eg.txt`) [EAM-NETP]
- EnterpriseAM Egypt, "Egypt's post-IMF plan targets 7% growth by 2030" (afternoon edition), 24 Dec 2026. https://enterpriseam.com/egypt/2026/12/24/egypts-post-imf-plan-targets-7-growth-by-2030/ (raw: `eam/eg*.json`) [EAM-PM24]
- Zawya (WAM), "Egypt aims for 7% growth under transformation programme", 25 Dec 2026. https://www.zawya.com/en/economy/egypt-aims-for-7-growth-under-transformation-programme-3229373 (raw: `zw/egypt-aims-for-7-growth-under-transformation-programme-3229373.html`) [WAM-NETP]
- Zawya (Arab Finance), "Egypt plans 14 investment zones to create 523,000 jobs", 25 Dec 2026. https://www.zawya.com/en/business/egypt-plans-14-investment-zones-to-create-523000-jobs-3219085 (raw: `zw/egypt-plans-14-investment-zones-to-create-523000-jobs-3219085.html`) [AF-ZONES]
- Zawya (Arab Finance), "Egypt aims to raise minimum government wage to $278.42 by FY2029/30", 25 Dec 2026. https://www.zawya.com/en/economy/egypt-aims-to-raise-minimum-government-wage-to-278.42-by-fy202930-3212074 (raw: `zw/egypt-aims-to-raise-minimum-government-wage-to-278.42-by-fy202930-3212074.html`) [AF-ROSTOM]
- Zawya (Arab Finance), "Egypt outlines minimum wage increase mechanisms from July 1; eyes 7% economic growth by 2030", 25 Dec 2026. https://www.zawya.com/en/economy/egypt-outlines-minimum-wage-increase-mechanisms-from-july-1-eyes-7-economic-growth-by-2030-3204952 (raw: `zw/egypt-outlines-minimum-wage-increase-mechanisms-from-july-1-eyes-7-economic-growth-by-2030-3204952.html`) [AF-PM]
- Zawya (Daily News Egypt), "Egypt's 2027-2030 Economic Transformation to focus on structural reforms, risk management", 24 Dec 2026. https://www.zawya.com/en/economy/egypts-2027-2030-economic-transformation-to-focus-on-structural-reforms-risk-management-3188386 (raw: `zw/egypts-2027-2030-economic-transformation-to-focus-on-structural-reforms-risk-management-3188386.html`) [DNE-NETP]

**Verbatim quotes**
- "Growth rises to 6.8% in FY2029/30 from 5.1%, average inflation falls to 5% (±2 percentage points) from 13.3%, unemployment edges down to 5.5% from 5.8% and the current-account deficit narrows to 2.1% of GDP from 5.2%." [EAM-NETP]
- "Airports: The Administrative Capital airport becomes a privately run cargo airport and logistics city, and 11 airports are offered for private management and operation; the state keeps ownership;" [EAM-NETP]
- "Other targets include reducing inflation from its current level of 13.5–14% to 7%, narrowing the current account deficit from 5.1% to 2.3%, and increasing tax revenues as a share of GDP from 13% to 15% without imposing new tax burdens." [WAM-NETP]
- "These projects are expected to create around 476,000 job opportunities throughout their development and operational phases over the next three years." [AF-ZONES]

**Why it matters for Egypt shippers (analysis).** This is now the government's reform scorecard in place of the IMF's. For cargo owners the practical points are: no new taxes are promised; fuel prices hold in January; the growth plan leans on manufacturing and private investment (which means machinery and input imports); and a cargo airport and 14 investment zones are on the list. What the programme says on customs, exports and ports is **not confirmed on any page we could read**, so do not quote trade measures from it yet. The 19 laws include the customs bill in item 3.

**Status: VERIFIED** as reported by EnterpriseAM (programme document and speeches), WAM, Arab Finance and DNE. **Not read:** the programme document and the Cabinet statement (hosts refused). **Inflation target reported two ways** (5% ±2 pp or 7%); growth "6.8%" in the document, "around 7%" in the speech.

---

## 2. Suez Canal: surcharges rise from 15 March 2027 (container ships to 17%, loaded crude tankers to 47%); SCA expects USD 6.4 bn for 2026; Hapag-Lloyd aims for 100% Suez by end-Q1; no Drewry index this week

**What changed since last week.** Last week: "No new SCA rebate or 2027 tariff circular was found" (Issue 006, item 2). **Twelve SCA circulars dated 23 December raise the temporary surcharges from 15 March 2027.** Also new: the chairman's USD 6.4 bn full-year forecast (17 Dec), and carrier statements on the pace of return. No new SCA traffic figure after 1–15 December was found.

**Summary.**
- **Surcharges (12 SCA circulars dated 23 Dec, via EnterpriseAM, 27 Dec).** The temporary surcharge, charged on top of the normal toll, rises from **15 March 2027**:
  - **Container ships: 17%**, charged on total transit dues, which include the fee for containers stacked on deck. This is 5 points more, so the present rate is 12% (derived).
  - Dry bulk: 27%
  - Loaded crude and refined-product tankers: 47%; empty: 37%
  - LPG and chemical tankers: 42%; LNG carriers: 29%
  - Most other vessels: 31%, including car carriers heading north; car carriers heading south: 17%
  - Oil, gas and chemical tankers pay 10 points more; every other type 5 points more.
  - The SCA says the increase is temporary and can be amended or cancelled.
- **Effect on total dues.** A loaded crude tanker goes from 137% to 147% of the toll, about 7.3% more (EnterpriseAM's math). A container ship goes from 112% to 117% of dues, about 4.5% more (derived).
- **Revenue.** Chairman Osama Rabie told lawmakers on 17 December he expects **USD 6.4 bn for 2026**. November was USD 780 mn, up 105% y-o-y (SCA, 3 Dec, via EnterpriseAM). The 1–15 December figure (USD 373 mn, 726 vessels) is unchanged from Issue 006.
- **Carriers.**
  - Hapag-Lloyd's CEO said in November the line expects to push its return to Suez "to 100% by the end of Q1 2027"; the return frees the equivalent of 10 new ships (S&P Global via HSN, 22 Dec).
  - Maersk's CEO said in November the company has resumed more than two-thirds of its pre-attack Suez transits (same source). Maersk told the SCA it hopes to have all services back by March 2027 (EnterpriseAM).
- **Rates and capacity outlook.**
  - Platts Container Index: USD 6,783/FEU on 14 December, more than three times a year earlier, down from a record USD 8,024 on 17 September (S&P Global via HSN, 22 Dec).
  - The order book is 40.7% of the existing fleet, with capacity set to grow about 10% in 2027 (S&P Global). Clarksons expects 9.6% fleet growth and BIMCO about 9%; Xeneta expects spot rates to fall about 30% in 2027 but contract rates only about 5% (Wolfgang Lehmacher, via EnterpriseAM Infrastructure, 24 Dec).
  - **Drewry WCI for 24 December was not found** (HSN stopped publishing on 24 December). The last reading is 17 December: Shanghai–Genoa USD 6,670/40' (Issue 006).

**Key figures**
- From 15 Mar 2027: container ships 17% (from 12%, derived); dry bulk 27%; loaded crude/product tankers 47%; LNG 29%.
- SCA 2026 forecast: USD 6.4 bn. November: USD 780 mn (+105%).
- Platts Container Index USD 6,783/FEU (14 Dec). 2027 forecast: spot −30%, contract −5% (Xeneta, via Lehmacher).

**Date:** Circulars dated 23 Dec 2026; reported 27 Dec. Carrier and index statements reported 22–24 Dec.

**Sources**
- EnterpriseAM Egypt, "Suez Canal raises temporary surcharges on 12 vessel classes from 15 March 2027", 27 Dec 2026. https://enterpriseam.com/egypt/2026/12/27/suez-canal-raises-temporary-surcharges-on-12-vessel-classes-from-15-march-2027/ (raw: `eam/eg1.json`) [EAM-SCA]
- EnterpriseAM Egypt (Hardhat), "Sokhna can now take 11 mn TEU a year, but 12.9 km of its quays still awaits operators", 23 Dec 2026. https://enterpriseam.com/egypt/hardhats/sokhna-can-now-take-11-mn-teu-a-year-but-12-9-km-of-its-quays-still-awaits-operators/ (raw: `eam/hardhat.json`; text `eam/hh.txt`) [EAM-HH]
- Hellenic Shipping News (S&P Global), "Overcapacity looms for global container shipping in 2027", 22 Dec 2026. https://www.hellenicshippingnews.com/overcapacity-looms-for-global-container-shipping-in-2027/ (raw: `misc/hsn*.json`) [SPG-CAP]
- EnterpriseAM Infrastructure, "Gulf shipping services will take up to six months to rebuild once Hormuz reopens, says Wolfgang Lehmacher", 24 Dec 2026. https://enterpriseam.com/infrastructure/2026/12/24/gulf-shipping-services-will-take-up-to-six-months-to-rebuild-once-hormuz-reopens-says-wolfgang-lehmacher/ (raw: `eam/infra1.json`) [EAI-LEH]

**Verbatim quotes**
- "The Suez Canal Authority (SCA) is raising its temporary surcharges on 12 vessel classes from 15 March, with oil, gas, and chemical tankers paying 10 percentage points more, and every other type 5, according to 12 SCA circulars dated 23 December." [EAM-SCA]
- "The 5pp club: dry bulk moves to 27%, containerships to 17%, charged on their total transit dues, which include the fee for containers stacked on deck, and most other vessels to 31%, among them car carriers heading north; car carriers heading south go to 17%." [EAM-SCA]
- "Chairman Osama Rabie told lawmakers on 17 December he expects USD 6.4 bn for 2026." [EAM-SCA]
- "Habben Jansen said the carrier expects to push its return to the Suez to 100% by the end of Q1 2027." [SPG-CAP]
- "Xeneta expects spot rates to fall about 30% but contract rates only about 5%, which gives shippers room to push." [EAI-LEH]

**Why it matters for Egypt shippers (analysis).** The canal is raising its price as the lines come back. For a container ship the rise is about 4.5% of transit dues (derived), which carriers normally pass on in Suez surcharges; expect notices before 15 March. It does not change routing: Maersk and Hapag-Lloyd both aim to be fully back by the end of Q1. For 2027 contracts, the forecasts point one way: more ships (+9–10%), more Suez transits and lower spot rates. Importers should avoid locking December spot levels into long contracts.

**Status: VERIFIED** as reported by EnterpriseAM from the SCA circulars. **Not read:** the circulars themselves (SCA site blocked), so circular numbers are not available. The "12% today" container figure and the 4.5% effect are derived. No Drewry WCI for 24 Dec.

---

## 3. Customs: Cabinet approves Customs Law amendments on 23 December creating licensed centres for transit goods; Parliament debates the bill on Monday 28 December; no GOEIC, ACI or Nafeza change found

**What changed since last week.** New. Last week's customs item was GOEIC Decree 559 of 2026 (Issue 006, item 4). **No follow-up** to that decree, and no ACI or Nafeza notice or new import or export procedure for 1 January 2027, was found on any fetched page.

**Summary.**
- **The bill (Cabinet weekly meeting, Wed 23 Dec, via EnterpriseAM, 27 Dec).** Draft amendments to the Customs Law would let foreign companies **store and lightly process goods in Egypt before shipping them on**, in centres licensed by the finance minister.
  - The bill adds a separate regime for **transit goods**. Licensed centres could hold them inside or outside ports and re-export them as they are or after some operations.
  - Free zones (Investment Law) and temporary admission (Customs Law) already allow storage and processing; this is a new, third route.
- **Next step.** Parliament debates the bill on **Monday 28 December** (EnterpriseAM, citing Youm7).
- **Related tax instruction (ETA circular, via EnterpriseAM, 27 Dec).** Executive instructions 66 of 2026 bar tax offices from striking partial settlements with taxpayers who appealed. A settlement under Form 6 must cover every item in the appeal. This matters for the **31 December** deadline for tax-dispute settlement applications (Issue 006, item 12).
- **Nothing new found on:** GOEIC register (Decree 559), ACI/ACID, Nafeza live tracking, customs tariff changes, the export support programme, or any new procedure starting 1 January 2027.

**Key figures**
- Cabinet approval: Wed 23 Dec 2026. Parliamentary debate: Mon 28 Dec 2026.

**Date:** 23–27 Dec 2026.

**Sources**
- [EAM-SCA] (link in item 2), section "A change of customs". [EAM-CUS]
- EnterpriseAM Egypt, "FRA clears four non-banking financial firms to run e-KYC, contracting and record-keeping" (section "No half measures"), 27 Dec 2026. https://enterpriseam.com/egypt/2026/12/27/fra-clears-four-non-banking-financial-firms-to-run-e-kyc-contracting-and-record-keeping/ (raw: `eam/eg1.json`) [EAM-ETA]

**Verbatim quotes**
- "Foreign companies could store and lightly process goods here before shipping them on, in centers the finance minister licenses, under draft amendments to the customs law the cabinet approved in its weekly meeting on Wednesday." [EAM-CUS]
- "The bill adds a separate regime for transit goods, letting licensed centers hold them inside or outside ports and re-export them as they are or after some operations. Parliament debates the bill on Monday." [EAM-CUS]
- "Any settlement under Form 6 (Appeals) must now cover every item in the appeal petition, and only those items" [EAM-ETA]

**Why it matters for Egypt shippers (analysis).** If passed, the bill opens a transit-hub business that does not need a free-zone licence: regional distribution, relabelling, consolidation and light assembly of cargo that never enters the Egyptian market. That suits forwarders and 3PLs near Sokhna, Port Said and Alexandria. It also fits the ACID waiver for transit cargo that runs to December 2027 (Issue 005). It is still a bill: nothing changes until Parliament passes it and the finance minister issues licensing rules.

**Status: VERIFIED** as a Cabinet-approved **draft**, as reported by EnterpriseAM. **Not read:** the Cabinet statement and the bill text (hosts refused). Search results pointed to more detail (a new Article 25 bis; instalment payment of duty on production lines; higher fines), but those pages could not be fetched, so that detail is **not verified**.

---

## 4. The pound and the CBE: CBE rate EGP 53.98 per USD (sell), slightly stronger than last week; reserves USD 57.57 bn; remittances USD 42.5 bn in ten months; new CBE deputy governor; USD 750 mn dollar T-bill auction on 28 December

**What changed since last week.** Last week: CBE average market rate 54.20 sell on 17 December (Issue 006, item 1). This week the CBE rate quoted by EnterpriseAM moved between 53.89 and 54.00 and ended at **53.98**. New this week: the CBE board decree, remittances data, the T-bill auction and Deutsche Bank's scenarios. **No December inflation preview** beyond the IMF's "about 15%" was found; December CPI is due in January.

**Summary.**
- **CBE dollar rate (EnterpriseAM market table, "USD (CBE)").**
  - Tue 22 Dec edition: buy 53.87 / sell 54.00
  - Wed 23 Dec edition: 53.75 / 53.89
  - Thu 24 Dec edition: 53.85 / 53.99
  - Sun 27 Dec edition: **53.84 / 53.98** (CIB: 53.83 / 53.93)
  - Against 54.20 on 17 December, the pound is about 0.4% stronger (derived).
  - EnterpriseAM's year-end piece says "The CBE quoted 53.39 on 12 November and 53.93 on Thursday, 24 December". That differs by 5 piastres from its own market table (53.98 sell). Use the table, and call it "about 53.9–54.0".
  - ExchangeRate-API aggregator mid-rate: **53.878254**, last updated Sun 27 Dec 2026 00:02:31 UTC (aggregator, not a bank rate).
- **The year.** The pound slid from 46.83 on 15 February to a record 54.73 on 7 April; the CBE selling rate closed at 56.12 on 29 October, the day of the 100 bp hike (EnterpriseAM, 27 Dec).
- **Reserves and inflows.**
  - Reserves: **USD 57.57 bn** at end-November
  - Remittances: a record USD 42.5 bn in January–October (+25.4%, EnterpriseAM's math); October alone USD 4.4 bn (+20.2%); USD 47.3 bn in FY2025/26
  - Non-oil exports earned USD 37.3 bn in FY2025/26; the merchandise trade deficit widened to USD 64.8 bn; the current-account deficit was USD 22.5 bn
- **Outlook.** Deutsche Bank Research sees the current-account deficit near USD 30 bn (close to 7% of GDP) by end-2026 and gives three scenarios for the pound: 48 on a lasting agreement with Iran, beyond 60 on escalation, and a slow gain that "might struggle to break through 50" if the war simmers (via EnterpriseAM).
- **Inflation.** No new data. November urban inflation was 14.3%. The IMF sees about 15% by end-2026, falling to the CBE's 7% (±2 pp) target in Q4 2027.
- **CBE board (Official Gazette, via EnterpriseAM, 24 Dec; Arab Finance/Zawya, 24 Dec).** Mohamed Abou Moussa is the new deputy governor for monetary stability, for one year from 27 November 2026, replacing Rami Aboul Naga. The board is renewed for a year under Governor Hassan Abdalla.
- **Dollar borrowing (CBE via Reuters/Zawya, 24 Dec).** Egypt auctions USD 750 mn of one-year dollar T-bills on Monday 28 December, replacing USD 817 mn maturing at an average yield of 3.5%.
- **Bank trade lines.** Banque Misr signed a five-year, USD 500 mn loan with Africa Finance Corporation to lend to local businesses and **finance trade**. NBE raised more than USD 480 mn from African lenders (EnterpriseAM, 23–24 Dec).
- **Rates.** Unchanged: 20% deposit, 21% lending. Next MPC 28 January (Issue 006).

**Key figures**
- USD/EGP: 53.84 buy / 53.98 sell (CBE, as quoted by EnterpriseAM, 27 Dec edition); 53.8783 (aggregator, 27 Dec 00:02 UTC).
- Reserves USD 57.57 bn (end-Nov). Remittances USD 42.5 bn (10M 2026).
- Dollar T-bill auction: USD 750 mn, 28 Dec.

**Date:** 22–27 Dec 2026.

**Sources**
- EnterpriseAM Egypt, market tables in the 22, 23, 24 and 27 Dec editions, e.g. "Most investors think AI spending will peak by 2028, but Big Tech isn't signaling a slowdown", 27 Dec 2026. https://enterpriseam.com/egypt/2026/12/27/most-investors-think-ai-spending-will-peak-by-2028-but-big-tech-isnt-signaling-a-slowdown/ (raw: `eam/eg*.json`; text `eam/eg.txt`) [EAM-FX]
- EnterpriseAM Egypt, "Egypt sat out the war in 2026, and still paid in pounds, gas and a rate hike", 27 Dec 2026. https://enterpriseam.com/egypt/2026/12/27/egypt-sat-out-the-war-in-2026-and-still-paid-in-pounds-gas-and-a-rate-hike/ (raw: `eam/eg1.json`) [EAM-YEAR]
- EnterpriseAM Egypt, "Why the money Egyptians abroad send home is carrying the currency", 22 Dec 2026. https://enterpriseam.com/egypt/2026/12/22/why-the-money-egyptians-abroad-send-home-is-carrying-the-currency/ (raw: `eam/eg*.json`) [EAM-REM]
- EnterpriseAM Egypt, "Central bank gets new monetary stability deputy governor + Suzan El Gammal named CEO of Gas Regulatory Authority", 24 Dec 2026. https://enterpriseam.com/egypt/2026/12/24/central-bank-gets-new-monetary-stability-deputy-governor-suzan-el-gammal-named-ceo-of-gas-regulatory-authority/ (raw: `eam/eg*.json`) [EAM-CBE]
- Zawya (Arab Finance), "El-Sisi reconstitutes Central Bank of Egypt board for one-year term", 24 Dec 2026. https://www.zawya.com/en/economy/el-sisi-reconstitutes-central-bank-of-egypt-board-for-one-year-term-3197758 (raw: `zw/el-sisi-reconstitutes-central-bank-of-egypt-board-for-one-year-term-3197758.html`) [AF-CBE]
- Zawya (Reuters), "Egypt to auction $750mln in 1-year t-bills on December 28, central bank says", 24 Dec 2026. https://www.zawya.com/en/capital-markets/north-africa/egypt-to-auction-750mln-in-1-year-t-bills-on-december-28-central-bank-says-3208483 (raw: `zw/egypt-to-auction-750mln-in-1-year-t-bills-on-december-28-central-bank-says-3208483.html`) [R-TBILL]
- EnterpriseAM Egypt, "Employers and workers will pay more social insurance from January as the ceiling rises to EGP 19.3k" (section "Terms and conditions"), 23 Dec 2026. https://enterpriseam.com/egypt/2026/12/23/employers-and-workers-will-pay-more-social-insurance-from-january-as-the-ceiling-rises-to-egp-19-3k/ (raw: `eam/eg*.json`) [EAM-0223]
- ExchangeRate-API open endpoint, USD base, last update 27 Dec 2026 00:02:31 UTC. https://open.er-api.com/v6/latest/USD (raw: `misc/erapi.json`) [ERAPI]

**Verbatim quotes**
- "The CBE quoted 53.39 on 12 November and 53.93 on Thursday, 24 December (pdf)." [EAM-YEAR]
- "Reserves rose to USD 57.57 bn at the end of November, the CBE lifted its growth forecasts in August, GDP grew 5.1% in FY 2025/26 and 4.9% in the first quarter of this one, and remittances hit a record USD 47.3 bn." [EAM-YEAR]
- "Remittances hit a record USD 42.5 bn in the first 10 months of 2026, up 25.4% from around USD 33.9 bn in the same period last year, by our math." [EAM-REM]
- "Egypt will auction $750 million in one-year dollar treasury bills on Monday, the central bank said on Thursday." [R-TBILL]

**Why it matters for Egypt shippers (analysis).** The pound is steady just under 54 going into the new year, held up by remittances and reserves. Nothing this week changes the advice from Issue 006: keep EGP quotes short-dated until December CPI (January) and the 28 January MPC. Deutsche Bank's range of 48 to beyond 60 shows how much the rate depends on the war, so importers with dollar payables in Q1 should not assume the present calm lasts.

**Status: VERIFIED** as quoted by EnterpriseAM (CBE rates), Reuters and Arab Finance. **The CBE's own page and rate sheet were not read** (cbe.org.eg blocked; ent.news refused). One 5-piastre discrepancy inside EnterpriseAM is noted above. 53.88 is an aggregator rate.

---

## 5. Labour costs from 1 January 2027: private-sector minimum wage EGP 8.5k (+21%); social insurance ceiling EGP 19.3k and rates up one point; public-sector floor to EGP 15k by FY2029/30; holidays

**What changed since last week.** Last week the EGP 8.5k private-sector minimum wage was a calendar line (Issue 006, Also noted). New this week: the **social insurance changes** from the same date, the public-sector wage path and a Cairo airport fee rise. **No Cabinet decree on the Coptic Christmas holiday was found.**

**Summary.**
- **Private-sector minimum wage.** The National Wages Council's minimum rises 21% to **EGP 8.5k on 1 January**, from EGP 7k, for about 26.5 mn workers (EnterpriseAM, 27 Dec).
- **Social insurance from 1 January 2027 (National Organization for Social Insurance, via EnterpriseAM, Arab Finance/Zawya and DNE/Zawya, 23 Dec).**
  - Maximum monthly insurable wage: **EGP 19,300**, from EGP 16,700
  - Minimum insurable wage: EGP 3,200, from EGP 2,700
  - Old-age, disability and death contribution: 22% in total, from 21%. **Employers 12.5%** (from 12%); **employees 9.5%** (from 9%).
  - For someone at or above the new maximum, that adds about EGP 409 a month to the employer's bill for that cover (EnterpriseAM's math).
  - Law: Social Insurance and Pensions Law No. 148 of 2019. Employers with more than 100 insured workers can file wage-adjustment forms electronically.
- **Public sector.** The minimum wage for government and public-sector workers rises from EGP 8k to **EGP 15k by FY2029/30**, with the first increase on 1 July 2027 (Cabinet statement via EnterpriseAM; Arab Finance/Zawya).
- **Air travel.** The departure fee at Cairo International Airport rises to USD 30 from USD 25 on 1 January, on scheduled and charter flights, and to USD 35 from January 2030 (Civil Aviation Ministry decree, Official Gazette, via EnterpriseAM, 23 Dec).
- **Holidays and working days.**
  - New Year's Day, 1 January 2027, is a **Friday** (weekend).
  - Coptic Christmas is **Thursday 7 January 2027** (EnterpriseAM calendar). **No Cabinet or Prime Minister's decree on the holiday, and no bridging day, was found** on fetched pages. In past years the decree came a few days before.

**Key figures**
- Private minimum wage EGP 8.5k from 1 Jan (from EGP 7k; +21%).
- Insurable wage EGP 3,200–19,300; contributions 12.5% employer + 9.5% employee = 22%.
- Public-sector minimum EGP 15k by FY2029/30 (from EGP 8k); first rise 1 Jul 2027.

**Date:** 23–27 Dec 2026; effective 1 Jan 2027.

**Sources**
- [EAM-0223] (link in item 4), sections "Raising the ceiling" and "Fee to fly".
- Zawya (Arab Finance), "Egypt raises social insurance contributions from January 2027", 23 Dec 2026. https://www.zawya.com/en/economy/egypt-raises-social-insurance-contributions-from-january-2027-3121002 (raw: `zw/egypt-raises-social-insurance-contributions-from-january-2027-3121002.html`) [AF-NOSI]
- Zawya (Daily News Egypt), "Minimum insurable wage in Egypt to rise to $59.46 in January as contributions go up", 23 Dec 2026. https://www.zawya.com/en/economy/minimum-insurable-wage-in-egypt-to-rise-to-59.46-in-january-as-contributions-go-up-3137379 (raw: `zw/minimum-insurable-wage-in-egypt-to-rise-to-59.46-in-january-as-contributions-go-up-3137379.html`) [DNE-NOSI]
- [EAM-NETP] (link in item 1) for the wage path.
- EnterpriseAM Egypt, calendar in the 27 Dec edition. https://enterpriseam.com/egypt/2026/12/27/735847/ (raw: `eam/eg1.json`) [EAM-CAL]

**Verbatim quotes**
- "The maximum monthly wage used to calculate them will rise to EGP 19.3k from EGP 16.7k, while the minimum will go up to EGP 3.2k from EGP 2.7k, the National Organization for Social Insurance says in a statement." [EAM-0223]
- "Under the new rate, employers will bear 12.5%, while insured individuals will contribute the remaining 9.5%, in accordance with Social Insurance and Pensions Law No. 148 of 2019." [AF-NOSI]
- "For private-sector workers, the floor is lower: The National Wages Council's minimum rises 21% to EGP 8.5k on 1 January, replacing EGP 7k for about 26.5 mn workers." [EAM-NETP]

**Why it matters for Egypt shippers (analysis).** Warehouse, port-labour, driver and clearing-staff costs go up on 1 January from two sides: the wage floor (+21%) and insurance contributions on a higher ceiling. Expect hauliers and depots to cite both in January rate reviews, on top of the 10 December diesel rise (Issue 005). For planning: 1 January falls on the weekend, and Thursday 7 January is Coptic Christmas, normally a public holiday for customs and banks, but the 2027 decree has not been seen.

**Status: VERIFIED** as reported (NOSI statement, Wages Council decision, Gazette decree via EnterpriseAM, Arab Finance, DNE). **Not verified:** the 7 January holiday decree and any bridging day.

---

## 6. Fuel and energy: no fuel price rise in January; fertiliser plants on two-thirds of their gas as the year-end gas arrangement runs out; gas storage in salt caverns under study; bad weather hit Sidi Kerir loadings

**What changed since last week.** Last week: "No change to pump prices"; about 24 LNG cargoes deferred (Issue 006, item 11). New this week:
- the Prime Minister said on the record that fuel prices **will not rise in January**
- the cost figures behind the energy subsidy
- **no decision was found** on what follows the fertiliser gas arrangement that ends about 31 December
- a discrepancy on the Jordan FSRU date

**Summary.**
- **Fuel (PM Madbouly at the programme launch, via EnterpriseAM, 27 Dec).** "There will be no fuel price rise in January". The Automatic Pricing Committee meets at the end of March. The FY2026/27 budget cut the fuel subsidy to EGP 16.5 bn from EGP 75 bn.
- **Gas economics (PM, same source).**
  - Gas to power stations is priced at USD 4/mmBtu, against import costs above USD 25/mmBtu and a blended cost above USD 12/mmBtu
  - A gas cargo that cost USD 43 mn before the Iran war now costs USD 100–110 mn
  - Electricity is sold at about a third of the gas cost. The programme promises "no new increases on households" but also a gradual reform "including the industrial tariff".
- **Industry gas (EnterpriseAM year review, 27 Dec).**
  - Fertiliser and methanol plants have been curtailed by about 33% since 8 November (20% from 1 November). Abu Qir shut one of its three plants; Ezz Steel was told to expect 30% less gas.
  - The FY2026/27 energy import bill was revised to USD 13.5 bn from USD 12 bn.
  - **The 45-day fertiliser gas-price arrangement runs out about 31 December** (Issue 005, derived). **No renewal, replacement or new export rule was found on any fetched page.**
- **Storage (Oil Ministry via EnterpriseAM, 24 Dec).** SLB presented an initial geological screening of sites for storing natural gas in underground salt caverns. No location, capacity or cost was given.
- **Regulator.** Suzan El Gammal is the new CEO of the Gas Regulatory Authority (EnterpriseAM, 24 Dec).
- **Crude transit.**
  - Saudi crude now sails from Yanbu to Ain Sokhna, runs through the SUMED pipeline to Sidi Kerir and ships on, mostly to Europe (EnterpriseAM Infrastructure, 22 Dec).
  - "Bad weather has disrupted loadings at Egypt's Sidi Kerir and the CPC terminal"; cross-Med Aframax rates fell USD 0.89/bbl on the week to USD 6.71/bbl (tanker market report via HSN, 24 Dec).
- **Exploration.** Ganope plans to offer nine new exploration areas at EGYPES in March 2027: six in the south Western Desert and three in the Red Sea (Oil Ministry via EnterpriseAM, 27 Dec).
- **Jordan FSRU date: a discrepancy.** EnterpriseAM's 27 Dec calendar still lists "31 December 2026: Jordan's agreement to use Egypt's floating storage and regasification units ends." Last week EnterpriseAM reported an addendum extending it to 31 December 2027 (Issue 006, item 11). The calendar line looks stale. Keep 31 December 2027.

**Key figures**
- Fuel: no change in January; next committee end-March 2027.
- Power-station gas USD 4/mmBtu against imports above USD 25/mmBtu; LNG cargo USD 100–110 mn (USD 43 mn pre-war).
- Fertiliser and methanol gas curtailment: about 33% since 8 Nov. Energy import bill FY2026/27: USD 13.5 bn.

**Date:** 22–27 Dec 2026.

**Sources**
- [EAM-NETP] (link in item 1), section "No new taxes".
- [EAM-YEAR] (link in item 4).
- EnterpriseAM Egypt, "Titan Egypt to burn Suez Canal ship waste as fuel in its cement kilns" (section "Worth its salt?"), 24 Dec 2026. https://enterpriseam.com/egypt/2026/12/24/titan-egypt-to-burn-suez-canal-ship-waste-as-fuel-in-its-cement-kilns/ (raw: `eam/eg*.json`) [EAM-0224]
- [EAM-CBE] (link in item 4) for the gas regulator.
- EnterpriseAM Infrastructure, "Gulf crude is moving again, so why is Europe still short of gas this winter?", 22 Dec 2026. https://enterpriseam.com/infrastructure/2026/12/22/gulf-crude-is-moving-again-so-why-is-europe-still-short-of-gas-this-winter/ (raw: `eam/infra1.json`) [EAI-GAS]
- Hellenic Shipping News, "MEG VLCCs slide to pre-Petroline attack levels as USG MRs hit fresh peaks", 24 Dec 2026. https://www.hellenicshippingnews.com/meg-vlccs-slide-to-pre-petroline-attack-levels-as-usg-mrs-hit-fresh-peaks/ (raw: `misc/hsn*.json`) [HSN-TNK]
- [EAM-SCA] (link in item 2), section "Survey says nine", and [EAM-CAL] (link in item 5).

**Verbatim quotes**
- "There will be no fuel price rise in January, Madbouly said (watch; runtime: 2:56:31), and the Automatic Pricing Committee meets at the end of March." [EAM-NETP]
- "Gas to power stations is priced at USD 4/mmBtu against import costs above USD 25/mmBtu, and a blended cost above USD 12/mmBtu, he explained — a gas cargo that cost USD 43 mn before the Iran war now costs USD 100-110 mn." [EAM-NETP]
- "Curtailments on fertilizer and methanol plants went to 20% on 1 November and about 33% from 8 November; Abu Qir shut one of its three plants and Ezz Steel was told to expect 30% less gas." [EAM-YEAR]

**Why it matters for Egypt shippers (analysis).** Diesel holds at the 10 December price until at least the end of March, so trucking rates should not move again on fuel in Q1. The open question is fertiliser: plants are on two-thirds of their gas and the gas-price deal that let them export freely ends this week with no successor announced. Urea and ammonia exporters and their forwarders at Abu Qir, Damietta and Sokhna should confirm January export terms with producers before booking vessels. The PM's hint at industrial tariff reform points to higher factory energy costs later in 2027.

**Status: VERIFIED** as reported (PM's remarks and ministry statements via EnterpriseAM). **Not verified:** what replaces the fertiliser gas arrangement after 31 December; the cause and length of the Sidi Kerir weather disruption (one line in a tanker market report).

---

## 7. Trade data and market access: Morocco moves to keep its 28.13% duty on Egyptian blockboard; exports to Nile Basin states USD 1.7 bn (Sudan USD 968.8 mn); wheat imports about 5 mn t (+20%); 2026 export totals still not published

**What changed since last week.** Last week: Egypt–G20 trade and agricultural exports (Issue 006, item 6). New this week: a trade-remedy move in Morocco, CAPMAS Nile Basin figures, wheat and medical-export totals. **The ministry's full-year 2026 export figures were again not found.**

**Summary.**
- **Morocco (Moroccan Foreign Trade Ministry notice, via EnterpriseAM, 23 Dec).**
  - Rabat's ministry recommends extending the **28.13% anti-dumping duty on Egyptian blockboard for five more years**. The duty dates from December 2015 and was extended in February 2022.
  - Egyptian exporters did not cooperate with the review, so investigators used Moroccan import data and Egyptian wholesale prices.
  - Earlier this year: PVC (February; 74.87% for the one cooperating exporter, 92.19% for the rest) and galvanised wire (September; 46%).
  - Morocco bought USD 1.1 bn of Egyptian goods in 2024; Egypt bought less than USD 50 mn from Morocco.
  - The renewal is a recommendation. It needs a joint ministerial order, with no date given.
- **Nile Basin (CAPMAS via Arab Finance/Zawya, 22 Dec).**
  - Exports to Nile Basin countries: **USD 1.7 bn in 2025** (+6.1%)
  - **Sudan** was the top destination at USD 968.8 mn (+9.6%), mainly milling products and sugar. That is about 57% of the total (derived).
  - Kenya: USD 330.8 mn. Imports from the group: USD 1.1 bn (−15.6%).
- **Wheat.**
  - Egypt imported about **5 mn tons in 2026, up 20%**; 89 silos hold 4.4 mn tons, with a target of 6 mn tons by 2030 (Supply Ministry via Arab Finance/Zawya, 24 Dec)
  - The first cargo under Mostakbal Misr's agreement with Poland, nearly 40k tons, began loading at Gdansk on 19 December, part of an initial 250k tons. The seller plans to bring Egyptian urea back on the return trips (Polish Agriculture Ministry via EnterpriseAM, 24 Dec).
  - Russia and Ukraine supplied about 84% of wheat imports in the first eight months.
  - Platts assessed wheat CIF East Med (Egypt basis, 12.5%) at USD 286.5/t on 11 December, up 16.5% since July "amid high freight rates" (S&P Global via HSN, 22 Dec).
- **Other export data.**
  - Pharmaceutical and medical exports: about USD 1.155 bn in January–October 2026 (Egyptian Drug Authority via DNE/Zawya, 23 Dec)
  - Medicinal and aromatic plant exports: about USD 852 mn in 2025. The EU's RASFF logged 5 notifications on Egyptian herbs in the first nine months of 2026, out of 89 for all Egyptian food and feed (EnterpriseAM, 22 Dec).
- **EU food rules (EnterpriseAM calendar, 27 Dec).** New EU limits on 3-MCPD and glycidyl esters in baby food apply on 1 January; new pesticide residue limits for benomyl, carbendazim and thiophanate-methyl on 29 January; revised difenoconazole limits on 5 May.
- **Still missing.** The Ministry of Investment and Foreign Trade's 2026 export total (promised by end-December) was not on any fetched page. Export support programme: nothing new.

**Key figures**
- Morocco: 28.13% anti-dumping duty on blockboard, five more years (recommended).
- Exports to Nile Basin 2025: USD 1.7 bn (+6.1%); Sudan USD 968.8 mn.
- Wheat imports 2026: about 5 mn t (+20%). Medical exports 10M 2026: USD 1.155 bn.

**Date:** 22–24 Dec 2026.

**Sources**
- EnterpriseAM Egypt, "Morocco moves to extend 28.13% anti-dumping duty on Egyptian blockboard for five more years", 23 Dec 2026. https://enterpriseam.com/egypt/2026/12/23/morocco-moves-to-extend-28-13-anti-dumping-duty-on-egyptian-blockboard-for-five-more-years/ (raw: `eam/eg*.json`) [EAM-MAR]
- Zawya (Arab Finance), "Egypt's exports to Nile Basin countries up 6.1% in 2025", 22 Dec 2026. https://www.zawya.com/en/economy/egypts-exports-to-nile-basin-countries-up-6.1-in-2025-3094214 (raw: `zw/egypts-exports-to-nile-basin-countries-up-6.1-in-2025-3094214.html`) [AF-NILE]
- Zawya (Arab Finance), "Egypt's wheat imports up 20% YoY in 2026: Supply Ministry", 24 Dec 2026. https://www.zawya.com/en/business/egypts-wheat-imports-up-20-yoy-in-2026-supply-ministry-3197756 (raw: `zw/egypts-wheat-imports-up-20-yoy-in-2026-supply-ministry-3197756.html`) [AF-WHEAT]
- [EAM-0224] (link in item 6), section "Pole position".
- Hellenic Shipping News (S&P Global), "Global wheat trade braces for more Black Sea disruption", 22 Dec 2026. https://www.hellenicshippingnews.com/global-wheat-trade-braces-for-more-black-sea-disruption/ (raw: `misc/hsn*.json`) [SPG-WHEAT]
- Zawya (Daily News Egypt), "Egypt says medicine stocks at safe levels as medical exports reach $1.155bln in 10 months", 23 Dec 2026. https://www.zawya.com/en/economy/egypt-says-medicine-stocks-at-safe-levels-as-medical-exports-reach-1.155bln-in-10-months-3137375 (raw: `zw/egypt-says-medicine-stocks-at-safe-levels-as-medical-exports-reach-1.155bln-in-10-months-3137375.html`) [DNE-MED]
- EnterpriseAM Egypt (Going Green), "Why the EU still flags some Egyptian herbs for pesticides", 22 Dec 2026. https://enterpriseam.com/egypt/goinggreens/why-the-eu-still-flags-some-egyptian-herbs-for-pesticides/ (raw: `eam/goinggreen.json`; text `eam/gg.txt`) [EAM-HERB]
- [EAM-CAL] (link in item 5).

**Verbatim quotes**
- "With that extension due to expire, Rabat's Foreign Trade Ministry opened a review of the duty and decided to recommend another five years at the same rate, according to a public notice (pdf), which says that Egyptian exporters didn't cooperate with the review." [EAM-MAR]
- "Sudan was Egypt's top export destination in 2025, with $968.8 million, up 9.6% from $884 million in 2024." [AF-NILE]
- "Egypt imported around 5 million tons of wheat in 2026, marking a 20% year-on-year (YoY) increase, the Ministry of Supply and Internal Trade revealed." [AF-WHEAT]

**Why it matters for Egypt shippers (analysis).** Morocco is Egypt's second-largest African Union export market, and this is the third trade-remedy case there in a year. Wood-panel exporters should cost in 28.13% for five more years, and exporters of other goods to Morocco should cooperate with any review, since non-cooperation meant the highest rate in the PVC case. Sudan remains the biggest southern market despite the war, almost all by road and through Red Sea ports. Wheat imports of about 5 mn tons, now with Polish and other non-Black Sea origins, mean more Baltic and Atlantic bulk arrivals at Alexandria, Dekheila and Damietta; the Polish plan to backhaul urea is a new export pairing.

**Status: VERIFIED** as reported. The Moroccan notice, CAPMAS release and ministry statements were not read directly. Arab Finance's wheat piece does not say whether "5 million tons" is state purchases or all imports; quote it as the Supply Ministry's figure.

---

## 8. Ports: Sokhna's target capacity put at 11 mn TEU a year with 23 km of quays, but 12.9 km still without operators; East Port Said to get a ship-waste plant; desalination plants at Ataqa and Port Said

**What changed since last week.** Last week: Sokhna 29 km², 23 km of berths, RSCT phase 1 at 1.7 mn TEU (Issue 006, item 7). New this week: the **Cabinet's 11 mn TEU target**, how much quay is contracted, the cost, a throughput figure and rail detail. Nothing new was found on Damietta, Alexandria or Safaga.

**Summary.**
- **Sokhna (EnterpriseAM Hardhat, 23 Dec, citing the Cabinet, the Transport Minister and the project's executive director).**
  - President El Sisi inaugurated the development works on 7 December. Quays grew from 3 km in 2014 to **23 km**. Target capacity: **11 mn TEU a year** (Cabinet).
  - Capacity history: 1.1 mn TEU in 2014; 2.9 mn TEU by early 2022 after another 2 km of quays (Transport Minister Kamel El Wazir). The ministry then built 18 km more and finished the basic infrastructure in December 2025.
  - **Seven terminals are taken, covering 10.1 km** of quays. Operators include DP World and the Hutchison Ports/COSCO Shipping Ports/CMA CGM consortium (Red Sea Container Terminal, commercial operations since January 2026). **12.9 km is still being contracted or marketed**, about 56% (derived). Project director Mohamed Khalil expects no vacant space within two years.
  - Cost: under EGP 70 bn (under USD 1.5 bn), paid from surplus port revenues (Khalil).
  - The port has received a 400-metre container ship. Transit cargo is about half its handling volume (Khalil).
  - Throughput: 285k TEU in Q1 2025, before the Red Sea Container Terminal opened.
  - Rail: Sokhna is the first Egyptian port connected to the high-speed electric line, with tracks to its container terminals. The 660 km first line is still in trials. Trains have started moving cargo, and the port also has diesel rail (Khalil).
  - Caution from a transport economist (Mohamed Ibrahim): watch actual operating rates and cargo volumes, "and not settling for the announced capacity alone."
- **East Port Said.** Antipollution Egypt (the SCA's joint venture with Greece's V Group) signed a contract with SCZone this month to build a ship-waste treatment facility at East Port Said. Titan Egypt's kilns will co-process ship waste as fuel; no value or timeline (EnterpriseAM, 24 Dec).
- **Ataqa and Port Said.** Scatec and partners signed four MoUs for two renewables-powered desalination plants: Ataqa (Suez) 1 mn m³/day and Port Said 900k m³/day, estimated at USD 2 bn (Cabinet via EnterpriseAM and Reuters/Zawya, 22–23 Dec).
- **Dry ports.** Unchanged: the Tenth of Ramadan dry port and logistics hub is still listed to begin operations in April 2027 (EnterpriseAM calendar, 27 Dec).

**Key figures**
- Sokhna: 23 km of quays; target 11 mn TEU/yr; 10.1 km contracted (seven terminals); 12.9 km open; cost under EGP 70 bn.
- Sokhna throughput: 285k TEU (Q1 2025).
- Desalination: 1.9 mn m³/day at Ataqa and Port Said, about USD 2 bn (MoUs).

**Date:** 22–24 Dec 2026.

**Sources**
- [EAM-HH] (link in item 2).
- [EAM-0224] (link in item 6), lead section.
- EnterpriseAM Egypt, "Scatec and partners plan two desalination plants with more capacity than our current fleet", 23 Dec 2026. https://enterpriseam.com/egypt/2026/12/23/scatec-and-partners-plan-two-desalination-plants-with-more-capacity-than-our-current-fleet/ (raw: `eam/eg*.json`) [EAM-SCATEC]
- Zawya (Reuters), "Egypt signs MOUs involving Norway's Scatec for estimated $2bln desalination projects", 22 Dec 2026. https://www.zawya.com/en/business/egypt-signs-mous-involving-norways-scatec-for-estimated-2bln-desalination-projects-3086292 (raw: `zw/egypt-signs-mous-involving-norways-scatec-for-estimated-2bln-desalination-projects-3086292.html`) [R-SCATEC]
- [EAM-CAL] (link in item 5).

**Verbatim quotes**
- "President Abdel Fattah El Sisi inaugurated the port's development works on 7 December, taking it from 3 km of quays in 2014 to 23 km. The target capacity is 11 mn TEU a year, according to the Cabinet." [EAM-HH]
- "Seven terminals are already taken: they cover 10.1 km of quays, the Cabinet said, and their operators include DP World and a consortium of Hutchison Ports, Cosco Shipping Ports, and CMA CGM." [EAM-HH]
- "The port handled 285k TEU in 1Q 2025, before the Red Sea Container Terminal opened." [EAM-HH]
- "Antipollution Egypt signed a contract with the Suez Canal Economic Zone this month to build a ship-waste treatment facility at East Port Said." [EAM-0224]

**Why it matters for Egypt shippers (analysis).** Read the 11 mn TEU as a ceiling for the whole port once every quay has an operator, not as today's capacity. Today's working container capacity is the Red Sea Container Terminal's first phase (1.7 mn TEU, Issue 006) plus DP World. What matters for Cairo-bound importers is that berth space is no longer the constraint at Sokhna; the constraints are which lines call and how well rail and road links work. Ask carriers for Sokhna calls on Asia and Gulf cargo, and ask for rail options to the Tenth of Ramadan dry port once it opens in April.

**Status: VERIFIED** as reported by EnterpriseAM (Cabinet figures and officials' statements, some from TV interviews). **Not read:** the Cabinet's own post. The 11 mn TEU figure is a target with no date.

---

## 9. Industry and zones: robot assembly from early 2027; Ataqa steel billet licence; 12 more mining blocks; SCZone vaccine plant; mining and zone pipeline keeps adding project cargo

**What changed since last week.** Last week: SCZone totals and Sokhna plant contracts (Issue 006, item 8). No new SCZone contract statement was found this week. New: smaller industrial items that generate cargo, and the 14 investment zones in item 1.

**Summary.**
- **Robots (EnterpriseAM, 24 Dec).** Origin Group signed a four-year partnership with China's Shenzhen Guanhong Automation (SZGH) on 22 December to assemble industrial robots at its own factory **from early 2027**. All components are imported at first; the target is 50% local content by 2030. An Origin executive said shipping, customs and taxes can cost as much as the robot itself.
- **Steel (EGX disclosure via EnterpriseAM, 24 Dec).** Misr National Steel (Ataqa) received the Industrial Development Authority's letter for a licence to make **500k tons of billet a year**. The licence costs EGP 725.3 mn, with 20% due within a month of 21 December. It is one of eight licences meant to add 2.8 mn tons of billet capacity a year.
- **Mining (authority statement of Fri 25 Dec, via EnterpriseAM, 27 Dec).** 12 more blocks went to six investors in the third round: three gold (all to Canada's Brunswick Exploration), two phosphate and seven kaolin. That brings the total awarded to 65 of 335 blocks. The gold blocks are in the Quseir–Safaga belt and south of Marsa Alam; the kaolin blocks are at Kalabsha (Aswan) and in South Sinai.
- **SCZone vaccine plant (Avalon Pharma statement via EnterpriseAM, 24 Dec).** GennVax Egypt's complex in the SCZone, about USD 150 mn, is expected to produce up to 270 mn doses a year. Construction began in December 2025. GennVax signed a non-binding MoU to supply Saudi Arabia.
- **Cables to Mauritania.** Giza Cable is to build a grid cable and concrete pole complex in Mauritania (EnterpriseAM headline, 23 Dec; details not extracted).
- **Infrastructure pipeline (HSBC via EnterpriseAM, 23 Dec).** Egypt has USD 109.5 bn of unawarded infrastructure projects: energy and power USD 75.4 bn (69%), **transport USD 26.7 bn**, water and waste USD 4.2 bn, digital USD 3.1 bn.

**Key figures**
- Robot assembly: early 2027; 50% local content by 2030.
- Ataqa billet licence: 500k t/yr; EGP 725.3 mn.
- Mining: 12 blocks (65 awarded of 335).
- Unawarded infrastructure: USD 109.5 bn, of which transport USD 26.7 bn.

**Date:** 22–27 Dec 2026.

**Sources**
- EnterpriseAM Egypt, "Origin Group to assemble Chinese robots here from early 2027, targeting 50% local content by 2030", 24 Dec 2026. https://enterpriseam.com/egypt/2026/12/24/origin-group-to-assemble-chinese-robots-here-from-early-2027-targeting-50-local-content-by-2030/ (raw: `eam/eg*.json`) [EAM-ROBOT]
- [EAM-0224] (link in item 6), section "Billet to ride".
- EnterpriseAM Egypt, "Mining authority awards 12 more blocks to six investors, seven of them for kaolin", 27 Dec 2026. https://enterpriseam.com/egypt/2026/12/27/mining-authority-awards-12-more-blocks-to-six-investors-seven-of-them-for-kaolin/ (raw: `eam/eg1.json`) [EAM-MINE]
- EnterpriseAM Egypt, "NBE raises over USD 480 mn from African lenders in AFC-arranged syndication" (section "Testing the dose"), 24 Dec 2026. https://enterpriseam.com/egypt/2026/12/24/nbe-raises-over-usd-480-mn-from-african-lenders-in-afc-arranged-syndication/ (raw: `eam/eg*.json`) [EAM-NBE]
- EnterpriseAM Egypt, "Our USD 109.5 bn infrastructure pipeline will need good structuring to reach award, HSBC says", 23 Dec 2026. https://enterpriseam.com/egypt/2026/12/23/our-usd-109-5-bn-infrastructure-pipeline-will-need-good-structuring-to-reach-award-hsbc-says/ (raw: `eam/eg*.json`) [EAM-HSBC]

**Verbatim quotes**
- "The license will cost EGP 725.3 mn, with 20% due within a month of the letter's 21 December date." [EAM-0224]
- "The Mineral Resources and Mining Industries Authority (MRMIA) awarded the blocks to six investors (three for gold and associated minerals, two for phosphate, seven for kaolin), bringing the total awarded to 65, the authority said in a statement on Friday." [EAM-MINE]
- "Energy and power make up more than two-thirds of our unawarded projects, at USD 75.4 bn, or 69%, followed by transport at USD 26.7 bn, water and waste at USD 4.2 bn, and digital and AI infrastructure at USD 3.1 bn, according to the statement." [EAM-HSBC]

**Why it matters for Egypt shippers (analysis).** These are leads for project and breakbulk cargo rather than market movers: robot kits from Shenzhen from Q1, a billet line at Ataqa (plant imports, then scrap and billet flows through Sokhna and Adabiya), and kaolin and phosphate blocks that will ship through Safaga and Red Sea ports. The Origin executive's point, that landed cost can double the price of a machine, is a reminder of how much freight, duty and VAT weigh on capital-goods imports.

**Status: VERIFIED** as reported by EnterpriseAM (company statements, EGX disclosure, authority statement). The Mauritania item is a headline only.

---

## 10. EU rules: CBAM transitional portal closes 4 January 2027; first weekly CBAM certificate prices from 2027 and the Q4 2026 price due 4 January; operator emissions template published; EU steelmakers attack the scrap list that keeps Egypt open

**What changed since last week.** Last week: new CBAM default values for Egyptian iron and steel from 1 January 2027, and the EU waste-export list (Issue 006, item 5). New this week, read on the European Commission's own pages: the **portal closure date**, the certificate price schedule and the reporting template. Also new: EUROFER's objection to the scrap decision, and Egypt's own CBAM position (EnterpriseAM, 15 Dec, not in last week's file). The Egypt default-value amendment is **not yet listed** on the Commission's CBAM legislation page (checked 27 Dec).

**Summary.**
- **Portal (European Commission, DG TAXUD, 22 Dec).** The CBAM Transitional Declarant Portal **closes on 4 January 2027**. Declarants are encouraged to download and save their quarterly reports by 3 January. After that, historical data is archived and available through national authorities.
- **Certificate prices (Commission "Price of CBAM certificates" page, read 27 Dec).**
  - 2026 quarterly prices: Q1 EUR 75.36; Q2 EUR 75.28; Q3 EUR 82.32. **Q4 2026 is due on 4 January 2027.**
  - From 2027 the Commission publishes **weekly** prices. All certificates are bought on the common central platform from February 2027.
- **Reporting (Commission, 18 Dec).**
  - The CBAM Operator's Emissions Report template for the definitive period is now available, with a user manual. Operators in third countries "will need to use this template" to support actual values.
  - The Implementing Regulation on converting a carbon price paid in a third country is **(EU) 2026/2498**. The deduction is not automatic: the exporter prepares a carbon price report, an independent person certifies it, and the importer claims it.
- **Default values.** The Commission's legislation page lists Implementing Regulation (EU) 2025/2621 on default values and the July correcting act (EU) 2026/1740. The December amendment for Egyptian iron and steel (Issue 006) is not yet shown there.
- **Egypt's position (EnterpriseAM Going Green, 15 Dec).**
  - Egypt could lose about USD 317 mn a year if exporters fail to comply: steel and iron about USD 236 mn, aluminium about USD 43 mn (a senior official, October 2025). The EU took 27.7% of Egypt's exports in 2025.
  - Cairo asked for a temporary exemption in December 2025; "nothing on paper has followed."
  - Exporters must now file emissions reports with GOEIC before getting export approval. Damietta's Integrated Sustainable Solutions Company became the first CBAM verifier outside the EU.
  - Polymers and organic chemicals join CBAM in 2027, analysts told EnterpriseAM.
- **Scrap (EUROFER via HSN, 23 Dec).** EU steelmakers object to the 16 December decision that keeps ferrous scrap exports open to "certain non-OECD countries, including India, Pakistan, Morocco and Egypt" from May 2027. EUROFER says the first proposal would have kept 4.07 mn tonnes of scrap in Europe and the final list keeps only 210,000 tonnes. It notes that Egypt restricts its own scrap exports. It is calling for export restrictions.

**Key figures**
- CBAM transitional portal closes 4 Jan 2027 (download reports by 3 Jan).
- CBAM certificate price: EUR 82.32 (Q3 2026); Q4 price due 4 Jan 2027; weekly from 2027.
- EUROFER: scrap retained in the EU falls from 4.07 mn t to 210,000 t under the final list.
- Egypt's estimated CBAM exposure: about USD 317 mn a year.

**Date:** 15–23 Dec 2026.

**Sources**
- European Commission (DG TAXUD), "CBAM Transitional Declarant Portal closes on 4 January 2027", 22 Dec 2026. https://taxation-customs.ec.europa.eu/news/cbam-transitional-declarant-portal-closes-4-january-2027-2026-12-22_en (raw: `misc/taxud_cbam-transitional-declarant-portal-closes-4-january-2027-2026-12-22_en.html`) [EC-PORTAL]
- European Commission, "Price of CBAM certificates" (page read 27 Dec 2026). https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism/price-cbam-certificates_en (raw: `misc/taxud_price-cbam-certificates_en.html`) [EC-PRICE]
- European Commission, "CBAM Operator's Emissions Report template is now available", 18 Dec 2026. https://taxation-customs.ec.europa.eu/news/cbam-operators-emissions-report-template-now-available-2026-12-18_en (raw: `misc/taxud_cbam-operators-emissions-report-template-now-available-2026-12-18_en.html`) [EC-TEMPL]
- European Commission, "CBAM: A conversation on the carbon price deduction", 18 Dec 2026. https://taxation-customs.ec.europa.eu/news/cbam-conversation-carbon-price-deduction-2026-12-18_en (raw: `misc/taxud_cbam-conversation-carbon-price-deduction-2026-12-18_en.html`) [EC-CPD]
- European Commission, "CBAM legislation and guidance" (page read 27 Dec 2026). https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism/cbam-legislation-and-guidance_en (raw: `misc/taxud_cbam-legislation-and-guidance_en.html`) [EC-LEG]
- EnterpriseAM Egypt (Going Green), "The EU carbon market impasse leaves CBAM costs unclear for Egyptian exporters as Cairo seeks more time", 15 Dec 2026. https://enterpriseam.com/egypt/goinggreens/the-eu-carbon-market-impasse-leaves-cbam-costs-unclear-for-egyptian-exporters-as-cairo-seeks-more-time/ (raw: `eam/goinggreen.json`; text `eam/gg15.txt`) [EAM-GG]
- Hellenic Shipping News (EUROFER), "EU U-turn on scrap exports to third countries is a blow to European steel decarbonisation and competitiveness", 23 Dec 2026. https://www.hellenicshippingnews.com/eu-u-turn-on-scrap-exports-to-third-countries-is-a-blow-to-european-steel-decarbonisation-and-competitiveness/ (raw: `misc/hsn*.json`) [EUROFER]

**Verbatim quotes**
- "The CBAM Transitional Declarant Portal will close on 4 January 2027. Declarants are encouraged to download and save their quarterly CBAM reports by 3 January 2027." [EC-PRICE]
- "In 2026, the Commission will calculate and publish four quarterly prices, one for each calendar quarter. From 2027 onwards, the Commission will calculate and publish weekly prices." [EC-PRICE]
- "Given that operators of third countries will need to use this template, they are encouraged to familiarise themselves with the template as early as possible, even before all required data is available, to facilitate the reporting process." [EC-TEMPL]
- "Exporters must now file emissions reports with the General Organization for Export and Import Control (GOEIC) before getting export approval, and Damietta's Integrated Sustainable Solutions Company recently became the first CBAM verifier outside the EU." [EAM-GG]
- "While the Commission's initial proposal could have ensured Europe would retain 4.07 million tonnes of ferrous scrap, this week's decision reduces that volume to just 210,000 tonnes." [EUROFER]

**Why it matters for Egypt shippers (analysis).**
- **Steel, aluminium, fertiliser and cement exporters to the EU:** your EU buyers lose access to the old portal on 4 January, start buying certificates in February, and will see a new price every week from 2027. They will ask Egyptian mills for the new emissions template filled in and verified; a verifier now exists in Damietta. Without actual data they pay on default values plus the 20% mark-up (Issue 006).
- **Carbon price deduction:** it only applies to a carbon price actually paid in Egypt, with certified evidence. Egypt has no such price yet.
- **Scrap importers:** the EU list still allows ferrous scrap to Egypt from May 2027, but EU steelmakers are lobbying to reverse it. Treat the supply as open but politically contested.

**Status: VERIFIED** on the Commission's own pages (portal, prices, template, regulation number) and as reported by EnterpriseAM and EUROFER. **Not verified:** the Official Journal text of the Egypt default-value amendment (not yet on the Commission's legislation page; eur-lex not tried). EUROFER is an interested party; its tonnage figures are its own.

---

## 11. Red Sea and Saudi west coast: tanker struck alongside the Jizan oil terminal on 20 December; Houthi drones and a cruise missile aimed at western Saudi Arabia; two killed in Riyadh by missile debris; coalition acts against four ships; no Red Sea Express update

**What changed since last week.** Last week: a projectile hit a **pier** at Jazan on 20 December, killing one worker (Issue 006, item 13). New this week:
- UKMTO reports a **tanker alongside the Jizan oil terminal was itself struck** the same day
- more Houthi launches at the Kingdom, including towards the west
- the first deaths in Riyadh since October
- new coalition action against ships bound for Houthi ports

No further report on the *Lilac* sinking off Djibouti, on Jeddah port operations or on the Red Sea Express service was found.

**Summary.**
- **Jizan tanker (UKMTO and JMIC via gCaptain, 22 Dec).**
  - A tanker alongside Saudi Arabia's Jizan oil terminal was struck by an unidentified projectile on **Sunday 20 December**. Damage and any pollution are unknown. Responsibility "has not been established".
  - As of JMIC's Sunday update, no corroborated attack on commercial shipping in the Red Sea had been recorded since 24 August.
  - JMIC had recorded 233 confirmed vessel incidents across the region since 1 March.
- **Attacks on Saudi territory.**
  - The Houthis hit Khazeen Gas in Jeddah and Jazan port on Sunday 20 December (EnterpriseAM Saudi, 23 Dec).
  - Saudi air defences destroyed six Houthi drones and a cruise missile on 23 December; the sixth drone attack and the missile were "bound for the western part of the Kingdom" (coalition spokesperson via EnterpriseAM Saudi, 24 Dec).
  - Two women (Syrian and Egyptian) were killed and 24 people injured by debris from an intercepted Houthi missile in Riyadh, the first deaths there since October. The Houthis said they launched three strikes (Saudi Civil Defence via EnterpriseAM Saudi, 27 Dec).
- **Coalition action at sea.** The Saudi-led coalition "took action" against four ships accused of smuggling supplies to the Houthis and bypassing the UN verification mechanism; the action was not specified (EnterpriseAM Saudi, 27 Dec). Coalition aircraft also struck Houthi sites around Taiz.
- **Diplomacy and defence.** The UAE condemned the Jazan pier attack (Zawya, 22 Dec). The US approved a possible USD 12 bn ballistic-missile warning system sale to Saudi Arabia (Reuters via Zawya, 22 Dec).
- **Saudi ports business.** Mawani's president met Maersk on Sunday 20 December to discuss expanding Maersk's presence and "facilitating transit cargo movement to and from Gulf countries through Saudi ports". Maersk's logistics park at Jeddah Islamic Port is valued at SAR 1.3 bn (USD 826.66 mn) and covers 225,000 m² (Arab News via HSN, 23 Dec).
- **Air links.** Air India Express and IndiGo are restoring Saudi routes in January after suspending them following Houthi attacks in October (EnterpriseAM Saudi, 24 Dec).
- **Land route.** Cargo is moving "from Oman via Saudi Arabia to Jeddah", but nobody can promise those routes stay open (trade analyst Afaq Hussain, via EnterpriseAM Infrastructure, 23 Dec).

**Key figures**
- Jizan: tanker struck alongside the oil terminal, Sun 20 Dec (attacker not established).
- 23 Dec: six drones and one cruise missile intercepted. Riyadh: 2 killed, 24 injured (reported 27 Dec).
- JMIC: no corroborated Red Sea attack on commercial shipping from 24 Aug to 20 Dec; 233 regional incidents since 1 March.

**Date:** 20–27 Dec 2026.

**Sources**
- gCaptain, "LNG Tanker Set Ablaze as Fresh Attacks Rock Middle East Shipping", 22 Dec 2026. https://gcaptain.com/lng-tanker-set-ablaze-as-fresh-attacks-rock-middle-east-shipping/ (raw: `gc/gc1.json`; text `gc/gc.txt`) [GC-JIZ]
- EnterpriseAM Saudi, "THIS MORNING: First two 2034 World Cup venues are now open", 23 Dec 2026. https://enterpriseam.com/ksa/2026/12/23/this-morning-first-two-2034-world-cup-venues-are-now-open/ (raw: `eam/ksa.json`; text `eam/ksa.txt`) [EAS-23]
- EnterpriseAM Saudi, "THIS MORNING: Trump says Saudi Arabia is "very close" to joining Abraham Accords", 24 Dec 2026. https://enterpriseam.com/ksa/2026/12/24/this-morning-trump-says-saudi-arabia-is-very-close-to-joining-abraham-accords/ (raw: `eam/ksa.json`) [EAS-24]
- EnterpriseAM Saudi, "THIS MORNING: Two women killed, 24 injured by intercepted missile debris in Riyadh", 27 Dec 2026. https://enterpriseam.com/ksa/2026/12/27/this-morning-two-women-killed-24-injured-by-intercepted-missile-debris-in-riyadh/ (raw: `eam/ksa.json`) [EAS-27]
- Zawya, "UAE strongly condemns Houthi group's attack on Jazan Port", 22 Dec 2026. https://www.zawya.com/en/world/uae-strongly-condemns-houthi-groups-attack-on-jazan-port-3086389 (raw: `zw/uae-strongly-condemns-houthi-groups-attack-on-jazan-port-3086389.html`) [ZW-UAE]
- Zawya (Reuters), "Mideast Stocks: Most Gulf bourses in red as investors grow wary of maritime risks, Saudi-Houthi conflict", 22 Dec 2026. https://www.zawya.com/en/capital-markets/mideast-stocks-most-gulf-bourses-in-red-as-investors-grow-wary-of-maritime-risks-saudi-houthi-conflict-3090616 (raw: `zw/mideast-stocks-most-gulf-bourses-in-red-as-investors-grow-wary-of-maritime-risks-saudi-houthi-conflict-3090616.html`) [R-MKT]
- Hellenic Shipping News (Arab News), "Saudi Ports Authority and shipping giant Maersk discuss strengthening partnership", 23 Dec 2026. https://www.hellenicshippingnews.com/saudi-ports-authority-and-shipping-giant-maersk-discuss-strengthening-partnership/ (raw: `misc/hsn*.json`) [AN-MSK]
- EnterpriseAM Infrastructure, "The Gulf heads into 2027 with eight lessons from a year of routing around Hormuz", 23 Dec 2026. https://enterpriseam.com/infrastructure/2026/12/23/the-gulf-heads-into-2027-with-eight-lessons-from-a-year-of-routing-around-hormuz/ (raw: `eam/infra1.json`) [EAI-8]

**Verbatim quotes**
- "Among the most significant developments was an attack on a tanker alongside Saudi Arabia's Jizan oil terminal in the southern Red Sea on Sunday. The vessel's master reported being struck by an unidentified projectile, with the extent of damage and any environmental impact still unknown." [GC-JIZ]
- "As of Sunday's JMIC update, no corroborated attack on commercial shipping in the Red Sea had been recorded since August 24. Responsibility for the Jizan attack has not been established." [GC-JIZ]
- "Two women were killed and 24 people were injured by debris from an intercepted Houthi missile in Riyadh, the Saudi Civil Defense said." [EAS-27]
- "Separately, the Saudi-led coalition "took action" against four ships allegedly involved in smuggling supplies to the Houthis, coalition spokesman Turki Al Maliki said, without specifying the actions taken." [EAS-27]

**Why it matters for Egypt shippers (analysis).** A merchant tanker has now been hit at a Saudi Red Sea berth, and Houthi launches are reaching the west of the Kingdom. Jeddah, the relay port for most Egypt–Gulf cargo, is not reported hit this week and Mawani is still courting Maersk for more transit business. But the risk has moved from threat to damage at Jizan, and each coalition action against Houthi-bound ships has so far been followed by a Houthi threat against Saudi ports (Issue 006). Expect war-risk surcharges on Jeddah calls to stay, and keep an alternative (Dammam land bridge or direct Sokhna) for urgent Gulf cargo. The Suez return (item 2) has not been affected so far.

**Status: VERIFIED** for the incidents as reported by UKMTO/JMIC (via gCaptain), Saudi authorities and the coalition (via EnterpriseAM Saudi). **Not verified:** who hit the Jizan tanker, its name and damage; whether the pier hit (Issue 006) and the tanker hit are one event or two; any effect on Jeddah or Yanbu operations.

---

## 12. Hormuz and the Gulf: record 13 vessels attacked in the week of 14–20 December; two LNG carriers hit; oil flows at about 68% of pre-war; Gulf services would take up to six months to rebuild

**What changed since last week.** Last week: 15 ships struck from 12 to 18 December; war-risk cover about 7% of hull value (Issue 006, item 14). The attacks continued through Christmas week and reached LNG carriers. New: UKMTO weekly count on a calendar week, the Oman attacks, flow data and an estimate of how long Gulf container services take to recover.

**Summary.**
- **Attack tempo.**
  - At least **13 vessels**, mostly oil tankers, were attacked between 14 and 20 December: the largest weekly number reported to UKMTO since the war began (BBC Verify via HSN, 23 Dec).
  - Seven more vessels were reported struck between Sunday 20 and Tuesday 22 December, including an LNG tanker and a cargo ship off Khor Fakkan, UAE (gCaptain, 22 Dec).
  - **LNG carriers:** Nakilat's *Al Shamal* (217,000 m³, co-owned with Seapeak) was hit in the Gulf on 22 December with no injuries; *GasLog Greece* was struck near Fujairah anchorage the same day and a fire was put out (Reuters via Zawya, 23 Dec; gCaptain, 23 Dec).
  - Tankers *Flora* and *Wildebeest* were targeted by drones south of Basra, after *Ophelia I* and *Trident 9* (gCaptain, 23 Dec).
  - Two tankers were attacked off Oman on 24 December, one at anchor 22 nm north of Sohar with "multiple casualties" (UKMTO via Reuters/gCaptain, 24 Dec).
- **Traffic and flows.**
  - The US "facilitated" an average of about 33 vessels a day through Hormuz in December so far (US Navy data via BBC/HSN).
  - Oil through Hormuz has held at about 11.7 mn b/d over the latest month, about 68% of the pre-war average (Kpler via BBC/HSN).
- **Costs.**
  - War-risk premiums for Hormuz crossings: 7% of vessel value, from 5% (unchanged from Issue 006)
  - VLCC rates Gulf–China: Worldscale 700 on Monday 21 December, nearly ten times the 2025 average of 73, down from October's record of 1.4k (SSY via Reuters, via EnterpriseAM Infrastructure, 24 Dec). Shipping is as much as a quarter of the delivered cost of some crude cargoes.
- **Recovery time (Wolfgang Lehmacher, via EnterpriseAM Infrastructure, 24 Dec).** Gulf shipping services would take **up to six months to rebuild** once Hormuz reopens. Jebel Ali's volumes fell 90% in the second quarter; AD Ports' UAE terminals were only 22% used. War-risk claims from the conflict exceed what that insurance market collects in a year (Howden Re figures cited by Lehmacher).
- **Politics.** President Trump said there is no immediate plan for fresh strikes on Iran after meeting Israel's new prime minister (AP via EnterpriseAM, 23 Dec). An Iran analyst expects "bolder steps" from Tehran when the new US Congress sits in two weeks (BBC/HSN).

**Key figures**
- 13 vessels attacked, 14–20 Dec (UKMTO weekly record). Two LNG carriers hit on 22 Dec.
- Hormuz oil flow about 11.7 mn b/d (about 68% of pre-war); about 33 escorted vessels a day.
- War risk 7% of hull value; VLCC Gulf–China WS 700.

**Date:** 20–24 Dec 2026.

**Sources**
- Hellenic Shipping News (BBC), "Hormuz ship attacks reach new weekly record", 23 Dec 2026. https://www.hellenicshippingnews.com/hormuz-ship-attacks-reach-new-weekly-record/ (raw: `misc/hsn*.json`) [BBC-HRZ]
- [GC-JIZ] (link in item 11).
- gCaptain, "Tanker Attacks Mount Off Iraq as Gulf Shipping Faces Sustained Onslaught", 23 Dec 2026. https://gcaptain.com/tanker-attacks-mount-off-iraq-as-gulf-shipping-faces-sustained-onslaught/ (raw: `gc/gc1.json`) [GC-IRQ]
- gCaptain (Reuters), "Two Tankers Attacked Off Oman, UKMTO Says", 24 Dec 2026. https://gcaptain.com/two-tankers-attacked-off-oman-ukmto-says/ (raw: `gc/gc1.json`) [GC-OMN]
- Zawya (Reuters), "Qatar's Nakilat assesses damage after an LNG tanker was hit in Gulf", 23 Dec 2026. https://www.zawya.com/en/business/qatars-nakilat-assesses-damage-after-an-lng-tanker-was-hit-in-gulf-3154691 (raw: `zw/qatars-nakilat-assesses-damage-after-an-lng-tanker-was-hit-in-gulf-3154691.html`) [R-NAK]
- EnterpriseAM Infrastructure, "Adnoc wants older LNG carriers for its Hormuz runs as war risk keeps Gulf shipping costs high", 24 Dec 2026. https://enterpriseam.com/infrastructure/2026/12/24/adnoc-wants-older-lng-carriers-for-its-hormuz-runs-as-war-risk-keeps-gulf-shipping-costs-high/ (raw: `eam/infra1.json`) [EAI-ADNOC]
- [EAI-LEH] (link in item 2).

**Verbatim quotes**
- "At least 13 vessels, mostly oil tankers, were attacked between 14 and 20 December. That is the largest weekly number of strikes reported to UKMTO, a part of the Royal Navy that monitors ship security incidents, since the US-Israel war with Iran began in February." [BBC-HRZ]
- "Data from trade intelligence firm Kpler shows the amount of oil flowing through the Strait of Hormuz has remained at around 11.7 million barrels per day over the latest month." [BBC-HRZ]
- "The British navy-affiliated UKMTO said local authorities had reported a tanker struck by an unknown projectile while at anchor 22 nautical miles north of Oman's Sohar." [GC-OMN]
- "Rates for very large crude carriers hauling oil from the Gulf to China stood at Worldscale 700 on Monday, nearly 10x their 2025 average of 73, though down from October's record of 1.4k, according to SSY data cited by Reuters." [EAI-ADNOC]

**Why it matters for Egypt shippers (analysis).** Nothing here reopens Jebel Ali for Egyptian cargo: keep Egypt–UAE, Qatar, Kuwait and Bahrain shipments on Jeddah or Dammam land bridges, or on Omani ports with onward trucking. Attacks on LNG carriers matter for Egypt as a gas importer (item 6), since each scare lifts spot LNG. The six-month estimate is the planning number for anyone waiting to move Gulf volumes back to direct services: even a ceasefire in early 2027 would not restore normal Gulf schedules before the second half of the year.

**Status: VERIFIED** as reported by UKMTO (via BBC, Reuters and gCaptain), Nakilat and the cited data firms. Attackers are mostly described as "unknown projectile"; attribution to Iran is the reporting outlets' context, not UKMTO's.

---

## 13. Corridors west, south and east: Libya's reserves fall about USD 6 bn in 11 months with the Fed cut-off still in place; Sudan is Egypt's top Nile Basin market; Iraq and Turkey to start the USD 17 bn Development Road in early 2027

**What changed since last week.** Last week: the Fed's suspension of dollar dealings with the Central Bank of Libya and the IMF's downgrade (Issue 006, item 15). New this week: the IMF's figures on Libya's deficit and reserves, a budget vote date, a pipeline reopening, and the Iraq–Turkey corridor decision. Nothing new was found on Egypt–Sudan transport links or on Egypt–Gulf land corridors beyond item 11.

**Summary.**
- **Libya (IMF staff statement of Mon 21 Dec and Reuters, via EnterpriseAM MENA+, 23 Dec).**
  - Libya's 2026 deficit is on course to top **25% of GDP**. Reserves shrank by about **USD 6 bn in the 11 months to November**.
  - Without a change of course, IMF staff see deficits passing 30% of GDP and another USD 6 bn leaving reserves in an average year.
  - The Fed's halt locks the central bank out of accounts holding about two-thirds of its accessible reserves (Reuters, as in Issue 006). A US official linked it to the process behind the appointment of the new governor, Fawzi Abu Khazam.
  - The central bank handles about 90% of state revenue. The eastern parliament is due to vote next week on a LYD 204.5 bn unified budget for 2027.
  - Fuel subsidies take a third of oil revenues.
- **Libyan oil (NOC chairman via Reuters/Zawya, 24 Dec).** The Al-Hamada–Zawiyah crude pipeline, shut by an armed group in October, has reopened.
- **Sudan.** Egypt exported USD 968.8 mn to Sudan in 2025 (+9.6%), its top Nile Basin market (item 7).
- **Iraq–Turkey (EnterpriseAM MENA+, 25 Dec).** The two transport ministers signed the minutes of a preliminary financing deal in Ankara on Wednesday 23 December. Work on the **USD 17 bn, 1,200 km Development Road** from Grand Faw Port to the Turkish border is to start in January or February 2027. Terms were not published.
- **Rival corridors, for scale (EnterpriseAM Hardhat, 23 Dec).** An IMF working paper (October) found the India–Middle East–Europe corridor would not lower trade costs for nearly 96% of country pairs studied. A ship can take up to 24k containers through the canal in one operation, against as many as 12k for road and rail (Transport Minister El Wazir).
- **East Med politics (EnterpriseAM, 23 Dec).** Libya's eastern parliament ratified the 2019 maritime memorandum with Turkey in October; Egypt's foreign minister called it "absolutely null and void". Egypt and Greece plan technical talks on extending their 2020 boundary agreement.

**Key figures**
- Libya: 2026 deficit above 25% of GDP; reserves down about USD 6 bn (Jan–Nov); 2027 budget LYD 204.5 bn.
- Development Road: USD 17 bn; 1,200 km; start Jan–Feb 2027.
- Egypt's exports to Sudan 2025: USD 968.8 mn.

**Date:** 21–25 Dec 2026.

**Sources**
- EnterpriseAM MENA+, "Libya burns through reserves as US Fed cuts off its central bank from two-thirds of them", 23 Dec 2026. https://enterpriseam.com/menaplus/2026/12/23/libya-burns-through-reserves-as-us-fed-cuts-off-its-central-bank-from-two-thirds-of-them/ (raw: `eam/menaplus.json`; text `eam/menaplus.txt`) [EAM-LBY]
- Zawya (Reuters), "Libya reopens Al-Hamada–AZ Zawiyah oil pipeline, resumes operations", 24 Dec 2026. https://www.zawya.com/en/business/libya-reopens-al-hamadaaz-zawiyah-oil-pipeline-resumes-operations-3178752 (raw: `zw/libya-reopens-al-hamadaaz-zawiyah-oil-pipeline-resumes-operations-3178752.html`) [R-LBYP]
- EnterpriseAM MENA+, "Iraq + Turkey to break ground on USD 17 bn Development Road in early 2027 after reaching financing agreement", 25 Dec 2026. https://enterpriseam.com/menaplus/2026/12/25/iraq-turkey-to-break-ground-on-usd-17-bn-development-road-in-early-2027-after-reaching-financing-agreement/ (raw: `eam/menaplus.json`) [EAM-DR]
- [AF-NILE] (link in item 7); [EAM-HH] (link in item 2).
- EnterpriseAM Egypt, "Who gets a seat at the East Med table? It depends on who's hosting", 23 Dec 2026. https://enterpriseam.com/egypt/2026/12/23/who-gets-a-seat-at-the-east-med-table-it-depends-on-whos-hosting/ (raw: `eam/eg*.json`) [EAM-MED]

**Verbatim quotes**
- "The country's 2026 deficit is on course to top 25% of GDP and reserves shrank by c. USD 6 bn in the 11 months to November, IMF staff said on Monday following an Article IV review." [EAM-LBY]
- "Iraq and Turkey plan to start building the USD 17 bn Development Road in January or February, after their transport ministers signed the minutes of a preliminary financing deal for the 1,200-km corridor in Ankara on Wednesday." [EAM-DR]
- "Then there's the handling: a ship can take up to 24k containers through the canal in one operation, against as many as 12k for road and rail, El Wazir says." [EAM-HH]

**Why it matters for Egypt shippers (analysis).** Libya's payment risk has not eased: reserves are falling, two-thirds of what is left is out of reach, and no fix was reported this week. Keep Libyan buyers on cash in advance or LCs confirmed outside Libya (Issue 006), and watch the 2027 budget vote. Sudan stays a near-USD 1 bn export market, mostly flour and sugar. The Development Road is a long-term competitor for Gulf–Europe cargo, but it is years from carrying freight and its financing terms are not public.

**Status: VERIFIED** as reported by EnterpriseAM (IMF staff statement, Reuters) and Reuters. The IMF statement itself was not read (imf.org refused in earlier weeks).

---

## Also noted (verified, shorter)

- **AGL/MSC offer for Egytrans Nosco: no change.** EnterpriseAM's weekly recap (25 Dec) repeats the 22 December position: the board will call an EGM on voluntary delisting, the date to be set once the FRA clears the report; delisting only if the bidder ends with at least 75% (Issue 006, item 10). No FRA approval of the EGP 12.25 offer and no EGM date were found. Source: EnterpriseAM, "From power plants to robots, a lighter week that still covered a lot of ground", 25 Dec 2026. https://enterpriseam.com/egypt/2026/12/25/from-power-plants-to-robots-a-lighter-week-that-still-covered-a-lot-of-ground/ (raw `eam/eg*.json`) [EAM-WK].
- **Truck axle-load rules: no change.** Still a draft (Issue 006, item 9). No decree, date or fee schedule was found this week.
- **Maersk inland rates after the fuel rise: nothing found.** No Maersk Egypt advisory on inland haulage rates appeared on any fetched page.
- **Titan Egypt's Alexandria plant** meets close to 40% of its fuel needs with alternative fuels, using about 200k tons of waste. EnterpriseAM, 24 Dec [EAM-0224].
- **World Bank:** the government listed manufacturing, food processing, **logistics**, energy, tourism and technology as priority sectors for World Bank cooperation, and is seeking more debt swaps with Germany and Italy. Arab Finance via Zawya, 23 Dec. https://www.zawya.com/en/economy/egypt-discusses-concessional-financing-debt-swaps-with-world-bank-3108554 (raw `zw/egypt-discusses-concessional-financing-debt-swaps-with-world-bank-3108554.html`).
- **Medicine warehouses:** the unified procurement authority plans six strategic medicine warehouses: a central one in the New Administrative Capital and branches for Alexandria and the West Delta, Mansoura, Minya, Qena and Ismailia [DNE-MED].
- **Poverty:** CAPMAS puts the poverty rate at 36.6% for FY2023/24, from 33.5% in 2021/22. EnterpriseAM, 23 Dec [EAM-0223].
- **Saudi crude exports** reached 6.27 mn b/d in October, the highest since February (JODI via Reuters, via EnterpriseAM Saudi, 23 Dec) [EAS-23].
- **Cairo air quality:** Cairo topped a live ranking of the world's most polluted major cities on the morning of 24 December (EnterpriseAM headline, 24 Dec); dusty conditions were forecast to continue.

---

## Upcoming events (verified)

| Date | Event | Source (fetched) |
|---|---|---|
| 28 Dec 2026 | Parliament debates the Customs Law amendments (transit-goods centres) | EnterpriseAM, 27 Dec |
| 28 Dec 2026 | CBE auctions USD 750 mn of one-year dollar T-bills (settles 29 Dec) | Reuters via Zawya, 24 Dec |
| Week of 28 Dec 2026 | Libya's eastern parliament due to vote on the LYD 204.5 bn 2027 budget | EnterpriseAM MENA+, 23 Dec |
| 30 Dec 2026 | EU Deforestation Regulation applies (large and medium operators) (Issue 005) | Maersk via HSN, 8 Dec |
| 31 Dec 2026 | Deadline for new tax-dispute settlement applications (Law 152 of 2026) (Issue 006) | ETA via Zawya, 14 Dec |
| About 31 Dec 2026 | End of the 45-day nitrogen-fertiliser gas price arrangement; no successor announced (derived; Issue 005) | EnterpriseAM, 7 Dec and 27 Dec |
| By end-Dec 2026 | Ministry of Investment and Foreign Trade to announce 2026 export figures (still pending) | DNE via Zawya, 8 Dec |
| 1 Jan 2027 (Fri) | Private-sector minimum wage EGP 8.5k; social insurance ceiling EGP 19.3k and rates 12.5% + 9.5%; Cairo airport departure fee USD 30; new CBAM default values (Egypt iron and steel) and 20% default mark-up; IMSBC Amendment 08-25 mandatory; EU limits on 3-MCPD in baby food | EnterpriseAM, 23 and 27 Dec; Issue 006 |
| 3–4 Jan 2027 | Download CBAM quarterly reports by 3 Jan; CBAM Transitional Declarant Portal closes 4 Jan; Q4 2026 CBAM certificate price published 4 Jan | European Commission, 22 Dec and price page |
| 6 Jan 2027 | Maersk Blue Nile first sailing (Issue 005) | Maersk via HSN, 10 Dec |
| 7 Jan 2027 (Thu) | Coptic Christmas (holiday decree not yet seen) | EnterpriseAM calendar, 27 Dec |
| 9–12 Jan 2027 | Afro Plast, Egypt International Exhibition Center, Cairo | EnterpriseAM calendar, 27 Dec |
| January 2027 | December CPI release (first to include the 10 Dec fuel rise) | EnterpriseAM, 20 Dec |
| Jan–Feb 2027 | Iraq and Turkey to start building the Development Road; European Parliament plenary vote on ETS reform | EnterpriseAM MENA+, 25 Dec; EnterpriseAM, 15 Dec |
| 22 Jan 2027 | Deadline for non-bank lenders to use only FRA-registered debt collectors | EnterpriseAM, 23 Dec |
| 27–28 Jan 2027 | US Fed (26–27 Jan); CBE MPC (28 Jan, or 27 Jan if 28th is a holiday) | HSN, 23 Dec; EnterpriseAM, 20 Dec |
| 29 Jan 2027 | New EU pesticide residue limits (benomyl, carbendazim, thiophanate-methyl) apply | EnterpriseAM calendar, 27 Dec |
| 1 Feb 2027 | Authorised CBAM declarants start buying certificates (central platform from February) | European Commission price page; EnterpriseAM, 15 Dec |
| 1–3 Feb 2027 | Agri Expo, Cairo International Convention Center | EnterpriseAM calendar, 27 Dec |
| After Lunar New Year 2027 (mid-Feb) | Updated Gemini network phased in (Issue 006) | Maersk via HSN, 16 Dec |
| **15 Mar 2027** | **Higher Suez Canal surcharges apply (container ships 17%)** | EnterpriseAM, 27 Dec |
| End-Q1 2027 | Hapag-Lloyd aims for 100% Suez routing; Maersk hopes to have all services back by March | S&P Global via HSN, 22 Dec; EnterpriseAM, 27 Dec |
| 30 Mar–1 Apr 2027 | EGYPES, Cairo; Ganope to offer nine exploration areas | EnterpriseAM, 27 Dec |
| End-Mar 2027 | Next fuel pricing committee meeting (no rise in January) | EnterpriseAM, 27 Dec |
| Apr 2027 | Tenth of Ramadan dry port and logistics hub to begin operations | EnterpriseAM calendar, 27 Dec |
| 5 May 2027 | Revised EU difenoconazole residue limits apply | EnterpriseAM calendar, 27 Dec |
| 21 May 2027 | EU non-OECD waste-export ban applies; Egypt listed for ferrous scrap (Issue 006) | EnterpriseAM, 17 Dec; EUROFER via HSN, 23 Dec |
| 1 Jul 2027 | First public-sector minimum wage rise under the new programme | EnterpriseAM, 27 Dec |
| 8 Dec 2027 | End of the ACID waiver for transit cargo (Issue 005) | EnterpriseAM, 7 Dec |
| 14 Dec 2027 | EU Forced Labour Regulation's product ban starts applying | EnterpriseAM calendar, 27 Dec |
| 31 Dec 2027 | Jordan's use of Egypt's FSRUs ends (extended; the 27 Dec calendar still shows 2026) | EnterpriseAM, 20 Dec |
| June 2030 | End point of the National Economic Transformation Programme targets | EnterpriseAM, 27 Dec |

---

## Not verified / dropped

**Not verified (do not publish as fact):**
- **What the transformation programme says on trade, customs, exports, logistics and ports.** The programme document (ent.news) and the Cabinet statement (cabinet.gov.eg) were refused by the proxy. A search result pointed to an Ahram Online factbox listing measures (amending the executive regulations of the Import and Export Law in 2027; a "TradeTech Sandbox"; a services exports council; national risk-management and cargo-tracking platforms for customs in 2027–2029), but **that page was not fetched** (host refused in earlier weeks), so none of it is in item 1. No export-value target for 2030 was read on any fetched page.
- **The programme's inflation target:** 5% (±2 pp) per EnterpriseAM's reading of the document, 7% per the Cabinet statement as reported by WAM and Arab Finance.
- **SCA circular numbers and text** for the 15 March 2027 surcharges; **any SCA figure for 16–27 December** or a December total; **any 2027 rebate**. SCA site blocked.
- **Customs bill details** beyond EnterpriseAM's summary (article numbers, instalment payment of duty on production lines, fines): seen only in search results on hosts that could not be fetched.
- **The CBE's own exchange-rate page and rate sheet.** The 53.98 sell rate is EnterpriseAM's market table; its year-end article says 53.93 for 24 December. 53.88 is an aggregator rate.
- **December inflation preview:** no analyst forecast newer than Issue 006 was found.
- **Official holiday decree for Coptic Christmas (Thu 7 Jan 2027)** and any bridging day: not found.
- **2026 full-year export figures** (promised by end-December): not on any fetched page. **Export support (EDF) payouts or rule changes:** none found.
- **GOEIC Decree 559 follow-up, ACI/ACID or Nafeza notices, tariff changes, new import or export procedures from 1 January 2027:** none found.
- **What follows the fertiliser gas-price arrangement after about 31 December**, and any fertiliser export rule for January.
- **Drewry World Container Index for 24 December** and any Egypt-specific freight rate update: not found (HSN stopped on 24 Dec; Loadstar and Splash247 blocked).
- **Maersk Egypt inland haulage rates** after the 10 December fuel rise: nothing found.
- **Red Sea Express (X-Press Feeders, TS Lines, RCL):** still no Egyptian port named and no start date (unchanged from Issue 006).
- **Jizan tanker:** vessel name, damage and attacker; whether it is the same event as the Jazan pier hit. **Lilac sinking:** attacker still not established; no update.
- **Egytrans Nosco:** FRA approval of the tender offer and the EGM date.
- **Truck axle-load rules:** still a draft.
- **Sidi Kerir:** extent of the weather disruption to loadings (one line in a tanker market report).
- **Jordan FSRU end date:** EnterpriseAM's calendar says 31 December 2026; its 20 December report said extended to 31 December 2027. We keep 2027.
- **Gemini port-level changes; Damietta and Abu Qir ETS transhipment listing in practice; customs circular number for the ACID transit waiver; Nafeza live-tracking launch date** (carried over; no update).

**Dropped (verified but not material for freight, or outside scope):**
- QNB Egypt's EGP 15 bn sustainability bonds (EBRD), OCI/Orascom merger notes, CPME SPAC, Qalaa/ERC stake, Amer Group/ANC listing, Misr Life/Amenli, FRA e-KYC approvals, debt-collector register ruling, Benya towers MoU, Qatari Diar CityGate contracts, Ariika franchise, Nile Air CEO, Petromin battery swapping, GAFI–Egypt Post document delivery, military production revenues, gold prices, EGX daily closes, Red Sea real-estate and lifestyle features, Cairo Art Book Fair, sports and entertainment listings.
- US chip export bill, US–China truce extension, Cuba build-up, SpaceX, global markets and central banks, Russian LNG and EU ban, Venezuela tankers, Jones Act, Indian shipbuilding, Abha airport PPP, Saudi World Cup venues and equities, Gulf debt issuance and wealth reports, Qatar and Algeria budgets, Lebanon and Syria items, Sohar container expansion, DP World's San Antonio (Chile) investment, Oman–Pakistan trade pacts, Transnet results.
