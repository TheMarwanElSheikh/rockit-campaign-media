# Research desk: Egypt and MEA region (Mon 23 to Sun 29 November 2026, plus Mon 30 Nov)

Prepared Monday 30 November 2026 for The Rockit Manifest, Issue 003 ("Voyage 003", publishes Monday 30 November).

**Method.** Stories were found with WebSearch and through publisher sitemaps and WordPress JSON feeds. Every figure below was then read on a page fetched with plain `curl -sL` through the environment proxy, and the text was extracted with `python3 -I`. Raw files are in `/tmp/claude-0/-home-user-rockit-campaign-media/e409c415-98de-5b00-884f-7e656e00fd5a/scratchpad/research_egypt/raw/`, and the file names are given per item. No figure comes from a search snippet alone. Where a search snippet was the only evidence, the item is marked UNVERIFIED and is listed at the end.

**Sources that worked this week:**
- **suezcanal.gov.eg (SCA English news pages).** This is new this week: the SCA's own releases of 23, 24 and 29 November were read directly (raw: `sca/*.html`). This gives us a primary source for canal figures.
- **enterpriseam.com** through the WordPress JSON API, Egypt edition (`eam_eg.json`, `eam_eg2.json`, combined text `eam_all.txt`) and Infrastructure edition (`eam_infra.json`, `eam_infra.txt`).
- **zawya.com** English articles, found through Zawya's own sitemaps (`z11.xml`, `znews.xml`). Most are syndicated from Arab Finance and Daily News Egypt. Raw: `zw/*.html`, text `zw/zw_all.txt`.
- **container-news.com** and **gcaptain.com** through their WordPress JSON APIs (`cn.json`, `cn2.json`, text `cn_all.txt`; `gc.json`, `gc.txt`).

**Sources that did not work this week:** imf.org (proxy refused, 403 on CONNECT), cbe.org.eg ("Request Rejected", 269 bytes), dailynewsegypt.com, arabfinance.com, arabnews.com, capmas.gov.eg, mof.gov.eg, cabinet.gov.eg, eur-lex.europa.eu, climate.ec.europa.eu, europalov.no and lr.org (all refused by the proxy). english.ahram.org.eg and egypttoday.com returned 403. theloadstar.com returned a Cloudflare challenge (its RSS feed has headlines only).

**Context.** The fetched pages still describe a regional war. "The danger of shipping energy through Hormuz has increased in recent weeks" (Bloomberg via gCaptain, 26 Nov). The Saudi–Houthi exchange escalated again on 29 November (item 4).

---

## 1. Suez Canal: November revenue doubles to USD 593 mn; Maersk tells Sisi it will bring its whole network back "over the coming months"; Evergreen's agent discusses more transits

**Summary.**
- **SCA figures (primary source, 24 Nov).** Between 1 November and the 24 November release, 1,194 vessels transited the canal with 72 mn net tons, and revenue was USD 593 mn. In the same period of 2025 there were 886 vessels, 37 mn net tons and USD 295 mn. That is +34.8% in transits, +92.2% in net tonnage and +101.2% in revenue. SCA Chairman Adm. Ossama Rabiee gave the figures in Safaga.
- **Hapag-Lloyd (SCA, 23 Nov).** 30 Hapag-Lloyd vessels transited between August and November, with 4.8 mn net tons in total.
- **Maersk (25–26 Nov).** CEO Vincent Clerc met President El-Sisi. Arab Finance reports that Clerc "affirmed that the Suez Canal remains a preferred route" and that Maersk "is working toward the full return of its entire network and services to the route over the coming months". In October Maersk had said it expected all services back on Suez by March 2027.
- **Evergreen (SCA, 29 Nov).** Rabiee met Dr. Bahaa Badr, chairman of Arabian Gulf Marine Trading Co. and Evergreen's agent in Egypt. They discussed raising Evergreen's transits "and eventually its full return to the Suez Canal". Badr said coordination with Evergreen's senior management is under way "to set a timetable" for more vessels and scheduled services. No date was given.
- **Ocean Alliance FAL1 (Container News, citing DynaLiners, 29 Nov).** The westbound leg of CMA CGM's Far East–North Europe FAL1 is set to move to Suez. FAL1 already resumed eastbound Suez transits in October. The service drops from 15 to 14 ships. The rotation includes Tanger Med and Port Klang; it has no Egyptian port call.
- **SCA shipyards (24 and 29 Nov).** The SCA plans to double yard output to two marine units a month and is targeting 50 tugboats for export. Two Azm-class tugs (90 t bollard pull) go to Italy's NERI Group, and a contract for four more is to be signed "shortly". Port Said Shipyard docked Saipem's Perro Negro 4 jack-up rig on its 35,000-tonne floating dock Fakhr El-Qanah, after a 20-hour towed transit. The SCA calls it a first for the yard's commercial repair work.

**Key figures**
- 1–24 Nov 2026: 1,194 transits (+34.8%); 72 mn net tons (+92.2%); USD 593 mn revenue (+101.2%), against 886 / 37 mn / USD 295 mn a year earlier.
- Hapag-Lloyd: 30 transits, 4.8 mn net tons (Aug to Nov 2026).
- Last week's reference point, for continuity: October transits up 32% to 1,490 (Rabiee, via EnterpriseAM 17 Nov).

**Date:** SCA releases 23, 24 and 29 Nov 2026. Maersk–Sisi meeting reported 26 Nov. FAL1 report 29 Nov.

**Sources**
- SCA, "Adm. Rabiee: 'REZK's technology is the first of its kind in Egypt…'", 24 Nov 2026. https://www.suezcanal.gov.eg/English/MediaCenter/News/Pages/24-11-2026(2).aspx (raw: `sca/24-11-20262.aspx.html`)
- SCA, "Adm. Rabiee discusses ways of promoting cooperation in fields of common interest", 23 Nov 2026. https://www.suezcanal.gov.eg/English/MediaCenter/News/Pages/sca-23-11-2026.aspx (raw: `sca/sca-23-11-2026.aspx.html`)
- SCA, "Adm. Rabiee discusses mechanisms of increasing EVERGREEN's traffic through the Suez Canal with the shipping line's agent", 29 Nov 2026. https://www.suezcanal.gov.eg/English/MediaCenter/News/Pages/Sca_29-11-2026.aspx (raw: `sca/Sca_29-11-2026.aspx.html`)
- SCA, "Adm. Rabiee: 'Successful towed transit of the drilling rig PERRO NEGRO4…'", 29 Nov 2026. https://www.suezcanal.gov.eg/English/MediaCenter/News/Pages/Sca_29-11-2026(2).aspx (raw: `sca/Sca_29-11-20262.aspx.html`)
- Container News, "Suez Canal revenues double as vessel traffic rises in November", 26 Nov 2026. https://container-news.com/suez-canal-revenues-double-as-vessel-traffic-rises-in-november/ (raw: `cn.json`)
- Zawya / Arab Finance, "El-Sisi, Maersk CEO discuss group's plan for full return to Suez Canal route", 26 Nov 2026. https://www.zawya.com/en/business/el-sisi-maersk-ceo-discuss-groups-plan-for-full-return-to-suez-canal-route-2529292 (raw: `zw/el-sisi-maersk-…-2529292.html`)
- Container News, "Evergreen eyes full return to Suez Canal as talks advance", 30 Nov 2026. https://container-news.com/evergreen-eyes-full-return-to-suez-canal-as-talks-advance/ (raw: `cn.json`)
- Container News, "Ocean Alliance set to route FAL1 via Suez in both directions", 29 Nov 2026. https://container-news.com/ocean-alliance-set-to-route-fal1-via-suez-in-both-directions/ (raw: `cn.json`)

**Verbatim quotes**
- "the Canal's navigation statistics recorded the transit of 1,194 vessels since the beginning of November, with a net tonnage of 72 million tons and generating revenues of 593 million dollars. This compares with 886 vessels, with a net tonnage of 37 million tons and revenues of 295 million dollars during the corresponding period last year, representing increases of 34.8% in vessel transits, 92.2% in net tonnage, and 101.2% in revenues." (SCA)
- "the group is working toward the full return of its entire network and services to the route over the coming months." (Arab Finance, on Maersk CEO Vincent Clerc)
- "intensive coordination is under way with the line's senior management to set a timetable aimed at bringing more vessels and scheduled navigation services through the Canal in the coming period" (SCA, on Evergreen agent Bahaa Badr)

**Why it matters for Egypt shippers (analysis).** Net tonnage is growing almost three times as fast as the number of transits, which suggests bigger ships are coming back first. That points to mainline container tonnage. More Asia–Europe strings through Suez mean more Port Said / East Port Said call options and shorter Asia–Egypt transit times from December. Maersk's "coming months" language moves its full-return timing no later than the March 2027 date it gave before. The SCA did not say whether any rebate circular applies to returning container lines; none was found this week.

**Status: VERIFIED.** The canal figures were read on the SCA's own page. The SCA did not break revenue or transits down by ship type.

---

## 2. EU ETS: Damietta and Abu Qir added to the EU's list of neighbouring container transshipment ports, effective 10 December

**Summary.** EnterpriseAM reported on 30 November that the EU has added Damietta and Abu Qir to its list of neighbouring container transshipment ports under the EU Emissions Trading System, through "a new EU regulation". From 10 December, shipping lines that call at these ports on their way to Europe "will pay more for carbon". Being on the list means a call at the port no longer resets the ETS voyage, so the leg back to the last non-EU port before it counts towards the EU carrier's emissions bill. That is the standard mechanism; EnterpriseAM does not spell it out. Former Egyptian Customs Authority official Badawy Ibrahim told EnterpriseAM that EU enforcement is targeting "circumvention by Asian exporters, especially by the Chinese", and that carriers passing the cost to cargo owners "is a certainty". EnterpriseAM promised more detail in its 1 December edition.

**Key figures**
- Ports added: Damietta, Abu Qir. Effective: 10 December 2026.
- Already listed under the current list (Implementing Regulation (EU) 2025/1127): East Port Said and Tanger Med. This is from search results only (see "Not verified").

**Date:** 30 Nov 2026.

**Source**
- EnterpriseAM Egypt, "EU adds Egypt's Damietta and Abu Qir ports to its carbon list for container transshipment", 30 Nov 2026. https://enterpriseam.com/egypt/2026/11/30/eu-adds-egypts-damietta-and-abu-qir-ports-to-its-carbon-list-for-container-transshipment/ (raw: `eam_eg.json`, `eam_all.txt`)

**Verbatim quotes**
- "Shipping lines that stop at Damietta and Abu Qir on their way to Europe will pay more for carbon from 10 December, after the EU added the two ports to its list of neighboring container transshipment ports under its Emissions Trading System (ETS), according to a new EU regulation."
- "While the exact financial toll on shipping lines will take time to clarify, passing those added carbon costs onto cargo owners through higher container shipping rates 'is a certainty,' Ibrahim adds."

**Why it matters for Egypt shippers (analysis).** Damietta is a main relay hub for Egypt's own import and export boxes, so the change is not only about transshipment. Expect carriers to revise their ETS surcharges on Europe-bound cargo relayed via Damietta, and possibly on Egypt-origin cargo too. Some may move relay volumes to other Egyptian or non-listed hubs. Exporters to the EU should ask for the ETS line item to be quoted separately from 10 December. This also adds to the pressure on Egypt–EU trade costs alongside CBAM (Issue 002, item 14).

**Status: PARTIAL.** The fact, the date and the quotes are VERIFIED as reported by EnterpriseAM. The EU regulation itself was not read: eur-lex, the Commission's climate pages and the Norwegian EEA tracker were all refused by the proxy. A search snippet refers to a Commission draft, Ares(2026)7140141 of 17 July 2026, proposing the two ports. Its adoption number was not read.

---

## 3. Rates: MSC's mid-December Asia FAK puts Egypt's region at USD 7,500/40', North Africa at USD 9,500; Maersk lifts Mediterranean PSS to USD 2,000/40'

**Summary.**
- **MSC FAK, Far East to Europe, Med, North Africa and Black Sea (from 15 Dec, valid until 31 Dec at the latest):**

  | Destination | 20' | 40'/40'HC |
  |---|---|---|
  | Eastern Mediterranean | USD 5,600 | USD 7,500 |
  | Western Mediterranean / Adriatic | USD 5,800 | USD 7,500 |
  | Black Sea | USD 5,700 | USD 7,700 |
  | Libya / Algeria / Tunisia | USD 7,500 | USD 9,500 |
  | Morocco (Casablanca) | USD 6,600 | USD 8,300 |
  | Northern Europe | USD 3,920 | USD 5,600 |

  The rates include the December Global Fuel Surcharge (USD 304/TEU) and the ECA surcharge (USD 15/TEU, Med). They exclude the Carbon Limitation Surcharge (USD 20/TEU) and the Carbon Review Surcharge (USD 133/TEU, Med). Piracy Risk and Suez Canal surcharges apply under MSC's separate 4 November advisory.
- **Maersk PSS, Far East Asia to the Mediterranean (Price Calculation Date 14 Dec).** The surcharge rises to USD 1,000 per 20' and USD 2,000 per 40'/45', from USD 750 / USD 1,500 set on 23 November. North Europe goes to USD 750 / USD 1,500. It applies to all equipment, reefers included.
- **CMA CGM, South Asia to Europe, Med and North Africa (from 15 Dec).** The same amount applies to a 20' or a 40':
  - Northwestern India: Med USD 4,700, North Africa USD 5,700
  - Southeastern India, Sri Lanka and Pakistan: Med USD 5,300, North Africa USD 6,300
- **Ningbo–Middle East (DynaLiners via Container News, 25 Nov).** The October average was USD 5,243.69/40', +453.5% y-o-y, down from USD 5,334.85 in September. Ningbo to the Red Sea was +168.7% y-o-y. The CCFI Mediterranean component declined between September and October.

**Key figures**
- MSC 15–31 Dec: East Med USD 5,600 / 7,500. Libya USD 7,500 / 9,500.
- Maersk PSS Far East–Med from 14 Dec: USD 1,000 / 2,000 (from 750 / 1,500).
- CMA CGM South Asia–North Africa: USD 5,700–6,300 per box. South Asia–Med: USD 4,700–5,300.
- For comparison (Issue 002): Hapag-Lloyd Egypt/East Med from 1 Dec USD 5,300 / 6,600; CMA CGM East Med 1–14 Dec USD 5,500 / 6,800.

**Date:** 26–30 Nov 2026.

**Sources**
- Container News, "MSC raises Far East freight rates to Europe, North Africa and Black Sea", 30 Nov 2026. https://container-news.com/msc-raises-far-east-freight-rates-to-europe-north-africa-and-black-sea/ (raw: `cn.json`)
- Container News, "Maersk raises Asia–Europe peak season surcharges", 26 Nov 2026. https://container-news.com/maersk-raises-asia-europe-peak-season-surcharges/ (raw: `cn.json`)
- Container News, "CMA CGM sets new FAK rates from South Asia to Europe and North Africa", 29 Nov 2026. https://container-news.com/cma-cgm-sets-new-fak-rates-from-south-asia-to-europe-and-north-africa/ (raw: `cn.json`)
- Container News, "Ningbo–Middle East freight rates surge 453.5% YoY as container shipping enters a two-speed market", 25 Nov 2026. https://container-news.com/ningbo-middle-east-freight-rates-surge-453-5-yoy-as-container-shipping-enters-a-two-speed-market/ (raw: `cn2.json`)

**Verbatim quotes**
- "MSC will raise its Freight All Kinds (FAK) rates from the Far East to Northern Europe, the Mediterranean, North Africa and the Black Sea from 15 December 2026. The new rates will apply until further notice, but no later than 31 December."
- "On the Mediterranean trade, the PSS will increase to US$1,000 for 20-foot containers and US$2,000 for 40-foot and 45-foot equipment. These rates are currently set at US$750 and US$1,500 following the surcharge introduced on 23 November."

**Why it matters for Egypt shippers (analysis).** Carriers are trying to lift Asia–East Med levels by roughly USD 700–900 per 40' for the second half of December, compared with the USD 6,600–6,800 set for early December. They are doing this even though Suez capacity is returning (item 1) and the CCFI Med index eased in October. Importers should lock early-December sailings at the lower levels where they can. Libya-bound cargo carries a USD 2,000/40' premium over East Med, which favours routing via Alexandria and overland via Salloum. South Asia cargo to Egypt is priced at the "Mediterranean" level in CMA CGM's table.

**Status: VERIFIED.** Whether MSC's "Eastern Mediterranean" and Maersk's "Mediterranean" include Egyptian ports is not stated on the pages read. It is inferred.

---

## 4. Red Sea: Houthis threaten Jeddah and other Saudi Red Sea ports again after the Ras Isa strike; ship boarded off Yemen; Red Sea states plan a joint task force

**Summary.**
- **Houthi threat (Reuters via gCaptain, 29 Nov).** On Sunday 29 November the Houthis threatened to strike Saudi Arabia's Red Sea ports, including Jeddah. They said this was retaliation for a Saudi attack on the Ras Isa fuel terminal in Hodeidah province. The Saudi-led coalition said it was carrying out a "military response" to Houthi attacks but did not confirm a strike on Ras Isa. The Houthis again urged shipping companies to withdraw their vessels immediately from Saudi Red Sea ports. They also claimed an attack on a port in Saudi Arabia's Jazan province the week before. Reuters notes that hostilities have intensified since the Houthis advanced towards Bab al-Mandab.
- **Gulf of Aden boarding (28 Nov).** Armed individuals boarded a cargo ship about 64 nm southwest of Balhaf, Yemen, took command, then left. The crew are safe. EnterpriseAM Infrastructure names the ship as the UAE-operated MV Marsa Virgo, boarded by six armed men. It said this "could be pointing to a renewed piracy threat off the Horn of Africa". Who was behind it is not known.
- **Regional task force (IMO via gCaptain, 25 Nov).** Signatories of the Djibouti Code of Conduct and its Jeddah Amendment adopted a regional maritime security strategy. They agreed to plan a Combined Maritime Task Force, with the legal framework and concept of operations to be developed in 2027. No deployment timeline has been set.
- **Jeddah still busy.** DP World's South Container Terminal at Jeddah Islamic Port handled a record 242.1k TEU in October, up 9.4% on July's record of 221.2k TEU (Al Bayan via EnterpriseAM, 25 Nov).

**Key figures**
- Second Houthi port warning in November (20 Nov and 29 Nov). Claimed attack on a Jazan port the week before 29 Nov.
- Jeddah SCT: 242.1k TEU in October 2026, a record. Capacity 4 mn TEU a year, with a plan for 5 mn.
- Boarding: 64 nm SW of Balhaf, 28 Nov.

**Date:** 25–29 Nov 2026.

**Sources**
- gCaptain (Reuters), "Houthis Threaten Saudi Red Sea Ports As Coalition Mounts 'Military Response'", 29 Nov 2026. https://gcaptain.com/houthis-threaten-saudi-red-sea-ports-as-coalition-mounts-military-response/ (raw: `gc.json`)
- gCaptain (Reuters), "Armed Individuals Exit Ship Off Yemen With Crew Safe", 28 Nov 2026. https://gcaptain.com/armed-individuals-exit-ship-off-yemen-with-crew-safe/ (raw: `gc.json`)
- EnterpriseAM Infrastructure, "Notice to the mariners", 30 Nov 2026. https://enterpriseam.com/infrastructure/2026/11/30/notice-to-the-mariners/ (raw: `eam_infra.txt`)
- gCaptain, "Red Sea and Indian Ocean Nations Advance Plans for Combined Maritime Security Force", 25 Nov 2026. https://gcaptain.com/red-sea-and-indian-ocean-nations-advance-plans-for-combined-maritime-security-force/ (raw: `gc.json`)
- EnterpriseAM Infrastructure, "DP World's Jeddah South Container Terminal handles a record 242.1k TEUs in October", 25 Nov 2026. https://enterpriseam.com/infrastructure/2026/11/25/dp-worlds-jeddah-south-container-terminal-handles-a-record-242-1k-teus-in-october/ (raw: `eam_infra.txt`)

**Verbatim quotes**
- "Yemen's Iran-aligned Houthis threatened on Sunday to strike Saudi Arabia's Red Sea ports, including Jeddah, in retaliation for what they said was a Saudi attack on a major fuel terminal in Houthi-held territory in western Yemen." (Reuters)
- "The Houthis urged shipping companies to withdraw their vessels immediately from Saudi Red Sea ports and called on workers and civilians in the vicinity to evacuate." (Reuters)
- "Six armed men boarded the UAE-operated MV Marsa Virgo yesterday and briefly seized it before leaving." (EnterpriseAM Infrastructure)

**Why it matters for Egypt shippers (analysis).** Jeddah is the main Red Sea relay for Sokhna, and new Jeddah–Sokhna loops keep being added (item 5). A threat to Jeddah is therefore a direct risk to Egypt's Red Sea import chain, especially cargo relayed from India and Asia. On the record, Jeddah is still breaking volume records and no carrier has suspended calls (none found). Shippers should still ask for Jeddah-relay alternatives (direct Sokhna calls, or relay via Port Said) and should check war-risk wording on Red Sea bookings.

**Status: VERIFIED** for the threat, the boarding, the task-force plan and the Jeddah volumes. **Not verified:** any actual strike on a Saudi Red Sea port, or any carrier suspending Jeddah calls, after 29 Nov.

---

## 5. Red Sea and Egyptian port network: COSCO adds a Jeddah–Sokhna loop; ESL adds India–Red Sea capacity; Alexandria cruise terminal concession moves ahead; ZIM drops Alexandria

**Summary.**
- **COSCO RES1, Jeddah–Sokhna (Mawani via SPA and Arab Finance, 30 Nov).** The Saudi Ports Authority added COSCO's RES1 service between Jeddah Islamic Port and Egypt's Sokhna port, with ships of up to 2,200 TEU. It is the 36th service added to Saudi ports in 2026. In August, Mawani had added PIL's IRF service (up to 1,261 TEU) linking Jeddah with Sokhna and Safaga.
- **ESL IRC2 (from 20 Dec).** Emirates Shipping Line will launch its India Red Sea Connector 2 from Mundra: Mundra and Nhava Sheva direct to Jeddah and Aqaba. It complements ESL's North Red Sea (NRS) service (Mundra–Sokhna–Aqaba–Sohar).
- **Messina Line Jolly Line.** Sohar has been added on the northbound leg. Revised rotation: Genoa – Naples – Alexandria – Iskenderun – Jeddah – Lamu – Mombasa – Mundra – Nhava Sheva – Sohar – Jeddah – Misurata – Genoa.
- **CMA CGM EGAL.** Antalya has been added as the last call before Alexandria. Rotation: Alexandria – Limassol – Piraeus – Thessaloniki – Piraeus – Marsaxlokk – Annaba – Antalya – Alexandria.
- **ZIM LBX.** ZIM restarted its Levant Black Sea Express (Ashdod – Haifa – Constanta – Varna – Ashdod) without its former Alexandria call. The replacement ship is 800 TEU, down from 1,300 TEU.
- **Alexandria cruise terminal (Cabinet, 25 Nov).** The Cabinet approved continuing the procedures to concession the Alexandria Port passenger terminal to GPH Pan Maritime Passenger Terminals. That company is being set up under the special free zones system by Global Liman İşletmeleri, Pan Terminal Management and Pan Marine Shipping.

**Key figures**
- RES1: up to 2,200 TEU, Jeddah–Sokhna. 36th new Saudi port service of 2026.
- ESL IRC2: starts 20 Dec 2026 from Mundra.
- ZIM LBX: Alexandria dropped; 800 TEU ship.

**Date:** 25–30 Nov 2026.

**Sources**
- Zawya / Arab Finance, "Saudi Arabia adds RES1 shipping service linking Jeddah to Egypt's Sokhna ports", 30 Nov 2026. https://www.zawya.com/en/business/saudi-arabia-adds-res1-shipping-service-linking-jeddah-to-egypts-sokhna-ports-2634044 (raw: `zw/saudi-arabia-adds-res1-…-2634044.html`)
- Container News, "ESL launches IRC2 service linking India with Jeddah and Aqaba", 29 Nov 2026. https://container-news.com/esl-launches-irc2-service-linking-india-with-jeddah-and-aqaba/ (raw: `cn.json`)
- Container News, "Messina Line adds Sohar call to Jolly Line service", 29 Nov 2026. https://container-news.com/messina-line-adds-sohar-call-to-jolly-line-service/ (raw: `cn.json`)
- Container News, "CMA CGM streamlines Baltic feeder and adds Antalya to EGAL", 28 Nov 2026. https://container-news.com/cma-cgm-streamlines-baltic-feeder-and-adds-antalya-to-egal/ (raw: `cn.json`)
- Container News, "ZIM restarts Levant Black Sea Express without Alexandria call", 28 Nov 2026. https://container-news.com/zim-restarts-levant-black-sea-express-without-alexandria-call/ (raw: `cn.json`)
- Zawya / Daily News Egypt, "Cabinet opens $548mln industrial finance scheme to working capital, approves Alexandria cruise terminal concession", 26 Nov 2026. https://www.zawya.com/en/projects/cabinet-opens-548mln-industrial-finance-scheme-to-working-capital-approves-alexandria-cruise-terminal-concession-2549248 (raw: `zw/cabinet-opens-…-2549248.html`)

**Verbatim quotes**
- "The Saudi Ports Authority (Mawani) has announced the addition of the RES1 shipping service, operated by China Ocean Shipping Company (COSCO), connecting Jeddah Islamic Port to Egypt's Sokhna Port with a capacity of up to 2,200 twenty-foot equivalent units (TEUs)"
- "ZIM has resumed its Levant Black Sea Express (LBX), restoring feeder links between Israel and the Black Sea ports of Constanta and Varna. The revised rotation no longer includes Alexandria."

**Why it matters for Egypt shippers (analysis).** Sokhna now has a second Jeddah shuttle (COSCO RES1, after PIL IRF), which gives Asia and India cargo relayed at Jeddah more ways into Egypt's Red Sea side. Read this with item 4: the same Jeddah link is the one under Houthi threat. On the Med side, EGAL gives Alexandria a weekly link to Türkiye (Antalya), Greece, Malta and Algeria. Black Sea cargo from Alexandria loses one option with ZIM.

**Status: VERIFIED.** The RES1 start date and frequency are not given on the page.

---

## 6. Gulf and Hormuz: 10 tanker strikes in a week; Adnoc closes waters around Ruwais and Das; MSC aims to double its Saudi landbridge to the Gulf

**Summary.**
- **Attacks.** UKMTO reported attacks on three tankers and a bulk carrier on 22 November. The bulk carrier was at anchor off Khor Fakkan. This brings reported tanker strikes in Hormuz to 10 in a single week (JMIC count since 16 Nov). The IMO's tally of confirmed incidents in Hormuz and the wider Middle East reached 141 as of 23 November, with 25 seafarer deaths. Iran added 26 tugboats to its "non-compliant" list.
- **Traffic.** JMIC counted 114 US-facilitated transits from 19 to 21 November, an average of 38 a day. The 2025 average was about 138 a day. About 218 commercial vessels were stationary east of the strait on 22 November. Vortexa (Bloomberg via gCaptain, 26 Nov) says tanker transits were above 26 a day (7-day average) in November up to 19 November.
- **Adnoc.** Adnoc's Petroleum Ports Authority now bars tankers and gas and chemical carriers from waters around Ruwais and Das Island unless they are calling there. Bloomberg via EnterpriseAM, 30 Nov. Fujairah is not included.
- **Opec+ statement (29 Nov).** Seven Opec+ producers said that shipping and insurance now cost more than a third of the value of an oil cargo.
- **MSC's Saudi landbridge (Asharq Business via EnterpriseAM, 25 Nov).** European cargo lands at MSC's Red Sea gateways, is trucked across the Kingdom to Dammam, and goes on to the Gulf by feeder. "Weekly volumes stand at just over 5k, and MSC wants 10k." The unit is not stated. Demand for MSC services through Saudi ports is up 38% since the war began, and MSC expects 50% by year-end. Medlog targets about SAR 1 bn of investment in the Kingdom by 2032.
- **Schmidt Kadada.** Its chairman said "Ocean freight costs have doubled on higher insurance costs and shipping delays" (EnterpriseAM, 25 Nov). This is a company claim.

**Key figures**
- 10 tanker strikes in about one week (16–22 Nov). IMO: 141 incidents and 25 deaths (to 23 Nov).
- Hormuz: about 38 US-facilitated transits a day (19–21 Nov), against about 138 a day in 2025. About 218 vessels waiting east of the strait.
- MSC Saudi landbridge: "just over 5k" weekly, target 10k. Saudi port demand +38%.

**Date:** 24–30 Nov 2026.

**Sources**
- gCaptain, "Four More Ships Attacked as Iran Widens Hormuz Crackdown to Tugboats", 24 Nov 2026. https://gcaptain.com/four-more-ships-attacked-as-iran-widens-hormuz-crackdown-to-tugboats/ (raw: `gc.json`)
- gCaptain (Bloomberg), "Hormuz Tanker Traffic Rises This Month Even as Attacks Increase", 26 Nov 2026. https://gcaptain.com/hormuz-tanker-traffic-rises-this-month-even-as-attacks-increase/ (raw: `gc.json`)
- EnterpriseAM Infrastructure, "Notice to the mariners", 30 Nov 2026. https://enterpriseam.com/infrastructure/2026/11/30/notice-to-the-mariners/ (raw: `eam_infra.txt`)
- EnterpriseAM Infrastructure, "MSC plans to double cargo on its Saudi route around Hormuz", 25 Nov 2026. https://enterpriseam.com/infrastructure/2026/11/25/msc-plans-to-double-cargo-on-its-saudi-route-around-hormuz/ (raw: `eam_infra.txt`)
- EnterpriseAM Infrastructure, "Schmidt Kadada plans SAR 200 mn logistics project on the Red Sea coast", 25 Nov 2026. https://enterpriseam.com/infrastructure/2026/11/25/schmidt-kadada-plans-sar-200-mn-logistics-project-on-the-red-sea-coast/ (raw: `eam_infra.txt`)

**Verbatim quotes**
- "Four more commercial vessels have been attacked in and around the Strait of Hormuz, bringing the number of reported tanker strikes in the strategic waterway to 10 in a single week" (gCaptain)
- "Shipping and insurance now cost more than a third of what an oil cargo is worth, seven Opec+ producers said in a joint statement after meeting online yesterday." (EnterpriseAM Infrastructure)
- "Weekly volumes stand at just over 5k, and MSC wants 10k, with plans to put more trucks and vessels on the route to get there." (EnterpriseAM Infrastructure)

**Why it matters for Egypt shippers (analysis).** Egypt-to-Gulf cargo still faces Hormuz risk and costs. The alternatives are becoming more organised: Red Sea gateway plus Saudi trucking (MSC), or Gulf of Oman ports (Khor Fakkan, Fujairah, Sohar). Note that the bulk carrier hit on 22 November was at anchor off Khor Fakkan, outside the strait. For Sokhna-origin cargo to the Gulf, a Jeddah or Dammam landbridge quote is now a realistic option. Request one alongside the sea route.

**Status: VERIFIED.** Iranian claims about mines are unconfirmed (gCaptain notes this). Attack counts are as reported by UKMTO, JMIC and the IMO.

---

## 7. IMF, CBE and the pound: no Board date found; EFF expires 15 Dec; MPC on 17 Dec; USD/EGP at 54.42 on 30 Nov

**Summary.**
- **IMF.** No Executive Board date or approval for the eighth EFF review and third RSF review (about USD 2.3 bn) was found on any fetched page this week. imf.org was refused by the proxy. EnterpriseAM's calendar (30 Nov) still lists the EFF expiry as 15 December, and "November" for the final review. The staff-level agreement of 18 November (Issue 002, item 2) stands.
- **CBE.** The next MPC meeting is Thursday 17 December, the eighth of 2026 (EnterpriseAM calendar). The overnight deposit rate stays at 20.0%. The CBE sold EGP 95 bn of T-bills on 26 November (182-day EGP 25 bn, 364-day EGP 70 bn), after EGP 140 bn on 22 November. Zawya also lists a USD 900 mn one-year T-bill auction on 30 November; it was not opened.
- **Exchange rate.** A Reuters-sourced Zawya article on 30 November converts at "1 US dollar = 54.42 Egyptian pounds". No official CBE quote for the window could be read (cbe.org.eg WAF).
- **Government messaging.**
  - Planning Minister Rostom (Bloomberg TV via EnterpriseAM, 30 Nov): growth of 5.1% in FY 2025/26 and 4.9% in 1Q FY 2026/27. Growth is projected at 5.2–5.4% this fiscal year "if uncertainty and risks ease slightly". FDI target of USD 22 bn or more next fiscal year.
  - Finance Minister Kouchouk (DNE via Zawya, 30 Nov): net FDI was USD 18 bn last fiscal year, and 50% of exceptional revenues go to cutting the debt of budgetary entities.

**Key figures**
- USD/EGP: 54.42 (Reuters conversion, 30 Nov). For comparison: above 54 on 22 Nov (Zawya Arabic, Issue 002); 53.39 official on 12 Nov.
- Policy rate 20.0%. MPC 17 Dec 2026. EFF expiry 15 Dec 2026.
- T-bills 26 Nov: EGP 95 bn.

**Date:** 26–30 Nov 2026.

**Sources**
- EnterpriseAM Egypt, calendar section, 30 Nov 2026. https://enterpriseam.com/egypt/2026/11/30/732937/ (raw: `eam_all.txt`)
- Zawya (Reuters), "Egypt's Everest Properties unveils $276mln commercial and logistics expansion plan", 30 Nov 2026. https://www.zawya.com/en/projects/construction/egypts-everest-properties-unveils-276mln-commercial-and-logistics-expansion-plan-2647742 (raw: `zw/egypts-everest-properties-…-2647742.html`)
- Zawya / Arab Finance, "Central Bank of Egypt unveils $1.7bln T-bills on November 26", 26 Nov 2026. https://www.zawya.com/en/economy/central-bank-of-egypt-unveils-1.7bln-t-bills-on-november-26-2555231 (raw: `zw/central-bank-of-egypt-unveils-…-2555231.html`)
- EnterpriseAM Egypt, "The center is holding" section, 30 Nov 2026. https://enterpriseam.com/egypt/2026/11/30/house-communications-committee-recommends-blocking-gta-6/ (raw: `eam_all.txt`)
- Zawya / Daily News Egypt, "Egypt's net FDI reaches $18bln in FY2025/26", 30 Nov 2026. https://www.zawya.com/en/business/north-africa/egypts-net-fdi-reaches-18bln-in-fy202526-2621652 (raw: `zw/egypts-net-fdi-…-2621652.html`)

**Verbatim quotes**
- "(1 US dollar = 54.42 Egyptian pounds)" (Reuters, on Zawya, 30 Nov)
- "17 December (Thursday): Monetary Policy Committee's eighth meeting of 2026." (EnterpriseAM calendar)
- "We already recorded 4.9% growth in 1Q of the current fiscal year, and if uncertainty and risks ease slightly, we project growth to reach 5.2-5.4% this fiscal year" (Rostom, via EnterpriseAM)

**Why it matters for Egypt shippers (analysis).** The pound has drifted from about 53.4 to about 54.4 per dollar in a fortnight. USD freight is therefore about 2% dearer in EGP than in mid-November. The IMF Board vote is the key event to watch before 15 December. Until it is published, keep EGP-denominated quotes short-dated and FX-indexed.

**Status: PARTIAL.** The rate, the calendar and the T-bill figures are VERIFIED. No IMF Board date and no official CBE rate were read.

---

## 8. Industrial and export support: EGP 30 bn 15% facility opened to working capital; three new public free zones planned in Upper Egypt; no new rebate payout information

**Summary.**
- **15% industrial facility (Cabinet, 25 Nov).** The EGP 30 bn subsidised scheme is now split:
  - EGP 15 bn for machinery
  - EGP 15 bn for working capital: raw materials, production inputs and spare parts
  
  The rate is 15% for five years, with the Finance Ministry covering the gap to market rates (EnterpriseAM). The scheme is open to all industrial activities. Strategic industries can borrow up to EGP 200 mn per client (from EGP 100 mn) and EGP 250 mn with related parties. Plants now qualify a year into construction once they are at least 60% built. About EGP 6 bn had been disbursed by September 2025.
- **New free zones (Investment Minister Farid, 22–23 Nov).** Three public free zones are planned in Beni Suef, Sohag and Aswan, on 432 feddans, targeting about USD 1.9 bn of investment, 272 projects and about 42,000 jobs. Beni Suef will also get a 133-feddan investment and logistics zone for storage, distribution, refrigeration and logistics services. Farid said about 2,000 companies account for nearly 95% of exports.
- **Export rebates.** No fetched page this week reported payouts, rules or the outcome of the 15 November briefing on the revamped programme. The rules in Issue 002, item 1 stand: an average +35% increase, freight support of up to 50% to new markets, and phase 1 running to end-2026.

**Key figures**
- Facility: EGP 30 bn (half for working capital), 15% for 5 years. Limit EGP 200 mn per client, EGP 250 mn with related parties.
- Upper Egypt free zones: 432 feddans, about USD 1.9 bn, 272 projects, about 42k jobs. Beni Suef logistics zone: 133 feddans, 80 projects.
- About 2,000 exporters account for about 95% of exports.

**Date:** 23 and 25–26 Nov 2026.

**Sources**
- Zawya / Daily News Egypt, "Cabinet opens $548mln industrial finance scheme to working capital…", 26 Nov 2026 (link in item 5).
- EnterpriseAM Egypt, "Inputs now bankable" section, 26 Nov 2026. https://enterpriseam.com/egypt/2026/11/26/ifc-lends-edita-usd-25-mn-to-more-than-double-its-iraq-capacity-adding-lines-and-a-plant-within-two-years/ (raw: `eam_all.txt`)
- Zawya / Arab Finance, "Egyptian Minister of Investment and Foreign Trade outlines plans for 3 new public free zones in Upper Egypt", 23 Nov 2026. https://www.zawya.com/en/economy/egyptian-minister-of-investment-and-foreign-trade-outlines-plans-for-3-new-public-free-zones-in-upper-egypt-2450041 (raw: `zw/egyptian-minister-of-investment-…-2450041.html`)

**Verbatim quotes**
- "The government's EGP 30 bn industrial facility built to buy machines can now buy inputs too. The Cabinet moved half of the envelope, EGP 15 bn, to working capital (raw materials, production inputs, and spare parts) and left EGP 15 bn for machinery" (EnterpriseAM)
- "He elaborated that around 2,000 companies contribute to nearly 95% of total exports, highlighting the need to broaden the country's exporter base" (Arab Finance)

**Why it matters for Egypt shippers (analysis).** Cheap working-capital finance for imported inputs supports manufacturers' import volumes: raw materials and spare parts are classic LCL and FCL import flows. The Beni Suef logistics zone and the new Upper Egypt free zones mean more inland origins for export cargo. Forwarders should expect demand for trucking from Upper Egypt to Sokhna and Safaga.

**Status: PARTIAL.** The facility and the free zones are VERIFIED. The export-rebate briefing outcome and any payouts remain UNVERIFIED (no fetched page).

---

## 9. Customs and trade rules: overland freight moving onto Nafeza; GOEIC can now issue the African quality mark; Egypt asks the EU to allow scrap exports to it

**Summary.**
- **Nafeza for overland freight (EnterpriseAM, 30 Nov).** Freight platform Trella says it "is also working with the government to bring overland freight onto the Nafeza platform, which the Finance Ministry began working on in September". It is also piloting a truck GPS-tracking and axle-weight monitoring system. This is Trella's account. No Finance Ministry or Customs Authority statement on the timetable was read.
- **GOEIC and the Arso Quality Mark (Investment Ministry via EnterpriseAM, 25 Nov).** The African Organization for Standardization admitted GOEIC's conformity unit to the scheme that issues the Arso Quality Mark (AQM). Exporters can now get goods certified for the whole continent at home. Africa took just under USD 8 bn of Egypt's exports last year, roughly 15% of the total.
- **Metal scrap (Investment Ministry via Arab Finance, 23 Nov).** Egypt asked the European Commission to include it in the first list of non-OECD countries allowed to receive non-hazardous waste exports from the EU for recovery (Regulation (EU) 2024/1157), particularly ferrous and non-ferrous scrap. The Commission aimed to adopt the list by 21 November; the outcome was not found. Egypt filed a technical file on 15 October and issued Ministerial Decree No. 501 of 2026, which tightens scrap import controls: licensing, testing, certification and shipment traceability.
- **Companies Law regulations (25 Nov).** PM Madbouly launched 48 amendments to the executive regulations of Companies Law No. 159 of 1981, covering founding, management, financing, valuation and public offerings. There are no customs provisions.
- **No customs decree, ACI or Nafeza rule change, fee change or importer-register change dated 23–30 Nov was found on any fetched page.**

**Key figures**
- Nafeza overland module: work began in September 2026 (per Trella / EnterpriseAM).
- Africa: just under USD 8 bn of Egyptian exports last year (about 15%).
- Decree 501/2026: stricter scrap import controls (issued around 15 Oct).

**Date:** 23–30 Nov 2026.

**Sources**
- EnterpriseAM Egypt, "Trella closes USD 22 mn pre-Series C to fund regional expansion", 30 Nov 2026. https://enterpriseam.com/egypt/2026/11/30/trella-closes-usd-22-mn-pre-series-c-to-fund-regional-expansion/ (raw: `eam_all.txt`)
- EnterpriseAM Egypt, "African stamp at home" section, 25 Nov 2026. https://enterpriseam.com/egypt/2026/11/25/afdb-lines-up-usd-770-mn-of-new-egypt-financing-for-a-december-board-decision/ (raw: `eam_all.txt`)
- Zawya / Arab Finance, "Egypt seeks EU approval to import ferrous, non-ferrous metal scrap", 23 Nov 2026. https://www.zawya.com/en/economy/commodities/egypt-seeks-eu-approval-to-import-ferrous-non-ferrous-metal-scrap-2458922 (raw: `zw/egypt-seeks-eu-approval-…-2458922.html`)
- Zawya / Daily News Egypt, "Madbouly launches 48 amendments to Egypt's Companies Law regulations", 26 Nov 2026. https://www.zawya.com/en/economy/north-africa/madbouly-launches-48-amendments-to-egypts-companies-law-regulations-2549249 (raw: `zw/madbouly-launches-…-2549249.html`)

**Verbatim quotes**
- "The company is also working with the government to bring overland freight onto the Nafeza platform, which the Finance Ministry began working on in September, and piloting a truck GPS-tracking and axle-weight monitoring system." (EnterpriseAM)
- "Exporters can now get their goods certified for the whole continent at home, after the African Organization for Standardization (Arso) admitted the conformity unit of state trade regulator General Organization for Export and Import Control (GOEIC) to the scheme that issues its Arso Quality Mark (AQM)" (EnterpriseAM)
- "On October 15, Egypt submitted a technical file on metal scrap and issued Ministerial Decree No. 501 of 2026, imposing stricter controls on scrap imports, including licensing, testing, certification, and shipment traceability." (Arab Finance)

**Why it matters for Egypt shippers (analysis).** If land-border freight (Libya via Salloum, Sudan via Arqin and Qastal, Jordan and Saudi via the Nuweiba ferry) moves onto Nafeza, it will bring the advance-data discipline of sea ACI to trucks. Road-freight clients on the Libya and Sudan lanes should prepare for pre-arrival filing. Scrap importers need Decree 501/2026 licensing and traceability documents for each shipment.

**Status: PARTIAL.** All facts are VERIFIED as reported. The Nafeza overland item rests on Trella's statement only, and the EU scrap-list outcome was not found.

---

## 10. EU food rules from January: new pesticide and mineral-oil limits; 81% of EU alerts on Egyptian food are for pesticide residues

**Summary.** EnterpriseAM summarises the EU-funded Agrinfo/Colead updates presented at the Egypt–EU Private Sector Agrifood Dialogue in Cairo.
- **EU alerts on Egyptian food.** Of 91 Rapid Alert (RASFF) notifications on Egyptian shipments in January–August, 81% were for pesticide residues. September added nine more alerts, eight of them on fresh produce.
- **Border check rates now applied:**
  - 30% of pepper consignments
  - 20% of oranges, sugar apples and vine leaves
  - 30% of groundnuts, which must also be tested for aflatoxins before departure
- **Dates:**
  - 1 January 2027: mineral oil aromatic hydrocarbons (MOAH) get legal limits for the first time. Baby-food limits on 3-MCPD and glycidol apply.
  - 29 January 2027: limits for benomyl, carbendazim and thiophanate-methyl drop to the lowest level labs can detect, on all products.
  - 5 May 2027: difenoconazole limits follow on many crops.
  - January 2028: the EU's ELAN electronic system becomes mandatory.
  - 2028–2030: the Packaging and Packaging Waste Regulation phases in.

**Key figures**
- RASFF on Egypt, Jan–Aug 2026: 91 notifications, 81% pesticides. September: 9 more.
- Border checks: 30% of peppers; 20% of oranges, sugar apples and vine leaves; 30% of groundnuts.
- Deadlines: 1 Jan, 29 Jan and 5 May 2027.

**Date:** 23 Nov 2026.

**Source**
- EnterpriseAM Egypt, "Tougher EU food import rules start in January, and pesticides are already the number one reason our exports get flagged", 23 Nov 2026. https://enterpriseam.com/egypt/2026/11/23/tougher-eu-food-import-rules-start-in-january-and-pesticides-are-already-the-number-one-reason-our-exports-get-flagged/ (raw: `eam_all.txt`)

**Verbatim quotes**
- "Inspectors check 30% of pepper consignments and 20% of oranges, sugar apples, and vine leaves, while groundnuts face checks on 30% of consignments and must be tested for aflatoxins before they leave."
- "On 29 January, the EU will lower limits for benomyl, carbendazim, and thiophanate-methyl on all products to the lowest level labs can detect, with limits for difenoconazole following on many crops from 5 May."

**Why it matters for Egypt shippers (analysis).** Citrus season is under way. Shipments under heightened checks (peppers, oranges, groundnuts) face higher odds of hold time at EU ports, which means demurrage and reefer plug costs. Exporters should budget for it and keep residue test certificates with the documents. Shipments that sail in January but arrive after 29 January will be judged against the new limits.

**Status: VERIFIED** as reported by EnterpriseAM. The Agrinfo PDFs themselves were not fetched.

---

## 11. Gas, fertiliser and fuel: AlexFert confirms the higher gas price runs 16 Nov–31 Dec; three LNG cargoes turned away; Iraq studies 10 mn barrels via routes avoiding Hormuz

**Summary.**
- **AlexFert disclosure.** In response to an EGX query, Valmore Holding said its subsidiary Alexandria Fertilizers was notified of a gas price change for its plants "effective November 16 through December 31". This confirms on the record the 50% increase reported last week. Last week's report gave the term as 45 days, to early January.
- **LNG (Bloomberg via EnterpriseAM, 23 Nov).** Three Egypt-bound LNG tankers changed course:
  - the Qassar turned west after reaching Port Said
  - the Amaryllis Knutsen turned around near the coast
  - the Greenergy Wind turned south in the mid-Atlantic
  
  Egypt asked for about 10 cargoes in November, against 12 in October, and deferred five of 15 contracted cargoes into 2027. Gas to fertiliser and methanol plants is cut 20–40%, and Ezz Steel's gas supply is down 30%.
- **Crude.** The Oil Ministry contracted 9 mn barrels of Russian crude: 3 mn were delivered in September–October and the rest are due before year-end (Asharq Business). Iraq is weighing supplying about 10 mn barrels; the talks covered "export routes that bypass the Strait of Hormuz" (Iraqi Trade Ministry Undersecretary Sattar Al Jabri). No price, payment terms or schedule has been agreed.

**Key figures**
- AlexFert gas price change: 16 Nov to 31 Dec 2026.
- LNG: about USD 100 mn per cargo; November allocation about USD 1 bn; 5 of 15 contracted cargoes deferred to 2027.
- Gas cuts: fertiliser and methanol 20–40%; Ezz Steel 30%.
- Crude: 9 mn bbl Russian contracted; 10 mn bbl Iraqi under study.

**Date:** 23–24 Nov 2026.

**Sources**
- Zawya / Arab Finance, "Egypt: Valmore confirms natural gas price adjustment for AlexFert until end-2026", 23 Nov 2026. https://www.zawya.com/en/business/egypt-valmore-confirms-natural-gas-price-adjustment-for-alexfert-until-end-2026-2443024 (raw: `zw/egypt-valmore-confirms-…-2443024.html`)
- EnterpriseAM Egypt, "Three LNG cargoes bound for Egypt turn away as Europe outbids Cairo", 23 Nov 2026. https://enterpriseam.com/egypt/2026/11/23/three-lng-cargoes-bound-for-egypt-turn-away-as-europe-outbids-cairo/ (raw: `eam_all.txt`)
- EnterpriseAM Egypt, "Iraq weighs supplying Egypt with 10 mn barrels of crude as the two agree to lift visas", 24 Nov 2026. https://enterpriseam.com/egypt/2026/11/24/iraq-weighs-supplying-egypt-with-10-mn-barrels-of-crude-as-the-two-agree-to-lift-visas/ (raw: `eam_all.txt`)

**Verbatim quotes**
- "Alexandria Fertilizers Company (AlexFert), received notification of a change in natural gas prices supplied to its plants, effective November 16 through December 31" (Arab Finance)
- "The volume is still under study, and the talks covered export routes that bypass the Strait of Hormuz, Al Jabri added." (EnterpriseAM)

**Why it matters for Egypt shippers (analysis).** Fertiliser export liftings are cleared to the end of December at the higher gas price, not into early January. Bulk desks should plan December urea and ammonia exports with a policy review before New Year. Industrial gas cuts continue, so expect smaller and irregular production-based export volumes from gas-heavy sectors: fertiliser, methanol and steel.

**Status: VERIFIED.** The end date differs between sources: EnterpriseAM (16 Nov) said "45-day" and "early January"; AlexFert's disclosure says 31 December. Use the disclosure.

---

## 12. Trade partners: Iraq lifts visas and signs a Joint Higher Committee package; Jordan trade USD 821 mn to August; Qatar's Emir in Cairo; Egypt pitches Africa at AfCFTA ministers' meeting

**Summary.**
- **Iraq (23–24 Nov).** At the fourth Egyptian–Iraqi Joint Higher Committee, the two sides signed MoUs and agreements: pharmaceuticals (EDA with Iraq's Health Ministry), a double-taxation treaty, fisheries, nuclear regulation and others (Arab Finance). EnterpriseAM, citing the Iraqi PM via Shorouk, reports that visa requirements are to be lifted. Iraq wants Rafidain Bank's Cairo licence revived. Edita, which has an IFC loan to double its Iraq capacity, says "close to half of what Edita sells in Iraq next year will still ship from Egypt".
- **Jordan (25 Nov, Jordan Times via Zawya).** Bilateral trade was about USD 821 mn to end-August 2026: USD 648.8 mn of imports into Jordan from Egypt and USD 172.1 mn of Jordanian exports to Egypt. Egypt's exports to Jordan are mainly fruit and vegetables, dairy and eggs, gas, machinery and electrical equipment, and cleaning and cosmetic products. Egyptian investment in Jordan was about USD 965 mn in H1 2026, concentrated in transportation and storage among others.
- **Qatar (26–27 Nov).** President El-Sisi and Emir Sheikh Tamim met to discuss expanding trade, investment and energy cooperation (EnterpriseAM, 26 Nov). No deals with figures were read.
- **Africa (29–30 Nov).** At the 19th AfCFTA Council of Ministers in Zimbabwe, Minister Farid discussed a proposed Egypt–Zimbabwe business council and the Afreximbank PAPSS payment system. Foreign Minister Abdelatty put Egyptian investment in Africa at about USD 14 bn.

**Key figures**
- Egypt–Jordan trade, Jan–Aug 2026: about USD 821 mn (Egypt exports USD 648.8 mn).
- Egyptian investment in Africa: about USD 14 bn (Abdelatty).
- Edita: about half of its 2027 Iraq sales to ship from Egypt.

**Date:** 23–30 Nov 2026.

**Sources**
- Zawya / Arab Finance, "Egypt, Iraq sign agreements to strengthen bilateral cooperation across key sectors", 24 Nov 2026. https://www.zawya.com/en/economy/egypt-iraq-sign-agreements-to-strengthen-bilateral-cooperation-across-key-sectors-2479365 (raw: `zw/egypt-iraq-sign-…-2479365.html`)
- EnterpriseAM Egypt, Iraq item, 24 Nov 2026 (link in item 11). EnterpriseAM Egypt, Edita item, 26 Nov 2026 (link in item 8).
- Zawya / The Jordan Times, "Jordan, Egypt seek to boost trade, investment ties at joint business council meeting", 27 Nov 2026. https://www.zawya.com/en/economy/investment/jordan-egypt-seek-to-boost-trade-investment-ties-at-joint-business-council-meeting-2563469 (raw: `zw/jordan-egypt-…-2563469.html`)
- EnterpriseAM Egypt, "Suspect responsible for Ring Road crash arrested" (Qatar section), 26 Nov 2026. https://enterpriseam.com/egypt/2026/11/26/suspect-responsible-for-ring-road-crash-arrested/ (raw: `eam_all.txt`)
- Zawya / Arab Finance, "Egypt, Zimbabwe hold talks with Afreximbank on trade ties, joint business council", 30 Nov 2026. https://www.zawya.com/en/economy/business/egypt-zimbabwe-hold-talks-with-afreximbank-on-trade-ties-joint-business-council-2621594 (raw: `zw/egypt-zimbabwe-…-2621594.html`)
- Zawya / Daily News Egypt, "Egyptian investment in Africa stands at $14bln and set to grow, says Abdelatty", 30 Nov 2026. https://www.zawya.com/en/business/egyptian-investment-in-africa-stands-at-14bln-and-set-to-grow-says-abdelatty-2621124 (raw: `zw/egyptian-investment-in-africa-…-2621124.html`)

**Verbatim quotes**
- "According to figures presented at the meeting, bilateral trade reached around $821 million by the end of August 2026, comprising $172.1 million in Jordanian exports to Egypt and $648.8 million in imports from Egypt." (Jordan Times)
- "Close to half of what Edita sells in Iraq next year will still ship from Egypt, deputy group CEO Sameh Naguib told analysts on the results call." (EnterpriseAM)

**Why it matters for Egypt shippers (analysis).** Iraq is a growing FMCG export lane for Egyptian manufacturers. With Hormuz restricted, routes via Aqaba and then by road, or via Jeddah, matter more; ESL's new IRC2 explicitly markets Aqaba as a gateway to Iraq (item 5). Jordan is a road and Red Sea ferry lane for Egyptian fresh produce. Both lanes benefit from the rebate programme's freight support only if they count as "target markets". That was not confirmed.

**Status: VERIFIED.** The Egypt–Iraq visa lifting rests on the Iraqi PM's statement as reported by EnterpriseAM.

---

## 13. SCZone and Chinese investment: Xin Feng Ming breaks ground on a USD 800 mn polyester complex at Sokhna, half for export; Zhejiang delegation; Egypt–China investment committee

**Summary.**
- **Xin Feng Ming (SCZone statement via EnterpriseAM and DNE, 25–26 Nov).** Xin Feng Ming broke ground on the USD 280 mn first phase of a USD 800 mn polyester fibre complex in TEDA Egypt's zone at Sokhna. It is rated at 360k tons a year, rising to 1 mn tons a year over three lines. Expected start-up sales are close to USD 500 mn, and about half of output is earmarked for export. The groundbreaking is roughly six months behind schedule; production was earlier dated to 4Q 2027.
- **SCZone counts.** The zone had 212 operating factories in September and 176 under construction.
- **Zhejiang delegation (29–30 Nov).** SCZone Chairperson Mostafa Shehoun met a delegation from China's Zhejiang province, including the Yiwu and Tongxiang trade offices and China Exim Bank Zhejiang. Target sectors include autos, electronics, renewable equipment, textiles and logistics services.
- **China committee.** GAFI and China's NDRC agreed a joint committee. There are 3,366 Chinese companies in Egypt.
- **Goldwind (25 Nov).** Goldwind discussed a wind-turbine electrical equipment factory with ministers.

**Key figures**
- Xin Feng Ming: USD 800 mn total, USD 280 mn phase 1, 360k t/y rising to 1 mn t/y, about 50% for export.
- SCZone: 212 operating factories and 176 under construction (September).
- Chinese companies in Egypt: 3,366.

**Date:** 25–30 Nov 2026.

**Sources**
- EnterpriseAM Egypt, "Xin Feng Ming breaks ground on USD 800 mn polyester complex in Sokhna as GM starts Groove production", 26 Nov 2026. https://enterpriseam.com/egypt/2026/11/26/xin-feng-ming-breaks-ground-on-usd-800-mn-polyester-complex-in-sokhna-as-gm-starts-groove-production/ (raw: `eam_all.txt`)
- Zawya / Daily News Egypt, "Egypt: SCZONE seeks to attract more investment from China's Zhejiang", 30 Nov 2026. https://www.zawya.com/en/projects/egypt-sczone-seeks-to-attract-more-investment-from-chinas-zhejiang-2621649 (raw: `zw/egypt-sczone-seeks-…-2621649.html`)
- Zawya / Arab Finance, "Egypt, China agree to form joint committee to boost investment cooperation", 30 Nov 2026. https://www.zawya.com/en/business/egypt-china-agree-to-form-joint-committee-to-boost-investment-cooperation-2621607 (raw: `zw/egypt-china-agree-…-2621607.html`)
- Zawya / Arab Finance, "Egypt, China's Goldwind mull establishing wind turbine equipment factory", 25 Nov 2026. https://www.zawya.com/en/business/egypt-chinas-goldwind-mull-establishing-wind-turbine-equipment-factory-2500222 (raw: `zw/egypt-chinas-goldwind-…-2500222.html`)

**Verbatim quotes**
- "Chinese synthetic fiber manufacturer Xin Feng Ming Group broke ground on the first USD 280 mn phase of a USD 800 mn polyester fiber complex in Sokhna, its second plant inside TEDA Egypt's zone" (EnterpriseAM)
- "About half of its output is earmarked for export." (EnterpriseAM)

**Why it matters for Egypt shippers (analysis).** Sokhna is turning into a manufacturing export base. Polyester fibre and yarn exports would start from 2027–28 at the earliest, but project cargo (machinery for a three-line plant) will move through Sokhna in 2027. Zhejiang/Yiwu interest is a pointer to more China–Sokhna general cargo.

**Status: VERIFIED.**

---

## Also noted (verified, shorter)

- **Trella raises USD 22 mn (pre-Series C).** Maersk participated. Trella says its Egypt loads are up more than 40% y-o-y in 2026. It also says Saudi cross-border lanes "matter more as maritime disruption pushes trade onto the road". Source: EnterpriseAM, 30 Nov (link in item 9).
- **Capital Agro Group launches iHUB STORES**, an AI-run platform for chilled and frozen storage and logistics in Egypt. No capacity figure was given. Source: Zawya / DNE, 30 Nov, https://www.zawya.com/en/business/ai-shaping-digital-future/capital-agro-group-launches-ai-powered-cold-storage-logistics-platform-in-egypt-2621643 (raw: `zw/capital-agro-…-2621643.html`).
- **Everest Properties enters logistics.** It plans "Terminal 1", a warehouse development, within an EGP 15 bn+ (USD 276 mn) three-year plan in East Cairo. Source: Zawya (Reuters), 30 Nov (link in item 7).
- **EDECS (Cairo) wins DP World's Luanda quay works.** The contract is design-and-build for a 610 m quay wall, the groundwork for a USD 90 mn expansion to 1.2 mn TEU. EDECS previously dredged Basin 3 at Ain Sokhna. Source: EnterpriseAM, 25 Nov (raw: `eam_all.txt`).
- **Sidra Line ship Halima sank off Cuba** with 208 containers. Its 16 crew were Egyptian and Indonesian; one died and three were missing at the time of the report. Source: Container News, "One dead, three missing after cargo ship Halima sinks off Cuba", 30 Nov 2026, https://container-news.com/one-dead-three-missing-after-cargo-ship-halima-sinks-off-cuba/ (raw: `cn.json`).
- **Ring Road fuel-tanker fire, Giza (25 Nov).** A truck carrying petroleum products caught fire near Imbaba. The Health Ministry's latest toll was 31 dead and 26 injured. The car driver admitted driving at 110 km/h when he hit the tanker. Hazmat trucking scrutiny may follow. Source: EnterpriseAM, 26 Nov (links in items 8 and 12).
- **Sea-Intelligence, October:** global schedule reliability 46.6% (−3.7 pp m-o-m, the lowest since September 2022). Gemini was most reliable at 66.3% (Sept/Oct). Source: Container News, 30 Nov 2026, https://container-news.com/sea-intelligence-global-schedule-reliability-drops-3-7-pp-m-m-in-october-2026/ (raw: `cn.json`).
- **Hapag-Lloyd suspends new bookings from Türkiye** for crude (HS 2709) and listed Chapter 27 petroleum products, to all destinations, with immediate effect. Source: Container News, 26 Nov 2026 (raw: `cn.json`).
- **Indonesia clears Egyptian peanuts**, shelled and unshelled, with import conditions effective around 17 December. Source: EnterpriseAM, 26 Nov (raw: `eam_all.txt`).
- **Manufacturing index:** +1.4% m-o-m in September to 133.55. Motor vehicles +29.33%, ready-made garments −11.12% (CAPMAS via Arab Finance). Source: Zawya, 30 Nov, https://www.zawya.com/en/economy/egypts-manufacturing-extractive-industries-production-index-rises-1.4-in-september-2621597.
- **AfDB:** about USD 770 mn of new Egypt operations go to its board before end-2026: a governance project of about USD 500 mn and USD 270 mn of energy projects. Source: EnterpriseAM, 25 Nov (link in item 9).

---

## Upcoming events (verified)

| Date | Event | Source (fetched) |
|---|---|---|
| 1–14 Dec 2026 | CMA CGM Asia–Med FAK (East Med USD 6,800/40'); Hapag-Lloyd Egypt/East Med USD 6,600/40' from 1 Dec | Issue 002 sources |
| 3 Dec 2026 | Misr Life Insurance expected to start EGX trading | EnterpriseAM calendar, 30 Nov |
| 4 Dec 2026 | First Gemini AE2/NE1 Suez sailing (Mary Maersk, Ningbo) | Issue 002 (gCaptain, 16 Nov) |
| 7 Dec 2026 | MSC short-sea PSS in Europe (B/L from 7 Dec) | Container News, 29 Nov |
| 7–10 Dec 2026 | Food Africa / Fresh Africa / Interpack MEA, EIEC Cairo | EnterpriseAM calendar, 30 Nov |
| 10 Dec 2026 | Damietta and Abu Qir become EU ETS neighbouring transshipment ports | EnterpriseAM, 30 Nov |
| 14 Dec 2026 | Maersk PSS Far East–Med to USD 1,000/2,000 (Price Calculation Date) | Container News, 26 Nov |
| 15 Dec 2026 | MSC Far East FAK (East Med USD 7,500/40'; Libya/Algeria/Tunisia USD 9,500/40'); CMA CGM South Asia FAK; IMF EFF expires (Board vote on final review expected before this; date not published) | Container News, 29–30 Nov; EnterpriseAM calendar |
| 17 Dec 2026 | CBE MPC (eighth meeting of 2026) | EnterpriseAM calendar, 30 Nov |
| 17–20 Dec 2026 | Handling Expo, EIEC Cairo | EnterpriseAM calendar, 30 Nov |
| ~17 Dec 2026 | Indonesia's import conditions for Egyptian peanuts take effect | EnterpriseAM, 26 Nov |
| 20 Dec 2026 | ESL IRC2 (Mundra–Nhava Sheva–Jeddah–Aqaba) first sailing; Gemini AE3/NE3 Suez switch (Issue 002) | Container News, 29 Nov |
| 31 Dec 2026 | End of AlexFert's revised gas price period; end of export rebate phase 1 | Zawya / Arab Finance, 23 Nov; Issue 002 |
| 1 Jan 2027 | Private-sector minimum wage EGP 8.5k; EU MOAH limits and baby-food contaminant limits; CBAM definitive phase | EnterpriseAM calendar and 23 Nov |
| 9–12 Jan 2027 | Afro Plast, EIEC Cairo | EnterpriseAM calendar |
| 14 Jan 2027 | Gemini AE1/NE2 Suez switch (Damietta Express) | Issue 002 |
| 29 Jan 2027 | EU MRLs for benomyl, carbendazim and thiophanate-methyl drop to the lowest detectable level | EnterpriseAM, 23 Nov |
| 1–3 Feb 2027 | Agri Expo, CICC Cairo | EnterpriseAM calendar |

---

## Not verified / dropped

**Not verified (search results only, or the page could not be fetched; do not publish as fact):**
- **IMF Executive Board date or approval** for the eighth EFF and third RSF reviews. imf.org was refused by the proxy, and no fetched page gives a date.
- **Official CBE USD/EGP rate for 23–30 Nov.** cbe.org.eg WAF. The only rate read is Reuters' 54.42 conversion (item 7).
- **EU ETS implementing regulation text** adding Damietta and Abu Qir. A search snippet mentions a Commission draft, Ares(2026)7140141 (17 July 2026), amending Implementing Regulation (EU) 2025/1127, whose annex lists East Port Said and Tanger Med. eur-lex, the Commission and europalov.no were all refused. The adopted act number and any additional ports are unverified.
- **Export rebate programme**: no payout, rule clarification or briefing outcome was found on a fetched page. Search results returned only July–August 2026 Ahram items, and Ahram is 403.
- **CAPMAS trade data for October 2026**: not published in the window (no fetched page). September data (deficit USD 5.3 bn) was covered in Issue 002.
- **November CPI release date** (usually around the 10th): not found on a fetched page.
- **Customs / ACI / Nafeza decrees dated 23–30 Nov**: none found. Search results showed only Decree 262/2026 (May) and the 2021 ACI framework.
- **SCA rebate circulars**: the SCA circulars page returned an empty shell (712 bytes). No new rebate circular was read.
- **Any carrier suspension of Jeddah calls, or a confirmed strike on a Saudi Red Sea port,** after the 29 Nov threat: none found.
- **Result of the EU's non-OECD scrap-recipient list** (due 21 Nov): not found.

**Dropped (verified but not material for freight, or covered last week):**
- Misr Life IPO pricing (EGP 12.80) and subscription, Raya–GPX data centre deal, EFG Hermes IPO fund, Beltone–AXA, FRA insurance rules, mobile-phone price regulation, the EnterpriseAM protectionism explainer (opinion and analysis, no news), green hydrogen exits (no freight angle beyond the existing Sokhna cluster), the Egypt–Germany debt swap, hotel occupancy, and EGX daily moves.

**Hosts refused this week:** imf.org, cbe.org.eg (WAF), dailynewsegypt.com, arabfinance.com, arabnews.com, capmas.gov.eg, mof.gov.eg, cabinet.gov.eg, eur-lex.europa.eu, climate.ec.europa.eu, europalov.no, lr.org. english.ahram.org.eg and egypttoday.com returned 403, and theloadstar.com returned a Cloudflare challenge.
