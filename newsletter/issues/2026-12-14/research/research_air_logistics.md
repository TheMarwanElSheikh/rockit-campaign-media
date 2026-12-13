# Research desk: Air cargo and logistics sector, 7 – 13 December 2026

Compiled Sunday 13 December 2026 for The Rockit Manifest, Issue 005 ("Voyage 005", publishes Monday 14 December). Every figure below was read on a page fetched with plain `curl -sL --max-time 30` and extracted with `python3 -I`. Raw pages (HTML plus extracted .txt) are in `/tmp/claude-0/-home-user-rockit-campaign-media/e409c415-98de-5b00-884f-7e656e00fd5a/scratchpad/research_air_005/raw/`; the file name for each source is given in brackets. Web search was used only to find pages; no figure below comes from a search snippet. Arithmetic of my own is marked "derived".

Baseline: Issue 004 (`issues/2026-12-07/research/research_air_logistics.md`). Items from that file are not repeated unless they changed. Status changes since last week:
- **WorldACD week 48 (23–29 November)** was NOT verified last week. It is now VERIFIED from STAT Times (7 December), together with WorldACD's preliminary full-month November figures (item 1).
- **WorldACD week 49 (30 November – 6 December)**: NOT verified. No article on an allowed host by 13 December (see "Not verified / dropped").
- **TAC Index / BAI**: no new TAC commentary since 2 December (TAC feed and market-commentary page checked). Last week's four-week reading to 30 November stands; nothing new to report.
- **Jet fuel**: IATA's monitor page has changed. It now reads $144.61/bbl, up 1.6% week on week (last week: $142.29, −8.1%), so the run of weekly falls reported last week appears to have stopped (item 5).
- **IATA**: the December 2026 outlook and Global Media Day (8 December) are now published: 2027 demand +3.1% CTK, rates −3% (item 2). Last week this was listed as "expected".
- **US CBP foreign Importer of Record rule** (last week's item 5): new detail (brokers' compliance deadline 6 May 2027; CBP collection figures; Dimerco and WorldACD warnings) in item 9.
- **Section 301 tariffs** (last week's item 4): new Aevean exposure figures (97% of China volumes) in item 9.
- **Mumbai disruption** (last week's item 6): follow-up in item 10 (delays still flagged on 7 December).
- **AI cargo** (last week's item 8): new October record from Aevean and IATA's 37.3% value-share figure (item 8).
- **Egypt / EgyptAir Cargo Cairo–Cardiff** (Issue 003, item 3): new detail (item 12).
- **Freightos AGM (16 December)** and **WiseTech** (last week's item 12): no change, except a WiseTech "Value Packs" detail noted in item 13.

Host access this week: aircargoweek.com, ajot.com and payloadasia.com were refused by the proxy (connect_rejected, HTTP 403). stattimes.com RSS feed returned 403 (last week it loaded), but its section pages and articles load. aircargonews.net, theloadstar.com (articles and RSS; several articles carry a paywall box but the text loaded), tacindex.com, xeneta.com, iata.org and freightwaves.com loaded normally. worldacd.com and aeroroutes.com were not retried (refused in previous weeks).

---

## 1. WorldACD November: tonnage only +2% y/y (weakest since March) but rates +31% to $3.49/kg; spot $4.06/kg (+42%); Asia Pacific–US spot crosses $8/kg in week 48

**Summary:** WorldACD's preliminary full-month figures show worldwide air cargo tonnage rose just 2% year on year in November, against a 5% average for the first 11 months, the weakest growth since March when the US–Iran conflict began. Tonnage fell 3% from October. Rates went the other way: the full-market average (spot plus contract) rose 8% month on month to $3.49/kg (+31% y/y), and the spot average rose 11% to $4.06/kg (+42% y/y). North America and Middle East & South Asia (MESA) had the steepest month-on-month volume falls (−6% each), partly due to Thanksgiving and Diwali. China–Europe tonnage fell 18% y/y (Hong Kong −31%, mainland −11%), unchanged from October, so the EU's €2 handling fee from 1 November "had little immediate impact"; China–US rose 13%. Capacity from Europe fell about 5% m/m with winter schedules, and transatlantic capacity about 15%. Capacity to and from Arabian Gulf markets "remained significantly below" last year and pre-conflict levels. In week 48 (23–29 November), the full-market average rose 1% w/w to $3.55/kg (+31% y/y) and spot rose 2% to $4.22/kg (+40% y/y). Africa-origin spot rates fell 18% w/w to $2.79/kg (still +31% y/y); MESA-origin spot fell 4% w/w but is +60% y/y. Asia Pacific–US spot reached $8.04/kg (+34% y/y), the first time above $8 this year, even though tonnage on that lane fell 3% w/w. WorldACD sees "no significant seasonal surge" but strong tech demand on Asia Pacific–US "through until Lunar New Year in early February".

**What changed vs Issue 004:** Week 48 was not verified last week; it is now. The November monthly figures are new and match Xeneta's November picture (Issue 004, item 1: demand +3%, spot $3.50/kg): two data sets now agree that volumes slowed while rates rose.

**Key figures:**
- November: tonnage +2% y/y (11-month average +5%), −3% m/m; full-market rate $3.49/kg (+8% m/m, +31% y/y; October +29% y/y); spot $4.06/kg (+11% m/m, +42% y/y; October +37% y/y)
- MESA and North America tonnage −6% m/m each
- China–Europe −18% y/y (Hong Kong −31%, mainland −11%); China–US +13% y/y (mainland +16%, Hong Kong +5%); both about +5% m/m
- Capacity: global broadly stable; ex-Europe about −5% m/m; transatlantic about −15%; Gulf markets "significantly below" year-earlier and pre-conflict levels (no figure)
- Week 48: full-market $3.55/kg (+1% w/w, +31% y/y); spot $4.22/kg (+2% w/w, +40% y/y); Africa spot $2.79/kg (−18% w/w, +31% y/y); spot y/y by origin: MESA +60%, Europe +58%, Asia Pacific +29%
- Asia Pacific–US week 48: tonnage −3% w/w (Japan −10%; Singapore, Vietnam, South Korea −6%); spot $8.04/kg (+3% w/w, +34% y/y); Singapore-origin tonnage down six weeks in a row
- Asia Pacific–US tonnage +15% or more y/y for several months; South Korea and Taiwan average more than +20%

**Date:** November 2026 and week 48 data; STAT Times and Air Cargo News 7 December; The Loadstar 7 December 2026

**Sources:**
- STAT Times, "WorldACD reports November air freight rate surge", https://www.stattimes.com/air-cargo/worldacd-reports-november-air-freight-rate-surge-12873062 (7 December 2026) [st_wacd_nov]
- Air Cargo News, "Air cargo rates and volumes diverge in November", https://www.aircargonews.net/data/2026/12/air-cargo-rates-and-volumes-diverge-in-november/ (7 December 2026) [acn_diverge]
- The Loadstar, "Hi-tech still soaking up airfreight capacity ahead of supply-demand imbalance", https://theloadstar.com/hi-tech-still-soaking-up-airfreight-capacity-ahead-of-supply-demand-imbalance/ (7 December 2026) [ls_hitech]

**Quotes:**
- "Although there have been consistent rate rises in recent weeks from Asia Pacific origins, thanks to healthy demand especially from the tech sector, the data is consistent with reports from freight forwarders that there is no significant seasonal surge or peak in traffic volumes currently," (WorldACD, via Air Cargo News)
- "Capacity to and from Arabian Gulf markets also remained significantly below year-earlier levels and those recorded before the US-Iran conflict began at the end of February." (STAT Times, reporting WorldACD)
- "There are also concerns among freight forwarder representatives about readiness for new US import security rules scheduled to be implemented in January." (WorldACD, via Air Cargo News)

**Why it matters for Egypt shippers:** Rates out of MESA (which includes Egypt's Gulf and Indian-subcontinent feeder lanes) are still 60% above last year, and Gulf capacity has not come back. Egyptian importers should expect high December quotes on Asia/India-origin cargo. Africa-origin spot rates dropped 18% in one week, a possible opening for Egyptian exporters to negotiate on outbound Europe lanes, though they remain 31% above last year.

**Status:** VERIFIED (two independent publishers reporting WorldACD; The Loadstar consistent). November figures are WorldACD's "preliminary" full-month data. WorldACD's own release was not fetched (host refused in earlier weeks).

---

## 2. IATA December outlook and Media Day: 2027 demand +3.1% CTK, rates −3%, revenue flat at $192bn; Middle East carriers' CTKs −4.5% Jan–Oct; air's share of trade value 37.3%

**Summary:** IATA's December 2026 outlook expects air cargo demand to grow 3.1% in 2027 to 307bn CTK, slowing from an estimated 5.3% in 2026 (297.7bn CTK). Tonnage is forecast at 75.7m tonnes (+2.7%) after 73.7m (+4.8%) this year. Capacity is expected to grow slightly faster than demand, so the load factor eases to 46.2% from 46.7%, and nominal freight rates fall 3%; cargo revenue is flat at $192bn. IATA's reasons: slower (not falling) AI-related trade, and cargo shifting back to ocean as shipping recovers; the WTO's 4.1% trade forecast "assumes that disruptions in the Middle East ease". IATA says restored Middle East connectivity will reshape 2027: rebuilt networks free constrained flows, and returning belly capacity reduces freighters' advantage, so airlines "could carry more cargo while earning less per kilogram". Freighters supplied 59% of the market (57% last year); freighter CTKs +7.5% vs belly +2.8%. At Global Media Day (8 December) IATA said Middle Eastern airlines' CTKs fell 54.4% y/y in March, returned to growth by June, and were −4.5% for January–October, while cargo outside the Middle East grew 6.4%. October global demand was +4.6% y/y with capacity +0.3%. Because ocean yields rose more sharply than air yields, air "actually became more price competitive" against sea in 2026. In IATA's 42-country sample, air carried 37.3% of trade value in January–September 2026 (29.5% in 2025; 23–26% for most of the previous decade), and 82.6% of AI-related goods by value. IATA's Brendan Sullivan said "I don't believe that we're in an immediate capacity constraint environment", but warned that delayed passenger-aircraft retirements limit conversion feedstock. Special cargo tonnage grew 3.8% in January–August vs 0.2% for general cargo (pharma, perishables, live animals).

**What changed vs Issue 004:** New. Last week IATA's outlook was only "expected" at the 8 December Media Day. IATA's −3% rate forecast is milder than Xeneta's −5% to −10% (Issue 004, item 1).

**Key figures:**
- 2027 (IATA forecast): CTK +3.1% to 307bn (2026e +5.3% to 297.7bn); tonnes +2.7% to 75.7m (2026e +4.8% to 73.7m); load factor 46.2% (2026: 46.7%); nominal rates −3%; revenue flat at $192bn; Asia Pacific and Latin America +4% each
- Freighters 59% of market (2025: 57%); freighter CTK +7.5% vs belly +2.8% (year-to-date)
- Middle East airlines: CTK −54.4% y/y in March; positive again by June; −4.5% Jan–Oct (RPK −17.6%); rest of world cargo +6.4%
- October 2026: demand +4.6% y/y, capacity +0.3% (STAT Times also cites load factor 49.2%, +2 pts)
- Air share of trade value (42-country sample): 37.3% Jan–Sep 2026; 29.5% 2025; AI-related goods 82.6% by air, 12.1% sea; AI-enabling goods 43% of global merchandise trade growth in H1 2026
- Special cargo tonnage +3.8% vs general cargo +0.2% (Jan–Aug)

**Date:** IATA Global Media Day, Geneva, 8 December 2026; articles 8–10 December

**Sources:**
- Air Cargo News, "IATA: Air cargo volume and rate growth to ease next year", https://www.aircargonews.net/data/2026/12/iata-air-cargo-volume-and-rate-growth-to-ease-next-year/ (8 December 2026) [acn_iata27]
- STAT Times, "Air cargo gains price competitiveness despite rising yields", https://www.stattimes.com/air-cargo/air-cargo-gains-price-competitiveness-despite-rising-yields-12896737 (10 December 2026) [st_iata_comp]
- STAT Times, "AI boom pushes air cargo's share of global trade value to 37%", https://www.stattimes.com/air-cargo/ai-boom-pushes-air-cargos-share-of-global-trade-value-to-37-12896628 (10 December 2026) [st_ai37]
- Air Cargo News, "Air cargo market needs to adapt as special cargo tonnages grow", https://www.aircargonews.net/airlines/2026/12/specialised-air-cargo-is-increasing-and-industry-needs-to-adapt/ (9 December 2026) [acn_special]
- STAT Times, "No crystal ball: air cargo's 2026 and the road to 2027", https://www.stattimes.com/air-cargo/no-crystal-ball-air-cargos-2026-and-the-road-to-2027-12888101 (10 December 2026) [st_crystal] (October load factor; 635 large widebody freighters, more than 100 over 30 years old, per Atlas Air)
- IATA, "Global Outlook for Air Transport, December 2026", https://www.iata.org/en/publications/economics/reports/global-outlook-for-air-transport-december-2026/ (page fetched; figures are in a report not extracted) [iata_outlook]

**Quotes:**
- "The restoration of Middle Eastern connectivity should reshape cargo markets in two ways in 2027" (IATA, via Air Cargo News)
- "Airlines could carry more cargo while earning less per kilogram as available lift becomes less constrained." (IATA)
- "When we look at maritime transport here, the yields rose even more sharply such that, after all, air cargo actually became more price competitive compared to maritime transport," (Julia Seiermann, IATA)
- "I don't believe that we're in an immediate capacity constraint environment," (Brendan Sullivan, IATA)

**Why it matters for Egypt shippers:** IATA's central case for 2027 is more cargo at lower yields once Gulf belly capacity returns. For Egyptian importers whose Asia cargo routes via Gulf hubs, that is the main source of relief, but it is conditional on the Middle East easing. Egypt's perishables exporters sit in IATA's growing "special cargo" segment, which carriers are prioritising.

**Status:** VERIFIED (IATA statements reported by two publishers; the IATA report page was fetched but its figures are in charts/PDF, so numbers are taken from Air Cargo News and STAT Times). All 2027 figures are forecasts.

---

## 3. 2027 outlook from Flexport / Xeneta / Aevean: rates −5% to −10% but "budget for flat"; Asia–Europe air share could fall from 1.3% to 1.1%; 80% of shippers tendering in Q1 2027

**Summary:** On a Flexport webinar (9 December), analysts from Xeneta and Aevean agreed capacity will outgrow demand in 2027, with much of the extra lift from recovering Gulf carriers, and air rates could fall 5–10%. Xeneta's Niall van de Wouw nonetheless advised shippers to budget for flat rates because shocks ("grey swans") are now frequent, and criticised fuel-surcharge mechanisms as weakly linked to what forwarders pay airlines, favouring floating, index-based all-in pricing. Global demand is seen growing 2–5%, with data-centre equipment potentially 9–10% of global air volumes in 2027 (about 4% in 2025). On Asia–Europe, rates rose 30% between September and November as freighters left for the transpacific (China–Europe capacity −26% vs volumes −18%; Flexport), but the bigger 2027 threat is demand: Xeneta says the share of Asia–Europe trade moving by air could fall from 1.3% to 1.1% (about 15% less airfreight) as cargo returns to ocean, though poor ocean reliability makes that unlikely in Q1. Flexport advised delaying tenders, possibly to Q2. At a recent shipper roundtable none planned to tender in 2026; about 80% favour Q1 2027 and the rest early Q2. Aevean's Maarten Wormer warned of a "geographical mismatch": demand growth is on the transpacific, but most new 2027 capacity comes from Middle Eastern operators. A Transport Intelligence (Ti) survey found 44.8% of shippers rank reliability as their top metric vs 25.9% cost.

**What changed vs Issue 004:** Extends last week's item 1 (Xeneta November and 2027 outlook). New: the "budget flat" advice, the Asia–Europe modal-share estimate, the 80% Q1 tender figure (last week: "most shippers … Q1/Q2"), Flexport's capacity and rate data, and Wormer's capacity-mismatch warning.

**Key figures:**
- 2027 air rates −5% to −10% (Flexport/Xeneta/Aevean); demand +2–5%
- Data-centre equipment 9–10% of global air volumes in 2027 vs about 4% in 2025; holding October volumes through 2027 = +500,000 t AI cargo
- Asia–Europe air rates +30% September–November; SE Asia–Europe +10–12%; China–Europe capacity −26%; volumes −18%; low-value exports to Europe −55% (Flexport)
- Asia–Europe air share of trade 1.3% → possibly 1.1%, about −15% air volumes (Xeneta; derived check: 0.2/1.3 = −15.4%)
- Shipper roundtable: about 80% tender in Q1 2027, rest early Q2; none in 2026
- Standby cargo could be offered $1–1.50/kg below AI customers' rates (Flexport)
- Ti survey: reliability 44.8% vs cost 25.9% as top metric
- Data-centre goods 1.8m–1.9m t in 2026 (+50–60%), 35–36% of air trade growth (Aevean)
- Ocean on-time arrivals 46.6% in October (Flexport) vs 24% (Xeneta, Loadstar sponsored piece): measures differ; not compared

**Date:** 7–11 December 2026 (webinar 9 December)

**Sources:**
- The Loadstar, "Prepare for air cargo volatility, as black swans become grey swans", https://theloadstar.com/prepare-for-air-cargo-volatility-as-black-swans-become-grey-swans/ (10 December 2026) [ls_grey]
- The Loadstar, "Demand the greatest threat to airlines serving Asia-Europe in 2027", https://theloadstar.com/demand-the-greatest-threat-to-airlines-serving-asia-europe-in-2027/ (11 December 2026) [ls_asiaeu]
- The Loadstar [ls_hitech] (7 December 2026)

**Quotes:**
- "Seven weeks into 2025, all budgets were out the window because of the Trump tariffs. Nine weeks into 2026, all budgets were out the window because of the war," (Niall van de Wouw, Xeneta)
- "We used to call them black swan events. We now call them grey swans, because they're more frequent." (van de Wouw)
- "Most of them would like to avoid air freight like the plague," (van de Wouw, on shipper customers)
- "A stable supply chain buys on price. A supply chain in flux buys on capability." (Thomas Cullen, Ti)

**Why it matters for Egypt shippers:** The market consensus is now clear: do not sign 12-month air contracts at December levels; tender in Q1–Q2 2027 and push for index-linked rather than fixed or fuel-surcharge-based pricing. The capacity returning in 2027 is mostly Gulf carriers' Asia–Gulf–Europe lift, which passes Egypt's main import routings.

**Status:** VERIFIED (webinar statements as reported by The Loadstar). All 2027 figures are forecasts; the modal-share estimate is Xeneta's scenario.

---

## 4. E-commerce and de minimis: Frankfurt November cargo −3.4% (first fall since May); China freighter volumes −15.4%; Middle East −19.3%

**Summary:** Frankfurt Airport's air cargo volumes fell 3.4% y/y in November to 180,300 t, the first decline since May, which Fraport attributes mainly to weaker cross-border e-commerce after the EU's €3 per-item duty (July) and €2 handling fee (November). Freighter volumes fell 7.5%, and freighter volumes to and from China 15.4%. Imports fell 7.5% to 86,700 t; exports 0.4% to 89,100 t. October and November combined were +0.5% (peak came in October this year). Middle East volumes fell 19.3% "due to the conflict in the region". Bellyhold volumes rose 3.4% (China +14.1%, India +20.4%, Singapore +76.2%), and Africa grew "just over 10%" on extra belly capacity. Freighter traffic to the US rose 9.4%, and Tashkent traffic grew strongly as airlines used it to avoid the Middle East. IATA (item 2) said the EU change shifts e-commerce from B2C low-value parcels to B2B consolidated movements and local warehousing, and that the slowdown "may prove temporary". WorldACD (item 1) found the €2 fee did not worsen China–Europe declines.

**What changed vs Issue 004:** New airport-level evidence of the EU e-commerce effect at Europe's main cargo hub, adding to Xeneta's −55% e-commerce figure (Issue 004, item 1).

**Key figures:**
- Frankfurt November: 180,300 t (−3.4% y/y); imports 86,700 t (−7.5%); exports 89,100 t (−0.4%); Oct+Nov combined +0.5%
- Freighter volumes −7.5%; China freighter −15.4%; US-bound freighter +9.4%
- Bellyhold +3.4% (China +14.1%; India +20.4%; Singapore +76.2%); Africa about +10%
- Middle East −19.3%
- Third y/y decline of 2026 (after April and May)

**Date:** November 2026 data; published 11 December 2026

**Sources:**
- Air Cargo News, "Frankfurt cargo volumes feel the e-commerce pinch", https://www.aircargonews.net/cargo-airport/2026/12/frankfurt-cargo-volumes-feel-the-e-commerce-pinch/ (11 December 2026) [acn_fra]
- STAT Times headline "Frankfurt cargo dips 3.4% to 180,268 tonnes in November" seen on its air-cargo section page (not opened; consistent with the rounded 180,300 t)

**Quotes:**
- "The main driver of the decline was the weakening momentum in cross-border e-commerce, reflected particularly in the marked fall in freighter aircraft traffic to and from China," (Fraport)
- "This policy-related slowdown may prove temporary as shippers, platforms, and airlines adjust to the new rules," (IATA, via Air Cargo News [acn_iata27])

**Why it matters for Egypt shippers:** Frankfurt is a major gateway for Egypt–Europe cargo. Fewer China e-commerce freighters at European hubs frees some space on Europe–Middle East/Africa belly connections; Africa belly volumes through Frankfurt grew about 10%. Middle East volumes through Frankfurt are still down almost a fifth.

**Status:** VERIFIED (Fraport data reported by Air Cargo News).

---

## 5. Jet fuel and surcharges: IATA monitor now $144.61/bbl (+1.6% w/w); Nippon Cargo cuts Japan-origin fuel surcharge from 16 December

**Summary:** IATA's Jet Fuel Price Monitor, fetched 13 December, reports the global average jet fuel price "last week" rose 1.6% to $144.61/bbl. Last week the same page showed $142.29 (−8.1% w/w). The page is undated, so the exact week is not stated. This suggests the five-week run of falls reported in Issue 004 (about −26% in the month to 27 November) has paused. Earlier falls are feeding through: Nippon Cargo Airlines (NCA) proposed cutting Japan-origin fuel surcharges from 16 December (subject to approval), based on jet fuel averaging $138.39/bbl in the second half of November: to the Americas, Europe, Africa and the Middle East from ¥177 to ¥149/kg. Xeneta's van de Wouw argued this week that the link between fuel costs and rates paid to airlines is too weak to justify fuel surcharges (item 3).

**What changed vs Issue 004:** IATA's headline changed from $142.29 (−8.1%) to $144.61 (+1.6%). First carrier surcharge cut found in the window.

**Key figures:**
- IATA monitor: $144.61/bbl, +1.6% w/w (previous reading $142.29; derived: 142.29 × 1.016 = 144.57, consistent within rounding of the unstated prior week)
- NCA from 16 December: Americas/Europe/Africa/Middle East ¥177 ($1.10) → ¥149 ($0.93)/kg; South-east Asia ¥112 → ¥100; East Asia ¥91 → ¥83 (−15.8% on the long-haul band, derived)
- NCA basis: jet fuel $138.39/bbl average, second half of November

**Date:** IATA page fetched 13 December (undated reading); NCA announcement 7 December 2026

**Sources:**
- IATA, "Jet Fuel Price Monitor", https://www.iata.org/en/publications/economics/fuel-monitor/ (fetched 13 December 2026) [iata_fuel]
- The Loadstar [ls_hitech] (7 December 2026)
- The Loadstar [ls_grey] (10 December 2026)

**Quotes:**
- "The global average jet fuel price last week rose 1.6% compared to the week before to $144.61/bbl." (IATA)
- "The proposed revision is based on jet fuel averaging $138.39 per barrel in the second half of November." (The Loadstar, on NCA)

**Why it matters for Egypt shippers:** Carriers are starting to cut fuel surcharges on late-November fuel prices; Egyptian shippers should ask their carriers and GSAs for the equivalent cut on Cairo-origin and -destination lanes from mid-December. The latest weekly uptick means further cuts are not guaranteed.

**Status:** VERIFIED (IATA page; NCA via The Loadstar). PARTIAL on timing: the IATA reading is undated.

---

## 6. Middle East airspace and money: IATA counts 73.3m extra km flown; $716m of airline funds blocked, 99.7% in Africa and the Middle East (Egypt not in the top ten)

**Summary:** An IATA study (8 December) found flights on routes directly affected by the Middle East airspace disruption flew 73.3 million more kilometres (152 km per flight on average) between March and October 2026 than their benchmarks, across 482,358 flights, and accumulated 68,605 extra flight hours. The gap was widest in March (461 km and 22 minutes per flight) and had narrowed to 19 km and six minutes by October, but flying time stayed above benchmark in every month. Overflights more than doubled in Saudi Arabia (more than 33,000 in August vs about 15,400 a year earlier) and more than tripled in Syria. Separately, IATA (9 December, Amman) said $716m of airline funds were blocked from repatriation at end-October, 99.7% of it in Africa and the Middle East. The top ten are Algeria ($144m), Lebanon ($139m), Angola ($98m), Eritrea ($71m), the XAF Zone ($69m), Zimbabwe ($55m), Mozambique ($48m), Libya ($27m), Ethiopia ($21m) and Malawi ($20m). Egypt is not on the list. The Loadstar reports the Strait of Hormuz closure is in its 10th month; an Iraqi importer's China–Umm Qasr container cost rose from $6,000 to $13,000 and transit from about 40 to 75 days via Khor Fakkan and Jebel Ali.

**What changed vs Issue 004:** Last week no in-window Gulf airspace reading was found. IATA now quantifies the reroute cost, and the WorldACD/IATA/Fraport data in items 1, 2 and 4 confirm Gulf capacity is still below normal.

**Key figures:**
- 73.3m extra km (152 km/flight) and 68,605 extra hours (8.9 min/flight), March–October 2026; 482,358 / 460,067 flights observed
- March: +461 km, +22 min per flight; October: +19 km, +6 min
- Saudi overflights August: more than 33,000 (about 15,400 a year earlier); Syria more than 17,000 (about 4,700)
- Study covers routes that crossed Iran, Iraq, Kuwait, Bahrain, Qatar or the UAE before the disruption, which began 28 February 2026
- Blocked funds: $716m total at end-October; 99.7% Africa and Middle East; top 3 Algeria $144m, Lebanon $139m, Angola $98m; Libya $27m; Ethiopia $21m
- Hormuz: closed for about 10 months; Iraq importer cost $6,000 → $13,000/container (+117%), transit 40 → 75 days; Umm Qasr ICTSI terminal about 200,000 TEU this year vs 800,000 normal (via DVZ)

**Date:** 8–9 December 2026 (IATA); 8 December (The Loadstar)

**Sources:**
- IATA, "IATA Study Finds 73.3 Million Extra Kilometers Flown During Middle East Airspace Disruption", https://www.iata.org/en/pressroom/2026-releases/12-08-iata-study-finds-73-million-extra-kilometers-flown-during-middle-east-airspace-disruption/ (8 December 2026) [iata_km]
- IATA, "Airline Blocked Funds Remain Concentrated in Africa and Middle East, with Algeria the Largest Concern", https://www.iata.org/en/pressroom/2026-releases/12-09-airline-blocked-funds-remain-concentrated-africa-middle-east-algeria-largest-concern/ (9 December 2026) [iata_funds]
- The Loadstar, "A family business now in danger, thanks to the Hormuz closure", https://theloadstar.com/a-family-business-now-in-danger-thanks-to-the-hormuz-closure/ (8 December 2026) [ls_hormuz]

**Quotes:**
- "The costs to the airlines should not be underestimated. Additional flight time and longer distances burn more fuel and release more emissions." (Nick Careen, IATA)
- "Hundreds of millions of dollars in airline revenues remain blocked across Africa and the Middle East, and that is unacceptable." (Kamil Alawadhi, IATA)
- "Transit times have increased from approximately 40 days to 75 days, an increase of 87.5%." (Iraqi importer, via The Loadstar)

**Why it matters for Egypt shippers:** Rerouting around closed airspace (more Saudi and Egyptian-adjacent overflights) keeps costs high on Asia–Europe and Gulf–Europe flights, which are priced into Cairo transit cargo. Egypt's absence from IATA's blocked-funds top ten supports carriers' willingness to keep capacity on Cairo. For Iraq-bound cargo, Egyptian forwarders with Gulf partners are seeing land-bridge and transhipment demand.

**Status:** VERIFIED (IATA's own releases; The Loadstar interview). The airspace study measures differences from benchmarks, not airspace restrictions alone (IATA's own caveat), and did not quantify fuel or cost.

---

## 7. Africa lanes: Astral launches weekly Nairobi–Muscat freighter; Transnet cyber attack leaves South African cargo "standing still"; AGOA benefits at risk from 1 January

**Summary:** Kenya's Astral Aviation has started a weekly Nairobi–Muscat (Oman) freighter, carrying meat, flowers, fruit and vegetables, with Oman–Nairobi return cargo consolidated for Astral's African network (Kenya Investment Authority, 9 December). The aircraft was not confirmed; Astral flies a 767-300P2F, a 767-200P2F and a 737-400P2F. In South Africa, Transnet declared force majeure on Sunday 6 December after a cyber attack on its Navis terminal operating system. At a stakeholder meeting on 9 December, the Fresh Produce Exporters' Forum said "factories are standing still" and that fruit could be airfreighted if needed, though this is not a long-term solution. Durban vessels could wait up to 20 days at anchor. Exporters Western Cape warned South Africa would lose AGOA benefits from 1 January unless there was diplomatic intervention, after USTR Jamieson Greer wrote to trade minister Parks Tau.

**What changed vs Issue 004:** Follows last week's item 11 (East Africa flows). New route (Nairobi–Muscat), and a new South African port disruption that could push perishables to air.

**Key figures:**
- Astral Nairobi–Muscat: weekly; first flight reported 9 December; aircraft not confirmed
- Transnet: force majeure from 6 December (Navis cyber incident); Durban up to 20 days at anchor, "up to 20 ships outside the port" at DGT
- AGOA: US restrictions to apply from 1 January unless demands are met (as reported)

**Date:** 9–10 December 2026

**Sources:**
- Air Cargo News, "Astral Aviation adds Nairobi-Muscat freighter service", https://www.aircargonews.net/freighter-operator/2026/12/astral-aviation-adds-nairobi-muscat-freighter-service/ (10 December 2026) [acn_astral]
- The Loadstar, "'Factories standing still' after cyber hit at Transnet brings cargo chaos to ports", https://theloadstar.com/factories-standing-still-after-cyber-hit-at-transnet-brings-cargo-chaos-to-ports/ (9 December 2026) [ls_transnet]

**Quotes:**
- "Kenya's Exports to the Middle East (have) received a significant boost following the launch of Astral Aviation's weekly Nairobi–Muscat freighter service, opening a new market for Kenyan products" (Kenya Investment Authority)
- "factories are standing still at the moment" (Antoinette van Heerden, Fresh Produce Exporters' Forum)

**Why it matters for Egypt shippers:** East African carriers are building Africa–Gulf perishables links that compete with Egyptian produce in Gulf markets. A South African port outage during citrus season could briefly tighten Europe-bound perishables air capacity from Africa as some fruit switches to air.

**Status:** VERIFIED (Kenya Investment Authority statement via Air Cargo News; stakeholder statements via The Loadstar). The AGOA deadline is as reported by an exporters' representative; USTR's letter was not fetched.

---

## 8. AI cargo (update): October record 192 kt (+62% y/y); Vietnam–US +313%; US takes over 60%; Dimerco November airfreight revenue +35.2%

**Summary:** Aevean says global AI-related air trade hit a record 192,000 tonnes in October, 62% above October 2025 and 13% above September; growth accelerated from 40% in July. Vietnam–US is now the fastest-growing AI lane, with US imports from Vietnam up 313% y/y, while Taiwan is up 70%. The US receives more than 60% of global AI-related volumes. Aevean puts the run rate at about 2.3m tonnes a year, "more than 2,000 fully loaded freighters every month". Its head of consulting, Maarten Wormer, separately estimated 2026 data-centre goods at 1.8m–1.9m t, worth five times other air trade per kilo, offsetting almost all of the Q3 fall in e-commerce. Dimerco's November results showed airfreight revenue up 35.2% y/y and group revenue up 46.6% to NT$3.84bn ($116.4m), helped by technology customers. Taiwan's Economic Daily News reports server charters leaving less room for general cargo before Christmas.

**What changed vs Issue 004:** Last week's figure (Aevean: about 107,000 t/month data-centre cargo) is a narrower measure than this week's "AI-related air trade" of 192 kt in October; they are different definitions, not a revision. New this week: the October record, the Vietnam lane and Dimerco's results.

**Key figures:**
- AI-related air trade October 2026: 192 kt (+62% y/y; +13% m/m); July growth +40% y/y
- Vietnam–US AI imports +313% y/y; Taiwan +70% y/y; US over 60% of global AI volumes
- Annualised about 2.3m t (Aevean)
- Data-centre goods 2026: 1.8m–1.9m t (+50–60%), 35–36% of air trade growth (Wormer, via The Loadstar)
- Dimerco November: airfreight revenue +35.2% y/y; group revenue +46.6% to NT$3.84bn ($116.4m)

**Date:** 7–10 December 2026

**Sources:**
- Air Cargo News, "Record high for AI-related air cargo volumes", https://www.aircargonews.net/data/2026/12/record-high-for-ai-related-air-cargo-volumes/ (10 December 2026) [acn_ai]
- The Loadstar [ls_hitech] (7 December 2026)
- The Loadstar, "Airport congestion forces air cargo detours – from Brazil to Asia", https://theloadstar.com/airport-congestion-forces-air-cargo-detours-from-brazil-to-asia/ (8 December 2026) [ls_detour] (Dimerco results; Taiwan charters)
- STAT Times [st_ai37] (IATA AI share; item 2)

**Quotes:**
- "Global AI-related air trade hit a new record in October, reaching 192 kt (kilotonnes)." (Maarten Wormer, Aevean)
- "At almost 200k tonnes per month, AI-related air trade now runs at [about] 2.3m tonnes a year, the equivalent of more than 2,000 fully loaded freighters every month." (Wormer)

**Why it matters for Egypt shippers:** AI cargo keeps pulling freighters to Asia–US, which is why Asia–Europe/Middle East space stays tight despite falling e-commerce. Vietnam is now a hot origin; Egyptian importers sourcing electronics or garments from Vietnam should book early.

**Status:** VERIFIED (Aevean via Air Cargo News, quoting a LinkedIn post; Wormer via The Loadstar; Dimerco via The Loadstar). Aevean's two measures (AI-related vs data-centre) are not directly comparable.

---

## 9. US rules (update): CBP importer rule from 5 January, brokers to comply by 6 May; Section 301 could hit 97% of China air volumes; Lunar New Year 6 February brings a December–January rush

**Summary:** CBP is pressing ahead with the rule requiring foreign Importers of Record to be CTPAT-certified or use a CTPAT-certified broker from 5 January 2027, the day comments close; brokers must be in full compliance with verification requirements by 6 May 2027. CBP says it recovered only 3.1% of $1.16bn owed by foreign importers (1 January 2020 – 27 August 2026) vs 15.2% of $4.3bn owed by US importers. AfA called the programme "unworkable"; its president Bob Imbriani said CTPAT certification usually takes six to 18 months. Seko says it will keep taking clients without CTPAT. Dimerco warns brokers will also have to verify clients' IOR eligibility. On tariffs, Aevean now estimates the proposed Section 301 tariffs could expose about 70% of US air imports from the 14 economies to new or higher duties, including 97% of China volumes (electronics no longer exempt) and about 80% of EU–US air trade. Dimerco says the tariffs could apply "as early as February" and that the timeline may prompt shipments to be pulled forward. Lunar New Year starts 6 February, 11 days earlier than in 2026, so the pre-holiday rush falls in December and early January. A Ship4wd survey of 500 US SMEs found 77.4% had been hit by unexpected shipping fees and 22.2% moved some freight from ocean to air before the holidays.

**What changed vs Issue 004:** New 6 May broker deadline, CBP collection figures, AfA "unworkable" and the CTPAT timescale (items 4–5 last week); Aevean's 97% China and 80% EU exposure (last week: 69% overall); Dimerco's February timing; the Lunar New Year date effect.

**Key figures:**
- CBP rule: 5 January 2027 (foreign IORs); 6 May 2027 (broker verification compliance); more than 60,000 foreign importers and 643 of 3,100 brokers unvalidated (as last week)
- CBP collections: 3.1% of $1.16bn (foreign IORs) vs 15.2% of $4.3bn (US IORs)
- CTPAT certification typically 6–18 months (AfA)
- Section 301 exposure (Aevean): about 70% of US air imports from the 14 economies; 97% from China; about 80% of EU–US air trade
- Lunar New Year: 6 February 2027 (11 days earlier than 2026)
- Ship4wd survey (500 SMEs, October): 77.4% hit by unexpected fees; 18% frequently; shipping costs 64.8% vs tariffs 51% as top 2027 concern; 22.2% moved some freight ocean→air

**Date:** 7–9 December 2026

**Sources:**
- The Loadstar, "Industry hits back at US CBP dash to tighten rules for importers", https://theloadstar.com/industry-hits-back-at-us-cbp-dash-to-tighten-rules-for-importers/ (8 December 2026) [ls_cbp]
- Air Cargo News, "Busy start predicted for 2027 due to US trade policy and early Chinese new year", https://www.aircargonews.net/supply-chains/2026/12/busy-start-predicted-for-2027-due-to-us-trade-policy-and-early-chinese-new-year/ (8 December 2026) [acn_2027]
- The Loadstar [ls_hitech] (7 December 2026) (Aevean exposure)
- FreightWaves, "Surprise surcharges hit 77% of small international shippers, Ship4wd finds", https://www.freightwaves.com/news/ship4wd-survey-surprise-shipping-surcharges (9 December 2026) [fw_ship4wd]

**Quotes:**
- "Heightened requirements for foreign IORs will further CBP's mission to protect the American public and ensure the collection of revenue owed to the United States," (CBP, via The Loadstar)
- "We don't see an element of security in there," (industry executive, via The Loadstar)
- "The policy timeline may prompt some businesses to accelerate shipments between year-end and early next year," (Dimerco)

**Why it matters for Egypt shippers:** Egyptian exporters selling to the US on DDP terms have three weeks to confirm a CTPAT-validated US broker; CTPAT certification itself is not achievable by 5 January. An early Lunar New Year means Egyptian importers of Chinese goods should move orders out of China before mid-January and expect tight space and high rates in late December.

**Status:** VERIFIED. CBP's notice was not fetched (figures as reported). Tariffs are proposals; Aevean's exposure figures are estimates.

---

## 10. Airport congestion (update): Guarulhos import curb swamps Viracopos (India–Brazil +98% to $15.83/kg); Bangkok at about 50%; Mumbai delays persist

**Summary:** São Paulo's Guarulhos (GRU) suspended international dry cargo arrivals until 11 December (exports and perishables exempt) after import volumes exceeded forecasts. A Brazilian forwarder told The Loadstar the alternative, Viracopos, was at "crisis point", with trucks waiting more than three days and flights leaving with 10 t on board against 60 t sold. Rates for 100 kg shipments diverted to São Paulo jumped week on week: India up 98% to $15.83/kg, Germany from €2.90 to $8.09/kg, China from $8 to $11.75/kg. In Asia, Dimerco said Bangkok's Suvarnabhumi was back to about 50% of normal capacity (more than two months after flooding); some Thai imports still land in Singapore or Hanoi and are trucked. In India, LIGI Logistics was still flagging processing delays and limited freighter capacity around Mumbai on 7 December and pointing customers to Delhi, Bengaluru, Hyderabad and Chennai. Taiwan's Taoyuan has a squeeze on outbound space; Singapore shipments to Europe and the US face one- to two-day backlogs (Dimerco).

**What changed vs Issue 004:** Updates last week's Mumbai item (6): delays continue a week after Lufthansa's return. Guarulhos, Bangkok's 50% figure and Taoyuan/Singapore backlogs are new.

**Key figures:**
- Guarulhos: international dry-cargo arrivals suspended to 8.59pm Brasília time, 11 December
- Viracopos: trucks waiting more than 3 days; 10 t flown vs 60 t sold (forwarder)
- 100 kg rates to São Paulo: India +98% to $15.83/kg; Germany €2.90 → $8.09/kg; China $8 → $11.75/kg; Miami direct about $2.52/kg (stable)
- Bangkok about 50% of normal capacity (Dimerco); Thai Airways terminal export delays 2–3 days
- Singapore backlogs 1–2 days to Europe and US (Dimerco)

**Date:** 8–9 December 2026

**Sources:**
- The Loadstar [ls_detour] (8 December 2026)
- The Loadstar, "Guarulhos cargo curbs swamp Viracopos as Brazil airfreight rates surge", https://theloadstar.com/guarulhos-cargo-curbs-swamp-viracopos-as-brazil-air-freight-rates-surge/ (9 December 2026) [ls_gru]

**Quotes:**
- "Cargo flights are departing with 10 tonnes onboard against 60 tonnes sold because of handling delays." (Brazilian forwarder, via The Loadstar)
- "Congestion at Bangkok Airport has eased, with operations recovering to approximately 50% of normal capacity," (Dimerco)

**Why it matters for Egypt shippers:** Mumbai is still congested, so Indian-origin cargo for Egypt should keep routing from Delhi, Bengaluru, Hyderabad or Chennai. Brazil and Thailand matter less for Egypt directly, but congestion at several hubs ties up freighters and adds to year-end tightness.

**Status:** VERIFIED as reported (forwarder rate quotes are single-source; Dimerco and LIGI statements via The Loadstar). Whether Guarulhos reopened on schedule after 11 December was not checked.

---

## 11. Freighter capacity: Boeing 777F backlog down to 34; 39 Boeing freighters delivered Jan–Nov; Korean Air leases two 777-300 conversions; IAI also converting in Abu Dhabi

**Summary:** Boeing delivered two 777Fs (FedEx; CES Leasing for China Cargo Airlines) and two 767-300Fs (UPS) in November, bringing January–November freighter deliveries to 39 (24 777Fs, 15 767-300Fs) vs 50 in all of 2025. The 777F unfilled order book fell to 34 (from 36), before FedEx's 1 December order (Issue 004, item 9). Remaining 777F orders include Emirates and Saudia (three each) and Ethiopian, China Airlines, China Southern Cargo and Silk Way West (two each). A new 777F for Qatar Airways Cargo (A7-BTL) test-flew on 5 December. Korean Air will lease two 777-300 converted freighters from AerCap/IAI for delivery September–December 2027, adding to its eight 777-8F and seven A350F orders. AerCap and IAI have delivered 13 777-300 conversions in the first year (customers include Kalitta, Challenge Group and Emirates SkyCargo); IAI converts at Tel Aviv, Abu Dhabi and now Arizona. The 777-300SF carries 110 tons and 47 pallet positions. Atlas Air says there are 635 large widebody freighters worldwide, more than 100 over 30 years old (STAT Times).

**What changed vs Issue 004:** Adds November delivery and backlog data to last week's FedEx order and lease-rate item. New Korean Air lease and conversion-capacity details.

**Key figures:**
- Boeing freighter deliveries Jan–Nov 2026: 39 (24 777F, 15 767-300F); 2025 total 50 (777F 35)
- 777F backlog 34 at 30 November (36 at end-October); plus 5 767-300F
- 777F orders outstanding: FedEx 6; Volga-Dnepr UK 6; unidentified 8; Emirates 3; Saudia 3; Ethiopian, China Airlines, China Southern Cargo, Silk Way West 2 each
- Korean Air: 23 freighters (11 747s, 12 777Fs); +2 777-300SF (Sep–Dec 2027); 8 777-8F and 7 A350F on order
- AerCap/IAI: 13 conversions delivered in first year; 24 committed; 777-300SF 110 tons, 47 pallet positions
- 635 large widebody freighters, more than 100 over 30 years old (Atlas Air, via STAT Times)

**Date:** 9–10 December 2026

**Sources:**
- STAT Times, "Boeing 777F backlog at 34 after two November deliveries", https://www.stattimes.com/air-cargo/boeing-777f-backlog-at-34-after-two-november-deliveries-12888487 (10 December 2026) [st_777]
- FreightWaves, "Korean Air takes smorgasbord approach to freighter fleet", https://www.freightwaves.com/news/korean-air-takes-smorgasbord-approach-to-freighter-fleet (9 December 2026) [fw_korean]
- STAT Times [st_crystal] (10 December 2026)

**Quotes:**
- "Boeing has 34 unfilled orders for the 777 Freighter as of November 30, 2026, down from 36 a month earlier" (STAT Times)
- "As certain aircraft, passenger aircraft, don't age out and become available feedstock for freighter conversions, we run into that additional bottleneck," (Brendan Sullivan, IATA, via STAT Times [st_ai37])

**Why it matters for Egypt shippers:** New freighter supply is slow, and much of what arrives goes to Gulf, Saudi and Ethiopian carriers that serve Egypt's region. That supports the 2027 view (items 2–3) that relief on Egypt's lanes comes mainly through Gulf and Red Sea-region carriers.

**Status:** VERIFIED (Boeing order data as reported by STAT Times; AerCap release as reported by FreightWaves).

---

## 12. Egypt: EgyptAir Cargo becomes first regular customer at Cardiff Airport's cargo facility; first flight carried 52 t of Egyptian produce on an A330-200F

**Summary:** STAT Times (7 December) reports that EgyptAir Cargo's Cairo–Cardiff freighter service makes it the first regular customer at Cardiff Airport's cargo facility, which will handle general and temperature-sensitive cargo. The first scheduled flight in November used an A330-200F and carried 52 tonnes of Egyptian agricultural produce to the UK. EgyptAir Cargo took the fifth and last A330-200P2F under its current EFW agreement in September. The article does not give frequency. My Freighter's Cairo–Liège service (Issue 004, item 7): no update found. EgyptAir Cargo's reported Cairo–Haikou–Dubai (DWC) A330F from 19 December still appears only on aeroroutes.com (not verified).

**What changed vs Issue 004:** New operational detail on the Cardiff route (Issue 003, item 3): facility role, aircraft type and 52 t first-flight load.

**Key figures:**
- Aircraft: A330-200F; first scheduled flight November 2026; 52 t of Egyptian agricultural produce
- EgyptAir Cargo: 5th and final A330-200P2F delivered by EFW in September 2026
- Frequency: not stated in this article

**Date:** 7 December 2026

**Source:** STAT Times, "EgyptAir Cargo launches Cairo–Cardiff freighter service", https://www.stattimes.com/air-cargo/egyptair-cargo-launches-cairocardiff-freighter-service-12873138 (7 December 2026) [st_msr_cwl]

**Quotes:**
- "The service makes EgyptAir Cargo the first regular customer at Cardiff Airport's cargo facility."
- "The flight was operated using an A330-200F freighter, carrying 52 tonnes of Egyptian agricultural produce to the UK."

**Why it matters for Egypt shippers:** A dedicated UK gateway outside congested London hubs, with temperature-controlled handling, during Egypt's citrus and vegetable export peak. Exporters should ask EgyptAir Cargo for the current weekly schedule and perishables rates.

**Status:** VERIFIED (single trade source). PARTIAL on schedule: frequency not given (an earlier September report cited "daily" but was not fetched this week).

---

## 13. Industry rules and digital: IATA defends DAWB; CEIV Dangerous Goods "coming soon"; Cathay links ONE Record to Hong Kong's port system; project44 founder says AI could cut forwarder headcount 50–80%

**Summary:** IATA's Brendan Sullivan said on 9 December that the revised Direct Air Waybill (DAWB) framework (in force since 1 July) "is not about passing liability to forwarders" but about clarifying who the airline deals with, after the AfA and NCBFAA (with Australia's IFCBAA and Canada's CIFFA supporting) argued it could make forwarders liable for misdeclarations and concealed dangerous goods. IATA is adding a CEIV Dangerous Goods certification, "coming soon", that will also target undeclared and misdeclared DG and forwarder–partner relationships. Cathay Cargo is connecting IATA's ONE Record data standard to Hong Kong's Port Community System (pilot from December) and to China Unidata's network (pilots in Beijing, Chengdu, Chongqing; production targeted Q1 2027). On AI: project44 founder Jett McCandless said forwarders using AI well could cut headcount by 50–80% over three years if volumes stay flat (project44's own staff fell from 1,200 to 582). He expects "a very high failure rate" among logistics AI start-ups next year and suggests forwarders could buy them for $5m–10m. WiseTech has offered 16 of its largest CargoWise customers an early move to "Value Packs"; one has converted.

**What changed vs Issue 004:** New. DAWB dispute was background in earlier weeks (Loadstar podcast); IATA's response and CEIV DG are new. WiseTech Value Packs detail adds to last week's item 12.

**Key figures:**
- DAWB revision in force 1 July 2026; challenged by AfA/NCBFAA white paper (November)
- CEIV Lithium Battery communities cited: Incheon, Narita, Budapest
- Cathay ONE Record: HK PCS pilot December 2026; mainland production target Q1 2027
- AI: 50–80% headcount reduction possible over 3 years (McCandless); 101 AI-agent logistics vendors counted on 9 December (AI Agents Supply Chain market map); at least 44 independent AI-for-freight start-ups (The Loadstar)
- WiseTech: 16 largest CargoWise commitment customers offered Value Packs; 1 converted

**Date:** 7–11 December 2026

**Sources:**
- Air Cargo News, "IATA defends DAWB changes following forwarder criticism", https://www.aircargonews.net/freight-forwarder/2026/12/iata-defends-dawb-changes-following-forwarder-criticism/ (10 December 2026) [acn_dawb]
- Air Cargo News, "IATA to add CEIV Dangerous Goods programme", https://www.aircargonews.net/airlines/2026/12/iata-to-add-ceiv-dangerous-goods-programme/ (9 December 2026) [acn_ceiv]
- Air Cargo News, "Cathay Cargo continues roll out of ONE Record standard", https://www.aircargonews.net/technology/2026/12/cathay-cargo-continues-roll-out-of-one-record-standard/ (11 December 2026) [acn_cathay1r]
- The Loadstar, "AI could slash forwarder headcount 50% to 80%, says project44 founder", https://theloadstar.com/ai-could-slash-forwarder-headcount-50-to-80-says-project44-founder/ (7 December 2026) [ls_p44]
- The Loadstar, "Funding squeeze could see forwarders and carriers snap up AI start-ups", https://theloadstar.com/funding-squeeze-could-see-forwarders-and-carriers-snap-up-ai-start-ups/ (10 December 2026) [ls_aistart]

**Quotes:**
- "It is not about passing liability to forwarders. It is about making clear who the airline is actually dealing with and where responsibility sits when cargo is handed over." (Brendan Sullivan, IATA)
- "This [certification] will focus not just on dangerous goods; it is also going to focus on identifying undeclared and misdeclared dangerous goods." (Ben Firkins, IATA)
- "There are a few breakout companies, but we're going to start to see a very high failure rate next year," (Jett McCandless, project44)

**Why it matters for Egypt shippers:** Egyptian IATA-agent forwarders should check their bilateral agreements with each airline under the revised DAWB, especially for DG shipments, and watch CEIV DG as a future carrier requirement at hubs. Automation claims are aggressive, but quote and document automation is already reaching small forwarders.

**Status:** VERIFIED (IATA statements via Air Cargo News; Cathay release via Air Cargo News; McCandless interviews via The Loadstar). The headcount figure is one executive's scenario.

---

## 14. Logistics corporate: DHL discloses breach of two employee accounts; Geodis buys Deret's logistics arm (2,400 staff); Global-e/Passport to buy UK's Starlinks

**Summary:** DHL Group said on 11 December that unauthorised parties hacked two employee accounts and downloaded internal information plus a limited amount of business-customer and employee data; operations and services were not affected and the breach is contained. FreightWaves links it to a wave of logistics cyber incidents (Australia Post 5.3m records; CEVA warehouses in August; Transnet, item 7). Geodis (11th largest logistics provider by gross revenue, per Armstrong & Associates) completed the purchase of Deret Group's transport and logistics business in France: 13 truck terminals, 28 distribution centres and 2,400 employees, strengthening luxury, cosmetics and pharma contract logistics. Israel's Global-e agreed to buy UK cross-border e-commerce shipper Starlinks Global and fold it into Passport Global; closing is expected in early January. FreightWaves also lists GLS agreeing to buy 80% of DPD Germany, and CEVA's 2026 acquisitions (Paack, FedEx Supply Chain for $1.4bn, Fagioli). No DSV, Kuehne+Nagel or DB Schenker results or deals in the window were found on an allowed host.

**What changed vs Issue 004:** New. Last week's corporate item (12) covered WiseTech, Freightos, Dachser/HPT and Delmar.

**Key figures:**
- DHL: 2 employee accounts compromised; operations unaffected; disclosed 11 December
- Geodis/Deret: 13 truck terminals; 28 DCs; 2,400 employees; price not disclosed
- Global-e: more than 1,500 customers; Starlinks founded 2022; close expected early January 2027
- CEVA 2026: FedEx Supply Chain $1.4bn; Paack; Fagioli (as listed by FreightWaves)

**Date:** 9–11 December 2026

**Sources:**
- FreightWaves, "DHL discloses system hacked by outside party", https://www.freightwaves.com/news/dhl-discloses-system-hacked-by-outside-party (11 December 2026) [fw_dhlhack]
- FreightWaves, "Geodis acquires Deret Group's core logistics business in France", https://www.freightwaves.com/news/geodis-acquires-deret-groups-core-logistics-business-in-france (9 December 2026) [fw_geodis]
- FreightWaves, "Passport Global to acquire UK e-commerce shipper with parent company help", https://www.freightwaves.com/news/passport-global-to-acquire-uk-e-commerce-shipper-with-parent-company-help (11 December 2026) [fw_passport]

**Quotes:**
- "Unauthorized parties hacked into two employee accounts, gaining access to low-critical data, DHL Group said Friday, adding that operations and services were not affected by the incident." (FreightWaves)
- "It enables us to expand our warehouse network in France and strengthen our position in strategic sectors, particularly luxury goods, cosmetics and pharmaceuticals," (Marie-Christine Lombard, Geodis)

**Why it matters for Egypt shippers:** Two cyber incidents in one week (DHL, Transnet) are a reminder for Egyptian forwarders to check account security, especially email and portal logins that hold customer data. European consolidation in contract logistics and parcels continues; no change for Egypt directly.

**Status:** VERIFIED (DHL statement as reported; Geodis and Global-e announcements as reported by FreightWaves). FreightWaves dates GLS/DPD Germany inconsistently ("this month" in one article, "last month" in another); not used as a dated item.

---

## Not verified / dropped

- **WorldACD week 49 (30 November – 6 December) and week 50:** No article on an allowed host by 13 December (STAT Times air-cargo section and Air Cargo News feed checked). Search results for "week 49" were the 2024 and 2025 reports. ajot.com and aircargoweek.com, which carry WorldACD weekly reports, were refused by the proxy. Not used.
- **TAC Index weekly/December update:** No new TAC commentary since 2 December (feed and market-commentary pages checked). Nothing new; Issue 004's reading stands.
- **Xeneta weekly air update:** Xeneta's news page shows no air release after 4 December (November data, used last week). Xeneta views this week come via The Loadstar (item 3).
- **EgyptAir Cargo Cairo–Haikou–DWC A330F from 19 December:** Only on aeroroutes.com (3 December), not fetched (refused in earlier weeks). Not verified.
- **Gulf carriers' December capacity (Emirates SkyCargo fleet target, flydubai freighters, Oman Air):** Search results were January–October 2026 items or on hosts not fetched; no in-window figure. The verified Gulf signals are in items 1, 2, 4 and 6.
- **EU customs reform / de minimis:** No new EU decision in the window found; the €3 duty (July) and €2 fee (1 November) are background only (items 1, 2, 4).
- **DSV / Kuehne+Nagel / DB Schenker:** No in-window results, deals or statements found on an allowed host (Loadstar results were undated analysis). Not used.
- **STAT Times "Frankfurt cargo dips 3.4% to 180,268 tonnes":** seen as a headline only; item 4 uses Air Cargo News.
- **IATA Global Outlook report figures:** IATA's page loaded but figures are in a document not extracted; IATA numbers in item 2 come from Air Cargo News and STAT Times.
- **IATA SAF (3.2 Mt in 2027) and EU ETS releases (8 December):** Not air-cargo market items; not used.
- **Ocean items** (Drewry WCI Shanghai–Rotterdam +6% to $4,244/FEU, MSC/Maersk mid-December FAK/PSS, Gemini CNY blank sailings, Maersk/ESL India–Jeddah shuttle, global container volumes record in October): for the ocean desk; not covered here.
- **Minor or outside scope, not used:** China Eastern Shanghai–Dallas freighter; FedEx Hong Kong–Philippines frequencies; Gatwick £7bn plan; DP World Mexico avocados; AVIC CM100 cargo drone; FERIER Warsaw terminal; Cayman Brac freighter; people moves (Lufthansa Cargo VP Asia Pacific, IFC8 MD, ATSG de Bruijn, FMS); US trucking/rail items on FreightWaves; FreightWaves warehousing outlook (US market).
- **Hosts refused this week:** aircargoweek.com, ajot.com, payloadasia.com (proxy connect_rejected 403); stattimes.com RSS (403).

---

## Key dates, next 8 weeks (verified only)

- **14 December 2026:** Maersk Asia–Europe peak season surcharges (ocean; The Loadstar [ls_spot]; for ocean desk)
- **16 December 2026:** Nippon Cargo Airlines Japan-origin fuel surcharge cut, subject to approval (item 5); Freightos AGM (Issue 004)
- **17 December 2026:** Lufthansa Cargo Navi Mumbai twice weekly; AfA town hall on the CBP rule (Issue 004)
- **28 December 2026:** FAA Boeing 757 inspection AD takes effect (Issue 003)
- **1 January 2027:** US trade restrictions on South Africa / AGOA benefits at risk unless demands are met (item 7, as reported)
- **Early January 2027:** Global-e/Passport–Starlinks deal expected to close (item 14)
- **5 January 2027:** CBP foreign Importer of Record rule takes effect; comments close (item 9); Section 301 comments due (Issue 004)
- **9–10 January 2027:** China tariff exclusions / US–China truce expire (Issue 004)
- **Late January – February 2027:** Section 301 hearings and possible application "as early as February" (item 9; Issue 004)
- **6 February 2027:** Lunar New Year begins (item 9); pre-holiday rush December–January

Outside the 8-week window: Cathay ONE Record mainland production Q1 2027 (item 13); IATA World Cargo Symposium, Calgary, 9–11 March 2027; CBP broker verification compliance 6 May 2027 (item 9); Freightos Nasdaq deadline 10 May 2027; Korean Air 777-300SF deliveries September–December 2027 (item 11).
