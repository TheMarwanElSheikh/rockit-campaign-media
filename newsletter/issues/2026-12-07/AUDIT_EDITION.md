# Audit: The Rockit Manifest, Voyage 004 (full edition, 7 December 2026)

**Method.** Four research desks (ocean; air and logistics; geopolitics; Egypt and the region) covered 30 November to 6/7 December 2026. The edition was built and staged on Sunday 6 December in the main session, because the Monday runner session is waiting on a permission prompt.
- Every item was found by search or from a publisher's index, then read on the fetched page. Search snippets alone were never used.
- The notes, with URLs, dates, verbatim quotes and statuses, are in `research/`.
- The edition cites 108 sources, listed on pages 14–15. Source ids map to `SOURCES` in `part_ocean_air.py`, `edition_geo.py` and `edition_content.py`.
- The table below is generated from `edition.json`: one row per cited block, tile, table row and checklist item, so that every footnote in the PDF has a row here.

**Status key:**
- **P:** primary source read (index publisher, regulator, canal authority, Federal Register, IMO, WTO, DG TAXUD).
- **T:** trade or press report read.
- **R:** claim by a party to a conflict, reported as such.
- **A:** Rockit's advice, built on facts cited elsewhere in the issue.
- **N:** a search that found nothing, reported as such.

Figures marked "our arithmetic" are derived from quoted numbers and labelled so in the text.

## Claims by page

| Page | Claim | Source id(s) | Status |
|---|---|---|---|
| 1 | Cover story: The Med jumps 16%. Drewry's Shanghai–Genoa rate rose 16% to $5,577 per 40ft on 3 December, and Xeneta's Far East–Med average passed $6,000. Carriers have the next round filed for 14–15 December. The Suez Canal took $780m in November, up 105%, and Hapag-Lloyd says its return will be complete in the first quarter. | drewry, xeneta, ls_fak, sca_nov, zw_hl | P + T + R |
| 1 | Status · Suez Canal (Recovering): 1,550 transits in November (+33.6%); Gemini fully back. | sca_nov, ls_gemini | P + T |
| 1 | Status · Bab el-Mandeb (Piracy season): No ship attack verified this week; piracy risk runs to March. | gc_pirates | T |
| 1 | Status · Saudi Red Sea ports (Claimed target): Houthis say they hit Jeddah on 29 Nov; Riyadh has not confirmed. | zw_jed | T + R |
| 1 | Status · Strait of Hormuz (Restricted): 339 transits a week (~65% below pre-war); Fujairah hit 4–5 Dec. | gc_imo151, gc_fujairah | T |
| 1 | Status · East Med & Black Sea (Attacks): Russian ro-ro presumed sunk off El Alamein; Dardanelles shut 1–2 Dec. | gc_baltic, gc_dardanelles | T |
| 1 | Number · $5,577 Shanghai → Genoa, 40ft (+16%) | drewry | P |
| 1 | Number · $6,048 Far East → Med average, 3 Dec | xeneta | P |
| 1 | Number · $780m Suez revenue, November (+105%) | sca_nov | P |
| 1 | Number · $3.50/kg Global air spot, +32% y/y | xen_air | P |
| 1 | Number · 10 Dec EU carbon on Damietta relays | eam_ets1 | T |
| 2 | **Ocean:** Drewry Shanghai–Genoa +16% to $5,577 per 40ft; Xeneta Far East–Med $6,048; the global index rose 7%, its first rise in six weeks. | drewry, xeneta | P |
| 2 | **December:** the 1 December increases “largely stuck”; the next round, including MSC's $7,500 East Med tariff, is filed for 14–15 December. | ls_fak, cn_msc_dec2 | T |
| 2 | **Suez:** 1,550 transits and $780m in November, up 105%; Hapag-Lloyd completes its return in the first quarter. | sca_nov, zw_hl | P + T |
| 2 | **Red Sea:** the Houthis say they attacked Jeddah port on 29 November; Saudi Arabia has not confirmed it. | zw_jed | T + R |
| 2 | **Hormuz:** 151 incidents confirmed by the IMO; tankers hit off Fujairah on 4–5 December. | gc_imo151, gc_fujairah | T |
| 2 | **Carbon:** IMO did not adopt its Net-Zero Framework; from 10 December the EU treats Damietta and Abu Qir as transshipment hubs. | imo_cal, eam_ets1 | P + T |
| 2 | **Air:** global spot $3.50 per kg in November, up 32% on the year, while demand growth slowed to 3%. | xen_air | P |
| 2 | **Money:** IMF Board on 11 December; CBE meets 17 December; the pound at about 54.46 per dollar. | eam_imf1, eam_cal, eam_fx | T |
| 2 | **Importing from Asia?** Get cargo sailing before 14 December if you can. After that Maersk's Med surcharge rises to $2,000 per 40ft, and MSC's East Med tariff to $7,500 from 15 December. | cn_maersk_pss, cn_msc_dec2 | A (advice on cited facts) |
| 2 | **Exporting to the EU via a Damietta or Abu Qir relay?** For sailings from 10 December, ask for the EU carbon (ETS) line on its own, and compare it with a direct call. | eam_ets1 | A (advice on cited facts) |
| 2 | **Selling to the US on delivered terms?** From 5 January the importer of record needs CTPAT validation or a validated broker. Check yours now. | acn_usimport, st_afa | A (advice on cited facts) |
| 2 | $4,308 Drewry WCI composite, per 40ft 3 Dec | drewry | P |
| 2 | $6,048 Far East → Med spot (Xeneta), per 40ft 3 Dec | xeneta | P |
| 2 | $5,577 Drewry Shanghai → Genoa, per 40ft 3 Dec | drewry | P |
| 2 | $818 VLSFO per tonne, Global 20 Ports average 4 Dec | sb_prices | P |
| 2 | $3.50/kg Global air spot rate (Xeneta) November | xen_air | P |
| 2 | 339 / wk Hormuz transits (UKMTO) week to 25 Nov | gc_imo151 | T |
| 2 | 1,550 Suez transits, November SCA | sca_nov | P |
| 2 | ~54.46 EGP per USD EnterpriseAM, 1 Dec | eam_fx | T |
| 3 | December's increases stuck: Drewry's World Container Index rose 7% to $4,308 per 40ft on 3 December, its first rise after five weekly falls, “driven by higher rates on the Asia–Europe trade route”. Shanghai–Genoa, Drewry's closest proxy for Egypt's Mediterranean ports, rose 16% to $5,577; Shanghai–Rotterdam rose 15% to $3,994. Drewry expects rates to rise further in the coming weeks. Xeneta's Far … | drewry, xeneta, freightos, ls_fak | P + T |
| 3 | Chart “Market vs December tariff”: Drewry · Shanghai → Genoa · 3 Dec 5577; Freightos FBX13 · Asia → Med · daily, 1 Dec ~$5,800; Xeneta · Far East → Med · 3 Dec 6048; MSC FAK · Far East → E. Med · 1–14 Dec 6500; MSC FAK · Far East → E. Med · 15–31 Dec 7500. Spot = market averages. FAK = published base tariff; MSC's piracy-risk, Suez and carbon surcharges come on top. | drewry, freightos, xeneta, cn_msc_dec2 | P + T |
| 3 | Chart “Genoa climbs faster than Rotterdam”: Shanghai → Genoa · 26 Nov 4802; Shanghai → Genoa · 3 Dec 5577; Shanghai → Rotterdam · 26 Nov 3485; Shanghai → Rotterdam · 3 Dec 3994. Genoa's premium over Rotterdam: $1,317 on 26 Nov, $1,583 on 3 Dec (our arithmetic). | drewry | P |
| 3 | December rate actions to Egypt and the Med · as announced · MSC / Far East → East Med / FAK / $5,600 / $7,500 / 15–31 Dec | cn_msc_dec2 | T |
| 3 | December rate actions to Egypt and the Med · as announced · Maersk / Far East → Mediterranean / Peak season surcharge / $1,000 / $2,000 / PCD 14 Dec | cn_maersk_pss | T |
| 3 | December rate actions to Egypt and the Med · as announced · CMA CGM / Asia → North Europe / Peak season surcharge / $800 per TEU / loaded from 14 Dec | cn_cma_pss | T |
| 3 | December rate actions to Egypt and the Med · as announced · CMA CGM / Indian subcontinent ↔ Gulf / FAK / +$1,000 per container / 1 Dec | cn_cma_isc | T |
| 3 | December rate actions to Egypt and the Med · as announced · Several carriers / Asia → Europe and Med / FAK + PSS / next round / 15 Dec | ls_fak | T |
| 3 | December rate actions to Egypt and the Med · as announced · Maersk / Exports from Egypt / Booking fee / $47 / $94 (special equipment) / reported 1 Dec | cn_maersk_fee | T |
| 3 | $6,515 Far East → Med, Xeneta mid-high (where shippers pay up for space) 3 Dec | xeneta | P |
| 3 | $3,522 Asia → North Europe, Freightos FBX Freightos | freightos | P |
| 3 | ~$7,500 Asia → US West Coast, Freightos FBX 1 Dec | freightos | P |
| 3 | $855 Gap between Xeneta's Med mid-high and mid-low (was $486) 3 Dec | xeneta | P |
| 4 | Suez's best November in years: $780m: The Suez Canal Authority says 1,550 ships transited in November, up 33.6% on a year earlier, carrying 94.4m net tonnes (+95%) and paying $780m, against $380m in November 2025 (+105%). Alphaliner says Gemini, the Maersk–Hapag-Lloyd network, has now moved its whole Far East–Europe network back to Suez, The Loadstar reports; Hapag-Lloyd's CEO told Reuters its own return will be … | sca_nov, ls_gemini, zw_hl, ls_premier, zw_jed, gc_pirates | P + T |
| 4 | Chart “The canal's income has doubled”: November 2025 380; November 2026 780. Transits 1,160 → 1,550 (+33.6%); net tonnage 48.8m → 94.4m (+95%). | sca_nov | P |
| 4 | 1,550 Suez transits in November (+33.6% y/y) SCA, 3 Dec | sca_nov | P |
| 4 | 5 Jan Premier Alliance FE3 first Suez transit The Loadstar | ls_premier | T |
| 4 | 19 days DHL OceanExpress Shenzhen → Koper via Suez Container News | cn_dhl | T |
| 4 | Dec–Mar Gulf of Aden piracy risk season JMIC via gCaptain | gc_pirates | T |
| 4 | Reuters reports that the sanctioned Russian ro-ro *Baltic Leader*, bound for Port Said, is presumed sunk about 180 km north of El Alamein after an attack on 11 November that unnamed sources attribute to Ukraine; its 15 crew were rescued. Reuters could not confirm the attack, and neither Russia nor Ukraine commented. | gc_baltic | T |
| 4 | The IMO now counts 151 confirmed ship incidents in and around the Strait since 28 February, and 26 seafarers killed. An LNG carrier, the *Glasgow*, was hit by a projectile on 2 December, and on 4–5 December UKMTO reported three tanker incidents east of Fujairah, in the Gulf of Oman, outside the Strait; crews were reported safe. UKMTO counted 339 transits in the week to 25 November, about 65% below pre-war levels. | gc_imo151, gc_glasgow, gc_fujairah | T |
| 4 | 151 confirmed incidents in the region; 26 seafarers killed IMO, 3 Dec | gc_imo151 | T |
| 4 | 239 ships on Iran's “non-compliant” list (was 126) Ambrey via gCaptain | gc_toll | T |
| 4 | US Central Command says its forces destroyed Iranian mine-laying sea drones on 29 November and 3 December and that the main transit routes “remain clear of sea mines”. Iran's Revolutionary Guards said several tankers hit mines; Reuters could not verify those claims. Lloyd's List Intelligence says about 30% of monthly transits on Iran's northern route are now ships not linked to Iran. | gc_centcom, gc_toll | T + R |
| 5 | No global carbon price for shipping until 2030: The IMO's environment committee (MEPC 85, 30 November–4 December) did not adopt the Net-Zero Framework. gCaptain reports that the new path is a draft legal text in January, possible adoption in October 2027, entry into force in 2029 and application from 1 January 2030. The shipping chambers ICS and WSC welcomed the progress; WSC says liner shipping has invested more … | gc_mepc85, ics_mepc85, wsc_mepc85, imo_cal | P + T |
| 5 | Chart “What a tonne of fuel costs now”: Global 20 Ports · 27 Nov 824.5; Global 20 Ports · 4 Dec 818.0; Fujairah 799.5; Singapore 838.0; Rotterdam 655.0. MGO averaged $1,291.50 per tonne; Brent $91.47 a barrel on 4 December. | sb_prices | P |
| 5 | Bunkers drift lower; Q1 surcharges reset: VLSFO averaged $818 a tonne across Ship & Bunker's Global 20 Ports on 4 December, down $6.50 in a week; Fujairah was $799.50. The MABUX world index fell $86 in November. ONE has published its first-quarter 2027 bunker surcharges, effective 1 January. | sb_prices, cn_mabux, cn_one_obs | P + T |
| 5 | Fewer cancelled sailings, more congestion: Drewry expects 37 of 723 sailings on the main East–West trades to be cancelled between 7 December and 10 January, 5%; only 16% of them are on Asia–North Europe and the Med. Hapag-Lloyd's CEO says port congestion is now the main challenge. Lines are switching UK calls to Liverpool, and Maersk is moving Rijeka cargo by rail to inland Serbian and Hungarian terminals. | drewry_cst, ls_gemini, cn_liverpool, cn_rijeka | P + T |
| 5 | Chart “From the Far East, the Med now pays most into Europe”: → North Europe 3839; → Med 6048; → US West Coast 7484. Transpacific rates fell; Asia–Europe and Med rose (Xeneta). | xeneta | P |
| 5 | US regulator acts against MSC and ZIM: The US Federal Maritime Commission has ordered MSC and ZIM to show cause over an unfiled 2024 agreement it says covers capacity and blank sailings; responses are due 2 February. No wrongdoing has been determined. | gc_fmc | T |
| 5 | Dardanelles shut for a night: A sanctioned Russian tanker sailing in ballast from Egypt to Georgia lost power and hit a pier of the Çanakkale Bridge on 1 December; traffic through the Dardanelles was suspended until it was refloated on 2 December. | gc_dardanelles | T |
| 5 | 37 / 723 East–West sailings cancelled, 7 Dec–10 Jan (5%) Drewry, 4 Dec | drewry_cst | P |
| 5 | 3% Gemini's projected blank-sailing rate, the lowest Drewry | drewry_cst | P |
| 5 | 4 ships freed by Premier's FE3 and FP2 Suez return (15→13, 21→19) Alphaliner via The Loadstar | ls_premier | T |
| 5 | $825.35 MABUX world VLSFO index end-November (was $911.35) Container News, 2 Dec | cn_mabux | T |
| 6 | Rates hit the year's highs as demand cools: Xeneta's November figures show air cargo demand up 3% year on year, down from 6% in October, with capacity flat. Its global spot rate rose 8% in the month to $3.50 per kg, 32% above last year. Asia–Europe capacity routed via the Middle East is still 22% below a year ago. Xeneta asks whether this is “the first sign of a weakening market”. TAC Index's global Baltic Air … | xen_air, tac_dec, acn_novhigh | P + T |
| 6 | My Freighter has started a weekly freighter from Cairo to Liège for fresh fruit and vegetables, STAT Times reports. The report does not give the aircraft, the payload or the first flight date, so check the schedule before booking. | st_myf | T |
| 6 | Chart “What a kilo costs to fly”: Hong Kong → North America (TAC) 8.29; NE Asia → North America (Xeneta) 6.88; Hong Kong → Europe (TAC) 5.86; Global spot (Xeneta) 3.5; Frankfurt → North America (TAC) 3.28. TAC figures are November monthly averages; Xeneta's are November spot averages. | acn_novhigh, xen_air | P + T |
| 6 | $3.50/kg Global air spot rate, November (Xeneta) 4 Dec | xen_air | P |
| 6 | +3% Air demand growth, November (October +6%) Xeneta | xen_air | P |
| 6 | −22% Asia–Europe capacity routed via the Middle East Xeneta | xen_air | P |
| 6 | −26% Jet fuel, month to 27 Nov (+58% y/y) TAC, citing IATA/Platts | tac_dec | T |
| 6 | Xeneta expects air demand to grow 2–4% in 2027 and supply 3–5%, with rates 5–10% lower, mostly in the second half “as Gulf capacity returns”. Asia–Europe is “the main drag”: China's low-value and e-commerce exports to Europe fell 55% year on year in October, after the EU's €3 per-item duty and €2 handling fee. | xen_air | P |
| 6 | A new US rule for foreign importers from 5 January: From 5 January foreign companies acting as US Importer of Record must be validated under the US customs security programme CTPAT, or use a validated broker, the Airforwarders Association says; CBP found more than 60,000 non-compliant foreign importers and only 643 of 3,100 active brokers validated. The association asked for a delay to 31 July 2027. | acn_usimport, st_afa | T |
| 6 | India's airfreight hub jams: Freighters are avoiding Navi Mumbai's new airport and ex-Mumbai rates are up at least 20% since September, The Loadstar reports. Lufthansa Cargo restarted Navi Mumbai freighters on 5 December; Air France-KLM moved its freighters to Bengaluru. | ls_mum, acn_lh_nmi, acn_afkl | T |
| 7 | A rush before the new US duties: Air analytics firm Aevean estimates that about 69% of US air imports by weight from the 14 economies named in the proposed Section 301 tariffs would face higher duties. Dimerco expects air demand to spike before Christmas and after New Year; comments on the proposals close on 5 January and hearings start in late January. | acn_tariff, acn_dimerco | T |
| 7 | Data centres are now 5% of air cargo: Aevean puts data-centre air cargo at about 107,000 tonnes a month, roughly 5% of global volume, The Loadstar reports in an analysis piece; Dimerco warns the Taiwan–US AI boom will not repeat in 2027. | ls_wash, acn_dimerco | T |
| 7 | DHL's Black Week record: DHL Express handled more than 10.2m shipments in Black Week, about 23% more than in a typical week, and DHL's German parcel network handled about 12.8m parcels on 1 December, its busiest day of the year, STAT Times reports. | st_dhlbw | T |
| 7 | Deals and moves · 30 Nov–4 Dec · FedEx / Orders 8 Boeing 777Fs and 8 777-8Fs to replace MD-11s by 2032 | acn_fedex | T |
| 7 | Deals and moves · 30 Nov–4 Dec · Turkish Cargo / Signs MoU with Shenzhen airport; seven weekly freighters | acn_tk | T |
| 7 | Deals and moves · 30 Nov–4 Dec · Dachser and HPT / Buy 60% of Danish forwarder JN Spedition | st_dachser | T |
| 7 | Deals and moves · 30 Nov–4 Dec · Delmar / Buys the assets of TullTrans Global Logistics | acn_delmar | T |
| 7 | Deals and moves · 30 Nov–4 Dec · WiseTech / Denies reports that it is for sale | ls_wtc | T |
| 7 | Deals and moves · 30 Nov–4 Dec · Freightos / Founder challenges the board before the 16 Dec AGM | ls_fos | T |
| 7 | Converted 777s lease for over $800,000 a month: Appraiser IBA puts monthly leases for converted 777 freighters “well north” of $800,000, and estimates the Middle East conflict hit about 12% of capacity; IATA data cited by IBA show Middle East–Europe traffic down 16.6% in January–August. | ls_777 | T |
| 7 | East African exporters find new lanes: DHL Express says its new-energy business in sub-Saharan Africa is up 20% year on year, including solar exports from Kenya and Nigeria to the US; Kenya Airways says flowers, fruit and vegetables to Europe remain its strongest demand. | ls_eaf | T + R |
| 7 | 16 widebody freighters ordered by FedEx to replace MD-11s Air Cargo News, 2 Dec | acn_fedex | T |
| 7 | 107,000 t data-centre air cargo a month, about 5% of global volume Aevean via The Loadstar | ls_wash | T |
| 7 | ~12% of global air cargo capacity hit by the Middle East conflict at the start IBA via The Loadstar | ls_777 | T |
| 7 | 69% of US air imports by weight from the 14 economies facing higher duties Aevean via Air Cargo News | acn_tariff | T |
| 8 | The new US tariffs are on the record. The January cliff is unchanged: The US Trade Representative's 14 proposed Section 301 actions on “structural excess capacity”, announced on 25 November, were published as separate Federal Register notices on 3 December. The China notice proposes “additional duties on all products of China except as provided in this notice”; the EU notice uses the same formula. None is a final … | fr_301_cn, fr_301_eu, fr_list, fr_portfee, gc_truce, fr_poly | P + T |
| 8 | Policy tracker · as of 7 December · US “overcapacity” tariffs (14 economies) / Published 3 Dec; comments open / 5 Jan / 25 Jan 2027 | fr_301_cn, fr_301_eu | P |
| 8 | Policy tracker · as of 7 December · US port fees on Chinese ships (Section 301) / Suspended; no extension found / 9 Jan 2027 | fr_portfee, fr_list | P |
| 8 | Policy tracker · as of 7 December · China's countermeasures on US goods / Suspended; no change verified / 10 Jan 2027 | gc_truce | T |
| 8 | Policy tracker · as of 7 December · IMO Net-Zero Framework / Not adopted; draft text due / Jan 2027 · Oct 2027 | imo_cal, gc_mepc85 | P + T |
| 8 | Policy tracker · as of 7 December · EU CBAM in Norway & Iceland / Agreed / 1 Jan 2027 | ec_cbam_no | P |
| 8 | Policy tracker · as of 7 December · EU CBAM: 417 more steel & aluminium goods / Political deal 1 Dec; adoption pending / 1 Jan 2028 | taxud_news, eam_cbam | P + T |
| 8 | Policy tracker · as of 7 December · EU waste exports to non-OECD (incl. scrap) / Stop unless country listed / 21 May 2027 | eam_mp_ets | T |
| 8 | EU lawmakers agreed on 30 November to extend the carbon border levy, CBAM, to 417 downstream products made with steel and aluminium from 1 January 2028, the Commission said. EnterpriseAM, citing the Commission's release, says covered imports would rise from €111bn to about €265bn; the products have not been named. CBAM's definitive regime has applied since January 2026; from 2027 certificate prices are published … | taxud_news, eam_cbam, taxud_def, taxud_price | P + T |
| 8 | Sources: EnterpriseAM; Container News; Federal Register; CBP via Air Cargo News; DG TAXUD; Reuters via gCaptain. Full references on pages 14–15. | eam_mp_ets, cn_maersk_pss, cn_msc_dec2, fr_301_cn, fr_portfee, gc_truce, ec_cbam_no, acn_usimport | P + T |
| 9 | Chart “What a CBAM certificate costs”: Q1 2026 75.36; Q2 2026 75.28; Q3 2026 82.32. Quarterly prices so far. The Q4 price is due on 4 January; from 2027 prices are published weekly. | taxud_price | P |
| 9 | 18.4m b/d Gulf oil loadings, 1–25 Nov (>83% of pre-war) Vortexa via Reuters | gc_gulfexp | T |
| 9 | 20+ nations agree to step up shadow-fleet boardings Paris, 4 Dec | gc_paris | T |
| 9 | 6 / 22 ships and seafarers held by pirates, W. Indian Ocean IMO chief at the UN, 3 Dec | mi_unsc | T |
| 9 | ~3,000 ships on Russia's register; Putin fast-tracks more Reuters, 3 Dec | gc_putin | T + R |
| 9 | Boardings reach the Arabian Sea: The EU's Operation Atalanta made its first flag check on a suspected Russian shadow-fleet tanker in the Arabian Sea on 1 December, found it flagless and let it continue. On 4 December more than 20 countries agreed in Paris to step up boardings and to target Russia's imports of refined products from third countries; the US was not on the published list. President Putin signed a … | gc_atalanta, gc_soufia, gc_paris, gc_putin | T + R |
| 9 | A lasting premium on gas: Gulf crude and product loadings averaged 18.4m barrels a day in 1–25 November, about 1m below October, Vortexa data show. QatarEnergy said parts of its North Field expansion will be delayed because equipment cannot be shipped through Hormuz. Vitol said buyers “saw about 20% of the world's LNG disappear”. EnterpriseAM reports OPEC+ kept output flat through the first quarter. | gc_gulfexp, gc_qatar, gc_vitol, eam_opec | T |
| 9 | A Houthi peace offer, and more missiles: The Houthis' political leader said the group sent Saudi Arabia a peace proposal through Omani mediators, calling for a full ceasefire and the reopening of ports and airports, EnterpriseAM reports; Riyadh had not replied. On 1 December Saudi air defences said they intercepted two cruise missiles, 11 drones and a ballistic missile. | eam_mp_houthi | T + R |
| 9 | The UN hears from the sea: At a UN Security Council debate on 3 December the IMO's Secretary-General said six hijacked ships and 22 seafarers are still held in the western Indian Ocean. The naval reporting centre JMIC rates the Gulf of Aden threat “substantial” and expects conditions to favour pirates through March. | mi_unsc, gc_pirates | T |
| 9 | UNCTAD: no trade growth this year: UNCTAD expects seaborne trade to be flat in 2026 and to grow 3.2% in 2027; Cape diversions have made Asia–Europe voyages about 30% longer. At the WTO, the Director-General called 2027 “a pivotal preparatory year” before the next ministerial conference in 2028. | gc_unctad, wto_tnc | P + T |
| 10 | From Thursday, a Damietta relay carries EU carbon for the whole voyage: From 10 December the EU treats Damietta and Abu Qir as “neighbouring container transshipment ports” under its Emissions Trading System, alongside East Port Said and Morocco's Tanger Med. A stop at a listed hub “no longer counts as a port call”, EnterpriseAM explains, “so the voyage is counted from the last unlisted port, often in Asia”. For a … | eam_ets1, eam_mp_ets | T |
| 10 | Chart “Activity shrinks faster”: October 47.2; November 46.4. A five-month low. Input-cost inflation hit its highest since July 2018; firms named freight and energy costs among the drivers. | zw_pmi | T |
| 10 | 11 Dec IMF Board on the final reviews: about $2.3bn EnterpriseAM, Arab Finance | eam_imf1, eam_imf2, zw_imf | T |
| 10 | 17 Dec CBE rate meeting; rates rose 100 bp in late October EnterpriseAM; S&P Global | eam_cal, zw_pmi | T |
| 10 | ~54.46 EGP per USD (no bank or CBE rate could be read) EnterpriseAM, 1 Dec | eam_fx | T |
| 10 | EGP 242bn primary surplus, July–September Finance Ministry via Arab Finance | zw_fis | T |
| 10 | **7–10 Dec:** Food Africa, Fresh Africa and Interpack MEA, EIEC, Cairo. | eam_cal | T |
| 10 | **17–20 Dec:** Handling Expo, MacTech and Airtech, EIEC. | eam_cal | T |
| 10 | **From 23 Jan:** Baghdad International Fair, with Egypt taking part. | zw_iq | T |
| 10 | The IMF's Executive Board meets on Friday 11 December on the eighth and final review of Egypt's loan programme and the third climate-facility review, EnterpriseAM and Arab Finance report. Approval would release about $1.5bn plus up to $800m. The programme expires on 15 December. The Fund wants the exchange rate kept flexible, with the CBE stepping in only against “excessive volatility”, and timely fuel-price … | eam_imf1, eam_imf2, zw_imf | T |
| 10 | The President has asked for the final details of the 2027–2030 Economic Transformation Programme to be announced at Cairo University on 12 December. | zw_pres | T |
| 10 | **Gulf certificates at home:** a three-year deal lets factories test for Saudi SASO, G-Mark and energy-efficiency certificates in Egypt, without sending samples abroad. | zw_gcc | T |
| 10 | **Forwarding deal:** the Competition Authority cleared MSC-owned AGL's purchase of Egytrans Nosco without conditions; the tender-offer deadline is 21 December. | eam_agl | T |
| 10 | **Fuel tankers:** the President floated doubling the tanker fleet to about 7,000 so tankers can run in set hours, at a cost of EGP 25–30bn. | zw_tanker | T |
| 10 | **No new customs, ACI or Nafeza decree** dated 30 November–6 December was found on any page we could read. | (search result: none found) | N |
| 11 | More Jeddah links for Sokhna and Safaga: Folk Maritime has added slot charterers: Yang Ming will sell a weekly Sokhna–Jeddah service as Red Sea Express, and Arkas a Safaga–Jeddah sailing every ten days. COSCO's RES1 shuttle runs one ship of about 1,800 TEU every nine days, smaller than the “up to 2,200 TEU” reported last week. CU Lines now runs its China–Jeddah–Sokhna loop alone, and Wan Hai joins Emirates … | cn_folk, cn_sokhna, cn_rex, cn_irc2 | T |
| 11 | EMED2 keeps Port Said and Alexandria: CMA CGM's EMED2 has dropped Antalya and Iskenderun and now runs Beirut–Port Said–Alexandria–Limassol–Tripoli–Lattakia with two ships of about 1,000 TEU. Arkas leaves Hapag-Lloyd's Damietta–West Africa WAX loop; Hapag-Lloyd keeps the full rotation. ZIM's Israel–Black Sea loop, now with DP World slots, still has no Egyptian call. | cn_emed2, cn_wax, cn_lbx | T |
| 11 | Steel's two EU problems: The CBAM extension to 417 steel- and aluminium-heavy products from 2028 (page 8) reaches Egypt's metal fabricators. Separately, five steelmakers, including Ezz and Suez Steel, back the government's push against a proposed EU cut-off of scrap exports to Egypt: the EU stops waste exports to non-OECD countries from 21 May 2027 unless they qualify for its list, due by end-2026. | eam_cbam, eam_scrap, eam_mp_ets | T |
| 11 | Gas planned a year ahead: The Petroleum Minister briefed the President on securing gas and crude “throughout 2027”, combining existing contracts with new multi-year supply deals. Egypt produced 3.09bn cubic metres of gas in September, 12.5% less than a year earlier (JODI via Reuters). BP and XRG's joint venture Arcius plans $1bn next year to bring the Harmattan field on stream before mid-2028. | zw_pres, zw_gas, eam_arcius | T |
| 11 | Trucks to Iraq, garments to Kenya: Egypt and Iraq discussed easier entry for Egyptian trucks into Iraq and “activating” their free trade agreement; no rule has been published. Egypt and the UK discussed rules of origin and customs cooperation. Garment exports are expected to pass $4bn this year, and a 30-company mission goes to Kenya with containers shipped to Nairobi. | zw_iq, zw_uk, zw_rmg | T |
| 11 | New plants near the ports: Prometeon plans about $550m for a new tyre plant in Alexandria adding 1.5m truck and construction tyres a year; its existing plant exports nearly 70% of its output. China's Jushi is weighing a $1.4bn fibreglass base at Sokhna, with nothing decided. SCZONE signed a contract for a ship-waste reception facility at East Port Said. | zw_prometeon, eam_jushi, sca_waste | P + T |
| 11 | Fewer wheat cargoes this season: The Cabinet raised local wheat procurement prices to up to EGP 2,850 per ardeb. Daily News Egypt, citing USDA and S&P Global, says imports are forecast to fall about 23% to 12m tonnes this season; 2.37m tonnes arrived in the first four months against 5.26m a year earlier. | zw_wheat | T |
| 12 | Sources: EnterpriseAM (EU ETS), Container News (Maersk, CMA CGM, MSC, ONE), The Loadstar (next round), Air Cargo News (US rule). | eam_ets1, cn_maersk_pss, cn_cma_pss, cn_msc_dec2, ls_fak, cn_one_obs, acn_usimport | T |
| 12 | Benchmark Asia–Egypt quotes against $5,600–6,000 per 40ft spot (Drewry, Freightos, Xeneta), dated 1–3 December. | drewry, freightos, xeneta | A (advice on cited facts) |
| 12 | Book Asia cargo to sail before 14 December where you can. | cn_maersk_pss, cn_msc_dec2 | A (advice on cited facts) |
| 12 | Keep quotes short-dated: Freightos says the rise is likely driven more by blank sailings and congestion than by demand, which can reverse. | freightos | A (advice on cited facts) |
| 12 | Price FX risk around 11, 15 and 17 December: IMF, programme expiry, CBE. | eam_cal, eam_imf1 | A (advice on cited facts) |
| 12 | To the EU via a relay: ask for the ETS line on bookings sailing after 10 December. | eam_ets1 | A (advice on cited facts) |
| 12 | Steel and aluminium goods to the EU: start collecting verified emissions data now for 2028. | eam_cbam | A (advice on cited facts) |
| 12 | Appliances to the Gulf: SASO and G-Mark tests can now be done in Egypt. | zw_gcc | A (advice on cited facts) |
| 12 | To the US on DDP terms: confirm CTPAT before 5 January. | acn_usimport, st_afa | A (advice on cited facts) |
| 12 | Check whether two Jeddah feeder quotes are the same Folk ship. | cn_folk | A (advice on cited facts) |
| 12 | Screen charters for the Iranian route and Iran's “non-compliant” list. | gc_toll | A (advice on cited facts) |
| 12 | Keep a 9–10 January reopener in Asia- and US-lane quotes. | fr_portfee, gc_truce | A (advice on cited facts) |
| 12 | Fix air contracts short or index-linked: rates are at the year's highs. | xen_air, tac_dec | A (advice on cited facts) |
| 13 | The next eight weeks · 7–10 Dec / Food Africa, Fresh Africa, Interpack MEA, Cairo / Food export buyers in town | eam_cal | T |
| 13 | The next eight weeks · 10 Dec / Damietta, Abu Qir on EU ETS transshipment list / Carbon cost on Europe legs | eam_ets1 | T |
| 13 | The next eight weeks · 11 Dec / IMF Board: final reviews, about $2.3bn / FX liquidity | eam_imf2, zw_imf | T |
| 13 | The next eight weeks · 12 Dec / 2027–2030 Economic Transformation Programme announced / Policy direction after the IMF | zw_pres | T |
| 13 | The next eight weeks · 14 Dec / Maersk Med PSS $2,000; CMA CGM N. Europe PSS / Asia–Egypt cost | cn_maersk_pss, cn_cma_pss | T |
| 13 | The next eight weeks · 15 Dec / MSC East Med FAK $7,500; IMF programme expires / Rates; the pound | cn_msc_dec2, eam_cal | T |
| 13 | The next eight weeks · Mid-Dec / ESL–Wan Hai India–Jeddah–Aqaba service starts / India–Red Sea options | cn_irc2 | T |
| 13 | The next eight weeks · 16 Dec / Freightos annual meeting / Rate-index provider governance | ls_fos | T |
| 13 | The next eight weeks · 17 Dec / CBE Monetary Policy Committee / Rates and the pound | eam_cal | T |
| 13 | The next eight weeks · 17–20 Dec / Handling Expo, MacTech, Airtech, Cairo / Warehouse and handling kit | eam_cal | T |
| 13 | The next eight weeks · 21 Dec / AGL tender-offer deadline for Egytrans Nosco / MSC enters Egyptian forwarding | eam_agl | T |
| 13 | The next eight weeks · 1 Jan 2027 / Q1 bunker surcharges; CBAM in Norway & Iceland; min. wage EGP 8,500 / Fuel and local costs | cn_one_obs, ec_cbam_no, eam_cal | P + T |
| 13 | The next eight weeks · 5 Jan 2027 / US tariff hearing requests due; CBP importer rule; Premier FE3 via Suez / US trade; Suez capacity | fr_301_cn, acn_usimport, ls_premier | P + T |
| 13 | The next eight weeks · 9–10 Jan 2027 / US port-fee pause and China's truce end / Transpacific surcharge risk | fr_portfee, gc_truce | P + T |
| 13 | The next eight weeks · January 2027 / IMO draft legal text on shipping carbon / Next step to 2030 rules | gc_mepc85 | T |
| 13 | The next eight weeks · 23 Jan 2027 / Baghdad International Fair opens / Egypt–Iraq trade | zw_iq | T |
| 13 | The next eight weeks · 25 Jan 2027 / USTR hearings on the new tariffs begin / Final rates may follow | fr_301_cn | P |
| 13 | The next eight weeks · 29 Jan 2027 / EU pesticide limits cut to detection level / Fresh produce exports | eam_cal | T |


## Not verified, and how the edition handles each

- **Official CBE or bank USD/EGP rate, 30 Nov–6 Dec.** cbe.org.eg sits behind a web firewall, and every bank site was refused. The edition uses EnterpriseAM's "about EGP 54.46" of 1 December, which the source gives undated, and labels it. An aggregator mid-rate of 53.92 was not used.
- **IMF Board date of 11 December.** imf.org was refused. The date rests on EnterpriseAM and Arab Finance, and is attributed to them.
- **The EU ETS implementing act listing Damietta and Abu Qir** (its number, annex and date). EUR-Lex and the Commission were refused. The edition reports the listing as EnterpriseAM's account, and says "reported" wherever the date appears.
- **Hapag-Lloyd's Q1 2027 Marine Fuel Surcharge.** It was not found on any readable page. The briefing letter says so, and next week's issue will follow it up.
- **Maersk booking fee start date.** It was reported on 1 December, but its start date was not legible on the fetched page. The text says so.
- **Houthi claim of an attack on Jeddah port, 29 November.** Read via Reuters on Zawya. It is reported as a claim: Saudi Arabia has not confirmed it, and we found no damage report.
- **Iranian mine-strike claims, 1–4 December.** They are reported only as claims. Reuters could not verify them.
- **Freightos on what is driving the rise.** Freightos says prices are "likely" climbing more on blank sailings and congestion than on volume. The toolkit was corrected to say "likely" before staging.
- **Section 301 rates and exemptions.** The publication on 3 December was confirmed from Federal Register metadata and abstracts. The full text sits on a blocked host. Rates are therefore given as announced on 25 November.
- **WorldACD week 48.** It was only on refused hosts and was not used.
- **Customs, ACI, Nafeza and GOEIC decrees, and export-rebate payouts, dated 30 Nov–6 Dec.** None was found, and the hosts that would carry them were refused. Page 10 says that no decree was found.

## Removed or cut (and why)

- **Removed during the factual check and the layout check**, with their footnotes:
  - the SCA–Denmark sentence and its source (`sca_dk`)
  - Container News sources replaced by primary or later reports (`cn_sca_nov`, `cn_houthi`, `cn_indices`, `cn_premier`)
  - geopolitics items dropped when page 9 was rebalanced (`ustr_2dec`, `mi_toll`, `eam_mp_iran`, `mi_f16`, `gc_imo_us`, `mi_temryuk`, `gc_eulng`)
  - the "(page 11)" landbridge cross-reference, which pointed to nothing
- **Cut for space:**
  - the Hormuz and Black Sea briefs on page 9 (Hormuz is covered on page 4)
  - two duplicate Hormuz tiles (339 ships; 3 attacks)
- **Not used:**
  - G20 summit dates and the Trump–Xi meeting (snippets only)
  - MOFCOM reaction (refused host)
  - EgyptAir Cairo–Haikou–Dubai A330F (aeroroutes.com refused)
  - Emirates Milan–New York freighter (dated outside the window)
  - Nvidia filing (paywalled)
  - Maersk 2027 threat assessment (too little text)

## Follow-ups from Voyage 003

The briefing letter on page 2 reports back on last week's four follow-ups:
- the mid-December Asia–Egypt increases: the market is moving towards them (Drewry Shanghai–Genoa +16%);
- the IMO carbon talks: no deal, and no global carbon price before 2030;
- the IMF: its Board meets on 11 December (as reported);
- Hapag-Lloyd's 2027 fuel surcharge: not found on any page we could read, and kept on the list.

## Brand and build checks

- **Logo.** `brand/rockit-logo.svg` (vector) on the light cover, the back page and every footer. The web cover, the carousel slides and the 4:3 cover use the owner's logo on white or paper. There is no dark panel behind the logo.
- **Gold.** The `gold-swoosh` gradient is used on rules, chart bars, timeline markers and the back-page bar. Small gold text on light surfaces uses #8a6514.
- **Overflow check.** `render_edition.js` exited 0, with spare space on every page. Every page PNG was reviewed visually, in pairs. The following were fixed:
  - the page 8 title wrap and the timeline label collisions;
  - empty areas on pages 3, 5, 6 and 7, now filled with verified tiles and panels.
- **Web assets.** 8 charts, the timeline, the 4:3 cover and 8 carousel slides were rendered and reviewed.
