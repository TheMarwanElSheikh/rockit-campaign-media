# Research desk: Air cargo and logistics sector, 30 November – 6 December 2026

Compiled Sunday 6 December 2026 for The Rockit Manifest, Issue 004 ("Voyage 004", publishes Monday 7 December). Every figure below was read on a page fetched with plain `curl -sL --max-time 30` and extracted with `python3 -I`. Raw pages (HTML plus extracted .txt) are in `/tmp/claude-0/-home-user/59036caf-5faf-5066-977d-66ff7505f5d6/scratchpad/research_air_004/raw/`; the file name for each source is given in brackets. Web search was used only to find pages; no figure below comes from a search snippet.

Baseline: Issue 003 (`issues/2026-11-30/research/research_air_logistics.md`). Items from that file are not repeated unless they changed. Status changes since last week:
- **TAC Index / Baltic Air Freight Index** was "dropped" last week (no reading on an allowed host). It is now VERIFIED for the four weeks to 30 November, from TAC's own commentary page (item 2).
- **Jet fuel reporting week** was unknown last week. TAC and Air Cargo News now both state, citing the IATA/Platts monitor, that prices fell for five weeks in a row and were down about 26% in the month to 27 November (item 3). IATA's own monitor page still shows the same $142.29/bbl reading as last week.
- **WorldACD week 48** (23–29 November): NOT verified. It appears only on hosts the proxy refused (see "Not verified / dropped"). Weeks 46–47 stand as reported last week.
- **AI cargo / US export controls** (last week's item 9) developed further: see item 8.
- **Africa / Kenya Airways** (last week's item 14) has a follow-up with new DHL Express data: see item 11.

Host access this week: worldacd.com, newsghana.com.gh, wisevoter.com, cargonewswire.com, aeroroutes.com, aircargoweek.com, payloadasia.com (listed as working last week; connection failed this week) and balticexchange.com were refused or failed through the proxy. stattimes.com search pages return 403, but its articles and RSS feed load. theloadstar.com tag pages return 403; its RSS feed and articles load, but several articles are paywalled after the first paragraphs. aircargonews.net, stattimes.com, xeneta.com, tacindex.com, iata.org, freightwaves.com and enterpriseam.com loaded normally.

---

## 1. Xeneta November: demand growth slows to +3%; spot rate $3.50/kg (+32% y/y); Asia–Europe capacity via the Middle East still −22%

**Summary:** Xeneta says global air cargo demand grew only 3% year on year in November, down from 6% in October and the 5–8% monthly growth seen since June. Capacity was flat year on year for a second month and the load factor was 63% (+1 point, the smallest gain of 2026). The global spot rate still averaged $3.50/kg, 32% above last year and 8% above October. Xeneta's Niall van de Wouw says "we suspect" the market is cooling and "if demand starts to slip, rates will follow". Asia–Europe is "the main drag": China's low-value and e-commerce exports to Europe (excluding Russia) were 55% lower year on year in October, after the EU's €3 per-item duty (July) and €2 handling fee (1 November). Freighter capacity from China and Hong Kong to Europe was 16% lower than last year, while capacity to North America rose 16% (Rotate data). Asia–Europe capacity routed via the Middle East was still 22% lower year on year, with direct capacity broadly flat. Chargeable weight into North America fell about 4% from October. Xeneta repeats its 2027 outlook (demand +2–4%, supply +3–5%, rates −5% to −10%, mostly in H2 "as Gulf capacity returns") and says most shippers at its Munich summit intend to tender in Q1/Q2.

**Key figures (November 2026):**
- Demand +3% y/y (October +6%); capacity flat y/y; dynamic load factor 63% (+1 pt)
- Global spot rate $3.50/kg (+32% y/y; +8% m/m); spot rate y/y growth has widened for three months in a row
- Corridors (spot, m/m): Europe–North America +44% to $3.30/kg; Northeast Asia–North America +11% to $6.88/kg; Southeast Asia–North America +8% to $6.87/kg; Northeast Asia–Europe +14% to $5.61/kg; Southeast Asia–Europe +1% to $4.43/kg; North America–Europe +6% to $1.24/kg; North America–Northeast Asia −5% to $1.57/kg (only fall)
- China–US spot $6.61/kg (+36% y/y) vs China–Europe $5.11/kg (+8% y/y)
- China/HK–Europe freighter capacity −16% y/y; China/HK–North America +16% y/y (Rotate); Asia–Europe capacity via the Middle East −22% y/y
- China low-value/e-commerce exports to Europe (ex-Russia) −55% y/y in October; to the US +48% y/y but still about 30% below pre-de minimis change
- Global volumes on course to finish 2026 about 14% above 2019
- Context cited by Xeneta: US Cyber Week online sales +9.9% (Adobe); EU inflation 3.7%

**Date:** November 2026 data; published 4 December 2026

**Sources:**
- Xeneta, "Is Lower Global Airfreight Growth in November the First Sign of a Weakening Market?", https://www.xeneta.com/news/is-lower-global-airfreight-growth-in-november-the-first-sign-of-a-weakening-market (4 December 2026) [xen_nov]
- Air Cargo News, "Xeneta: Weaker air cargo growth in November a sign of a slowing market?", https://www.aircargonews.net/supply-chains/2026/12/xeneta-weaker-air-cargo-growth-in-november-a-sign-of-a-slowing-market/ (4 December 2026) [acn_xen]

**Quotes:**
- "Are we now seeing signals of a weakening market? Is the market cooling down? We suspect this is the case – and if demand starts to slip, rates will follow. Shippers are not talking about peak season anymore. They're trying to determine what's coming next," (Niall van de Wouw, Xeneta)
- "Asia–Europe capacity routed via the Middle East was still -22% lower year-on-year, with direct capacity broadly flat." (Xeneta)
- "We need to untangle ecommerce and airfreight now. … The big e-commerce platforms are setting up new distribution models in Europe which are more local, more bulk, and, therefore, creating more opportunities to ship by ocean," (van de Wouw)
- "At our Xeneta Summit 2026 in Munich in November, most shippers indicated their intention to go to market in Q1/Q2 when they expect rates to be more favourable to them." (van de Wouw)

**Why it matters for Egypt shippers:** Gulf-routed Asia–Europe capacity is still a fifth below last year, so Egyptian importers of Asian goods that transit Gulf hubs remain short of space. The cooling demand signal supports last week's advice: do not lock 2027 air contracts at November peak rates; Xeneta expects most large shippers to tender in Q1/Q2.

**Status:** VERIFIED (Xeneta's own release, plus Air Cargo News). The 2027 outlook is unchanged from last week's item 7 and is a forecast. The Adobe Cyber Week figure is as cited by Xeneta; Adobe's own page was not fetched.

---

## 2. TAC Index November: global BAI +8.9% in four weeks to 30 Nov (+26.2% y/y), above every peak since 2024; Hong Kong–North America $8.29/kg

**Summary:** TAC Index (which calculates the Baltic Air Freight Index) says the global BAI00 rose 8.9% over the four weeks to 30 November and is 26.2% above last year. That leaves it above the peaks of the 2024 and 2025 peak seasons and above the March–April 2026 spike that followed the outbreak of the US–Iran conflict. TAC notes this contrasts with "chatter in the market" about a weak peak. Spot rates led out of Asia: BAI Spot Hong Kong–Europe rose from HK$40.84/kg on 30 October to HK$49.49 on 30 November, and Hong Kong–US East Coast from HK$63.02 to HK$68.30. Frankfurt outbound (BAI20) rose 6.9% in the month and is 47.1% above last year. Rates from India "remained a lot higher … up around +100% YoY on some lanes". Bangkok rates fell on some lanes after ground-handling delays. Air Cargo News, using TAC's monthly averages (spot plus contract), says Hong Kong–North America averaged $8.29/kg in November (+34.1% y/y), Hong Kong–Europe $5.86/kg (+17.2%) and Frankfurt–North America $3.28/kg (+51.9%), all highs for the year.

**Key figures:**
- BAI00 global: +8.9% over four weeks to 30 November; +26.2% y/y
- BAI Spot HKG–Europe HK$40.84 → HK$49.49/kg; HKG–US East Coast HK$63.02 → HK$68.30; HKG–US West Coast HK$56.99 → HK$61.69 (30 October → 30 November)
- Hong Kong outbound BAI30 +4.4% m/m, +24.0% y/y; Shanghai BAI80 +4.2% m/m, +11.7% y/y; Frankfurt BAI20 +6.9% m/m, +47.1% y/y; London Heathrow BAI40 +23.6% m/m, +36.4% y/y; Chicago BAI50 +68.4% m/m, +93.9% y/y
- TAC monthly averages (Air Cargo News): HKG–North America $8.29/kg (+34.1% y/y; +$0.65 vs October); HKG–Europe $5.86/kg (+17.2% y/y; +$0.55); Frankfurt–North America $3.28/kg (+51.9% y/y; October $2.67)
- Separately, TAC launched "TAC Terminal", a pricing intelligence platform covering "more than 100 routes" (Air Cargo News, 1 December)

**Date:** Four weeks to 30 November; TAC commentary dated 2 December; Air Cargo News 3 December 2026

**Sources:**
- TAC Index, "Jet fuel prices fall – but air freight rates keep rising to new peak season highs", https://www.tacindex.com/air-freight-rates-costs-latest-december-2026/ (2 December 2026) [tac_dec]
- Air Cargo News, "Airfreight rates on key lanes reach high for the year in November", https://www.aircargonews.net/data/2026/12/airfreight-rates-on-key-lanes-reach-high-for-the-year-in-november/ (3 December 2026) [acn_novhigh]
- Air Cargo News, "TAC Index launches pricing market intelligence platform", https://www.aircargonews.net/technology/2026/12/tac-index-launches-pricing-market-intelligence-platform/ (1 December 2026) [acn_tac]

**Quotes:**
- "The global Baltic Air Freight Index (BAI00) calculated by TAC Data gained a further +8.9% through the four weeks to November 30, leaving it up by +26.2% from the previous year." (TAC)
- "The raw numbers contrast somewhat with chatter in the market that there would not be much of a peak season in 2026." (TAC)
- "From India, rates remained a lot higher after the jump earlier in the year – and up around +100% YoY on some lanes." (TAC)
- "Average prices paid by forwarders from Hong Kong to North America – a combination of spot and contract – stood at $8.29 per kg in November, up 34.1% year on year" (Air Cargo News)

**Why it matters for Egypt shippers:** Two independent indices (TAC and Xeneta) agree that November rates hit 2026 highs even as volume growth slowed. Egyptian importers from Asia should expect December quotes to stay high. Indian-origin rates up to double last year matter for Egypt's pharma, textile-input and engineering imports from India.

**Status:** VERIFIED (TAC's own page; Air Cargo News reproducing TAC data). TAC weekly figures were not available; this is a four-week reading.

---

## 3. Jet fuel: down for five weeks in a row, about −26% in the month to 27 November, but still +58% y/y; charter brokers report fuel as 2026's defining issue

**Summary:** TAC, citing the IATA/Platts Jet Fuel Price Monitor, says average jet fuel prices fell for five weeks in a row, by about 26% over the month to 27 November, but remain 58% above a year earlier. Air Cargo News, citing the same monitor, says prices in the week ending 27 November were down 26% on a month earlier. TAC links the fall to hopes of "a swift end to the Iran conflict" after the US midterm elections and says the drop "seems to have arrived too late to have much impact on peak season". IATA's own monitor page, fetched today, still shows the same headline as last week ($142.29/bbl, −8.1% w/w) with no date. The Air Charter Association and Air Charter Service told Air Cargo News that fuel volatility was the biggest disruption to the charter market in 2026, and that routing via Africa to avoid any widening of the Middle East conflict "would add significant financial cost".

**Key figures:**
- Five consecutive weekly falls; about −26% over the month to 27 November; +58% y/y (TAC, citing IATA/Platts)
- IATA monitor page: $142.29/bbl, −8.1% w/w (unchanged from last week's reading; undated)

**Date:** Month to 27 November 2026; TAC 2 December, Air Cargo News 3–4 December; IATA page fetched 6 December

**Sources:**
- TAC Index [tac_dec] (2 December 2026)
- Air Cargo News [acn_novhigh] (3 December 2026)
- IATA, "Jet Fuel Price Monitor", https://www.iata.org/en/publications/economics/fuel-monitor/ (fetched 6 December 2026) [iata_fuel]
- Air Cargo News, "Rising fuel costs challenge cargo charter brokers in 2026", https://www.aircargonews.net/insights/2026/12/rising-fuel-costs-challenges-cargo-charter-brokers-in-2026/ (4 December 2026) [acn_fuelchr]

**Quotes:**
- "According to the IATA Jet Fuel Price Monitor, based on Platts data, average jet fuel prices dropped for five weeks in a row – falling by some -26% over the month to November 27 – though still remained a long way higher at +58% over 12 months." (TAC)
- "A sustained drop in jet fuel prices should ease cost pressures on rates into the new year. But it seems to have arrived too late to have much impact on peak season" (TAC)
- "The prospect of any further regional expansion of the conflict would make a challenging situation even worse for air cargo, as relying on alternate routes, for example via Africa, would add significant financial cost." (Air Charter Association)

**Why it matters for Egypt shippers:** A 26% monthly fall in jet fuel is a concrete basis for asking carriers and forwarders to cut fuel surcharges from December. Expect the effect in base rates only in the new year.

**Status:** VERIFIED for the five-week / −26% / +58% figures (two publishers citing IATA/Platts). PARTIAL for the IATA page itself: its reading is undated and unchanged since 30 November.

---

## 4. US tariff proposals (Section 301): 14 economies, comments due 5 January; Aevean says 69% of US air imports from them by weight face higher duties; Dimerco expects pre-Christmas and post-New Year air spikes

**Summary:** The US Trade Representative has proposed new Section 301 tariffs on 14 economies, including China and the EU, to replace the duties in place since July, generally at higher levels. Aevean says rates for the top US air-import origins run from 15% for Europe, Japan and Taiwan to about 25% for India and about 35% for Vietnam; China could rise by 7.5 points to about 48% including existing duties, and Chinese phones and computers would lose their current exemption. Aevean estimates about 69% by weight of US air imports from these economies would face higher tariffs. DSV notes that Vietnam's rate would fall to 20%, India's to 17% and Singapore's to 10% if trade deals are concluded, while China's could rise to 40% if consultations fail. Comments are due 5 January; China's tariff exclusions expire 9 January; hearings are expected in late January (FreightWaves: from 25 January); tariffs are expected in late January or early February. Forwarder Dimerco expects air demand to "spike before Christmas and again after the Western New Year". Dimerco also says 2026's AI-driven Taiwan–US peak "is unlikely to repeat" in 2027.

**Key figures:**
- 14 economies (USTR, per Air Cargo News and FreightWaves); Dimerco refers to "16 economies" (see Status)
- Proposed rates (Aevean): Europe, Japan, Taiwan 15%; India about 25%; Vietnam about 35%; China about 48% total incl. existing duties (+7.5 pts)
- Deal/no-deal rates (DSV/FreightWaves): Vietnam 35% → 20%; India 25% → 17%; Singapore 20% → 10%; China 20% start, up to 40%
- About 69% of US air imports by weight from these economies would face higher tariffs (Aevean)
- Precedent: when US tariffs on EU goods rose from 10% to 15% (Aug/Sep 2025), westbound air volumes fell more than 20% m/m (Aevean)
- Timeline: comments 5 January; China exclusions expire 9 January (Air Cargo News) / US–China truce expires 10 January (FreightWaves); hearings late January / from 25 January; application late January or early February

**Date:** 2–3 December 2026

**Sources:**
- Air Cargo News, "Proposed US tariffs could ramp up pressure on air cargo", https://www.aircargonews.net/supply-chains/2026/12/proposed-us-tariff-could-ramp-up-pressure-on-air-cargo/ (2 December 2026) [acn_tariff]
- FreightWaves, "New U.S. tariffs on China goods sets up another trans-Pacific shipping rush", https://www.freightwaves.com/news/new-u-s-tariffs-on-china-goods-sets-up-another-trans-pacific-shipping-rush (2 December 2026) [fw_tariff]
- Air Cargo News, "Dimerco warns Taiwan-US AI air cargo boom unlikely to repeat in 2027", https://www.aircargonews.net/supply-chains/2026/12/dimerco-warns-taiwan-us-ai-air-cargo-boom-unlikely-to-repeat-in-2027/ (2 December 2026) [acn_dimerco]

**Quotes:**
- "Increasing tariffs and reduced exemptions would depress and change the market composition of air trade," (Maarten Wormer, Aevean)
- "Don't read the headline rate as the final number. These are proposals, and they can still go up as well as down depending on how negotiations and the comment period play out," (Robert Boswell, DSV)
- "Expect air demand to spike before Christmas and again after the Western New Year, with timing set by the final schedule." (Dimerco)
- "2026's AI-driven Taiwan-US peak is unlikely to repeat as AI investment cools," (Dimerco)

**Why it matters for Egypt shippers:** Egypt is not among the named economies, but a pre-tariff rush on Asia–US lanes in late December and January would pull freighters towards the transpacific again and keep Asia–Europe/Middle East space tight. Egyptian exporters to the US competing with Vietnamese, Indian or Chinese goods could gain on price if the higher rates take effect.

**Status:** VERIFIED. Proposals, not final. Sources differ on the number of economies (14 vs Dimerco's 16) and on the January dates (9 vs 10 January; "late January" vs 25 January); both are reported as stated.

---

## 5. US CBP rule: from 5 January foreign Importers of Record must be CTPAT-validated or use a validated broker; AfA asks for delay to 31 July 2027

**Summary:** From 5 January 2027, foreign Importers of Record into the US must either be validated under CBP's CTPAT security programme or use a licensed customs broker with that validation. The Airforwarders Association (AfA) has asked CBP to delay implementation to 31 July 2027, joining the National Foreign Trade Council and the National Retail Federation, and is briefing Congress. AfA warns that forwarders handling Delivered Duty Paid (DDP) shipments could be left with storage, general-order and abandonment costs when entries are rejected, even though they did not choose the broker. CBP's own analysis found more than 60,000 foreign importers with neither CTPAT validation nor a validated broker, and only 643 of 3,100 active brokers assessed held the required validation. AfA holds a member town hall on 17 December.

**Key figures:**
- Effective 5 January 2027 (same day the public-comment deadline expires; "just 60 days" notice, per AfA)
- More than 60,000 foreign importers without CTPAT or a validated broker; 643 of 3,100 active brokers validated (CBP analysis, per AfA/Air Cargo News)
- Requested delay: to 31 July 2027
- AfA town hall: 17 December

**Date:** 3–4 December 2026

**Sources:**
- Air Cargo News, "New US import rule puts forwarders and supply chains at risk", https://www.aircargonews.net/freight-forwarder/2026/12/new-us-import-rule-puts-forwarders-and-supply-chains-at-risk/ (3 December 2026) [acn_usimport]
- STAT Times, "AfA urges CBP to delay new foreign importer rules", https://www.stattimes.com/air-cargo/afa-urges-cbp-to-delay-new-foreign-importer-rules-12864776 (4 December 2026) [st_afa]

**Quotes:**
- "Businesses have been given just 60 days, during peak shipping season, to overhaul their customs arrangements, with the rule taking effect on the same day that the deadline for public comments expires," (Steve Smith, AfA)
- "When a shipment can't clear, it is the forwarder who is left with storage charges, general order and abandonment costs, and the customer's frustration, even though the forwarder never chose the broker." (Steve Smith, AfA)

**Why it matters for Egypt shippers:** Any Egyptian exporter selling to US customers on DDP terms (acting as foreign Importer of Record) must, from 5 January, either be CTPAT-validated or use a CTPAT-validated US broker, or risk entries being rejected. Exporters should confirm their US broker's validation now, before the January shipments.

**Status:** VERIFIED (rule details as reported from AfA's submission; CBP's own notice was not fetched). The delay request has not been granted.

---

## 6. Mumbai disruption: freighters avoid Navi Mumbai; ex-Mumbai rates up at least 20% since September; Lufthansa Cargo restarts 5 December, AF-KLM shifts to Bengaluru

**Summary:** Freighter slots at Mumbai's old airport (CSMIA) are suspended for upgrade works until about May/June 2027, but the new Navi Mumbai International Airport (NMIA) lacks enough cargo-handling capacity. Lufthansa Cargo, Emirates SkyCargo and Ethiopian Cargo, which forwarders estimate account for more than 30% of Mumbai's freighter capacity, have diverted flights, mainly to Ahmedabad and Goa (The Loadstar, citing sources). A forwarder said rates ex-Mumbai have risen at least 20% since September, to $3.50–4/kg to Europe and $4.50–6/kg to the US. The Brihanmumbai Custom Brokers Association says imported cargo is sometimes not available for customs clearance for five to six days after landing. Lufthansa Cargo resumed bookings on 1 December, scheduled its first NMIA freighter for 5 December (one weekly, two weekly from 17 December) and has not set a January schedule. Air France KLM Martinair Cargo has moved its Mumbai freighters to Bengaluru (twice weekly) "until further notice". Unconfirmed Indian reports say up to eight other airlines have paused NMIA freighter operations.

**Key figures:**
- Ex-Mumbai rates +20% or more since September: $3.50–4/kg to Europe; $4.50–6/kg to the US (forwarder, via The Loadstar)
- Lufthansa, Emirates SkyCargo, Ethiopian: more than 30% of Mumbai freighter capacity (industry estimate)
- Lufthansa Cargo NMI: bookings from 1 December; first flight 5 December; 1x weekly, 2x weekly from 17 December
- AF-KLM: 2x weekly freighters to Bengaluru instead
- CSMIA freighter slots suspended until about May/June 2027; upgrade expected to take 10 months
- Import cargo not available for clearance for 5–6 days at NMIA (Brihanmumbai Custom Brokers Association)

**Date:** 30 November – 2 December 2026

**Sources:**
- The Loadstar, "Mumbai airfreight rates soar as freighters divert from airport bottlenecks", https://theloadstar.com/mumbai-airfreight-rates-soar-as-freighters-divert-from-airport-bottlenecks/ (30 November 2026) [ls_mum]
- Air Cargo News, "Lufthansa Cargo to gradually resume Navi Mumbai freighter flights", https://www.aircargonews.net/airlines/2026/11/lufthansa-cargo-to-gradually-resume-navi-mumbai-freighter-flights/ (30 November 2026) [acn_lh_nmi]
- Air Cargo News, "AF KLM Cargo temporarily shifts freighters from Navi Mumbai to Bengaluru", https://www.aircargonews.net/cargo-airport/2026/12/af-klm-cargo-temporarily-shifts-freighters-from-navi-mumbai-to-bengaluru/ (2 December 2026) [acn_afkl_bom]

**Quotes:**
- "Mumbai air freight trade is in a mess at the moment, shooting up shipping rates and leaving capacity unpredictable," (forwarder, via The Loadstar)
- "We will initially operate one weekly frequency, increasing to two weekly frequencies as of 17 December," (Lufthansa Cargo spokesperson)
- "It's a matter of serious concern that even after an aircraft has landed at NMIA, the imported cargo packages are reportedly not being made available for customs clearance for as long as five to six days," (Brihanmumbai Custom Brokers Association)

**Why it matters for Egypt shippers:** India is a key air-import origin for Egypt (pharma, textiles, spare parts), often via Gulf or Addis hubs. With Emirates and Ethiopian freighters bypassing Mumbai, Egyptian importers should ask forwarders to route from Ahmedabad, Bengaluru or Delhi, or to use belly space, and expect higher rates and delays on Mumbai-origin cargo until at least mid-2027.

**Status:** VERIFIED. The carrier diversions and rate levels are from unnamed sources and forwarders, as reported by The Loadstar. The Lufthansa and AF-KLM schedules are from the airlines.

---

## 7. Egypt: My Freighter launches weekly Cairo–Liège fresh-produce freighter

**Summary:** Uzbekistan-based My Freighter (Centrum Holding, hub Tashkent) has launched weekly freighter operations between Cairo and Liège (Belgium) to carry fresh fruit and vegetables to European markets. The carrier says the route could lead to more fresh-produce routes from the Middle East and Africa to Europe, and that it will work with forwarders and exporters to develop the flows. In November, India's DGCA approved My Freighter to carry dangerous goods to and from India. The article does not give the start date, aircraft type or day of operation. (Air Cargo News, 3 December, says My Freighter added a 757-200F in 2025 alongside its 767 fleet.) This adds to EgyptAir Cargo's Cairo–Cardiff freighter (last week's item 3; no change this week).

**Key figures:**
- Frequency: weekly; Cairo (CAI) – Liège (LGG)
- Cargo: fresh fruit and vegetables (temperature-sensitive)
- Start date, aircraft and capacity: not stated

**Date:** Article 1 December 2026

**Sources:**
- STAT Times, "My Freighter starts weekly fresh produce flights from Cairo to Liège", https://www.stattimes.com/air-cargo/my-freighter-starts-weekly-fresh-produce-flights-from-cairo-to-li%C3%A8ge-12857601 (1 December 2026) [st_myf]
- Air Cargo News, "757 freighter conversions make a comeback", https://www.aircargonews.net/freighter-conversions-mro/2026/12/757-freighter-conversions-make-a-comeback/ (3 December 2026) [acn_757] (fleet context only)

**Quotes:**
- "My Freighter has launched weekly freighter operations between Cairo, Egypt, and Liège, Belgium, to transport fresh fruits and vegetables to European markets."
- "My Freighter said the operation could create opportunities to develop additional fresh produce cargo routes from the Middle East and Africa to Europe"

**Why it matters for Egypt shippers:** A second dedicated perishables freighter from Cairo to Europe in two weeks, at the height of Egypt's citrus, grape and vegetable export season. Liège is a major perishables and e-commerce gateway, but note last week's warning on Belgian strikes (11 in 11 months). Forwarders should confirm the operating day, aircraft and payload directly with the carrier.

**Status:** VERIFIED for the launch and route (single source). PARTIAL on operational detail: no start date, aircraft or payload given. My Freighter's own release was not fetched.

---

## 8. AI cargo and US export controls (update): data-centre cargo put at 107,000 t a month, about 5% of global air volumes; financing paused in South-east Asia

**Summary:** Following last week's report that Nvidia told partners to stop shipping servers to four South-east Asian countries (item 9, Issue 003), a Loadstar analysis puts numbers on the exposure. Aevean estimates data-centre-related air cargo at about 107,000 tonnes a month (about 1.3m tonnes a year, about 5% of global air cargo), after growing 42% last year. IATA's 2025 trade sample shows AI-related goods at 53.5% of air-trade value but 7% of weight. Hi-tech air trade reached 3m tonnes in January–July 2026, overtaking Chinese e-commerce at 2.8m tonnes (Aevean). The US interim final rule of 19 November excludes qualifying US-headquartered end users. Banks reportedly paused about $480m of GPU lending for a Malaysian data centre, and Jefferies estimates $44bn–$62bn of Nvidia data-centre revenue at risk next year. The author argues that export-control compliance could become "a competitive moat" for the largest forwarders. Dimerco (item 4) separately says China–US volumes should grow as production returns to China.

**Key figures:**
- Data-centre air cargo about 107,000 t/month; about 1.3m t/year; about 5% of global air cargo; +42% last year (Aevean)
- AI-related goods 53.5% of value, 7% of weight of air-transported trade (IATA 2025 trade sample)
- Hi-tech air trade 3m t vs Chinese e-commerce 2.8m t, January–July 2026 (Aevean)
- US hi-tech air imports January–July: Taiwan +98%, Thailand +155%, Malaysia +54%, China −9%
- About $480m Malaysian GPU lending paused (reported); $44bn–$62bn Nvidia revenue at risk (Jefferies)

**Date:** 2–4 December 2026

**Sources:**
- The Loadstar, "Air freight's new growth engine has a Washington problem", https://theloadstar.com/air-freights-new-engine-has-a-washington-problem/ (4 December 2026) [ls_wash]
- Air Cargo News [acn_dimerco] (2 December 2026)

**Quotes:**
- "Consultancy Aevean estimates data centre-related air cargo now runs at approximately 107,000 tonnes a month, equivalent to an annualised run rate of roughly 1.3m tonnes, representing about 5% of global air cargo volumes after growing 42% last year alone." (The Loadstar)
- "If increasingly sophisticated export-control screening becomes a prerequisite for handling one of the most valuable commodity classes in air cargo, compliance capability stops being a cost centre and starts being a competitive moat." (The Loadstar)

**Why it matters for Egypt shippers:** About 5% of global air cargo now depends on US export-control decisions. If those flows slow, freighters could move back to other lanes, including Asia–Middle East and Asia–Europe, easing space for Egyptian importers in 2027. Egyptian forwarders handling servers or chips (data-centre projects in Egypt and the Gulf) should expect stricter end-user screening.

**Status:** VERIFIED as reported (the article is an opinion/analysis piece citing Aevean, IATA, Jefferies and press reports). The financing pause and Nvidia shipment halt remain unconfirmed press reports. The Loadstar's 4 December report that Nvidia delayed its quarterly filing and is "re-evaluating certain shipments of controlled products" was paywalled beyond the headline; not used (see dropped).

---

## 9. Freighter fleet: FedEx orders 8 777Fs and 8 777-8Fs; 777 conversion leases "well north" of $800,000 a month; IBA says Middle East conflict hit about 12% of capacity

**Summary:** FedEx has ordered 16 widebody freighters, eight 777Fs for delivery by the end of 2029 and eight 777-8Fs for 2032–2034, as part of its plan to retire its MD-11s by 2032. Boeing says FedEx is the first US operator of the 777-8F, which now has 89 other orders. FedEx keeps aircraft capex at $1bn or less a year. Aviation consultancy IBA says converted 777 freighters (777-200LRMF and 777-300ERSF) lease for "well north" of $800,000 a month, A330-300P2Fs for about $410,000 (up to about $500,000 for newer aircraft) and 767-300ERFs for about $320,000. IBA says the Middle East conflict affected about 12% of global air cargo capacity at its initial impact, and IATA data it presented show Middle East–Europe traffic down 16.6% and Middle East–Far East down 13% in January–August, while Europe–Far East rose 10.5%. Three 757 conversions are expected in 2026 after none in 2025. Smaller capacity moves: ATSG's ATI will fly two 767-300Fs for Miami-based Sunrise Air Cargo to Latin America; Geosky (Georgia) launched five to seven weekly 767F flights from Aktau (Kazakhstan) to Europe; Turkish Cargo signed an MoU with Shenzhen Airport (it flies seven weekly freighters there and carried more than 25,000 t from Shenzhen in 2025).

**Key figures:**
- FedEx: 8 x 777F (by end-2029) + 8 x 777-8F (2032–2034); MD-11 retirement by 2032; annual aircraft capex ≤$1bn; jet fleet −8% vs FY22
- IBA lease rates (monthly): 777-200LRMF/777-300ERSF "well above $800,000"; A330-300P2F about $410,000+ (newer up to about $500,000); 767-300ERF approaching $320,000; 737-800BCF about $185,000
- IBA values: 777-200LRMF $86m–87m; 777-300ERSF about $92m; A330-300P2F (16 years old) about $49m–50m; 767-300ERF about $31m
- IATA CTK January–August 2026 (via IBA): global +4.2%; Europe–Far East +10.5%; Far East–North America +9.7%; Middle East–Europe −16.6%; Middle East–Far East −13%; Middle East–North America +12.2%
- 757 conversions: 0 in 2025; 3 potentially in 2026; more than 250 757Fs in service
- Turkish Cargo: 7 weekly Shenzhen freighters; more than 25,000 t from Shenzhen in 2025; MoU signed 30 November

**Date:** 30 November – 4 December 2026

**Sources:**
- Air Cargo News, "FedEx signs up for 777-8Fs and 777Fs to replace MD-11Fs", https://www.aircargonews.net/editorial/2026/12/fedex-signs-up-for-777-8fs-and-777fs-to-replace-md-11fs/ (2 December 2026) [acn_fedex]
- STAT Times, "FedEx orders 16 Boeing 777 freighters for fleet renewal", https://www.stattimes.com/air-cargo/fedex-orders-16-boeing-777-freighters-for-fleet-renewal-12858448 (2 December 2026) [st_fedex]
- The Loadstar, "Widebody freighters in demand as 777 monthly dry lease-rate tops $800,000 a month", https://theloadstar.com/widebody-freighters-in-demand-as-777-leases-top-800000-a-month/ (3 December 2026) [ls_777]
- STAT Times, "Freighter conversions recover as widebody demand stays strong", https://www.stattimes.com/air-cargo/freighter-conversions-recover-as-widebody-demand-stays-strong-12864188 (4 December 2026) [st_p2f]
- Air Cargo News [acn_757] (3 December 2026)
- Air Cargo News, "Sunrise Air Cargo looks to expand through ATI deal", https://www.aircargonews.net/freighter-operator/2026/12/sunrise-air-cargo-looks-to-expand-through-ati-deal/ (4 December 2026) [acn_sunrise]; FreightWaves, "ATSG wins contract for air freight charter service to Latin America", https://www.freightwaves.com/news/atsg-wins-contract-for-air-freight-charter-service-to-latin-america (3 December 2026) [fw_atsg]
- STAT Times, "Geosky launches cargo flights from Aktau to Europe", https://www.stattimes.com/air-cargo/geosky-launches-cargo-flights-from-aktau-to-europe-12856691 (1 December 2026) [st_geosky]
- Air Cargo News, "Turkish Cargo eyes China further with Shenzhen Airport MoU", https://www.aircargonews.net/editorial/2026/12/turkish-cargo-eyes-china-further-with-shenzhen-airport-mou/ (1 December 2026) [acn_tk]

**Quotes:**
- "The agreement covers eight 777F aircraft scheduled for delivery through 2029 and eight next-generation 777-8F freighters, with deliveries planned between 2032 and 2034." (STAT Times)
- "Mike Yeomans, Director of Advisory & Consulting and Senior ISTAT Certified Appraiser, IBA, said the Middle East conflict had affected around 12% of global air cargo capacity at its initial impact." (STAT Times)
- "The engines have an incredible influence on the value of these aircraft," (Jonathan McDonald, IBA)

**Why it matters for Egypt shippers:** Large freighters are scarce and expensive to lease, and new-build relief (777-8F) is years away. Freighter capacity will not grow quickly in 2027, so any easing on Egypt's lanes depends on Gulf belly capacity returning, not on new aircraft. Turkish Cargo's growing China network via Istanbul is a non-Gulf alternative for China–Egypt cargo.

**Status:** VERIFIED. The Loadstar published a reader correction: the $800,000+ figure applies to passenger-to-freighter conversions, not factory-built 777Fs (a reader suggested $1.2m–$1.5m for those). Lease rates and values are IBA appraisal estimates.

---

## 10. Peak season: DHL Express handles 10.2m shipments in Black Week (+23% vs a typical week); German parcel record of 12.8m on 1 December

**Summary:** DHL Express processed more than 10.2 million shipments worldwide during Black Week 2026, about 23% above a typical week. DHL's Post & Parcel Germany handled about 12.8 million parcels on 1 December, its highest day of 2026 (average about 7.5 million), comparable to last year's peak. DHL eCommerce expects peak days with more than double average volumes across Europe and says some markets could be up to 30% above 2025's busiest day. This sits against Xeneta's finding (item 1) that cross-border Asia–Europe e-commerce by air is sharply down after the EU's €3 duty and €2 handling fee: parcel networks inside Europe are busy, but more of the goods now arrive in bulk.

**Key figures:**
- DHL Express Black Week: more than 10.2m shipments (about +23% vs a typical week)
- Post & Parcel Germany: about 12.8m parcels on 1 December (average about 7.5m)
- DHL eCommerce (16 countries): peak days more than double an average day; some markets up to +30% vs 2025's busiest day

**Date:** 2 December 2026

**Source:** STAT Times, "DHL networks handle record volumes during Black Week 2026", https://www.stattimes.com/air-cargo/dhl-networks-handle-record-volumes-during-black-week-2026-12858717 (2 December 2026) [st_dhlbw]

**Quotes:**
- "DHL Express processing more than 10.2 million shipments worldwide, around 23% above a typical week."
- "In Germany, Post & Parcel Germany processed approximately 12.8 million parcels on 1 December, marking its highest daily volume of 2026."

**Why it matters for Egypt shippers:** Express networks into and within Europe are at peak load through mid-December. Egyptian exporters sending samples or urgent parts by express should book early and allow extra days. Bulk B2B shipments into EU warehouses, not single parcels, remain the cheaper route for e-commerce sellers.

**Status:** VERIFIED (DHL figures as reported by STAT Times; DHL's own release was not fetched). Black Friday/Cyber Monday total sales were not verified beyond Xeneta's citation of Adobe (item 1).

---

## 11. Africa (follow-up): DHL Express sub-Saharan Africa's "new-energy vertical" +20% y/y; solar panel exports from Kenya and Nigeria to the US

**Summary:** The Loadstar reports that changing trade patterns and supply-chain diversification are creating new air cargo flows through East Africa, with Nairobi a winner. This follows its 23 November piece (Issue 003, item 14). New this week: DHL Express says it is handling more solar panel exports from Kenya and Nigeria to the US, and its sub-Saharan Africa CEO, Hennie Heymans, attributes "incredible growth" partly to a 20% year-on-year rise in its "new-energy vertical". Kenya Airways links more volumes via Kenya to solar demand and to "the effects of the Iran war". Forwarders and DHL report more enquiries about special economic zones in Kenya and South Africa. Forwarders remain cautious about how much of the new flow will last once supply chains normalise.

**Key figures:**
- DHL Express sub-Saharan Africa new-energy vertical: +20% y/y
- Kenya Airways: strongest demand remains flowers, fruit and vegetables to Amsterdam, London, Paris, Brussels and Frankfurt
- No tonnages given

**Date:** 1 December 2026

**Source:** The Loadstar, "Shifting trade flows bring airfreight opportunities for East Africa", https://theloadstar.com/shifting-trade-flows-bring-airfreight-opportunities-for-east-africa/ (1 December 2026) [ls_eaf]

**Quotes:**
- "Since mid-2026, this has generated significant charter and ad hoc freighter activity through Nairobi and the wider region," (Kenya Airways spokesperson)
- "However, forwarders remain circumspect on just how much of the new flows will stick around, should supply chains return to something approaching pre-Iran war normality" (The Loadstar)

**Why it matters for Egypt shippers:** The IATA October data (Issue 003, item 1) showed African carriers as the weakest region, but specific East African lanes are growing on solar and perishables. Cairo competes with Nairobi as an Africa gateway; Egyptian forwarders could pitch Cairo transit for Asia–Africa and Africa–US flows, subject to rules of origin.

**Status:** VERIFIED as company statements; no volumes provided.

---

## 12. Forwarder and software corporate moves: WiseTech denies sale report; Freightos AGM fight (16 December); Dachser/HPT buy 60% of JN Spedition; Delmar buys TullTrans

**Summary:** WiseTech Global (CargoWise) denied an Axios Pro report that it was working with Goldman Sachs on a sale of all or part of the business: "WiseTech is not for sale." Sourcing Journal, citing Axios, reported that Descartes had "looked at WiseTech"; Descartes has not confirmed. At its 27 November AGM, WiseTech said e2open revenue fell 6% (pro forma) in the four months to October, while CargoWise revenue rose 11%. Freightos faces a shareholder fight at its 16 December AGM, where founder Zvi Schreiber will seek the removal of chairman Udo Lange; Freightos shares closed at $0.65, down more than 71% this year, and it has until 10 May to regain Nasdaq's $1 minimum bid compliance. Dachser and H.P. Therkelsen formed a 50/50 joint venture that bought 60% of Danish temperature-controlled food carrier JN Spedition (2025 revenue about €15.6m). Canada's Delmar International bought the business assets of Montreal forwarder TullTrans Global Logistics (no price given).

**Key figures:**
- WiseTech: Richard White and his holding company own about 34.3%; shares A$59.31 (+2.3%) after +15.1% the previous Friday; e2open bought August 2025 for $2.1bn, debt-funded
- Freightos: shares $0.65; −79% since July 2025; $22.3m cash and short-term deposits at end-Q3; Q3 adjusted EBITDA loss $1.3m (−52% y/y); Q4 loss guided at $0.8m–$1.1m; up to $1.7m buyback authorised 23 November
- JN Spedition: 60% acquired; 2025 revenue about €15.6m (DKK 117m); HPT revenue about €72m
- Delmar: offices in 17 countries, about 1,500 employees

**Date:** 1–3 December 2026

**Sources:**
- The Loadstar, "'WiseTech is not for sale', says spokesman, as rumours fly", https://theloadstar.com/wisetech-is-not-for-sale-says-spokesman-as-rumours-fly/ (2 December 2026) [ls_wtc]
- The Loadstar, "Freightos faces shareholder showdown as founder turns up the heat", https://theloadstar.com/freightos-faces-shareholder-showdown-as-founder-turns-up-the-heat/ (3 December 2026, updated 4 December) [ls_fos]
- STAT Times, "DACHSER and HPT acquire majority stake in JN Spedition", https://www.stattimes.com/logistics/dachser-and-hpt-acquire-majority-stake-in-jn-spedition-12857510 (1 December 2026) [st_dachser]
- Air Cargo News, "Delmar acquires assets of TullTrans Global Logistics", https://www.aircargonews.net/business/2026/12/delmar-acquires-assets-of-tulltrans-global-logistics/ (1 December 2026) [acn_delmar]

**Quotes:**
- "WiseTech confirms it has not received any approach, is not in discussions with any party, and is not conducting a sale process. WiseTech is not for sale." (WiseTech spokesman)
- "I cannot fathom how the board of an early-stage company with stalled growth would allocate scarce capital to a share buyback while declining to invest in growth," (Zvi Schreiber, Freightos founder)

**Why it matters for Egypt shippers:** Many Egyptian forwarders run on CargoWise and some airlines sell through Freightos/WebCargo. Neither company's ownership is changing now, but instability at both is a reason to keep data portable and to read software renewal terms closely (see last week's WiseTech pricing item).

**Status:** VERIFIED. The WiseTech sale and Descartes interest are unconfirmed reports that WiseTech denies. No large-forwarder (DSV, K+N, DHL) results or deals were published in the window on an allowed host.

---

## Not verified / dropped

- **WorldACD week 48 (23–29 November):** Search results point to secondary pages (newsghana.com.gh, wisevoter.com, both 6 December) giving a worldwide figure and an Africa fall, but both hosts were refused by the proxy, as were worldacd.com and cargonewswire.com. No Air Cargo News or STAT Times article on week 48 was published by 6 December. No figure used.
- **Gulf/Middle East airspace status in December:** No in-window article on an allowed host gave a new Gulf hub capacity or airspace reading. The verified Middle East signals this week are Xeneta's −22% for Asia–Europe capacity via the Middle East (item 1), IBA's 12% capacity impact and January–August lane data (item 9), and TAC's note on hopes of "a swift end to the Iran conflict" (item 3). Search results on Gulf capacity were dated March–April 2026; not used.
- **EgyptAir Cargo Cairo–Haikou–Dubai (DWC) A330F from 19 December:** Appears only on aeroroutes.com (3 December), which the proxy refused. Not verified.
- **Emirates SkyCargo Milan–New York freighter from 5 December:** The Air Cargo News article is dated 12 November (outside the window) and was not re-fetched; not used.
- **EU customs reform / €2 handling fee:** No new EU decision dated in the window was found. The fee (in force since 1 November) is cited only as background by Xeneta (item 1).
- **Nvidia delayed quarterly filing; "re-evaluates certain shipments of controlled products" (The Loadstar, 4 December):** Paywalled; headline only. Jensen Huang's 3 December Senate testimony: no readout found on an allowed host. Not used.
- **Scan Global Logistics Q3 ("unsaleable at coveted PE return", 4 December), "DSV's €14bn Schenker bet just hit a Ford in the road" (2 December), CH Robinson Global Forwarding executive departure (1 December), "Back and forth: air and sea supply chain sentiment" (2 December):** Paywalled after the opening paragraph; no facts used.
- **DHL Global Forwarding MEA CEO (Tobias Maier, effective 1 December):** The only Air Cargo News article found is dated November 2025. Not in window; not used.
- **IATA December releases:** None published in the window. The IATA pressroom lists a Global Media Day in Geneva on 8 December (see key dates); the industry outlook is expected there but its content is not yet available.
- **Ocean items** (Drewry WCI +15% on Shanghai–Rotterdam, 1 and 15 December FAK hikes, Premier Alliance Suez routing, Gemini port-call cuts): for the ocean desk; not covered here.
- **Outside the window or not relevant, not used:** Bangkok congestion (Air Cargo News, 19 November), Xeneta October data (6 November), Lufthansa Cargo Rome Fiumicino 4,000 sqm warehouse (STAT Times, 5 December; minor), Avianca Cargo CEO change (2 December; Latin America), Air Canada Cargo Q3 (4 December; Q3 results).

---

## Key dates, next 8 weeks (verified only)

- **8 December 2026:** IATA Global Media Day, Geneva (IATA pressroom page)
- **16 December 2026:** Freightos AGM; founder seeks removal of chairman (item 12)
- **17 December 2026:** Lufthansa Cargo Navi Mumbai freighters go to twice weekly (item 6); AfA town hall on the CBP foreign-importer rule (item 5)
- **20 December 2026:** Gemini AE3/NE3 returns to Suez (verified in Issue 002)
- **28 December 2026:** FAA Boeing 757 fuselage-repair inspection AD takes effect (Issue 003, item 10)
- **1 January 2027:** CEVA's new organisation in place "no later than" this date; Bos Logistics takes over Rijlaarsdam Transport (both Issue 002)
- **5 January 2027:** CBP foreign Importer of Record rule takes effect (item 5); written comments due on the proposed Section 301 tariffs (item 4)
- **9–10 January 2027:** China's US tariff exclusions expire (9 January, Air Cargo News) / US–China trade truce expires (10 January, FreightWaves) (item 4)
- **14 January 2027:** Last Gemini loop, AE1/NE2 (Damietta Express), returns to Suez (Issue 002)
- **From 25 January 2027 / late January:** Section 301 hearings (FreightWaves: begin 25 January; Air Cargo News: "late January"); tariffs expected late January or early February (item 4)
- **January 2027:** Lufthansa Cargo's Navi Mumbai January schedule "yet to be determined" (item 6)

Outside the 8-week window: Freightos Nasdaq compliance deadline 10 May 2027 (item 12); Mumbai CSMIA freighter slots suspended until about May/June 2027 (item 6); requested CBP rule delay date 31 July 2027 (item 5); IATA World Cargo Symposium, Calgary, 9–11 March 2027 (Issue 003).
