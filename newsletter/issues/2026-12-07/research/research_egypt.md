# Research desk: Egypt and MEA region (Mon 30 November to Sun 6 December 2026)

Prepared Sunday 6 December 2026 for The Rockit Manifest, Issue 004 ("Voyage 004", publishes Monday 7 December).

**Baseline.** Last week's file (`newsletter/issues/2026-11-30/research/research_egypt.md`) is the baseline. Items from it are repeated only where something changed, and each such item says what changed.

**Method.** Stories were found through publisher WordPress JSON feeds, the Suez Canal Authority's news listing, Zawya's own sitemaps, and WebSearch (used only to find pages, never as a source of a figure). Every figure below was read on a page fetched with plain `curl -sL --max-time 30` through the environment proxy, and text was extracted with `python3 -I`. Raw files are in `/tmp/claude-0/-home-user/59036caf-5faf-5066-977d-66ff7505f5d6/scratchpad/research_egypt_004/raw/`, and file names are given per item. No RTSL customer data is used.

## Hosts that did not work this week

- **Refused by the proxy (curl exit 56, no bytes):** imf.org, sczone.eg and www.sczone.eg, sis.gov.eg, dailynewsegypt.com, arabfinance.com, reuters.com, capmas.gov.eg, mof.gov.eg, cabinet.gov.eg, mts.gov.eg, mti.gov.eg, customs.gov.eg, nafeza.gov.eg, goeic.gov.eg, mot.gov.eg, eur-lex.europa.eu, climate.ec.europa.eu, ecb.europa.eu, lloydslist.com, splash247.com, ajot.com, egx.com.eg, and every Egyptian bank site tried (nbe.com.eg, banquemisr.com, cibeg.com, aaib.com, qnbalahli.com, alexbank.com, hsbc.com.eg, cae.com.eg). Arabic Egyptian news sites were also refused: ahram.org.eg, gate.ahram.org.eg, youm7.com, almasryalyoum.com, shorouknews.com, masrawy.com, elwatannews.com, alborsaanews.com, amwalalghad.com, egyptindependent.com and madamasr.com.
- **Blocked by a WAF or Cloudflare:** cbe.org.eg ("Request Rejected", 269 bytes). english.ahram.org.eg, egypttoday.com and theloadstar.com (including its JSON API) returned a Cloudflare "Just a moment..." challenge.
- **Changed since last week:** **sis.gov.eg and sczone.eg worked last week and were refused this week.** SCZone news was therefore read through the SCA joint release and through EnterpriseAM.
- **SCA pages:** the guessed URLs for 30 Nov and 2, 4 and 6 Dec returned empty shells (about 717 bytes), so no SCA releases exist at those URLs. Only the pages listed on the SCA news index were used.

**Sources that worked:** suezcanal.gov.eg (news index and the releases of 1, 3 and 5 Dec, raw `sca/`); enterpriseam.com through the WordPress JSON API, Egypt edition (`eam_eg.json`, `eam_eg2.json`, combined text `eam_all.txt`) and Infrastructure edition (`eam_infra.json`, `eam_infra.txt`); zawya.com English and Arabic articles found through Zawya's sitemaps (raw `zw/`, text `zw/zw_all.txt`); container-news.com (`cn1.json`, `cn1.txt`); gcaptain.com (`gc1.json`, `gc1.txt`); hellenicshippingnews.com (JSON API, headline scan only); and open.er-api.com (FX aggregator only, see item 3).

**Context.** The fetched pages still describe two live conflicts near Egypt's trade lanes: the US–Iran war at Hormuz and the Saudi–Houthi war in Yemen, which reignited in July (Reuters via Zawya, 1 Dec). Suez traffic keeps recovering in spite of both.

---

## 1. Suez Canal: November closes at USD 780 mn (+105% y-o-y) on 1,550 transits; Hapag-Lloyd puts its full return in Q1 2027; Premier Alliance plans a phased return

**What changed since last week.** Last week's figure covered only 1–24 November (1,194 transits and USD 593 mn, against 886 transits and USD 295 mn a year earlier). The SCA has now given the **full month**. Hapag-Lloyd has a firm timetable for the first time, and the Premier Alliance appears for the first time as a returning group.

**Summary.**
- **SCA, full-month November (primary source, 3 Dec).** Adm. Ossama Rabiee gave the figures in a video call with ICS Secretary-General Thomas Kazakos:
  - 1,550 transits, against 1,160 in November 2025 (+33.6%)
  - 94.4 mn net tons, against 48.8 mn (+95%)
  - USD 780 mn revenue, against USD 380 mn (+105%)

  EnterpriseAM puts November about 8% above October's USD 724 mn. The SCA again gave no split by ship type.
- **Hapag-Lloyd (Reuters via Zawya, 1 Dec).** CEO Rolf Habben Jansen said the carrier began a gradual shift back to Suez in December and expects a full return in Q1 2027.
- **Premier Alliance (DynaLiners via Container News, 5 Dec).** HMM, ONE and Yang Ming plan to bring two services back via the Red Sea and Suez in stages from early 2027, which reduces the number of ships needed:
  - FP2, an Asia–North Europe–US West Coast pendulum
  - FE3, an Asia–North Europe loop calling at Tangier, Felixstowe, Antwerp and Hamburg

  Neither rotation calls in Egypt.
- **Maersk (SCA, 1 Dec).** Rabiee met Denmark's ambassador, Lars Bo Møller, about attracting more Maersk investment into Egypt. Container News notes "No specific investment projects, financial commitments or implementation timelines were disclosed."
- **Lloyd's List figures, as quoted by the SCA (1 Dec).** In naming Rabiee 77th on its Top 100, Lloyd's List said October was the canal's best month since the Red Sea crisis. Container capacity transiting reached 3.4 mn TEU, "more than double the level recorded in August and over half of pre-crisis levels". More than 70 container ships of 16,000 TEU or more transited, including 21 Megamax vessels. These are Lloyd's List numbers reported by the SCA; the Lloyd's List page itself was refused.
- **Rebates.** No new SCA rebate circular was found. The circulars page was not readable last week, and no new circular appeared in the news index.

**Key figures**
- November 2026: 1,550 transits (+33.6%); 94.4 mn net tons (+95%); USD 780 mn (+105%).
- October 2026: USD 724 mn (EnterpriseAM). October container capacity transiting: 3.4 mn TEU (Lloyd's List via SCA).
- Hapag-Lloyd: full return in Q1 2027. Premier Alliance FP2 and FE3: phased return from early 2027.

**Date:** SCA release 3 Dec 2026 (call held 3 Dec). Hapag-Lloyd 1 Dec. Premier Alliance 5 Dec. SCA–Denmark meeting 1 Dec.

**Sources**
- SCA, "Adm. Rabiee discusses ways of promoting cooperation with the Secretary-General of the ICS", 3 Dec 2026. https://www.suezcanal.gov.eg/English/MediaCenter/News/Pages/Sca_3-12-2026.aspx (raw: `sca/Sca_3-12-2026.html`) [SCA-3Dec]
- SCA, "For the second consecutive year.. Lloyd's List names Adm. Rabiee amongst the list of the 100 most influential figuers…", 1 Dec 2026. https://www.suezcanal.gov.eg/English/MediaCenter/News/Pages/Sca_1-12-2026.aspx (raw: `sca/Sca_1-12-2026.html`) [SCA-LL]
- SCA, "Adm. Rabiee explores avenues of promoting future cooperation with the Ambassador of the Kingdom of Denmark", 1 Dec 2026. https://www.suezcanal.gov.eg/English/MediaCenter/News/Pages/Sca_1-12-2026(2).aspx (raw: `sca/Sca_1-12-20262.html`) [SCA-DK]
- Zawya / Arab Finance, "Suez Canal revenues surge 105% YoY in November 2026", 3 Dec 2026. https://www.zawya.com/en/business/transport-logistics/suez-canal-revenues-surge-105-yoy-in-november-2026-2750382 (raw: `zw/suez-canal-revenues-surge-105-yoy-in-november-2026-2750382.html`) [AF-SC]
- Container News, "Suez Canal revenues surge 105% in November as vessel traffic recovers", 5 Dec 2026. https://container-news.com/suez-canal-revenues-surge-105-in-november-as-vessel-traffic-recovers/ (raw: `cn1.json`) [CN-SC]
- EnterpriseAM Egypt, "Data point" section, 6 Dec 2026. https://enterpriseam.com/egypt/2026/12/06/fra-clears-halan-beltone-and-arab-african-international-securities-to-short-sell-ahead-of-the-egxs-december-launch/ (raw: `eam_all.txt`) [EAM-6Dec]
- Zawya (Reuters), "Hapag-Lloyd to make full return to Suez Canal in early 2027, CEO says", 1 Dec 2026. https://www.zawya.com/en/business/hapag-lloyd-to-make-full-return-to-suez-canal-in-early-2027-ceo-says-2665490 (raw: `zw/hapag-lloyd-…-2665490.html`) [R-HL]
- Container News, "Premier Alliance plans phased Suez return for two services and drops two EC3 calls", 5 Dec 2026. https://container-news.com/premier-alliance-plans-phased-suez-return-for-two-services-and-drops-two-ec3-calls/ (raw: `cn1.json`) [CN-PA]
- Container News, "Suez Canal Authority eyes further Maersk investments in Egypt", 4 Dec 2026. https://container-news.com/suez-canal-authority-eyes-further-maersk-investments-in-egypt/ (raw: `cn1.json`) [CN-MSK]

**Verbatim quotes**
- "last November witnessed 1550 transits at a total net tonnages of 94.4 million tons generating $780 million in revenues compared to November of last year which witnessed 1160 transits at a total net tonnages of 48.8 million tons generating $380 million in revenues. That is an increase of 33.6% in the number of transits, 95% in tonnages and 105% in generated revenues." [SCA-3Dec]
- "Realistically in Q1 we will have completed a full return to Suez," (Habben Jansen) [R-HL]
- "Premier Alliance plans to bring its FP2 and FE3 services back to the Red Sea and Suez Canal in stages from early 2027." [CN-PA]

**Why it matters for Egypt shippers (analysis).** Net tonnage is again rising about three times faster than the number of transits, which means bigger ships are coming back. With Gemini, Ocean Alliance (FAL1), Hapag-Lloyd and now the Premier Alliance all moving, more Asia–Europe tonnage will pass Port Said in Q1 2027. That improves Asia–Egypt transit times and relay options, and it puts downward pressure on the Asia–East Med premium over time. Carriers are still raising December rates on Asia–Med (Issue 003, item 3). Budget on today's surcharges; do not assume a Suez discount yet.

**Status: VERIFIED.** All figures were read on the SCA's own page. **Discrepancy:** Arab Finance (Zawya) gives November 2025 net tonnage as 48.4 mn tons; the SCA's own page says 48.8 mn. Use the SCA figure.

---

## 2. IMF: Executive Board set for Friday 11 December on the eighth (final) EFF and third RSF reviews; about USD 2.3 bn at stake; EFF expires 15 December

**What changed since last week.** Last week no Board date had been found. **The date is now published: 11 December.**

**Summary.**
- **Board date.** EnterpriseAM (1 Dec) and Arab Finance (3 Dec) report that the IMF Executive Board will consider the eighth and final review of the 48-month EFF and the third RSF review on Friday 11 December, four days before the EFF expires on 15 December. Neither outlet links to an IMF statement, and imf.org was refused by the proxy.
- **Money.** Approval would release about USD 1.5 bn under the EFF and up to about USD 800 mn under the RSF, bringing total disbursements to about USD 9.6 bn (EnterpriseAM).
- **Divestment.** Before the money goes out, the Fund also wants to see roughly USD 1.5 bn in divestment proceeds. By EnterpriseAM's own math, Banque du Caire's IPO took the total to about USD 1.2 bn by mid-November, and Misr Life Insurance's EGP 9.6 bn IPO adds about USD 170 mn. Misr Life began trading on 3 December.
- **IMF policy messages (Arab Finance, 3 Dec):**
  - keep a tight monetary stance, with inflation brought to the CBE's 7% ±2 pp target by Q4 2027
  - keep the exchange rate flexible, with CBE intervention limited to "excessive volatility"
  - reach a primary surplus of 5% of GDP in FY2026/27
  - make timely fuel price adjustments to reach cost recovery
  - speed up divestment of state assets
- **After the programme.** On 6 December the President reviewed a plan to cut budget-sector debt to about 69.5% of GDP by 2030, and the final shape of the National Economic Transformation Programme (2027–2030). Its details are to be announced at Cairo University on 12 December (Presidency release via Zawya).

**Key figures**
- Board: Fri 11 Dec 2026. EFF expiry: Tue 15 Dec 2026.
- About USD 1.5 bn (EFF) plus up to USD 0.8 bn (RSF), so about USD 2.3 bn. Total programme disbursements about USD 9.6 bn.
- Divestment condition about USD 1.5 bn; about USD 1.2 bn plus about USD 170 mn achieved (EnterpriseAM estimate).

**Date:** 1–3 Dec 2026 (reports); 6 Dec 2026 (Presidency).

**Sources**
- EnterpriseAM Egypt, "IMF Executive Board to consider eighth and final EFF review, third RSF review on 11 December", 1 Dec 2026. https://enterpriseam.com/egypt/2026/12/01/imf-executive-board-to-consider-eighth-and-final-eff-review-third-rsf-review-on-11-december/ (raw: `eam_eg2.json`, `eam_all.txt`) [EAM-IMF1]
- EnterpriseAM Egypt, "IMF board meets 11 December on our final program reviews, with up to USD 2.3 bn on the table", 2 Dec 2026. https://enterpriseam.com/egypt/2026/12/02/imf-board-meets-11-december-on-our-final-program-reviews-with-up-to-usd-2-3-bn-on-the-table/ (raw: `eam_all.txt`) [EAM-IMF2]
- Zawya / Arab Finance, "IMF board to discuss final review of Egypt's program on December 11", 3 Dec 2026. https://www.zawya.com/en/economy/imf-board-to-discuss-final-review-of-egypts-program-on-december-11-2696656 (raw: `zw/imf-board-…-2696656.html`) [AF-IMF]
- Zawya (Africa press release, Presidency), "Egypt: President El-Sisi Meets the Prime Minister and the Ministers of Finance, Petroleum, and Planning", 6 Dec 2026. https://www.zawya.com/en/press-release/africa-press-releases/egypt-president-el-sisi-meets-the-prime-minister-and-the-ministers-of-finance-petroleum-and-planning-2825638 (raw: `zw/egypt-president-el-sisi-meets-…-2825638.html`) [PRES-6Dec]

**Verbatim quotes**
- "The IMF's Executive Board meets on 11 December to sign off on the last reviews of our program, four days before the program expires on 15 December. Approval of the eighth and final EFF review would release about USD 1.5 bn, while the third RSF review could unlock up to USD 800 mn, bringing total disbursements to about USD 9.6 bn." [EAM-IMF2]
- "The IMF also stressed the importance of maintaining exchange rate flexibility as the primary safeguard against external shocks, with the CBE limiting its intervention in the foreign exchange market to addressing excessive volatility." [AF-IMF]
- "The President directed that preparations be expedited for a conference to be held at Cairo University on December 12 to announce the final details of the Economic Transformation Program." [PRES-6Dec]

**Why it matters for Egypt shippers (analysis).** A clean Board approval on 11 December is the main near-term support for FX liquidity: about USD 2.3 bn of inflows, plus the signal it sends. The IMF's insistence on a flexible exchange rate and fuel cost-recovery points to more pass-through to trucking diesel and to EGP-priced local charges after the programme ends. Keep EGP quotes short-dated through the 11 December vote, the 15 December expiry and the 17 December MPC.

**Status: VERIFIED** as reported by EnterpriseAM, Arab Finance and the Presidency. The IMF's own calendar or press release was not read (imf.org refused).

---

## 3. CBE, pound and activity: MPC on 17 December; November PMI falls to 46.4 with input costs at an 8-year high, freight costs cited; no bank USD/EGP rate could be read

**What changed since last week.** The November PMI is new. The CBE's late-October move is now described on a fetched page as a 100 bp **hike**. There is still no official or bank exchange rate for the window.

**Summary.**
- **MPC.** The eighth MPC meeting of 2026 is on Thursday 17 December (EnterpriseAM calendar, 6 Dec; unchanged).
- **PMI (S&P Global, 3 Dec).** The PMI fell to 46.4 in November from 47.2 in October, a five-month low. The new orders index fell to its lowest since June, the second-sharpest contraction in almost four years. Input price inflation reached its highest level since July 2018. Arab Finance lists the drivers: metals, oil and food prices, "exchange rate fluctuations and increased energy and freight costs". Supplier delivery times lengthened for the seventh time in eight months, though only marginally. S&P's David Owen refers to "A 100-basis point central bank rate rise in late-October – the first increase in two-and-a-half years".
- **Exchange rate.**
  - **No CBE or bank rate could be read.** cbe.org.eg returned its WAF page, and every bank site tried was refused by the proxy.
  - The only rates on fetched pages:
    - **EnterpriseAM (1 Dec)** puts the pound at "about EGP 54.46/USD". The rate is not dated in the text.
    - **The exchangerate-api.com aggregator** (open.er-api.com) gave a mid-market rate of **53.9218 EGP per USD**, last updated Sun 6 Dec 2026 00:02:31 UTC. This is an aggregator mid-rate, not a bank or CBE rate.
  - For reference, last week Reuters (via Zawya) converted at 54.42 on 30 Nov.
- **Fiscal (Finance Ministry report via Arab Finance, 3 Dec).** The primary surplus was EGP 242.4 bn in Q1 FY2026/27 (July–September). The overall deficit was EGP 512.1 bn.
- **T-bills.** The CBE auctioned USD 900 mn of one-year dollar T-bills on 30 November, replacing USD 961 mn maturing at a weighted average yield of 3.750% (Reuters via Zawya). The result was not found.

**Key figures**
- PMI: 46.4 (Nov) vs 47.2 (Oct). Input prices at their highest since July 2018.
- USD/EGP: about 54.46 (EnterpriseAM, 1 Dec, undated); 53.9218 (aggregator mid-rate, 6 Dec 00:02 UTC). No bank rate read.
- MPC: 17 Dec 2026. The late-October decision was a 100 bp hike, per S&P Global.

**Date:** 30 Nov – 6 Dec 2026.

**Sources**
- Zawya / Arab Finance, "Egypt's non-oil private sector downturn widens in November as costs hit 8-year high: PMI", 3 Dec 2026. https://www.zawya.com/en/economy/egypts-non-oil-private-sector-downturn-widens-in-november-as-costs-hit-8-year-high-pmi-2732598 (raw: `zw/…-2732598.html`) [AF-PMI]
- Zawya (Reuters), "Egypt's non-oil downturn deepens as costs hit eight-year high, PMI shows", 3 Dec 2026. https://www.zawya.com/en/economy/egypts-non-oil-downturn-deepens-as-costs-hit-eight-year-high-pmi-shows-2732494 (raw: `zw/…-2732494.html`) [R-PMI]
- EnterpriseAM Egypt, calendar section, 6 Dec 2026. https://enterpriseam.com/egypt/2026/12/06/733615/ (raw: `eam_all.txt`) [EAM-CAL]
- EnterpriseAM Egypt, "Emerging economies pass half of global output in 2034, if their currencies cooperate", 1 Dec 2026. https://enterpriseam.com/egypt/2026/12/01/emerging-economies-pass-half-of-global-output-in-2034-if-their-currencies-cooperate/ (raw: `eam_all.txt`) [EAM-FX]
- ExchangeRate-API open endpoint, USD base, last update 6 Dec 2026 00:02:31 UTC. https://open.er-api.com/v6/latest/USD (raw: `misc/t_6d06c3.html`) [ERAPI]
- Zawya / Arab Finance, "Egypt records $4.5bln primary surplus in Q1 FY 2026/27", 3 Dec 2026. https://www.zawya.com/en/economy/egypt-records-4.5bln-primary-surplus-in-q1-fy-202627-2696650 (raw: `zw/…-2696650.html`) [AF-FIS]
- Zawya (Reuters), "Egypt to auction $900mln in one-year t-bills on November 30, central bank says", 30 Nov 2026. https://www.zawya.com/en/capital-markets/egypt-to-auction-900mln-in-one-year-t-bills-on-november-30-central-bank-says-2621218 (raw: `zw/…-2621218.html`) [R-TB]

**Verbatim quotes**
- "input cost inflation accelerated to its highest level since July 2018, driven by higher purchase prices for metals, oil, and food products, alongside exchange rate fluctuations and increased energy and freight costs." [AF-PMI]
- "the local currency slid from about EGP 30.95/USD before the March 2024 float to about EGP 54.46/USD." [EAM-FX]
- "17 December (Thursday): Monetary Policy Committee's eighth meeting of 2026." [EAM-CAL]

**Why it matters for Egypt shippers (analysis).** Falling new orders and record input costs point to softer import demand into Q1. Importers are under margin pressure, and some will hold back or consolidate shipments, which favours LCL and smaller FCL lots. Freight costs are now named by Egyptian firms as a driver of their own price rises. Watch the 17 December MPC: a second hike would tighten importer financing further.

**Status: PARTIAL.** PMI, MPC date, fiscal and T-bill figures are VERIFIED. **No official or bank USD/EGP rate with a date was read.** The 53.92 figure is an aggregator mid-rate and must be labelled as such if used.

---

## 4. EU ETS from 10 December: full details on Damietta and Abu Qir; East Port Said already handled 79% of Egypt's transshipment

**What changed since last week.** Last week we had only the 30 November headline story. EnterpriseAM's full piece of 1 December adds:
- how the listing changes the ETS charge
- the qualifying criteria
- the share of transshipment
- an expert view that more Egyptian ports may follow

EnterpriseAM repeated the story on 3 and 4 December. The EU regulation itself has still not been read.

**Summary.**
- **From 10 December**, carriers calling at Damietta or Abu Qir on the way to Europe will pay ETS carbon costs on the voyage counted from the last unlisted port, often in Asia. Without the listing, the count would start at the Egyptian stop.
- **Criteria (EnterpriseAM).** All four listed ports (Damietta, Abu Qir, East Port Said and Tanger Med) are within 300 nautical miles of an EU port, and transshipment makes up more than 65% of their container throughput. "Neither Egypt nor Morocco applies equivalent carbon pricing, the regulation says."
- **Share.** East Port Said alone handled 79% of Egypt's transshipment trade in 2024. EnterpriseAM says it was listed in 2023.
- **Pass-through.** Former Customs Authority official Badawy Ibrahim calls pass-through to cargo owners "a certainty". He expects shipping prices to rise "by the same financial amount paid by maritime shipping lines, or slightly less", starting at container booking. He also expects more regional hubs to be listed, "potentially including Alexandria and El Dekheila". That is his opinion, not an EU plan.
- **Domestic angle.** EnterpriseAM's editorial (1 Dec) says carriers may weigh "rival hubs that Brussels hasn't listed", and argues for a domestic carbon price.

**Key figures**
- Effective date: 10 Dec 2026. Thresholds: within 300 nm of an EU port; transshipment above 65% of throughput.
- East Port Said: 79% of Egypt's transshipment in 2024.

**Date:** 1 Dec 2026 (full story); repeated 3–4 Dec.

**Sources**
- EnterpriseAM Egypt, "Brussels adds Damietta and Abu Qir to EU carbon-scheme transshipment list", 1 Dec 2026. https://enterpriseam.com/egypt/2026/12/01/brussels-adds-damietta-and-abu-qir-to-eu-carbon-scheme-transshipment-list/ (raw: `eam_eg2.json`, `eam_all.txt`) [EAM-ETS]
- EnterpriseAM Egypt, "Until Brussels makes up its mind on carbon, we should set our own price" (editorial), 1 Dec 2026. https://enterpriseam.com/egypt/2026/12/01/until-brussels-makes-up-its-mind-on-carbon-we-should-set-our-own-price/ (raw: `eam_all.txt`) [EAM-ED]

**Verbatim quotes**
- "A stop at a listed transshipment hub no longer counts as a port call, so the voyage is counted from the last unlisted port, often in Asia, rather than from the Egyptian stop. For a ship sailing from Asia to Europe, that means paying for half the emissions of the whole trip instead of the short final leg." [EAM-ETS]
- "East Port Said alone handled 79% of our transshipment trade in 2024 and kept drawing new shipping alliances after it was listed in 2023." [EAM-ETS]
- "The first impact will be an increase in shipping prices by the same financial amount paid by maritime shipping lines, or slightly less," (Ibrahim) [EAM-ETS]

**Why it matters for Egypt shippers (analysis).** From Thursday 10 December, Europe-bound boxes relayed at Damietta or Abu Qir can carry a much larger ETS charge, because it covers half the emissions of the whole voyage from Asia, not just the final leg. Exporters to the EU should ask carriers now for the revised ETS line on bookings sailing after 10 December, and compare direct calls with relay routings. Egypt-origin cargo that loads at Damietta for direct EU calls is a different case from transshipment; ask each carrier how it applies the charge.

**Status: PARTIAL.** VERIFIED as reported by EnterpriseAM. The EU implementing act (number and annex) was not read; eur-lex and climate.ec.europa.eu were refused. **Unresolved:** last week's search-only note dated East Port Said's listing to Implementing Regulation (EU) 2025/1127, while EnterpriseAM says 2023. This does not affect the 10 December date.

---

## 5. EU trade rules: CBAM to cover 417 downstream steel and aluminium products from 2028; Egypt seeks more time; steelmakers fight the EU scrap-export cut-off

**What changed since last week.** The CBAM extension is new (political agreement on Mon 30 Nov). On scrap, last week the EU's non-OECD list outcome was "not found". It is still not adopted, but a fetched page now gives the EU timetable (21 May 2027 cut-off, list by end-2026) and calls the EU position a "proposed EU ban" on ferrous scrap exports to Egypt.

**Summary.**
- **CBAM extension.** The European Parliament and Council reached political agreement on Monday night, 30 November, to add 417 downstream steel- and aluminium-intensive products to CBAM from 1 January 2028. EU imports covered would rise to about EUR 265 bn from EUR 111 bn. A product qualifies if:
  - carbon costs are at least 5% of its total cost
  - imports are at least 10% of the EU market for it
  - its production emits at least 150k t of CO2

  The release does not name the 417 products. Formal adoption is still pending. The government is negotiating a phased timetable. Earlier government estimates put the loss from non-compliance with current CBAM rules at USD 317 mn a year, of which USD 236 mn falls on iron and steel.
- **SCZone emissions reporting.** SCZone issued its first carbon-footprint reports for East Port Said, West Port Said and Sokhna (covering 2025), with offsets of 15.4k t CO2e (statement via EnterpriseAM, 3 Dec).
- **Scrap.** Five steelmakers (Suez Steel, Ezz Steel, Beshay Steel, Egyptian Steel and Marakby Steel) back the government's push to reverse "a proposed EU ban on ferrous scrap exports to Egypt" (EnterpriseAM, 1 Dec). The EU will stop exporting waste to non-OECD countries from 21 May 2027, except for certain non-hazardous waste going to countries that ask and qualify. The first approved list is due by end-2026.

**Key figures**
- CBAM: 417 products; from 1 Jan 2028; EUR 265 bn of imports covered (from EUR 111 bn).
- Egypt CBAM exposure (current rules): USD 317 mn a year, 74% of it iron and steel.
- EU waste-export cut-off for non-OECD countries: 21 May 2027. Approved list due by end-2026.

**Date:** 1 and 3 Dec 2026.

**Sources**
- EnterpriseAM Egypt, "EU lawmakers agree to extend carbon border levy to 417 steel-and aluminum-heavy product categories from 2028", 3 Dec 2026. https://enterpriseam.com/egypt/2026/12/03/eu-lawmakers-agree-to-extend-carbon-border-levy-to-417-steel-and-aluminum-heavy-product-categories-from-2028/ (raw: `eam_all.txt`) [EAM-CBAM]
- EnterpriseAM Egypt, "Fighting for EU scrap" section, 1 Dec 2026. https://enterpriseam.com/egypt/2026/12/01/misr-life-ins-s-retail-book-closed-53-8x-oversubscribed-second-only-to-gourmet-among-the-egxs-five-ipos-this-year/ (raw: `eam_all.txt`) [EAM-SCRAP]

**Verbatim quotes**
- "The European Parliament and Council reached a political agreement on Monday night to add 417 downstream products to the Carbon Border Adjustment Mechanism (CBAM), according to a press release (pdf) from the European Commission." [EAM-CBAM]
- "Scrap is a productive raw material, not waste destined for disposal, and is essential to Egypt's lower-carbon steelmaking," (steel producers' statement) [EAM-SCRAP]
- "The EU will stop exporting waste to non-OECD countries from 21 May 2027, except for certain non-hazardous waste going to countries that explicitly ask to keep receiving it and show they can manage it sustainably." [EAM-SCRAP]

**Why it matters for Egypt shippers (analysis).** Metal fabricators exporting to the EU (structures, fittings, components) will need verified emissions data by 2028, or their buyers pay default values. That affects their pricing and, in the end, their volumes on Egypt–EU lanes. Scrap importers face a hard stop on EU-origin scrap from 21 May 2027 unless Egypt makes the list. Scrap flows on EU–Alexandria/Damietta bulk and box routes are at risk.

**Status: VERIFIED** as reported by EnterpriseAM. The Commission press release itself was not fetched.

---

## 6. Red Sea security: Houthis claim a strike on Jeddah port (unconfirmed by Riyadh); attacks on Saudi energy sites continue; Gulf of Aden piracy threat "SUBSTANTIAL" through the monsoon

**What changed since last week.** Last week we had the 29 November **threat** against Saudi Red Sea ports. Since then:
- the Houthis **claimed an actual attack on Jeddah port**; Saudi authorities have not confirmed it
- strikes continued on 30 November and 1 and 3 December
- the Marsa Virgo boarding ended with the crew safe

**Summary.**
- **Jeddah claim (Reuters via Zawya, 30 Nov).** "Yemen's Houthis said on Sunday they attacked Saudi Arabia's Jeddah port and two gas facilities in the oil-rich Eastern Province". "Saudi Arabian authorities have not confirmed or issued any statement regarding a Houthi attack." The coalition said it destroyed five Houthi "operational capabilities" at Ras Isa.
- **Further attacks:**
  - 30 Nov: Houthi drones hit a gas facility at Khamis Mushait, causing a limited fire with no injuries and no impact on operations (coalition)
  - 1 Dec: the coalition shot down two cruise missiles bound for Riyadh and six drones over the Eastern Province
  - 3 Dec: another cruise missile was aimed at Riyadh, and debris fell on an office building

  Reuters says the attacks have cancelled most international flights to Riyadh.
- **Gulf of Aden (gCaptain, 30 Nov).** The pirates left the Panama-flagged containership Marsa Virgo, and the crew are safe. JMIC rates the Gulf of Aden threat SUBSTANTIAL. It warns that conditions favour piracy through the December–March northeast monsoon. The tanker Asana, hijacked on 17 July, is still held.
- **Analysis piece (Container News, 1 Dec).** It lists four indicators to watch:
  - war-risk premiums for Jeddah and Yanbu calls
  - whether carriers suspend Jeddah calls
  - any direct Saudi–Houthi channel
  - Houthi pressure towards Lahij and Aden

  It argues that if Aden fell, a Bab al-Mandab toll regime "resembling Iran's toll system" would become possible. This is analysis, not a reported event.
- **No carrier suspension of Jeddah calls was found.** Several carriers were adding Jeddah–Sokhna capacity in the same week (item 7).

**Key figures**
- Houthi-claimed targets on 29 Nov: Jeddah port and two Eastern Province gas facilities (unconfirmed).
- JMIC: Gulf of Aden SUBSTANTIAL; piracy season December–March.

**Date:** 29 Nov – 3 Dec 2026.

**Sources**
- Zawya (Reuters), "Yemen's Houthis say they attacked Saudi Arabia's Jeddah port", 30 Nov 2026. https://www.zawya.com/en/world/yemens-houthis-say-they-attacked-saudi-arabias-jeddah-port-2621295 (raw: `zw/…-2621295.html`) [R-JED]
- Zawya (Reuters), "Saudi-led coalition says Yemen's Houthis attacked gas facility", 1 Dec 2026. https://www.zawya.com/en/world/saudi-led-coalition-says-yemens-houthis-attacked-gas-facility-2652976 (raw: `zw/…-2652976.html`) [R-KM]
- Zawya (Reuters), "Mideast Stocks: Most Gulf markets fall on naval attacks, Saudi-Houthi conflict", 1 Dec 2026. https://www.zawya.com/en/capital-markets/mideast-stocks-most-gulf-markets-fall-on-naval-attacks-saudi-houthi-conflict-2668536 (raw: `zw/…-2668536.html`) [R-MS1]
- Zawya (Reuters), "Mideast Stocks: Saudi, Qatari equities shrug off Houthi feud, maritime worries to end higher", 3 Dec 2026. https://www.zawya.com/en/capital-markets/mideast-stocks-saudi-qatari-equities-shrug-off-houthi-feud-maritime-worries-to-end-higher-2756739 (raw: `zw/…-2756739.html`) [R-MS3]
- gCaptain, "Pirates Abandon Containership in Gulf of Aden, All Crew Safe", 30 Nov 2026. https://gcaptain.com/pirates-abandon-containership-in-gulf-of-aden-all-crew-safe/ (raw: `gc1.json`) [GC-PIR]
- Container News, "Houthis are pushing Riyadh while logistics infrastructure pays the price", 1 Dec 2026. https://container-news.com/houthis-are-pushing-riyadh-while-logistics-infrastructure-pays-the-price/ (raw: `cn1.json`) [CN-HOU]

**Verbatim quotes**
- "Yemen's Houthis said on Sunday they attacked Saudi Arabia's Jeddah port and two gas facilities in the oil-rich Eastern Province as hostilities between the kingdom and the Iran-aligned group intensify." [R-JED]
- "Saudi Arabian authorities have not confirmed or issued any statement regarding a Houthi attack." [R-JED]
- "JMIC warned that seasonal weather conditions are expected to remain conducive to offshore pirate activity through the northeast monsoon season, which runs from December through March." [GC-PIR]

**Why it matters for Egypt shippers (analysis).** Jeddah is now Sokhna's busiest relay partner (item 7), and it has moved from "threatened" to "claimed target". No damage, closure or carrier suspension has been reported. Shippers relaying India and Asia cargo via Jeddah into Sokhna or Safaga should confirm war-risk wording and contingency routing (a direct Sokhna call, or relay via Port Said) before January bookings. Gulf of Aden piracy risk peaks over the same months.

**Status: VERIFIED** that the claims, threats and interceptions were reported. **Not verified:** any actual damage at Jeddah port. Saudi Arabia has not confirmed an attack.

---

## 7. Red Sea network into Egypt: Folk Maritime adds Yang Ming (Sokhna–Jeddah, weekly) and Arkas (Safaga–Jeddah, every 10 days); COSCO RES1 runs one ship of about 1,800 TEU; Wan Hai joins ESL's India–Red Sea loop; a Sokhna–Aden link is reported

**What changed since last week.** Last week RES1 was reported "up to 2,200 TEU" (Mawani). Container News now says COSCO runs a **single vessel of about 1,800 TEU, sailing about every nine days**. ESL's IRC2 is now a **joint service with Wan Hai** (four ships averaging 2,800 TEU). Last week it was ESL alone "from 20 Dec"; Container News now says "mid-December". The Folk Maritime slot charters and the CU Lines change are new.

**Summary.**
- **Folk Maritime slot charters (5 Dec).** Yang Ming will market Sokhna–Jeddah as Red Sea Express (RSX), weekly. Arkas will market Safaga–Jeddah as Intra Red Sea Service (IRS), every ten days. Folk operates both. EnterpriseAM says Folk's Red Sea Express links Jeddah and Yanbu with Ain Sokhna and Aqaba on a 1.1k TEU ship.
- **COSCO RES1:** one vessel of about 1,800 TEU, sailing about every nine days, Sokhna–Jeddah (Container News, 5 Dec).
- **Sokhna–Aden.** Egyptian agent All In Shipping has "reportedly" opened a Sokhna–Aden service. Container News itself qualifies this as reported.
- **CU Lines REX.** CU Lines now runs the service alone after X-Press Feeders left: Ningbo – Nansha – Shekou – Jeddah – Sokhna – Port Klang – Ningbo, with ships of 1,500–2,800 TEU. X-Press Feeders keeps the CRX code for a separate Far East–Red Sea loop with RCL and T.S. Lines.
- **ESL and Wan Hai IRC2/IRX (mid-December).** The loop is Mundra – Nhava Sheva – Jeddah – Aqaba – Mundra, with two ships from each carrier averaging 2,800 TEU. ESL's existing IRC calls Sokhna: Nhava Sheva – Djibouti – Jeddah – Aqaba – Sokhna – Sohar – Nhava Sheva.
- **PIL RS2.** EnterpriseAM says PIL's 12k TEU RS2 added calls at both Jeddah and Sokhna earlier this year.

**Key figures**
- RES1: about 1,800 TEU, one ship, about every 9 days (previously reported "up to 2,200 TEU").
- Yang Ming RSX: Sokhna–Jeddah, weekly. Arkas IRS: Safaga–Jeddah, every 10 days.
- IRC2/IRX: 4 × about 2,800 TEU, from mid-December.

**Date:** 1–5 Dec 2026.

**Sources**
- Container News, "Folk Maritime adds Yang Ming and Arkas as slot charterers between Egypt and Jeddah", 5 Dec 2026. https://container-news.com/folk-maritime-adds-yang-ming-and-arkas-as-slot-charterers-between-egypt-and-jeddah/ (raw: `cn1.json`) [CN-FOLK]
- Container News, "Sokhna gains new shipping links as CU Lines exits China–Philippines slot agreement", 5 Dec 2026. https://container-news.com/sokhna-gains-new-shipping-links-as-cu-lines-exits-china-philippines-slot-agreement/ (raw: `cn1.json`) [CN-SOK]
- Container News, "CU Lines to operate Red Sea Express alone after X-Press Feeders exits", 5 Dec 2026. https://container-news.com/cu-lines-to-operate-red-sea-express-alone-after-x-press-feeders-exits/ (raw: `cn1.json`) [CN-CUL]
- Container News, "Emirates Shipping Line and Wan Hai to launch India–Red Sea service", 5 Dec 2026. https://container-news.com/emirates-shipping-line-and-wan-hai-to-launch-india-red-sea-service/ (raw: `cn1.json`) [CN-ESL]
- EnterpriseAM Infrastructure, "Jeddah, Sokhna, repeat" section, 1 Dec 2026. https://enterpriseam.com/infrastructure/2026/12/01/japan-triples-adnocs-crude-storage-space-in-the-country-to-24-mn-barrels-and-will-buy-up-to-8-mn-for-its-reserves/ (raw: `eam_infra.txt`) [EAM-JED]

**Verbatim quotes**
- "Yang Ming will market its allocation as Red Sea Express (RSX). The service will connect Sokhna and Jeddah on a weekly schedule, giving shippers using Sokhna a sailing each week under the Yang Ming name." [CN-FOLK]
- "The carrier has deployed a single vessel with a capacity of about 1,800 TEU on the route, with sailings approximately every nine days." [CN-SOK]
- "Emirates Shipping Line and Wan Hai Lines will launch a joint service in mid-December linking Mundra and Nhava Sheva with Jeddah and Aqaba." [CN-ESL]

**Why it matters for Egypt shippers (analysis).** Sokhna and Safaga now have more named Jeddah connections than at any point covered in these issues: Folk under its own name and as Yang Ming RSX, COSCO RES1, PIL RS2, and CU Lines REX calling both ports. That means more choice and more carrier brands, but much of it is the same Folk tonnage. When comparing quotes, check whether two offers are in fact the same ship. Safaga gains a branded box link (Arkas IRS) useful for Upper Egypt cargo. The concentration on Jeddah is also the risk flagged in item 6.

**Status: VERIFIED.** The Sokhna–Aden service is reported only ("reportedly") and is not confirmed by the operator. Start dates for the Folk slot charters are not given.

---

## 8. Mediterranean network and charges: CMA CGM EMED2 drops Türkiye and keeps Port Said and Alexandria; Arkas leaves Hapag-Lloyd's Damietta–West Africa WAX; Maersk's Egypt export booking fee at USD 47; Russian ro-ro presumed sunk off El Alamein

**What changed since last week.** Last week ZIM's LBX restarted without Alexandria. This week DP World takes slots on LBX, which still has no Egyptian call. The other items are new.

**Summary.**
- **CMA CGM EMED2 (6 Dec).** Antalya and Iskenderun have been removed. The revised rotation is Beirut – Port Said – Alexandria – Alexandria – Limassol – Tripoli (Lebanon) – Lattakia – Beirut, with two ships of about 1,000 TEU. (Last week, CMA CGM's separate EGAL loop added Antalya.)
- **Hapag-Lloyd WAX (5 Dec).** Arkas will stop chartering slots on this Mediterranean–West Africa Express; Hapag-Lloyd keeps the full rotation. From Damietta, the service calls at Izmit, Gemlik, Istanbul, Valencia, Tangier, Lagos (Tin Can and Apapa), Onne, Cotonou, Tema and Lomé, then returns to Damietta via Tangier and Barcelona.
- **ZIM LBX (5 Dec).** DP World Shipping Solutions takes slots and markets it as "Israel–Black Sea". The rotation is Ashdod – Haifa – Constanta – Varna – Haifa, with no Egyptian call.
- **Maersk export booking fee (Container News, 1 Dec).** For Egypt origin the fee is USD 47 per standard container and USD 94 for open-top or flat-rack. The effective date is not legible on the fetched page (the article's opening is cut off).
- **Security off Egypt's Mediterranean coast (Reuters via Zawya and gCaptain, 30 Nov–1 Dec).** The Russian-flagged ro-ro Baltic Leader is presumed sunk after an "act of piracy/armed attack" distress call on 11 November, about 180 km north of El Alamein, while en route to Port Said. A European security source said it was likely attacked by small craft and drones. The bulk carrier Napa rescued 15 crew and landed them at Port Said on 12 November. Reuters could not independently confirm what happened. The owner, MG-Flot, is under US and EU sanctions.

**Key figures**
- EMED2: two ships of about 1,000 TEU; Port Said plus a double Alexandria call.
- Maersk booking fee, Egypt origin: USD 47 standard / USD 94 open-top or flat-rack.
- Baltic Leader: last contact 11 Nov, about 180 km north of El Alamein; 15 crew rescued.

**Date:** 30 Nov – 6 Dec 2026 (the Baltic Leader incident dates from 11 Nov and was first reported on 30 Nov).

**Sources**
- Container News, "CMA CGM drops Antalya and Iskenderun from EMED2 service", 6 Dec 2026. https://container-news.com/cma-cgm-drops-antalya-and-iskenderun-from-emed2-service/ (raw: `cn1.json`) [CN-EMED2]
- Container News, "Arkas to end slot charter on Hapag-Lloyd's WAX service", 5 Dec 2026. https://container-news.com/arkas-to-end-slot-charter-on-hapag-lloyds-wax-service/ (raw: `cn1.json`) [CN-WAX]
- Container News, "DP World to take slots on ZIM's Levant Black Sea Express", 5 Dec 2026. https://container-news.com/dp-world-to-take-slots-on-zims-levant-black-sea-express/ (raw: `cn1.json`) [CN-LBX]
- Container News, "Maersk revises export booking fees for worldwide shipments", 1 Dec 2026. https://container-news.com/maersk-revises-export-booking-fees-for-worldwide-shipments/ (raw: `cn1.json`, `cn_maersk_fee.html`) [CN-FEE]
- Zawya (Reuters), "Russian cargo ship possibly sank off Egypt's coast, three sources say", 1 Dec 2026. https://www.zawya.com/en/world/russian-cargo-ship-possibly-sank-off-egypts-coast-three-sources-say-2652915 (raw: `zw/…-2652915.html`); also gCaptain (Reuters), 1 Dec 2026, https://gcaptain.com/russian-cargo-ship-feared-sunk-near-egypt-after-crew-rescued/ (raw: `gc1.json`) [R-BL]

**Verbatim quotes**
- "The revised rotation is Beirut → Port Said → Alexandria → Alexandria → Limassol → Tripoli (Lebanon) → Lattakia → Beirut." [CN-EMED2]
- "On November 11, while north of Egypt's coast and en route to Port Said, it issued a distress message reporting an "act of piracy/armed attack in progress" before going silent, the source said." [R-BL]

**Why it matters for Egypt shippers (analysis).** Egypt–Lebanon–Cyprus–Syria feeder capacity on EMED2 stays, and the loop is now tighter without the Turkish calls. Türkiye-bound cargo from Alexandria should look to EGAL instead. Arkas customers on Damietta–West Africa move to Hapag-Lloyd's own booking. The Baltic Leader case is the first reported suspected drone attack on a merchant ship off Egypt's Mediterranean coast in these files. It concerns a sanctioned Russian operator, but underwriters may still look at Port Said approach risk.

**Status: VERIFIED.** The cause of the Baltic Leader's loss is unconfirmed, and Reuters says so. The Maersk fee's effective date was not read.

---

## 9. Gas and energy: President reviews gas supply "throughout 2027" and new multi-year deals; September gas output down 12.5% y-o-y; Arcius plans USD 1 bn for Harmattan; Egypt offers to refine Iraqi crude

**What changed since last week.** Last week covered the LNG cargoes turned away, the gas cuts to industry and AlexFert's 16 Nov–31 Dec gas price. This week the government's planning horizon moves to **2027** (Presidency, 6 Dec), and there is a new upstream commitment. No new LNG cargo or industrial gas-cut figures were found in the window.

**Summary.**
- **Presidency (6 Dec).** Petroleum Minister Karim Badawi reviewed supplies of petroleum products and gas, consumption, rationing initiatives and "efforts to secure the domestic market's requirements for natural gas and crude oil throughout 2027". The gas strategy combines existing contracts with "negotiations on new multi-year supply agreements". No volumes or prices were given.
- **Output (JODI via Reuters, 30 Nov).** Egypt produced 3.09 bcm of gas in September, down 12.5% y-o-y and 49% below September 2021. Former minister Tarek El Molla said reliance on imports is "not sustainable", and that Egypt should keep some LNG export capacity for its own gas.
- **Arcius (BP–XRG JV) (EnterpriseAM Infrastructure, 3 Dec).** It plans to invest USD 1 bn next year to bring the offshore Harmattan field into production before mid-2028: up to 200 mmcf/d, up to three wells, a platform and a 50 km pipeline.
- **Iraq (30 Nov–1 Dec).** A joint technical team will draft an oil and gas MoU. Badawi proposed using spare Egyptian refinery capacity to process Iraqi crude. Last week's 10 mn bbl crude-supply study is not updated on any fetched page.

**Key figures**
- Gas output, September 2026: 3.09 bcm (−12.5% y-o-y).
- Harmattan: USD 1 bn in 2027; up to 200 mmcf/d before mid-2028.
- AlexFert's revised gas price period still ends 31 Dec (Issue 003).

**Date:** 30 Nov – 6 Dec 2026.

**Sources**
- Presidency via Zawya, 6 Dec 2026 (link in item 2). [PRES-6Dec]
- Zawya (Reuters), "Egypt still attractive to gas investors despite output slump, ex-oil minister says", 30 Nov 2026. https://www.zawya.com/en/projects/energy/egypt-still-attractive-to-gas-investors-despite-output-slump-ex-oil-minister-says-2624736 (raw: `zw/…-2624736.html`) [R-GAS]
- EnterpriseAM Infrastructure, "Tracking the Gulf's megaproject pipeline…", 3 Dec 2026. https://enterpriseam.com/infrastructure/2026/12/03/tracking-the-gulfs-megaproject-pipeline-whats-in-talks-open-for-bids-signed-and-launched-6/ (raw: `eam_infra.txt`) [EAM-ARC]
- Zawya / Daily News Egypt, "Iraq and Egypt to draft oil and gas MoU as Badawi offers refining capacity for Iraqi crude", 1 Dec 2026. https://www.zawya.com/en/projects/energy/iraq-and-egypt-to-draft-oil-and-gas-mou-as-badawi-offers-refining-capacity-for-iraqi-crude-2652862 (raw: `zw/…-2652862.html`) [DNE-IQ]

**Verbatim quotes**
- "He noted that the strategy for securing the required quantities of natural gas relies on a combination of existing contracts with international companies and negotiations on new multi-year supply agreements." [PRES-6Dec]
- "Egypt produced 3.09 billion cubic metres of gas in September, 12.5% less than a year earlier and 49% less than in September 2021, according to data from the Joint Organisations Data Initiative (JODI)." [R-GAS]

**Why it matters for Egypt shippers (analysis).** Gas supply is being planned a year ahead, and new supply (Harmattan) is not due before mid-2028. Gas-intensive exporters (fertiliser, methanol, steel, ceramics) therefore stay exposed to rationing and price changes through 2027. Bulk and project desks should expect irregular fertiliser export programmes, and a possible policy reset when AlexFert's current gas price period ends on 31 December.

**Status: VERIFIED.**

---

## 10. Trade partners: Iraq studies "activating" the FTA and easing truck entry; Gulf conformity certificates (SASO, G-Mark) can now be tested in Egypt; UK talks cover rules of origin and customs; garment exporters head to Kenya

**What changed since last week.** Last week covered Iraq's visa lifting and Joint Committee package. This week Egypt's ministers took the talks to Baghdad, with **trade-specific outcomes**: FTA arrangements, truck entry and a business council. The Gulf certification MoU and the UK talks are new.

**Summary.**
- **Iraq (Investment Minister Farid in Baghdad, Arab Finance via Zawya, 3 Dec):**
  - both sides agreed to study "balanced free trade arrangements"; Iraqi minister Al-Ani stressed "activating the free trade agreement"
  - discussions covered "facilitating the entry of Egyptian trucks into Iraq and Iraqi vehicles into Egypt"
  - the Egyptian side of the Egyptian–Iraqi Business Council is to be announced "next week"
  - dedicated investment, industrial and logistics zones in Iraq are planned for Egyptian industries, especially pharmaceuticals
  - Egypt will take part in the Baghdad International Fair from 23 Jan 2027

  The industry and electricity ministers also visited Baghdad (fertiliser, sulphur and pharmaceutical projects; an Egypt–Jordan–Iraq power link).
- **Gulf certification (DNE via Zawya, 3 Dec).** Egypt's Photon X and Saudi Arabia's Meqyas signed a three-year MoU, witnessed by Industry Minister Khaled Hashem. Egyptian factories can obtain SASO, G-Mark and Energy Efficiency Rating certificates through testing in Photon X's accredited labs in Egypt, without sending samples abroad. It mainly benefits electrical appliances and electronics. The Industrial Modernisation Centre's lab-matching platform is to launch "soon".
- **UK (Arab Finance via Zawya, 1 Dec).** Talks covered agricultural trade, joint export offerings, rules of origin, regulatory cooperation, customs cooperation and data. No agreement was announced.
- **China (3 Dec).** The Export Development Authority arranged meetings with Alibaba, Huawei, Didi, Trip.com and Zhaogang under a July 2025 e-commerce MoU.
- **Africa.**
  - Garments (DNE via Zawya, 2 Dec): exports are expected above USD 4 bn in 2026, from about USD 3.4 bn in 2025, and grew 19% y-o-y in Q3. A 30-company trade mission goes to Kenya "next week", alongside containers of garments shipped to Nairobi. The chamber has a protocol with Beit Masr (Egyptian Industrial Exports Co.) to tackle exporters' "financial and logistical challenges" in Africa.
  - Foreign Minister Abdelatty announced three new Africa entities (EnterpriseAM, 2 Dec): a USD 100 mn Nile basin water fund; an agency to ensure investment and trade in Africa for micro and small firms and to cover political risk; and an investment company starting with mining, agriculture and manufacturing.

**Key figures**
- Garment exports: more than USD 4 bn expected in 2026 (from about USD 3.4 bn); Q3 +19% y-o-y.
- Baghdad International Fair: from 23 Jan 2027.
- Photon X–Meqyas MoU: three years; SASO, G-Mark and EER.

**Date:** 30 Nov – 3 Dec 2026.

**Sources**
- Zawya / Arab Finance, "Egypt, Iraq mull activating free trade agreement, expanding investments", 3 Dec 2026. https://www.zawya.com/en/economy/egypt-iraq-mull-activating-free-trade-agreement-expanding-investments-2696661 (raw: `zw/…-2696661.html`) [AF-IQ]
- Zawya / Arab Finance, "Egypt, Iraq mull industrial integration, joint investments in fertilizers, pharmaceuticals", 1 Dec 2026. https://www.zawya.com/en/economy/egypt-iraq-mull-industrial-integration-joint-investments-in-fertilizers-pharmaceuticals-2652554 (raw: `zw/…-2652554.html`) [AF-IQ2]
- EnterpriseAM Egypt, "Egypt and Iraq put the three-way power link first in a new electricity partnership", 2 Dec 2026. https://enterpriseam.com/egypt/2026/12/02/egypt-and-iraq-put-the-three-way-power-link-first-in-a-new-electricity-partnership/ (raw: `eam_all.txt`) [EAM-IQ]
- Zawya / Daily News Egypt, "Egyptian factories to obtain Gulf export certification through local testing", 3 Dec 2026. https://www.zawya.com/en/projects/egyptian-factories-to-obtain-gulf-export-certification-through-local-testing-2725921 (raw: `zw/…-2725921.html`) [DNE-GCC]
- Zawya / Arab Finance, "Egypt, UK probe deeper trade, investment ties", 1 Dec 2026. https://www.zawya.com/en/business/egypt-uk-probe-deeper-trade-investment-ties-2647659 (raw: `zw/…-2647659.html`) [AF-UK]
- Zawya / Arab Finance, "Egypt eyes boosting exports to China through e-commerce cooperation", 3 Dec 2026. https://www.zawya.com/en/economy/egypt-eyes-boosting-exports-to-china-through-e-commerce-cooperation-2696649 (raw: `zw/…-2696649.html`) [AF-CN]
- Zawya / Daily News Egypt, "Egypt's garment exports projected to surpass $4bln in 2026", 2 Dec 2026. https://www.zawya.com/en/projects/north-africa/egypts-garment-exports-projected-to-surpass-4bln-in-2026-2676731 (raw: `zw/…-2676731.html`) [DNE-RMG]
- EnterpriseAM Egypt, "Egypt sets up three Africa institutions, led by USD 100 mn Nile basin water fund", 2 Dec 2026. https://enterpriseam.com/egypt/2026/12/02/egypt-sets-up-three-africa-institutions-led-by-usd-100-mn-nile-basin-water-fund/ (raw: `eam_all.txt`) [EAM-AF]

**Verbatim quotes**
- "Discussions also covered facilitating the entry of Egyptian trucks into Iraq and Iraqi vehicles into Egypt, alongside streamlining entry visa procedures between the two countries." [AF-IQ]
- "The agreement aims to facilitate access to conformity certificates required for exports to Gulf markets, including SASO, G-Mark and Energy Efficiency Rating (EER) certificates, by enabling manufacturers to conduct the necessary technical tests at Photon X's accredited laboratories in Egypt." [DNE-GCC]
- "The mission will coincide with the shipment of containers carrying various Egyptian products, particularly ready-made garments, to Nairobi, as part of efforts to establish new export channels and diversify the sector's export destinations." [DNE-RMG]

**Why it matters for Egypt shippers (analysis).** If Egyptian trucks gain easier entry into Iraq, a road option via Jordan opens beside the Aqaba and Jeddah sea legs for FMCG and pharma, which avoids Hormuz entirely. Testing for Gulf certificates in Egypt removes a lead-time step for appliance and electronics exporters to Saudi Arabia, so shipments can be booked closer to production. Garment exporters are seeding East Africa (Mombasa–Nairobi), a lane that needs consolidation and inland-delivery quotes.

**Status: VERIFIED.** All items are statements of intent or MoUs; none is yet a signed trade agreement. The truck-entry discussion has no published rule.

---

## 11. SCZone and port-side investment: ship-waste facility at East Port Said; Jushi weighs USD 1.4 bn at Sokhna; Prometeon's USD 550 mn Alexandria tyre plant

**What changed since last week.** Last week covered Xin Feng Ming at Sokhna and the Zhejiang delegation. These are new projects.

**Summary.**
- **Ship-waste facility (SCA–SCZone joint release, 5 Dec).** SCZONE signed a contract with Antipollution Egypt (V Group / Antipollution, Greece) to build an integrated facility for receiving and managing ship-generated waste on a 40,000 m² site in the East Port Said Integrated Industrial Zone. The SCA ties it to its "Green Canal" 2030 strategy. No investment value or start date was given.
- **Jushi (GAFI via EnterpriseAM, 2 Dec).** The Chinese fiberglass maker is weighing an estimated USD 1.4 bn integrated production base on 500k m² at Ain Sokhna. No timetable, capacity or land decision has been given. Jushi already runs lines in SCZone with capacity above 300k t a year.
- **Prometeon Tyre Group Egypt (DNE via Zawya, 2 Dec).** The company, owned by China National Tire and Rubber, plans about USD 550 mn for a new plant in Amreya, Alexandria, and upgrades. The new plant adds about 1.5 mn tyres a year for trucks, construction equipment and tractors. The existing plant makes about 1.1 mn a year and exports nearly 70% of them.
- **Russian Industrial Zone.** Presidents El-Sisi and Putin (call of 30 Nov) agreed to proceed with the zone in SCZone "according to their respective timelines". No new date was given.
- **Tenth of Ramadan dry port.** EnterpriseAM's calendar (6 Dec) lists April 2027 for the start of operations.

**Key figures**
- Waste facility: 40,000 m² at East Port Said.
- Jushi: about USD 1.4 bn, 500k m² (under consideration).
- Prometeon: about USD 550 mn; +1.5 mn tyres a year; current exports about 70% of 1.1 mn.

**Date:** 30 Nov – 6 Dec 2026.

**Sources**
- SCA / SCZONE joint press release, "SCZONE and Antipollution Egypt Sign Contract to Establish an Integrated Ship Waste Reception and Management Facility", 5 Dec 2026. https://www.suezcanal.gov.eg/English/MediaCenter/News/Pages/SCA_5-12-2026.aspx (raw: `sca/SCA_5-12-2026.html`) [SCA-5Dec]
- EnterpriseAM Egypt, "Breaking a glass ceiling" section, 2 Dec 2026 (link in item 10, [EAM-IQ]). [EAM-JUSHI]
- Zawya / Daily News Egypt, "Prometeon to spend $550mln on new Alexandria tyre plant", 2 Dec 2026. https://www.zawya.com/en/projects/prometeon-to-spend-550mln-on-new-alexandria-tyre-plant-2676722 (raw: `zw/…-2676722.html`) [DNE-PRO]
- Zawya (Presidency release), "Egypt: President El-Sisi Speaks with Russian President Vladimir Putin", 1 Dec 2026. https://www.zawya.com/en/press-release/africa-press-releases/egypt-president-el-sisi-speaks-with-russian-president-vladimir-putin-2660337 (raw: `zw/…-2660337.html`) [PRES-RU]
- EnterpriseAM calendar, 6 Dec 2026 (link in item 3). [EAM-CAL]

**Verbatim quotes**
- "Under the contract, an integrated facility for the reception and management of ship-generated waste will be established on a 40,000-square-metre site in SCZONE's East Port Said Integrated Industrial Zone" [SCA-5Dec]
- "The existing plant produces about 1.1m truck and construction equipment tyres a year and exports nearly 70% of them." [DNE-PRO]

**Why it matters for Egypt shippers (analysis).** Port-side waste reception adds a service that ships transiting Suez or calling at East Port Said can use, which helps the canal's commercial pitch. Prometeon is a steady export shipper out of Alexandria/Dekheila, and its expansion means more tyre export boxes from 2027–28. Machinery for the plant will move through Alexandria first. Jushi at Sokhna would add Red Sea-side export tonnage, but nothing is committed yet.

**Status: VERIFIED.** Jushi is "weighing" only.

---

## 12. Customs, rebates and the trucking chain: no customs, ACI or Nafeza decree found; AGL clears its last competition approval for Egytrans Nosco; Sisi floats doubling the fuel-tanker fleet after the Ring Road fire

**What changed since last week.** The AGL deal has cleared its last approval (new). Last week's Ring Road fire has led to a presidential proposal on tanker fleets and operating hours (new). There is still no customs or rebate news.

**Summary.**
- **Customs / ACI / Nafeza / GOEIC.** No decree, fee change or procedure change dated 30 Nov – 6 Dec was found on any fetched page. nafeza.gov.eg, customs.gov.eg, goeic.gov.eg and mof.gov.eg were all refused. WebSearch surfaced only Decree 262/2026 (June) and the January 2026 air-ACI mandate, both older. GOEIC's head appeared at a garment show (item 10) but announced no rule change.
- **Export rebate programme.** No payout, rule or new budget figure was found on a fetched page in the window. WebSearch pointed only to August and November 2026 items on refused hosts (Ahram, Arab Finance).
- **AGL / Egytrans Nosco (EnterpriseAM, 6 Dec).** The Egyptian Competition Authority approved MSC-owned AGL's acquisition of 75–100% of EGX-listed Egytrans Nosco without conditions. The deal had already cleared Comesa and Saudi regulators. AGL must submit its mandatory tender offer by 21 December (FRA deadline, previously 27 September).
- **Fuel tankers (Al-Sisi via DNE/Zawya, 30 Nov–1 Dec):**
  - doubling the petroleum-tanker fleet to about 7,000 vehicles would cost EGP 25–30 bn and could allow tankers to be confined to set hours
  - Egypt has 3,330–3,500 tankers making about 1.5 mn trips a year, and about 1.5 mn trucks
  - measures under discussion: speed limiters on tankers, tougher penalties and stricter licensing
- **Competition Law 163 of 2026** (signed 30 Nov) takes effect on 1 March 2027. Its merger thresholds are EGP 2.5 bn combined Egypt turnover or assets, or EGP 15 bn globally (EnterpriseAM, 2 Dec).

**Key figures**
- Egytrans MTO deadline: 21 Dec 2026.
- Tanker fleet: about 3,330–3,500 now; target about 7,000; EGP 25–30 bn.

**Date:** 30 Nov – 6 Dec 2026.

**Sources**
- EnterpriseAM Egypt, "AGL clears its last hurdle for Egytrans Nosco", 6 Dec 2026. https://enterpriseam.com/egypt/2026/12/06/agl-clears-its-last-hurdle-for-egytrans-nosco/ (raw: `eam_all.txt`) [EAM-AGL]
- Zawya / Daily News Egypt, "Egypt weighs fuel tanker fleet expansion as part of road safety measures", 1 Dec 2026. https://www.zawya.com/en/business/egypt-weighs-fuel-tanker-fleet-expansion-as-part-of-road-safety-measures-2652857 (raw: `zw/…-2652857.html`) [DNE-TNK]
- EnterpriseAM Egypt, "IMF board meets 11 December…" (Competition Law section), 2 Dec 2026 (link in item 2). [EAM-IMF2]

**Verbatim quotes**
- "The Egyptian Competition Authority approved AGL's acquisition of a 75-100% stake in the logistics company, one of six transactions it cleared without conditions late last week" [EAM-AGL]
- "Increasing the fleet to around 7,000 vehicles could make it possible to limit their movement to designated morning or evening hours, but would require investments of between EGP 25bn and EGP 30bn, he added." [DNE-TNK]

**Why it matters for Egypt shippers (analysis).** MSC's logistics arm is about to own one of Egypt's oldest listed forwarders and project-cargo specialists. Expect MSC-linked bundling (ocean plus inland) to compete harder for Egyptian shippers in 2027. Restrictions on tanker operating hours or speed would be the first step; hazmat and heavy-truck rules could follow. Plan hazmat road moves around possible time windows.

**Status: PARTIAL.** The AGL deal, the tanker proposal and the Competition Law are VERIFIED. Customs and export-rebate changes are **none found**: the hosts that would carry them were refused.

---

## 13. Hormuz and Gulf, for Egypt–Gulf cargo: IMO confirms 151 incidents; Hormuz transits about 65% below pre-war; LNG carrier hit on 2 December; Saudi Yanbu loadings ease to about 3 mn bbl/d

**What changed since last week.** The IMO count rose from 141 incidents and 25 deaths (to 23 Nov) to **151 incidents and 26 deaths** (register of 3 Dec). There are new attacks on 1–2 December and November export data.

**Summary.**
- **IMO (gCaptain, 3 Dec).** The IMO confirms 151 vessel-related incidents since 28 February, with 26 seafarer deaths. October had 34 and November 24. JMIC counts 17 tankers struck in Hormuz in November and rates the threat in the strait SEVERE.
- **Traffic.** UKMTO recorded 339 transits in the seven days to 25 November, about 65% below pre-war levels.
- **Attacks.** The LNG carrier Glasgow was struck by a projectile on 2 December; all crew are safe. The tanker Leader was targeted by a drone on 1 December. On 1 December Iran's Revolutionary Guards said three tankers hit mines.
- **Exports (EnterpriseAM Infrastructure, 3 Dec).** Gulf oil exports fell 9% in November. Saudi exports fell 14% to 6.26 mn bbl/d, and Red Sea loadings at Yanbu "also eased to some 3 mn bbl / d".

**Key figures**
- IMO: 151 incidents and 26 deaths (to 3 Dec). Hormuz: 339 transits a week, about 65% below pre-war.
- Saudi crude exports, November: 6.26 mn bbl/d (−14%); Yanbu about 3 mn bbl/d.

**Date:** 1–3 Dec 2026.

**Sources**
- gCaptain, "IMO Confirms More Than 150 Ship Incidents as Attacks Surge Around Strait of Hormuz", 3 Dec 2026. https://gcaptain.com/imo-confirms-more-than-150-ship-incidents-as-attacks-surge-around-strait-of-hormuz/ (raw: `gc1.json`) [GC-IMO]
- gCaptain, "LNG Carrier Struck by Projectile in Strait of Hormuz", 2 Dec 2026. https://gcaptain.com/lng-carrier-struck-by-projectile-in-strait-of-hormuz/ (raw: `gc1.json`) [GC-LNG]
- EnterpriseAM Infrastructure, "Gulf oil exports fell 9% in November, with Saudi shipments down 14% and Iraq's up 9%", 3 Dec 2026. https://enterpriseam.com/infrastructure/2026/12/03/gulf-oil-exports-fell-9-in-november-with-saudi-shipments-down-14-and-iraqs-up-9/ (raw: `eam_infra.txt`) [EAM-OIL]
- Zawya (Reuters), Mideast Stocks, 1 Dec 2026 (link in item 6). [R-MS1]

**Verbatim quotes**
- "The IMO's latest incident register, updated December 3, also puts the confirmed seafarer death toll at 26, with additional crew members still listed as missing." [GC-IMO]
- "UKMTO recorded 339 inbound and outbound transits during the seven days through November 25, up from 263 the previous week but still approximately 65% below pre-war levels." [GC-IMO]

**Why it matters for Egypt shippers (analysis).** Egypt-to-Gulf sea cargo through Hormuz stays high-risk. Red Sea gateways with Saudi trucking (Issue 003, item 6) and Gulf of Oman ports remain the practical alternatives. Lower Yanbu loadings also mean less Saudi crude heading north to SUMED and Suez.

**Status: VERIFIED.** Iranian claims of mine strikes are as reported by Reuters and are unconfirmed.

---

## Also noted (verified, shorter)

- **Wheat:** on 2 Dec the Cabinet set 2026/27 local wheat procurement prices at EGP 2,750, 2,800 and 2,850 per ardeb by purity, EGP 200 above October's prices. USDA FAS forecasts 2026/27 imports down about 23% to 12 mn t; imports in the first four months were 2.37 mn t, against 5.26 mn t a year earlier (S&P Global). This points to lower bulk wheat import flows this season. Source: Zawya / DNE, 3 Dec, https://www.zawya.com/en/business/egypts-cabinet-lifts-local-wheat-price-to-egp-2850-an-ardeb-for-next-harvest-2725914 (raw: `zw/…-2725914.html`).
- **Halima (Sidra Line), update to Issue 003:** the toll is now **two crew dead and one missing**; last week's report said one dead and three missing. Source: gCaptain (Reuters), 5 Dec, https://gcaptain.com/shipwreck-off-cuba-coast-kicks-off-treasure-hunt/ (raw: `gc1.json`).
- **Spot index, Asia–Med:** Drewry's Shanghai–Genoa rose 8% to USD 4,802/40' on 26 Nov, while Shanghai–Rotterdam held at USD 3,485. The Med premium over North Europe is widening. Source: Container News, 1 Dec, https://container-news.com/container-freight-rates-diverge-as-chinese-indexes-rebound-and-transpacific-weakness-persists/ (raw: `cn1.json`). The data point predates the window; only the publication falls inside it.
- **Misr Life Insurance** started trading on the EGX on 3 Dec at an offer price of EGP 12.80 (EGP 9.6 bn IPO). Source: EnterpriseAM, 2–3 Dec (raw: `eam_all.txt`).
- **World Bank (EnterpriseAM, 2 Dec):** reforms could lift growth above 6% a year to 2050, against about 4% with no change; the World Bank counts the Suez Canal and transport among "tradable" sectors. Source: https://enterpriseam.com/egypt/2026/12/02/reforms-could-mean-6-growth-and-2-3-mn-jobs-a-year-through-2050-says-world-bank/ (raw: `eam_all.txt`).
- **Edita** now owns 99.02% of its Moroccan arm after buying out Dislog (20.35%); a third line starts by 1Q 2027. Source: EnterpriseAM, 6 Dec (raw: `eam_all.txt`).
- **CBE cybersecurity framework EG-FinCSF v2.0** sets 388 controls, with a grace period for banks. Source: EnterpriseAM, 6 Dec (raw: `eam_all.txt`).

---

## Upcoming events (verified)

| Date | Event | Source (fetched) |
|---|---|---|
| 7–10 Dec 2026 | Food Africa, Fresh Africa and Interpack MEA, EIEC Cairo | EnterpriseAM calendar, 6 Dec |
| "Next week" (from 2 Dec) | 30-company Egyptian garment trade mission to Kenya, with containers shipped to Nairobi | DNE via Zawya, 2 Dec |
| "Next week" (from 3 Dec) | Egyptian side of the Egyptian–Iraqi Business Council to be announced | Arab Finance via Zawya, 3 Dec |
| 10 Dec 2026 | Damietta and Abu Qir become EU ETS neighbouring transshipment ports | EnterpriseAM, 1 Dec |
| 11 Dec 2026 | IMF Executive Board: eighth (final) EFF and third RSF reviews (about USD 2.3 bn) | EnterpriseAM 1–2 Dec; Arab Finance 3 Dec |
| 12 Dec 2026 | Cairo University conference to announce the National Economic Transformation Programme (2027–2030) | Presidency via Zawya, 6 Dec |
| Mid-Dec 2026 | ESL IRC2 / Wan Hai IRX (Mundra–Nhava Sheva–Jeddah–Aqaba) starts | Container News, 5 Dec |
| 15 Dec 2026 | IMF EFF expires | EnterpriseAM calendar, 6 Dec |
| 17 Dec 2026 | CBE MPC (eighth meeting of 2026) | EnterpriseAM calendar, 6 Dec |
| 17–20 Dec 2026 | Handling Expo, MacTech, Airtech, EIEC Cairo | EnterpriseAM calendar, 6 Dec |
| 21 Dec 2026 | Deadline for AGL's mandatory tender offer for Egytrans Nosco | EnterpriseAM, 6 Dec |
| 31 Dec 2026 | End of AlexFert's revised gas price period; EU's first non-OECD waste-recipient list due by end-2026 | Issue 003; EnterpriseAM, 1 Dec |
| Dec 2026 to Mar 2027 | Northeast monsoon piracy season, Gulf of Aden (JMIC) | gCaptain, 30 Nov |
| Q1 2027 | Hapag-Lloyd full return to Suez | Reuters via Zawya, 1 Dec |
| Early 2027 | Premier Alliance FP2/FE3 phased Suez return | Container News, 5 Dec |
| 1 Jan 2027 | Private-sector minimum wage EGP 8.5k; EU baby-food contaminant limits | EnterpriseAM calendar, 6 Dec |
| 23 Jan 2027 | Baghdad International Fair opens (Egypt to take part) | Arab Finance via Zawya, 3 Dec |
| 29 Jan 2027 | EU MRLs for benomyl, carbendazim and thiophanate-methyl lowered | EnterpriseAM calendar, 6 Dec |
| 1 Mar 2027 | Competition Law 163/2026 takes effect | EnterpriseAM, 2 Dec |
| Apr 2027 | Tenth of Ramadan dry port and logistics hub to begin operations | EnterpriseAM calendar, 6 Dec |
| 21 May 2027 | EU stops waste exports to non-OECD countries unless listed (scrap) | EnterpriseAM, 1 Dec |
| 1 Jan 2028 | CBAM extended to 417 downstream steel and aluminium products | EnterpriseAM, 3 Dec |

---

## Not verified / dropped

**Not verified (do not publish as fact):**
- **Official CBE or bank USD/EGP rate for 30 Nov – 6 Dec.** cbe.org.eg is behind a WAF and every bank site was refused. The only readings are EnterpriseAM's undated "about EGP 54.46/USD" and an aggregator mid-rate of 53.9218 (6 Dec 00:02 UTC). Neither is a bank rate.
- **IMF's own Board calendar entry** for 11 Dec (imf.org refused). The date rests on EnterpriseAM and Arab Finance.
- **EU ETS implementing act** listing Damietta and Abu Qir (number, annex, date of adoption). eur-lex and the Commission were refused. Also unresolved: the year East Port Said was listed (2023 per EnterpriseAM; Implementing Regulation 2025/1127 per last week's search snippet).
- **Damage at Jeddah port** from the Houthi-claimed attack of 29 Nov (Saudi Arabia has not confirmed it). No carrier suspension of Jeddah calls was found.
- **Sokhna–Aden service by All In Shipping:** "reportedly" only.
- **November CPI.** Not released in the window; CAPMAS was refused, and no fetched page gives a release date.
- **Customs, ACI, Nafeza and GOEIC decrees, and export-rebate payouts or rules, dated 30 Nov – 6 Dec:** none found. The hosts that would carry them were refused.
- **SCA rebate circulars:** none new found.
- **Maersk export booking fee effective date** (the opening of the article was not legible on the fetched page).
- **Iraq's 10 mn bbl crude supply to Egypt** (Issue 003): no update found.
- **EU decision on Egypt's scrap request:** not adopted. The list is due by end-2026.

**Dropped (verified but not material for freight, or outside scope):**
- EGX short-selling launch and FRA broker approvals, TMG hotels and Tahrir plot, MNT-Halan charitable fund, Companies Law regs (covered in Issue 003), iScore guide, Fitch on Gulf banks, Noventiq/ITIDA, Sovereign Fund CEO appointment, Horizon Egypt financing, Red Sea tourism features (Destination Red Sea), the Lloyd's List Top 100 ranking itself (only its traffic data is used in item 1), the Opec+ quota deferral, Express Group's Egypt S&P desk, the Egypt–Italy and Egypt–Germany debt swaps, airline royalty-fee exemptions, and the Cairo airport 2041 passenger target.
