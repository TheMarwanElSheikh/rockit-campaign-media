# Ocean Freight & Container Shipping: Research Desk Notes
Coverage window: Tuesday 22 December to Sunday 27 December 2026 (items dated 19–21 December that were not in last week's file are flagged with their date). Compiled Sunday 27 December 2026 for Issue 007 ("Voyage 007", dated Monday 28 December).
Method: stories were found through publisher indexes: WordPress post listings and keyword searches for gcaptain.com, hellenicshippingnews.com and freightwaves.com; RSS feeds for The Loadstar, Splash, Seatrade Maritime, Marine Insight, Freightos and Container News; and the Drewry, Xeneta, Freightos and Ship & Bunker pages. Web search was used only to locate pages. Every figure below was read on a page fetched with plain `curl -sL --max-time 30` (no custom user-agent) and extracted with `python3 -I` (two Ningbo Shipping Exchange PDFs were read with `pdftotext`). Raw pages and extracted text are in `/tmp/claude-0/s/864160072066/scratchpad/research_ocean_007/raw/`; scripts are in `/tmp/claude-0/s/864160072066/scratchpad/research_ocean_007/scripts/`. Search snippets were not used as sources. Figures marked "derived" are this desk's own arithmetic. Baseline: Issue 006 desk notes (`newsletter/issues/2026-12-21/research/research_ocean.md`). An Issue 006 item is repeated only where something changed, and the change is stated.

**Two source problems shape this file.** (1) It is a holiday week: Drewry, Xeneta and the Baltic Exchange published no new weekly container reading (Items 1–3), and Hellenic Shipping News posted nothing after 24 December. (2) **Container News was not readable this week.** Its home page and the first page of its RSS feed loaded, but its WordPress JSON, feed page 2 and every article page returned HTTP 403 with the hosting provider's notice "blocked requests from your network after unusual activity" (three attempts, the last on 27 December). Container News was last week's source for all carrier tariff notices, SCA figures and service changes, so those categories are thin below and its headlines are listed under "Not verified". The Loadstar and Seatrade Maritime article pages also returned 403; their material comes from RSS excerpts only and is marked as such.

Background, as stated on the fetched pages: the Iran war that began with US-Israeli strikes on 28 February continues as a stalemate, with a US naval blockade of Iranian ports since July. Attacks on shipping in and around the Gulf set a new weekly record on 14–20 December and continued through 24 December (Item 8). In the Red Sea, the exchange between the Houthis and the Saudi-led coalition escalated: a pier at Saudi Arabia's Jazan port and a tanker alongside a terminal near Jazan were struck on 20 December (Item 7). Carriers continue to route Asia–Europe services back through Suez (Item 6).

**Headline for Egypt this week:** Asia–Med spot rates were still rising into Christmas, but more slowly. Freightos' weekly FBX13 rose 4% to **$7,311/FEU** (+70% and more than $3,000 since early November), and Freightos says the Med hit its high for the year on 21 December. Ningbo's East Mediterranean index was almost flat on 18 December (+0.17%), while its Red Sea index rose 6.4%. **Drewry published no World Container Index for 24 December**, **Xeneta published no weekly update for a second week**, and the **Baltic Exchange week-52 container report was not published** by 27 December, so the Drewry Shanghai–Genoa figure of $6,670 (17 December) remains the latest. The January FAKs filed last week (MSC East Med $8,100/40', CMA CGM $8,700/40') take effect on Friday 1 January and expire by 14 January; no mid-January Med notice could be read. On the risk side, the Houthi campaign against Saudi Red Sea ports produced a death at Jazan port, and a Maersk container ship was damaged at anchor off Khor Fakkan. No new Suez Canal Authority figures were found.

---

## 1. Drewry: no World Container Index published for 24 December; latest reading is still 17 December (composite $4,609/FEU, Shanghai–Genoa $6,670, Shanghai–Rotterdam $4,869); Cancelled Sailings Tracker still 18 December
**Summary:** Drewry's WCI page was fetched three times on 27 December. Its title and body still read "World Container Index - 17 Dec" and "Our detailed assessment for Thursday, 17 Dec 2026". The page's resource list shows the same dates as last week: Intra Asia Container Index 17 Dec, Cancelled Sailings Tracker 18 Dec, Red Sea Diversion Tracker 08 Dec. Hellenic Shipping News, which normally republishes the WCI, carried no new Drewry WCI post in the window. **There is therefore no Drewry figure for the week of 24 December.** The standing text is last week's: composite "rose 6% to $4,609", Shanghai–Rotterdam and Shanghai–Genoa "increased 15% to $4,869 and $6,670", and "Drewry expects rates to increase further in the coming weeks". The Cancelled Sailings Tracker still says 7% of planned East–West sailings will be cancelled between week 52 (21–27 December) and week 3 (18–24 January).
**What changed vs Issue 006:** nothing was published. The 17 December figures are now ten days old.
**Key figures (all 17 Dec, unchanged):**
- WCI composite $4,609/FEU; Shanghai→Genoa $6,670; Shanghai→Rotterdam $4,869
- Shanghai→Los Angeles $6,316; Shanghai→New York $7,660
- CST: 7% of East–West sailings cancelled, weeks 52–3
**Date:** Page fetched 27 Dec 2026; content dated 17 Dec (WCI) and 18 Dec (CST)
**Sources:**
- Drewry Supply Chain Advisors, "World Container Index - 17 Dec", https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry (fetched 27 Dec) [drewry-wci]
- Drewry, "Cancelled Sailings Tracker - 18 Dec", https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/cancelled-sailings-tracker (fetched 27 Dec) [drewry-cst]
**Quotes:**
- Drewry (17 Dec, standing): "Since carriers have announced higher FAK rates and PSS for January, Drewry expects rates to increase further in the coming weeks."
**Why it matters for Egypt shippers:** There is no fresh Drewry benchmark to quote against this week. Any Shanghai–Genoa number in the issue must be labelled "17 December". The next assessment would normally be dated Thursday 31 December; whether Drewry publishes that day is not stated on the page.
**Status:** VERIFIED that nothing new was published as of 27 December. Do not present $6,670 as this week's reading.

---

## 2. Xeneta: no weekly market update for a second week (none since 11 December) and no new analysis in the window; latest Xeneta FE–Med level is still $6,246 (10 December)
**Summary:** Xeneta's news index, fetched 27 December, still lists "Weekly ocean freight market update: 11 December 2026" as the latest weekly update; the newest item on the index is dated 16 December (DAT partnership). Guessed URLs for updates dated 16–25 December all returned HTTP 404. The blog index shows nothing newer than the items covered in Issue 006 (the 2027 Outlook of 14 December and the November Schedule Reliability Scorecard of 15 December). Hellenic Shipping News carried no Xeneta item in the window (keyword search, 22–24 December).
**What changed vs Issue 006:** nothing. This is now two consecutive weeks without a Xeneta weekly level.
**Key figures:**
- Latest Xeneta FE→Med market average: $6,246/FEU on 10 Dec (Issue 005; no newer release)
**Date:** Index fetched 27 Dec 2026
**Sources:**
- Xeneta news index, https://www.xeneta.com/news (fetched 27 Dec) [xeneta-news]
- Xeneta blog index, https://www.xeneta.com/blog (fetched 27 Dec) [xeneta-blog]
**Quotes:** none new.
**Why it matters for Egypt shippers:** No Xeneta number can be used as current. Issue 006's Xeneta points (China Main–Med spot up 60% since 1 October; a 2027 forecast of spot −30% and long-term −5% against Q3 2026) remain its latest published view.
**Status:** VERIFIED that nothing was published. Label $6,246 "10 Dec" if used.

---

## 3. Freightos FBX (published 23 Dec): Asia–Med +4% to $7,311/FEU, up 70% and more than $3,000 since early November; Asia–N. Europe +1% to $4,497; Med hit its year high on 21 December; Baltic Exchange week-52 report not published
**Summary:** Freightos' weekly update was published on 23 December (RSS date). Its title and URL still read "December 15, 2026 Update", which is the publisher's labelling; the content is new. Weekly changes: Asia–Mediterranean (FBX13) +4%, Asia–N. Europe (FBX11) +1%, Asia–USWC (FBX01) +3%, Asia–USEC (FBX03) +3%. Freightos gives rounded levels ($7,300 Med, $4,500 N. Europe); FreightWaves' report of the same update (23 Dec) gives the exact ones: **$7,311** and **$4,497**. Mediterranean rates are "up 70% and more than $3,000/FEU" since early November, "with daily rates climbing moderately so far this week as well". FreightWaves adds that Med rates "hit their highest level of the year on Dec. 21". Freightos now says the levels "are now supported by pre-LNY demand", with the Med's stronger rise "possibly also helped by a higher rate of blanked sailings on this lane". It also reports that "some forwarders are already seeing signs that the pre-holiday demand is past its peak", while "some carriers, expecting volumes to increase in early January, have announced increases of $1,000/FEU or more to start the new year". On routing: "most Asia-Europe capacity is now sailing back through the Red Sea, prices remain about double their levels last year", because the capacity gain "is for now muted by sticky congestion in the Far East which is likely to worsen over the LNY period". The Freightos FBX page's ticker, fetched 27 December, shows FBX13 at $7,446 (+1.84%), FBX11 at $4,763 (+5.92%) and the global FBX at $3,775 (+5.34%); the page does not state the date or the comparison period for these values. The **Baltic Exchange Container Report for week 52** had not appeared on Hellenic Shipping News by 27 December (its latest posts are dated 24 December).
**What changed vs Issue 006:** FBX13's weekly gain slowed again (+20%, +6%, now +4%). Freightos' explanation moved from "congestion and capacity reductions" to pre-LNY demand plus Med blank sailings, and it reports the first signs of demand passing its peak. The transpacific turned up (+3%) after three weeks of falls.
**Key figures:**
- FBX13 Asia→Med: $7,311/FEU (+4% w/w); +70% and >$3,000 since early November; year high on 21 Dec
- FBX11 Asia→N. Europe: $4,497 (+1%); +30% and >$1,000 since early November
- FBX01 Asia→USWC $6,811 (+3%); FBX03 Asia→USEC $8,616 (+3%); transatlantic $2,700 (+6%)
- FBX page ticker (fetched 27 Dec, undated): FBX13 $7,446; FBX11 $4,763; global FBX $3,775
- FBX13 weekly vs WCI Shanghai–Genoa of 17 Dec: +$641/FEU (derived; different dates and methodologies)
- Last week's Baltic end-of-week FBX13 was $7,406 (Issue 006); the weekly average here is $7,311
**Date:** Freightos update published 23 Dec 2026; FreightWaves 23 Dec 2026; FBX page fetched 27 Dec
**Sources:**
- Freightos, "Transpac ocean rates rebounding on possible frontloading – December 15, 2026 Update" (title as published), https://www.freightos.com/freight-resources/transpac-ocean-rates-rebounding-on-possible-frontloading-december-15-2026-update/, 23 Dec 2026, read in full from the Freightos RSS feed [freightos-1223]
- FreightWaves, "Demand and tariff fears push Asia-US ocean container spot rates up 3% to $6,811", https://www.freightwaves.com/news/demand-and-tariff-fears-push-asia-us-ocean-container-spot-rates-up-3-to-6811, 23 Dec 2026 [fw-fbx-1223]
- Freightos, FBX index page, https://www.freightos.com/enterprise/terminal/freightos-baltic-index-global-container-pricing-index/ (fetched 27 Dec) [fbx-page]
**Quotes:**
- Freightos: "Asia – Europe rates trended up again last week, with N. Europe prices up more than $1,000/FEU and 30% since early November to $4,500/FEU, and Mediterranean rates up 70% and more than $3,000/FEU during that stretch to $7,300/FEU".
- Freightos: "Though some forwarders are already seeing signs that the pre-holiday demand is past its peak, some carriers, expecting volumes to increase in early January, have announced increases of $1,000/FEU or more to start the new year."
**Why it matters for Egypt shippers:** FBX13 is the only Asia–Med benchmark with a new reading this week. At about $7,300 it sits $800–1,400 below the January East Med FAKs (derived, Item 5), so the 1 January tariffs still imply a further rise. Freightos' note that demand may already be past its peak is the first sign in these files that the January increases may not hold in full.
**Status:** VERIFIED. The freightos.com article page and WordPress JSON returned a browser-verification page; the full text was read from the site's own RSS feed. The ticker values are undated on the page: do not quote them as "27 December".

---

## 4. Chinese indices: Ningbo NCFI (18 Dec) composite +2.4% to 2,611.45; East Med almost flat (+0.17%), West Med +0.31%, Europe +1.94%, Red Sea +6.37%; SCFI of 18 and 25 December not readable
**Summary:** The Ningbo Shipping Exchange's weekly commentary and data table for the week ending 18 December (PDFs hosted by Hellenic Shipping News, 22 Dec) put the NCFI composite at 2,611.45, up 2.37% from 2,550.87. Eleven of 21 routes rose, eight fell and two were flat. Europe was 2,021.76 (+1.94%), West Mediterranean 3,041.70 (+0.31%) and East Mediterranean 2,484.97 (+0.17%). The Red Sea route rose 6.37% to 3,610.56, North Africa 0.54% to 2,320.78 and the Middle East 2.40% to 6,249.80; India & Pakistan fell 3.88%. The commentary says congestion "at some destination ports has compressed effective capacity" and that, with strong volumes "during the traditional pre-Chinese New Year stockpiling window, leading liner companies have successively raised FAK rates for the first half of January 2027 and imposed peak season surcharges on Europe routes". The NCFI includes surcharges such as war risk and "Suez Canal Transit Surcharge". The **SCFI** for 18 December and 25 December could not be read on any fetched page (see Not verified). No NCFI for 25 December had been posted by 27 December.
**What changed vs Issue 006:** last week the 18 December NCFI was a PDF link that had not been read; it is now read. On the Ningbo measure the Med legs stalled in the week to 18 December while the Red Sea leg accelerated.
**Key figures (18 Dec vs 11 Dec):**
- NCFI composite 2,611.45 (+2.37%; +60.58 points, derived)
- Europe 2,021.76 (+1.94%); W. Med 3,041.70 (+0.31%); E. Med 2,484.97 (+0.17%); Black Sea 2,394.57 (−3.07%)
- Red Sea 3,610.56 (+6.37%); N. Africa 2,320.78 (+0.54%); Middle East 6,249.80 (+2.40%)
- W. America 3,632.96 (+6.27%); E. America 2,937.75 (+5.70%)
**Date:** Issued 18 Dec 2026; posted by Hellenic Shipping News 22 Dec 2026
**Sources:**
- Hellenic Shipping News / Ningbo Shipping Exchange, "Ningbo Containerized Freight Index Report, 18 December 2026", https://www.hellenicshippingnews.com/ningbo-containerized-freight-index-report-18-december-2026/, 22 Dec 2026 [ncfi-1218]
- Commentary PDF: https://www.hellenicshippingnews.com/wp-content/uploads/2026/12/Ningbo-Containerized-Freight-Index-Weekly-Commentary-2026-12.12-12.18.pdf ; data PDF: https://www.hellenicshippingnews.com/wp-content/uploads/2026/12/NCFI-Weekly-Index-Data-2026-12.12-12.18.pdf
**Quotes:**
- Ningbo Shipping Exchange: "Freight indices in the routes from Ningbo to East Mediterranean and West Mediterranean quote 2485.0 points and 3041.7 points, growing by 0.2% and 0.3% against last week respectively."
**Why it matters for Egypt shippers:** The Ningbo East Med index is the Chinese benchmark closest to Egypt's Mediterranean ports, and the Red Sea index covers the Jeddah/Sokhna trade. East Med was flat in the week before the January FAKs, while the Red Sea leg rose more than 6%. Importers using the new China–Jeddah–Sokhna loops should expect firmer quotes on that leg than on the Med leg.
**Status:** VERIFIED for the NCFI (index points, not dollars). The SCFI is NOT VERIFIED this week.

---

## 5. Carrier pricing: the 1 January Med FAKs filed last week take effect on Friday; no mid-January Asia–Med notice from any carrier could be read (Container News blocked); Ningbo and Freightos confirm early-January increases and PSSs
**Summary:**
- **In force from Friday 1 January (carried forward from Issue 006, not re-read this week):** MSC Far East→East Med FAK $5,900/20' and $8,100/40', valid "no later than 14 January 2027"; CMA CGM Asia→East Med $7,000/$8,700 for 1–14 January; North Africa up to $10,500–10,600/40'; Maersk Far East→N. Europe PSS $2,000/40'; MSC January fuel surcharge $311/TEU.
- **Corroboration read this week:** the Ningbo Shipping Exchange (18 Dec) says "leading liner companies have successively raised FAK rates for the first half of January 2027 and imposed peak season surcharges on Europe routes", and that on the Middle East route "leading liners imposed peak season surcharges for early January 2027". Freightos (23 Dec) says "some carriers … have announced increases of $1,000/FEU or more to start the new year".
- **Mid-January (from 15 January):** no FAK, GRI or PSS notice for Asia→Med, East Med or Egypt from MSC, CMA CGM, Maersk, Hapag-Lloyd, ONE, Evergreen or COSCO was found on any readable page. Carrier sites were not reachable, and Container News, which reported last week's notices, was blocked.
- **Other notices (RSS excerpt / headlines only):** The Loadstar (RSS excerpt, 22 Dec) reports that Maersk "has introduced a steep surcharge ladder that could see charges hit €1,400 for 40ft boxes travelling along the Rhine", starting at €60 per 40ft, tied to the Kaub gauge. Container News headlines seen on its home page but not read: "Maersk revises peak season surcharges from Indian subcontinent and Middle East to North America", "Maersk cuts emergency surcharges from Indian subcontinent to Latin America", "Swire Shipping raises terminal handling charges at Port Klang".
- **Context (Loadstar RSS excerpt, 24 Dec, year review):** in mid-August MSC was preparing an FAK of $7,800/40' to North Europe while Maersk "had just cancelled a planned peak season surcharge (PSS) on Asia-Mediterranean cargo" and CMA CGM cut its proposed FAK to $6,200/40'. It is a reminder that filed levels are sometimes withdrawn.
**What changed vs Issue 006:** no new tariff was verified. The change is the calendar: last week's notices now take effect within the issue week, and the 14 January expiry is 17 days away with no successor notice readable.
**Key figures:**
- East Med FAK from 1 Jan: MSC $8,100/40'; CMA CGM $8,700/40' (Issue 006 [cn-msc-jan], [cn-cma-med-jan])
- Gap to FBX13 weekly ($7,311): MSC +$789, CMA CGM +$1,389 (derived)
- Maersk Rhine low-water surcharge ladder: €60 to €1,400 per 40ft (Loadstar RSS excerpt)
**Date:** 18–24 Dec 2026
**Sources:**
- [ncfi-1218] (URL in Item 4); [freightos-1223] (URL in Item 3)
- The Loadstar (RSS excerpt), "Concern grows that low water on the Rhine is making barges unviable", https://theloadstar.com/concern-grows-that-low-water-on-the-rhine-is-making-barges-unviable/, 22 Dec 2026 [loadstar-rhine]
- The Loadstar (RSS excerpt), "The price-setters and the price-breakers: how shipping lines played the market in 2026", https://theloadstar.com/the-price-setters-and-the-price-breakers-how-shipping-lines-played-the-market-in-2026/, 24 Dec 2026 [loadstar-pricesetters]
- Issue 006 notes, Item 4 (Container News reports of 14–21 Dec) for the carried-forward tariff levels
**Quotes:**
- Ningbo Shipping Exchange: "leading liner companies have successively raised FAK rates for the first half of January 2027 and imposed peak season surcharges on Europe routes."
**Why it matters for Egypt shippers:** From Friday, published FAK for a 40' from the Far East to Egypt's Mediterranean ports is $8,100–8,700 before Suez and piracy surcharges. Spot is about $800–1,400 below that on FBX (derived), so there is room to negotiate, and Freightos reports early signs that demand has peaked. Ask carriers now for the 15 January level in writing; nothing has been published that this desk could read.
**Status:** PARTIAL. January 1 levels are carried forward from Issue 006 and were not re-verified. Absence of a mid-January notice means "not found on a readable page", not "not issued".

---

## 6. Suez Canal: no new SCA figures in the window; The Loadstar says "just north of 1%" of the global box fleet is still routed around the Cape; Freightos says most Asia–Europe capacity is back in the Red Sea; MSC will send one Asia–Med backhaul via the Cape from February
**Summary:**
- **SCA:** no Suez Canal Authority statement dated 22–27 December was found on a readable page. The latest SCA figures remain those in Issue 006 (1–15 December: 726 transits, $373m, +36.7% and +100.5% y/y; 2026 forecast $6.4bn). A Container News headline located by search, "Suez Canal revenues surge 105% in November as vessel traffic recovers" (dated 25 December in the search result), could not be opened; the November figures it names ($780m, 1,550 transits) were already in Issue 004.
- **Share of the fleet still on the Cape (Loadstar RSS excerpt, 23 Dec):** "it is now claimed just north of 1% of the global box fleet is routing around the Cape". The same excerpt says "port congestion and strong seasonal cargo demand are playing their part in masking what appears to be a growing imbalance between containership supply and demand as major operators prepare to return services to the Suez Canal". The source of the 1% claim is cut off in the excerpt.
- **Freightos (23 Dec):** "most Asia-Europe capacity is now sailing back through the Red Sea, prices remain about double their levels last year".
- **A service going the other way (Loadstar RSS excerpt, 22 Dec):** MSC "is set to transform one of its Asia-Mediterranean strings into an Asia-Europe-West Africa service". "From February, the carrier's Zephyr service will feature three West African calls on its backhaul leg, which will now be routed via the Cape of Good Hope rather than the Suez Canal". A Container News headline ("MSC expands direct West Africa–Asia connectivity with enhanced Zephyr service") matches but was not read.
- **Drewry's Red Sea Diversion Tracker** is still dated 8 December.
**What changed vs Issue 006:** no new traffic count. The "1% of the fleet" claim and Freightos' "most capacity" statement are new qualitative markers that the return is nearly complete on the main lines. MSC's Zephyr change is the first verified case in these files of an Asia–Med backhaul moving from Suez to the Cape for commercial (not security) reasons.
**Key figures:**
- Latest SCA: 726 transits and $373m in 1–15 Dec (Issue 006, unchanged)
- Cape-routed share of global box fleet: "just north of 1%" (claim, Loadstar RSS excerpt)
- MSC Zephyr: three West African backhaul calls from February; backhaul via the Cape
**Date:** 22–23 Dec 2026
**Sources:**
- The Loadstar (RSS excerpt), "Asian port congestion restricts capacity released by Suez transit returns", https://theloadstar.com/asian-port-congestion-restricts-capacity-released-by-suez-transit-returns/, 23 Dec 2026 [loadstar-suez-congestion]
- The Loadstar (RSS excerpt), "MSC's Zephyr service to become Asia-Europe-West Africa string", https://theloadstar.com/mscs-zephyr-service-to-become-asia-europe-west-africa-string/, 22 Dec 2026 [loadstar-zephyr]
- [freightos-1223] (URL in Item 3); [drewry-wci] (resource list, Item 1)
**Quotes:**
- The Loadstar: the Zephyr backhaul "will now be routed via the Cape of Good Hope rather than the Suez Canal – rather ironic, given the industry focus on carriers returning services to Red Sea routings."
**Why it matters for Egypt shippers:** Mainline traffic past Port Said keeps recovering, but the gain in capacity is being absorbed by congestion in Asia, which is why rates have not fallen. Egyptian exporters to Asia who use MSC's Zephyr backhaul should ask whether their port call and transit time change from February.
**Status:** PARTIAL. No SCA primary or secondary figure for the window. Loadstar items are RSS excerpts only; the Zephyr rotation and its Egypt calls, if any, were not read.

---

## 7. Red Sea: Houthi–Saudi exchange escalates. Jazan port pier struck on 20 December (one worker killed); tanker struck alongside a terminal 35nm north-west of Jazan; Houthis say all Saudi Red Sea ports are targets; four still missing from the *Lilac*
**Summary:**
- **Jazan port (20 Dec):** a projectile "struck the marine pier of the Jazan City Port for Primary and Downstream Industries", killing one Filipino worker and injuring two (Saudi Ministry of Energy, via Marine Insight citing the Saudi Gazette/SPA). There was "a limited fire at the pier", and "the port continued its operations without any disruption". Coalition spokesman Maj. Gen. Turki Al-Maliki said the Houthis attacked the pier. Marine Insight describes the terminal as having about 1,250 metres of quay and container capacity above one million TEU a year, and says it was also struck the previous month.
- **Tanker near Jazan (20 Dec):** UKMTO reported, in a delayed notice, a tanker "struck by an unknown projectile" while "alongside an oil terminal, around 35 nautical miles northwest of Jazan" (Ship & Bunker, 22 Dec). gCaptain (22 Dec): "Responsibility for the Jizan attack has not been established." JMIC's 20 December update still recorded no corroborated attack on commercial shipping in the Red Sea since 24 August.
- **Threats and claims:** Houthi spokesman Yahya Saree said "Jeddah port and all Saudi Red Sea ports would be targets" after the coalition's strike on Ras Isa, and said Houthi forces "struck three targets in Saudi Arabia's Jazan region, including a power station; Riyadh has not commented" (Investing.com via HSN, 21 Dec). Marine Insight reports Houthi attacks on a Jazan power plant (16 Dec) and power distribution station (18 Dec) "according to Saudi media", and a Houthi attack on a gas facility in Jeddah. On 24 December Energy Aspects' Richard Price referred to "Houthis claiming more attacks on Saudi energy infrastructure today" (Ship & Bunker).
- **Ras Isa (19 Dec):** India's shipping minister said the LPG tanker *Ruha Gas* (Mozambique flag, 19 Indian crew) was hit by a projectile while moored at Ras Isa; all crew safe. The coalition says it targeted three vessels it accused of smuggling supplies to the Houthis.
- ***Lilac* follow-up:** India's minister said on 21 December that two Indian nationals "are still among the four people missing" and that 19 of 23 on board were rescued. No party has claimed the 16 December attack and no further investigation result was found. Marine Insight's 22 December text calls the ship a "Chinese-flagged bulk carrier MV Lilac" that "sank"; last week's sources (Vanguard via gCaptain) called it a Dominica-flagged oil/chemical tanker. The discrepancy is not resolved.
- **Saudi ports, commercial side:** Mawani and Maersk met on 20 December to discuss expanding Maersk's presence in Saudi ports and "facilitating transit cargo movement to and from Gulf countries through Saudi ports"; Maersk's Jeddah logistics park is valued at SR1.3bn ($826.66m) on 225,000 m² (Arab News via HSN, 23 Dec).
**What changed vs Issue 006:** last week the Saudi-port threat was a statement and a thinner Jeddah anchorage. This week a Saudi Red Sea port and a tanker at a Saudi terminal were hit, with one death, and Saudi Arabia attributes the port strike to the Houthis. No container ship or container terminal at Jeddah is reported hit. No update on the Jeddah anchorage count was found.
**Key figures:**
- Jazan pier strike, 20 Dec: 1 killed, 2 injured; port stayed open (Saudi Energy Ministry)
- Tanker struck alongside terminal ~35nm NW of Jazan, 20 Dec (UKMTO); damage unknown
- *Lilac*: 19 of 23 rescued, 4 missing (India, 21 Dec)
- JMIC: no corroborated Red Sea attack on commercial shipping since 24 Aug (as of 20 Dec, before the Jazan tanker report)
**Date:** 19–24 Dec 2026
**Sources:**
- Marine Insight, "Projectile Strike On Saudi Arabia's Jazan Port Pier Kills Filipino Worker And Injures 2 Others", https://www.marineinsight.com/jazan-port-pier-projectile-strike-worker-killed/, 22 Dec 2026 (read from RSS full text) [mi-jazan]
- Ship & Bunker, "Tanker Hit by Unknown Projectile Off Saudi Arabia", https://shipandbunker.com/news/emea/546983-tanker-hit-by-unknown-projectile-off-saudi-arabia, 22 Dec 2026 [sab-jazan-tanker]
- gCaptain, "LNG Tanker Set Ablaze as Fresh Attacks Rock Middle East Shipping", https://gcaptain.com/lng-tanker-set-ablaze-as-fresh-attacks-rock-middle-east-shipping/, 22 Dec 2026 [gc-ablaze]
- Hellenic Shipping News / Investing.com, "Iran says two more tankers hit Hormuz mines; Houthis threaten Saudi Red Sea ports", https://www.hellenicshippingnews.com/iran-says-two-more-tankers-hit-hormuz-mines-houthis-threaten-saudi-red-sea-ports/, 21 Dec 2026 [hsn-houthi-ports]
- Marine Insight, "All 40 Indian Seafarers Safe After 2 Tankers Attacked Near Iraq And In Red Sea", https://www.marineinsight.com/indian-seafarers-safe-tanker-attacks-iraq-red-sea/, 22 Dec 2026 (RSS full text) [mi-indian-crew]
- Ship & Bunker, "Trump Causes Further Crude Declines, But Prices Still Headed For Massive 48% Yearly Increase", https://shipandbunker.com/news/world/259162-trump-causes-further-crude-declines-but-prices-still-headed-for-massive-48-yearly-increase, 24 Dec 2026 [sab-crude-1224]
- Hellenic Shipping News / Arab News, "Saudi Ports Authority and shipping giant Maersk discuss strengthening partnership", https://www.hellenicshippingnews.com/saudi-ports-authority-and-shipping-giant-maersk-discuss-strengthening-partnership/, 23 Dec 2026 [hsn-mawani-maersk]
**Quotes:**
- gCaptain: "As of Sunday's JMIC update, no corroborated attack on commercial shipping in the Red Sea had been recorded since August 24. Responsibility for the Jizan attack has not been established."
- Marine Insight (Saudi Energy Ministry account): the fire "was put out quickly, and the port continued its operations without any disruption."
**Why it matters for Egypt shippers:** The threat to Saudi Red Sea ports is now being carried out at Jazan, in the far south. Jeddah, which the China–Jeddah–Sokhna loops call before Egypt, has been named as a target but no hit on its container terminals is reported. Keep war-risk and deviation clauses under review on any booking that calls Jeddah, and ask the carrier what it will do if Jeddah is skipped.
**Status:** VERIFIED as reported. Attribution: Saudi Arabia and the coalition blame the Houthis for the Jazan pier strike; the Houthis claim strikes in the Jazan region; responsibility for the tanker near Jazan and for the *Lilac* is UNCONFIRMED. The Jeddah gas-facility strike is a coalition claim relayed by Marine Insight; no primary report was read.

---

## 8. Hormuz and the Gulf: record 13 ships attacked on 14–20 December; seven more by 22 December, including two LNG carriers and the container ship *Charlotte Maersk* off Khor Fakkan; tankers hit off Oman on 24 December with casualties; no carrier response found to Iran's 1 January Israel-call rule
**Summary:**
- **Record week:** "At least 13 vessels, mostly oil tankers, were attacked between 14 and 20 December", the largest weekly number reported to UKMTO since the war began (BBC Verify via HSN, 23 Dec). At least three were near Fujairah and four off Iraq (Vanguard). Marine Insight's account adds that "roughly a fifth of the 174 tankers active in the Gulf shuttle trade" have been hit at least once and that some operators are moving ship-to-ship transfers south to Sohar.
- **21–24 December:** gCaptain (22 Dec) counted "seven vessels reported struck since Sunday". These include the LNG carrier *GasLog Greece* (fire, extinguished) and "a cargo ship" off Khor Fakkan; Nakilat's Q-Flex *Al Shamal* (Qatar's Foreign Ministry blames Iran); and tankers *Ophelia I*, *Trident 9*, *Flora* and *Wildebeest* off Basra. On 24 December a tanker at anchor 22nm north of Sohar was struck with "multiple casualties" (UKMTO); India says two Indian seafarers are missing from the Nicaragua-flagged *Al Tarf*, and Ship & Bunker says at least four vessels were reportedly attacked that day.
- **Container ship:** Maersk told Reuters that *Charlotte Maersk* "sustained superficial damage after being hit by what was believed to be debris" on 22 December while "anchored off Khor Fakkan, waiting to enter the port". "The crew was unharmed and the vessel remained manoeuvrable. The origin of the debris was unknown." (Ship & Bunker, 24 Dec.) A Seatrade RSS excerpt says the vessels struck "in and around Fujairah anchorage include Maersk boxship".
- **Iran's position:** the IRGC Navy says four tankers "involved in illegal crude oil transfer" caught fire, two after "striking naval mines", and warns ships that pass "without coordination with the Persian Gulf Strait Authority (PGSA)" that "they will face the risk of encountering naval mines" (Press TV via HSN). CENTCOM has rejected the mine claims (Marine Insight).
- **US blockade:** on 22 December a US aircraft disabled the Panama-flagged *Ken G* in the Gulf of Oman; CENTCOM says it has redirected 175 commercial vessels and disabled eight since July (AFP via HSN).
- **Traffic and outlook:** the US "facilitated" about 33 vessels a day through Hormuz in December, about the same as November. Kpler puts oil flows through the Strait at about 11.7m b/d, "about 68% of the pre-war average". JMIC had recorded 233 confirmed vessel incidents since 1 March as of 20 December. On 22 December President Trump said, "There is no immediate plan, we're not looking for anything immediate". The International Crisis Group's Ali Vaez: "Tehran is likely to take bolder steps soon as the new US Congress comes into office in two weeks".
- **Iran's Israel-call rule (1 January):** no new statement from the PGSA and **no response from any container carrier** was found on a readable page in the window. The rule as first reported (Marine Insight, 12 Dec): a 24-month Hormuz ban from 1 January 2027 on "vessels of all nationalities that make port calls in Israel", in addition to the existing ban on Israel-linked ships; the PGSA "has not explained how it would identify ships that had visited Israeli ports or how the ban would be enforced".
- **Insurance (Seatrade RSS excerpt, 22 Dec):** "28 February 2027 will mark the first anniversary Iran war and owners would be able to declare CTL on vessels that remain stranded in the Gulf".
**What changed vs Issue 006:** the record moved from Orbital's count (15 ships on 12–18 Dec) to UKMTO-reported incidents (13 on 14–20 Dec), and attacks continued at a similar pace into Christmas. A Maersk container ship was damaged at a container gateway outside the Strait, the first container-ship incident in these files since the Gulf of Oman workaround began. LNG carriers are now being hit. US-assisted transits are unchanged at about 33 a day.
**Key figures:**
- 13 vessels attacked 14–20 Dec (BBC Verify/UKMTO); 7 more reported 20–22 Dec (gCaptain); at least 4 on 24 Dec (Ship & Bunker)
- JMIC: 233 confirmed vessel incidents since 1 March (as of 20 Dec); 12 struck in the Strait since 1 Dec
- US-facilitated transits ~33/day in December; oil flows ~11.7m b/d, ~68% of pre-war (Kpler)
- CENTCOM: 175 vessels redirected, 8 disabled since July
- *Charlotte Maersk*: superficial damage at anchor off Khor Fakkan, 22 Dec; crew unharmed
**Date:** 20–26 Dec 2026
**Sources:**
- Hellenic Shipping News / BBC, "Hormuz ship attacks reach new weekly record", https://www.hellenicshippingnews.com/hormuz-ship-attacks-reach-new-weekly-record/, 23 Dec 2026 [bbc-record]
- [gc-ablaze] (URL in Item 7)
- gCaptain, "Tanker Attacks Mount Off Iraq as Gulf Shipping Faces Sustained Onslaught", https://gcaptain.com/tanker-attacks-mount-off-iraq-as-gulf-shipping-faces-sustained-onslaught/, 23 Dec 2026 [gc-iraq]
- gCaptain/Reuters, "Two Tankers Attacked Off Oman, UKMTO Says", https://gcaptain.com/two-tankers-attacked-off-oman-ukmto-says/, 24 Dec 2026 [gc-oman]
- Ship & Bunker, "Maersk Boxship Hit by Debris Off UAE Coast: Report", https://shipandbunker.com/news/emea/527974-maersk-boxship-hit-by-debris-off-uae-coast-report, 24 Dec 2026 [sab-maersk]
- Ship & Bunker, "Two Seafarers Missing After Tanker Attack Off Oman", https://shipandbunker.com/news/emea/441263-two-seafarers-missing-after-tanker-attack-off-oman, 25 Dec 2026 [sab-altarf]; "Qatar Blames Iran for Attack on LNG Carrier", https://shipandbunker.com/news/emea/948986-qatar-blames-iran-for-attack-on-lng-carrier, 24 Dec 2026 [sab-qatar]
- Hellenic Shipping News / Press TV, "Four oil tankers ablaze in Strait of Hormuz for illegal crude oil transfer: IRGC", https://www.hellenicshippingnews.com/four-oil-tankers-ablaze-in-strait-of-hormuz-for-illegal-crude-oil-transfer-irgc/, 23 Dec 2026 [presstv-irgc]
- Hellenic Shipping News / AFP, "US says it disabled ship that tried to violate Iran ports blockade", https://www.hellenicshippingnews.com/us-says-it-disabled-ship-that-tried-to-violate-iran-ports-blockade/, 24 Dec 2026 [afp-keng]
- Marine Insight, "Record 13 Ships Attacked In A Single Week Around Strait Of Hormuz And Gulf", 22 Dec 2026, and "Iran Announces 24-Month Hormuz Ban On Ships Calling At Israeli Ports From January 2027", https://www.marineinsight.com/hormuz-ban-israeli-ports/, 12 Dec 2026 (RSS full text) [mi-record], [mi-israel-ban]
- [sab-crude-1224] (URL in Item 7); Seatrade Maritime (RSS excerpts), "Gaslog LNG carrier among ships hit across the Gulf" and "Marine insurers face billions in total loss claims for ships trapped inside Hormuz", 22 Dec 2026 [seatrade-rss]
**Quotes:**
- Maersk spokesperson (via Reuters/Ship & Bunker): the vessel was "anchored off Khor Fakkan, waiting to enter the port".
- IRGC Navy (via Press TV): ships passing without PGSA coordination "will face the risk of encountering naval mines."
- Kpler's Homayoun Falakshahi (via BBC): "We think the stalemate, no war no peace, will stay for all of 2027."
**Why it matters for Egypt shippers:** Khor Fakkan is one of the main container gateways used for Egypt–Gulf cargo while Jebel Ali is cut off, and a container ship has now been damaged waiting to berth there. Expect war-risk and emergency surcharges on Gulf cargo to stay or rise in January. For the 1 January Israel-call rule, ask carriers whether any ship on an Egypt–Gulf or East Med rotation also calls Haifa or Ashdod; none has published a position this desk could read.
**Status:** VERIFIED as reported. Attribution: Qatar and Western sources blame Iran; Iran says the tankers hit mines or were "violating" ships; UKMTO does not attribute. Maersk calls the *Charlotte Maersk* object "debris" of unknown origin; the Seatrade excerpt lists it among vessels "struck". Whether it was targeted is UNCONFIRMED.

---

## 9. 2027 networks and Egypt port calls: no Gemini rotations and no OCEAN Alliance 2027 product published in the window; MSC reshapes an Asia–Med string; Maersk's first 24,000 TEU ships confirmed at Hengli
**Summary:**
- **Gemini (Maersk/Hapag-Lloyd):** no rotation list for the post-Lunar New Year network was found. The position is as in Issue 006: phased in "gradually after the Lunar New Year 2027", rotations and Egypt calls not yet published. A Container News headline located by search, "Gemini's Suez return puts network flexibility to the test" (24 Dec), could not be opened.
- **Premier Alliance:** no change found to the April–May 2027 rotations in Issue 006 (Damietta on FE3, MD1, FIM, ISE and EC3; Sokhna on MD1 and FIM).
- **OCEAN Alliance:** no 2027 ("Day 11") product was found on a readable page. A search result pointed to a Splash article on alliance port-call changes, but Splash article pages are blocked and the piece is not in its RSS pages fetched this week.
- **MSC Zephyr (Loadstar RSS excerpt, 22 Dec):** one of MSC's Asia–Mediterranean strings becomes an Asia–Europe–West Africa service from February, with the backhaul via the Cape (Item 6).
- **Fleet (Marine Insight, 22 Dec; HSN, 22 Dec):** Hengli Heavy Industry confirmed on 16 December firm orders from Maersk for 12 × 24,000 TEU LNG dual-fuel ships, for delivery in 2030–2031, each carrying 3,432 TEU more than Maersk's current largest; Maersk holds options for 12 more. Hengli now has 32 firm Maersk orders (with 20 × 18,600 TEU ordered in September).
- **COSCO (Loadstar RSS excerpt, 22 Dec):** expects electric vehicles and car parts "to buck the usual off-season trend in Asia-Europe shipping"; China's vehicle exports reached 10.3m units in the first 11 months.
**What changed vs Issue 006:** nothing new on Egypt port calls. The Zephyr change and the Hengli confirmation are the only verified network and fleet items.
**Key figures:**
- Gemini 2027 rotations: not published. Premier 2027: unchanged (April–May)
- Maersk: 12 × 24,000 TEU firm at Hengli, delivery 2030–31; 12 options
**Date:** 22–24 Dec 2026
**Sources:**
- [loadstar-zephyr] (URL in Item 6)
- Marine Insight, "China's Hengli To Build Maersk's First Ever 24,000 TEU Container Ships", https://www.marineinsight.com/hengli-maersk-24000-teu-container-ships/, 22 Dec 2026 (RSS full text) [mi-hengli]
- The Loadstar (RSS excerpt), "Chinese EVs and car part exports will buck off-peak Asia-Europe trend", https://theloadstar.com/chinese-evs-and-car-part-exports-will-buck-off-season-asia-europe-trend/, 22 Dec 2026 [loadstar-evs]
**Quotes:** none new.
**Why it matters for Egypt shippers:** The Egypt calls listed in Issue 006 stand. The open question is still whether Port Said and Damietta stay on Gemini's redesigned loops after 6 February; Maersk and Hapag-Lloyd have not said.
**Status:** PARTIAL (holiday week; main trade-press sources for service changes blocked).

---

## 10. Reliability and 2027 supply: Sea-Intelligence global schedule reliability 48.2% in November (+0.4pp m/m, −15.8pp y/y); Freightos expects 2027 rates to ease but not to 2025 levels; first test "after Lunar New Year"
**Summary:**
- **Sea-Intelligence (Loadstar RSS excerpt, 23 Dec):** "global schedule reliability improved by just 0.4 percentage points month on month in November, to 48.2%, the second-lowest reading for the month on record. Reliability was down 15.8 percentage points year on year". Carriers "are ending the year with their schedule reliability languishing at levels not seen since the pandemic". This measure differs from Xeneta's 22% global on-time figure for November (Issue 006).
- **Freightos 2027 forecast (via FreightWaves, 21 Dec):** rates "may fall year on year as capacity grows and congestion eases, but may not return to 2025 levels while fuel costs stay high". New deliveries and the Red Sea return "will add capacity faster than demand grows". Carriers "still have levers they haven't used, including scrapping, slow steaming and chronic port congestion". "The first test is expected after Lunar New Year." Freightos expects Panama Canal draft restrictions in the first half of 2027 (El Niño).
- **Congestion masks oversupply (Loadstar RSS excerpt, 23 Dec):** congestion and seasonal demand are "masking what appears to be a growing imbalance between containership supply and demand".
- **Transpacific (Loadstar RSS excerpt, 23 Dec, citing Alphaliner):** the trade "experienced one of the largest capacity increases over the course of this year" while forwarders still struggle for space.
- **Insurance cost:** the International Group of P&I Clubs finalised its 2027/28 reinsurance programme; its reinsurance committee chair called the renewal "a challenging one particularly given the impact of the payment of the largest ever claim on the Group's reinsurance contract for the Baltimore bridge incident" (Gard circular via HSN, 24 Dec). The rate table is an image and was not read. A Seatrade RSS excerpt (21 Dec) is headlined "Containership reinsurance costs to jump 24% in 2027".
**What changed vs Issue 006:** Sea-Intelligence's November global figure is new (last week's file had its October Asia reading, 34.3%). Freightos adds a forecaster to BIMCO, Xeneta and S&P, with the same direction and a fuel-cost floor.
**Key figures:**
- Global schedule reliability, Nov: 48.2% (+0.4pp m/m; −15.8pp y/y) (Sea-Intelligence, RSS excerpt)
- P&I: club retention unchanged at $10m; pool $100m (Gard circular)
**Date:** 21–24 Dec 2026
**Sources:**
- The Loadstar (RSS excerpt), "Ocean carrier schedule reliability at its worst since Covid", https://theloadstar.com/ocean-carrier-schedule-reliability-at-its-worst-since-covid/, 23 Dec 2026 [loadstar-si-nov]
- FreightWaves, "Freightos 2027 forecast: Ocean rates likely to ease as overcapacity looms, air cargo holds steady", https://www.freightwaves.com/news/freightos-2027-forecast-ocean-rates-likely-to-ease-as-overcapacity-looms-air-cargo-holds-steady, 21 Dec 2026 [fw-freightos-2027]
- [loadstar-suez-congestion] (URL in Item 6); The Loadstar (RSS excerpt), "Transpacific space squeeze persists despite surge in fleet capacity", https://theloadstar.com/transpacific-space-squeeze-persists-despite-surge-in-fleet-capacity/, 23 Dec 2026 [loadstar-transpac]
- Hellenic Shipping News / Gard, "10/2026: Reinsurance arrangements for the 2027 policy year arranged through the International Group of P&I Clubs", https://www.hellenicshippingnews.com/10-2026-reinsurance-arrangements-for-the-2027-policy-year-arranged-through-the-international-group-of-pi-clubs/, 24 Dec 2026 [gard-ig]
- Seatrade Maritime (RSS excerpt), "Containership reinsurance costs to jump 24% in 2027", 21 Dec 2026 [seatrade-rss]
**Quotes:**
- FreightWaves (Freightos forecast): "The first test is expected after Lunar New Year."
**Why it matters for Egypt shippers:** Fewer than half of ships arrive on time on Sea-Intelligence's measure, so buffers on Asia–Egypt and Egypt–Europe deliveries remain necessary. Forecasters agree rates should ease after Lunar New Year; Freightos adds that fuel costs tied to Hormuz limit how far.
**Status:** PARTIAL. Sea-Intelligence and Alphaliner figures are Loadstar RSS excerpts only. The 24% containership reinsurance figure is a headline only.

---

## 11. Egypt ports and services: no new service or port notice could be verified this week; items dated just before the window: SCZONE contracts reach $18.43bn (14 port projects, $1.536bn); a new China–Jeddah–Egypt "Red Sea express" service at Jeddah (headline only)
**Summary:**
- **This week:** no Egypt port call change, terminal notice or port statistic dated 22–27 December was found on a readable page. Container News (last week's source for five of the six service items) was blocked, and Egyptian news hosts are not reachable from this environment. The Issue 006 items stand unchanged: CMA CGM EPIC westbound Port Said call; KMTC and Yang Ming slots on China–Jeddah–Sokhna loops (Yang Ming from January); CU Lines ME3 Sokhna–Alexandria–Turkey; MSC EMUSA dropping Damietta from late December; Maersk's retroactive Egypt inland increase after the 9 December fuel price rise (still no percentage found).
- **SCZONE (Arab Finance via Zawya, 16 Dec; not in last week's file):** the Suez Canal Economic Zone secured investment contracts worth $18.43bn for 445 projects between 1 July 2022 and 15 December 2026, including "14 projects at seaports with $1.536 billion in investment". SCZONE revenue was EGP 16.52bn in FY 2025/26 (EGP 3.49bn in FY 2021/22).
- **Jeddah–China–Egypt (Seatrade RSS excerpt, 18 Dec; not in last week's file):** "Mawani adds Red Sea express service at Jeddah Islamic Port. The new service operated by three container lines will strength maritime connectivity with China and Egypt". The article could not be opened, so the lines, rotation and Egyptian port are not known; it may be one of the China–Jeddah–Sokhna loops already in Issue 006.
- **Rates on Egypt-relevant Ningbo routes (Item 4):** Red Sea +6.37%, East Med +0.17%, North Africa +0.54% in the week to 18 December.
- **Regional transhipment context:** Valenciaport handled 492,241 TEU in November; its transhipment traffic fell 6.68% to 166,970 loaded TEU (Port Authority of Valencia via HSN, 23 Dec).
**What changed vs Issue 006:** no verified change. MSC's EMUSA Damietta omission and Yang Ming's Sokhna slots fall due around the issue date.
**Key figures:**
- SCZONE: $18.43bn contracts, 445 projects (1 Jul 2022–15 Dec 2026); ports 14 projects, $1.536bn
**Date:** 16–23 Dec 2026
**Sources:**
- Zawya / Arab Finance, "Egypt: SCZONE secures $18.43bln in investment contracts since July 2022", https://www.zawya.com/en/business/transport-logistics/egypt-sczone-secures-18.43bln-in-investment-contracts-since-july-2022-2976715, 16 Dec 2026 [zawya-sczone]
- Seatrade Maritime (RSS excerpt), "Mawani adds Red Sea express service at Jeddah Islamic Port", https://www.seatrade-maritime.com/ports-logistics/mawani-adds-red-sea-express-service-at-jeddah-islamic-port, 18 Dec 2026 [seatrade-jeddah]
- Hellenic Shipping News / Port Authority of Valencia, "Valenciaport handled 492,241 containers in November", https://www.hellenicshippingnews.com/valenciaport-handled-492241-containers-in-november/, 23 Dec 2026 [valencia-nov]
- [ncfi-1218] (URL in Item 4)
**Quotes:**
- Zawya/Arab Finance: "431 industrial, service, and logistics projects were contracted across industrial zones with investments totaling $16.894 billion, and 14 projects at seaports with $1.536 billion in investment."
**Why it matters for Egypt shippers:** Nothing new to act on. The practical checks are the ones from last week: confirm whether a Damietta booking on MSC's EMUSA is affected from late December, and hold accruals open for Maersk's retroactive Egypt inland revision.
**Status:** PARTIAL. No Egypt-specific port or service news was verified for the window; this reflects blocked sources as well as the holiday.

---

## 12. Lunar New Year (6 Feb 2027) and contract season: pre-LNY demand is now supporting rates, but "some forwarders" see it past its peak; carriers add $1,000/FEU or more for early January; Far East congestion "likely to worsen over the LNY period"; no new Asia–Med blank-sailing programme found
**Summary:**
- **Demand timing (Freightos, 23 Dec):** higher Asia–Europe levels "are now supported by pre-LNY demand". "Some forwarders are already seeing signs that the pre-holiday demand is past its peak", while carriers expect volumes to rise in early January. On the transpacific, frontloading ahead of "possible February tariff increases via the recently released Section 301 report" may explain an early pre-LNY bump; "most observers still expect China and the US to extend the trade truce that expires on January 10th".
- **Congestion:** Freightos expects "sticky congestion in the Far East" to worsen over the LNY period; the Ningbo exchange cites destination-port congestion compressing capacity during "the traditional pre-Chinese New Year stockpiling window".
- **Blank sailings:** Freightos attributes part of the Med's rise to "a higher rate of blanked sailings on this lane". No new Lunar New Year blank-sailing programme for Asia–Med or Asia–Europe was found on a readable page. Drewry's Cancelled Sailings Tracker was not updated (still 7% for weeks 52–3, Item 1). Gemini's week-6 blanks (Issue 005) are unchanged.
- **Contract season:** no new guidance in the window. Freightos' 2027 forecast (Item 10) says the first test of rates comes after Lunar New Year, which matches Xeneta's suggestion in Issue 006 to hold signatures until after the holiday. Scan Global (Loadstar RSS excerpt, 25 Dec) writes that "demand levels have also exceeded even the most optimistic expectations" in 2026 and that supply chains "have been plagued by … surging freight rate levels, port congestion and declining schedule reliability".
**What changed vs Issue 006:** the first report that pre-LNY demand may already have peaked; a February US tariff date now sits beside the 10 January truce expiry. Otherwise the calendar is as stated last week (FAKs to 14 January; mid-January effective booking cut-off).
**Key figures:**
- CNY 6 Feb 2027; January Med FAK validity ends 14 Jan (Issue 006)
- Carrier increases for early January: "$1,000/FEU or more" (Freightos)
- US–China truce expires 10 Jan; possible Section 301 tariffs in February (Freightos)
**Date:** 21–25 Dec 2026
**Sources:**
- [freightos-1223], [fw-fbx-1223] (URLs in Item 3); [ncfi-1218] (Item 4); [fw-freightos-2027] (Item 10); [drewry-cst] (Item 1)
- The Loadstar (RSS excerpt), "Scan Global: The freight market paradox heading into 2027", https://theloadstar.com/scan-global-the-freight-market-paradox-heading-into-2027/, 25 Dec 2026 [loadstar-scan]
**Quotes:**
- Freightos: "the anticipated increase to effective capacity on this lane is for now muted by sticky congestion in the Far East which is likely to worsen over the LNY period."
**Why it matters for Egypt shippers:** Cargo that must arrive before Ramadan should still be booked by mid-January. But if demand has peaked, the 15 January tariff round may be softer than the 1 January one; avoid committing volume at 1 January FAK beyond 14 January. For 2027 contracts, the advice in Issue 006 stands: sign after Lunar New Year if possible.
**Status:** VERIFIED for Freightos and Ningbo statements. No blank-sailing data for the window.

---

## 13. Bunkers: Global 20 Ports VLSFO $794.00 (25 Dec, +$8.50 vs 21 Dec); Fujairah $788.50; Singapore $776.00; Rotterdam $641.50; Brent $87.99 (24 Dec)
**Summary:** Ship & Bunker's Global 20 Ports Average for VLSFO was $794.00/t on 25 December 2026 (21 Dec, Issue 006: $785.50). Fujairah VLSFO was $788.50 (786.00), Singapore $776.00 (775.50), Rotterdam $641.50 (632.00), Piraeus $739.00 (738.00), Gibraltar $690.50 (681.00) and Istanbul $952.00 (903.00 last week). Global 20 MGO was $1,190.00 (1,203.00) and HSFO $622.50 (628.00). Brent on the prices page was $87.99/bbl on 24 December (88.59 on 21 Dec). A Ship & Bunker news story of 24 December gives a different intraday figure ("Brent was down 12 cents to $90.53") and says Brent is set to rise 48% over 2026; the BBC put Brent "at around $87" on 21 December. ENGINE (via HSN, 24 Dec) reports VLSFO "readily available" at Fujairah with HSFO lead times of about eight days, VLSFO and HSFO supply "constrained" in Singapore before the holidays, and advises booking more than a week ahead at Gibraltar. ENGINE's 2026 recap says East of Suez VLSFO has averaged 67–79% above January so far in December. Freightos (Item 10) expects high fuel costs to persist while Hormuz stays closed.
**What changed vs Issue 006:** VLSFO edged up about $8 on the global average after a flat week; Brent was about flat. Fujairah's premium over Singapore is $12.50 (derived).
**Key figures (25 Dec 2026, USD/t; change vs 21 Dec derived from Issue 006):**
- Global 20 Ports: VLSFO $794.00 (+8.50); HSFO $622.50 (−5.50); MGO $1,190.00 (−13.00)
- Fujairah VLSFO $788.50 (+2.50); MGO $1,305.00 (−23.50)
- Singapore $776.00 (+0.50). Rotterdam $641.50 (+9.50). Piraeus $739.00 (+1.00). Gibraltar $690.50 (+9.50). Istanbul $952.00 (+49.00)
- Brent $87.99/bbl on 24 Dec (−0.60 vs 21 Dec)
**Date:** Prices of 25 Dec 2026 (Brent 24 Dec); page fetched 27 Dec
**Sources:**
- Ship & Bunker, Prices page, https://shipandbunker.com/prices (values dated "Dec 25") [sab]
- [sab-crude-1224] (URL in Item 7)
- Hellenic Shipping News / ENGINE, "ENGINE: Global Bunker Fuel Availability Outlook", https://www.hellenicshippingnews.com/engine-global-bunker-fuel-availability-outlook-7/, 24 Dec 2026 [engine-avail]; "Recap 2026: Hormuz war reshaped East of Suez bunker markets", https://www.hellenicshippingnews.com/recap-2026-hormuz-war-reshaped-east-of-suez-bunker-markets/, 23 Dec 2026 [engine-recap]
**Quotes:**
- ENGINE: "VLSFO prices at the three main East of Suez hubs have averaged 67-79% higher so far in December than in January."
**Why it matters for Egypt shippers:** Fuel is roughly flat going into January, so there is no fuel-based case for a further surcharge rise in the mid-January round. MSC's January fuel surcharge ($311/TEU, Issue 006) was set before this week's readings.
**Status:** VERIFIED for the prices page. The Istanbul jump (+$49) is as shown on the page and was not cross-checked. The two Brent figures on Ship & Bunker differ by about $2.50; the prices-page value is used.

---

## Additional verified context (short)
- **Black Sea:** Romania blamed Russia after three vessels were hit in the Black Sea (Ship & Bunker headline); FreightWaves (22 Dec) reports a "wave of Russian attacks on Black Sea cargo ships". Marine Insight says the tanker *Oris Sofi* was abandoned after a drone attack on 18 December. Relevant to Egypt's grain imports; articles not analysed in detail.
- **Iran–Australia:** Iran designated the Australian navy a "terrorist organization" (Reuters via gCaptain, 26 Dec). No shipping consequence stated.
- **US politics:** the new US Congress is seated on 3 January; analysts quoted by the BBC expect Iran to "take bolder steps" around then [bbc-record].
- **Not changed from Issue 006:** Premier FE3 first Suez transit (5 Jan), FE4 (late Jan), FP2 (9 Feb); ONE Damietta–Latakia feeder (early Feb); Hapag-Lloyd Saudi renomination charge (1 Jan); CMA CGM and Hapag-Lloyd India–Med increases (7 and 15 Jan); ONE Emergency Fuel Surcharge (15 Jan); EU Deforestation Regulation (30 Dec, Issue 005).

---

## Key dates next 8 weeks (verified, or carried forward where marked)
- **Late Dec:** MSC EMUSA drops Damietta (Issue 006)
- **30 Dec:** EU Deforestation Regulation applies (Issue 005)
- **31 Dec:** next Drewry WCI would normally be due (not confirmed by Drewry)
- **1 Jan 2027:** MSC FE→Med FAK (East Med $8,100/40') and CMA CGM Asia→Med FAK (East Med $8,700/40'; 1–14 Jan) take effect; Maersk FE→N. Europe PSS $2,000/40'; MSC GFS $311/TEU; Hapag-Lloyd Saudi renomination charge (all Issue 006). Iran PGSA 24-month Hormuz ban on ships calling at Israeli ports, as announced [mi-israel-ban]
- **Jan 2027:** Yang Ming slots on China–Jeddah–Aqaba–Sokhna (Issue 006)
- **3 Jan:** new US Congress seated [bbc-record]
- **5 Jan:** Premier FE3 first southbound Suez transit (Issue 004/005)
- **7 Jan:** CMA CGM Indian subcontinent→Med/N. Africa +$500 (Issue 006)
- **10 Jan:** US–China trade truce expires [freightos-1223]
- **14 Jan:** MSC and CMA CGM January Med FAKs expire at the latest (Issue 006)
- **15 Jan:** Hapag-Lloyd India→Europe/Med +$1,000; ONE Emergency Fuel Surcharge revision (Issue 006). Mid-January Asia–Med tariffs: none published that could be read
- **Mid-Jan:** Freightos' effective CNY booking cut-off; Gemini SE4/AE19 adds Hong Kong (Issue 006)
- **Late Jan:** Premier FE4 returns via Suez (Issue 005)
- **February:** MSC Zephyr adds West Africa calls, backhaul via the Cape [loadstar-zephyr]. Possible US Section 301 tariff increases [freightos-1223]. ONE Damietta–Latakia feeder (Issue 005)
- **6 Feb:** Chinese New Year. **8–14 Feb (week 6):** Gemini CNY blanks (Issue 005). **After CNY:** Gemini 2027 network phase-in; first test of 2027 rate levels [fw-freightos-2027]. **9 Feb:** Premier FP2 first westbound Suez transit (Issue 004)
- **28 Feb:** first anniversary of the Iran war; owners of ships trapped in the Gulf could declare constructive total loss (Seatrade RSS excerpt) [seatrade-rss]
- **End Q1 2027:** Hapag-Lloyd targets 100% Suez routing (Issue 006)
- **Apr–May 2027:** Premier 2027 network with Damietta/Sokhna calls (Issue 006)

---

## Not verified / dropped
- **Hosts refused or blocked this week:**
  - container-news.com: home page and RSS page 1 loaded (200); WordPress JSON, RSS page 2 and all article pages returned HTTP 403 from the site's hosting provider ("blocked requests from your network after unusual activity"). Tried three times with a cookie jar, last on 27 Dec. **This is the main gap in this file.** Headlines seen but not read: "Asia-Europe freight rates surge as global benchmarks extend gains" (22 Dec, likely the 18 Dec SCFI/CCFI report); "Suez Canal revenues surge 105% in November as vessel traffic recovers" (25 Dec); "Gemini's Suez return puts network flexibility to the test" (24 Dec); "MSC expands direct West Africa–Asia connectivity with enhanced Zephyr service"; "Maersk revises peak season surcharges from Indian subcontinent and Middle East to North America"; "Maersk cuts emergency surcharges from Indian subcontinent to Latin America"; "MABUX: Bunker prices face downward pressure in December"; "Explainer: Oman sets a new layer on its maritime strategy".
  - theloadstar.com and seatrade-maritime.com article pages: HTTP 403; RSS excerpts only. splash247.com: WordPress JSON 403; RSS pages carried no relevant container item this week.
  - freightos.com article page and WordPress JSON: browser-verification page; RSS feed and FBX page loaded.
  - Agent proxy refused (not retried): maritime-executive.com, safety4sea.com, marinelink.com, dailynewsegypt.com, sis.gov.eg, en.sse.net.cn, arabnews.com, aljazeera.com, thenationalnews.com, khaleejtimes.com, oilprice.com, reuters.com, bimco.org, windward.ai, sea-intelligence.com, linerlytica.com, alphaliner (axsmarine), maersk.com, msc.com, one-line.com, evergreen-line.com, lines.coscoshipping.com, mykn.kuehne-nagel.com, tradlinx.com, freshplaza.com, insidelogistics.ca, maritimegateway.com and others. HTTP 403 from the site: english.ahram.org.eg, egypttoday.com, suezcanal.gov.eg, ukmto.org, hapag-lloyd.com, cma-cgm.com, porttechnology.org.
- **Drewry WCI for 24 Dec, Cancelled Sailings Tracker after 18 Dec, Red Sea Diversion Tracker after 8 Dec:** not published as of 27 Dec.
- **Xeneta weekly update for 17–18 Dec and 24 Dec:** not published; guessed URLs 404.
- **Baltic Exchange Container Report, week 52:** not on Hellenic Shipping News by 27 Dec.
- **SCFI/CCFI of 18 Dec and 25 Dec:** not read on any fetched page. A search-result summary gave an SCFI of 3,812.91 (+2.62%) for 18 Dec; this is a snippet and is NOT a source. The Shanghai exchange site is not reachable.
- **Mid-January (15 Jan) Asia→Med/East Med/Egypt FAK, GRI or PSS from MSC, CMA CGM, Maersk, Hapag-Lloyd, ONE, Evergreen, COSCO:** none found on a readable page. The 1 January levels in Item 5 were not re-read this week.
- **Carrier response to Iran's 1 January Israel-call rule:** none found.
- **Suez Canal Authority figures after 15 Dec; weekly container transit counts:** none found.
- **Jeddah:** no update on the anchorage count; the reported Houthi drone strike on a Jeddah gas facility (20 Dec) is known only from a one-line reference in Marine Insight and from search results.
- ***Lilac*:** ship type and flag now conflict between sources (Dominica-flagged tanker vs "Chinese-flagged bulk carrier"); attacker unconfirmed; 4 missing per India.
- ***Charlotte Maersk*:** "debris" (Maersk) vs "struck" (Seatrade excerpt, UKMTO "cargo ship" report); cause not established. Ship size not read on a fetched page.
- **Iran's mine claims:** IRGC statements via Press TV and Anadolu; rejected by CENTCOM (as reported by Marine Insight).
- **"Just north of 1%" of the box fleet on the Cape; Sea-Intelligence 48.2%; Alphaliner transpacific capacity; Maersk Rhine surcharge ladder; MSC Zephyr rotation; COSCO vehicle volumes:** Loadstar RSS excerpts only.
- **Containership P&I reinsurance +24%:** Seatrade headline only; the Gard circular's rate table is an image.
- **OCEAN Alliance 2027 ("Day 11") product; Gemini 2027 rotations and Egypt calls:** not found on a readable page.
- **Lunar New Year blank-sailing programmes for Asia–Med:** none found for the window.
- **Egypt port statistics, new Egypt services, the size of the 9 December fuel price rise, Maersk's Egypt inland percentage:** none found.
- **FBX page ticker values ($7,446 etc.):** undated on the page; not to be quoted with a date.
