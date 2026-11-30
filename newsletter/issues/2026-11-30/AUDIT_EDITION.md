# Audit: The Rockit Manifest, Voyage 003 (full edition, 30 November 2026)

**Method.** Sunday staging (29 Nov) did not run: the scheduled task fired while this session's worker was down. The issue was staged and released on Monday 30 Nov after the owner said "Go". Four research desks worked in parallel on 30 November 2026: ocean, air & logistics, geopolitics, and Egypt & region.
- Every item was found by search, then read on the fetched page (plain `curl -sL`, text extracted with `python3 -I`).
- The notes, with URLs, dates, verbatim quotes and statuses, are in `research/`.
- Search snippets alone were never used.
- The edition cites 110 sources (list on pages 14–15). Source ids map to `SOURCES` in `part_ocean_air.py`, `edition_geo.py` and `edition_content.py`.

**Status key:** P = primary source read; T = trade or press report read; R = claim by a party to a conflict, reported as such; S = secondary digest only, attributed in text. Figures marked "our arithmetic" are derived from quoted numbers and labelled so in the text.

## Claims by page

| Page | Claim | Source id(s) | Status |
|---|---|---|---|
| 1, 2, 3 | Drewry WCI $4,032 (−3%, 5th weekly fall); Shanghai–Genoa $4,802 (+8%); Rotterdam $3,485; carriers' Asia–Med FAKs $6,400–6,800 from 1 Dec; 60 Suez transits last week (types not stated) | drewry | P |
| 3 | Genoa 19 Nov $4,436, Rotterdam $3,496 (Voyage 002 reading); Genoa premium $940 → $1,317 (our arithmetic) | drewry19, drewry | P |
| 1, 2, 3 | Freightos FBX13 Asia–Med +20% to ~$5,200, daily +$300, "backslide" warning | freightos25 | P |
| 2, 3 | Xeneta FE→Med $5,114 (+1.2%), $1,721 above N. Europe; Sand expects +10–15% early Dec (attributed forecast); FE→Med offered capacity +6.7% | xeneta27 | P |
| 1, 2, 3, 12 | MSC FE→E. Med FAK $5,600/$7,500 from 15 Dec (to 31 Dec at the latest); Libya/Algeria/Tunisia $7,500/$9,500; Casablanca $6,600/$8,300; carbon $20 + $133/TEU, piracy & Suez per 4 Nov advisory | cn_msc_dec2 | T |
| 3, 12 | MSC FE→E. Med FAK $5,100/$6,500, 1–14 Dec | cn_msc_fak (Voyage 002) | T |
| 1, 2, 3, 12, 13 | Maersk FE→Med PSS $750/$1,500 → $1,000/$2,000 from PCD 14 Dec; N. Europe $500/$1,000 (1 Dec) → $750/$1,500; Egypt scope assumed, said in text | cn_maersk_pss | T (PARTIAL on scope) |
| 3 | CMA CGM South Asia FAK from 15 Dec: Med $4,700–5,300, N. Africa $5,700–6,300 (same per 20'/40') | cn_cma_sa | T |
| 12 | Hapag-Lloyd Egypt/E. Med $6,600/40' from 1 Dec; new MFS from 1 Jan 2027, Q1 published 1 Dec | cn_hapag_fak, sb_hapag_mfs (Voyage 002) | T |
| 1, 2, 4, 10 | Suez 1–24 Nov: 1,194 transits (+34.8%), 72m net t (+92.2%), $593m (+101.2%) vs 886 / 37m / $295m | sca_rev, cn_suez_rev | P |
| 4 | Hapag-Lloyd 30 transits Aug–Nov; Evergreen agent talks on "full return", no timetable | sca_hapag, sca_evergreen, cn_evergreen | P |
| 2, 10 | Maersk CEO told Sisi the "entire network" returns "over the coming months" | zw_maersk | T |
| 4 | FAL1 westbound via Suez (DynaLiners); Gemini NE1 first Suez sailing ~4 Dec | cn_fal1, cn_gemini | T |
| 1, 2, 4, 11 | Houthis threatened Saudi Red Sea ports incl. Jeddah, 29 Nov, over alleged Saudi strike on Ras Isa; coalition "military response", Ras Isa strike not confirmed | gc_houthi29 | T + R |
| 1, 4 | *Marsa Virgo* boarded ~64 nm SW of Balhaf, 28 Nov; 19 crew safe; ≥16 Somali piracy attacks since April (Splash); attackers unconfirmed (Reuters) | gc_marsa, sp_marsa | T |
| 4 | Combined Maritime Task Force: framework in 2027, no deployment date | gc_cmtf | T |
| 1, 2, 4 | JMIC: 7 tankers struck 16–22 Nov + 3 more (UKMTO) + bulker off Khor Fakkan; 114 escorted transits 19–21 Nov (38/day) vs ~138/day 2025; ~218 ships waiting; IMO 141 incidents, 25 deaths; 26 tugs blacklisted | gc_hormuz24 | T |
| 1, 4 | 17 verified tanker strikes in November (JMIC); Iranian mine claims 28–29 Nov unconfirmed | sp_mines | T + R |
| 4 | Swedish Club advice to avoid non-essential transits | gc_swedish | T |
| 4, 8 | CENTCOM disabled *Pacific Archer* 26 Nov; Mokhber quote; Iranian navy "ports are active" | gc_archer | T + R |
| 5 | VLSFO Global 20 Ports $824.50 (27 Nov) vs $838.00 (20 Nov); Singapore $831.50, Rotterdam $687, Fujairah $804; MGO $1,322; Brent $90.84 | sb_prices, sb_prices20 | P |
| 5 | IMO MEPC 85 30 Nov–4 Dec; ISWG ended without compromise text; possible adoption 2027 / in force 2029 (Splash, as an option) | imo_cal, sp_imo | P + T |
| 5 | Sea-Intelligence Oct reliability 46.6% (lowest since Sep 2022); Maersk 61.7%, Wan Hai 21.9%; alliances 66.3 / 65.7 / 41.0 / 40.9 | cn_seaint | T |
| 5 | Drewry: 47 blank sailings of 725, weeks 49–53 | drewry_blank | P |
| 5 | Ningbo–Middle East $5,243.69/FEU in Oct (+453.5% y/y); NCFI Red Sea +168.7%; Maersk FE→ME PSS $1,000/TEU since 16 Nov | cn_ningbo_me | T |
| 5 | French CGT 72-hour tug strike threat; 6 Nov Fos stoppage; Jordan extends Aqaba rule suspension; MSC short-sea PSS from 7 Dec | sp_tugs, sp_aqaba, cn_msc_ss | T |
| 5 | Maersk orders twelve 24,000 TEU ships (2030–31); UNCTAD 0% seaborne, +3.3% containers | cn_maersk24k, cn_unctad | T |
| 1, 6 | IATA October: CTK +4.6%, ACTK +0.3%; Africa −3.4% / −8.3%; ME carriers +1.9%; Europe–ME −17.9%, ME–Asia −12.7% (8th month); Asia–N. America +13.5%; Latin America +10.3% | iata_oct | P |
| 2, 6 | WorldACD wk 46 $3.49/kg (+2%, +32% y/y) | acn_rate7 | T |
| 1, 6 | WorldACD wk 47 MESA $4.37/kg (+4%, +70% y/y); Europe–US $4.58/kg (+66%); transatlantic winter capacity −15% | st_rate47 | T |
| 6 | Jet fuel $142.29/bbl (−8.1%); reporting week not dated, said in text | iata_fuel | P (PARTIAL) |
| 6, 12 | EgyptAir Cargo Cairo–Cardiff A330-200F, ~60 t; first flight 26 Nov ~52 t; Swissport; frequency inconsistent, said in text | acn_egy | T |
| 6 | Xeneta 2027 demand +2–4%, rates −5–10% (forecast, attributed); Ti: don't lock November rates | acn_2027, ls_redfri | T |
| 6 | Aevean: Asia+ME → Europe freighter capacity −15% (two weeks to 24 Nov); Budapest −36%, CDG −27%, Liège −24%, Cologne +16%; Rotate: EU e-commerce imports −39% vs June | ls_redfri, acn_tpac | T |
| 7 | DAWB: big forwarders get alternative terms, small ones don't; IATA declined; FIATA call 23 Nov | ls_dawb | T |
| 7 | Shein Europe revenue −27.6% to $2.98bn; local fulfilment >40% → ~50% | fw_shein | T |
| 7 | Lufthansa Cargo–Fiege FACL (antitrust pending; €600m hub upgrade); InPost €7.8bn; WiseTech Value Packs (16 customers, one signed); Expeditors tech 35% | acn_lhfra, st_inpost, ls_wtc, fw_expd | T |
| 7 | US chip licences since 19 Nov; Nvidia halt reported by FT via The Loadstar, unconfirmed | ls_nvidia | T (PARTIAL) |
| 7, 12 | BGMEA: 59m garments, $254m of orders moved | ls_bgd | T |
| 7 | Belgian ATC strike 23 Nov (11th in 11 months), ~70 Liège flights; Guarulhos backlog; FAA 757 AD from 28 Dec, >250 of ~450 757s are freighters | ls_belg, ls_gru, acn_757 | T |
| 7 | Kenya Airways view on structural growth (company view) | ls_africa | T |
| 2, 8, 13 | USTR Section 301 "overcapacity" determinations, 14 economies; proposed ceilings as listed; comments 5 Jan, hearings 25 Jan | ustr_301 | P |
| 8 | China rate could double to 40% and final action "as early as January" (anonymous US official); Chinese and EU reactions | gc_s301 | T + R |
| 8 | US–China Board of Trade farm working group met in Beijing | ustr_bot | P |
| 8, 13 | No extension of China ship-fee suspension or 178 exclusions found (FR search 21–30 Nov); ends 9 Jan; China pause ends 10 Jan | fr_api, fr_portfee, gc_truce | P |
| 8, 9, 13 | USTR Brazil: +10% aircraft, sugar for all origins, comments to 30 Dec, hearing 14 Jan; WTO DS646 panel blocked; DSB 17 Dec | ustr_brazil, wto_ds646 | P |
| 8 | AGOA removal intent (Voyage 002); CBAM Norway/Iceland 1 Jan | ustr_agoa, ec_cbam_no | P |
| 8, 9 | Treasury sanctions 23 Nov: 22 entities + 8 individuals, Dubai trading firms | gc_ofac | T |
| 9 | WTO G20: 206 restrictive measures in H1 2026 vs 194 in 2025; export restrictions 4.8% ($711bn) | wto_g20 | P |
| 9 | EU safeguard probe on composite input materials, 23 Nov | wto_sg | P |
| 1, 9 | Merkury sunk at Benghazi (Zelensky claim); Italy rebuke; not coordinated | gc_libya, gc_italy, gc_libya_coord | T + R |
| 1, 9 | Black Sea grain ships struck 26 Nov (Splash, attacker not stated); Ukraine grain 7.6m t vs 11.5m t | sp_baltic | T (PARTIAL: single source) |
| 9 | ADNOC 90-day tanker restriction, 72-hour documents; Ras Tanura drones intercepted 25 Nov (Saudi forces), damage on satellite images | sp_adnoc, gc_rastanura | T + R |
| 9 | Eight associations back EU "No Fees, No Tolls"; >60 countries | sp_tolls | T (PARTIAL: single source) |
| 9 | UK ban on British insurance for Russian LNG from 1 Jan (SEC filing via Splash); IMO 587 false-flag ships | sp_lng, imo_flags | T (PARTIAL) + P |
| 9 | UNCTAD: 0% seaborne trade, tonne-miles +1.5%, orderbook 36% of fleet | sp_unctad | T (PARTIAL) |
| 2, 10, 12, 13 | Damietta and Abu Qir added to EU ETS neighbouring transshipment-port list from 10 Dec; former official's quotes | eam_ets | T (PARTIAL: regulation not read, said in text) |
| 1, 2, 10, 12 | USD 1 = EGP 54.42 (Reuters conversion, 30 Nov); 53.39 official on 12 Nov (Voyage 002) | zw_egp | T |
| 2, 10, 13 | MPC 17 Dec; policy rate 20%; IMF EFF expiry 15 Dec; Cairo trade fairs | eam_cal | T |
| 10 | ~$2.3bn IMF money pending Board (staff-level deal, Voyage 002); no Board date found | eam_imf | T |
| 10 | EGP 30bn 15% facility: EGP 15bn now for working capital | eam_inputs, zw_cabinet | T |
| 10 | Planning Minister: growth 4.9% in 1Q, 5.2–5.4% projected | eam_rostom | T |
| 10 | Trella working on Nafeza for overland freight (company account, said in text) | eam_trella | T |
| 10 | GOEIC admitted to Arso Quality Mark scheme | eam_aqm | T |
| 10 | Egypt asks EU for scrap-list inclusion; Decree 501/2026 | zw_scrap | T |
| 11 | COSCO RES1 Jeddah–Sokhna, up to 2,200 TEU | zw_res1 | T |
| 4, 11 | EGAL adds Antalya; ZIM LBX drops Alexandria (800 TEU ship); Jolly Line adds Sohar; ESL IRC2 from 20 Dec | cn_egal, cn_zim_lbx, cn_jolly, cn_esl | T |
| 11 | Alexandria cruise terminal concession moves ahead | zw_cabinet | T |
| 11 | Jeddah SCT record 242.1k TEU in October | eam_jeddah | T |
| 11 | MSC Saudi landbridge "just over 5k" weekly, target 10k (unit not given); OPEC+ shipping & insurance > a third of cargo value | eam_msc_ksa, eam_mariners | T |
| 11, 13 | EU food rules: 81% of 91 RASFF alerts pesticides; check rates; limits from 29 Jan; MOAH from January | eam_eufood | T |
| 11, 13 | AlexFert gas price 16 Nov–31 Dec (corrects Voyage 002's "early January") | zw_alexfert | T (company disclosure) |
| 11 | Three LNG cargoes turned away; Iraq weighs 10m bbl via non-Hormuz routes; Iraq visas, agreements | eam_lng, eam_iraq, zw_iraq | T |
| 11 | Xin Feng Ming $800m complex, $280m phase 1, ~half for export; Upper Egypt free zones; Beni Suef 133-feddan logistics zone | eam_xfm, zw_fz | T |
| 11 | Egypt–Jordan trade ~$821m to Aug ($648.8m Egyptian exports); Egyptian investment in Africa ~$14bn | zw_jordan, zw_africa | T |
| 11 | Trella $22m pre-Series C, Maersk participating, Egypt loads +40% (company figure); Everest "Terminal 1" warehouse in EGP 15bn+ plan | eam_trella, zw_egp | T |
| 13 | EU rebate phase one ends 31 Dec; minimum wage EGP 8,500 from 1 Jan (Voyage 002 sources) | eam_rebate, eam_wage | T |

## Removed or not used (and why)

- **IMF Executive Board date:** imf.org refused; no fetched page gives a date. The edition says none was found.
- **Official CBE USD/EGP quote, 23–30 Nov:** cbe.org.eg rejects requests. The edition uses Reuters' 54.42 conversion and labels it.
- **EU ETS implementing regulation text** (Damietta, Abu Qir): EUR-Lex and the Commission's climate pages refused. Reported as EnterpriseAM's account.
- **CMA CGM December Asia–Med/North Africa FAK:** snippet only (ajot.com unreachable). The edition says it could not be verified.
- **SCFI of 27 Nov; TAC/Baltic weekly air index; WorldACD wk 47 global $/kg:** not on readable hosts.
- **G20 summit dates (14–15 Dec, Miami):** snippets only. The edition does not give a date.
- **Black Friday/Cyber Monday sales:** Adobe blocked; only forecasts seen. Not used.
- **Export-rebate payouts or briefing outcome; October trade data; customs/ACI/Nafeza decrees in the window; SCA rebate circulars:** none found. The edition says no customs decree was found.
- **Maersk–ONE north–south VSA:** anonymous sources, no carrier confirmation. Not used.
- **WSJ report of Iranian cyberattacks on up to 50 ships:** Reuters could not verify it. Not used.
- **US CBP Egypt antiquities extension, CBP supply-chain ANPRM, BIS Entity List additions:** verified (Federal Register) but cut for space.
- **Cut for space after the build** (verified, footnotes removed with the text):
  - Hapag-Lloyd's suspension of Türkiye petroleum export bookings
  - DSV–Cathay SAF deal
  - Astral/Zeal Navi Mumbai–Nairobi 767F; Norse Atlantic bankruptcy
  - Net FDI $18bn (Finance Minister)
  - Sidra Line *Halima* sinking off Cuba; Giza Ring Road tanker fire
  - SCFI 20 Nov readings; MSC Shaheen/Clanga network changes; Vortexa tanker counts

## Corrections to earlier issues

- **Voyage 002, Egypt & the region (fertiliser):** the higher gas price for fertiliser plants runs to **31 December**, per Alexandria Fertilizers' EGX disclosure, not "until early January" as reported via EnterpriseAM. Page 11 of this issue says so.

## Brand and build checks

- **Logo:** `brand/rockit-logo.svg`, vector, on white covers and in every footer; `rockit-logo.png` on white in the email header and footer. No dark panel behind the logo.
- **Gold:** the `gold-swoosh` gradient on rules, bars and timeline markers. Small gold text on light surfaces uses #8a6514.
- **Overflow check:** `render_edition.js` reported no overflow on all 16 pages after rebalancing. Every page PNG was reviewed visually; label collisions on the cover, page 3, page 7 and the page 8 timeline were fixed.
