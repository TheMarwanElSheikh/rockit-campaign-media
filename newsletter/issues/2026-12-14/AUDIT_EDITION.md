# Audit: The Rockit Manifest, Voyage 005 (full edition, 14 December 2026)

**Method.** Four research desks covered 7 to 13 December 2026: ocean; air and logistics; geopolitics; and Egypt and the region. The Federal Register was searched to 14 December. The edition was built and staged on Sunday 13 December in the runner session.
- Every item was found by search or from a publisher's index, then read on the fetched page. Search snippets alone were never used.
- The notes are in `research/`, with URLs, dates, verbatim quotes and statuses.
- The edition cites 107 sources, listed on pages 14–15. Source ids map to `SOURCES` in `part_ocean_air.py`, `edition_geo.py` and `edition_content.py`.
- The table below is generated from `edition.json`. It has one row per cited block, tile, table row and checklist item, so every footnote in the PDF has a row here.
- After the build, the main claims were re-checked against the desk notes. Three wording fixes came out of that check; they are listed below.

**Status key:**
- **P:** primary source read. That means an index publisher, regulator or intergovernmental body: Drewry, Xeneta, Freightos, IMO, IATA, USTR, the Federal Register, DG TAXUD, WTO or Ship & Bunker.
- **T:** trade or press report read.
- **R:** claim by a party to a conflict or by an official actor, reported as such.
- **A:** Rockit's advice or analysis, built on facts cited elsewhere in the issue.

Figures marked "our arithmetic" or "derived" are calculated from quoted numbers and are labelled so in the text.

## Claims by page

| Page | Claim | Source id(s) | Status |
|---|---|---|---|
| 1 | Cover story: The Med nears $7,000. Freightos' daily Asia–Med rate passed $7,000 per 40ft, and Xeneta says the Med could set a 2026 high after the 14–15 December increases. Suez had its busiest container week in a year. At home, diesel rose EGP 2 a litre and urban inflation reached 14.3% before the IMF released its last $2.3bn. | freightos, xeneta, drewry_rsdt, zw_fuel, eam_gas, eam_imf | P + T |
| 1 | Status · Suez Canal (Recovering): 68 container ships in a week, a one-year record. | drewry_rsdt | P |
| 1 | Status · Bab el-Mandeb (Risk): No merchant-ship attack verified; crews refusing transits. | mi_filipino | T |
| 1 | Status · Saudi Red Sea ports (Under fire): Coalition says a Houthi missile hit Farasan's pier, 5 Dec. | an_farasan | T + R |
| 1 | Status · Strait of Hormuz (Severe): Gulf of Oman raised to substantial; 7 tankers hit 4–7 Dec. | gc_six | T |
| 1 | Status · East Med & Israel calls (New rule): Iran says Israel callers lose Hormuz access from 1 Jan. | mi_pgsa | T + R |
| 1 | Number · $5,793 Shanghai → Genoa, 40ft (+4%) | drewry | P |
| 1 | Number · >$7,000 Asia → Med daily rate, Freightos | freightos | P |
| 1 | Number · 68 Suez container ships in a week | drewry_rsdt | P |
| 1 | Number · 14.3% Urban inflation, November | eam_gas | T |
| 1 | Number · $2.3bn IMF's final release, 11 Dec | eam_imf | T |
| 2 | Welcome to Voyage 005 of *The Rockit Manifest*. Last week we promised four follow-ups. The IMF: its Board approved the final reviews on 11 December and released about $2.3bn. The 14–15 December increases: they take effect this week, and the market is already close to them. The first EU carbon charge | — | A |
| 2 | Every figure is footnoted to the page we read it on. Where a claim comes from one side of a conflict, we say so. *Why it matters* and *Rockit's read* are our analysis, kept apart from the reporting. — **The Rockit desk, Cairo** | — | A |
| 2 | **Ocean:** Drewry Shanghai–Genoa +4% to $5,793 per 40ft; Xeneta Far East–Med $6,246; Freightos daily Asia–Med past $7,000. | drewry, xeneta, freightos | P |
| 2 | **This week:** Maersk's Med surcharge rises to $2,000 per 40ft from 14 December; MSC's East Med tariff to $7,500 from 15 December. | cn_maersk_pss, cn_msc_fak | T |
| 2 | **Suez:** 68 container ships in the week to 6 December, a one-year record; Gemini's switch is complete. | drewry_rsdt, maersk_ap | P + T |
| 2 | **Hormuz:** the Gulf of Oman threat level was raised after seven tankers were hit on 4–7 December; Iran says ships that call at Israel lose Hormuz access from 1 January. | gc_six, mi_pgsa | T + R |
| 2 | **Red Sea:** the coalition says a Houthi missile hit the pier at Saudi Arabia's Farasan port; no attack on a merchant ship was verified. | an_farasan | T + R |
| 2 | **Air:** November tonnage +2%, spot rates +42% to $4.06 per kg. | st_wacd | T |
| 2 | **Egypt:** fuel up about 10% on 10 December, urban inflation 14.3% in November, the IMF's last $2.3bn released; the CBE meets on 17 December. | zw_fuel, eam_gas, eam_imf, eam_cal | T |
| 2 | **Customs:** transit cargo from any origin needs no ACID number until 8 December 2027; Nafeza will add live sea-cargo tracking. | eam_acid, eam_naf | T |
| 2 | **Importing from Asia?** Get confirmed loads sailing before 14–15 December where you can. For 2027, do not fix a year's rates at December's peak: Asia–Med capacity scheduled for January is a record. | — | A |
| 2 | **Moving cargo inside Egypt?** Diesel is EGP 2 a litre dearer. Expect road rates to be re-quoted, and keep pound quotes short until after the CBE meets on 17 December. | — | A |
| 2 | **Planning for Ramadan?** Lunar New Year falls on 6 February and Ramadan is expected around 8 February. Load Asian cargo in January, before the last and fullest sailings. | — | A |
| 2 | Small gold numbers after a sentence point to the numbered source list on pages 14–15. Spot indices are market averages, not quotations. Tariffs (FAK) are carriers' published base rates, before local charges. | — | A |
| 2 | Dashboard colours show cost to you: red costs you more, green costs you less, grey is context. | — | A |
| 2 | Tile · $4,358 Drewry WCI composite, per 40ft (▲ 1% w/w) | drewry | P |
| 2 | Tile · $6,246 Far East → Med spot (Xeneta), per 40ft (▲ 1.1% w/w) | xeneta | P |
| 2 | Tile · $5,793 Drewry Shanghai → Genoa, per 40ft (▲ 4% w/w) | drewry | P |
| 2 | Tile · $789 VLSFO per tonne, Global 20 Ports average (▼ $29 w/w) | sb_prices | P |
| 2 | Tile · $4.06/kg Worldwide air spot rate (WorldACD) (▲ 11% m/m · +42% y/y) | st_wacd | T |
| 2 | Tile · EGP 22.50 Diesel per litre, from 10 December (▲ EGP 2) | zw_fuel | T |
| 2 | Tile · 68 / wk Suez container transits, week to 6 Dec (▲ 162% y/y) | drewry_rsdt | P |
| 2 | Tile · ~54.10 EGP per USD (Reuters conversion; no CBE rate readable) | zw_fuel | T |
| 3 | The Med edges towards $7,000. Drewry's World Container Index “edged up 1%” to $4,358 per 40ft on 10 December. Shanghai–Genoa, Drewry's closest proxy for Egypt's Mediterranean ports, rose 4% to $5,793, after 16% the week before; Shanghai–Rotterdam rose 6% to $4,244. Drewry says carriers are “pushing through FAK increases in mid-December” ahead of contract season and Lunar New Year, and still expects rates to rise. Xeneta's Far East–Mediterranean average was $6,246 on 10 December. Its chief analyst Peter Sand sees “signs the rate spike into Europe is starting to run out of gas”, but says the mid-December increases into the Med “could still see spot rates threaten USD 7,000” and set a new high for 2026. Freightos is already there: its daily Asia–Med rates were “past $7,000” in the week of 8 December, up more than 50% since mid-November, with demand that “has not picked up significantly just yet”. | drewry, xeneta, freightos | P |
| 3 | Why it matters: The published tariff and the market have nearly met: MSC's East Med rate from 15 December ($7,500) is about $1,250 above Xeneta's average and under $500 above Freightos' daily rate (our arithmetic). Cargo that sails before 14–15 December still avoids the next step. | — | A |
| 3 | Chart · Market vs mid-December tariff: Drewry · Shanghai → Genoa · 10 Dec 5793; Xeneta · Far East → Med · 10 Dec 6246; Freightos FBX13 · Asia → Med · daily, wk of 8 Dec >$7,000; MSC FAK · Far East → E. Med · 15–31 Dec 7500. Spot = market averages. FAK = published base tariff; MSC's piracy-risk, Suez and carbon surcharges come on top. | drewry, xeneta, freightos, cn_msc_fak | P + T |
| 3 | Chart · Rotterdam catches up with Genoa: Shanghai → Genoa · 3 Dec 5577; Shanghai → Genoa · 10 Dec 5793; Shanghai → Rotterdam · 3 Dec 3994; Shanghai → Rotterdam · 10 Dec 4244. Genoa's premium over Rotterdam: $1,583 on 3 Dec, $1,549 on 10 Dec (our arithmetic). | drewry, drewry_prev | P |
| 3 | Rate actions to Egypt and the Med · as announced · Maersk · Far East → Mediterranean · Peak season surcharge · $1,000 / $2,000 · PCD 14 Dec | cn_maersk_pss | T |
| 3 | Rate actions to Egypt and the Med · as announced · MSC · Far East → East Med · FAK · $5,600 / $7,500 · 15–31 Dec | cn_msc_fak | T |
| 3 | Rate actions to Egypt and the Med · as announced · MSC · Far East → Algeria, Libya, Tunisia · FAK · $7,500 / $9,500 · 15–31 Dec | cn_msc_fak | T |
| 3 | Rate actions to Egypt and the Med · as announced · CMA CGM · India, Sri Lanka, Pakistan → Med · FAK (same for 20' and 40') · $4,700–5,300 · 15 Dec | cn_cma_med | T |
| 3 | Rate actions to Egypt and the Med · as announced · CMA CGM · Asia → North Europe · Peak season surcharge · $800 per TEU · loaded from 14 Dec | cn_cma_pss | T |
| 3 | Rate actions to Egypt and the Med · as announced · Maersk / Gemini · Asia → Europe and Med · Blank sailings (4 loops) · AE1, AE3, AE15, AE18 · week 6 (8–14 Feb) | cn_blanks, ls_spot | T |
| 3 | Table note: As reported by Container News and The Loadstar; carriers' own notices could not be read. MSC's rates include December fuel; its carbon, piracy and Suez surcharges are extra. The Loadstar reports MSC's North Europe FAK at $5,800 from 16 December; Container News gives $5,600 from 15 December. No carrier's 1 January Asia–Med rate was found. | — | A |
| 3 | Tile · $4,071 Asia → North Europe, Freightos FBX11 (▲ 16% w/w) | freightos | P |
| 3 | Tile · 6.4% Far East → North Europe ships on time, December to date (38.2% in June) | xeneta | P |
| 3 | Tile · 122% Asia–Europe bookings vs pro forma capacity, week 50 | ls_spot | T |
| 3 | Tile · $6,523 Shanghai → Los Angeles, Drewry (▼ 3% w/w) | drewry | P |
| 4 | Suez has its busiest container week in a year. Drewry counted 68 container ships through the Suez Canal in the week ended 6 December, “a one-year record” and 162% more than a year earlier; over three weeks Cape of Good Hope transits fell 20%. Clarksons says more than 300 container ships are back on Red Sea routes. Maersk says moving its AE1, AE2 and AE3 loops “complete the Suez transition” for its Asia–Europe network, in phases until mid-January. The Premier Alliance's FE4 returns from late January, its last Far East–North Europe loop to do so. At a meeting in Ismailia, ONE's Europe and Africa head told the Canal Authority chairman the line intends “to fully restore its services through the Suez Canal”; no timetable was given. We could not read the Canal Authority's own site this week. In the Red Sea we found no verified attack on a merchant ship. Six Filipino seafarers at Yanbu refused to sail on through Bab el-Mandeb; UN agency heads say crews who refuse must not be dismissed. | drewry_rsdt, gc_glut, maersk_ap, cn_fe4, cn_one_sca, mi_filipino, gc_un | P + T |
| 4 | Why it matters: More mainline ships past Port Said means more transshipment and feeder options from Asia, and shorter transits. During the switch, Suez and Cape sailings run side by side with transit times one to two weeks apart: ask which routing each booking is on. | — | A |
| 4 | Chart · A one-year record week: Week to 6 Dec 2025 (derived) ~26; Week to 6 Dec 2026 68. Drewry gives 68 and +162% on a year earlier; the 2025 figure is our arithmetic from those two numbers. | drewry_rsdt | P |
| 4 | Tile · 62 / wk Suez container transits, three-week average (+15%) | drewry_rsdt | P |
| 4 | Tile · 300+ container ships back on Red Sea routes | gc_glut | T |
| 4 | Tile · Late Jan Premier FE4 back via Suez, two ships fewer | cn_fe4 | T |
| 4 | Tile · Mid-Jan Gemini AE1, AE2, AE3 switch complete | maersk_ap | T |
| 4 | Tankers resumed loading Saudi crude at Sidi Kerir, the Mediterranean end of the SUMED pipeline, on 10 December after no loadings since 30 November, Bloomberg ship-tracking shows; about 18 empty tankers had been waiting. The first cargo, about 700,000 barrels, is bound for Trieste. Bloomberg gave no reason for the pause, and Aramco did not comment. | gc_sidikerir | T |
| 4 | Seven tankers were attacked from 4 to 7 December, gCaptain counts, five of them around the Fujairah, Dibba and Khor Fakkan anchorages. The naval information centre JMIC raised the Gulf of Oman threat to SUBSTANTIAL on 6 December, citing six Iranian attacks in two weeks; the Strait stays at SEVERE. On 7 December the Qatari LNG carrier *Umm Slal* was hit and set on fire near Khasab; Qatar's foreign ministry called it “a serious escalation” and blamed Iran. The IMO now counts 157 confirmed incidents and 27 seafarers killed. | gc_six, gc_lng, mi_ummslal, imo_me | P + T |
| 4 | Tile · 157 confirmed incidents in the region; 27 seafarers killed | imo_me | P |
| 4 | Tile · ~33 / day US-assisted transits, 3–5 Dec | gc_six | T |
| 4 | At a US Central Command forum in London on 9–10 December, US officials pressed owners and traders to send more ships through Hormuz but “offered no additional military support”, four sources told Reuters. Ship-to-ship transfers are drifting from Fujairah towards Oman's Shinas and Sohar, Bloomberg's satellite analysis shows. Iran's strait authority says ships that call at Israeli ports from 1 January will be barred from Hormuz for two years (page 8). | gc_forum, gc_sts | T |
| 4 | Why it matters: The UAE east-coast ports that Egypt–Gulf cargo has used to avoid the Strait are now inside the attack zone. Expect higher war-risk premiums on Fujairah and Khor Fakkan calls, ask for cover terms in writing, and keep the Saudi Red Sea landbridge in the plan for Gulf cargo. | — | A |
| 5 | Capacity · More ships than ever on Asia–Med. Sea-Intelligence says Asia–Mediterranean capacity scheduled for December is 39.2% higher than a year ago and January's 34.5% higher, both more than double the lane's 14-year averages. Clarksons expects the world container fleet to grow 9.6% in 2027, more than twice this year's pace. JPMorgan's Alexia Dogani told Bloomberg rates will “unwind very quickly, once operational inefficiencies clear”. | cn_si, gc_glut | T |
| 5 | Why it matters: Record capacity and near-record rates rarely last together. That is the case for short or index-linked Asia–Egypt contracts in 2027, not fixed annual rates set in December. | — | A |
| 5 | Chart · Asia–Med capacity at a record: Med · Dec 39.2; Med · Jan 34.5; N. Eur · Dec 19.5; N. Eur · Jan 5.5. Asia → Mediterranean and Asia → North Europe. Scheduled, not sailed: blank sailings will remove some of it. | cn_si | T |
| 5 | Fuel · Bunkers fall for a fourth week. VLSFO averaged $789 a tonne across Ship & Bunker's Global 20 Ports on 11 December, $29 less than a week earlier and the lowest in the page's three-month range. Singapore fell $57.50 to $780.50 and is now cheaper than Fujairah ($783). Brent was $84.54 a barrel. | sb_prices, sb_prev | P |
| 5 | Why it matters: Freight is near its 2026 high while fuel falls. Ask each carrier for the fuel index behind its first-quarter surcharge. | — | A |
| 5 | Chart · What a tonne of fuel costs now: Global 20 Ports · 4 Dec 818.0; Global 20 Ports · 11 Dec 789.0; Fujairah 783.0; Singapore 780.5; Piraeus 742.5; Rotterdam 629.5. MGO averaged $1,213.50 per tonne on 11 December, down $78 in a week. | sb_prices, sb_prev | P |
| 5 | Blank sailings · Lunar New Year cuts are published. Drewry expects 48 of 737 sailings on the main East–West trades to be cancelled from 14 December to 17 January, 7%. Maersk and Hapag-Lloyd will blank four Gemini Asia–Europe sailings in week 6 (8–14 February), two of them on Asia–Med loops, The Loadstar reports. Chinese New Year starts on 6 February. | drewry_cst, cn_blanks, ls_spot | P + T |
| 5 | Why it matters: Importers who need goods for Ramadan should load in January and avoid the last, fullest sailings before the holiday. | — | A |
| 5 | Reliability · One Asia–Europe ship in 16 arrives on time. Xeneta puts on-time arrivals from the Far East to North Europe at 6.4% so far in December, down from 38% in June, though average delays have shortened from 9.9 to 6.6 days since September. Maersk warns winter weather and UK and Irish congestion will slow schedules, with “localised pressure” at German and southern European gateways. It also reminds customers that the EU Deforestation Regulation applies from 30 December. | xeneta, maersk_eu | P + T |
| 5 | Why it matters: Plan for late arrivals, not late departures: keep buffer stock, and negotiate free time at destination. | — | A |
| 5 | Tile · 48 / 737 East–West sailings cancelled, 14 Dec–17 Jan (7%) | drewry_cst | P |
| 5 | Tile · 9.6% container fleet growth expected in 2027 | gc_glut | T |
| 5 | Tile · $789 VLSFO per tonne, Global 20 Ports (▼ $29 w/w) | sb_prices | P |
| 5 | Tile · +39.2% Asia–Med capacity scheduled for December, y/y | cn_si | T |
| 6 | Volumes stall, prices climb. WorldACD's preliminary November figures show worldwide air cargo tonnage up just 2% on a year earlier, while the average rate rose 8% in the month to $3.49 per kg, 31% above last year; spot rates averaged $4.06 (+42%). In the week to 29 November, spot rates out of the Middle East and South Asia were 60% above a year earlier, and Asia Pacific–US spot passed $8 per kg for the first time this year. Capacity to and from the Gulf “remained significantly below” last year's levels. IATA expects air cargo demand to grow 3.1% in 2027, slower than this year, with rates 3% lower and revenue flat at $192bn. Restored Middle East connectivity, it says, means airlines “could carry more cargo while earning less per kilogram”. Middle East airlines' cargo traffic was still 4.5% down in January–October. | st_wacd, acn_diverge, acn_iata27, st_iata_comp | T |
| 6 | Why it matters: December quotes on Asian and Indian cargo will stay high while Gulf capacity is short. Exporters: Africa-origin spot rates fell 18% in a week, a chance to renegotiate Europe lanes. | — | A |
| 6 | EgyptAir Cargo is the first regular customer at Cardiff Airport's new cargo facility, STAT Times reports. The first scheduled flight, an A330-200F, carried 52 tonnes of Egyptian produce to the UK; the facility handles temperature-sensitive cargo. The report does not give the frequency. | st_msr | T |
| 6 | Chart · What a kilo costs to fly: Asia Pacific → US, spot · wk 48 8.04; Worldwide spot · wk 48 4.22; Worldwide spot · November 4.06; Worldwide average · November 3.49; Africa origin, spot · wk 48 2.79. Average = spot and contract rates together. Week 48 = 23–29 November. | st_wacd, acn_diverge | T |
| 6 | Tile · +2% air tonnage, November y/y (weakest since March) | st_wacd | T |
| 6 | Tile · +42% spot rate, November y/y, to $4.06/kg (▲ costs more) | st_wacd | T |
| 6 | Tile · −3% IATA's 2027 forecast for air cargo rates | acn_iata27 | T |
| 6 | Tile · 37.3% of trade value moved by air, Jan–Sep (29.5% in 2025) | st_ai37 | T |
| 6 | On a Flexport webinar, analysts expected 2027 air rates 5–10% lower, but Xeneta's Niall van de Wouw advised shippers to budget for flat rates because shocks are now frequent, and to favour index-linked all-in pricing. About 80% of shippers at a recent roundtable plan to tender in the first quarter. | ls_grey, ls_asiaeu | T |
| 6 | US imports · The CBP rule stays on 5 January. US Customs is going ahead with its rule that foreign importers of record must be validated under CTPAT, or use a validated broker, from 5 January; brokers must comply with its checks by 6 May. The Airforwarders Association calls it “unworkable” and says certification takes six to 18 months. | ls_cbp | T |
| 6 | Why it matters: Egyptian exporters who sell to the US on delivered (DDP) terms cannot certify in time: confirm a CTPAT-validated US broker now. | — | A |
| 6 | E-commerce · Frankfurt feels the EU parcel fees. Frankfurt's cargo fell 3.4% in November to 180,300 tonnes, its first fall since May; freighter volumes to and from China dropped 15.4% after the EU's new per-item duty and handling fee. Middle East volumes were down 19.3%, while Africa grew about 10% on extra belly space. | acn_fra | T |
| 6 | Why it matters: Fewer China e-commerce freighters at Europe's hubs can free belly space on Europe–Africa connections. | — | A |
| 7 | Three things matter for our customers. Lunar New Year comes on 6 February, so the pre-holiday rush out of China is happening now. The US importer rule starts on 5 January for anyone selling there on delivered terms. And the 2027 outlooks we read point to lower rates, so avoid fixing annual rates at  | — | A |
| 7 | AI cargo · A record month for AI shipments. Aevean says AI-related air trade hit a record 192,000 tonnes in October, 62% more than a year earlier, with US imports from Vietnam up 313%. IATA says air carried 82.6% of AI-related goods by value this year. | acn_ai, st_ai37 | T |
| 7 | Why it matters: AI cargo keeps freighters on Asia–US, which is why Asia–Europe and Middle East space stays tight. Book Vietnam-origin goods early. | — | A |
| 7 | Airspace · 73 million extra kilometres. IATA says flights on routes hit by the Middle East airspace closures flew 73.3m km more than normal in March–October, though the detour had shrunk to 19 km a flight by October. Separately, $716m of airline funds are blocked from repatriation, 99.7% of it in Africa and the Middle East; Egypt is not in the top ten. | iata_km, iata_funds | P |
| 7 | Africa · A cyber attack stops South Africa's ports. Transnet declared force majeure on 6 December after a cyber attack on its terminal system; exporters say “factories are standing still” and Durban ships may wait up to 20 days. Kenya's Astral has started a weekly Nairobi–Muscat freighter. | ls_transnet, acn_astral | T |
| 7 | Why it matters: African produce competing with Egypt's in Europe and the Gulf may switch to air for a while. | — | A |
| 7 | Deals and moves · 7–11 Dec · Geodis · Buys Deret's French logistics arm: 28 warehouses, 2,400 staff | fw_geodis | T |
| 7 | Deals and moves · 7–11 Dec · Global-e · To buy UK e-commerce shipper Starlinks for Passport | fw_passport | T |
| 7 | Deals and moves · 7–11 Dec · DHL Group · Two staff accounts hacked; operations unaffected | fw_dhl | T |
| 7 | Deals and moves · 7–11 Dec · Korean Air · Leases two converted 777-300 freighters for late 2027 | fw_korean | T |
| 7 | Fuel · The first fuel-surcharge cut. Nippon Cargo Airlines plans to cut its long-haul fuel surcharge from ¥177 to ¥149 per kg from 16 December, based on late-November fuel prices. IATA's monitor shows jet fuel up 1.6% in its latest weekly reading, to $144.61 a barrel, after five weeks of falls. | ls_hitech, iata_fuel | P + T |
| 7 | Why it matters: Ask airlines and their agents for the same cut on Cairo lanes from mid-December. | — | A |
| 7 | Tile · 192 kt AI-related air cargo in October, a record (+62%) | acn_ai | T |
| 7 | Tile · $716m airline funds blocked, 99.7% in Africa and the Middle East | iata_funds | P |
| 7 | Tile · 6 Feb Lunar New Year, 11 days earlier than in 2026 | acn_2027 | T |
| 7 | Tile · 73.3m km extra flown around closed Mideast airspace, Mar–Oct | iata_km | P |
| 8 | From 1 January, an Israeli port call could cost a ship the Strait of Hormuz. Iran's Persian Gulf Strait Authority, the body Tehran set up in May to issue Hormuz transit permits, announced that from 1 January any vessel of any flag that calls at an Israeli port will be barred from the strait for 24 months, Marine Insight reports. The existing ban on ships linked to Israel by cargo, ownership or charter stays. It has not said how it would identify such ships or enforce the rule; Israel and the US had not commented. Tehran says the strait “stays shut” until the US lifts its blockade and sanctions, EnterpriseAM reports. In Israel, the Knesset voted 58–50 on 10 December to install a government led by former army chief Gadi Eisenkot, ending Benjamin Netanyahu's premiership, EnterpriseAM reports. Egypt's foreign minister used his first call with the new foreign minister, Yair Lapid, to press for aid access to Gaza and early reconstruction. | mi_pgsa, eam_shut, eam_cal | T + R |
| 8 | Why it matters: This is an East Med issue: many feeders and tankers call Port Said, Damietta, Alexandria, Haifa and Ashdod on the same rotation. If owners split Israel-calling ships from Gulf-trading ones, space on mixed services could tighten. Ask carriers now whether the ships on your Egypt–Gulf services call Israel. Gaza reconstruction, if it starts, would run through Egyptian ports and roads. | — | A |
| 8 | Policy tracker · as of 14 December · Iran: Hormuz ban on ships calling at Israel · Announced; enforcement unclear · 1 Jan 2027 | mi_pgsa | T + R |
| 8 | Policy tracker · as of 14 December · US “overcapacity” tariffs (14 + Mexico) · Proposed; Mexico found 11 Dec · 5 Jan / 25 Jan | fr_301_cn, ustr_mex | P |
| 8 | Policy tracker · as of 14 December · US port fees on Chinese ships · Suspended; no extension found · 9 Jan 2027 | fr_portfee, fr_list | P |
| 8 | Policy tracker · as of 14 December · China's countermeasures on US goods · Suspended; no change verified · 10 Jan 2027 | gc_truce | T |
| 8 | Policy tracker · as of 14 December · EU ban on Russian LNG (long-term contracts) · Takes effect · 1 Jan 2027 | gc_yamal | T |
| 8 | Policy tracker · as of 14 December · EU CBAM in Norway & Iceland · Agreed; platform signed 7 Dec · 1 Jan / 1 Feb | taxud_no | P |
| 8 | Policy tracker · as of 14 December · EU carbon-market (ETS) reform · No deal; Parliament vote delayed · Jan–Feb 2027 | eam_sk, hsn_ets | T |
| 8 | Policy tracker · as of 14 December · US export controls on Syria · Eased for most goods · in force 8 Dec | fr_syria | P |
| 8 | USTR found on 11 December that Mexico's “structural excess capacity” burdens US commerce, the 15th such finding, and will propose action “at a future date”. Ambassador Greer wrote that there is “significant space” to settle the issues by negotiation. US container imports hit a record 2.41m TEU in October as retailers front-load. A Federal Register search to 14 December found no change to the 14 published proposals and no notice naming Egypt. | ustr_mex, ustr_oped, gc_nrf, fr_list | P + T |
| 8 | Timeline of key dates (each date cited elsewhere in the issue) | — | A |
| 9 | Chart · Gulf energy exports recover: Crude · Nov 93; Crude · Dec 98; Products · Nov 54; Products · Dec 62; LNG · Nov 47; LNG · Dec 57. Goldman's note of 11 December, via Bloomberg. It warns strikes on export facilities could reduce exports. | gc_goldman | T |
| 9 | Tile · 2.5m b/d IEA's 2027 oil surplus, cut from 3.8m | gc_iea | T |
| 9 | Tile · < $85 Brent on 11 December, lowest since August | gc_iea | T |
| 9 | Tile · 82 ships Russia claims to have struck since early November | splash_82 | T + R |
| 9 | Tile · ~46 LNG carriers via Suez to move Yamal cargoes to Asia | gc_yamal | T |
| 9 | Tile · ~4,500 ships through Hormuz under US protection, period not given | gc_centcom | T + R |
| 9 | Tile · 166 ships turned back by the US blockade since July; 7 disabled | gc_centcom | T + R |
| 9 | Washington · More transits, no more escorts. US Energy Secretary Chris Wright confirmed the US wants more tankers through Hormuz: “It does take more ships.” Treasury Secretary Bessent said “Iran has no oil on the water” as Treasury sanctioned a network it says tried to break the blockade, and blocked two tankers. A day earlier OFAC removed eight tankers from its list in an administrative review. | gc_wright, gc_bessent, gc_delist | T + R |
| 9 | Why it matters: The list moves both ways: re-screen ships and counterparties on every Gulf fixture, not just new ones. | — | A |
| 9 | Red Sea · Saudi ports in the line of fire. The Saudi-led coalition said a Houthi ballistic missile hit the marine pier at Farasan port on 5 December, with limited damage, and announced a “decisive military response”. A projectile damaged Riyadh's Kingdom Tower on 9 December, injuring 13, Reuters reports. We found no report of damage at Jeddah, or of a carrier suspending Jeddah calls. | an_farasan, zw_kingdom | T + R |
| 9 | Why it matters: A confirmed hit on a Saudi Red Sea port makes the threat to Jeddah, Sokhna's main relay partner, more concrete. Keep war-risk clauses and a Port Said alternative. | — | A |
| 9 | Black Sea · Russia threatens to take the sea war “global”. Russia's chief of general staff claimed strikes on 82 ships and 156 Ukrainian port targets since early November, and President Putin threatened retaliation against shipping “as far away as the Far East”, Splash reports; both are claims by a party to the conflict. | splash_82, splash_putin | T + R |
| 9 | Why it matters: Black Sea war-risk cover for wheat and steel will stay expensive and patchy. | — | A |
| 9 | Energy · The EU's Russian LNG ban starts on 1 January. Yamal LNG delivered its 200th EU cargo of the year on 8 December. From January, keeping winter volumes moving to Asia could need about 46 conventional carriers via Suez or 61 via the Cape, an analysis cited by gCaptain estimates. | gc_yamal | T |
| 9 | Why it matters: More winter LNG transits through Suez would bring business, and sanctions checks, to Egyptian agents. | — | A |
| 9 | Rules · Syria opens; the EU's carbon reform stalls. The US moved Syria to a lighter export-control group from 8 December: most ordinary goods with US content no longer need a licence. EU states failed to agree the ETS reform after Italy, Romania and Greece objected, EnterpriseAM reports citing the FT; Parliament's vote slipped to January or February. | fr_syria, eam_sk, hsn_ets, taxud_no | P + T |
| 9 | Why it matters: Syria-bound cargo via Damietta, which ONE will feed from February, needs fewer US licences, but sanctions screening still applies. | — | A |
| 10 | Fuel up 10%, three weeks early. The Petroleum Ministry raised fuel prices by 9–10% in the early hours of 10 December, Reuters reports, before a freeze that was due to run to the end of the year. Diesel rose EGP 2 to EGP 22.50 a litre; 80-, 92- and 95-octane petrol now cost EGP 22.75, 24.50 and 26.50. The ministry cited dearer crude and a weaker pound; the pricing committee next meets at the end of March. From 16 December a separate decree sets gas for industry at $14 per mmbtu for cement, $8.75 for steel, non-nitrogen fertilisers and petrochemicals, and $7.75 for other industries. Annual urban inflation rose to 14.3% in November from 12.7%, above every forecast in a Reuters poll and before the fuel rise, EnterpriseAM reports from official data; core inflation also reached 14.3%. On 11 December the IMF Board approved the final reviews of Egypt's programme, releasing about $2.3bn four days before it expires; the IMF warned that “an escalation of regional conflicts could disrupt trade and investment”. | zw_fuel, eam_gas, eam_cpi, eam_imf | T |
| 10 | Why it matters: Diesel is the biggest cost in Egyptian trucking: expect port–Cairo and Sokhna–industrial-zone road rates to be re-quoted. Cement, steel and fertiliser exporters face new gas costs from 16 December, which can move ex-works prices and loading programmes. | — | A |
| 10 | Chart · Inflation jumps before the fuel rise: Oct 12.7; Nov 14.3; Core Oct 13.1; Core Nov 14.3. Headline, then core. Monthly prices rose 1.7%, the fastest since March; food led. December will include the fuel rise. | eam_gas, eam_cpi | T |
| 10 | Tile · $2.3bn IMF's final release; programme ends 15 Dec | eam_imf | T |
| 10 | Tile · 17 Dec CBE rate meeting; overnight deposit rate 20% | eam_cal, eam_gas | T |
| 10 | Tile · $57.57bn net international reserves, end-November, a record | eam_nir | T |
| 10 | Tile · ~54.10 EGP per USD (Reuters conversion; no CBE rate readable) | zw_fuel | T |
| 10 | **17–20 Dec:** Handling Expo, MacTech and Airtech, EIEC. | eam_cal | T |
| 10 | **9–12 Jan:** Afro Plast, EIEC. | eam_cal | T |
| 10 | **1–3 Feb:** Agri Expo, CICC. | eam_cal | T |
| 10 | The US Federal Reserve raised rates by a quarter point on 9 December. Egypt's net reserves reached a record $57.57bn at the end of November. The CBE's Monetary Policy Committee meets on Thursday 17 December, with inflation above forecast and the fuel rise still to come. | eam_fed, eam_nir, eam_cal | T |
| 10 | The government moved the launch of its 2027–2030 economic transformation programme from 12 to 24 December. The IMF expects inflation of about 15% by the end of 2026, and Deutsche Bank raised its December forecast to about 15%. | zw_netp, eam_imf, eam_gas | T |
| 10 | **Transit cargo:** cargo from any country can transit Egyptian ports without an ACID number until 8 December 2027, if importer and exporter are both foreign and the final destination is outside Egypt. | eam_acid | T |
| 10 | **Nafeza:** importers will “soon” track sea cargo live, from the export port to the start of clearance; no launch date yet. | eam_naf | T |
| 10 | **Valuation:** a non-final court ruling threw out about EGP 1bn of customs claims that added foreign royalties to raw-material values. | eam_roy | T |
| 10 | **Forwarding deal:** the deadline for AGL's offer for Egytrans Nosco is 21 December. | eam_agl | T |
| 10 | **Fertiliser gas:** nitrogen-fertiliser makers agreed to pay 50% more for gas under a 45-day deal from 16 November, which runs to about 31 December (our arithmetic). | eam_fert | T |
| 11 | Sokhna · A new port, and tyre makers for Europe. President Sisi inaugurated the upgraded Sokhna port and its Red Sea Container Terminal on 7 December, with a rail link to the high-speed line inside the port. Two days later, contracts worth about $1.4bn were signed in the zone, led by Sailun's $1bn plant for up to 24m tyres a year. Reuters notes that making tyres there can avoid the EU's new anti-subsidy duties on Chinese tyres. | pres_sok, zw_scz | T |
| 11 | Why it matters: Expect machinery imports first, then steady tyre export boxes from Sokhna to Europe. Rules-of-origin papers will matter. | — | A |
| 11 | Damietta · A Syria feeder, and a Beirut link for Alexandria. ONE will connect Syria to its Far East–Med MD1 service through a Damietta–Latakia feeder from early February. The US eased export controls on Syria from 8 December (page 9). Alexandria's port authority reviewed a draft cooperation agreement with the port of Beirut. | cn_one_syria, fr_syria, cn_alex | P + T |
| 11 | Why it matters: Damietta gains a transshipment role for Syria, and possibly new Levant slots for Egyptian exporters. | — | A |
| 11 | Red Sea · More Jeddah capacity, more of the same ships. Heung-A and Sinokor join ONE on a weekly China–Jeddah–Sokhna loop of eight ships of about 7,000 TEU, now sold by six companies; Container News warns that six marketers “do not offer six independent operational alternatives”. Maersk's new Blue Nile service links India with Jeddah from 6 January, with no Egyptian call. Saudi ports handled 23% more boxes in November while transshipment fell 11.8%. | cn_srx, cn_beyond, cn_bluenile, eam_mawani | T |
| 11 | Why it matters: When splitting Asia–Sokhna bookings across carriers for resilience, check they are not on the same ship. | — | A |
| 11 | Energy · A $28bn fuel and gas bill. The Petroleum Minister said securing fuel and gas cost $28bn this year, against about $18bn without the regional crisis. Nigeria's Dangote Group plans a 700,000 barrel-a-day refinery in Egypt, with no site, cost or timeline given. | eam_sk, zw_dangote | T |
| 11 | Why it matters: Energy imports are the main drain on dollars, which links fuel prices, the pound and import financing. | — | A |
| 11 | Trade · Energy drives the import bill. Imports rose 21.2% in September to $10.6bn, led by natural gas (+87.6%), while exports rose 5.6% to $5.3bn, CAPMAS figures show. Chemical and fertiliser exports have passed $11bn this year (+33%). The trade ministry is due to publish 2026 export figures by the end of December. | zw_trade, zw_chem, zw_mach | T |
| 11 | Why it matters: Import growth is energy, not general cargo: container import volumes are not rising as fast as the headline bill. | — | A |
| 11 | Road & rail · Trucks, platforms and a line to Sudan. Five Egyptian consortia are competing to study the Egypt–Sudan rail link, with a choice “weeks” away. Truck sales rose 26% in January–September, imported trucks by 83%. Digital freight platform Winch targets 15,000 trips a month by the end of 2027, citing higher fuel and operating costs. | eam_sudan, eam_trucks, zw_winch | T |
| 11 | Why it matters: Digital platforms help with spot domestic capacity as fuel rises; check their insurance and liability terms. | — | A |
| 11 | EU carbon · Brussels debates wider relay relief. EnterpriseAM reported that from 10 December the EU treats Damietta and Abu Qir as transshipment hubs for its carbon scheme. On 7 December the European Parliament's environment committee backed a wider exemption for hub calls where more than 60% of unloaded boxes are transshipment, port groups say; EU ports and the NGO T&E warn it favours hub-and-spoke routings. It is a committee position, and the plenary vote has slipped to January or February. | eam_ets1, feport, hsn_ets | T |
| 11 | Why it matters: Nothing changes on bills yet. For Europe cargo relayed at Damietta or Abu Qir, ask each carrier for its ETS line on sailings after 10 December. | — | A |
| 11 | Industry · A heavy-lift plot on the North Coast. Italy's Irem signed a 15-year agreement with the Alexandria Port Authority for about 200,000 m² at Gargoub, west of Marsa Matrouh, for pipeline systems, heavy steel structures and the re-export of metal units. | eam_garg | T |
| 11 | Why it matters: A new site for project and heavy-lift cargo on the western coast. | — | A |
| 12 | Between now and the middle of January, several lines on a typical import or export bill change: ocean surcharges, local diesel, industrial gas, the pound, and new rules at Hormuz and in the US. These are the dates in this issue that change what you pay. Each carrier's or authority's own notice is wh | — | A |
| 12 | Toolkit · 10 Dec: Diesel up EGP 2 to EGP 22.50 a litre (ask: Your haulier's fuel basis, and when a new road rate applies) | — | A |
| 12 | Toolkit · 14–15 Dec: Maersk Med surcharge $2,000 per 40ft; MSC East Med tariff $7,500 (ask: Which date counts, and the surcharges on top, in writing) | — | A |
| 12 | Toolkit · 16 Dec: New gas prices for industry ($7.75–14 per mmbtu) (ask: Suppliers' ex-works price validity) | — | A |
| 12 | Toolkit · 17 Dec: Central Bank rate decision (ask: How long a pound quote stays valid) | — | A |
| 12 | Toolkit · 1 Jan: Iran's Hormuz ban on ships that call at Israel (announced) (ask: Whether the ship on your Gulf service calls Israel) | — | A |
| 12 | Toolkit · 5 Jan: US rule: foreign importers of record need CTPAT or a validated broker (ask: Your US broker's CTPAT status, before you ship DDP) | — | A |
| 12 | Sources: Reuters (fuel), Container News (Maersk, MSC), EnterpriseAM (gas, CBE), Marine Insight (Iran), The Loadstar (US rule). | zw_fuel, cn_maersk_pss, cn_msc_fak, eam_gas, eam_cal, mi_pgsa, ls_cbp | T + R |
| 12 | Benchmark Asia–Egypt quotes against $5,800–7,000 per 40ft spot (Drewry, Xeneta, Freightos), dated 8–10 December. | — | A |
| 12 | Load before 14–15 December where you can, and before the Lunar New Year sailings. | — | A |
| 12 | Ask whether each booking sails via Suez or the Cape: transit times differ by one to two weeks. | — | A |
| 12 | Keep pound-priced quotes short around 17 December. | — | A |
| 12 | Cement, steel and fertiliser: re-price for new gas costs from 16 December. | — | A |
| 12 | To the UK: ask EgyptAir Cargo about the Cardiff freighter for produce. | — | A |
| 12 | To the EU via a relay: ask for the ETS line on sailings after 10 December. | — | A |
| 12 | To the US on DDP terms: confirm a CTPAT-validated broker before 5 January. | — | A |
| 12 | Re-quote road legs for the diesel rise, with the fuel basis stated. | — | A |
| 12 | Use the ACID transit waiver for Gulf and East Africa land-bridge offers. | — | A |
| 12 | Check whether Gulf-service ships call Israel before 1 January. | — | A |
| 12 | Answer the royalty question on every value declaration. | — | A |
| 12 | Tell us origin, destination, commodity, volume and timing, and we will come back with an all-in quote that names every line above, with its routing, validity and the date each charge applies. | — | A |
| 12 | **inquiry@rockit.com.eg** · +20 2 2690 7601 · rockit-transport.com | — | A |
| 12 | Offices in Cairo, Alexandria, Ain Sokhna, Port Said and Damietta. | — | A |
| 13 | The next eight weeks · 14 Dec · Maersk Med PSS $2,000; CMA CGM N. Europe PSS · Asia–Egypt cost | cn_maersk_pss, cn_cma_pss | T |
| 13 | The next eight weeks · 15 Dec · MSC East Med FAK $7,500; IMF programme expires · Rates; the pound | cn_msc_fak, eam_cal | T |
| 13 | The next eight weeks · 16 Dec · New industrial gas prices take effect · Export ex-works prices | eam_gas | T |
| 13 | The next eight weeks · 17 Dec · CBE Monetary Policy Committee · Rates and the pound | eam_cal | T |
| 13 | The next eight weeks · 17–20 Dec · Handling Expo, MacTech, Airtech, Cairo · Warehouse and handling kit | eam_cal | T |
| 13 | The next eight weeks · 21 Dec · AGL tender-offer deadline for Egytrans Nosco · MSC enters Egyptian forwarding | eam_agl | T |
| 13 | The next eight weeks · 24 Dec · 2027–2030 economic programme unveiled · Policy after the IMF | zw_netp, eam_cal | T |
| 13 | The next eight weeks · 30 Dec · EU Deforestation Regulation applies · Wood, coffee, cocoa exports | maersk_eu | T |
| 13 | The next eight weeks · 31 Dec · MSC mid-December FAK expires at the latest · January Asia–Med rate due | cn_msc_fak | T |
| 13 | The next eight weeks · 1 Jan 2027 · Iran's Israel-call ban; EU Russian LNG ban; min. wage EGP 8,500 · Gulf services; local costs | mi_pgsa, gc_yamal, eam_cal | T + R |
| 13 | The next eight weeks · 5 Jan 2027 · US tariff hearing requests due; CBP importer rule · US trade | fr_301_cn, ls_cbp | P + T |
| 13 | The next eight weeks · 6 Jan 2027 · Maersk Blue Nile India–Jeddah first sailing · Red Sea relay options | cn_bluenile | T |
| 13 | The next eight weeks · 9–10 Jan 2027 · US port-fee pause and China's truce end · Transpacific surcharge risk | fr_portfee, gc_truce | P + T |
| 13 | The next eight weeks · Mid-Jan 2027 · Gemini's Suez switch complete · Asia–Europe transit times | maersk_ap | T |
| 13 | The next eight weeks · 25 Jan 2027 · USTR tariff hearings begin · Final US rates may follow | fr_301_cn | P |
| 13 | The next eight weeks · Late Jan 2027 · Premier FE4 returns via Suez · More Suez capacity | cn_fe4 | T |
| 13 | The next eight weeks · 1 Feb 2027 · EU CBAM central platform opens · Carbon border paperwork | taxud_no | P |
| 13 | The next eight weeks · Early Feb 2027 · ONE's Damietta–Latakia feeder starts · Syria via Damietta | cn_one_syria | T |
| 13 | The next eight weeks · 6–8 Feb 2027 · Lunar New Year; Ramadan expected (moon sighting) · Blank sailings; demand | ls_spot, cn_blanks, eam_ramadan | T |

## Not verified, and how the edition handles each

- **Suez Canal Authority figures for December.** suezcanal.gov.eg sat behind a Cloudflare block on every page this week. The edition uses Drewry's weekly container count instead, and says on page 4 that we could not read the Canal Authority's site. ONE's intention to return comes via Container News, which cites Egypt's State Information Service.
- **Official CBE or bank USD/EGP rate.** cbe.org.eg sits behind a web firewall. The edition uses the Reuters conversion rate of 54.10 (10 December) and labels it "Reuters conversion; no CBE rate readable". Not used: the aggregator mid-rate of 54.24 and the second Reuters conversion of 53.96.
- **IMF press release.** imf.org was refused. The Board's approval and the $2.3bn figure rest on EnterpriseAM quoting the IMF statement, and are attributed to it.
- **Iran's ban on ships that call at Israel.** The PGSA's own post was not read. The edition attributes the ban to Iran's strait authority as reported by Marine Insight, calls it "announced", and says enforcement is unclear.
- **The Knesset vote and the new Israeli government.** EnterpriseAM was the only readable source; the wire syndicators were refused. Attributed to EnterpriseAM.
- **Russia's "82 ships" claim and Putin's threat.** Read only in Splash RSS excerpts, because the article pages are behind Cloudflare. Both are reported as claims by a party to the conflict.
- **EU carbon-market reform.** The failure to agree is EnterpriseAM citing the FT; Consilium and EUR-Lex were refused. Attributed.
- **Carrier ETS charges on Damietta and Abu Qir relays since 10 December.** Not found on any readable page. The briefing letter says so, and the EU carbon brief attributes the listing to EnterpriseAM's report of 1 December.
- **Freightos FBX13 weekly level.** The Freightos text gives $6,824, which duplicates its USWC figure; Container News gives $6,663. Neither is printed. The edition uses only the daily ">$7,000" and the percentage changes.
- **Xeneta week-on-week changes.** Xeneta's stated changes do not reconcile with last week's published levels. The edition quotes current levels and Xeneta's own stated changes, and does not compute week-on-week moves across the two releases.
- **MSC North Europe FAK.** The Loadstar gives $5,800 from 16 December and Container News $5,600 from 15 December. The table note on page 3 gives both, attributed.
- **Hapag-Lloyd's Q1 2027 fuel surcharge and any carrier's 1 January Asia–Med rate.** Not found on any readable page; the carrier sites were refused or unreachable. Reported as not found.
- **Cause of the Sidi Kerir pause (30 Nov–10 Dec).** Bloomberg gives none. The edition says so and does not attribute it to the Houthis.
- **Nave Andromeda fatality.** Not separately reported. The IMO register's tally of 27 deaths is used.
- **Damage at Jeddah port.** None found; page 9 says so.
- **WorldACD weeks 49–50 and new TAC commentary.** Nothing on reachable hosts. Week 48 and the November figures are used, both read via STAT Times and Air Cargo News.
- **Customs circular number for the ACID transit waiver.** It appeared in a search snippet only and is not printed. The waiver is reported as EnterpriseAM's account of the Customs Authority statement.

## Removed or cut (and why)

- **Cut to fit pages 14–15.** The first build cited 124 sources against about 108 that fit. These were removed with their text:
  - SCFI tile (`cn_indices`)
  - São Paulo air rate tile (`ls_gru`)
  - Boeing 777F backlog and Cathay ONE Record table rows (`st_777`, `acn_cathay`)
  - project44 AI-headcount brief (`ls_p44`)
  - IATA DAWB/CEIV brief (`acn_dawb`, `acn_ceiv`)
  - WTO barometer brief (`wto_baro`)
  - Constanta drones (`gc_constanta`)
  - WoodMac windfall (`gc_woodmac`)
  - Gulf central banks (`hsn_gcc`)
  - the duplicate Sokhna and SCZone sources (`dne_sokhna`, `eam_scz`)
  - Arkas Med Africa (`cn_arkas`)
  - the Splash duplicate of the PGSA ban (`splash_pgsa`)
  - EnterpriseAM MENA+ on Faisaliah Tower (`eam_mp_houthi`)
  - CIMEX3 Khor Fakkan (`cn_cimex3`)
  - Iran's "non-compliant" list size (`gc_expand`)
  - the Sokhna phosphate plant (`eam_phos`)
- **Moved.** The EU ETS review brief moved from page 5 to page 11, where it sits with the Damietta and Abu Qir listing.
- **Corrected after the factual re-check:**
  - page 7, Rockit's read: "every 2027 outlook we read says…" became "the 2027 outlooks we read point to lower rates…";
  - page 10, deposit-rate tile: its source is now EnterpriseAM's 13 December report, which gives the 20% rate;
  - page 11, EU carbon: the 10 December listing is now attributed as EnterpriseAM's report.
- **Not used:**
  - the EU's 22nd Russia sanctions package (snippets only; check Consilium on 14 December)
  - the US House vote on the Iran war (one Reuters sentence)
  - Red Sea traffic-recovery figures (refused hosts)
  - EgyptAir Cairo–Haikou–Dubai (aeroroutes.com)
  - the DNE "USD 37bn" Sokhna headline (not in the article body)
  - Dangote site details (none given)

## Follow-ups from Voyage 004

The briefing letter on page 2 reports back on last week's four follow-ups:
- the IMF: the Board approved on 11 December and released about $2.3bn;
- the 14–15 December increases: they take effect this week, and the market is already close to them;
- the first EU carbon charges on Damietta and Abu Qir relays: no carrier figure on any readable page;
- Hapag-Lloyd's 2027 fuel surcharge: still not found.

## Brand and build checks

- **Logo.** The vector `brand/rockit-logo.svg` is on the light cover, the back page and every footer. The web cover, the 4:3 cover and the carousel slides use the owner's logo on white or paper. There is no dark panel behind the logo.
- **Gold.** The `gold-swoosh` gradient is used on rules, chart bars, timeline markers and the back-page bar. Small gold text on light surfaces uses #8a6514.
- **Overflow check.** The final `render_edition.js` run reported no overflow, with spare space on every page. Every page PNG was reviewed. Fixed during review:
  - overflow on pages 2, 4, 5, 7, 8, 9, 13 and 15;
  - title wraps on pages 4 and 8, which were caused by long labels;
  - colliding chart axis labels on pages 5 and 10;
  - the 24 Dec timeline line crossing the 16 Dec label;
  - empty space on pages 5, 9 and 10, filled with verified tiles and text.
- **Web assets.** 8 charts, the timeline, the 4:3 cover and 8 carousel slides were rendered and reviewed.
