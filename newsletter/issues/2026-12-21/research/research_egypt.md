# Research desk: Egypt and MEA region (Mon 14 December to Mon 21 December 2026)

Prepared Tuesday 22 December 2026 for The Rockit Manifest, Issue 006 ("Voyage 006", dated Monday 21 December, released late on Tuesday 22 December). Material published on 22 December is included where useful and flagged "22 Dec".

**Baseline.** Last week's file (`newsletter/issues/2026-12-14/research/research_egypt.md`, Issue 005) is the baseline. Items from it are repeated only where something changed, and each such item says what changed.

**Method.** Stories were found through publisher WordPress JSON feeds (EnterpriseAM Egypt and Infrastructure editions, gCaptain, Hellenic Shipping News) and Zawya's own sitemaps (English December article sitemap and news sitemap). WebSearch was not needed this week. Every figure below was read on a page fetched with plain `curl -sL --max-time 30` through the environment proxy, and text was extracted with `python3 -I` (scripts kept in a separate folder). Raw files are in `/tmp/claude-0/-home-user-rockit-campaign-media/e409c415-98de-5b00-884f-7e656e00fd5a/scratchpad/research_egypt_006/raw/`, and file names are given per item. Arithmetic of our own is marked "derived". No RTSL customer data is used.

## Hosts that did not work this week

- **suezcanal.gov.eg: still blocked (unchanged).** The SCA news index returned a Cloudflare "Attention Required!" page (HTTP 403, 4,552 bytes; raw `sca/sca.html`). This week's canal figures come from an SCA statement as reported by Arab Finance (item 2).
- **cbe.org.eg: still blocked (unchanged).** "Request Rejected", 269 bytes (raw `sca/cbe.html`). The CBE exchange rate used in item 1 is as quoted by EnterpriseAM from CBE data.
- **New this week: the bare host `zawya.com` is refused by the proxy** (HTTP 403 at connect, for `zawya.com/sitemap.xml`). The `www.zawya.com` host works normally and was used for everything.
- **Not retried (refused or blocked in Issues 004–005):** imf.org, container-news.com, seatrade-maritime.com, foodbusinessmea.com, aircargoweek.com, ajot.com, english.ahram.org.eg, egypttoday.com, dailynewsegypt.com, arabfinance.com, sis.gov.eg, sczone.eg, customs.gov.eg, nafeza.gov.eg, goeic.gov.eg, capmas.gov.eg, mof.gov.eg, lloydslist.com, eur-lex.europa.eu, Egyptian bank sites. Daily News Egypt and Arab Finance were read through their Zawya syndication.

**Sources that worked:** enterpriseam.com WordPress JSON, Egypt edition, 14–22 Dec (`eam/eg*.json`–`eam/eg*.json`; text `eam/eg.txt`) and Infrastructure edition (`eam/infra*.json`, `eam/infra*.json`; text `eam/infra.txt`); www.zawya.com articles found through its sitemaps (sitemaps `zw/en_dec.xml`, `zw/news.xml`; URL list `zw/urls.txt`; articles `zw/*.html`; combined text `zw/zw_all.txt`); gcaptain.com JSON (`gc/gc*.json`, `gc/gc*.json`); hellenicshippingnews.com JSON, 13 pages back to 14 Dec (`misc/hsn1.json`–`misc/hsn13.json`); open.er-api.com (FX aggregator only, item 1; raw `misc/erapi.json`).

**Context.** The war around Hormuz has intensified (15 ships hit in a week). In the Red Sea, the Houthi–Saudi war has now reached Saudi Red Sea ports (Jazan pier hit on 20 Dec), and a tanker was sunk off Djibouti on 16 Dec (item 13). Despite that, container lines kept returning to Suez through early December (item 2).

---

## 1. CBE holds rates on 17 December (deposit 20%, lending 21%), against most local forecasts; CBE market rate EGP 54.20 per USD; next MPC 28 January

**What changed since last week.** Last week the MPC was **upcoming** (Thu 17 Dec), and a hike looked possible after November inflation (14.3% urban) and the 10 December fuel rise (Issue 005, items 2 and 4). The MPC **held**. We also now have a **CBE** exchange rate (as quoted by EnterpriseAM from CBE data). Last week we only had Reuters conversion rates and an aggregator rate.

**Summary.**
- **Decision (CBE statement, via EnterpriseAM, Reuters and Arab Finance, 18 and 20 Dec).** On Thursday 17 December the MPC left all rates unchanged:
  - overnight deposit rate 20.0%
  - overnight lending rate 21.0%
  - main operation and discount rate 20.5%
- **The forecasts were split.** Four of the six local analysts EnterpriseAM polled had expected another 100 bp. Deutsche Bank, Emirates NBD and NBK called a hold. Reuters says its poll showed most analysts expected a hold.
- **The CBE's reasoning.**
  - October's "preemptive" hike is enough to keep policy tight while the fuel rise feeds through.
  - It brings back the "sufficiently positive real interest rate margin" wording.
  - Fuel prices and an unfavourable base effect will push December inflation up. The CBE expects disinflation to start in Q1 2027, reaching its 7% (±2 pp) target on average in Q4 2027.
  - Upside risks it names: "escalating regional hostilities, tighter global financial conditions, and a higher-than-expected passthrough from administered price increases".
- **Growth.** Real GDP grew 4.9% in Q3 2026 (4.7% in Q2). The CBE projects about 5.1% for FY2026/27 (CBE via Arab Finance/Zawya, 21 Dec).
- **Exchange rate (CBE data, as quoted by EnterpriseAM, 20 Dec).**
  - CBE average market rate on Thu 17 Dec: **USD 1 = EGP 54.20 (sell)**
  - That compares with 56.09 on 29 October, the day of the last hike: about 3.4% cheaper (EnterpriseAM's math).
  - Range so far in December: 53.97–54.37
  - ExchangeRate-API aggregator mid-rate: **53.931851**, last updated Tue 22 Dec 2026 00:02:31 UTC (aggregator, not a bank rate; **22 Dec**)
- **Real rate.** 20% minus November's 14.3% = 5.7 pp. EnterpriseAM puts it at 4.7–5 pp if December inflation lands near the 15% that Deutsche Bank (about 15%), Emirates NBD (15.3%) and the IMF expect. December CPI is due in January.
- **Cuts.**
  - Deutsche Bank: hold through Q1 2027, then 100 bp a quarter to 17% by end-2027
  - Emirates NBD: first cut in July, 16.5% by year-end
  - NBK: 400 bp in 2027
- **Next meeting.** 28 January, or 27 January if the 28th is declared a public holiday (CBE schedule, via EnterpriseAM).
- **One discrepancy.** Reuters (18 Dec) dates the fuel rise to "December 9". Last week Reuters said the early hours of Wednesday 10 December. Keep 10 December.

**Key figures**
- Overnight deposit / lending / main operation: 20.0% / 21.0% / 20.5% (unchanged).
- USD/EGP: 54.20 sell (CBE average market rate, 17 Dec, via EnterpriseAM); 53.9319 (aggregator, 22 Dec 00:02 UTC).
- GDP: 4.9% (Q3 2026); about 5.1% forecast (FY2026/27). Next MPC: 28 Jan 2027.

**Date:** MPC Thu 17 Dec 2026; reported 18–21 Dec 2026.

**Sources**
- EnterpriseAM Egypt, "CBE holds rates at 20%, saying October's preemptive hike keeps policy tight as the fuel increase feeds through", 20 Dec 2026. https://enterpriseam.com/egypt/2026/12/20/cbe-holds-rates-at-20-saying-octobers-preemptive-hike-keeps-policy-tight-as-the-fuel-increase-feeds-through/ (raw: `eam/eg*.json`) [EAM-MPC]
- EnterpriseAM Egypt, "MPC leaves key policy rates unchanged" (weekly recap), 18 Dec 2026. https://enterpriseam.com/egypt/2026/12/18/mpc-leaves-key-policy-rates-unchanged/ (raw: `eam/eg*.json`) [EAM-WK]
- Zawya (Reuters), "Egypt central bank holds rates steady as inflation accelerates", 18 Dec 2026. https://www.zawya.com/en/economy/egypt-central-bank-holds-rates-steady-as-inflation-accelerates-3030314 (raw: `zw/egypt-central-bank-holds-rates-steady-as-inflation-accelerates-3030314.html`) [R-MPC]
- Zawya (Arab Finance), "Central Bank of Egypt keeps interest rates unchanged in final meeting of 2026", 18 Dec 2026 (raw: `zw/central-bank-of-egypt-keeps-interest-rates-unchanged-in-final-meeting-of-2026-3026420.html`) [AF-MPC]
- Zawya, "CBE forecasts Egypt's GDP growth at 5.1% in FY2026/27", 21 Dec 2026 (raw: `zw/cbe-forecasts-egypts-gdp-growth-at-5.1-in-fy202627-3085012.html`) [ZW-GDP]
- ExchangeRate-API open endpoint, USD base, last update 22 Dec 2026 00:02:31 UTC. https://open.er-api.com/v6/latest/USD (raw: `misc/erapi.json`) [ERAPI]

**Verbatim quotes**
- "The Central Bank of Egypt's (CBE) Monetary Policy Committee (MPC) left the overnight deposit rate at 20.0% and the lending rate at 21.0% on Thursday, with the main operation and discount rates unchanged at 20.5%" [EAM-MPC]
- "The CBE's average market rate put the greenback at EGP 54.20 (sell) on Thursday, down from 56.09 on 29 October, the day of the hike, according to CBE data" [EAM-MPC]
- "The MPC meets on 28 January, or on 27 January if the 28th is declared a public holiday, according to the CBE's schedule." [EAM-MPC]

**Why it matters for Egypt shippers (analysis).** Importers' EGP financing costs are unchanged until at least late January. The pound is steady at about 54, roughly 3% stronger than at end-October. A hike remains possible on 28 January if December CPI (the first with the fuel rise) surprises, so keep EGP quotes short-dated through January. Rate cuts are a 2027 story at the earliest (Q2 or Q3 on bank forecasts). They are not a reason to delay clearing or to carry stock in bonded warehouses.

**Status: VERIFIED** as reported by EnterpriseAM, Reuters and Arab Finance, all citing the CBE statement. **The exchange rate is EnterpriseAM quoting CBE data.** The CBE page itself was not read (WAF). The 53.93 figure is an aggregator rate.

---

## 2. Suez Canal: SCA says revenue doubled to USD 373 mn in 1–15 December (726 vessels); Windward puts Suez at 50% of container Suez/Cape crossings; Gemini network changes after Lunar New Year

**What changed since last week.** Last week **no SCA December figure** could be read (site blocked; Issue 005, item 8). This week the SCA chairman's figures for 1–15 December were published via Arab Finance. Also new this week: Windward's share-of-routing data, Xeneta's capacity estimate and the Maersk/Hapag-Lloyd Gemini network update. Drewry's weekly transit count (68 in the week to 6 Dec) was not updated on the pages read.

**Summary.**
- **SCA, 1–15 December (SCA statement, via Arab Finance/Zawya, 16 Dec).** Chairman Osama Rabie gave these figures at the general assembly of the Arab Federation of Chambers of Shipping:
  - revenue **USD 373 mn** (+100.5% y-o-y, from USD 186 mn)
  - **726 vessels** with 45.6 mn net tons (531 vessels and 23.2 mn tons a year earlier)
  - about 48 vessels a day and about USD 514k per vessel (both derived). The November full month was 1,550 transits and USD 780 mn (Issue 004), or about 52 a day (derived).
  - Rabie credits "the resumption of transits by major shipping lines" and says the canal is ready for the full return of services.
- **Routing share (Windward via HSN, 21 Dec).**
  - Suez took 29% of container ships' combined Suez and Cape crossings in September, 37% in October, 47% in November and **50% in the two weeks to 6 December**
  - Other merchant traffic stayed at about 25% via Suez
  - Cape roundings fell to about 82 a week, from about 110 in September
  - Two European lines drove the shift (one reached 57% via Suez in November). Most East Asian lines and an Israel-affiliated line stayed on the Cape; Chinese-owned lines are returning.
  - Each Suez passage saves about 11 days against the Cape route to Gibraltar
- **Capacity and reliability (Xeneta via HSN, 14 Dec; Bloomberg via gCaptain, 13 Dec).** Scheduled weekly Red Sea capacity is back to **74%** of August 2023 levels, and about 1 mn TEU of ship capacity has been freed. Xeneta's Peter Sand expects a full return to look like 130–140% of pre-crisis capacity ("we are at the halfway point"). Far East–Europe services are 8.8 days shorter via Suez on paper, but delays averaged 7.5 days in November and only 4% of arrivals were on time.
- **Gemini update (Maersk via HSN, 16 Dec).** Maersk and Hapag-Lloyd will phase in an updated Asia–Europe and India/Middle East–Europe network, with its intra-regional shuttles, "gradually after the Lunar New Year 2027". It has "leaner rotations and more buffer" and targets reliability above 90%. Port-level details (including any Egypt or Med hub changes) are to come "in the coming months".
- **Rebates.** No new SCA rebate or 2027 tariff circular was found on any fetched page.

**Key figures**
- SCA 1–15 Dec: USD 373 mn (+100.5%); 726 vessels; 45.6 mn net tons.
- Container Suez share: 50% (2 weeks to 6 Dec), up from 29% (September). Red Sea scheduled capacity: 74% of pre-crisis.

**Date:** SCA statement reported 16 Dec 2026; Windward 21 Dec; Xeneta 14 Dec; Maersk 16 Dec.

**Sources**
- Zawya (Arab Finance), "Suez Canal revenues surge 100.5% in first 15 days of December", 16 Dec 2026. https://www.zawya.com/en/business/north-africa/suez-canal-revenues-surge-100.5-in-first-15-days-of-december-2960565 (raw: `zw/suez-canal-revenues-surge-100.5-in-first-15-days-of-december-2960565.html`) [AF-SCA]
- Hellenic Shipping News (Windward), "Container Ships Return to the Suez, Now Using it as Often as the Cape", 21 Dec 2026. https://www.hellenicshippingnews.com/container-ships-return-to-the-suez-now-using-it-as-often-as-the-cape/ (raw: `misc/hsn*.json`) [WW-SUEZ]
- Hellenic Shipping News (Xeneta), "Scheduled Red Sea capacity is at nearly three quarters of pre-crisis levels, but don't bank on the relief yet", 14 Dec 2026. https://www.hellenicshippingnews.com/scheduled-red-sea-capacity-is-at-nearly-three-quarters-of-pre-crisis-levels-but-dont-bank-on-the-relief-yet/ (raw: `misc/hsn*.json`) [XEN-RS]
- gCaptain (Bloomberg), "Global Trade Chases AI Demand With Suez Transits Nearing Normal", 13 Dec 2026. https://gcaptain.com/global-trade-chases-ai-demand-with-suez-transits-nearing-normal/ (raw: `gc/gc*.json`) [GC-SUEZ]
- Hellenic Shipping News (Maersk), "Maersk and Hapag-Lloyd build further resilience into customers' supply chains with updated Gemini network", 16 Dec 2026. https://www.hellenicshippingnews.com/maersk-and-hapag-lloyd-build-further-resilience-into-customers-supply-chains-with-updated-gemini-network/ (raw: `misc/hsn*.json`) [MSK-GEM]

**Verbatim quotes**
- "Suez Canal revenues climbed by 100.5% year-on-year (YoY) to $373 million in the first 15 days of December 2026, up from $186 million in the corresponding period of 2025" [AF-SCA]
- "Windward crossing records show that 29% of container ships' combined Suez and Cape crossings went through the Suez Canal in September. The transit count increased to 37% in October and 47% in November, then reached 50% during the two weeks leading up to December 6." [WW-SUEZ]
- "the new network will be phased in gradually after the Lunar New Year 2027, as the changes affect many existing services, especially on Asia-Europe." [MSK-GEM]

**Why it matters for Egypt shippers (analysis).** Canal traffic and revenue have doubled on a year ago. That is good for Port Said and Damietta transhipment connectivity and for EGP stability via FX inflows. Reliability has not improved yet (4% on time on Far East–Europe), so do not plan Egypt-bound Asian cargo on published transit times. Ask carriers now which Gemini strings will call Port Said, Damietta or Sokhna after Lunar New Year (mid-February). Windward notes that the new Houthi threats against Saudi ports came after its data cut-off (item 13).

**Status: VERIFIED** as reported (the SCA statement via Arab Finance; Windward, Xeneta and Maersk statements via HSN). **Not read:** the SCA release itself (site blocked). Per-vessel and per-day figures are derived.

---

## 3. Freight rates into Egypt: online carrier prices show Asia–Egypt imports up to 20 times export rates; Drewry Shanghai–Genoa +15% to USD 6,670/40' on 17 December

**What changed since last week.** Shanghai–Genoa moved from USD 5,793 (10 Dec, Issue 005, item 8) to **USD 6,670** (17 Dec). New this week: Egypt-specific online carrier prices (Ocean-Rate, a commercial platform).

**Summary.**
- **Drewry WCI, Thu 17 Dec (via HSN, 19 Dec).**
  - Composite +6% to USD 4,609/40', the third weekly rise
  - Shanghai–Genoa **+15% to USD 6,670**; Shanghai–Rotterdam +15% to USD 4,869
  - Drivers: carrier surcharges, frontloading before Chinese New Year, and contract season. Only one blank sailing was announced for the following week. Carriers have announced higher January FAK rates and PSS, and Drewry "expects rates to increase further in the coming weeks."
  - Drewry's Hind Chitty (Bloomberg via gCaptain, 13 Dec) expects the upward momentum to be "difficult to sustain" as capacity returns and demand weakens.
- **Egypt port pairs (Ocean-Rate, press release via HSN, 14 Dec; searches dated 12–13 Dec).** These are prices offered on carriers' own websites for named sailings, including ocean freight and origin charges, per 40':
  - Ningbo–Damietta USD 9,178; Busan–Damietta USD 7,679
  - Alexandria–Rotterdam or Valencia USD 465
  - Nhava Sheva–Ain Sokhna USD 5,801, against USD 986 in the other direction
  - Every Maersk sailing checked from Port Klang to Alexandria was sold out, and Maersk showed no open sailings into Ain Sokhna from China, India, Jebel Ali or Dammam
- **Derived ratios.** Ningbo–Damietta is about 19.7 times Alexandria–Rotterdam. Nhava Sheva–Sokhna is about 5.9 times the reverse.

**Key figures**
- WCI 17 Dec: Shanghai–Genoa USD 6,670 (+15%); composite USD 4,609. Genoa is +38.9% since 26 Nov (USD 4,802, Issue 004; derived).
- Ningbo–Damietta USD 9,178/40' against Alexandria–Rotterdam USD 465 (online prices, 12–13 Dec).

**Date:** 14 and 19 Dec 2026 (publications); data 12–13 Dec and 17 Dec.

**Sources**
- Hellenic Shipping News (Drewry), "Drewry: World Container Index Up 6% Last Week", 19 Dec 2026. https://www.hellenicshippingnews.com/drewry-world-container-index-up-6-last-week-2/ (raw: `misc/hsn*.json`) [DRW-WCI3]
- Hellenic Shipping News (Ocean-Rate), "Container prices into Egypt run up to 20 times export rates, carrier data shows", 14 Dec 2026. https://www.hellenicshippingnews.com/container-prices-into-egypt-run-up-to-20-times-export-rates-carrier-data-shows/ (raw: `misc/hsn*.json`) [OR-EG]
- [GC-SUEZ] (link in item 2) for Drewry's Hind Chitty.

**Verbatim quotes**
- "spot rates from Shanghai to Rotterdam and Shanghai to Genoa increased 15% to $4,869 and $6,670 per 40ft container, respectively, following the implementation of carrier surcharges." [DRW-WCI3]
- "A 40-foot container from Ningbo to Damietta was offered at $9,178 and from Busan at $7,679, while the same box from Alexandria to Rotterdam or Valencia was $465." [OR-EG]

**Why it matters for Egypt shippers (analysis).** Asia–Med rates rose about 39% in three weeks into Chinese New Year and contract season, and carriers have filed more January increases. Importers booking for January should lock space early: some Maersk sailings to Alexandria and Sokhna were sold out on the dates checked. For exporters, the steep imbalance (empty boxes flowing back to Asia and Europe) makes Egypt–Europe export rates cheap. That is an opening for agricultural and building-materials exporters to price aggressively into the EU. Push for index-linked 2027 import contracts rather than locking in December levels.

**Status: VERIFIED** for Drewry. **Ocean-Rate is a commercial platform's press release**: the prices are point-in-time online offers, not contract rates. Cite them as such.

---

## 4. GOEIC importer register: Decree 559 of 2026 lets trademark licensees register; five-business-day deemed approval; filing via embassies

**What changed since last week.** New. Last week's customs items (ACID transit waiver, Nafeza live tracking; Issue 005, item 5) are unchanged, with no follow-up found.

**Summary.**
- **Decree (Ministry of Investment and Foreign Trade statement via Arab Finance/Zawya, 21 Dec; EnterpriseAM, 22 Dec).** Minister Mohamed Farid issued Ministerial Decree **No. 559 of 2026**, published in the Official Gazette "last week" (EnterpriseAM). It amends the 2016 rules (Decree No. 43 of 2016) governing GOEIC's register of foreign factories and brand owners eligible to export to Egypt.
- **Who can register.** Besides factories and brand owners, the register now covers entities licensed to use a trademark owned by someone else (licence or usufruct).
- **Release rule (unchanged in substance).** Goods imported for trade are released only if they come from a GOEIC-registered factory, a registered brand owner or its distribution centres, or a registered trademark licensee. Imports approved by the Egyptian Drug Authority are exempt.
- **Documents.** The application must be submitted by the factory's legal representative or an authorised agent, with proof of legal status, operating licence and trademark ownership. A quality-control system certificate is required from a body recognised by the IAF or an equivalent.
- **Procedure.**
  - Filing is in person or on GOEIC's website. For the first time, documents can also be filed through Egyptian embassies or consulates, with GOEIC's date of receipt counting as the application date.
  - Registration takes effect on submission unless GOEIC issues a reasoned rejection within **five business days**. Applicants are then notified within two further business days.
  - Documents with validity periods must be renewed within 30 days of expiry.

**Key figures**
- Decree No. 559 of 2026 (amends Decree No. 43 of 2016). Rejection window: 5 business days; notification: +2 business days; renewal: within 30 days of expiry.

**Date:** Gazette publication in the week of 14 Dec (per EnterpriseAM); reported 21–22 Dec 2026.

**Sources**
- Zawya (Arab Finance), "Egypt amends registration rules for foreign companies exporting to local market", 21 Dec 2026. https://www.zawya.com/en/economy/egypt-amends-registration-rules-for-foreign-companies-exporting-to-local-market-3085811 (raw: `zw/egypt-amends-registration-rules-for-foreign-companies-exporting-to-local-market-3085811.html`) [AF-GOEIC]
- EnterpriseAM Egypt, "Egytrans Nosco to ask shareholders to vote on delisting…" (PSA #1), 22 Dec 2026. https://enterpriseam.com/egypt/2026/12/22/egytrans-nosco-to-ask-shareholders-to-vote-on-delisting-once-africa-global-logistics-offer-succeeds/ (raw: `eam/eg*.json`) [EAM-0222]

**Verbatim quotes**
- "Under the amended regulations, imported goods intended for commercial purposes may only be released if they are produced by factories registered with GOEIC, imported by registered brand owners or their distribution centers, or brought in by registered entities authorized to use the relevant trademarks." [AF-GOEIC]
- "The registration process takes effect upon submission unless the organization issues a reasoned rejection within five business days." [AF-GOEIC]
- "If you import a foreign brand under license, you can now apply to join the register that clears those goods into the country." [EAM-0222]

**Why it matters for Egypt shippers (analysis).** This closes a long-standing gap for licensed-brand importers: consumer goods made under licence by a third party can now be registered without the brand owner's own factory being listed. Clearing agents should check that shipments held for "unregistered factory" can now be released under the licensee route. Suppliers can file through consulates, and silence after five business days counts as approval. Both should shorten pre-shipment lead times for new suppliers.

**Status: VERIFIED** as reported by Arab Finance (ministry statement) and EnterpriseAM. The Gazette text and the GOEIC site were not read (goeic.gov.eg refused in earlier weeks).

---

## 5. EU rules for Egyptian exporters: new CBAM default values for Egyptian iron and steel from 1 January 2027; EU keeps ferrous scrap flowing to Egypt after May 2027, but not copper or aluminium; ETS reform stalls and EUAs dip below EUR 80

**What changed since last week.** Last week (Issue 005, item 14) EU states had "failed to agree" ETS reform (FT via EnterpriseAM) and the EP vote had slipped to January–February. New this week:
- the Council failure date (12 Dec), the price reaction and the hand-over to the Lithuanian presidency
- the **CBAM default-value amendment** naming Egyptian iron and steel
- the **EU waste-export list**, which was due "end-2026" in Issue 004 and has now been adopted

**Summary.**
- **CBAM (European Commission statement, via EnterpriseAM, 22 Dec).**
  - The Commission adopted an amendment to its CBAM default values. It revises the values for iron and steel goods from Egypt, cement from Turkey, and the indirect-emissions factor. The new values apply to imports from **1 January 2027**. The text is not yet in the Official Journal.
  - EU importers can use default or actual values. The mark-up on defaults for iron and steel, cement, aluminium and hydrogen doubles to 20% in 2027 (from 10%) and reaches 30% from 2028.
  - Authorised declarants start buying CBAM certificates on **1 February 2027**.
- **Waste-export list (Commission delegated regulation adopted 15 Dec, posted 16 Dec, via EnterpriseAM, 17 Dec).**
  - After the EU bans most non-hazardous waste exports to non-OECD countries on **21 May 2027**, EU exporters may still ship to Egypt: iron and steel scrap, wood, rubber, glass and waste cooking oils
  - Refused: non-ferrous metal waste such as copper and aluminium scrap, for lack of proof of "environmentally sound" management
  - Egypt and Morocco are the only Arab countries cleared for ferrous scrap; 25 of 32 applicants were listed
  - No prior notification and consent is needed for Egypt's streams. Every load must go to an Egyptian-licensed recycler. The regulation enters into force 20 days after Official Journal publication and applies from 21 May 2027.
- **ETS (Platts via HSN, 16 Dec).**
  - EU environment ministers failed to agree ETS reform in the early hours of 12 December. The file passes to the Lithuanian presidency, which puts at risk the aim of a political deal by end-Q1 2027.
  - December 2026 EUAs traded at **EUR 79.71/t** at 11:09 GMT on 14 Dec (−2.77%, weakest since mid-July). Platts assessed EUR 81.99 on 11 Dec.
  - The reform package includes an expanded CBAM.

**Key figures**
- CBAM: new Egypt iron and steel defaults from 1 Jan 2027; default mark-up 20% in 2027, 30% from 2028; certificate purchases from 1 Feb 2027.
- EU waste ban: 21 May 2027; ferrous scrap to Egypt allowed; copper and aluminium scrap not.
- EUA Dec-26: EUR 79.71/t (14 Dec).

**Date:** 12–22 Dec 2026.

**Sources**
- [EAM-0222] (link in item 4), section "Default settings". [EAM-CBAM]
- EnterpriseAM Egypt, "EU clears us to keep importing its iron and steel scrap after its May 2027 waste export ban, but not non-ferrous metals", 17 Dec 2026. https://enterpriseam.com/egypt/2026/12/17/eu-clears-us-to-keep-importing-its-iron-and-steel-scrap-after-its-may-2027-waste-export-ban-but-not-non-ferrous-metals/ (raw: `eam/eg*.json`) [EAM-SCRAP]
- Hellenic Shipping News (Platts), "Politics clouds EU ETS reform as Council fails to strike a deal", 16 Dec 2026. https://www.hellenicshippingnews.com/politics-clouds-eu-ets-reform-as-council-fails-to-strike-a-deal/ (raw: `misc/hsn*.json`) [PL-ETS]

**Verbatim quotes**
- "The European Commission has adopted an amendment to its default values under the Carbon Border Adjustment Mechanism (CBAM), revising the values for iron and steel goods from Egypt, cement from Turkey, and the emission factor for indirect emissions" [EAM-CBAM]
- "We're one of only two Arab countries on the list that the EU will let import its ferrous scrap. Morocco is the other, among the 25 countries cleared from the 32 that applied." [EAM-SCRAP]
- "December 2026 EU Allowances were trading at €79.71/mtCO2e ($85.68/mtCO2e) at 1109 GMT on Dec. 14" [PL-ETS]

**Why it matters for Egypt shippers (analysis).**
- **Steel exporters shipping to the EU from January:** the EU importer will either declare actual emissions or pay on the new Egypt defaults plus a 20% mark-up. Mills should get verified actual-emissions data to buyers before the first 2027 shipments.
- **Scrap importers:** the inbound EU ferrous-scrap trade into Alexandria and Damietta continues after May 2027, but copper and aluminium scrap from the EU will stop unless Egypt resubmits.
- **ETS shipping surcharges:** no reform has been agreed, so the current rules (and carrier surcharges based on them) continue for now.

**Status: VERIFIED** as reported by EnterpriseAM (Commission documents) and Platts. **Not read:** the Official Journal texts (eur-lex not tried). How carriers apply the Damietta and Abu Qir transhipment-port listing in practice is still not reported (unchanged from Issue 005).

---

## 6. Trade data: Egypt–G20 trade +24.2% to USD 98.9 bn in January–October; imports from G20 USD 78.3 bn against exports USD 20.6 bn; agricultural exports about USD 11.5 bn in 2026

**What changed since last week.** Last week's trade item used CAPMAS September data and export-council figures (Issue 005, item 11). This week CAPMAS published a G20 breakdown for 10M 2026, and the planning minister gave a 2026 agricultural export total. The ministry's full-year 2026 export figures (due by end-December, per GOEIC) were **not yet published** on any fetched page.

**Summary.**
- **CAPMAS, G20 trade (DNE via Zawya, 15 Dec).**
  - Egypt–G20 trade, January–October: **USD 98.9 bn**, up 24.2% from USD 79.6 bn
  - **Exports** to G20: USD 20.6 bn (+17.7%). Top destinations: Italy USD 3 bn, Türkiye and Saudi Arabia USD 2.9 bn each, the US USD 2.6 bn, the UK USD 1.5 bn.
  - Main export groups: mineral fuels USD 3.2 bn; garments USD 2.4 bn; vegetables and fruit USD 2.2 bn; machinery USD 1.9 bn; fertilisers USD 1.8 bn; plastics USD 1.3 bn
  - **Imports** from G20: USD 78.3 bn (+26.1%). Top suppliers: China USD 19.1 bn, the US USD 15.4 bn, Saudi Arabia USD 9.6 bn, Russia USD 6.7 bn, Germany USD 4.4 bn.
  - Main import groups: mineral fuels USD 22 bn; electrical machinery USD 11.8 bn; iron and steel USD 5.2 bn; vehicles USD 4.6 bn; cereals USD 4.3 bn; plastics USD 3.5 bn
  - Deficit with G20: about USD 57.7 bn (derived)
- **Agricultural exports (Planning Minister Ahmed Rostom, via Arab Finance/Zawya, 16 Dec).** About **USD 11.5 bn** in 2026, covering 405 products to about 167 countries. The National Economic Transformation Programme launch is still set for 24 December.

**Key figures**
- Egypt–G20, 10M 2026: trade USD 98.9 bn (+24.2%); exports USD 20.6 bn (+17.7%); imports USD 78.3 bn (+26.1%).
- Agricultural exports 2026: about USD 11.5 bn.

**Date:** 15–16 Dec 2026.

**Sources**
- Zawya (Daily News Egypt), "Egypt's trade with G20 countries rises 24.2% to $98.9bln in 10M 2026", 15 Dec 2026. https://www.zawya.com/en/economy/egypts-trade-with-g20-countries-rises-24.2-to-98.9bln-in-10m-2026-2942310 (raw: `zw/egypts-trade-with-g20-countries-rises-24.2-to-98.9bln-in-10m-2026-2942310.html`) [DNE-G20]
- Zawya (Arab Finance), "Egypt's agricultural exports rise to $11.5bln in 2026", 16 Dec 2026 (raw: `zw/egypts-agricultural-exports-rise-to-11.5bln-in-2026-2942028.html`) [AF-AGRI]

**Verbatim quotes**
- "the trade between Egypt and Group of Twenty (G20) countries increased to $98.9bn during the first 10 months of 2026, compared with $79.6bn during the same period of 2025" [DNE-G20]
- "The value of Egypt's agricultural exports rose to approximately $11.5 billion in 2026, with 405 agricultural products reaching around 167 countries worldwide" [AF-AGRI]

**Why it matters for Egypt shippers (analysis).** Imports from the G20 are growing faster than exports (+26% against +18%), led by fuel, machinery and steel. China alone supplies USD 19.1 bn, which is why Asia–Egypt import rates (item 3) matter so much. On the export side, Italy, Türkiye, Saudi Arabia and the US are the main lanes. Agricultural exports of about USD 11.5 bn are the base for the January–April citrus and potato peak. Reefer availability out of Alexandria and Damietta is the constraint to watch.

**Status: VERIFIED** as reported by DNE (CAPMAS statement) and Arab Finance (minister's remarks). The CAPMAS release itself was not read.

---

## 7. Ports: Safaga 2 designed for 450k TEU under AD Ports; Sokhna's expanded footprint and terminal capacity now stated; Egyptian ports handled 11.1 mn TEU in 2025; Gargoub zone planning

**What changed since last week.** Last week's Sokhna item (Issue 005, item 7) had **no capacity figures**. A Euronews report (via HSN, 20 Dec) now gives Transport Ministry and World Ports Organization figures. New this week: Safaga expansion details and two government meetings on Gargoub (Issue 005, item 9, covered Irem's Gargoub plot).

**Summary.**
- **Sokhna (Euronews via HSN, 20 Dec).**
  - The expansion took the port from 25 to 29 km² and added 18 km of berths, for 23 km in total (Transport Ministry)
  - The Red Sea Container Terminal (Hutchison Ports with COSCO Shipping Ports and CMA Terminals) began commercial operations in January after trials in December 2025. Its first phase has **1.7 mn TEU a year** of capacity, with plans for 3.5 mn (World Ports Organization, January).
  - CMA CGM has announced plans for regular rail services between Alexandria, Ain Sokhna and Greater Cairo
  - **Egyptian ports handled 11.1 mn TEU in 2025 (+24.3%)**, of which transit containers were 6.7 mn TEU (+36%) (Transport Ministry)
  - A World Bank report (30 Nov) found trucking and warehousing services underdeveloped and trade procedures still difficult despite faster clearance
- **Safaga (EnterpriseAM, 16 Dec).**
  - Activity rose 40% in the first half. The Transport Ministry has set aside EGP 2.5 bn for Red Sea port upgrades, most of it for Safaga.
  - **Safaga 2** is run by AD Ports' Noatum Ports under a 30-year concession. It is designed for containers, dry and liquid bulk and vehicles, with capacity for up to **450k TEU and 5 mn t of dry bulk a year**. The wider programme adds a dry bulk and Ro-Ro terminal and a ship-repair yard.
  - A first phase of a 100-feddan logistics zone behind the port will be offered to a private operator
  - Rail runs Safaga–Qena–Abu Tartour (phosphate). The third high-speed line will link Qena with Safaga and Hurghada.
  - The investment minister ordered a study on cutting the cost and time for free-zone exporters to reach Safaga. The Safaga–Duba land-sea line rose sharply in March as a Hormuz alternative.
- **Gargoub (Cabinet via Zawya, 14 and 22 Dec).** PM Madbouly called Gargoub "Egypt's second gateway to the Mediterranean" and reviewed the zone's timeline before it opens to investors. The electricity minister ordered studies of the zone's power needs (**22 Dec**). No dates or capacities were given.

**Key figures**
- Sokhna: 29 km²; 23 km of berths; RSCT phase 1 1.7 mn TEU/yr (planned 3.5 mn).
- Egyptian ports 2025: 11.1 mn TEU (+24.3%); transit 6.7 mn TEU (+36%).
- Safaga 2: up to 450k TEU and 5 mn t dry bulk/yr; EGP 2.5 bn Red Sea port upgrades.

**Date:** 14–22 Dec 2026.

**Sources**
- Hellenic Shipping News (Euronews), "Egypt expands port capacity as global shipping giants invest", 20 Dec 2026. https://www.hellenicshippingnews.com/egypt-expands-port-capacity-as-global-shipping-giants-invest/ (raw: `misc/hsn*.json`) [EN-PORTS]
- EnterpriseAM Egypt, "Egypt is expanding Safaga Port to give Upper Egypt's exporters a closer way out to sea", 16 Dec 2026. https://enterpriseam.com/egypt/2026/12/16/egypt-is-expanding-safaga-port-to-give-upper-egypts-exporters-a-closer-way-out-to-sea/ (raw: `eam/eg*.json`) [EAM-SAF]
- Zawya, "Egypt plans to develop Gargoub Economic Zone into integrated industrial, logistics hub", 14 Dec 2026 (raw: `zw/egypt-plans-to-develop-gargoub-economic-zone-into-integrated-industrial-logistics-hub-2941076.html`) [ZW-GAR1]
- Zawya, "Egypt explores investment opportunities, power supply for Gargoub Economic Zone", 22 Dec 2026 (raw: `zw/egypt-explores-investment-opportunities-power-supply-for-gargoub-economic-zone-3085473.html`) [ZW-GAR2]

**Verbatim quotes**
- "The expansion increased the port's area from 25 to 29 square kilometres and added 18 kilometres of berths, bringing the total to 23 kilometres, according to Egypt's Transport Ministry." [EN-PORTS]
- "Egyptian ports handled 11.1 million TEUs in 2025, up 24.3% from the previous year, according to the Transport Ministry." [EN-PORTS]
- "It is designed for containers, dry and liquid bulk, and vehicles, with capacity for up to 450k TEU and 5 mn tons of dry bulk a year." [EAM-SAF]

**Why it matters for Egypt shippers (analysis).** Sokhna's RSCT has 1.7 mn TEU of phase-one capacity. With the CMA CGM rail plan, it is the realistic Red Sea gateway for Cairo-bound imports. Safaga is a bulk port first (phosphate, wheat, aluminium), but Safaga 2's container capacity and the Duba ferry line give Upper Egypt exporters a shorter route to the Gulf than trucking to Sokhna. Transit made up about 60% of 2025 TEU (derived: 6.7 of 11.1). Egypt's port volumes therefore still depend heavily on transhipment, and so on the Suez recovery (item 2).

**Status: VERIFIED** as reported. **Note:** the Sokhna capacity and port totals are Euronews citing the Transport Ministry and the World Ports Organization. The ministry's own release was not read. No Safaga 2 commissioning date was given.

---

## 8. SCZone: USD 18.43 bn contracted since July 2022 (445 projects); new Sokhna plants from CLN (batteries, production March 2027) and TAINLA; Russian zone signs first two site studies; new deputy chair for investment

**What changed since last week.** Last week: USD 1.4 bn of Sokhna contracts led by Sailun (Issue 005, item 9). New this week: SCZone's cumulative totals, two more Sokhna plant contracts, Russian Industrial Zone tenants and an appointment.

**Summary.**
- **Totals (SCZone statement via Arab Finance/Zawya, 16 Dec).**
  - **USD 18.43 bn** for 445 projects between 1 July 2022 and 15 December 2026: 431 projects in industrial zones (USD 16.894 bn) and 14 at seaports (USD 1.536 bn)
  - 33 projects so far in FY2026/27
  - 570 projects since 2016, on 31.994 mn m² of land, with 167,190 direct jobs in the industrial zones
  - SCZone revenue: EGP 16.52 bn in FY2025/26, against EGP 3.49 bn in FY2021/22
- **New plants (SCZone statements via EnterpriseAM).**
  - India's **CLN Energy**: USD 50 mn lithium-ion battery plant in Sokhna Industrial Zone, on 3.3k m² of MDC ready-built units. Production of 1 GWh/yr of BESS is set to start in **March 2027** (15 Dec).
  - **TAINLA**: USD 28 mn speciality chemicals plant on 25k m² in Sokhna (metal treatment, industrial cleaners, solar inputs), with about 450 jobs. No start or commissioning date (20 Dec).
- **Russian Industrial Zone (EnterpriseAM, 22 Dec).** The 50-ha plot beside Ain Sokhna port has its first two prospective tenants, but both have signed only to **study** the site:
  - Orgkhim: at least 30k t/yr of process oils
  - Akron Holding: copper-scrap rod up to 40k t/yr, and submersible oil cable up to 5k km/yr
  - Design and construction are planned for 2026–2029 and operations for 2030. No investment figure, lease or construction date has been disclosed.
- **People.** Presidential Decree No. 545 of 2026 appoints Shereen El Sabbagh SCZone deputy chair for investment and promotion, for one year from 9 December (EnterpriseAM, 20 Dec). The SCZone chairman met China's CCPIT on 16–17 Dec. Priority sectors: renewables, EVs and batteries, textiles (Zawya, 17 Dec).

**Key figures**
- USD 18.43 bn / 445 projects (1 Jul 2022 – 15 Dec 2026); seaports USD 1.536 bn (14 projects).
- CLN USD 50 mn, 1 GWh/yr from March 2027; TAINLA USD 28 mn.

**Date:** 15–22 Dec 2026.

**Sources**
- Zawya (Arab Finance), "Egypt: SCZONE secures $18.43bln in investment contracts since July 2022", 16 Dec 2026 (raw: `zw/egypt-sczone-secures-18.43bln-in-investment-contracts-since-july-2022-2976715.html`) [AF-SCZ]
- EnterpriseAM Egypt, "Another battery plant comes to Sokhna, a USD 50 mn lithium-ion unit from India's CLN Energy", 15 Dec 2026. https://enterpriseam.com/egypt/2026/12/15/another-battery-plant-comes-to-sokhna-a-usd-50-mn-lithium-ion-unit-from-indias-cln-energy/ (raw: `eam/eg*.json`) [EAM-CLN]
- EnterpriseAM Egypt, "TAINLA to build USD 28 mn speciality chemicals plant in Sokhna", 20 Dec 2026. https://enterpriseam.com/egypt/2026/12/20/tainla-to-build-usd-28-mn-speciality-chemicals-plant-in-sokhna/ (raw: `eam/eg*.json`) [EAM-TAI]
- EnterpriseAM Egypt, "Russian Industrial Zone has its first two tenants, but what they have signed is a site study", 22 Dec 2026. https://enterpriseam.com/egypt/2026/12/22/russian-industrial-zone-has-its-first-two-tenants-but-what-they-have-signed-is-a-site-study/ (raw: `eam/eg*.json`) [EAM-RIZ]
- EnterpriseAM Egypt, "Shereen El Sabbagh appointed SCZone deputy chair for investment and promotion", 20 Dec 2026. https://enterpriseam.com/egypt/2026/12/20/shereen-el-sabbagh-appointed-sczone-deputy-chair-for-investment-and-promotion/ (raw: `eam/eg*.json`) [EAM-SAB]
- Zawya, "Egypt's SCZONE seeks to attract more Chinese investment…", 17 Dec 2026 (raw: `zw/egypts-sczone-seeks-to-attract-more-chinese-investment-in-value-added-industries-advanced-technologies-2996798.html`) [ZW-CCPIT]

**Verbatim quotes**
- "The General Authority for the Suez Canal Economic Zone (SCZONE) secured investment contracts worth $18.43 billion for 445 projects between July 1, 2022, and December 15, 2026" [AF-SCZ]
- "The first phase … is set to start production in March 2027, producing 1 GWh a year of lithium-ion battery energy storage systems (BESS)" [EAM-CLN]
- "What they have signed commits them to the study, not the investment." [EAM-RIZ]

**Why it matters for Egypt shippers (analysis).** Sokhna's industrial pipeline keeps generating project cargo and inbound inputs: battery cells and modules, chemicals and solar components. CLN's March 2027 start means machinery imports in Q1. The Russian zone is still a study, so it is not a cargo forecast. Forwarders should register with SCZone's developer MDC and the Chinese-run TEDA park, where most of these plants sit.

**Status: VERIFIED** (SCZone statements as reported). Contract values are commitments, not disbursed investment.

---

## 9. Road freight: draft truck axle-load rules (5% tolerance, EGP 35 per extra ton up to 30%, fines above), with a grace period promised; 1.35 mn licensed trucks; road carries 96% of freight

**What changed since last week.** Last week's road item was analysis only: the 2018 Ring Road truck ban and speed limiters "under consideration", with no new rule (Issue 005, Also noted). The Transport Ministry is now **drafting** load rules. Winch figures are repeated with new CAPMAS fleet data.

**Summary.**
- **Draft load rules (EnterpriseAM, 14 Dec, citing MPs, Al Masry Al Youm and the roads authority).**
  - Each truck axle is allowed 13.5 t
  - Trucks could run up to 5% over at no charge, and up to 30% over for **EGP 35 per extra ton**
  - Loads 30–100% over would bring escalating fines, with licence withdrawal for repeat violations
  - Minister Kamel El Wazir wanted the rules in force immediately. MPs asked for a grace period.
  - The draft amends a 2019 decree and is "not final" (roads authority VP Abdel Rahman El Baz). It is still being discussed with the cabinet, the House, the Interior Ministry and truckers' associations.
  - When the Ring Road's third phase finishes by 2028, heavy trucks get their own far-right lane and microbuses move to a surface road
  - The Transport Ministry runs about 18% of Egypt's roughly 170k km road network
- **Fleet and market (Winch via Zawya, 22 Dec).**
  - 1.35 mn licensed trucks and trailers in 2025 (1.30 mn in 2024; CAPMAS)
  - Road carries about 96% of freight, rail 1.9% (World Bank figures cited by Winch)
  - Winch repeats last week's targets: 20,000 drivers, 5,000 companies, 15,000 trips a month by end-2027
- **Rail manufacturing (Alstom via Zawya, 14 Dec).** Alstom's first Egyptian plant, a special free-zone company in New Borg El Arab near Alexandria port (initial EUR 15.35 mn), makes wiring harnesses and cabinets for export, starting with two projects for France.

**Key figures**
- Axle limit 13.5 t; tolerance 5%; fee EGP 35/ton for 5–30% overload (draft).
- Trucks and trailers: 1.35 mn (2025). Freight mode share: road 96%, rail 1.9%.

**Date:** 14–22 Dec 2026.

**Sources**
- EnterpriseAM Egypt, "Overloaded trucks to face new fees and fines to protect roads, but not yet", 14 Dec 2026. https://enterpriseam.com/egypt/2026/12/14/overloaded-trucks-to-face-new-fees-and-fines-to-protect-roads-but-not-yet/ (raw: `eam/eg*.json`) [EAM-AXLE]
- Zawya, "Egypt: Winch Logistics targets greater efficiency as road transport handles 96% of freight", 22 Dec 2026 (raw: `zw/egypt-winch-logistics-targets-greater-efficiency-as-road-transport-handles-96-of-freight-3085474.html`) [ZW-WIN]
- Zawya (press release), "Alstom builds Borg El Arab Industrial Complex in Egypt to manufacture rail components for export", 14 Dec 2026 (raw: `zw/alstom-builds-borg-el-arab-industrial-complex-in-egypt-to-manufacture-rail-components-for-export-2941887.html`) [ALS-BEA]

**Verbatim quotes**
- "Under the proposal, trucks could go up to 5% over that limit at no charge, and up to 30% over for a fee of EGP 35 per extra ton, Al Masry Al Youm reports." [EAM-AXLE]
- "The initial draft isn't final, Abdel Rahman El Baz, vice president of the Transport Ministry's General Authority for Roads and Bridges, told Lamees El Hadidy on El Sora." [EAM-AXLE]
- "Road transport accounts for around 96% of freight movement in the country, compared with 1.9% for railways" [ZW-WIN]

**Why it matters for Egypt shippers (analysis).** Overloading is common on port–Cairo and quarry routes. Once in force, the rules would raise costs for heavy commodities (steel, cement, grain, granite) through fees, or through more trucks per shipment if hauliers load legally. Coming on top of the 10 December diesel rise (Issue 005, item 1), budget for higher inland rates in 2027 and check that contracts state who pays overload fees. No start date has been set, so nothing changes yet.

**Status: VERIFIED** as a **draft** (reported by EnterpriseAM from MPs, a newspaper and an official). No decree has been issued.

---

## 10. Africa Global Logistics files its Egytrans Nosco tender offer at EGP 12.25 a share on 20 December (75% floor); Egytrans board calls a delisting EGM

**What changed since last week.** Last week the 21 December MTO deadline "stands" (Issue 005, Also noted). AGL **filed on 20 December**, a day early, and Egytrans' board has moved to delist (**22 Dec**).

**Summary.**
- **Offer (FRA statement via EnterpriseAM, 21 Dec).**
  - Africa Global Logistics (AGL), MSC's pan-African logistics arm, filed a draft mandatory tender offer at **EGP 12.25 a share in cash** for up to 100% of Egytrans Nosco, with a **75% floor**
  - That is the top of the range it floated in June. It values the company at about EGP 2.76 bn (EnterpriseAM's math): an 18.4% premium to the pre-news price of EGP 10.35, and 6.1% above the 20 Dec close of EGP 11.55.
  - The FRA statement does not say whether AGL keeps its option to pay in USD or EUR
  - Competition clearances (Egypt, COMESA, Saudi Arabia) were unconditional
  - If the deal succeeds, AGL plans to merge Egytrans into one of its Egyptian subsidiaries within a year
- **Conditions.** An EGM must approve voluntary delisting, or the offer is treated "as though it had never been made". The FRA must still review the draft, with no timeline given.
- **Delisting EGM (bourse filing via EnterpriseAM, 22 Dec).** The Egytrans board will call an EGM on delisting. The date is to be set once the FRA clears the report.
- **Shareholders.** Nosco-related parties hold 29.8%, the National Investment Bank 18.3% and the Leheta family 8.7%. AGL would still need about 18 pp from the 43.2% free float (EnterpriseAM's math).

**Key figures**
- EGP 12.25/share; about EGP 2.76 bn valuation; 75% floor; filed 20 Dec 2026.

**Date:** Filed 20 Dec 2026; reported 21–22 Dec 2026.

**Sources**
- EnterpriseAM Egypt, "AGL files its Egytrans Nosco tender offer at EGP 12.25 a share, the top of its June range", 21 Dec 2026. https://enterpriseam.com/egypt/2026/12/21/agl-files-its-egytrans-nosco-tender-offer-at-egp-12-25-a-share-the-top-of-its-june-range/ (raw: `eam/eg*.json`) [EAM-AGL]
- [EAM-0222] (link in item 4), section "One step closer to the exit". [EAM-AGL2]

**Verbatim quotes**
- "Africa Global Logistics (AGL), MSC's pan-African logistics arm, is bidding for up to 100% of the EGX-listed transport and project logistics company, with a 75% floor, in a draft mandatory tender offer (MTO) it filed with the Financial Regulatory Authority (FRA) yesterday" [EAM-AGL]
- "The delisting goes ahead only if the mandatory tender offer succeeds and the bidder ends up with at least 75% of the company" [EAM-AGL2]

**Why it matters for Egypt shippers (analysis).** One of Egypt's main project-cargo and heavy-lift forwarders is set to become part of MSC's logistics group. Customers of Egytrans should expect it to be merged into an AGL subsidiary within a year of closing. Review contract assignment clauses and expect MSC-linked routing preferences. For competing forwarders, MSC/AGL becomes a vertically integrated rival in Egyptian project logistics.

**Status: VERIFIED** as reported by EnterpriseAM (FRA statement, bourse filing). The offer is a draft pending FRA review.

---

## 11. Energy and imports: Egypt defers about 24 LNG cargoes to 2027 and cuts December imports to three; Jordan keeps using Egypt's FSRUs to end-2027; no fuel price change

**What changed since last week.** Last week: fuel prices rose on 10 Dec, and Saudi crude loading resumed at Sidi Kerir (Issue 005, items 1 and 10). This week **no new fuel price decision** was found; the committee is still due at end-March. New this week: the LNG deferrals and the Jordan FSRU extension.

**Summary.**
- **LNG (Bloomberg via EnterpriseAM, 16 Dec).**
  - Egas is asking exporters to delay shipments because demand is weaker than expected
  - December imports cut to **three cargoes from 12**
  - About **24 cargoes** scheduled for July–December postponed to 2027
- **Jordan (Oil Ministry and Petra via EnterpriseAM, 20 Dec).** An addendum extends Jordan's use of Egypt's floating storage and regasification units to **31 December 2027**, while Aqaba's onshore terminal slips to Q4 2027.
- **Factory solar (EnterpriseAM, 20 Dec).** CBE rules for the Shams El Sinaa rooftop-solar scheme earmark EGP 12.5 bn of loans at a declining 14% rate. 43 factories have applied since 5 December. The Finance Ministry expects 1 GW to save USD 150–300 mn a year in gas imports.
- **Fuel.** No change to pump prices. Reuters reports demand for electric two-wheelers rising after this year's two fuel rises: CAPMAS counted 3.26 mn licensed motorcycles at end-2025 and 17,366 fully electric vehicles (Zawya, 15 Dec).

**Key figures**
- LNG: December imports 3 cargoes (from 12); about 24 cargoes deferred to 2027.
- Jordan FSRU use extended to 31 Dec 2027.

**Date:** 15–20 Dec 2026.

**Sources**
- EnterpriseAM Egypt, "Egypt defers about 24 LNG cargoes to 2027, cuts December imports to three", 16 Dec 2026. https://enterpriseam.com/egypt/2026/12/16/egypt-defers-about-24-lng-cargoes-to-2027-cuts-december-imports-to-three/ (raw: `eam/eg*.json`) [EAM-LNG]
- EnterpriseAM Egypt, "AfDB approves USD 500 mn concessional loan…" (sections "Another year of floating by" and "0.6% shining"), 20 Dec 2026. https://enterpriseam.com/egypt/2026/12/20/afdb-approves-usd-500-mn-concessional-loan-for-first-phase-of-egypts-budget-support-program/ (raw: `eam/eg*.json`) [EAM-AFDB]
- Zawya (Reuters), "Egypt's electric motorbike market boosted by fuel price hikes", 15 Dec 2026 (raw: `zw/egypts-electric-motorbike-market-boosted-by-fuel-price-hikes-2948865.html`) [R-EV]

**Verbatim quotes**
- "State-owned importer Egyptian Natural Gas Holding Company (Egas) is cutting planned December imports to three cargoes from 12." [EAM-LNG]
- "Egas and Jordan's National Electric Power Company (Nepco) signed an addendum on Thursday extending Jordan's use of our floating storage and regasification units through 31 December 2027" [EAM-AFDB]

**Why it matters for Egypt shippers (analysis).** Fewer LNG cargoes this winter eases pressure on FX for energy imports. That supports dollar availability for other importers into Q1. It also signals weaker industrial gas demand after the 16 December industrial gas price rise (Issue 005, item 1), which suggests softer factory output, and so softer input imports, in heavy industry. Egypt's FSRUs will keep handling Jordan's cargoes through 2027.

**Status: VERIFIED** as reported by EnterpriseAM (Bloomberg's sources for the LNG story are unnamed people "familiar with the matter").

---

## 12. After the IMF: programme expired 15 December; AfDB approves a USD 500 mn concessional loan; transformation programme still due 24 December; tax-dispute settlement deadline 31 December

**What changed since last week.** Last week the Board approved the final reviews and the EFF was due to expire on 15 Dec (Issue 005, item 3). **The programme has now expired.** New this week: AfDB budget support, and confirmation that the 24 December launch still stands.

**Summary.**
- **IMF.** The programme expired on 15 December after the last USD 2.3 bn (USD 1.5 bn EFF + USD 0.8 bn RSF), with total disbursements of about USD 9.5 bn (EnterpriseAM weekly recap, 18 Dec).
- **AfDB (press release via EnterpriseAM, 20 Dec).** A **USD 500 mn** concessional loan finances the first phase of a two-year budget-support programme (FY2026/27–FY2027/28) covering fiscal, energy, agriculture and business-environment reforms. Targets by FY2028/29:
  - tax revenue 14.5% of GDP (12.1% in FY2024/25)
  - renewables 35% of installed capacity (13%)
- **NETP.** The final 2027–2030 National Economic Transformation Programme is still scheduled for Thursday 24 December at Cairo University (EnterpriseAM calendar, 22 Dec; planning minister via Arab Finance, 16 Dec).
- **Tax.** The Egyptian Tax Authority says **31 December 2026** is the final day to file new applications to settle pending tax disputes under Law No. 152 of 2026. Disputes must be pending before an appeal committee or court (Zawya, 14 Dec).

**Key figures**
- AfDB: USD 500 mn. IMF total: about USD 9.5 bn (programme ended 15 Dec). NETP: 24 Dec. Tax-dispute filing deadline: 31 Dec.

**Date:** 14–22 Dec 2026.

**Sources**
- [EAM-AFDB] (link in item 11).
- [EAM-WK] (link in item 1).
- EnterpriseAM Egypt, "Egytrans Nosco to ask shareholders…" (calendar), 22 Dec 2026 (link in item 4). [EAM-0222]
- Zawya, "Taxpayers have until 31 December to apply for tax dispute settlements: Egypt's ETA", 14 Dec 2026 (raw: `zw/taxpayers-have-until-31-december-to-apply-for-tax-dispute-settlements-egypts-eta-2941080.html`) [ZW-ETA]

**Verbatim quotes**
- "We're set to receive a USD 500 mn concessional loan from the African Development Bank Group to finance the first phase of a two-year budget support program covering FY 2026/27 and FY 2027/28" [EAM-AFDB]
- "24 December (Thursday): Government unveils the final 2027–2030 National Economic Transformation Program at Cairo University — postponed from 12 December." [EAM-0222]

**Why it matters for Egypt shippers (analysis).** Without an IMF anchor, multilateral budget support (AfDB) and the 24 December programme carry the reform signal. Watch the NETP for customs, trade-facilitation and logistics targets. Companies with pending tax disputes should file before 31 December.

**Status: VERIFIED** as reported. The AfDB release itself was not read.

---

## 13. Red Sea and Gulf of Aden security: tanker Lilac sunk off Djibouti (16 Dec, 4 missing); bulk carrier boarded off Yemen; Houthis tell ships to leave Saudi Red Sea ports; Jazan pier hit (1 killed); ships waiting off Jeddah down about 40%

**What changed since last week.** Last week: Houthi strikes on Riyadh, the Farasan pier hit, and "no new Houthi attack on a merchant ship in the Red Sea" (Issue 005, item 12). This week a merchant tanker was **sunk** near the Bab el-Mandeb approaches (attacker unconfirmed), there was a piracy boarding, and the Houthis have turned to Saudi Red Sea ports.

**Summary.**
- **Lilac (UKMTO via gCaptain, 16–17 Dec).** A tanker was struck by a projectile about 33 nm northeast of Djibouti at 13:37 UTC on 16 December and sank, with "multiple casualties".
  - Vanguard identified it as the Dominica-flagged oil and chemical tanker *Lilac*. A yacht rescued 19 of the 23 crew; four were missing.
  - Houthi involvement is **not confirmed**. JMIC had reported no corroborated Red Sea attack on commercial shipping since 24 August.
- **Piracy (UKMTO via gCaptain, 15 Dec).** Four armed people boarded a westbound bulk carrier in the IRTC about 98 nm south of Nishtun, Yemen, and the crew sheltered in the citadel. UKMTO counted 49 piracy-related incidents in 2026 to 9 December, including 13 boardings or hijackings.
- **Saudi Red Sea ports.**
  - The Houthis claimed "direct hits" on Jeddah port and Riyadh targets (Xinhua via HSN, 17 Dec; claims unverified)
  - After coalition action against vessels at Yemen's Ras Isa, they warned on 19 December that ships should "immediately evacuate" Saudi ports (Reuters via gCaptain)
  - A projectile hit a pier at **Jazan** port on Sun 20 Dec, killing one worker and wounding two. A fire was put out "without affecting port operations" (SPA via Reuters/Zawya, 21 Dec). A Houthi drone hit a gas company in Jeddah the same day.
- **Jeddah anchorage (Windward via HSN, 18 Dec).** Satellite radar counted 19 ships at anchor on 15 December, the lowest of 36 passes since May (normal range 25–38). Berths stayed in use, and departures did not rise. Only one tanker clearly left early. Windward found no report of a ship hit at Jeddah.
- **Other context.**
  - Bloomberg (via gCaptain, 17 Dec) reports Western officials saying China traded continued arms-parts flows for Houthi safe passage of China-bound tankers. China denies this.
  - The IMO Secretary-General said 15 ships were attacked worldwide in one week (gCaptain, 21 Dec).

**Key figures**
- Lilac: sunk 16 Dec, 33 nm NE of Djibouti; 19 of 23 crew rescued.
- Jazan: 1 killed, 2 wounded (20 Dec). Jeddah anchorage: 19 ships (15 Dec) against a normal 25–38.
- UKMTO piracy incidents 2026: 49 (to 9 Dec).

**Date:** 14–21 Dec 2026.

**Sources**
- gCaptain, "Tanker Sinks After Attack Off Djibouti, Multiple Casualties Reported", 16 Dec 2026. https://gcaptain.com/tanker-sinks-after-attack-off-djibouti-multiple-casualties-reported/ (raw: `gc/gc*.json`) [GC-LILAC]
- gCaptain, "Bulk Carrier Boarded Off Yemen as Crew Shelters in Citadel", 15 Dec 2026. https://gcaptain.com/bulk-carrier-boarded-off-yemen-as-crew-shelters-in-citadel/ (raw: `gc/gc*.json`) [GC-PIR]
- gCaptain (Reuters), "Yemen's Houthis Threaten Saudi Ports After Ras Isa Operation", 19 Dec 2026. https://gcaptain.com/yemens-houthis-threaten-saudi-ports-after-ras-isa-operation/ (raw: `gc/gc*.json`) [GC-HTH]
- Zawya (Reuters), "Saudi Arabia says one killed, two wounded in attack on Jazan port", 21 Dec 2026 (raw: `zw/saudi-arabia-says-one-killed-two-wounded-in-attack-on-jazan-port-3085827.html`) [R-JAZ]
- Hellenic Shipping News (Windward), "Houthi Threats Cut Ships Waiting Off Jeddah Port by 40%, but the Port Keeps Working", 18 Dec 2026. https://www.hellenicshippingnews.com/houthi-threats-cut-ships-waiting-off-jeddah-port-by-40-but-the-port-keeps-working/ (raw: `misc/hsn*.json`) [WW-JED]
- Hellenic Shipping News (Xinhua), "Yemen's Houthis claim attacks on Riyadh landmark, Jeddah port, other Saudi facilities", 17 Dec 2026 (raw: `misc/hsn*.json`) [XH-HTH]
- gCaptain (Bloomberg), "China and Houthis Traded Red Sea Safe Passage for Arms Parts", 17 Dec 2026 (raw: `gc/gc*.json`) [GC-CHN]
- gCaptain, "IMO Chief Demands Action After 15 Ships Attacked in a Single Week", 21 Dec 2026 (raw: `gc/gc*.json`) [GC-IMO]

**Verbatim quotes**
- "The projectile caused major damage, resulting in "multiple casualties and the tanker being sunk," according to UKMTO Warning 250-26." [GC-LILAC]
- "We also urge all shipping companies to immediately evacuate their ships from these ports," [GC-HTH]
- "The attack on Jazan port sparked a fire that was immediately brought under control without affecting port operations, the energy ministry official said." [R-JAZ]

**Why it matters for Egypt shippers (analysis).**
- **Saudi ports as relays:** Jeddah is the main relay for Sokhna–Gulf and Egypt–Saudi cargo (item 14), and the Houthis now name Saudi Red Sea ports as targets. Jeddah is still working, but expect war-risk surcharges and delayed arrivals.
- **Suez return:** the Lilac sinking near Bab el-Mandeb is the first sinking of a merchant ship in the area reported in our coverage. If it is attributed to the Houthis, the container return to Suez (item 2) could stall.
- **Contracts:** keep Cape-routing and surcharge clauses in 2027 Asia–Egypt contracts.

**Status: VERIFIED** for the incidents as reported by UKMTO, SPA and Reuters. **Not verified:** the attacker in the Lilac sinking; Houthi claims of hits on Jeddah port (Windward found no confirmation).

---

## 14. Saudi, Gulf and Hormuz networks: new Red Sea Express (7,000 TEU) links Jeddah with China and Egypt; Saudi ports record 107,679 transit TEU in November; war-risk cover for Hormuz about 7% of hull value

**What changed since last week.** Last week: Saudi ports +23% in November (Mawani via EnterpriseAM) and Maersk's Blue Nile service (Issue 005, item 13); Hormuz attacks and Gulf exports at 88% of 2025 (Issue 005, item 15). New this week:
- Mawani's transit record
- a new China–Jeddah–Egypt service
- DP World Jeddah's reefer expansion
- CMA CGM's 2028 Jeddah terminal
- AD Ports' delisting
- the highest attack tempo of the Hormuz war

**Summary.**
- **Red Sea Express (Mawani statement via Zawya, 17 Dec).** A new service operated by X-Press Feeders, TS Lines and RCL links Jeddah Islamic Port with "four ports in China and Egypt" via Bab el-Mandeb, with 7,000 TEU capacity. The Egyptian port is **not named**, and no start date is given.
- **Saudi ports, November (Mawani via Arab News/HSN, 17 Dec).**
  - Transit containers: a record **107,679 TEU**; 612,327 TEU in January–November
  - Total container handling +23.12% y-o-y to 872,300 TEU
  - PIF launched Global Ports and Logistics Co. on 7 December
- **Jeddah capacity.**
  - DP World more than doubled reefer plugs at the South Container Terminal from 2,300 to 5,000 (USD 14.7 mn investment). The terminal handled a record 242,096 TEU in October (Zawya, 14 Dec).
  - CMA CGM's USD 500 mn Jeddah terminal (with RSGT, up to 2.6 mn TEU) is due in **2028**. CMA CGM is moving Gulf-bound cargo overland from Jeddah (Al Arabiya via EnterpriseAM Infrastructure, 14 Dec).
- **AD Ports**, operator of Safaga 2 (item 7), delisted from the ADX on 16 December after ADQ took 100% (EnterpriseAM Infrastructure, 15 Dec).
- **Hormuz.**
  - 15 ships struck from 12 to 18 December, 7 of them on 16 December, the most in a single day (Orbital via gCaptain, 18 Dec). Traffic is about 80% below pre-conflict levels, with 174 corroborated transits in the 7 days to 16 Dec (UKMTO).
  - War-risk premiums are about **7% of vessel value**, from about 5% (McGill and Partners via EnterpriseAM Infrastructure, 21 Dec)
  - Arab Gulf oil exports fell 2.7 mn b/d to 14 mn b/d over 1–16 December (Vortexa, via EnterpriseAM Infrastructure, **22 Dec**)

**Key figures**
- Red Sea Express: 7,000 TEU; Jeddah–China–Egypt.
- Saudi November: 107,679 transit TEU (record); 872,300 TEU total (+23.12%).
- Hormuz: 15 ships hit (12–18 Dec); war risk about 7% of hull value.

**Date:** 14–22 Dec 2026.

**Sources**
- Zawya, "Jeddah Islamic Port adds 7,000-TEU shipping service linking Saudi Arabia with China and Egypt", 17 Dec 2026 (raw: `zw/jeddah-islamic-port-adds-7000-teu-shipping-service-linking-saudi-arabia-with-china-and-egypt-2996729.html`) [ZW-RSX]
- Hellenic Shipping News (Arab News), "Saudi ports see record month for transit container handling", 17 Dec 2026 (raw: `misc/hsn*.json`) [AN-MAW]
- Zawya, "DP World doubles Jeddah cold chain capacity", 14 Dec 2026 (raw: `zw/dp-world-doubles-jeddah-cold-chain-capacity-2941563.html`) [ZW-DPW]
- EnterpriseAM Infrastructure, "CMA CGM's Jeddah terminal is due in 2028 as the carrier routes Gulf-bound cargo overland", 14 Dec 2026. https://enterpriseam.com/infrastructure/2026/12/14/cma-cgms-jeddah-terminal-is-due-in-2028-as-the-carrier-routes-gulf-bound-cargo-overland/ (raw: `eam/infra*.json`) [EAI-CMA]
- EnterpriseAM Infrastructure, "AD Ports delists from the ADX on Wednesday following its full acquisition by ADQ", 15 Dec 2026 (raw: `eam/infra*.json`) [EAI-ADP]
- gCaptain, "Gulf Shipping Attacks Reach Wartime High", 18 Dec 2026. https://gcaptain.com/gulf-shipping-attacks-reach-wartime-high/ (raw: `gc/gc*.json`) [GC-GULF]
- EnterpriseAM Infrastructure, "Insurers and banks are still backing the Gulf after Iran struck eight tankers…", 21 Dec 2026, and "Gulf oil exports slip as Iran's attacks reach the routes around Hormuz", 22 Dec 2026 (raw: `eam/infra*.json`) [EAI-INS] [EAI-OIL]

**Verbatim quotes**
- "The Red Sea Express service, operated by an alliance comprising X-Press Feeders, TS Lines and RCL, connects Jeddah Islamic Port with four ports in China and Egypt via the Bab Al-Mandab Strait." [ZW-RSX]
- "transit container throughput reached 107,679 twenty-foot equivalent units across the month" [AN-MAW]
- "war-risk cover alone runs about USD 7 mn per crossing at the headline rate, with premiums at about 7% of the vessel's value, up from about 5% in recent weeks" [EAI-INS]

**Why it matters for Egypt shippers (analysis).** Saudi Red Sea ports keep growing as the Gulf's back door. That creates more feeder options for Egypt–Gulf cargo via Jeddah, and a new direct China–Jeddah–Egypt string. Ask X-Press Feeders, TS Lines and RCL which Egyptian port it calls (Sokhna is likely but **unconfirmed**). The other side is the Houthi threat to those same ports (item 13). With Hormuz at its worst, Egypt–UAE, Qatar and Kuwait cargo should continue via Jeddah or Dammam land bridges rather than Jebel Ali direct.

**Status: VERIFIED** as reported. **Not verified:** which Egyptian port the Red Sea Express calls, and its start date.

---

## 15. Corridors south and west: Libya's import financing squeezed after the US Fed suspends central-bank dollar transfers; IMF now sees Libya contracting; Egypt–Sudan–Eritrea follow-up meeting; Iraq offers Egyptian investors customs exemptions; DR Congo river corridor MoU

**What changed since last week.** Last week: the Egypt–Sudan rail study and an Italy–Libya logistics tie-up (Issue 005, item 16). New this week: Libya's payments problem, the IMF downgrade, a Sudan diplomatic track, Iraq incentives and a Congo corridor MoU.

**Summary.**
- **Libya (Reuters via Zawya, 18 Dec).**
  - The US Federal Reserve suspended dollar transactions with the Central Bank of Libya this autumn, after the November appointment of a new governor
  - The Fed held about two-thirds of Libya's accessible reserves
  - Correspondent banks have added enhanced due diligence and rejected some transactions. A Libyan official says the CBL "will be unable to cover" letters of credit.
  - The dinar fell to almost 12 per USD on unofficial markets, from 9 in October
- **IMF on Libya (Reuters via Zawya, 22 Dec).** The IMF now expects Libya's economy to contract in 2026, against 3.3% growth forecast in October. Its staff team met Libyan authorities in Cairo.
- **Libyan terminals (Reuters via Zawya, 15 Dec).** Ras Lanuf, Zueitina, Es Sider and Brega suspended operations because of bad weather on 15 December.
- **Sudan (MFA joint statement via Zawya, 16 Dec).** Egypt, Sudan and Eritrea held the first follow-up meeting to the El Alamein summit in Cairo on 15 December. It covered politics and security only; no trade measures were announced.
- **Iraq (INA via EnterpriseAM, 20 Dec).** PM Al Zaidi told Egyptian investors in Baghdad they would get tax and customs exemptions and land ownership. The two sides also discussed 10 mn barrels of Iraqi crude for Egypt and lifting visas.
- **DR Congo (Transport Ministry via EnterpriseAM, 15 Dec).** Minister El Wazir signed a transport protocol and a maritime and ports MoU in Kinshasa. A joint team will study dredging and locks for the 350 km Kinshasa–Matadi stretch, or a rail-road corridor.

**Key figures**
- Libyan dinar: almost 12/USD (unofficial), from 9. Libya 2026 GDP: contraction (IMF), against 3.3% growth forecast in October.

**Date:** 15–22 Dec 2026.

**Sources**
- Zawya (Reuters), "Libya faces import-financing squeeze after US suspends central bank transfers", 18 Dec 2026 (raw: `zw/libya-faces-import-financing-squeeze-after-us-suspends-central-bank-transfers-3061709.html`) [R-LBY]
- Zawya (Reuters), "IMF now expects Libyan economy to contract in 2026", 22 Dec 2026 (raw: `zw/imf-now-expects-libyan-economy-to-contract-in-2026-3086356.html`) [R-LBYIMF]
- Zawya (Reuters), "Four Libyan oil export terminals suspended due to bad weather, engineers say", 15 Dec 2026 (raw: `zw/four-libyan-oil-export-terminals-suspended-due-to-bad-weather-engineers-say-2953881.html`) [R-LBYT]
- Zawya (press release), "First Meeting of the Follow-up Mechanism to the El Alamein Quadripartite Consultative Summit…", 16 Dec 2026 (raw: `zw/first-meeting-of-the-follow-up-mechanism-to-the-el-alamein-quadripartite-consultative-summit-egypt-sudan-eritrea-cairo-1.html`) [MFA-SDN]
- EnterpriseAM Egypt, "CapitalMed's first hospital in Badr…" (section "Baghdad says welcome"), 20 Dec 2026. https://enterpriseam.com/egypt/2026/12/20/capitalmeds-first-hospital-in-badr-will-have-255-beds-as-its-developer-plans-a-january-ipo/ (raw: `eam/eg*.json`) [EAM-IRQ]
- EnterpriseAM Egypt, "DC Congo eyes our contractors to turn its 350 km river route into a trade artery to the Atlantic", 15 Dec 2026. https://enterpriseam.com/egypt/2026/12/15/dc-congo-eyes-our-contractors-to-turn-its-350-km-river-route-into-a-trade-artery-to-the-atlantic/ (raw: `eam/eg*.json`) [EAM-DRC]

**Verbatim quotes**
- "When the Central Bank of Libya seeks to open letters of credit, it will be unable to cover them, as it will be unable to transfer funds held at the Federal Reserve," [R-LBY]
- "Real GDP is projected to contract in 2026, reflecting lower oil production and subdued private sector activity amid negative credit growth." [R-LBYIMF]

**Why it matters for Egypt shippers (analysis).** Egypt is a major supplier of food, building materials and consumer goods to Libya by road via Salloum and by sea to Benghazi and Misrata. If Libyan LCs cannot be covered, exporters face payment delays or defaults. Move Libyan buyers to cash in advance or confirmed LCs from non-Libyan banks, and watch for trucks held at Salloum. Iraq's incentives and the Congo MoU are early-stage and are not cargo yet.

**Status: VERIFIED** as reported by Reuters (Libyan and US officials, anonymous) and official statements.

---

## Also noted (verified, shorter)

- **IMSBC Code Amendment 08-25 becomes mandatory on 1 January 2027**: 11 schedules revised and 11 added. Moisture certificates (TML within 6 months, MC within 7 days of loading) are the most common cause of delay. This is relevant to Egyptian phosphate, iron-ore and mineral exporters at Safaga, Sokhna, Adabiya and Damietta. Source: OBT press release via Zawya, 14 Dec (raw `zw/mineral-exporters-have-less-than-three-weeks-…-2941775.html`) [OBT-IMSBC].
- **Mining round two:** 26 more blocks awarded, including 9 for phosphate and kaolin (Al Wadi, Universal Agrochemical, Indorama Misr, others). 140 blocks have attracted interest. EnterpriseAM, 16 Dec (raw `eam/eg*.json`) [EAM-LNG].
- **Goldman Sachs** expects elevated shipping costs until the Mideast conflict ends, with tanker rates easing in 2027. Reuters via Zawya, 18 Dec (raw `zw/shipping-costs-to-stay-elevated-…-3034672.html`).
- **GeoMarineHub** (a B2B ship-supply marketplace) now covers Port Said, Suez, Alexandria, Damietta and Ain Sokhna. This is a company press release via HSN, 14 Dec; listed for information only.
- **Omterra (ex-Siemens Energy)** signed a EUR 2.7 bn, 12-year O&M deal for the 14.4 GW Beni Suef, Burullus and New Capital plants. EnterpriseAM, 20 Dec.
- **Coptic Christmas** falls on **Thursday 7 January 2027** (EnterpriseAM calendar). No Cabinet decree on the public holiday or on bridging days was found on fetched pages. New Year's Day (Fri 1 Jan) falls on the weekend.
- **Private-sector minimum wage** rises to EGP 8.5k on 1 January 2027 (EnterpriseAM calendar, 22 Dec). Expect upward pressure on warehouse and haulage labour costs.

---

## Upcoming events (verified)

| Date | Event | Source (fetched) |
|---|---|---|
| 24 Dec 2026 | Final 2027–2030 National Economic Transformation Programme unveiled at Cairo University | EnterpriseAM calendar, 22 Dec |
| 30 Dec 2026 | EU Deforestation Regulation applies (large and medium operators) (Issue 005) | Maersk via HSN, 8 Dec |
| 31 Dec 2026 | Deadline for new tax-dispute settlement applications (Law 152 of 2026) | ETA via Zawya, 14 Dec |
| About 31 Dec 2026 | End of the 45-day nitrogen-fertiliser gas price arrangement (derived; Issue 005) | EnterpriseAM, 7 Dec |
| By end-Dec 2026 | Ministry of Investment and Foreign Trade to announce 2026 export figures (still pending; Issue 005) | DNE via Zawya, 8 Dec |
| 1 Jan 2027 | IMSBC Amendment 08-25 mandatory; new CBAM default values (Egypt iron and steel) apply; CBAM default mark-up 20%; private-sector minimum wage EGP 8.5k | OBT via Zawya, 14 Dec; EnterpriseAM, 22 Dec |
| 6 Jan 2027 | Maersk Blue Nile first sailing (Issue 005) | Maersk via HSN, 10 Dec |
| 7 Jan 2027 | Coptic Christmas (Thursday) | EnterpriseAM calendar |
| January 2027 | December CPI release (first to include the 10 Dec fuel rise) | EnterpriseAM, 20 Dec |
| Jan–Feb 2027 | European Parliament plenary vote on ETS reform; Council talks under the Lithuanian presidency | Platts via HSN, 16 Dec |
| 1 Feb 2027 | Authorised CBAM declarants start buying certificates | EnterpriseAM, 22 Dec |
| 27–28 Jan 2027 | US Fed (26–27 Jan); CBE MPC (28 Jan, or 27 Jan if 28th is a holiday) | EnterpriseAM, 20 Dec |
| After Lunar New Year 2027 (mid-Feb) | Updated Gemini Asia–Europe and India/ME–Europe network phased in | Maersk via HSN, 16 Dec |
| About 8 Feb 2027 | Ramadan expected to begin (Issue 005) | EnterpriseAM, 11 Dec |
| March 2027 | CLN Energy's Sokhna battery plant starts production | SCZone via EnterpriseAM, 15 Dec |
| End-Mar 2027 | Next fuel pricing committee meeting (Issue 005) | Reuters via Zawya, 10 Dec |
| Apr 2027 | Tenth of Ramadan dry port and logistics hub to begin operations | EnterpriseAM calendar, 22 Dec |
| 21 May 2027 | EU non-OECD waste-export ban applies; Egypt listed for ferrous scrap, not non-ferrous | EnterpriseAM, 17 Dec |
| Q4 2027 | Jordan's Aqaba onshore LNG terminal (Jordan's use of Egypt's FSRUs runs to 31 Dec 2027) | EnterpriseAM, 20 Dec |
| 2028 | CMA CGM/RSGT fourth Jeddah terminal; Ring Road truck lane (phase 3) | EnterpriseAM Infrastructure, 14 Dec; EnterpriseAM, 14 Dec |
| 8 Dec 2027 | End of the ACID waiver for transit cargo (Issue 005) | EnterpriseAM, 7 Dec |

---

## Not verified / dropped

**Not verified (do not publish as fact):**
- **SCA release itself, weekly transit counts after 15 Dec, and any 2027 rebate or tariff circular.** suezcanal.gov.eg is still behind Cloudflare. The 1–15 Dec figures rest on Arab Finance's report of the SCA statement.
- **The CBE's own exchange-rate page.** cbe.org.eg WAF. The 54.20 figure is EnterpriseAM quoting CBE data. 53.93 is an aggregator rate.
- **Which Egyptian port the Red Sea Express calls, and its start date** (Mawani statement names neither).
- **Attribution of the Lilac sinking** off Djibouti; **Houthi claims of hits on Jeddah port** (Windward found no ship hit; one open-source account claimed only warehouse damage).
- **Truck axle-load rules**: draft only, with no decree, start date or final fee schedule.
- **Gemini port-level changes** after Lunar New Year (details "in the coming months").
- **Damietta and Abu Qir ETS transhipment listing in practice; Maersk AE1/AE2/AE3 individual Suez switch dates; ESL/Wan Hai and Folk/Yang Ming start dates** (carried over from Issue 005; no update found).
- **Customs circular number** for the ACID transit waiver (Issue 005) and the Nafeza live-tracking launch date: no update.
- **Official holiday decree for Coptic Christmas (7 Jan)** and any bridging days: not found.
- **2026 full-year export figures** (promised by end-December): not yet published on fetched pages.
- **Export rebate (EDF) payouts or rules:** none found on fetched pages.
- **Cause of the Sidi Kerir loading halt** (Issue 005): still not reported.

**Dropped (verified but not material for freight, or outside scope):**
- EGX short-selling launch, SPACs, MNT-Halan, Saib bond, IPO-market pieces, fintech and VC rounds (Axis, Bokra, qlub), Etisalat wallet, Microsoft/CBE cloud, quantum strategy, Competition Authority to-do list, education fees, Qatari Diar CityGate contracts, HSBC infrastructure-pipeline note, Noor City, CapitalMed, Genel/Capricorn, Qalaa/ERC, Ras Shokeir and Gulf of Suez wind features, Red Sea coast water and tourism features, Visa travel data, lifestyle and sports content.
- The G20 summit and AI politics, global central banks (BoE, ECB, BoJ), US chip export bills, DP World London Gateway stake sale, Port of Los Angeles records, Panama Canal slots, Russian and Black Sea shipping attacks, EU approval of Indian shipbreaking yards, Saudi workforce localisation (June 2027), Jordan export and remittance data, Oman and UAE aviation items.
