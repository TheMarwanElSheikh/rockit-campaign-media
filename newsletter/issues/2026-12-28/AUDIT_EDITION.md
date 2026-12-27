# Audit: The Rockit Manifest, Voyage 007 (full edition, dated 28 December 2026)

**Method.** Four research desks covered 22 to 27 December 2026: ocean; air and logistics; geopolitics; and Egypt and the region. The Federal Register was searched to its 29 December public-inspection listings. Staging began on Saturday 27 December, a day early, because the owner had confirmed the issue number and the Sunday task has arrived late in recent weeks.
- Every item was found from a publisher's index or by search, then read on the fetched page. Search snippets alone were never used.
- The notes are in `research/`, with URLs, dates, verbatim quotes and statuses.
- The edition cites 97 sources, listed on pages 14–15. Source ids map to `SOURCES` in `part_ocean_air.py`, `edition_geo.py` and `edition_content.py`.
- The table below is generated from `edition.json`. It has one row per cited block, tile, table row and checklist item, so every footnote in the PDF has a row here. Analysis rows (status A) are listed too.
- One conflict between desks was resolved by re-reading the source: the air desk reported the US–China truce extended to 10 July 2027; the geopolitics desk found no Federal Register extension of the port-fee pause. The Supply Chain Dive article of 23 December was fetched again on 27 December and confirms the extension as an announcement by the US Treasury Secretary, with both sides still to "issue relevant announcements". The edition prints both facts (pages 7, 8 and 13).

**Status key:**
- **P:** primary source read. That means an index publisher, regulator or intergovernmental body: Drewry, Xeneta, Freightos, the Ningbo Shipping Exchange, IMO, IATA, the Federal Register, DG TAXUD or Ship & Bunker.
- **T:** trade or press report read.
- **R:** claim by a party to a conflict or by an official actor, reported as such.
- **A:** Rockit's advice or analysis, built on facts cited elsewhere in the issue.

Figures marked "our arithmetic" or "derived" are calculated from quoted numbers and are labelled so in the text.

## Claims by page

| Page | Claim | Source id(s) | Status |
|---|---|---|---|
| 1 | Cover story: The canal raises its price. From 15 March container ships pay a 17% surcharge on their canal dues and loaded tankers 47%. Freightos' Asia–Mediterranean index rose 4% to $7,311 per 40ft, and January tariffs of $8,100 and more start on Friday. The government's 2027–2030 programme targets 6.8% growth with no new taxes. | eam_sca, fw_fbx, cn_msc_jan, eam_netp | T + R |
| 1 | Status · Suez Canal (Dearer): Surcharges rise on 15 March; container ships to 17%. | eam_sca | T + R |
| 1 | Status · Saudi Red Sea ports (Under fire): Jazan pier and a tanker at berth hit on 20 Dec. | mi_jazan, sab_jazan | T + R |
| 1 | Status · Strait of Hormuz (Severe): 13 ships attacked 14–20 Dec, a weekly record. | hsn_record | T + R |
| 1 | Status · Gulf of Oman gateways (Exposed): Maersk ship hit by debris off Khor Fakkan, 22 Dec. | sab_maersk | T |
| 1 | Status · East Med & Israel calls (1 Jan rule): Iran's ban is due on Friday; no enforcement detail. | mi_pgsa | T + R |
| 1 | Number · 17% Suez surcharge on container ships, from 15 Mar | eam_sca | T + R |
| 1 | Number · $7,311 Asia → Med, 40ft, Freightos (+4%) | fw_fbx | T |
| 1 | Number · $8,100 MSC Far East → East Med, from 1 Jan | cn_msc_jan | T |
| 1 | Number · 184 Gulf shipping incidents (IMO) | imo_me | P |
| 1 | Number · 6.8% Egypt's growth target for FY2029/30 | eam_netp | T + R |
| 2 | Suez: canal surcharges rise on 15 March: container ships to 17% of transit dues, loaded crude and product tankers to 47%. | eam_sca | T + R |
| 2 | Ocean: Freightos' Asia–Med index rose 4% to $7,311 per 40ft, its high for the year. Drewry and Xeneta published nothing new. | fw_fbx, drewry, xen_news | P + T |
| 2 | January: East Med tariffs of $8,100 (MSC) and $8,700 (CMA CGM) per 40ft start on Friday and expire by 14 January. | cn_msc_jan, cn_cma_jan | T |
| 2 | Red Sea: a pier at Jazan port and a tanker at a nearby terminal were hit on 20 December; one worker was killed. | mi_jazan, sab_jazan | T + R |
| 2 | Gulf: a record 13 ships were attacked on 14–20 December; a Maersk container ship was hit by debris off Khor Fakkan. | hsn_record, sab_maersk | T + R |
| 2 | Air: jet fuel fell 5.1% to $124.24 a barrel; no weekly rate data was published over Christmas. | iata_fuel, acn_data | P + T |
| 2 | Egypt: the 2027–2030 programme targets 6.8% growth with no new taxes; no fuel price rise in January; the pound is near 53.98. | eam_netp, eam_fx | T + R |
| 2 | Customs: the Cabinet approved licensed centres for transit goods; Parliament debates the bill today, 28 December. | eam_sca | T + R |
| 2 | Importing from Asia? Spot is $800 to $1,400 below the tariffs that start on Friday, and some forwarders say demand has peaked. Ask for the 15 January level in writing before you commit past 14 January. | (no new fact) | A |
| 2 | Paying people or hauliers in Egypt? The minimum wage rises 21% and social insurance contributions go up on 1 January. Expect depots and truckers to reprice; fuel is held until at least the end of March. | (no new fact) | A |
| 2 | Exporting? Farm exporters by air: check whether the freight rebate still applies after 31 December. To the US on delivered terms: agree with your broker which importer status it declares from 5 January. | (no new fact) | A |
| 2 | How to read this issue: (analysis or house text) | (no new fact) | A |
| 2 | Tile · $7,311 Freightos FBX13 Asia → Med, per 40ft ▲ 4% w/w (23 Dec update) | fw_fbx | T |
| 2 | Tile · $6,670 Drewry Shanghai → Genoa, per 40ft no new reading (17 Dec) | drewry | P |
| 2 | Tile · $794.00 VLSFO per tonne, Global 20 Ports average ▲ $8.50 since 21 Dec (25 Dec) | sb_prices | P |
| 2 | Tile · $124.24 Jet fuel per barrel, global average (IATA) ▼ 5.1% w/w (read 27 Dec) | iata_fuel | P |
| 2 | Tile · 17% Suez surcharge on container ships from 15 March ▲ 5 points (SCA via EnterpriseAM) | eam_sca | T + R |
| 2 | Tile · 184 Confirmed shipping incidents, Hormuz and the Middle East ▲ 9 since 21 Dec (IMO, 26 Dec) | imo_me | P |
| 2 | Tile · 53.98 EGP per USD, CBE rate (sell) 54.20 on 17 Dec (EnterpriseAM, 27 Dec) | eam_fx, eam_mpc | T |
| 2 | Tile · 20% CBE overnight deposit rate; next meeting 28 January (held 17 Dec) | eam_mpc | T |
| 3 | Lead: Asia–Med reaches its high for the year, at a slower climb. Only one benchmark published over Christmas. It rose 4%, and the first forwarders say demand has peaked. The January tariffs still start on Friday. Freightos' weekly Asia–Mediterranean index rose 4% to $7,311 per 40ft in the update it published on 23 December. The lane is up 70%, more than $3,000, since early November, and hit its highest level of the year on 21 December, FreightWaves reports. Freightos says rates are “now supported by pre-LNY demand”, with the Mediterranean “possibly also helped by a higher rate of blanked sailings”. It adds that “some forwarders are already seeing signs that the pre-holiday demand is past its peak”, while carriers expecting more volume in early January “have announced increases of $1,000/FEU or more”. Drewry published no index for 24 December, so Shanghai–Genoa stands at $6,670, from 17 December. Xeneta has published no weekly update since 11 December. | freightos, fw_fbx, drewry, xen_news | P + T |
| 3 | Why it matters: The East Med tariffs that start on 1 January sit about $800 (MSC) and $1,400 (CMA CGM) above the Freightos index (our arithmetic). If demand has peaked, the mid-January round may be softer. Avoid committing volume at the 1 January tariff beyond its 14 January expiry. | (no new fact) | A |
| 3 | Chart · Market vs January tariff (US$ per 40ft · Asia → Egypt / East Med): Drewry · Shanghai → Genoa · 17 Dec 6670; FBX13 · Asia → Med · 23 Dec update 7311; MSC FAK · Far East → E. Med · 1–14 Jan 8100; CMA CGM FAK · Asia → E. Med · 1–14 Jan 8700. Spot = market averages on different dates. FAK = published base tariff, as reported on 17–18 December; surcharges come on top. | drewry, fw_fbx, cn_msc_jan, cn_cma_jan | P + T |
| 3 | Chart · The Red Sea leg rises, the Med leg stalls (Ningbo index (NCFI) · change in the week to 18 Dec): Red Sea 6.37; Middle East 2.4; Europe 1.94; North Africa 0.54; West Med 0.31; East Med 0.17. Index points from Ningbo, surcharges included; not dollar rates. The composite rose 2.37% to 2,611.45. | ncfi | P |
| 3 | Table · Rate actions in force from January · as announced: MSC / Far East → East Med / FAK / $5,900 / $8,100 / 1–14 Jan | cn_msc_jan | T |
| 3 | Table · Rate actions in force from January · as announced: CMA CGM / Asia → East Med / FAK / $7,000 / $8,700 / 1–14 Jan | cn_cma_jan | T |
| 3 | Table · Rate actions in force from January · as announced: CMA CGM / Asia → North Africa / FAK / $7,700 / $10,600 / 1–14 Jan | cn_cma_jan | T |
| 3 | Table · Rate actions in force from January · as announced: Maersk / Far East → North Europe / Peak season surcharge / $1,000 / $2,000 / 1 Jan | cn_maersk_ne | T |
| 3 | Table · Rate actions in force from January · as announced: Hapag-Lloyd / India, Colombo, Chittagong → Europe, Med / Rate increase / +$1,000 per container / 15 Jan | cn_hl_isc | T |
| 3 | Table · Rate actions in force from January · as announced: Maersk / Rhine barge legs (low water) / Surcharge ladder / €60 to €1,400 per 40ft / From 21 Dec notice | ls_rhine | T |
| 3 | Table note: January levels as Container News reported them on 15–18 December; not re-read this week. We found no mid-January Asia–Med notice on any page we could read. | (no new fact) | A |
| 3 | Tile · $4,497 Freightos Asia → North Europe, per 40ft ▲ 1% w/w (23 Dec update) | fw_fbx | T |
| 3 | Tile · +70% Asia → Med since early November (more than $3,000) (Freightos, 23 Dec) | freightos | P |
| 3 | Tile · $6,811 Freightos Asia → US West Coast, per 40ft ▲ 3% w/w (23 Dec update) | fw_fbx | T |
| 3 | Tile · 7% East–West sailings cancelled, 21 Dec–24 Jan (not updated) (Drewry, 18 Dec) | drewry_cst | P |
| 4 | Lead: As the lines come back, the canal raises its surcharges. From 15 March 2027 container ships pay a 17% surcharge on their transit dues, five points more. Tankers pay ten points more. Twelve Suez Canal Authority circulars dated 23 December raise the temporary surcharge charged on top of the normal toll, EnterpriseAM reports. Container ships go to 17%, “charged on their total transit dues, which include the fee for containers stacked on deck”. Loaded crude and product tankers go to 47%, LNG carriers to 29% and dry bulk ships to 27%. The authority calls the rise temporary and says it can be amended or cancelled. The return continues. The Loadstar reports a claim that “just north of 1%” of the world's container fleet still sails around the Cape, and Hapag-Lloyd expects to reach “100% by the end of Q1 2027”, S&P Global reports; Maersk said in November it had resumed more than two-thirds of its former Suez transits. One service is going the other way: from February MSC's Asia–Med Zephyr will sail its backhaul via the Cape to add West African calls. | eam_sca, ls_cape, spg_cap, ls_zephyr | T + R |
| 4 | Why it matters: For a container ship the change lifts total canal dues by about 4.5% (our arithmetic: from 112% to 117% of the toll). Carriers usually pass canal costs on in a Suez surcharge, so expect notices before 15 March, and ask now how each carrier will apply it. | (no new fact) | A |
| 4 | Chart · What each ship type will pay on top (Suez Canal Authority · temporary surcharge from 15 March 2027): Loaded crude and product tankers 47; Most other ships 31; LNG carriers 29; Dry bulk ships 27; Container ships 17. Per EnterpriseAM; circulars not read. LPG and chemical tankers 42%, empty tankers 37%. | eam_sca | T + R |
| 4 | Tile · $6.4bn canal revenue the SCA chairman expects for 2026 (SCA via EnterpriseAM) | eam_sca | T + R |
| 4 | Tile · ~1% of the container fleet still sailing via the Cape (a claim) (The Loadstar, 23 Dec) | ls_cape | T |
| 4 | On 20 December a projectile hit a pier at Jazan port, killing one worker; the port kept working, Saudi Arabia's energy ministry said. The same day UKMTO reported a tanker struck at an oil terminal about 35 nautical miles away; responsibility “has not been established”. The Houthis say all Saudi Red Sea ports, Jeddah included, are targets; no hit on Jeddah is reported. | mi_jazan, sab_jazan, gc_ablaze, hsn_houthi | T + R |
| 4 | At least 13 vessels, mostly tankers, were attacked between 14 and 20 December, the most in any week reported to UKMTO since the war began, BBC Verify found. On 24 December a tanker at anchor north of Sohar was hit, with “multiple casualties”. Maersk told Reuters its container ship Charlotte Maersk “sustained superficial damage after being hit by what was believed to be debris” on 22 December while waiting off Khor Fakkan. | hsn_record, gc_oman, sab_maersk | T + R |
| 4 | Tile · 184 confirmed incidents in the region; 32 seafarers killed (IMO, 26 Dec) | imo_me | P |
| 4 | Tile · ~33 / day ships the US helped through Hormuz in December (US Navy data via BBC) | hsn_record | T + R |
| 4 | Iran's ban on ships that call at Israeli ports is due on 1 January; we found no carrier statement about it. Once the Strait reopens, lines will need three to six months to rebuild Gulf services, adviser Wolfgang Lehmacher told EnterpriseAM. | mi_pgsa, eam_leh | T + R |
| 4 | Why it matters Khor Fakkan and Sohar are the gateways Egypt–Gulf cargo uses to stay outside the Strait, and ships have now been hit waiting at both. Expect war-risk surcharges on Gulf cargo to stay or rise. On bookings that call Jeddah, ask what happens if the port is skipped. | (no new fact) | A |
| 5 | Capacity: More ships are coming, and fuel sets the floor. S&P Global puts the container-ship orderbook at 40.7% of the fleet and expects capacity to grow about 10% in 2027. Platts' container index was $6,783 per 40ft on 14 December, more than three times a year earlier and below September's record of $8,024. Freightos expects rates to fall in 2027 but not to 2025 levels while fuel stays dear: “The first test is expected after Lunar New Year.” | spg_cap, fw_f27 | T |
| 5 | Why it matters (Capacity): The forecasts agree on direction, not timing. Keep 2027 contracts short or index-linked until rates are tested in February. | (no new fact) | A |
| 5 | Chart · Fewer than half of ships are on time (Sea-Intelligence via The Loadstar · ships arriving on time, all trades): Nov 2025 64.0; Oct 2026 47.8; Nov 2026 48.2. November is as reported: 48.2%, up 0.4 points on October and down 15.8 on a year earlier. The other two bars are our arithmetic from those changes. | ls_si | T |
| 5 | Fuel: Ship fuel edges up; Istanbul jumps. VLSFO averaged $794.00 a tonne across Ship & Bunker's Global 20 Ports on 25 December, $8.50 more than on 21 December. Brent was $87.99 a barrel on 24 December. Fuel-market firm ENGINE says VLSFO at the main East of Suez hubs has averaged 67–79% more in December than in January. | sb_prices, sb_prev, hsn_engine | P + T |
| 5 | Why it matters (Fuel): Fuel is roughly flat into January, so it gives carriers no new case for a higher fuel surcharge in the mid-January round. | (no new fact) | A |
| 5 | Chart · What a tonne of fuel costs now (Ship & Bunker · VLSFO, US$ per tonne · 25 Dec): Global 20 Ports · 21 Dec 785.5; Global 20 Ports · 25 Dec 794.0; Istanbul 952.0; Fujairah 788.5; Singapore 776.0; Piraeus 739.0; Rotterdam 641.5. Istanbul was $903.00 on 21 December; the $49 rise is as shown on the page. MGO averaged $1,190, down $13. | sb_prices, sb_prev | P |
| 5 | Lunar New Year: Congestion in Asia is absorbing the Suez gain. Chinese New Year starts on 6 February. Freightos says most Asia–Europe capacity is back in the Red Sea, yet prices are about double last year's, because the gain is “muted by sticky congestion in the Far East which is likely to worsen over the LNY period”. Drewry's cancelled-sailings tracker was not updated; it still shows 7% of East–West sailings cancelled to 24 January. | freightos, drewry_cst | P |
| 5 | Why it matters (Lunar New Year): For Ramadan stock, book Asian cargo by mid-January and allow extra days at the origin port. | (no new fact) | A |
| 5 | Europe inland: Low water on the Rhine gets a price. Maersk issued a surcharge ladder on 21 December tied to the Kaub gauge on the Rhine, The Loadstar reports: from €60 per 40ft, rising to as much as €1,400 as the water falls. | ls_rhine | T |
| 5 | Why it matters (Europe inland): Exporters quoting delivered prices to inland Germany or Switzerland via Rotterdam or Antwerp should ask about rail or truck for the last leg. | (no new fact) | A |
| 5 | Tile · 48.2% of ships on time worldwide in November ▼ 15.8 pts y/y (Sea-Intelligence via The Loadstar) | ls_si | T |
| 5 | Tile · 40.7% container-ship orderbook as a share of the fleet (S&P Global, 22 Dec) | spg_cap | T |
| 5 | Tile · $794.00 VLSFO per tonne, Global 20 Ports ▲ $8.50 since 21 Dec (25 Dec) | sb_prices | P |
| 5 | Tile · 12 ships of 24,000 TEU Maersk ordered at Hengli, its first; due 2030–31 (Marine Insight, 22 Dec) | mi_hengli | T |
| 6 | Lead: The data took Christmas off. Jet fuel kept falling.. WorldACD and TAC Index published no weekly reading we could verify. IATA's fuel monitor fell again, and Freightos' figures show the peak barely touched the lanes Egypt uses. IATA's monitor puts the global average jet fuel price at $124.24 a barrel, down 5.1% on the week before. It is the second weekly fall, and 14% below the $144.61 we read two issues ago (our arithmetic). WorldACD's figures for the week to 20 December were not on any page we could read by 27 December, nor was a new TAC Index reading. The rates published this week come from a STAT Times feature quoting the Freightos Air Index. China–North America rose from $5.75 per kg in mid-October to $10.75 at the start of December, and China–Europe from $3.60 to $5.40. Africa–Europe went from $2.60 to $3.00 by mid-December and Middle East–Europe from $1.65 to $1.90. | iata_fuel, iata_prev, acn_data, st_xmas | P + T |
| 6 | Why it matters: Rates from Egypt's region to Europe rose about 15% through the peak, against 50% and 87% on the Asian lanes (our arithmetic). With fuel down twice running, ask airlines and their agents for fuel-surcharge cuts on Cairo lanes from January. | (no new fact) | A |
| 6 | The 2027–2030 programme says the Administrative Capital airport “becomes a privately run cargo airport and logistics city”; no date is given. The first phase of the export rebate, which pays 25% of air freight to Europe and 50% to the UK on farm exports, “runs to the end of 2026”. | eam_netp, eam_rebate | T + R |
| 6 | Chart · The peak was an Asian story (Freightos Air Index via STAT Times · US$ per kg at the peak): China → North America 10.75; China → Europe 5.4; Africa → Europe 3.0; Middle East → Europe 1.9. Asian lanes at the start of December, the other two in mid-December. In mid-October they were $5.75, $3.60, $2.60 and $1.65. | st_xmas | T |
| 6 | Tile · $124.24 jet fuel per barrel, global average ▼ 5.1% w/w (IATA, read 27 Dec) | iata_fuel | P |
| 6 | Tile · +15% Africa and Middle East → Europe rates, mid-Oct to mid-Dec (our arithmetic on Freightos) | st_xmas | T |
| 6 | Tile · 41 Boeing freighters committed in December by UPS, FedEx and My Freighter (The Loadstar, 22 Dec) | ls_spree | T |
| 6 | Tile · 1 Mar SriLankan wants wet-leased freighters, for the Middle East and Africa too (Air Cargo News, 24 Dec) | acn_srilankan | T |
| 6 | Freightos thinks shippers may be moving cargo ahead of possible US tariff increases in February. Lunar New Year (6 February), Ramadan, expected two days later, and Valentine's Day draw on the same weeks. | fw_fbx, ls_triple | T |
| 6 | US imports: Warnings, not rejections, until 5 May. The US rule on foreign importers of record still starts on 5 January; we found no court ruling. But US customs will send warning messages through 5 May “instead of rejecting entries that don't meet the requirements”, and will for now accept brokers that are certified but not yet validated, Supply Chain Dive reports. | scd_cbp | T |
| 6 | Why it matters (US imports): Exporters selling to the US on delivered (DDP) terms must still declare their importer status from 5 January. Confirm it with your US broker this week. | (no new fact) | A |
| 6 | Capacity: The biggest buyers are locking up the freighters. The Loadstar counts 41 Boeing freighters committed this month by UPS, FedEx and My Freighter and warns that smaller forwarders could be “squeezed out of the main-deck market”. UPS won six more weekly freighter slots from Hong Kong. | ls_spree, fw_hk | T |
| 6 | Why it matters (Capacity): Independent forwarders should fix block-space agreements on Cairo lanes for 2027 now, and not rely on spot space. | (no new fact) | A |
| 7 | Rockit's read: What changed for forwarders this week (analysis or house text) | (no new fact) | A |
| 7 | Cargo crime: The thief who arrives with the right paperwork. DHL's latest trend report describes “fake carrier” fraud: criminals get into booking or transport systems, alter shipment data and collect the cargo with documents that look correct. It cites more than 30,500 cargo crime incidents in Europe in 2024 and 2025, with losses above €860m, STAT Times reports. | st_thief | T |
| 7 | Why it matters (Cargo crime): Confirm driver, vehicle and release details by phone on a number you already know, above all in holiday weeks. | (no new fact) | A |
| 7 | Contracts: Name the alternative port, and who pays. Wolfgang Lehmacher, a logistics adviser, told EnterpriseAM that war-risk cover in the Gulf rose from about 0.25% of a ship's value to as much as 10%, and that Jebel Ali's volumes fell 90% in the second quarter. His advice: “Shippers should name alternative ports, and who pays to divert, in their 2027 contracts.” | eam_leh | T |
| 7 | Why it matters (Contracts): Add a diversion clause to Gulf and Red Sea contracts now. It costs less to agree before a port is skipped than after. | (no new fact) | A |
| 7 | Table · Deals and moves · 20–26 Dec: AGL (MSC) / Egytrans Nosco / Offer filed at EGP 12.25 a share, 75% minimum; delisting vote to come | eam_agl | T |
| 7 | Table · Deals and moves · 20–26 Dec: Nippon Express / Aramex / Agreement to develop Japan–Middle East and Africa business | acn_nx | T |
| 7 | Table · Deals and moves · 20–26 Dec: Qatar Airways Cargo / Takes its 31st Boeing 777 freighter | acn_qr31 | T |
| 7 | Table · Deals and moves · 20–26 Dec: DHL Express / Doubles its SAF One fuel deal to 50,000 tonnes a year, from 2029 | acn_saf | T |
| 7 | Table · Deals and moves · 20–26 Dec: Swissport / Global cargo chief Steven Polmans to leave after a year | acn_polmans | T |
| 7 | Table · Deals and moves · 20–26 Dec: UniUni / Parcel carrier stops operating in Canada, a week after leaving the US | fw_uniuni | T |
| 7 | US trade: The China truce is extended to July. US Treasury Secretary Scott Bessent said on 23 December that the US and China will extend their trade truce by six months, to 10 July 2027; China's commerce ministry confirmed it without details, Supply Chain Dive reports. About $140bn of US tariff refunds on 43m entries have been certified so far. | scd_truce, scd_refund | T + R |
| 7 | Why it matters (US trade): A January snap-back in US–China tariffs is off the table, which removes one reason for a rush on Asian air and ocean space. | (no new fact) | A |
| 7 | Platforms: Freightos keeps its board, at 56 cents a share. Freightos shareholders rejected its founder's four proposals on 16 December; 36% voted to remove the chairman. The shares closed near 56 cents, valuing it at about $29m; Nasdaq has given it until 10 May to get back above $1, FreightWaves reports. | fw_fsh | T |
| 7 | Why it matters (Platforms): Forwarders that book airlines through one digital marketplace should keep a direct booking route as well. | (no new fact) | A |
| 7 | Tile · >€860m cargo crime losses in Europe, 2024 and 2025 (TAPA, via DHL) (STAT Times, 26 Dec) | st_thief | T |
| 7 | Tile · ~$29m Freightos' market value after its shareholder vote (FreightWaves, 23 Dec) | fw_fsh | T |
| 7 | Tile · 10 Jul new end date of the US–China trade truce (2027) (US Treasury, 23 Dec) | scd_truce | T + R |
| 7 | Tile · ~$140bn US tariff refunds certified so far, on 43m entries (Supply Chain Dive, 23 Dec) | scd_refund | T |
| 8 | Lead: Iran's rule on Israeli port calls starts on Friday, with no word on how. From 1 January, Iran says, a ship that calls at an Israeli port loses Hormuz passage for two years. We found no enforcement detail and no carrier response. Washington says it plans no new strikes; nobody is negotiating. We found no new statement this week from Iran's strait authority on the rule it announced on 12 December, no detail of how it would identify Israeli port calls, and no carrier's reply. The only reference was a warning from the Revolutionary Guards' navy on 22 December that ships must not pass “without coordination with the Persian Gulf Strait Authority”, Iran's Press TV reported. After meeting Israel's prime minister, Gadi Eisenkot, on 22–23 December, President Trump said the US has no “immediate plan” for new strikes on Iran, Bloomberg reported via EnterpriseAM; Brent fell 3.6% to $90.56 a barrel. No talks or truce were reported on any page we read. On 22 December a US aircraft disabled the bulk carrier Ken G in the Gulf of Oman, the eighth ship disabled under the blockade; US Central Command counts 175 turned back. | mi_pgsa, hsn_irgc, eam_trump, hsn_oil, gc_eighth | T + R |
| 8 | Why it matters: Owners whose ships call at both Israeli and Gulf ports have to choose a trade for each ship before Friday. For Egypt the exposure is East Med feeders that link Ashdod or Haifa with Port Said, Damietta or Alexandria: ask your carrier which ships are on your rotation in January. | (no new fact) | A |
| 8 | Table · Policy tracker · as of 27 December: Iran: Hormuz ban on ships calling at Israel / Announced; no enforcement detail / 1 Jan 2027 | mi_pgsa | T + R |
| 8 | Table · Policy tracker · as of 27 December: EU ban on all Russian LNG / Takes effect / 1 Jan 2027 | gc_lngrush | T |
| 8 | Table · Policy tracker · as of 27 December: EU CBAM: Egyptian iron and steel defaults / Adopted; values not yet published / 1 Jan / 4 Jan | eam_22, taxud_leg | P + T |
| 8 | Table · Policy tracker · as of 27 December: US “overcapacity” tariffs (14 + Mexico) / No new notice / 5 Jan / 25 Jan | fr_301_cn, fr_list | P |
| 8 | Table · Policy tracker · as of 27 December: US–China truce; US port fees on Chinese ships / Truce extended to 10 Jul; no fee notice yet / 9 Jan 2027 | scd_truce, fr_portfee, fr_list | P + T + R |
| 8 | Table · Policy tracker · as of 27 December: US Section 232: anthracite coal / 100% tariff proclaimed / 11 Jan 2027 | hsn_anth | T |
| 8 | Table · Policy tracker · as of 27 December: US Section 232 probe: batteries / Comment period being extended / after 6 Jan | fr_batt | P |
| 8 | Table · Policy tracker · as of 27 December: EU ban on tankers with Russian P&I cover / Adopted 17 Dec / 19 Mar 2027 | hsn_22pkg | T |
| 8 | The US Treasury Secretary said on 23 December that the US–China trade truce will run six more months, to 10 July 2027; both sides are to issue their own notices. The Federal Register listings to 29 December do not yet extend the pause on US port fees for Chinese-built and Chinese-operated ships, which is written to end on 9 January, and none names Egypt. The Federal Maritime Commission ordered COSCO to show cause in a compliance investigation. A 100% tariff on most anthracite coal starts on 11 January. | scd_truce, fr_list, fr_portfee, fr_cosco, hsn_anth | P + T + R |
| 8 | Sources: EnterpriseAM, Marine Insight, gCaptain, Federal Register, DG TAXUD, Container News and others (pp. 14–15). | eam_sca, cn_msc_jan, cn_cma_jan, mi_pgsa, eam_netp, taxud_portal, scd_cbp, eam_cal, fr_301_cn, eam_mpc, taxud_price, ls_triple | P + T + R |
| 9 | Chart · The count keeps climbing (IMO register · confirmed incidents, Hormuz and the Middle East): 3 Dec 151; 11 Dec 157; 21 Dec 175; 26 Dec 184. The IMO's own register, as read for Voyages 004 to 007. Seafarers killed: 26, 27, 30 and now 32. The IMO names no attacker. | imo_me | P |
| 9 | Tile · 13 ships attacked on 14–20 Dec, the most in any week of the war (BBC Verify, from UKMTO reports) | hsn_record | T + R |
| 9 | Tile · >$700m damage from tanker attacks off Iraq, Baghdad's estimate (Iraqi government, 24 Dec) | mi_iraq | T + R |
| 9 | Tile · 5 LNG carriers struck in December, of about 50 serving the Gulf (Bloomberg, 23 Dec) | gc_lngfleet | T |
| 9 | Tile · ~11.7m b/d oil through Hormuz, about 68% of the pre-war average (Kpler via BBC) | hsn_record | T + R |
| 9 | Tile · 735 vessels on the EU's Russia sanctions list, after 74 more (P&I club notice, 23 Dec) | hsn_22pkg | T |
| 9 | Tile · $286.50 wheat per tonne landed in Egypt, up 16.5% since July (Platts, 11 Dec) | hsn_wheat | T |
| 9 | Iraq: Baghdad counts the damage and goes to Tehran. Three tankers were hit by drones south of Basra within about three hours on 23 December, Iraq's security media cell said. A government spokesperson put the damage above $700m and said Iraq would send a delegation to Tehran. | mi_basra3, mi_iraq | T + R |
| 9 | Why it matters (Iraq): The risk is now at the anchorage itself. Ask suppliers of Iraqi crude and fuel oil which waiting area a cargo will use. | (no new fact) | A |
| 9 | LNG: Gas carriers become targets. Two LNG carriers were hit on 22 December, one set on fire off Khor Fakkan; nobody was hurt. Bloomberg counts at least five struck this month, about one in ten of the ships that carry Gulf gas; repairs often take 100 days or more, Kpler says. | gc_ablaze, gc_twolng, gc_lngfleet | T |
| 9 | Why it matters (LNG): Egypt buys spot LNG in this market: each hit removes a ship for months and keeps industrial energy costs exposed. | (no new fact) | A |
| 9 | Sanctions: From March, a tanker's insurer can bar it from EU services. The EU's 22nd Russia package, adopted on 17 December, added 74 vessels. From 19 March 2027 its port, services and insurance bans also apply to any crude, product or LNG tanker with P&I cover from a Russian insurer, a P&I club notice says. The EU's ban on all Russian LNG starts on 1 January. | hsn_22pkg, gc_euins, gc_lngrush | T |
| 9 | Why it matters (Sanctions): Agents, bunker suppliers and terminals with EU owners or insurers: add “who is the P&I insurer?” to pre-arrival checks. | (no new fact) | A |
| 9 | Black Sea: Cheap at the quay, dear in Alexandria. We could verify neither a holiday truce at sea nor a new strike on a merchant ship this week. S&P Global expects the Black Sea's deep-sea ports to stay shut until July. Wheat landed in Egypt is up 16.5% since July while the price at Black Sea ports fell 23%; two Egyptian buyers told Platts they are holding off 2027 purchases. | hsn_wheat | T |
| 9 | Why it matters (Black Sea): Expect fewer, later Black Sea grain cargoes at Damietta and Alexandria, and more long-haul parcels from Australia and Argentina. | (no new fact) | A |
| 9 | EU rules: Egyptian steel starts January without its carbon number. The Commission's revised CBAM default values for Egyptian iron and steel are due to apply from 1 January, but they were not on its customs legislation page on 27 December. The transitional portal closes on 4 January, when the fourth-quarter certificate price is also due; the third-quarter price was €82.32. | eam_22, taxud_leg, taxud_portal, taxud_price | P + T |
| 9 | Why it matters (EU rules): Quote on the mill's verified emissions where you can, and write contracts so the carbon cost adjusts when the values appear. | (no new fact) | A |
| 10 | Lead: After the IMF: 6.8% growth, no new taxes, nineteen laws. The government launched its 2027–2030 programme on 24 December. It promises no fuel price rise in January. What it says on customs and exports, we could not read. The National Economic Transformation Programme sets targets for June 2030, EnterpriseAM reports from the document: growth of 6.8% (from 5.1%), investment at 19.6% of GDP (from 12.7%) with the private sector providing 67% of it, and tax revenue of 15.1% of GDP (from 13%) with no new taxes. It sets debt ceilings, a 19-law agenda and progress reports every six months. The inflation target is reported two ways: 5%, plus or minus two points, in the document, and 7% in the Cabinet's statement as WAM reports it. The prime minister said “there will be no fuel price rise in January”; the pricing committee next meets at the end of March. The investment minister announced 14 new investment zones meant to create more than 523,000 jobs. We could not open the programme document or the Cabinet's statement, so we do not report its trade, customs and port chapters. | eam_netp, wam_netp, af_zones | T + R |
| 10 | Why it matters: Diesel stays at its 10 December price until at least the end of March, so trucking rates should not move again on fuel this quarter. The plan leans on manufacturing and private investment, which means machinery and input imports first. | (no new fact) | A |
| 10 | Chart · Where the growth is meant to come from (Planning minister · contribution to growth, percentage points): Manufacturing 2.23; Telecoms and IT 0.76; Tourism 0.72; Agriculture 0.41. As reported by Arab Finance from the planning minister, Ahmed Rostom. | af_rostom | T + R |
| 10 | Tile · 53.98 EGP per USD, CBE rate (sell); 54.20 on 17 Dec (EnterpriseAM, 27 Dec) | eam_fx, eam_mpc | T |
| 10 | Tile · $57.57bn foreign reserves at the end of November (CBE via EnterpriseAM) | eam_year | T |
| 10 | Tile · $42.5bn remittances, January–October, a record (EnterpriseAM, 22 Dec) | eam_rem | T |
| 10 | Tile · $750m one-year dollar T-bills at auction on 28 Dec (CBE via Reuters) | r_tbill | T |
| 10 | 28 Dec: Parliament debates the customs bill. | eam_sca | T + R |
| 10 | 31 Dec: last day to apply to settle a tax dispute; partial settlements are now barred. | eam_eta | T |
| 10 | 1 Jan: minimum wage EGP 8,500; higher social insurance. | eam_netp, eam_0223 | T + R |
| 10 | 7 Jan: Coptic Christmas, a Thursday. We have not seen the holiday decree. | eam_cal | T |
| 10 | On 23 December the Cabinet approved draft amendments to the Customs Law that add “a separate regime for transit goods, letting licensed centers hold them inside or outside ports and re-export them as they are or after some operations”, EnterpriseAM reports. The finance minister would license the centres. Free zones and temporary admission already allow storage and processing; this would be a third route. Parliament debates the bill on Monday 28 December. It is a draft: nothing changes until it passes and licensing rules follow. | eam_sca | T + R |
| 10 | Minimum wage: the private-sector floor rises 21% to EGP 8,500 a month, from EGP 7,000, for about 26.5m workers. | eam_netp | T + R |
| 10 | Social insurance: the insurable wage ceiling rises to EGP 19,300 from EGP 16,700. Employers pay 12.5% (from 12%) and employees 9.5% (from 9%). | eam_0223, af_nosi | T + R |
| 10 | Gas for industry: fertiliser and methanol plants have run on about a third less gas since 8 November. We found no word on gas terms for January. | eam_year | T |
| 10 | Flying out: the departure fee at Cairo airport rises to $30 from $25 on scheduled and charter flights. | eam_0223 | T + R |
| 11 | Sokhna: Eleven million TEU on paper, 12.9 km of quay to let. The Cabinet puts Sokhna's target capacity at 11m TEU a year on 23 km of quays, EnterpriseAM reports. Seven terminals covering 10.1 km are taken, by operators including DP World and the Hutchison–COSCO–CMA CGM consortium; 12.9 km is still being contracted or marketed. The port handled 285,000 TEU in the first quarter of 2025, before its Red Sea Container Terminal opened. A transport economist advises watching real volumes, “not settling for the announced capacity alone”. | eam_hh | T + R |
| 11 | Why it matters (Sokhna): Berth space is no longer the limit at Sokhna. What matters is which lines call, and how the rail and road links work. | (no new fact) | A |
| 11 | Morocco: A 28.13% duty on Egyptian blockboard, five more years. Morocco's trade ministry recommends extending its anti-dumping duty on Egyptian blockboard at 28.13% for five more years, EnterpriseAM reports from the public notice, which says Egyptian exporters did not cooperate with the review. It follows cases on PVC and galvanised wire this year. The renewal still needs a joint ministerial order. | eam_morocco | T + R |
| 11 | Why it matters (Morocco): Exporters to Morocco should answer any review questionnaire: in the PVC case the one that cooperated got the lower rate. | (no new fact) | A |
| 11 | Sudan: Still the biggest market to the south. Egypt exported $1.7bn to Nile Basin countries in 2025, up 6.1%, statistics agency CAPMAS says. Sudan took $968.8m of it (+9.6%), mainly milled products and sugar, and Kenya $330.8m. Imports from the group fell 15.6% to $1.1bn. | af_nile | T + R |
| 11 | Why it matters (Sudan): Sudan is more than half of that trade (our arithmetic), nearly all of it by road or through Red Sea ports. | (no new fact) | A |
| 11 | Wheat: Five million tonnes, and a first cargo from Poland. Egypt imported about 5m tonnes of wheat in 2026, up 20%, the Supply Ministry says. The first cargo under a state agreement with Poland, nearly 40,000 tonnes, began loading at Gdansk on 19 December; the seller plans to carry Egyptian urea on the return trips, EnterpriseAM reports. | af_wheat, eam_0224 | T + R |
| 11 | Why it matters (Wheat): More Baltic and Atlantic bulk arrivals at Alexandria and Damietta, and a new export pairing for fertiliser. | (no new fact) | A |
| 11 | EU carbon: Egypt's exporters file emissions with GOEIC first. Exporters must now file emissions reports with GOEIC before getting export approval, and a Damietta company has become the first CBAM verifier outside the EU, EnterpriseAM reports. An official estimate puts Egypt's possible loss at about $317m a year if exporters do not comply. European steelmakers' lobby EUROFER is attacking the EU decision that keeps scrap exports to Egypt open from May 2027. | eam_gg, eurofer | T |
| 11 | Why it matters (EU carbon): Mills selling to the EU need verified data now. Scrap importers should treat EU supply as open but contested. | (no new fact) | A |
| 11 | Industry: Robots, billet and kaolin. Origin Group will assemble Chinese industrial robots in Egypt from early 2027, with all parts imported at first. Misr National Steel was offered a licence to make 500,000 tonnes of billet a year at Ataqa, for EGP 725.3m. The mining authority awarded 12 more blocks: three gold, two phosphate and seven kaolin. | eam_robot, eam_0224, eam_mine | T |
| 11 | Why it matters (Industry): Leads for project and breakbulk cargo: robot kits from Shenzhen, a billet line near Sokhna, minerals through Safaga. | (no new fact) | A |
| 11 | Libya: Reserves fall $6bn; the dollar cut-off stands. Libya's 2026 deficit is on course to exceed 25% of GDP, and reserves fell by about $6bn in the 11 months to November, IMF staff said on 21 December. The US Federal Reserve's halt still locks the central bank out of about two-thirds of its accessible reserves, Reuters reports via EnterpriseAM. The eastern parliament is due to vote on a 2027 budget this week. | eam_lby | T + R |
| 11 | Why it matters (Libya): Keep Libyan buyers on cash in advance or a letter of credit confirmed outside Libya. | (no new fact) | A |
| 11 | Corridors: Iraq and Turkey fund a road to rival the canal. Iraq and Turkey signed the minutes of a preliminary financing deal on 23 December and plan to start building the $17bn, 1,200 km Development Road from Grand Faw port to the Turkish border in January or February. Terms were not published. | eam_road | T |
| 11 | Why it matters (Corridors): A long-term competitor for Gulf–Europe cargo, but years from carrying freight. | (no new fact) | A |
| 12 | Sources: Container News (MSC, CMA CGM, Hapag-Lloyd), EnterpriseAM (wages, canal), Marine Insight (Iran), European Commission (CBAM), Supply Chain Dive (US rule). | cn_msc_jan, cn_cma_jan, eam_netp, eam_0223, mi_pgsa, taxud_portal, scd_cbp, cn_hl_isc, eam_sca | P + T + R |
| 12 | Benchmark Asia–Egypt quotes against about $7,300 per 40ft spot (Freightos, 23 December) and $8,100–8,700 tariffs from 1 January. | (no new fact) | A |
| 12 | Book Ramadan stock from Asia by mid-January. | (no new fact) | A |
| 12 | On bookings that call Jeddah, ask what happens if the port is skipped. | (no new fact) | A |
| 12 | Capital goods: the plan promises no new taxes, but check duty and VAT on each machine line. | (no new fact) | A |
| 12 | Steel, aluminium, fertiliser to the EU: prepare the Commission's emissions template for your buyer. | (no new fact) | A |
| 12 | Farm goods by air: confirm the freight rebate for shipments after 31 December. | (no new fact) | A |
| 12 | To Morocco: answer trade-review questionnaires. | (no new fact) | A |
| 12 | To the US on DDP terms: confirm your importer status before 5 January. | (no new fact) | A |
| 12 | Re-quote inland legs for the 1 January wage and insurance changes. | (no new fact) | A |
| 12 | Add a diversion clause to Gulf and Red Sea contracts: which port, who pays. | (no new fact) | A |
| 12 | Confirm pick-ups by phone on a known number this week. | (no new fact) | A |
| 12 | Ask airlines for fuel-surcharge cuts: jet fuel has fallen two weeks running. | (no new fact) | A |
| 12 | Ask the desk: Send us a lane (analysis or house text) | (no new fact) | A |
| 13 | Table · The next eight weeks, and two dates beyond: 28 Dec / Parliament debates the customs bill; $750m T-bill auction / Transit hubs; dollar funding | eam_sca, r_tbill | T + R |
| 13 | Table · The next eight weeks, and two dates beyond: 31 Dec / Tax-dispute deadline; air-freight rebate's first phase ends / Tax; export costs | eam_eta, eam_rebate | T |
| 13 | Table · The next eight weeks, and two dates beyond: 1 Jan 2027 / MSC and CMA CGM Med tariffs; Maersk N. Europe PSS / Asia–Egypt cost | cn_msc_jan, cn_cma_jan, cn_maersk_ne | T |
| 13 | Table · The next eight weeks, and two dates beyond: 1 Jan 2027 / Iran's Israel-call ban; EU Russian LNG ban; CBAM steel values / Gulf services; EU steel | mi_pgsa, gc_lngrush, eam_22 | T + R |
| 13 | Table · The next eight weeks, and two dates beyond: 1 Jan 2027 / Minimum wage EGP 8,500; social insurance rises / Local costs | eam_netp, eam_0223 | T + R |
| 13 | Table · The next eight weeks, and two dates beyond: 3–4 Jan 2027 / CBAM portal closes; fourth-quarter certificate price / EU buyers' paperwork | taxud_portal, taxud_price | P |
| 13 | Table · The next eight weeks, and two dates beyond: 5 Jan 2027 / US importer declaration; tariff hearing requests due / US trade | scd_cbp, fr_301_cn | P + T |
| 13 | Table · The next eight weeks, and two dates beyond: 7 Jan 2027 / Coptic Christmas (decree not yet seen) / Working days | eam_cal | T |
| 13 | Table · The next eight weeks, and two dates beyond: 9 Jan 2027 / US port-fee pause ends unless extended on paper / Transpacific surcharge risk | fr_portfee, scd_truce | P + T + R |
| 13 | Table · The next eight weeks, and two dates beyond: 14 Jan 2027 / January Med tariffs expire at the latest / Next Asia–Med rate due | cn_msc_jan, cn_cma_jan | T |
| 13 | Table · The next eight weeks, and two dates beyond: 15 Jan 2027 / Hapag-Lloyd India–Europe and Med +$1,000 / India cargo | cn_hl_isc | T |
| 13 | Table · The next eight weeks, and two dates beyond: 25 Jan 2027 / USTR tariff hearings begin / Final US rates may follow | fr_301_cn | P |
| 13 | Table · The next eight weeks, and two dates beyond: 28 Jan 2027 / CBE Monetary Policy Committee / Rates and the pound | eam_mpc | T |
| 13 | Table · The next eight weeks, and two dates beyond: 1 Feb 2027 / EU CBAM certificate sales start / Carbon cost on EU steel | taxud_price | P |
| 13 | Table · The next eight weeks, and two dates beyond: February 2027 / MSC Zephyr backhaul moves to the Cape / Egypt–Asia export transit | ls_zephyr | T |
| 13 | Table · The next eight weeks, and two dates beyond: 6–8 Feb 2027 / Lunar New Year; Ramadan expected (moon sighting) / Blank sailings; demand | ls_triple | T |
| 13 | Table · The next eight weeks, and two dates beyond: 15 Mar 2027 / Higher Suez Canal surcharges apply / Suez surcharges on freight | eam_sca | T + R |
| 13 | Table · The next eight weeks, and two dates beyond: End-Mar 2027 / Fuel pricing committee; Hapag-Lloyd's 100% Suez target / Trucking cost; transit times | eam_netp, spg_cap | T + R |

## Not verified, and how the edition handles each

- **Drewry, Xeneta and the Baltic Exchange.** Drewry published no World Container Index for 24 December, Xeneta no weekly update since 11 December, and the Baltic Exchange week-52 container report was not on any readable page. Pages 2 and 3 say so. Drewry's Shanghai–Genoa figure ($6,670) is always dated 17 December and shown as "no new reading".
- **Freightos index.** The weekly update published on 23 December still carries "December 15, 2026 Update" in its title; the source line says "title as published". The exact levels ($7,311, $4,497, $6,811) are FreightWaves' report of the same update. The undated ticker on Freightos' index page ($7,446) is not printed.
- **January tariffs (MSC, CMA CGM, Maersk, Hapag-Lloyd).** Container News blocked our requests this week, so last week's reports were not re-read. They are printed as "as reported on 15–18 December; not re-read this week" and their source lines say "still in force". No mid-January Asia–Med notice was found; pages 2 and 3 say so.
- **Suez Canal surcharges.** Read as EnterpriseAM's report of twelve SCA circulars dated 23 December; the circulars themselves could not be read (the SCA site is blocked). The chart note says so. The "from 112% to 117%" and "about 4.5%" figures are our arithmetic and are labelled. No SCA traffic figure newer than 1–15 December was found; none is printed.
- **"Just north of 1%" of the container fleet on the Cape; Sea-Intelligence's 48.2%; Maersk's Rhine surcharge; MSC's Zephyr change; the 41 freighters.** Loadstar feed excerpts only; the article pages are blocked. Each source line says "feed excerpt", the 1% figure is printed as "a claim", and the two reliability bars derived from the stated changes are labelled as our arithmetic.
- **Jazan.** The pier strike is the Saudi energy ministry's account; the tanker strike is UKMTO's report. Whether they are one event or two is not established, and responsibility for the tanker is not established. Page 4 prints both with those attributions. The reported Houthi strike on a Jeddah gas facility is not printed.
- **Charlotte Maersk.** Maersk calls the object "debris" of unknown origin. Printed in Maersk's words; the edition does not say the ship was targeted.
- **Attribution of the Gulf attacks.** UKMTO and the IMO name no attacker. Iran's mine claims are not printed. The Iraqi damage figure is printed as Baghdad's estimate.
- **Iran's 1 January rule.** No new statement, enforcement detail or carrier response was found. Printed as "due", "announced" and "no enforcement detail", from Marine Insight's 12 December report.
- **US–China truce and port fees.** See Method. The truce extension is printed as the Treasury Secretary's announcement; the absence of a Federal Register notice extending the port-fee pause is printed beside it.
- **US importer rule.** CBP's notice and the court docket could not be read; the concessions are Supply Chain Dive's report. A reported further delay to 2028 (on a refused host) is not printed.
- **Air data.** WorldACD week 51 and a TAC Index reading for the week to 21 December were not on any readable page; page 6 says so. The Freightos Air Index figures are as quoted by STAT Times. IATA's fuel page is undated and is shown as "read 27 Dec".
- **Egypt's 2027–2030 programme.** Read as EnterpriseAM's report of the document and Arab Finance's and WAM's reports of the speeches. The document and the Cabinet statement could not be opened, so its trade, customs and port chapters are not reported; page 10 says so. The inflation target is printed both ways (5% plus or minus two points; 7%).
- **Customs bill.** A Cabinet-approved draft as reported by EnterpriseAM; the bill text was not read. Printed as a draft. Details seen only in search results (article numbers, instalments, fines) are not printed.
- **CBE exchange rate.** cbe.org.eg is blocked. EGP 53.98 is EnterpriseAM's market table for its 27 December edition; its year-end article gives 53.93 for 24 December. The table figure is used and labelled "via EnterpriseAM". The aggregator rate (53.88) is not printed.
- **Export freight rebate after 31 December.** The first phase "runs to the end of 2026" (EnterpriseAM, 8 November); no source says what applies from 1 January. Printed as a question for exporters to check.
- **Fertiliser gas terms for January.** No decision found. Page 10 says "we found no word".
- **Coptic Christmas holiday decree.** Not found. Pages 10 and 13 say so.
- **CBAM default values for Egyptian steel.** Not on the Commission's legislation page on 27 December; page 9 says so and prints no value.
- **Black Sea.** Neither a holiday truce at sea nor a new strike could be verified; page 9 says so.
- **Not found and not printed:** SCFI of 18 and 25 December; IATA November cargo data; Egypt's 2026 export figures (page 2 says not yet published); Gemini and OCEAN Alliance 2027 rotations; a 2027 SCA rebate; Maersk's Egyptian inland percentage; the Red Sea Express's Egyptian port; an FRA decision on the Egytrans Nosco offer; a truck axle-load decree.

## Removed or cut (and why)

- **Cut to fit the page frames.** The first build ran long on pages 3, 4, 6, 7, 8 and 9. These were removed with their text:
  - the Riyadh missile-debris deaths (`eam_riyadh`) and the 1–15 December canal count (`cn_sca`) on page 4, and the LPG and empty-tanker bars from the surcharge chart (the figures stay in its note);
  - My Freighter's Cairo–Liège produce detail (`st_myf`) and the UPS/FedEx detail beyond one line on page 6;
  - the Nippon Express–Aramex brief on page 7 (the deal stays in the table);
  - Morocco from the Washington panel on page 8 (it has its own brief on page 11);
  - Qatar's force majeure, the Iraqi drone-origin finding and the last Russian LNG cargo dates on page 9.
- **Defined by the geopolitics desk but not used:** the *Lilac* search (`mi_40`) and the East Med maritime politics piece (`eam_eastmed`).
- **Not used:** P&I reinsurance renewal, Valenciaport volumes, COSCO's vehicle exports, SCZone's contract total (already in Voyage 006), Scatec's desalination plants, the East Port Said ship-waste plant, Forto follow-ups, Dachser–Chabas, the Mammoth conversions, Iran–Australia, BIS entity listings, Libyan pipeline reopening.

## Follow-ups from Voyage 006

The briefing letter on page 2 reports back on last week's four follow-ups:
- Iran's rule on ships that call at Israel: due on Friday 1 January, still with no enforcement detail;
- the mid-January Asia–Med tariffs: none on any page we could read;
- the court ruling on the US importer rule: none found; US customs will warn, not reject, until 5 May;
- Egypt's December inflation and 2026 export figures: not yet published.

## Brand and build checks

- **Logo.** The vector `brand/rockit-logo.svg` is on the light cover, the back page and every footer. The web cover, the 4:3 cover, the carousel slides and the eight story frames use the owner's logo on white, paper or cream. There is no dark panel behind the logo.
- **Gold.** The `gold-swoosh` gradient is used on rules, chart bars, timeline markers and the back-page bar. Small gold text on light surfaces uses #8a6514.
- **Overflow check.** The final `render_edition.js` run reported no overflow. Every page PNG was reviewed. Fixed during review:
  - overflow on pages 3, 4, 6, 7, 8 and 9;
  - a two-line page title on page 4 and two wrapped contents lines on the cover, caused by long labels;
  - a timeline label on page 8 that crossed another event's marker line;
  - a missing gap between two boxes on page 6, and a rail item filed under "Costs from 1 January" on page 10.
- **Web assets.** 8 charts, the timeline, the 4:3 cover, 8 carousel slides and 8 story frames (1080×1920, made with `tools/make_stories.py`) were rendered and reviewed.
