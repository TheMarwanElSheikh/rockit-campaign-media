# Audit: The Rockit Manifest, Voyage 006 (full edition, dated 21 December 2026)

**Method.** Four research desks covered 14 to 21 December 2026, with pages published on 22 December flagged: ocean; air and logistics; geopolitics; and Egypt and the region. The Federal Register was searched to 22 December. The Sunday staging task and the Monday release task reached the runner session only on Tuesday 22 December, so the edition was researched, built and staged on 22 December after the owner chose "Release 006 late". It keeps its Monday date and says on page 2 that it went out a day late.
- Every item was found from a publisher's index or by search, then read on the fetched page. Search snippets alone were never used.
- The notes are in `research/`, with URLs, dates, verbatim quotes and statuses.
- The edition cites 101 sources, listed on pages 14–15. Source ids map to `SOURCES` in `part_ocean_air.py`, `edition_geo.py` and `edition_content.py`.
- The table below is generated from `edition.json`. It has one row per cited block, tile, table row and checklist item, so every footnote in the PDF has a row here.

**Status key:**
- **P:** primary source read. That means an index publisher, regulator or intergovernmental body: Drewry, Xeneta, Freightos, IMO, IATA, USTR, the Federal Register, DG TAXUD or Ship & Bunker.
- **T:** trade or press report read.
- **R:** claim by a party to a conflict or by an official actor, reported as such.
- **A:** Rockit's advice or analysis, built on facts cited elsewhere in the issue.

Figures marked "our arithmetic", "our count" or "derived" are calculated from quoted numbers and are labelled so in the text.

## Claims by page

| Page | Claim | Source id(s) | Status |
|---|---|---|---|
| 1 | Cover story: January opens at $8,100. MSC's Far East–East Med tariff goes to $8,100 per 40ft on 1 January and CMA CGM's to $8,700, after Drewry's Shanghai–Genoa rate rose 15% to $6,670. The Suez Canal earned $373m in the first half of December, twice last year's figure. In Cairo, the Central Bank kept its deposit rate at 20%. | cn_msc_jan, cn_cma_jan, drewry, cn_sca, eam_mpc | P + T + R |
| 1 | Status · Suez Canal (Recovering): 726 transits on 1–15 Dec; revenue doubled on last year. | cn_sca | T + R |
| 1 | Status · Bab el-Mandeb (Attack): Tanker sunk off Djibouti, 16 Dec; attacker unconfirmed. | gc_lilac | T |
| 1 | Status · Saudi Red Sea ports (Under fire): Jazan pier hit 20 Dec; Houthis tell ships to leave. | zw_jazan, gc_rasisa | T + R |
| 1 | Status · Strait of Hormuz (Severe): 15 ships struck 12–18 Dec, a wartime high. | gc_high | T + R |
| 1 | Status · East Med & Israel calls (1 Jan rule): Iran's ban on ships that call at Israel stands as announced. | mi_pgsa | T + R |
| 1 | Number · $6,670 Shanghai → Genoa, 40ft (+15%) | drewry | P |
| 1 | Number · $8,100 MSC Far East → East Med, from 1 Jan | cn_msc_jan | T |
| 1 | Number · $373m Suez revenue, 1–15 Dec (+100.5%) | cn_sca | T + R |
| 1 | Number · 175 Gulf shipping incidents (IMO) | imo_me | P |
| 1 | Number · 20% CBE deposit rate, held 17 Dec | eam_mpc | T |
| 2 | Welcome to Voyage 006 of *The Rockit Manifest*, dated Monday 21 December and sent a day late; it covers pages we read up to 22 December. Last week we promised four follow-ups. The Central Bank: it held rates on 17 December. Asia–Med past $7,000: yes, at $7,406 on the Freightos index. Carriers and Iran's rule on ships that call at Israel: no carrier statement on any page we could read. Egypt's 2026 export figures: not yet published. | — | A |
| 2 | Every figure is footnoted to the page we read it on. Where a claim comes from one side of a conflict, we say so. *Why it matters* and *Rockit's read* are our analysis, kept apart from the reporting. — **The Rockit desk, Cairo** | — | A |
| 2 | **Ocean:** Drewry Shanghai–Genoa +15% to $6,670 per 40ft; the Freightos Asia–Med index at $7,406. Xeneta published no update. | drewry, baltic | P + T |
| 2 | **January:** MSC's Far East–East Med tariff goes to $8,100 per 40ft on 1 January, CMA CGM's to $8,700; both expire by 14 January. | cn_msc_jan, cn_cma_jan | T |
| 2 | **Suez:** 726 transits and $373m of revenue on 1–15 December, double last year; half of container crossings now use the canal. | cn_sca, ww_suez | T + R |
| 2 | **Red Sea:** a tanker was sunk off Djibouti on 16 December, attacker unconfirmed; the Houthis told ships to leave Saudi Red Sea ports. | gc_lilac, gc_rasisa | T + R |
| 2 | **Hormuz:** 15 ships struck on 12–18 December, the most of the war; war-risk cover is about 7% of a ship's value. | gc_high, gc_insure | T + R |
| 2 | **Air:** the peak is over, with volumes down 2% in a week; jet fuel fell 9.5%; EgyptAir Cargo launched Urumqi–Cairo. | acn_peak, iata_fuel, st_urc | P + T |
| 2 | **Egypt:** the Central Bank held its deposit rate at 20%; the pound averaged EGP 54.20 per dollar; the next meeting is 28 January. | eam_mpc | T |
| 2 | **Customs:** importers of licensed brands can now join the GOEIC register, with approval deemed after five business days. | zw_goeic, eam_0222 | T |
| 2 | **Importing from Asia?** For Ramadan stock, book by mid-January. Get the validity dates of any January quote in writing: the published tariffs expire on 14 January. | — | A |
| 2 | **Moving cargo inside Egypt?** Maersk will raise inland rates retroactively from 9 December. Ask every carrier and haulier for the new rate card, and keep accruals open. | — | A |
| 2 | **Exporting steel to the EU, or anything to Libya?** Agree who files actual carbon data before 1 January. For Libyan buyers, ask for cash in advance or a letter of credit confirmed outside Libya. | — | A |
| 2 | Small gold numbers after a sentence point to the numbered source list on pages 14–15. Spot indices are market averages, not quotations. Tariffs (FAK) are carriers' published base rates, before local charges. | — | A |
| 2 | Dashboard colours show cost to you: red costs you more, green costs you less, grey is context. | — | A |
| 2 | Tile · $4,609 Drewry WCI composite, per 40ft (▲ 6% w/w) | drewry | P |
| 2 | Tile · $6,670 Drewry Shanghai → Genoa, per 40ft (▲ 15% w/w) | drewry | P |
| 2 | Tile · $7,406 Freightos FBX13 Asia → Med, per 40ft (▲ $332 w/w) | baltic | T |
| 2 | Tile · $785.50 VLSFO per tonne, Global 20 Ports average (▼ $3.50 since 11 Dec) | sb_prices | P |
| 2 | Tile · $4.22/kg Worldwide air spot rate (WorldACD) (▲ 1% w/w · +37% y/y) | st_wk49 | T |
| 2 | Tile · 20% CBE overnight deposit rate, held on 17 December | eam_mpc | T |
| 2 | Tile · 726 Suez transits, 1–15 Dec, all ship types (▲ 36.7% y/y) | cn_sca | T + R |
| 2 | Tile · 54.20 EGP per USD, CBE average market rate (sell) | eam_mpc | T |
| 3 | Genoa jumps 15%, and January is already priced higher. Drewry's World Container Index rose 6% to $4,609 per 40ft on 17 December, its highest since July. Shanghai–Genoa, Drewry's closest proxy for Egypt's Mediterranean ports, rose 15% to $6,670 “following the implementation of carrier surcharges”; it is up 50% in four weeks (our arithmetic). Shanghai–Rotterdam also rose 15%, to $4,869. Because carriers “have announced higher FAK rates and PSS for January”, Drewry “expects rates to increase further in the coming weeks”. Freightos put Asia–Mediterranean rates up 6% to “more than $7,000” on 15 December, up 60% since mid-November; the Baltic Exchange's week-51 report gives $7,406. Freightos says the rises “may have been supported more by congestion and capacity reductions than demand increases so far”. Xeneta published no weekly update this week; its last Far East–Med reading is $6,246, from 10 December. | drewry, drewry_prev, freightos, baltic | P + T |
| 3 | Why it matters: MSC's January East Med tariff is about $1,400 above Drewry's Genoa reading and CMA CGM's about $2,000 above it (our arithmetic). Both expire by 14 January, so another revision is due just before the Lunar New Year cut-off. Get the validity dates of any quote in writing. | — | A |
| 3 | Chart · Market vs January tariff: Drewry · Shanghai → Genoa · 17 Dec 6670; FBX13 · Asia → Med · week 51 7406; MSC FAK · Far East → E. Med · 1–14 Jan 8100; CMA CGM FAK · Asia → E. Med · 1–14 Jan 8700. Spot = market averages. FAK = published base tariff; MSC's piracy-risk, Suez and carbon surcharges come on top. | drewry, baltic, cn_msc_jan, cn_cma_jan | P + T |
| 3 | Chart · Up 50% in four weeks: 19 Nov 4436; 26 Nov 4802; 3 Dec 5577; 10 Dec 5793; 17 Dec 6670. Genoa's premium over Rotterdam widened to $1,801 from $1,549 a week earlier (our arithmetic). | drewry, drewry_prev | P |
| 3 | Rate actions to Egypt and the Med · as announced · MSC · Far East → East Med · FAK · $5,900 / $8,100 · 1–14 Jan | cn_msc_jan | T |
| 3 | Rate actions to Egypt and the Med · as announced · CMA CGM · Asia → East Med · FAK · $7,000 / $8,700 · 1–14 Jan | cn_cma_jan | T |
| 3 | Rate actions to Egypt and the Med · as announced · CMA CGM · Asia → North Africa · FAK · $7,700 / $10,600 · 1–14 Jan | cn_cma_jan | T |
| 3 | Rate actions to Egypt and the Med · as announced · CMA CGM · India, Pakistan, Sri Lanka → Med · FAK increase · +$500 per container · 7 Jan | cn_cma_isc | T |
| 3 | Rate actions to Egypt and the Med · as announced · Hapag-Lloyd · India, Colombo, Chittagong → Europe, Med · Rate increase · +$1,000 per container · 15 Jan | cn_hl_isc | T |
| 3 | Rate actions to Egypt and the Med · as announced · Maersk · Far East → North Europe · Peak season surcharge · $1,000 / $2,000 · 1 Jan | cn_maersk_ne | T |
| 3 | Table note: As reported by Container News; carriers' own notices could not be read. MSC's rates include its January fuel surcharge. We found no January Asia–Med notice from Maersk, Hapag-Lloyd, ONE, Evergreen or COSCO. | — | A |
| 3 | Tile · $4,609 Drewry WCI composite, highest since July (▲ 6% w/w) | drewry | P |
| 3 | Tile · $4,869 Shanghai → Rotterdam, Drewry (▲ 15% w/w) | drewry | P |
| 3 | Tile · +60% China → Med spot since 1 October (North Europe +14%) | xen_out | P |
| 3 | Tile · $6,316 Shanghai → Los Angeles, Drewry (▼ 3% w/w) | drewry | P |
| 4 | Suez revenue doubles, then a tanker is sunk off Djibouti. The Suez Canal Authority's chairman said 726 ships transited on 1–15 December, 36.7% more than a year earlier, earning $373m (+100.5%), Container News reports. Windward's tracking shows container ships used Suez for 50% of their Suez-or-Cape crossings in the two weeks to 6 December, up from 29% in September. On 16 December a tanker was struck by a projectile about 33 nautical miles north-east of Djibouti; UKMTO reported “multiple casualties and the tanker being sunk”. Security firm Vanguard named it as the *Lilac*. Accounts of the missing differ. No one has claimed the attack. On 19 December the Houthis' spokesman urged shipping companies to “immediately evacuate their ships” from Saudi Red Sea ports. Ships waiting off Jeddah fell about 40%, Windward says, while the port kept working. | cn_sca, ww_suez, gc_lilac, gc_rasisa, mi_jeddah | T + R |
| 4 | Why it matters: One sinking does not reverse the canal's recovery, but it gives carriers and insurers a reason to slow it. Several China–Sokhna services call Jeddah first: check the war-risk and deviation clauses on those bookings, and ask each carrier whether a sailing goes via Suez or the Cape. | — | A |
| 4 | Chart · Half of crossings now use Suez: Sep 29; Oct 37; Nov 47; To 6 Dec 50. Windward's own counts. Most East Asian lines stayed on the Cape route. | ww_suez | T |
| 4 | Tile · 726 Suez transits, 1–15 Dec, all ship types (+36.7%) | cn_sca | T + R |
| 4 | Tile · $373m canal revenue, 1–15 Dec (+100.5% y/y) | cn_sca | T + R |
| 4 | Tile · ~11 days saved by a Suez passage against the Cape route | ww_suez | T |
| 4 | Tile · 19 ships at Jeddah anchorage on 15 Dec; normal is 25–38 | mi_jeddah | T |
| 4 | HMM and Yang Ming published 2027 networks routed via Suez, to start in April–May: Damietta is on five loops and Sokhna on two, and the carriers keep the option to re-route. Gemini's redesigned network follows Lunar New Year; its Egypt calls are not yet published. | cn_premier, maersk_gem | T |
| 4 | Fifteen ships were struck in the Gulf from 12 to 18 December, seven of them on 16 December, the most in one day this year, Orbital Risk Intelligence counts. The attacks reached Iraq's Basra loading area and waters off Saudi Arabia. Three more ships were hit on 20–21 December, one off Sohar in Oman. The IMO now lists 175 confirmed incidents and 30 seafarers killed. The naval centre JMIC keeps the threat level at SEVERE; UKMTO puts traffic about 80% below pre-war levels. | gc_high, gc_three, imo_me | P + T + R |
| 4 | Tile · 175 confirmed incidents in the region; 30 seafarers killed | imo_me | P |
| 4 | Tile · ~33 / day US-assisted transits, 17–19 Dec | gc_three | T |
| 4 | For containers, Xeneta says Jebel Ali's scheduled capacity is 97% below its pre-war level. In November ships waited on average 4.0 days at Fujairah, 4.4 at Sohar and 2.3 at Khor Fakkan. | xen_out, xen_srs | P |
| 4 | Why it matters Every UAE east-coast and Omani gateway that Egypt–Gulf cargo uses to avoid the Strait is now congested and inside the attack zone. Allow four days or more of port waiting, expect war-risk surcharges to rise in January, and keep the Saudi Red Sea landbridge as the alternative, with its own risk at Jeddah. | — | A |
| 5 | Capacity · The forecasts agree: too many ships in 2027. BIMCO expects the container fleet to grow 6.5–7.5% in 2027 while demand for ships falls 1–3%, because voyages shorten as lines return to Suez. The orderbook is a record 15.9m TEU, 46% of the fleet. Xeneta forecasts spot rates 30% below, and long-term rates 5% below, their third-quarter 2026 levels. | cn_bimco, xen_out | P + T |
| 5 | Why it matters: Expect lower but more volatile Asia–Egypt rates after Lunar New Year, with blank sailings rather than steady falls. | — | A |
| 5 | Chart · One Asia–Europe ship in 25 is on time: Global 22; Far East–Europe 4; Gemini 2; Premier 5. Gemini and Premier figures are for Far East–Europe; Gemini was at 53% in July. Average delay on the lane: 7.5 days. | xen_srs | P |
| 5 | Fuel · Fuel is flat, surcharges are not. VLSFO averaged $785.50 a tonne across Ship & Bunker's Global 20 Ports on 21 December, $3.50 less than on 11 December. Brent rose about $4 to $88.59 a barrel. MSC's fuel surcharge for January rises to $311 per TEU from $304, and ONE revises its emergency fuel surcharge from 15 January. | sb_prices, sb_prev, cn_msc_jan, cn_one_efs | P + T |
| 5 | Why it matters: Ask each carrier which fuel index and time lag its surcharge follows before you accept first-quarter levels. | — | A |
| 5 | Chart · What a tonne of fuel costs now: Global 20 Ports · 11 Dec 789.0; Global 20 Ports · 21 Dec 785.5; Fujairah 786.0; Singapore 775.5; Piraeus 738.0; Rotterdam 632.0. MGO averaged $1,203 per tonne on 21 December, down $10.50 since 11 December. | sb_prices, sb_prev | P |
| 5 | Lunar New Year · The real deadline is mid-January. Chinese New Year starts on 6 February. Freightos says the “real Chinese New Year deadline is mid-January”. Drewry expects 7% of East–West sailings to be cancelled between 21 December and 24 January, and counts one Asia–Europe blank sailing next week, down from three this week. | freightos, drewry_cst, drewry | P |
| 5 | Why it matters: For Ramadan stock, book Asian cargo by mid-January, at tariffs that expire on 14 January. | — | A |
| 5 | Contracts · Name the string, link to an index. Xeneta advises 2027 buyers to use index-linked contracts on big lanes and to name the service, because “a Cape routing adds about a week compared with Suez”. It quotes Hapag-Lloyd's chief executive: fixed twelve-month contracts “are not always the best solution”. Scheduled Suez transits are 8.8 days shorter than the Cape, but delays absorb most of the gain. | xen_con, xen_srs | P + T |
| 5 | Why it matters: Plan on sailed transit times, keep free time at destination, and cap mid-contract surcharges where you can. | — | A |
| 5 | Tile · 7% East–West sailings cancelled, 21 Dec–24 Jan | drewry_cst | P |
| 5 | Tile · 15.9m TEU container-ship orderbook, a record (46% of fleet) | cn_bimco | T |
| 5 | Tile · $785.50 VLSFO per tonne, Global 20 Ports (▼ $3.50 since 11 Dec) | sb_prices | P |
| 5 | Tile · −30% Xeneta's 2027 spot forecast vs Q3 2026 | xen_out | P |
| 6 | The peak is over. The prices are not.. WorldACD says the 2026 peak season “has come to an end”: volumes fell 2% in the week to 13 December, with every origin region down except North America. A week earlier the worldwide spot rate was $4.22 per kg, 37% above last year, and spot rates out of the Middle East and South Asia were 70% higher. For the full year WorldACD puts tonnage up 5% and rates up 24%, “driven by the crisis in the Arabian Gulf”. TAC Index's Baltic Air Freight Index rose 3.3% in the week to 14 December, Air Cargo News reports, while IATA's monitor shows jet fuel down 9.5% in a week to $130.86 a barrel, 18.5% below a month earlier. For 2027, Freightos expects air rates to “look much like 2026” while the Strait of Hormuz stays closed. | acn_peak, st_wk49, acn_wk49, acn_fuel, iata_fuel, fw_freightos | P + T |
| 6 | Why it matters: Fuel is almost a fifth cheaper than a month ago and all-in rates are still rising. Ask airlines and their agents for fuel-surcharge cuts on Cairo lanes now. WorldACD warns it “may be premature” to budget for lower rates in 2027. | — | A |
| 6 | EgyptAir Cargo has launched a regular cargo service between Urumqi and Cairo, STAT Times reports from an announcement by China's ambassador; the start date, aircraft and frequency have not been disclosed. My Freighter began weekly Cairo–Liège freighter flights this month. | st_urc, acn_myf | T |
| 6 | Chart · What a kilo costs to fly: Japan → US 8.99; Asia Pacific → US 8.21; Asia Pacific → Europe 5.42; Worldwide 4.22. Asia Pacific–Europe fell 1% in the week, its first fall since August; tonnage on the lane was 19% below last year. | st_wk49, acn_wk49 | T |
| 6 | Tile · −2% air volumes, week to 13 Dec, week on week | acn_peak | T |
| 6 | Tile · +70% spot rates from the Middle East and South Asia, y/y (▲ costs more) | st_wk49 | T |
| 6 | Tile · $130.86 jet fuel per barrel, global average (▼ 9.5% w/w) | iata_fuel, acn_fuel | P + T |
| 6 | Tile · +24% air cargo rates, full-year 2026 (tonnage +5%) | acn_peak | T |
| 6 | Lunar New Year (6 February), Ramadan, expected two days later, and Valentine's Day fall together for the first time since the mid-1990s, The Loadstar reports. Importers restocking from Asia and flower exporters will want the same space. | ls_triple | T |
| 6 | US imports · Brokers go to court over the 5 January rule. The US customs brokers' association has asked the trade court to block the rule that foreign importers of record must be CTPAT members or use a validated broker from 5 January; more than 70 trade groups want it delayed to 31 July. More than 500 validation applications are pending. Separately, a trade-court order of 18 December could open more than $30bn of tariff refunds to importers who never sued. | fw_cbp, fw_ieepa | T |
| 6 | Why it matters: Do not count on the court: exporters selling to the US on delivered (DDP) terms should confirm a validated broker before 5 January. | — | A |
| 6 | E-commerce · Europe's parcel freighters keep leaving. Brussels Airport's cargo rose 9.3% in November to 75,477 tonnes, with Africa growing on the export side. Europe's e-commerce imports by air were still 39% below June's level in October, Rotate data shows. | acn_bru | T |
| 6 | Why it matters: Fewer e-commerce freighters leaves more room at the hubs Egyptian exporters use. Use it when negotiating first-quarter rates. | — | A |
| 7 | Three things matter for our customers. The booking deadline for Lunar New Year is mid-January, and this year it is also the deadline for Ramadan stock. The US importer rule still starts on 5 January unless a court stops it. And a digital forwarder once valued at $2.1bn ran out of money: ask who holds your cargo, and your cash. | — | A |
| 7 | Forwarders · A $2.1bn digital forwarder files for insolvency. Berlin's Forto, which raised more than $590m, filed for insolvency on 16 December; operations continue for now. A source told FreightWaves its net revenue was about $10m a year against $60m of operating costs. | fw_forto | T |
| 7 | Why it matters: A booking platform is not a balance sheet. Check any new provider's payment terms and who issues the bill of lading. | — | A |
| 7 | Trade deals · India gets duty-free air access to the EU. The EU and India signed their free trade agreement on 16 December. Consultancy Aevean calculates that the duty-free share of India's air exports to the EU rises from 29% to 91% when it takes effect, expected in 2027. | acn_euin | T |
| 7 | Why it matters: Indian apparel, textiles and pharma compete with Egypt's in Europe: the tariff edge narrows from 2027. | — | A |
| 7 | Africa · A weekly freighter for Kenya's growers. DHL Global Forwarding runs a weekly Nairobi–Liège freighter with about 100 tonnes a flight for flowers and produce. | acn_nbo | T |
| 7 | Why it matters: Kenyan produce now lands at the same Belgian gateway as Cairo's new freighter, before Valentine's Day. | — | A |
| 7 | Deals and moves · 14–21 Dec · Kuehne+Nagel · Buys Danish road group Freja: 1,200 staff, $820.5m sales | fw_freja | T |
| 7 | Deals and moves · 14–21 Dec · UPS · Orders eight 777Fs and twelve 777-8Fs, from 2028 | acn_ups | T |
| 7 | Deals and moves · 14–21 Dec · DSV · Long-term charter of an Air Atlanta 747-400 freighter | acn_dsv | T |
| 7 | Deals and moves · 14–21 Dec · ANA Cargo · Suspected cyber attack halts domestic cargo acceptance | acn_ana | T |
| 7 | Deals and moves · 14–21 Dec · DHL (EAT Leipzig) · Pilots hold a 12-hour warning strike, 17–18 Dec | acn_eat | T |
| 7 | Gulf hubs · Emirates adds freighters while Dubai's cargo shrinks. Emirates SkyCargo's freighter network grew from just over 40 destinations in March to 68, with 21 freighters, including a new Dubai–Casablanca–Paris rotation. Dubai International's cargo fell nearly a quarter in January–September, EnterpriseAM reports, and analysts cite UAE import yields 60–80% higher since the war began. | acn_ek, eam_uae | T |
| 7 | Why it matters: Gulf carriers will be hunting transit cargo in 2027, including Asia–North Africa. Ask for quotes via Dubai as well as direct. | — | A |
| 7 | 2027 outlook · More air capacity than demand. On a Flexport webinar, Xeneta forecast air capacity growing 3–5% in 2027 against demand of 2–4%, and consultancy Aevean 5–7% against 3–5%. Aevean said capacity grew just under 2.5% this year because the Gulf conflict cut flying hours. Data-centre cargo rose from about 4% of air tonnage in 2025 to nearly 7% in 2026. | st_cap27 | T |
| 7 | Why it matters: Tender air freight in the first quarter with index-linked clauses, not fixed twelve-month rates. | — | A |
| 7 | Tile · $2.1bn Forto's last valuation, before insolvency on 16 Dec | fw_forto | T |
| 7 | Tile · 91% of India → EU air trade duty-free under the new deal (29% now) | acn_euin | T |
| 7 | Tile · 68 Emirates SkyCargo freighter destinations (just over 40 in March) | acn_ek | T |
| 7 | Tile · >$30bn US tariff refunds a court order could open to non-litigants | fw_ieepa | T |
| 8 | Talks without negotiations, and a blockade that both sides are tightening. US Central Command said on 20 December that its forces have turned back 174 commercial ships and disabled seven trying to break the blockade of Iran, and let 122 through on humanitarian grounds, Marine Insight reports. Secretary of State Marco Rubio said energy shipments through Hormuz are about 80% restored. Iran's security council secretary Mohsen Rezaei told state television on 14 December that Tehran had issued its first orders to strike US ships that come within an unspecified distance, Reuters reported via EnterpriseAM. Qatar's prime minister said on 17 December that Doha is still mediating towards a “comprehensive deal”. Iran's foreign minister said messages have been exchanged but there are no “serious negotiations”. We found no new statement on Iran's rule that ships calling at Israeli ports lose Hormuz access for 24 months from 1 January: it stands as announced. President Sisi held his first call with Israel's new prime minister, Gadi Eisenkot, and Gaza's new police recruits will train in Egypt. | mi_blockade, eam_mp16, eam_mp18, mi_pgsa, eam_22 | T + R |
| 8 | Why it matters: Plan the first quarter on no ceasefire. Ask carriers now whether the ships on your Egypt–Gulf services call Israel, because the 1 January rule has not been withdrawn. Gaza stabilisation is being organised from Egypt: aid and reconstruction cargo, when it comes, will move through Sinai, El Arish and Port Said. | — | A |
| 8 | Policy tracker · as of 22 December · Iran: Hormuz ban on ships calling at Israel · Announced; no update found · 1 Jan 2027 | mi_pgsa | T + R |
| 8 | Policy tracker · as of 22 December · EU ban on all Russian LNG · Takes effect · 1 Jan 2027 | gc_lngban | T |
| 8 | Policy tracker · as of 22 December · EU CBAM: Egyptian iron and steel defaults · Revised; mark-up doubles to 20% · 1 Jan / 1 Feb | eam_22 | T |
| 8 | Policy tracker · as of 22 December · US “overcapacity” tariffs (14 + Mexico) · Mexico finding published 16 Dec · 5 Jan / 25 Jan | fr_301_cn, fr_mex | P |
| 8 | Policy tracker · as of 22 December · US Section 232 probe: batteries · Comments open · 6 Jan 2027 | fr_batt | P |
| 8 | Policy tracker · as of 22 December · US port fees on Chinese ships · Suspended; no extension found · 9 Jan 2027 | fr_portfee, fr_list | P |
| 8 | Policy tracker · as of 22 December · China's countermeasures on US goods · Suspended; no change verified · 10 Jan 2027 | gc_truce | T |
| 8 | Policy tracker · as of 22 December · EU waste-export ban · Egypt cleared for ferrous scrap only · 21 May 2027 | eam_scrap | T |
| 8 | At the G20 summit on 14–15 December, USTR says the US concluded trade deals with India, which committed to buy $500bn of US goods over five years, and with Vietnam. Presidents Trump and Xi met for the fourth time this year. But a Federal Register search to 22 December found no extension of the pause on US port fees for Chinese ships, which ends on 9 January, and no notice naming Egypt. | ustr_india, ustr_g20, fr_list | P |
| 8 | Sources: EnterpriseAM, Marine Insight, gCaptain, Federal Register, The Loadstar, Air Cargo News and others (pp. 14–15). | eam_0222, cn_msc_jan, cn_cma_jan, mi_pgsa, eam_22, fw_cbp, fr_portfee, gc_truce, fr_301_cn, eam_mpc, ls_triple | P + T + R |
| 9 | Chart · The Gulf's worst four days: 1–4 March 12; 10–13 October 11; 13–16 December 14. Orbital's counts, via gCaptain. Seven ships were struck on 16 December alone, the most in one day this year. Orbital attributes the attacks to Iran; UKMTO names no attacker. | gc_high | T + R |
| 9 | Tile · ~7% of hull value: Hormuz war-risk premium, from about 5% | gc_insure | T |
| 9 | Tile · 174 ships turned back by the US blockade; 7 disabled | mi_blockade | T + R |
| 9 | Tile · ~23m b/d Middle East oil shipments, early December, near pre-war | gc_insure | T |
| 9 | Tile · 11 of 12 operable Qatari LNG trains active on 14 December | gc_qatar | T |
| 9 | Tile · 245 tankers found broadcasting false positions, Jan 2025–Mar 2026 | gc_skytruth | T |
| 9 | Tile · 8.48m b/d Russian crude output in November, lowest since 2003 | gc_rusoil | T |
| 9 | Insurance · War-risk cover costs more, and Basra joins the list. War-risk premiums for a Hormuz transit have risen to about 7% of a ship's value from about 5%, broker McGill and Partners told Bloomberg; the wartime peak was 10%. Drones hit tankers loading near Basra on 15, 16 and 20 December, Iraqi officials told Reuters; Iraq did not name an attacker. | gc_insure, gc_basra, eam_mp18 | T + R |
| 9 | Why it matters: Charterers pass premiums on. Expect dearer delivered Gulf and Iraqi crude, products and LNG in January. | — | A |
| 9 | Sanctions · Lists move both ways, and reach Egyptian banks. The US lifted sanctions on nine tankers and six companies on 18 December, after eight tankers a week earlier, and is studying how sanctioned tankers could be sold back into legitimate trade, Bloomberg reports. The National Bank of Egypt has taken over Banque Misr's five UAE branches, which the US Treasury had proposed cutting off from dollar clearing over alleged Iran links. | gc_babylon, gc_unlock, eam_nbe | T |
| 9 | Why it matters: Screen ships per fixture, not per quarter. If you pay through Gulf branches, check the correspondent route. | — | A |
| 9 | Black Sea · Drones hit three ships at the Danube mouth. Drones struck a tanker, a cargo ship and a container ship near Romania's Sulina channel on 18 December; the tanker's Turkish master was killed. Romania's president blamed Russia, which denies targeting NATO countries. About 18 ships have been struck off Romania and Bulgaria since October. | mi_sulina, gc_sulina | T + R |
| 9 | Why it matters: This is the shuttle route behind Egypt's wheat imports. Black Sea war-risk cover and grain freight stay elevated. | — | A |
| 9 | Energy · The EU's Russian LNG ban starts on 1 January. Russian LNG still meets about 7% of EU gas needs, Bloomberg reports, and the ban now covers long-term contracts too. The EU has re-listed three LNG carriers, barred from its ports since 18 December. | gc_lngban, gc_relist | T |
| 9 | Why it matters: Russian LNG rerouted to Asia may transit Suez: agents and bunker suppliers should screen every call. | — | A |
| 9 | EU rules · New carbon values for Egyptian steel. The Commission has revised its CBAM default values for iron and steel from Egypt, applying from 1 January, EnterpriseAM reports; the mark-up on defaults doubles to 20% in 2027. The template for producers to report actual emissions was published on 18 December. Egypt may keep importing EU ferrous scrap after May 2027, but not copper or aluminium scrap. | eam_22, taxud_tpl, eam_scrap | P + T |
| 9 | Why it matters: Steel exporters: agree with EU buyers now who files actual emissions data, or pay on defaults. | — | A |
| 10 | The Central Bank holds at 20%. The Central Bank's Monetary Policy Committee left its overnight deposit rate at 20% and its lending rate at 21% on 17 December. Four of the six local analysts polled by EnterpriseAM had expected a one-point rise. The bank said October's rise keeps policy tight enough while the fuel increase feeds through. It expects December inflation to rise and to start falling in the first quarter of 2027. The Central Bank's average market rate was EGP 54.20 per dollar on 17 December, against 56.09 on 29 October, EnterpriseAM reports from the bank's data. The IMF programme expired on 15 December. The African Development Bank approved a $500m concessional loan, and the government's 2027–2030 economic programme is due on 24 December. | eam_mpc, eam_afdb, eam_0222 | T |
| 10 | Why it matters: Pound financing costs stay where they are until at least 28 January. December's inflation figure, the first to include the fuel rise, comes out in January: keep pound quotes short until then. | — | A |
| 10 | Chart · Where Egypt's imports come from: China 19.1; United States 15.4; Saudi Arabia 9.6; Russia 6.7; Germany 4.4. Imports from the G20 rose 26.1% to $78.3bn; exports to it rose 17.7% to $20.6bn. | zw_g20 | T |
| 10 | Tile · 20% overnight deposit rate; lending rate 21% | eam_mpc | T |
| 10 | Tile · 28 Jan next rate meeting (27 Jan if the 28th is a holiday) | eam_mpc | T |
| 10 | Tile · 54.20 EGP per USD, CBE average market rate (sell) | eam_mpc | T |
| 10 | Tile · $500m African Development Bank budget-support loan | eam_afdb | T |
| 10 | **24 Dec:** the 2027–2030 economic programme is unveiled. | eam_0222 | T |
| 10 | **31 Dec:** last day to apply to settle a pending tax dispute. | zw_eta | T |
| 10 | **1 Jan:** private-sector minimum wage rises to EGP 8,500. | eam_0222 | T |
| 10 | **7 Jan:** Coptic Christmas, a Thursday. | eam_0222 | T |
| 10 | Ministerial Decree 559 of 2026 opens GOEIC's register of foreign suppliers to companies licensed to use someone else's trademark, alongside factories and brand owners. Goods for trade are released only if they come from a registered source. Registration now takes effect on filing unless GOEIC issues a reasoned rejection within five business days, and suppliers can file through Egyptian embassies and consulates. | zw_goeic, eam_0222 | T |
| 10 | **Truck loads (draft):** 13.5 tonnes an axle, 5% over free, then EGP 35 per extra tonne up to 30% over, and fines beyond. Officials say the draft is not final; no start date. | eam_axle | T |
| 10 | **EU scrap:** Egypt may keep importing EU iron and steel scrap after the EU's waste-export ban of 21 May 2027, but not copper or aluminium scrap. | eam_scrap | T |
| 10 | **Bulk cargo:** revised IMSBC Code schedules become mandatory on 1 January; check moisture certificates for mineral cargoes. | zw_imsbc | T |
| 10 | **Forwarding deal:** MSC's logistics arm AGL filed its offer for Egytrans Nosco at EGP 12.25 a share, with a 75% minimum; the board will call a delisting vote. | eam_agl, eam_0222 | T |
| 11 | Inland · Maersk raises Egyptian inland rates, backdated. After the fuel price rise, Maersk will revise its inland transport rates in Egypt, Container News reports. Spot shipments moved since 9 December will be charged retroactively through a surcharge, and contract rates adjusted from the same date. No percentage has been given. | cn_inland | T |
| 11 | Why it matters: Invoices for moves already made will be revised upward. Hold accruals open and ask for the new rate card in writing. | — | A |
| 11 | Sokhna · A terminal with 1.7m TEU, and more factories. Sokhna's Red Sea Container Terminal has first-phase capacity of 1.7m TEU a year, Euronews reports, and Egyptian ports handled 11.1m TEU in 2025 (+24.3%), 6.7m of it transit. The Suez Canal zone says it has contracted $18.43bn of projects since July 2022. India's CLN Energy will start a $50m battery plant at Sokhna in March. | en_ports, zw_scz, eam_cln | T |
| 11 | Why it matters: New plants mean machinery imports first. Transit is about 60% of Egypt's boxes (our arithmetic), so volumes follow the Suez recovery. | — | A |
| 11 | Red Sea · Seven sellers, one ship. KMTC is taking slots on the weekly Shanghai–Ningbo–Nansha–Jeddah–Sokhna loop of eight ships of about 7,000 TEU, which seven companies now sell (our count). Yang Ming joins a second China–Jeddah–Aqaba–Sokhna loop in January. CU Lines starts a Sokhna–Alexandria–Turkey feeder. | cn_kmtc, cn_ym, cn_cul | T |
| 11 | Why it matters: Splitting Asia–Sokhna bookings across carriers is not a backup if both are on the same ship. Ask for the vessel name. | — | A |
| 11 | Med ports · Port Said gains a call, Damietta loses one. CMA CGM's Europe–India EPIC service adds a westbound call at Port Said. From late December MSC's Med–US East Coast loop no longer calls Damietta. Premier's 2027 network would bring Damietta five mainline calls from April–May (page 4). | cn_epic, cn_emusa, cn_premier | T |
| 11 | Why it matters: Exporters to the US east coast via Damietta should check their January routing with MSC now. | — | A |
| 11 | Saudi ports · Jazan is hit; Jeddah gets a new China–Egypt loop. A projectile hit a pier at Jazan port on 20 December, killing one worker; Saudi officials said operations were not affected, Reuters reports. Saudi ports announced a Red Sea Express service of 7,000 TEU linking Jeddah with China and Egypt; the Egyptian port is not named. | zw_jazan, zw_rsx | T + R |
| 11 | Why it matters: Jeddah is Sokhna's main relay partner. Keep war-risk clauses, and a Port Said alternative. | — | A |
| 11 | Safaga · A container terminal for Upper Egypt. Safaga 2, run by AD Ports' Noatum under a 30-year concession, is designed for up to 450,000 TEU and 5m tonnes of dry bulk a year, EnterpriseAM reports; the Transport Ministry has set aside EGP 2.5bn for Red Sea port upgrades. No opening date was given. | eam_saf | T |
| 11 | Why it matters: A shorter route to the Gulf for Upper Egypt's exporters than trucking to Sokhna, once it opens. | — | A |
| 11 | Trade · Imports cost 20 times exports, by the box. Egypt's trade with G20 countries rose 24.2% to $98.9bn in January–October, CAPMAS says; farm exports reached about $11.5bn in 2026. Booking platform Ocean-Rate found a 40ft offered at $9,178 from Ningbo to Damietta and $465 from Alexandria to Rotterdam on 12–13 December; these are its own online searches, not an index. | zw_g20, zw_agri, or_egypt | T |
| 11 | Why it matters: Cheap backhaul space is an opening for exporters to Europe while the imbalance lasts. | — | A |
| 11 | Libya · Letters of credit under strain. The US Federal Reserve has suspended dollar transfers with Libya's central bank, Reuters reports; a Libyan official said the bank “will be unable to cover” letters of credit. The dinar fell to almost 12 per dollar on the unofficial market, from 9 in October. | zw_libya | T |
| 11 | Why it matters: Exporters by road through Salloum or by sea to Benghazi and Misrata: ask for cash in advance or a letter of credit confirmed outside Libya. | — | A |
| 12 | Between now and the middle of January, several lines on a typical import or export bill change: ocean tariffs, inland haulage, carbon paperwork for the EU, and rules at Hormuz and in the US. These are the dates in this issue that change what you pay. Each carrier's or authority's own notice is what counts. | — | A |
| 12 | Sources: Container News (Maersk, MSC, CMA CGM, Hapag-Lloyd, ONE), EnterpriseAM (CBAM), Marine Insight (Iran), FreightWaves (US rule). | cn_inland, cn_msc_jan, cn_cma_jan, eam_22, mi_pgsa, fw_cbp, cn_hl_isc, cn_one_efs | T + R |
| 12 | Benchmark Asia–Egypt quotes against $6,700–7,400 per 40ft spot (Drewry, Freightos), dated 17–18 December, and $8,100–8,700 tariffs from 1 January. | — | A |
| 12 | Book Ramadan stock from Asia by mid-January. | — | A |
| 12 | Ask whether each booking sails via Suez or the Cape, and for the vessel name. | — | A |
| 12 | Licensed-brand importers: check the new GOEIC register route for held shipments. | — | A |
| 12 | Steel to the EU: agree the emissions data route before 1 January. | — | A |
| 12 | To Libya: cash in advance, or a letter of credit confirmed outside Libya. | — | A |
| 12 | To the US on DDP terms: confirm a CTPAT-validated broker before 5 January. | — | A |
| 12 | Produce by air: ask about Cairo–Liège and Cairo–Cardiff freighters before Valentine's week. | — | A |
| 12 | Re-quote inland legs; state the fuel basis and who pays any overload fee. | — | A |
| 12 | Check whether Gulf-service ships call Israel before 1 January. | — | A |
| 12 | Re-screen tankers and counterparties per fixture: sanctions lists moved both ways this week. | — | A |
| 12 | Ask airlines for fuel-surcharge cuts: jet fuel is 18.5% below a month ago. | — | A |
| 12 | Tell us origin, destination, commodity, volume and timing, and we will come back with an all-in quote that names every line above, with its routing, validity and the date each charge applies. | — | A |
| 12 | **inquiry@rockit.com.eg** · +20 2 2690 7601 · rockit-transport.com | — | A |
| 12 | Offices in Cairo, Alexandria, Ain Sokhna, Port Said and Damietta. | — | A |
| 13 | The next eight weeks · 24 Dec · 2027–2030 economic programme unveiled · Policy after the IMF | eam_0222 | T |
| 13 | The next eight weeks · 31 Dec · Tax-dispute settlement deadline; last Russian LNG to the EU · Tax; gas prices | zw_eta, gc_lngban | T |
| 13 | The next eight weeks · 1 Jan 2027 · MSC and CMA CGM Med tariffs; Maersk N. Europe PSS · Asia–Egypt cost | cn_msc_jan, cn_cma_jan, cn_maersk_ne | T |
| 13 | The next eight weeks · 1 Jan 2027 · Iran's Israel-call ban; EU Russian LNG ban; CBAM steel values · Gulf services; EU steel | mi_pgsa, gc_lngban, eam_22 | T + R |
| 13 | The next eight weeks · 1 Jan 2027 · IMSBC bulk-cargo rules; minimum wage EGP 8,500 · Bulk exports; local costs | zw_imsbc, eam_0222 | T |
| 13 | The next eight weeks · 5 Jan 2027 · US importer rule; tariff hearing requests due · US trade | fw_cbp, fr_301_cn | P + T |
| 13 | The next eight weeks · 7 Jan 2027 · Coptic Christmas; CMA CGM India–Med +$500 · Working days; India cargo | eam_0222, cn_cma_isc | T |
| 13 | The next eight weeks · 9–10 Jan 2027 · US port-fee pause and China's truce end · Transpacific surcharge risk | fr_portfee, gc_truce | P + T |
| 13 | The next eight weeks · 14 Jan 2027 · January Med tariffs expire at the latest · Next Asia–Med rate due | cn_msc_jan, cn_cma_jan | T |
| 13 | The next eight weeks · 15 Jan 2027 · Hapag-Lloyd India +$1,000; ONE fuel surcharge · India and Asia cargo | cn_hl_isc, cn_one_efs | T |
| 13 | The next eight weeks · Mid-Jan 2027 · Effective Lunar New Year booking cut-off · Ramadan stock | freightos | P |
| 13 | The next eight weeks · January 2027 · Egypt's December inflation; Yang Ming joins a Sokhna loop · The pound; Red Sea options | eam_mpc, cn_ym | T |
| 13 | The next eight weeks · 25 Jan 2027 · USTR tariff hearings begin · Final US rates may follow | fr_301_cn | P |
| 13 | The next eight weeks · 28 Jan 2027 · CBE Monetary Policy Committee · Rates and the pound | eam_mpc | T |
| 13 | The next eight weeks · 1 Feb 2027 · EU CBAM certificate sales start · Carbon cost on EU steel | eam_22 | T |
| 13 | The next eight weeks · 6–8 Feb 2027 · Lunar New Year; Ramadan expected (moon sighting) · Blank sailings; demand | freightos, ls_triple | P + T |
| 13 | The next eight weeks · After 6 Feb · Gemini's redesigned network phases in · Port Said, Damietta calls | maersk_gem | T |
| 13 | The next eight weeks · Apr–May 2027 · Premier Alliance's 2027 network · Damietta and Sokhna calls | cn_premier | T |

## Not verified, and how the edition handles each

- **Xeneta weekly rates.** Xeneta published no weekly update after 11 December. Page 3 says so and gives the 10 December Far East–Med figure (,246) with its date; no Xeneta figure is shown as current.
- **The Loadstar.** Every article page returned a Cloudflare challenge this week. Only one Loadstar item is cited (the holiday overlap, page 6), from the publisher's own RSS excerpt, and its source line says "feed excerpt". Sea-Intelligence's 2027 blank-sailing analysis, the Braemar charter index and Ceva's Suez warning were read only as excerpts and are not printed.
- **Suez Canal Authority figures.** suezcanal.gov.eg is still blocked. The 1–15 December figures are the chairman's, as reported by Container News (and by Arab Finance via Zawya, which matches). Attributed on pages 1, 2 and 4.
- **CBE exchange rate.** cbe.org.eg is still blocked. EGP 54.20 is EnterpriseAM quoting the bank's data for 17 December, and is labelled so. The aggregator rate of 53.93 (22 December) is not printed.
- **The *Lilac*.** The attacker is unconfirmed, the counts of missing crew differ (four to seven), and Djibouti's port authority described the ship as burning and drifting, not sunk. The edition quotes UKMTO's wording, says accounts differ, and does not attribute the attack to anyone.
- **Houthi claims of hits on Jeddah port.** Unconfirmed; not printed. The Jazan pier hit is printed as Saudi officials' account via Reuters.
- **Attribution of the Gulf attacks.** Orbital attributes them to Iran; UKMTO names no attacker. The chart note on page 9 says so. Iran's mine claims are not printed.
- **Iran's 1 January rule on ships that call at Israel.** No new statement found. Printed as "announced; no update found", from Marine Insight's 12 December report.
- **China–Houthi safe-passage arrangement.** Anonymous Western officials via Bloomberg; denied by China. Not printed.
- **Berlin E4-R4 meeting outcome and the EU's 22nd sanctions package in full.** Official pages were refused. Not printed, except the re-listing of three LNG carriers (gCaptain).
- **CBAM default values for Egyptian steel.** The Commission's amendment is reported by EnterpriseAM; the Official Journal text and the values themselves were not read. Attributed, and no value is printed.
- **GOEIC Decree 559 of 2026.** Read as Arab Finance's and EnterpriseAM's accounts of the ministry statement; the Gazette text was not read.
- **Truck axle-load rules.** A draft only. Printed as "(draft)", with "not final; no start date".
- **Maersk's Egyptian inland rates.** Container News reports the retroactive date (9 December) but no percentage. Printed as such. Reuters dated the fuel rise to 10 December (Voyage 005); the edition does not restate the date.
- **Which Egyptian port the Red Sea Express calls.** Not named by Saudi Ports. Page 11 says so.
- **EgyptAir Cargo's Urumqi–Cairo service.** One trade report of a diplomatic announcement; page 6 says the start date, aircraft and frequency are not disclosed. The reported Cairo–Haikou–Dubai freighter is still unverified and not printed.
- **Ocean-Rate's Egypt prices.** A booking platform's press release about its own online searches. Printed with that description, "not an index".
- **Forto's revenue figures.** One anonymous source via FreightWaves; attributed.
- **SCFI of 18 December, WorldACD week 51, IATA November cargo data, Egypt's 2026 export figures, an SCA 2027 rebate circular, the Coptic Christmas holiday decree.** Not found on any readable page. Not printed (page 2 says the export figures are not yet published).

## Removed or cut (and why)

- **Cut to fit pages 14–15 and the page frames.** The first build cited 117 sources against about 108 that fit. These were removed with their text:
  - the SCA's \.4bn forecast for 2026 (`cn_sca64`) and Hapag-Lloyd's end-March Suez target (`platts`)
  - Xeneta's 74% Red Sea capacity tile (`xen_red`)
  - Maersk's Far East–Oman surcharge (`cn_maersk_oman`) and MSC's North Africa tariff row
  - CMA CGM's 15–31 December tariff comparison (`cn_cma_dec`)
  - Sea-Intelligence's October Asia reliability (`cn_si_asia`)
  - Royal Air Maroc's Beijing–Casablanca volumes (`acn_ram`)
  - the WTO panel on Brazil (`wto_dsb`) and the EU–Türkiye trusted-trader agreement (`taxud_tr`)
  - the Berlin meeting and IMO safety committee brief (`gc_berlin`, `imo_msc`)
  - Reuters' and the weekly recap's duplicate reports of the rate decision (`zw_mpc`, `eam_wk`)
  - Egypt's LNG deferrals (`eam_lng`), the ZIM takeover (`gc_zim`) and the second *Lilac* report (`mi_lilac`)
- **Not used:** Safaga–Duba ferry growth, the Russian Industrial Zone site studies, TAINLA's chemicals plant, Gargoub planning, the Iraq and DR Congo corridor items, US–China crude talks, the MARAD tanker policy, UPS/NCA fleet detail beyond the table.

## Follow-ups from Voyage 005

The briefing letter on page 2 reports back on last week's four follow-ups:
- the CBE's 17 December decision: rates held;
- Asia–Med past \,000: yes, \,406 on the Freightos index (Baltic Exchange, week 51);
- carriers' response to Iran's rule on ships that call at Israel: no carrier statement on any readable page;
- Egypt's 2026 export figures: not yet published.

## Brand and build checks

- **Logo.** The vector `brand/rockit-logo.svg` is on the light cover, the back page and every footer. The web cover, the 4:3 cover, the carousel slides and the eight story frames use the owner's logo on white, paper or cream. There is no dark panel behind the logo.
- **Gold.** The `gold-swoosh` gradient is used on rules, chart bars, timeline markers and the back-page bar. Small gold text on light surfaces uses #8a6514.
- **Overflow check.** The final `render_edition.js` run reported no overflow. Every page PNG was reviewed. Fixed during review:
  - overflow on pages 3, 4, 6, 7, 9, 10, 11, 13, 14 and 15;
  - a two-line page title on page 4 and two wrapped contents lines on the cover, caused by long labels;
  - empty space above the reliability chart on page 5 and in the right column of page 7.
- **Web assets.** 8 charts, the timeline, the 4:3 cover, 8 carousel slides and 8 story frames (1080×1920, made with `tools/make_stories.py`) were rendered and reviewed.
