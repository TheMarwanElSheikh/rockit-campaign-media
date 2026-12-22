# Ocean Freight & Container Shipping: Research Desk Notes
Coverage window: Monday 14 December to Monday 21 December 2026 (items published Tuesday 22 December are flagged "22 Dec"). Compiled Tuesday 22 December 2026 for Issue 006 ("Voyage 006", dated Monday 21 December, released late on 22 December).
Method: stories were found through publisher indexes: WordPress post listings for container-news.com, gcaptain.com and hellenicshippingnews.com; The Loadstar and Splash RSS feeds (paged); and the Drewry, Xeneta and Freightos index pages, plus the Freightos WordPress JSON. Web search was used only to locate pages. Every figure below was read on a page fetched with plain `curl -sL --max-time 30` (no custom user-agent) and extracted with `python3 -I`. WordPress JSON was used where it returns the full article body, and Container News's JSON was read with a cookie jar, as in Issue 005. Raw pages and extracted text are in `/tmp/claude-0/-home-user-rockit-campaign-media/e409c415-98de-5b00-884f-7e656e00fd5a/scratchpad/research_ocean_006/raw/`; scripts are in `…/research_ocean_006/scripts/`. Search snippets were not used as sources. Figures marked "derived" are this desk's own arithmetic. Baseline: Issue 005 desk notes (`newsletter/issues/2026-12-14/research/research_ocean.md`). An Issue 005 item is repeated only where something changed, and the change is stated. **This week The Loadstar's article pages returned a Cloudflare challenge (HTTP 403). Loadstar material below comes only from RSS excerpts and is marked as such.**

Background, as stated on the fetched pages: the Iran war continues. Reuters (via gCaptain) dates it from US-Israeli strikes on Iran on 28 February, and Hormuz traffic is "approximately 80% below pre-conflict levels" (UKMTO). This was the worst week for Gulf shipping attacks since the war began (Item 8). In the Red Sea and Gulf of Aden, a tanker was sunk off Djibouti on 16 December, and the Houthis renewed threats against Saudi Red Sea ports (Item 7). This is the first serious incident near Bab el-Mandeb since Suez container traffic began returning. On Asia–Europe, carriers keep moving loops back to Suez (Items 5–6).

**Headline for Egypt this week:** Asia–Med spot rates jumped again once the mid-December surcharges took effect. Drewry's Shanghai–Genoa rose 15% to **$6,670/FEU** (WCI composite +6% to $4,609), and the Baltic Exchange's FBX13 Far East–Med weekly report puts it at **$7,406/FEU**. Carriers have already filed January Med tariffs above that level. MSC's Far East→East Med FAK goes to **$8,100/40'** from 1 January (+$600). CMA CGM's goes to **$8,700/40'** for 1–14 January (+$1,000, derived), with North Africa at $10,600. Drewry expects further increases. The Suez Canal Authority reported **726 transits and $373m revenue in 1–15 December** (+36.7% and +100.5% y/y). The Premier Alliance's 2027 network (April–May) brings Damietta and Sokhna calls back onto Asia–Europe/Med mainline loops. The risk side worsened: the Djibouti sinking, Houthi threats to Jeddah, and record Gulf attacks. Xeneta did not publish a weekly update dated 18 December, so this week has no new Xeneta FE–Med figure (Item 2).

---

## 1. Drewry WCI +6% to $4,609/FEU; Shanghai–Genoa +15% to $6,670, Shanghai–Rotterdam +15% to $4,869; Drewry expects further rises as January FAKs and PSSs are filed
**Summary:** Drewry's World Container Index composite "rose 6% to $4,609 per 40ft container" in its assessment for Thursday 17 December 2026. This is its third consecutive weekly rise, and the page headline calls it the highest level since July 2026. On Asia–Europe/Med, Shanghai–Rotterdam and Shanghai–Genoa "increased 15% to $4,869 and $6,670 per 40ft container, respectively, following the implementation of carrier surcharges". Container Capacity Insight shows only one Asia–Europe blank sailing announced for next week, down from three this week, which Drewry reads as "an increase in effective capacity". Demand is "strengthening due to cargo frontloading ahead of the Chinese New Year (CNY) and the Asia–Europe contract season". Drewry says that "since carriers have announced higher FAK rates and PSS for January", it "expects rates to increase further in the coming weeks". On the transpacific, Shanghai–Los Angeles fell 3% to $6,316 and Shanghai–New York rose 4% to $7,660; Drewry expects broadly stable rates there. It also flags "increasing congestion across key Asian and European ports". The Cancelled Sailings Tracker (18 Dec) expects 7% of planned East–West sailings to be cancelled between week 52 (21–27 Dec) and week 3 (18–24 Jan). The transatlantic westbound is hit hardest, then the transpacific eastbound, then Asia–N. Europe/Med. Gemini and Premier record "particularly low cancellation rates".
**What changed vs Issue 005:** the composite rose faster (+1% last week, +6% this week). Genoa's weekly gain accelerated from +4% to +15%, and Rotterdam's from +6% to +15%. Drewry's main risk is no longer an "accelerated return to the Suez Canal route" but frontloading plus January price notices. Blank sailings fell. Last week Drewry announced two Asia–Europe blanks for the coming week; this week three operated and one is announced for next week.
**Key figures:**
- WCI composite: $4,609/FEU (+6% stated; +$251 on $4,358, i.e. +5.8%, derived)
- Shanghai→Genoa: $6,670 (+15% stated; +$877 on $5,793, derived). Shanghai→Rotterdam: $4,869 (+15% stated; +$625 on $4,244, derived)
- Genoa premium over Rotterdam: $1,801/FEU (derived; last week $1,549)
- Shanghai→Genoa, five-week path: $4,436 → $4,802 → $5,577 → $5,793 → $6,670 (+50.4% over four weeks, derived from Issue 003–005 figures)
- Shanghai→Los Angeles $6,316 (−3%); Shanghai→New York $7,660 (+4%)
- Blank sailings announced for next week: Asia–Europe 1 (this week 3); transpacific 6 (2 USEC, 4 USWC; unchanged)
- CST: 7% of planned East–West sailings cancelled, weeks 52–3 (sailing counts not shown on the page this week)
**Date:** Assessment of Thursday 17 Dec 2026; Cancelled Sailings Tracker 18 Dec 2026
**Sources:**
- Drewry Supply Chain Advisors, "World Container Index - 17 Dec", https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry, 17 Dec 2026 [drewry-wci] (also republished in full by Hellenic Shipping News, 19 Dec, https://www.hellenicshippingnews.com/drewry-world-container-index-up-6-last-week-2/)
- Drewry, "Cancelled Sailings Tracker - 18 Dec", https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/cancelled-sailings-tracker, 18 Dec 2026 [drewry-cst]
- Corroboration (RSS excerpt only): The Loadstar, "Ocean carriers pile on rate hikes and surcharges as bookings accelerate", https://theloadstar.com/ocean-carriers-pile-on-rate-hikes-and-surcharges-as-bookings-accelerate/, 18 Dec 2026 [loadstar-1218] (repeats the 15% gains and the $4,869/$6,670 levels)
**Quotes:**
- "On the Asia-Europe/Med trade route, spot rates from Shanghai to Rotterdam and Shanghai to Genoa increased 15% to $4,869 and $6,670 per 40ft container, respectively, following the implementation of carrier surcharges."
- "Since carriers have announced higher FAK rates and PSS for January, Drewry expects rates to increase further in the coming weeks."
- CST: "For shippers, selective capacity adjustments, firmer rates and approaching Lunar New Year preparations make early booking and close monitoring of carrier announcements important."
**Why it matters for Egypt shippers:** Shanghai–Genoa is the closest WCI proxy for Asia–East Med/Egypt imports. It has risen 50% in four weeks, and its jump this week matches the MSC/Maersk mid-December increases flagged in Issue 005. The January tariffs (Item 4) are $1,400–2,000 above this week's Genoa reading (derived), so Drewry's call for further rises is backed by filed prices. Asia–Egypt cargo booked for early January should be budgeted at or above January FAK levels.
**Status:** VERIFIED (Drewry primary; Hellenic Shipping News republication matches). The Chinese WeChat title on the page ("本周涨 6%") matches the English text this week.

---

## 2. Xeneta: no weekly market update published for 18 December; latest Xeneta FE–Med level is still $6,246 (10 Dec, Issue 005). New Xeneta data this week: China Main–Med spot "up 60% since 1 October"; FE–Europe on-time 4% in November; Red Sea scheduled capacity 74% of pre-crisis
**Summary:** Xeneta's news index, fetched 22 December, lists no "Weekly ocean freight market update" after 11 December (its latest items are a DAT partnership, 16 Dec, and the 11 Dec update). Guessed URLs for 16–22 December all returned HTTP 404. **No FE–Med or FE–N. Europe market-average figure dated this week is available.** Xeneta did publish three relevant analyses in the window:
- **2027 Outlook blog (14 Dec):** "China Main to the Mediterranean spot is up 60% since 1 October", against +14% for China Main–North Europe, "while long-term rates have barely moved". "Far East to the Mediterranean is still rising, because carriers are squeezing it while they can, and a full Red Sea return should end that." Xeneta forecasts global average spot rates "30% lower and long-term rates 5% lower than in Q3 2026", with fleet growth of 6.8% against demand growth of 2.5–4%. It says some buyers "may want to hold their signature until after Lunar New Year".
- **Schedule Reliability Scorecard, November (published 15 Dec):** global on-time arrivals fell for a sixth month to 22%, the lowest since June 2022. Far East–Europe was 4% on time, with a 7.5-day average delay. On that lane Gemini "has plummeted from 53% in July to just 2% in November", behind Premier's 5%. Premier, however, blanked 16% and omitted 13% of its scheduled FE–Europe calls, against 5% and 5% for Gemini. Suez transits are filed 8.8 days shorter than the Cape, "but the lane's 7.5 days of average delay currently absorbs most of the gain".
- **Red Sea Return (via Hellenic Shipping News, 14 Dec):** "Scheduled weekly capacity in the Red Sea is now back to 74% of its August 2023 pre-crisis levels. Gemini Cooperation is fully scheduled through the canal, and about a million TEU of ship capacity has been freed".
- **Peter Sand to Bloomberg (via gCaptain, 13 Dec):** Suez container traffic is at about 74% of pre-crisis levels, and he expects a full return to look like 130–140% of pre-crisis capacity: "In rough terms were are at the halfway point". The Loadstar RSS excerpt (18 Dec) quotes Sand as saying China's containerised exports rose 12.4% year on year (the rest of the sentence is cut off).
**What changed vs Issue 005:** no new weekly levels. Xeneta's FE–Europe November on-time figure (4%) replaces its December-to-date 6.4% quoted last week (different metric and period). "Up 60% since 1 October" is new; Freightos gives a similar figure (Item 3).
**Key figures:**
- Latest Xeneta FE→Med market average: $6,246/FEU on 10 Dec (Issue 005, unchanged; no newer release)
- China Main→Med spot: +60% since 1 Oct; China Main→N. Europe +14% (Xeneta, 14 Dec)
- 2027 forecast: spot −30%, long-term −5% vs Q3 2026; fleet +6.8%, demand +2.5–4% (+3.25% central, per the 18 Dec contracts blog)
- Global on-time Nov: 22%; FE→Europe 4%, delay 7.5 days; Gemini FE→Europe 2%, Premier 5%
- Red Sea scheduled capacity: 74% of Aug 2023 (data to 1 Dec)
**Date:** 13–18 Dec 2026
**Sources:**
- Xeneta news index, https://www.xeneta.com/news (fetched 22 Dec) [xeneta-news]
- Xeneta blog, "2026 broke the budget. 2027 gives buyers a window to rebuild it.", https://www.xeneta.com/blog/2026-broke-the-budget-2027-gives-buyers-a-window-to-rebuild-it, 14 Dec 2026 [xeneta-outlook]
- Xeneta blog, "Xeneta Schedule Reliability Scorecard - November 2026", https://www.xeneta.com/blog/xeneta-schedule-reliability-scorecard-november-2026, 15 Dec 2026 [xeneta-srs-nov]
- Hellenic Shipping News / Xeneta, "Scheduled Red Sea capacity is at nearly three quarters of pre-crisis levels, but don't bank on the relief yet", https://www.hellenicshippingnews.com/scheduled-red-sea-capacity-is-at-nearly-three-quarters-of-pre-crisis-levels-but-dont-bank-on-the-relief-yet/, 14 Dec 2026 [xeneta-redsea]
- gCaptain/Bloomberg, "Global Trade Chases AI Demand With Suez Transits Nearing Normal", https://gcaptain.com/global-trade-chases-ai-demand-with-suez-transits-nearing-normal/, 13 Dec 2026 [gc-suez-normal]
- The Loadstar (RSS excerpt), "Fears a pre-CNY shipping rush could increase port congestion", https://theloadstar.com/fears-a-pre-cny-shipping-rush-could-increase-port-congestion/, 18 Dec 2026 [loadstar-cny]
**Quotes:**
- Xeneta: "Far East to the Mediterranean is still rising, because carriers are squeezing it while they can, and a full Red Sea return should end that."
- Xeneta: "Shippers should plan on sailed transit times, not the advertised saving."
**Why it matters for Egypt shippers:** Xeneta's data point the same way as the indices: the Med is the lane carriers are pushing hardest, and Xeneta's own forecast expects the full Suez return to reverse it. Advertised Suez transit savings are being lost to delays. Egyptian importers should plan arrival dates on actual sailed times and keep free-time buffers.
**Status:** PARTIAL. No Xeneta weekly levels this week (checked 22 Dec). Do not present $6,246 as a current reading; label it "10 Dec". Sand's 74% (traffic, Bloomberg) and the blog's 74% (scheduled capacity) are different measures that happen to match.

---

## 3. Freightos FBX (15 Dec): Asia–Med +6% to "more than $7,000/FEU", +60% and +$2,700 since mid-November; Baltic Exchange's week-51 report puts FBX13 at $7,406 (+$332)
**Summary:** Freightos' update dated 15 December 2026 (Judah Levine) gives weekly changes of +6% for Asia–Mediterranean (FBX13), +9% for Asia–N. Europe (FBX11), −3% for Asia–USWC and −2% for Asia–USEC. "Rates to the Mediterranean up 6% to more than $7,000/FEU", and "Mediterranean rates surging more than $2,700/FEU and 60% in that stretch" (since mid-November). Asia–N. Europe rose 9% to $4,450. Freightos says the increases "may have been supported more by congestion and capacity reductions than demand increases so far, though recent reports point to signs of pre-LNY demand starting to materialize which could support further increases announced for this week". The page banner reads: "Your real Chinese New Year deadline is mid-January, not February 6." No Freightos update dated 22 December was on the WordPress feed when it was checked (22 Dec). The **Baltic Exchange Container Report – Week 51** (via Hellenic Shipping News, 21 Dec) gives end-of-week FBX readings. FBX13 Far East–Med rose $332 to **$7,406/FEU**. FBX11 Asia–N. Europe fell $61 to $4,492. FBX01 Asia–USWC rose $624 to $7,225, FBX03 Asia–USEC rose $764 to $9,105, and the FBX weighted average rose 196 points to 3,706.
**What changed vs Issue 005:** the weekly FBX13 level is now stated: ">$7,000" by Freightos and $7,406 by the Baltic Exchange. Last week's $6,663/$6,824 discrepancy is superseded. The pace slowed from +20% to +6%. On the Baltic Exchange report, the transpacific rebounded late in the week.
**Key figures:**
- FBX13 Asia→Med: >$7,000/FEU (Freightos, 15 Dec, +6%); $7,406 (Baltic Exchange, end of week 51, +$332; prior $7,074, derived)
- FBX11 Asia→N. Europe: $4,450 (+9%, Freightos 15 Dec); $4,492 (−$61, Baltic week 51)
- FBX13 premium over WCI Shanghai–Genoa: ~$736/FEU (derived; different methodologies)
- FBX global weighted average: 3,706 (+196; prior 3,510, derived)
**Date:** Freightos update 15 Dec 2026 (republished by Container News 16 Dec); Baltic Exchange week-51 report, published 21 Dec 2026
**Sources:**
- Freightos, "Transpac and Asia-Europe ocean rates continue to diverge – December 15, 2026 Update", https://www.freightos.com/freight-resources/transpac-and-asia-europe-ocean-rates-continue-to-diverge-december-15-2026-update/, 15 Dec 2026 [freightos-1215]
- Container News, "Freightos Weekly Update: Transpac and Asia-Europe ocean rates continue to diverge", https://container-news.com/freightos-weekly-update-transpac-and-asia-europe-ocean-rates-continue-to-diverge/, 16 Dec 2026 [cn-freightos-1216]
- Hellenic Shipping News / Baltic Exchange, "Container Report – Week 51", https://www.hellenicshippingnews.com/container-report-week-51-2/, 21 Dec 2026 [baltic-wk51]
**Quotes:**
- Freightos: "Meanwhile, Asia – Europe container rates continued to climb last week with prices to N. Europe up 9% to $4,450/FEU and rates to the Mediterranean up 6% to more than $7,000/FEU."
- Baltic Exchange: "the Far East to Mediterranean trade (FBX13) continued its upward trend, with rates increasing by USD332 to USD7,406 per FEU."
**Why it matters for Egypt shippers:** Spot Asia–Med is now around $7,000–7,400 on FBX, close to MSC's January East Med FAK of $8,100. Freightos again says demand is not the main driver, which supports Item 12's advice not to fix 2027 annual rates at December peaks. The Freightos banner's mid-January cut-off matches the CNY timing in Item 12.
**Status:** VERIFIED. The Baltic report does not give an exact reading date ("end of this week", published 21 Dec); treat it as about 18 Dec.

---

## 4. January 2027 carrier pricing to the Med: MSC FE→East Med FAK $8,100/40' (+$600); CMA CGM Asia→East Med $8,700/40' for 1–14 Jan (+$1,000); North Africa up to $10,500–10,600; Maersk FE→N. Europe PSS $2,000/40' from 1 Jan; India–Med rates rise in January
**Summary:**
- **MSC (Container News, 18 Dec):** new FAK rates from the Far East from 1 January 2027, "valid until further notice, but no later than 14 January 2027". Eastern Med: $5,900/20' and $8,100/40' (+$600 per 40' on the 15 December tariff). West Med and Adriatic: $6,000/$8,500 (+$1,000). Black Sea: $5,950/$8,200 (+$500). Algeria, Libya and Tunisia: $8,000/$10,500. Casablanca: $7,500/$9,300. North Europe: $4,900/$7,000 (+$1,400, +25%). The rates include the January Global Fuel Surcharge of $311/TEU (December $304) and the ECA surcharge ($15/TEU Med). They exclude the CLS ($20/TEU) and the CRS, which falls to $129/TEU for the Med (from $133) and $88 for North Europe (from $90). "Piracy Risk and Suez Canal surcharges remain subject to the conditions outlined in MSC's separate advisory issued on 4 November 2026."
- **CMA CGM Asia→Med/Black Sea/North Africa (Container News, 17 Dec):** FAK for 1–14 January 2027 from all main Asian ports. West Med and Adriatic $6,900/$8,600; **East Med $7,000/20', $8,700/40'**; Black Sea $7,100/$8,800; North Africa $7,700/$10,600 (+$700/+$1,000 on 15–31 Dec).
- **CMA CGM 15–31 December tariff (Container News, 14 Dec; new this week):** West Med and Adriatic $6,100/$7,600; East Med $6,200/$7,700; Black Sea $6,300/$7,800; North Africa $7,000/$9,600. These rates include basic freight, bunker, ETS and LSS. THCs, "safety and security-related surcharges" and contingency charges are extra. The January East Med 40' rate is therefore +$1,000 (+13.0%, derived).
- **CMA CGM Asia→N. Europe (16 Dec):** FAK $4,050/20', $7,000/40' from 1 January, plus a PSS of $1,000/TEU from 1 January on agreements longer than 30 days.
- **Maersk Far East→North Europe PSS (15 Dec):** from 1 January, $1,000/20' and $2,000/40'–45' (from $750/$1,500, +33.3%). **Maersk FE→Oman PSS** (18 Dec): $1,000/$2,000 from 1 January (Korea from 3 January). **No Maersk January FE→Med PSS notice was found** (see Not verified). The 14 December Med PSS ($1,000/$2,000, Issue 005) is the latest known level.
- **Indian subcontinent→Med (relevant to India–Egypt and South Asia transshipment):** CMA CGM +$500 per container from 7 January: NW India→Med $5,200, SE India/Sri Lanka/Pakistan→Med $5,800, North Africa $6,200/$6,800 (21 Dec). Hapag-Lloyd +$1,000 per container on base rates from India, Colombo and Chittagong to North Europe/Med/Black Sea for sailings from 15 January (16 Dec). The Loadstar (RSS excerpt, 18 Dec) says ex-India rates are "heading into further upward swings".
- **ONE Emergency Fuel Surcharge** from 15 January: $120/TEU dry headhaul and $60 backhaul on long-haul trades; $60 on short-sea (16 Dec).
**What changed vs Issue 005:** last week no January Asia–Med tariff could be read. Two are now verified (MSC and CMA CGM). Both are valid only to 14 January, so another revision is due mid-January, just before the CNY cut-off.
**Key figures:**
- MSC FE→East Med: $5,900/$8,100 (1–14 Jan); FE→Algeria/Libya/Tunisia $10,500/40'
- CMA CGM Asia→East Med: $7,000/$8,700 (1–14 Jan); North Africa $10,600/40'
- January East Med FAK vs WCI Shanghai–Genoa ($6,670): MSC +$1,430, CMA CGM +$2,030 (derived)
- MSC GFS $311/TEU (Jan); CRS Med $129/TEU
- Maersk FE→N. Europe PSS $2,000/40' from 1 Jan
**Date:** Notices reported 14–21 Dec 2026
**Sources:**
- Container News, "MSC raises Far East freight rates to Europe, North Africa and Black Sea for January", https://container-news.com/msc-raises-far-east-freight-rates-to-europe-north-africa-and-black-sea-for-january/, 18 Dec 2026 [cn-msc-jan]
- Container News, "CMA CGM raises Asia–Mediterranean freight rates for January", https://container-news.com/cma-cgm-raises-asia-mediterranean-freight-rates-for-january/, 17 Dec 2026 [cn-cma-med-jan]
- Container News, "CMA CGM raises Asia–Mediterranean freight rates and updates West Africa surcharges", https://container-news.com/cma-cgm-raises-asia-mediterranean-freight-rates-and-updates-west-africa-surcharges/, 14 Dec 2026 [cn-cma-med-dec]
- Container News, "CMA CGM announces new Asia–North Europe freight rates and surcharges for January", https://container-news.com/cma-cgm-announces-new-asia-north-europe-freight-rates-and-surcharges-for-january/, 16 Dec 2026 [cn-cma-ne-jan]
- Container News, "Maersk raises Far East Asia–North Europe peak season surcharge", https://container-news.com/maersk-raises-far-east-asia-north-europe-peak-season-surcharge/, 15 Dec 2026 [cn-maersk-ne-pss]
- Container News, "Maersk revises peak season surcharge from Far East Asia to Oman", https://container-news.com/maersk-revises-peak-season-surcharge-from-far-east-asia-to-oman/, 18 Dec 2026 [cn-maersk-oman]
- Container News, "CMA CGM revises Indian subcontinent freight rates to Europe, North Africa and Latin America", https://container-news.com/cma-cgm-revises-indian-subcontinent-freight-rates-to-europe-north-africa-and-latin-america/, 21 Dec 2026 [cn-cma-isc-jan]
- Container News, "Hapag-Lloyd raises freight rates from Indian subcontinent to Europe", https://container-news.com/hapag-lloyd-raises-freight-rates-from-indian-subcontinent-to-europe/, 16 Dec 2026 [cn-hl-isc]
- Container News, "ONE revises Emergency Fuel Surcharge across global trades", https://container-news.com/one-revises-emergency-fuel-surcharge-across-global-trades/, 16 Dec 2026 [cn-one-efs]
- The Loadstar (RSS excerpt), "Ocean freight rates ex-India set to rise as export volumes grow", https://theloadstar.com/ocean-freight-rates-ex-india-set-to-rise-as-export-volumes-grow/, 18 Dec 2026 [loadstar-india]
**Quotes:**
- Container News (MSC): "The revised rates will remain valid until further notice, but no later than 14 January 2027."
- Container News (CMA CGM): "Compared with the rates applicable from 15 to 31 December 2026, North Africa freight rates will increase by US$700 per 20-foot container and US$1,000 per 40-foot container."
**Why it matters for Egypt shippers:** For Far East→Egypt (East Med) boxes loading 1–14 January, the published FAK is $8,100 (MSC) to $8,700 (CMA CGM) per 40', before Suez Canal and piracy surcharges, which MSC still applies under its 4 November advisory. That is $1,400–2,000 above the WCI Genoa spot (derived). Confirm whether a spot quote is below FAK, and get written validity dates that span the 14 January expiry. India–Egypt cargo rises $500–1,000 from 7 and 15 January.
**Status:** VERIFIED as reported by Container News (msc.com, maersk.com and cma-cgm.com not reachable; maersk.com timed out again). Caution on Hapag-Lloyd's India table: Container News lists several 20' rates above the matching 40' rates (e.g. Nhava Sheva→N. Europe $3,557/20' vs $2,914/40'). This may be a transcription issue; quote only the "+$1,000 per container" headline. No January Asia–Med notices were found for Maersk, Hapag-Lloyd, ONE, Evergreen or COSCO.

---

## 5. Suez traffic: SCA reports 726 transits and $373m in 1–15 December (+36.7% and +100.5% y/y) and forecasts $6.4bn for 2026; Windward says container ships now use Suez as often as the Cape (50%)
**Summary:**
- **SCA, first half of December (Container News, 17 Dec, citing Ahram and the Egyptian Gazette):** SCA Chairman Osama Rabie told the Arab Federation of Chambers of Navigation (15 Dec) that 726 vessels transited in 1–15 December, against 531 a year earlier (+36.7%). Revenue was $373m against $186m (+100.5%), and net tonnage 45.6m against 23.2m (+96.6%). The figures cover all vessel types, with no container breakdown.
- **SCA 2026 forecast (Container News, 21 Dec, citing MENA):** Rabie told a parliamentary defence committee delegation in Ismailia (17 Dec) that the SCA expects 2026 revenue of $6.4bn.
- **Windward (via Hellenic Shipping News, 21 Dec):** the Suez share of container ships' combined Suez and Cape crossings rose from 29% in September to 37% in October and 47% in November, then reached 50% in the two weeks to 6 December. For other merchant traffic it stayed at about 25%. Two European lines drove the change: one routed 57% of its crossings via Suez in November (20% in September). "Most major East Asian lines, along with an Israel-affiliated line, kept nearly all their ships on the Cape route." Windward models a Suez passage as saving about 11 days compared with the Cape to Gibraltar. It notes that its data predate the Houthi threats to Jeddah, and calls the momentum "fragile".
- **Carriers (S&P Global/Platts via HSN, 22 Dec):** Hapag-Lloyd's CEO "expects to push its return to the Suez to 100% by the end of Q1 2027". Maersk's CEO said in November that Maersk has resumed "more than two-thirds of its pre-attacks Suez transits". **BIMCO** (Container News, 18 Dec) expects the return to be completed in Q1 2027 and says "approximately 60% of Asia–Atlantic capacity is already using the canal".
- **Drewry's Red Sea Diversion Tracker** was not updated this week (still 8 Dec: 68 transits in the week to 6 Dec).
**What changed vs Issue 005:** SCA primary figures are back, via Container News: December half-month counts replace Drewry's weekly count. Windward's 50% share and the carrier Q1 2027 targets are new.
**Key figures:**
- SCA 1–15 Dec: 726 transits (+36.7%); $373m (+100.5%); 45.6m net tons (+96.6%)
- Revenue per transit ~$514k vs ~$350k a year earlier (derived; all vessel types)
- 2026 SCA revenue forecast: $6.4bn
- Container Suez share of Suez+Cape crossings: 29% (Sep) → 50% (2 weeks to 6 Dec) (Windward)
- Hapag-Lloyd: 100% Suez by end Q1 2027; BIMCO: ~60% of Asia–Atlantic capacity already via Suez
**Date:** 15–22 Dec 2026
**Sources:**
- Container News, "Suez Canal revenues double as vessel traffic surges in first half of December", https://container-news.com/suez-canal-revenues-double-as-vessel-traffic-surges-in-first-half-of-december/, 17 Dec 2026 [cn-sca-dec]
- Container News, "Suez Canal expects US$6.4 billion in 2026 revenues as shipping traffic recovers", https://container-news.com/suez-canal-expects-us6-4-billion-in-2026-revenues-as-shipping-traffic-recovers/, 21 Dec 2026 [cn-sca-64bn]
- Hellenic Shipping News / Windward, "Container Ships Return to the Suez, Now Using it as Often as the Cape", https://www.hellenicshippingnews.com/container-ships-return-to-the-suez-now-using-it-as-often-as-the-cape/, 21 Dec 2026 [windward-suez]
- Hellenic Shipping News / Platts, "Overcapacity looms for global container shipping in 2027", https://www.hellenicshippingnews.com/overcapacity-looms-for-global-container-shipping-in-2027/, 22 Dec 2026 [platts-overcap] (22 Dec)
- Container News, "BIMCO warns of significant container shipping oversupply in 2027 and 2028", https://container-news.com/bimco-warns-of-significant-container-shipping-oversupply-in-2027-and-2028/, 18 Dec 2026 [cn-bimco]
**Quotes:**
- Container News: "During the same period, 726 vessels transited the canal, up from 531 a year earlier, representing an increase of 36.7%."
- Windward: "Suez Routing has Jumped from 29% to 50% Since September"
- Windward: "the return to the Suez has held steady, but this momentum is fragile given the influence surges of attacks can have on the decision of whether or not to transit."
**Why it matters for Egypt shippers:** Canal revenue has doubled, and container lines now route half their Asia–Europe crossings via Suez, so more mainline ships pass Port Said and East Port Said each week. The holdouts are East Asian and Israel-linked lines. Ask those carriers specifically whether a sailing goes via Suez or the Cape. Item 7's security events are the main risk to this trend.
**Status:** VERIFIED as reported (SCA figures via Container News citing Ahram, the Egyptian Gazette and MENA; suezcanal.gov.eg returned HTTP 403 again). Windward is a commercial data provider writing about its own platform; its shares are its AIS/remote-sensing counts and do not name the carriers.

---

## 6. 2027 East–West networks: Premier Alliance (HMM, Yang Ming, ONE) files Suez-routed loops for April–May 2027 with Damietta and Sokhna calls; Gemini redesign after Lunar New Year; Gemini adds Hong Kong to a Damietta/Port Said loop from mid-January
**Summary:**
- **Premier 2027 (Container News, 15 Dec):** HMM and Yang Ming published 2027 East–West networks "based on planned routing via the Suez Canal for applicable services", phased in over April–May 2027. Egypt calls in the published rotations:
  - **FE3**: Qingdao – Ningbo – South China – Singapore – **Damietta** – Felixstowe – Antwerp – Hamburg – Algeciras – Singapore – Qingdao
  - **MD1**: … Singapore – **Sokhna – Damietta** – Istanbul – Izmit – Mersin – **Damietta** – Singapore …
  - **FIM** (HMM only): … Karachi – **Sokhna – Damietta** – Piraeus – Genoa – Barcelona – Valencia – Algeciras – Piraeus – Karachi …
  - **ISE** (Yang Ming): Mundra – Nhava Sheva – Karachi – Colombo – **Damietta** – Valencia – Southampton – Rotterdam – Hamburg – Antwerp – Mundra
  - **EC3** (Asia–USEC): … Colombo – **Damietta** – New York – Savannah …
  Both carriers keep the option to re-route "should regional conditions require operational changes". The Loadstar (RSS excerpt, 15 Dec) quotes ONE CEO Till Ole Barrelet: "Our 2027 network is designed to optimise coverage and connections across these routes, with reliability and flexibility as our priorities."
- **Gemini 2027 (Maersk press release via HSN, 16 Dec; Container News, 15 Dec):** Gemini will introduce an updated Asia–Europe and India/Middle East–Europe network "gradually after the Lunar New Year 2027", with "leaner rotations and more buffer", a direct Hong Kong mainline call on eastbound sailings and "new right-sized shuttle services". The reliability ambition stays "above 90 percent (Sea-Intelligence methodology)". Rotations are not yet published. The Loadstar (RSS excerpt) says the partners will be "further trimming European port calls".
- **Gemini Hong Kong calls (Container News, 14 Dec):** from mid-January 2027, Hong Kong replaces Singapore on NE3/AE3 and on the Med loop **SE4/AE19**: Qingdao – Busan – Ningbo – Nansha – Tanjung Pelepas – Jeddah – **Damietta** – Tangier – **Port Said** – Jeddah – Hong Kong – Tianjin – Qingdao.
**What changed vs Issue 005:** last week covered the end of the Premier/Gemini Suez switch (FE4 late January). This week brings the published 2027 structures, with named Egypt calls for Premier and a Gemini redesign due after CNY.
**Key figures:**
- Premier 2027 loops calling Egypt (as published): FE3, MD1, FIM (HMM), ISE (YM), EC3; start April–May 2027
- HMM 28 service listings, Yang Ming 27; Asia–Med 6 (HMM) / 5 (YM)
- Gemini: new network phased in after CNY (6 Feb 2027); SE4/AE19 Hong Kong call from mid-Jan
**Date:** 14–16 Dec 2026
**Sources:**
- Container News, "HMM and Yang Ming unveil 2027 East-West networks with planned Suez Canal return", https://container-news.com/hmm-and-yang-ming-unveil-2027-east-west-networks-with-planned-suez-canal-return/, 15 Dec 2026 [cn-premier-2027]
- The Loadstar (RSS excerpt), "Premier Alliance unveils 2027 network, while Gemini teases changes", https://theloadstar.com/premier-alliance-unveils-2027-network-while-gemini-teases-changes/, 15 Dec 2026 [loadstar-premier]
- Hellenic Shipping News / Maersk, "Maersk and Hapag-Lloyd build further resilience into customers' supply chains with updated Gemini network", https://www.hellenicshippingnews.com/maersk-and-hapag-lloyd-build-further-resilience-into-customers-supply-chains-with-updated-gemini-network/, 16 Dec 2026 [maersk-gemini-2027]
- Container News, "Maersk and Hapag-Lloyd redesign Gemini network for 2027", https://container-news.com/maersk-and-hapag-lloyd-redesign-gemini-network-for-2027/, 15 Dec 2026 [cn-gemini-2027]; gCaptain, https://gcaptain.com/maersk-and-hapag-lloyd-revamp-gemini-network-as-disruptions-test-reliability/, 16 Dec 2026
- The Loadstar (RSS excerpt), "Gemini 2027 strategy cuts port calls to hit reliability target", https://theloadstar.com/gemini-2027-strategy-cuts-port-calls-to-hit-reliability-target/, 16 Dec 2026 [loadstar-gemini]
- Container News, "Gemini Cooperation adds Hong Kong calls to three Asia–Europe services", https://container-news.com/gemini-cooperation-adds-hong-kong-calls-to-three-asia-europe-services/, 14 Dec 2026 [cn-gemini-hk]
**Quotes:**
- Container News: "the announced rotations do not constitute an unconditional commitment to resume Suez Canal transits regardless of regional security conditions."
- Maersk/Hapag-Lloyd: "To ensure a smooth transition, the new network will be phased in gradually after the Lunar New Year 2027, as the changes affect many existing services, especially on Asia-Europe."
**Why it matters for Egypt shippers:** From April–May 2027, Premier would give Damietta direct mainline calls from China (FE3, MD1), India (ISE, FIM) and onward to the US East Coast (EC3), and Sokhna calls on MD1 and FIM. That widens direct options for both Egyptian importers and exporters. Gemini's Egypt calls after CNY are not yet known. Ask Maersk/Hapag-Lloyd by February whether Port Said and Damietta stay on the redesigned loops.
**Status:** VERIFIED as reported (carrier announcements via Container News; Maersk text via HSN). Rotations are as published by the carriers and may change.

---

## 7. Red Sea / Gulf of Aden: tanker *Lilac* sunk 33nm off Djibouti (16 Dec), crew missing, attacker not confirmed; Houthis order ships out of Saudi Red Sea ports again; ships waiting off Jeddah down ~40%; bulk carrier boarded off Yemen
**Summary:**
- ***Lilac* (gCaptain, 16–17 Dec):** UKMTO Warning 250-26 reported a tanker struck by an unidentified projectile "approximately 33 nautical miles northeast of Djibouti" at 1337 UTC on 16 December, "resulting in 'multiple casualties and the tanker being sunk'". Vanguard identified it as the Dominica-flagged oil/chemical tanker *Lilac*. Accounts differ. A yacht rescued 19 of 23 crew, with 4 missing (AFP/Vanguard). Djibouti's presidency gave 19 rescued and 7 missing of 26 aboard (23 crew plus 3 security). Djibouti's port authority described the ship as burning and drifting, not sunk. India said 12 Indians were aboard and two are feared missing. Splash (RSS) calls it "Saudi-linked". **Attribution:** "maritime security sources said … Houthi movement may have carried out the attack" (Reuters). The Basha Report's Mohammed Albasha says it "bears many of the hallmarks of a Houthi attack" but is unclaimed. JMIC's 10 December assessment had reported no corroborated Red Sea attack since 24 August.
- **Houthi threats to Saudi ports:** after Saudi-led forces struck Yemen's Ras Isa port and three vessels the coalition accused of smuggling, Houthi spokesman Yahya Saree (19 Dec, Reuters via gCaptain) said: "We also urge all shipping companies to immediately evacuate their ships from these ports." Windward (via HSN, 18 Dec) says the Houthis named Jeddah a target on 9, 11, 12 and 14 December. None of the claimed strikes is confirmed. The anchorage held 19 ships on 15 December, the lowest of 36 radar passes since May (normal range 25–38). The berths stayed in use, and "container lines kept calling". Windward's assessment: the threats have cut ships waiting off Jeddah by about 40%, "while the port keeps operating".
- **Piracy/boarding:** four people boarded a westbound bulk carrier about 98nm south of Nishtun, Yemen; the crew sheltered in the citadel (UKMTO via gCaptain, 15 Dec). UKMTO recorded 49 piracy-related incidents in 2026 to 9 December. Danish Shipping counts 19 incidents off Somalia in January–November against 5 in all of 2025. EU Atalanta boarded the flagless sanctioned tanker *MD Miranda* in the Gulf of Aden (16 Dec) and let it continue to Shinas.
- **Claims and context:** Bloomberg (17 Dec) reports, citing Western security officials, that China allowed arms components to reach the Houthis "in return for safe passage for oil tankers through the Red Sea". China's Foreign Ministry: "We oppose baseless attacks and smear". A UANI report says the Houthis have attacked at least four vessels and claimed eight since declaring a blockade of Saudi Arabia on 20 July. Germany hosted an E4-R4 foreign ministers' meeting (18 Dec) on Black Sea, Hormuz and Red Sea shipping, with **Egypt** among the eight countries.
**What changed vs Issue 005:** last week there was no verified Red Sea or Bab el-Mandeb incident. This week a tanker was sunk at the approaches to Bab el-Mandeb, and the Houthi threat to Saudi ports was repeated and partly acted on by shipowners at Jeddah. The Saudi-port threat first appeared on 29 November (Issue 003/004).
**Key figures:**
- *Lilac*: 33nm NE of Djibouti, 16 Dec 1337 UTC; 19 rescued; 4–7 missing (accounts differ)
- Jeddah anchorage: 19 ships on 15 Dec vs normal 25–38 (avg ~31); ~40% fewer waiting (Windward)
- UKMTO 2026 piracy-related incidents to 9 Dec: 49 (13 boardings/hijackings); Somalia Jan–Nov: 19 (2025: 5)
**Date:** 14–19 Dec 2026
**Sources:**
- gCaptain, "Tanker Sinks After Attack Off Djibouti, Multiple Casualties Reported", https://gcaptain.com/tanker-sinks-after-attack-off-djibouti-multiple-casualties-reported/, 16 Dec 2026 [gc-lilac]
- gCaptain, "India Joins Search for Missing Crew After Tanker Lilac Attack Off Djibouti", https://gcaptain.com/india-joins-search-for-missing-crew-after-tanker-lilac-attack-off-djibouti/, 17 Dec 2026 [gc-lilac-india]
- gCaptain/Reuters, "Iran Hits at Least Eight Oil Tankers in a Day", https://gcaptain.com/iran-hits-at-least-eight-oil-tankers-in-a-day/, 17 Dec 2026 [gc-eight] (Lilac attribution quotes)
- gCaptain/Reuters, "Yemen's Houthis Threaten Saudi Ports After Ras Isa Operation", https://gcaptain.com/yemens-houthis-threaten-saudi-ports-after-ras-isa-operation/, 19 Dec 2026 [gc-houthi-saudi]
- Hellenic Shipping News / Windward, "Houthi Threats Cut Ships Waiting Off Jeddah Port by 40%, but the Port Keeps Working", https://www.hellenicshippingnews.com/houthi-threats-cut-ships-waiting-off-jeddah-port-by-40-but-the-port-keeps-working/, 18 Dec 2026 [windward-jeddah]
- gCaptain, "Bulk Carrier Boarded Off Yemen as Crew Shelters in Citadel", https://gcaptain.com/bulk-carrier-boarded-off-yemen-as-crew-shelters-in-citadel/, 15 Dec 2026 [gc-boarding]
- Hellenic Shipping News / Danish Shipping, "Piracy off Somalia has quadrupled in a year", https://www.hellenicshippingnews.com/piracy-off-somalia-has-quadrupled-in-a-year/, 18 Dec 2026 [danish-piracy]
- gCaptain, "EU Naval Forces Board Second Sanctioned Tanker in Gulf of Aden", https://gcaptain.com/eu-naval-forces-board-second-sanctioned-tanker-in-gulf-of-aden/, 18 Dec 2026 [gc-atalanta]
- gCaptain/Bloomberg, "China and Houthis Traded Red Sea Safe Passage for Arms Parts", https://gcaptain.com/china-and-houthis-traded-red-sea-safe-passage-for-arms-parts/, 17 Dec 2026 [gc-china-houthi]
- gCaptain/Reuters, "Eight Nations Discuss Shipping Security in Berlin", https://gcaptain.com/eight-nations-discuss-shipping-security-in-berlin/, 18 Dec 2026 [gc-berlin]
**Quotes:**
- UKMTO (via gCaptain): the projectile caused major damage, resulting in "multiple casualties and the tanker being sunk".
- Albasha (via Reuters): "While yesterday's attack on the Saudi-linked tanker Lilac bears many of the hallmarks of a Houthi attack, neither the group nor its wider media ecosystem has claimed responsibility, and they may never do so."
- Saree (Houthis, via Reuters): "We warn all employees, workers, and those in the vicinity of these ports to evacuate them immediately and stay away from them."
**Why it matters for Egypt shippers:** The southern approaches to the Suez route are under threat again, and the target set is Saudi-linked tonnage and Saudi ports. Several of the new China–Jeddah–Sokhna services (Item 11) call Jeddah before Sokhna. Check war-risk and deviation clauses on those bookings, and watch whether carriers drop or reorder Jeddah calls. A confirmed Houthi campaign would slow the Suez return in Item 5.
**Status:** VERIFIED as reported (UKMTO, Djibouti, Indian and Saudi-coalition statements via gCaptain/Reuters/Bloomberg; ukmto.org not fetched). Responsibility for the *Lilac* attack is UNCONFIRMED: do not state that the Houthis did it. The China–Houthi arrangement is a claim by anonymous Western officials, denied by China. Houthi strikes on Jeddah are claimed but unconfirmed.

---

## 8. Hormuz and the Gulf: attacks at a wartime high (15 ships hit 12–18 Dec, 7 on 16 Dec); JMIC keeps SEVERE, 12 ships confirmed struck in the Strait since 1 Dec; war-risk premium ~7% of hull value; Gulf of Oman ports congested
**Summary:**
- **Attacks:** Orbital Risk Intelligence (via gCaptain, 18 Dec) counts 14 ships struck over 13–16 December and 15 over 12–18 December. "Seven vessels were hit on December 16 alone, the most in a single day this year", across Fujairah anchorage, the Strait, waters off Ras al Khafji and the Basra loading area. Reuters (17 Dec) reports "Iran hit at least eight oil tankers" in 24 hours. The IRGC Navy declared a "new phase of management" of the waterway. Nakilat's LNG carrier *Al Kharsaah* was damaged on 14 December, 11nm west of Khasab (no injuries). On 20–21 December a tanker off Sohar, a tanker in the Strait and a bulk carrier in the Strait were struck; two caught fire (UKMTO via gCaptain/Reuters). IMO Secretary-General Dominguez said 15 vessels were attacked worldwide last week, "leaving eight seafarers dead or missing".
- **Threat level and traffic:** JMIC (20 Dec) kept the regional threat level at SEVERE and said "12 vessels had been officially confirmed struck in the Strait of Hormuz since December 1". UKMTO corroborated 174 transits in the seven days to 16 December (93 out, 81 in), "approximately 80% below pre-conflict levels". The US NCAGS reported 209 facilitated transits in the same period. US-facilitated transits ran at about 33/day on 17–19 December (32/day on 13–16 December). JMIC says Iranian claims of tankers hitting mines are unconfirmed; CENTCOM says the main routes are cleared of mines.
- **Insurance (Bloomberg via gCaptain, 18 Dec):** Hormuz war-risk premiums have risen to "about 7% of the value of a ship, from approximately 5% in recent weeks" (David Smith, McGill and Partners). Some no-claims bonuses fell from 50% to about 25%.
- **Container-relevant congestion (Xeneta, November scorecard):** Fujairah averaged 4.0 days' wait with 85% of vessels waiting, Khor Fakkan 2.3 days (70%) and Sohar 4.4 days (83%). Xeneta (14 Dec) says Jebel Ali scheduled 459,000 TEU/week before the war and "now schedules about 12,000, a 97% reduction".
**What changed vs Issue 005:** attack frequency reached a new wartime high, and attacks extended to Basra and to Sohar, the Omani port last week's notes named as the workaround. US-assisted transit rates were unchanged at about 33/day. The war-risk premium figure is new.
**Key figures:**
- 15 ships struck 12–18 Dec; 7 on 16 Dec (Orbital); 12 confirmed struck in the Strait since 1 Dec (JMIC, 20 Dec)
- UKMTO: 174 corroborated transits in the week to 16 Dec; ~80% below pre-war. NCAGS: 209 facilitated
- War-risk premium ~7% of hull value (was ~5%); a $100m tanker ≈ $7m
- Gulf of Oman waits (Nov): Fujairah 4.0 days, Sohar 4.4, Khor Fakkan 2.3; Jebel Ali scheduled capacity −97%
**Date:** 14–21 Dec 2026
**Sources:**
- gCaptain, "Gulf Shipping Attacks Reach Wartime High", https://gcaptain.com/gulf-shipping-attacks-reach-wartime-high/, 18 Dec 2026 [gc-wartime-high]
- gCaptain/Reuters [gc-eight] (URL in Item 7)
- gCaptain, "Qatari LNG Tanker Damaged as Fresh Attacks Hit Hormuz Shipping", https://gcaptain.com/qatari-lng-tanker-damaged-as-fresh-attacks-hit-hormuz-shipping/, 15 Dec 2026 [gc-kharsaah]
- gCaptain, "Three More Ships Attacked as Gulf Shipping Security Crisis Deepens", https://gcaptain.com/three-more-ships-attacked-as-gulf-shipping-security-crisis-deepens/, 21 Dec 2026 [gc-three-more]; gCaptain/Reuters, "Two Vessels Struck By Projectiles In Strait Of Hormuz", https://gcaptain.com/two-vessels-struck-by-projectiles-in-strait-of-hormuz/, 20–21 Dec 2026
- gCaptain/Bloomberg, "Hormuz War Insurance Costs Rise After Latest Wave of Attacks", https://gcaptain.com/hormuz-war-insurance-costs-rise-after-latest-wave-of-attacks/, 18 Dec 2026 [gc-war-risk]
- gCaptain, "IMO Chief Demands Action After 15 Ships Attacked in a Single Week", https://gcaptain.com/imo-chief-demands-action-after-15-ships-attacked-in-a-single-week/, 21 Dec 2026 [gc-imo]
- [xeneta-srs-nov], [xeneta-outlook] (URLs in Item 2)
**Quotes:**
- Orbital's Martin Kelly (via gCaptain): "Iran is attacking more often, across a wider area, and the lulls between surges are getting shorter"
- Dominguez (via gCaptain): "words alone will not protect a single seafarer."
**Why it matters for Egypt shippers:** For Egypt–Gulf containers, every UAE east-coast and Omani gateway is now congested and inside the attack zone, and war-risk costs are rising. Expect carriers to keep or raise Gulf emergency and war-risk surcharges into January (e.g. Maersk's FE→Oman PSS, Item 4). Allow 4+ days of port wait in Gulf of Oman transit times.
**Status:** VERIFIED as reported (UKMTO, JMIC and NCAGS via gCaptain/Reuters/Bloomberg). Attribution of the Gulf attacks to Iran comes from Orbital and Reuters' sources; UKMTO does not attribute. Iran's mine claims are unconfirmed.

---

## 9. Supply outlook: BIMCO sees 2027 vessel demand −1% to −3% against supply +6.5–7.5%; orderbook record 15.9m TEU (46% of fleet); Sea-Intelligence expects 2027 blank sailings "especially" on Asia–Med; charter market still tight
**Summary:**
- **BIMCO (Container News, 18 Dec):** "Record-high ship deliveries and a full return to Suez Canal routings will significantly weaken the container ship supply/demand balance in 2027 and 2028 despite expected 3%-5% cargo volume growth" (Niels Rasmussen). It forecasts ship supply growth of 6.5–7.5% in 2027 and 11–12% in 2028, and ship demand of −3% to −1% in 2027 and +1–3% in 2028. Deliveries: 3.7m TEU (2027) and 5.5m TEU (2028). The orderbook is a record 15.9m TEU (46% of the fleet), with 5.7m TEU contracted in 2026. Congestion absorbed about 9% of fleet capacity in 2026, "recently exceeded 10%". BIMCO notes that the IMF's 2027 growth forecast assumes Hormuz begins to reopen in March 2027.
- **S&P Global/Platts (HSN, 22 Dec):** the Platts Container Index was $6,783/FEU on 14 December, more than triple a year earlier (peak $8,024 on 17 Sept). S&P puts the orderbook at 40.7% of the fleet and 2027 capacity growth at about 10%. Economist Ines Nastali: "carriers might choose to continue non-time sensitive shipments via the Cape of Good Hope to counter this imbalance."
- **Sea-Intelligence (Loadstar RSS excerpt, 14 Dec):** 2027 will be "pockmarked with blank sailings … especially true on the Asia-Mediterranean and Asia-US east coast trades".
- **Charter market (Loadstar RSS excerpt, 21 Dec):** daily time-charter rates are "ending the year higher than at any point other than during the pandemic years" (Braemar index), "expected to disappoint shippers … hoping a wave of new deliveries next year will lower deepsea freight rates".
- **Container News readers' poll (21 Dec):** the most common expectation for 2027 is a "moderate decline", followed closely by stability (no percentages given).
**What changed vs Issue 005:** last week's sources were Sea-Intelligence's record Dec/Jan Asia–Med capacity and Clarksons' 9.6% fleet growth. BIMCO's negative 2027 demand growth (shorter Suez voyages) is new, and the forecasts now range from 6.5% (BIMCO) through 6.8% (Xeneta) and 9.6% (Clarksons) to about 10% (S&P).
**Key figures:**
- BIMCO 2027: supply +6.5–7.5%, demand −3% to −1%; 2028: +11–12% vs +1–3%
- Orderbook 15.9m TEU / 46% of fleet (BIMCO); 40.7% (S&P, October data)
- Platts Container Index $6,783/FEU (14 Dec)
**Date:** 14–22 Dec 2026
**Sources:**
- [cn-bimco] (URL in Item 5)
- [platts-overcap] (URL in Item 5); Hellenic Shipping News / Platts, "Dry, container freight markets enter 2027 with momentum, not conviction", https://www.hellenicshippingnews.com/dry-container-freight-markets-enter-2027-with-momentum-not-conviction/, 18 Dec 2026 [platts-momentum]
- The Loadstar (RSS excerpt), "Box capacity injection next year will likely lead to more blanked sailings", https://theloadstar.com/box-capacity-injection-next-year-will-likely-lead-to-more-blanked-sailings/, 14 Dec 2026 [loadstar-si-blanks]
- The Loadstar (RSS excerpt), "Extended box ship charters show carrier confidence for 2027", https://theloadstar.com/extended-box-ship-charters-show-carrier-confidence-for-2027/, 21 Dec 2026 [loadstar-charters]
- Container News, "Readers Speak: Moderate freight rate decline leads expectations for 2027", https://container-news.com/readers-speak-moderate-freight-rate-decline-leads-expectations-for-2027/, 21 Dec 2026 [cn-readers]
**Quotes:**
- BIMCO: "Despite including an increase in recycling, the fleet is forecast to grow nearly 25% during 2027-2028 and expectations for lower sailing speeds and higher than normal congestion cannot contain supply growth"
**Why it matters for Egypt shippers:** Every major forecaster expects supply to outrun demand in 2027, and Sea-Intelligence names Asia–Med as a lane where carriers will defend rates with blank sailings. Expect lower but more volatile Asia–Egypt rates after CNY, with fewer sailings rather than steady falls. Contract structure (Item 12) matters more than the headline rate.
**Status:** VERIFIED for BIMCO and S&P as reported. Sea-Intelligence and Braemar are PARTIAL (Loadstar RSS excerpts only; articles blocked).

---

## 10. Reliability and congestion: Sea-Intelligence Asia reliability 34.3% in October; Xeneta global 22% in November; North Europe load-port on-time departures 23%; Drewry global port throughput −3.2% m/m in October
**Summary:**
- **Sea-Intelligence (Sunday Spotlight 795, via Container News, 18 Dec):** Asian schedule reliability rose for a second month to 34.3% in October (August 32.1%, September 32.6%). The average delay for late arrivals fell to 6.21 days. Reliability fell month on month in six of ten countries. Japan is the most reliable at 54.8% (−12.2pp) and Indonesia the lowest at 28.6%; Singapore rose 7.7pp to 29.2%. Year-on-year deficits are about −20pp.
- **Xeneta November scorecard:** across North Europe the share of sailings leaving their last load port on time fell from 40% (October) to 23% (November); Rotterdam, Bremerhaven and Le Havre were at 8–14%. The cause is "a fresh surge in vessels returning via Suez landed alongside ships still sailing around the Cape", plus winter fog in Germany. Blank sailings were 14% of planned FE–Europe capacity in November (October 19%; November 2025 12%). Only 11% of East–West voyages left their last Asian load port within 24 hours of schedule over eight weeks.
- **Drewry Port Throughput (via HSN, 22 Dec):** global index −3.2% m/m in October, +3.5% y/y. Europe −3.0% m/m and +3.6% y/y. Greater China −5.4% m/m and +5.3% y/y.
- **Pre-CNY congestion (Loadstar RSS excerpt, 18 Dec):** "a traditional pre-Chinese New Year (CNY) shipping rush" could "exacerbate congestion across already disrupted container shipping networks". Drewry's WCI note (Item 1) also cites "increasing congestion across key Asian and European ports".
**What changed vs Issue 005:** last week's congestion coverage was Maersk's winter-weather warning and the UK/Ireland backlog. This week brings quantified North Europe departure delays, Sea-Intelligence's Asia October reading, and Drewry throughput data.
**Key figures:**
- Asia reliability Oct: 34.3%; delay 6.21 days (Sea-Intelligence)
- Global on-time Nov: 22%; N. Europe on-time departures 23% (Oct 40%) (Xeneta)
- FE–Europe blanks Nov: 14% of planned capacity (Xeneta)
- Drewry global port throughput Oct: −3.2% m/m, +3.5% y/y
**Date:** 15–22 Dec 2026
**Sources:**
- Container News, "Sea-Intelligence: Oct 2026 Asia Reliability Improves to 34.3%", https://container-news.com/sea-intelligence-oct-2026-asia-reliability-improves-to-34-3/, 18 Dec 2026 [cn-si-asia]
- [xeneta-srs-nov] (URL in Item 2)
- Hellenic Shipping News / Drewry, "Drewry: Port Throughput Index Down 3.2%", https://www.hellenicshippingnews.com/drewry-port-throughput-index-down-3-2/, 22 Dec 2026 [drewry-throughput] (22 Dec)
- [loadstar-cny] (URL in Item 2)
**Quotes:**
- Sea-Intelligence: "Overall, Y/Y reliability deficits were around ‑20 pp, underscoring that Asian reliability remains quite short of pre‑disruption levels."
- Xeneta: "For shippers on the Atlantic feeling that schedule strain, the last North European load port on their rotation matters as much as the carrier."
**Why it matters for Egypt shippers:** Egyptian exporters to North Europe face ships that leave European hubs late, and bunching from the Suez/Cape overlap continues into the pre-CNY rush. Build at least a week of buffer into Egypt–Europe and Asia–Egypt delivery commitments through February.
**Status:** VERIFIED (Sea-Intelligence via Container News; sea-intelligence.com not attempted, refused in earlier weeks). Loadstar congestion piece: RSS excerpt only.

---

## 11. Egypt ports and services: CMA CGM EPIC adds a westbound Port Said call; KMTC and Yang Ming take slots on China–Jeddah–Sokhna loops; CU Lines launches a Sokhna–Alexandria–Turkey feeder (ME3); MSC EMUSA drops Damietta; Maersk to raise Egypt inland rates retroactively after the 9 Dec fuel price rise
**Summary:**
- **CMA CGM EPIC (Container News via DynaLiners, 20 Dec):** Algeciras replaces Tangier, and a westbound call at **Port Said** is added. Rotation: Southampton – Rotterdam – Hamburg – Antwerp – Le Havre – Algeciras – Jeddah – Duqm – Nhava Sheva – Mundra – Karachi – Jeddah – Port Said – Algeciras – Southampton.
- **KMTC (21 Dec):** takes slots (code CRX) on the RCL/T.S. Lines/X-Press Feeders weekly loop, eight ships of about 7,000 TEU: Shanghai – Ningbo – Nansha – Jeddah – **Sokhna** – Shanghai. This is the same loop as Issue 005's SRX/RCS service, and the number of companies marketing it is now seven (derived).
- **Yang Ming (20 Dec):** from January 2027, takes slots on the CU Lines/Zhonggu RES/CRX weekly loop (eight ships of 1,700–4,600 TEU): Shanghai – Ningbo – Nansha – Jeddah – Aqaba – **Sokhna** – Shanghai.
- **CU Lines (14 Dec):** ends the joint AM1/FMS/CEX service. AM1 continues standalone (weekly, 2,400–4,300 TEU): Qingdao – Shanghai – Ningbo – Nansha – Port Kelang – **Sokhna** – Jeddah – Port Kelang – Qingdao. New **ME3** (one 1,100 TEU ship, 17-day rotation): **Sokhna – Alexandria** – Aliaga – Istanbul – Mersin – Sokhna.
- **MSC EMUSA (14 Dec):** from late December, Tekirdag, Izmit, **Damietta**, Ashdod, Gioia Tauro, Marseilles, Genoa and Baltimore leave the Med–US East Coast loop, and Aliaga, Naples and Barcelona join.
- **Maersk Egypt inland (15 Dec):** after "a government-imposed fuel price increase that took effect on 9 December 2026", Maersk will revise Egyptian inland transport rates. Spot shipments since 9 December will be charged retroactively through the MSE Multistop surcharge. Contract rates will be adjusted retrospectively from 9 December until a new agreement is reached. No percentage or date has been given yet.
- **Egypt port volumes (Euronews via HSN, 20 Dec):** Egyptian ports handled 11.1m TEU in 2025 (+24.3%), with 6.7m TEU of transit containers (+36%), per the Transport Ministry. Sokhna's expansion took the port from 25 to 29 km² and added 18km of berths (23km total). The Hutchison/COSCO/CMA Terminals Red Sea Container Terminal has 1.7m TEU first-phase capacity, with plans for 3.5m. A World Bank report (30 Nov) says Egypt's trucking and warehousing "remained underdeveloped".
- **Import/export rate gap (Ocean-Rate press release via HSN, 14 Dec):** online carrier searches on 12–13 December showed a 40' at $9,178 Ningbo→Damietta and $7,679 Busan→Damietta, against $465 Alexandria→Rotterdam/Valencia. Nhava Sheva→Sokhna was $5,801 against $986 the other way. "Every Maersk sailing checked from Port Klang to Alexandria was sold out".
**What changed vs Issue 005:** the Sokhna-focused Red Sea build-up continues, with two more slot charterers and a new Red Sea–Med feeder via Alexandria. Port Said gains a Europe–India call. Damietta loses MSC's EMUSA call but gains Premier 2027 calls (Item 6). The Maersk inland surcharge is the first carrier response verified here to Egypt's 9 December fuel price rise.
**Key figures:**
- China–Jeddah–Sokhna: 7,000 TEU-class loop (now with KMTC) plus the 1,700–4,600 TEU RES/CRX (Yang Ming from Jan) plus CU Lines AM1
- CU Lines ME3: Sokhna–Alexandria–Turkey, 1 × 1,100 TEU, every 17 days
- Egypt 2025 throughput: 11.1m TEU (+24.3%); transit 6.7m TEU (+36%)
- Ocean-Rate: Asia→Egypt 40' $7,679–9,178 vs Egypt→Europe $465 (12–13 Dec searches)
**Date:** 14–21 Dec 2026
**Sources:**
- Container News, "CMA CGM adds Port Said and revises EPIC service rotation", https://container-news.com/cma-cgm-adds-port-said-and-revises-epic-service-rotation/, 20 Dec 2026 [cn-epic]
- Container News, "KMTC to take slots on Far East–Red Sea service", https://container-news.com/kmtc-to-take-slots-on-far-east-red-sea-service/, 21 Dec 2026 [cn-kmtc]
- Container News, "Yang Ming expands China–Red Sea coverage through slot agreement", https://container-news.com/yang-ming-expands-china-red-sea-coverage-through-slot-agreement/, 20 Dec 2026 [cn-ym-redsea]
- Container News, "CU Lines restructures Red Sea network and introduces ME3 service", https://container-news.com/cu-lines-restructures-red-sea-network-and-introduces-me3-service/, 14 Dec 2026 [cn-cul-me3]
- Container News, "MSC reshapes three services across Mediterranean and Asia–US trades", https://container-news.com/msc-reshapes-three-services-across-mediterranean-and-asia-us-trades/, 14 Dec 2026 [cn-msc-emusa]
- Container News, "Maersk to raise inland transport rates in Egypt retroactively", https://container-news.com/maersk-to-raise-inland-transport-rates-in-egypt-retroactively/, 15 Dec 2026 [cn-maersk-egypt-inland]
- Hellenic Shipping News / Euronews, "Egypt expands port capacity as global shipping giants invest", https://www.hellenicshippingnews.com/egypt-expands-port-capacity-as-global-shipping-giants-invest/, 20 Dec 2026 [euronews-egypt]
- Hellenic Shipping News / Ocean-Rate, "Container prices into Egypt run up to 20 times export rates, carrier data shows", https://www.hellenicshippingnews.com/container-prices-into-egypt-run-up-to-20-times-export-rates-carrier-data-shows/, 14 Dec 2026 [oceanrate-egypt]
**Quotes:**
- Container News (Maersk): "For Spot shipments carried out from 9 December until the revised tariffs are implemented, Maersk will recover the additional fuel-related costs retroactively through its MSE – Multistop surcharge."
- Container News (KMTC): "The slot arrangement will expand KMTC's connectivity between China, Saudi Arabia and Egypt, without the carrier deploying its own vessels on the service."
**Why it matters for Egypt shippers:** Inland trucking invoices from Maersk for moves since 9 December will be revised upward after the event. Hold accruals open and ask for the new rate card in writing. Sokhna now has several China loops, but the largest one is now sold by seven companies. As Issue 005 noted, buying from two of them is not real redundancy if both are on the same ship. The ME3 feeder gives Alexandria a direct Red Sea–Turkey link. Exporters on the low Egypt→Europe backhaul should use the current gap while it lasts (Ocean-Rate's figures are its own snapshot).
**Status:** VERIFIED as reported (DynaLiners via Container News; Euronews via HSN). The Egypt fuel price rise of 9 December is stated by Container News/Maersk; no Egyptian government source was read (dailynewsegypt.com refused this week). Ocean-Rate figures are a vendor's own online-price searches (press release), not an index: attribute them.

---

## 12. Contract season and Lunar New Year (6 Feb 2027): carriers' January hikes run to 14 January; Freightos says the real CNY booking deadline is mid-January; Xeneta suggests holding 2027 signatures until after CNY; Hapag-Lloyd CEO says fixed 12-month contracts "are not always the best solution"
**Summary:**
- **Timing:** CNY begins 6 February (Freightos, Loadstar). Freightos' page banner says the "real Chinese New Year deadline is mid-January, not February 6". MSC's and CMA CGM's January Med FAKs end on 14 January (Item 4). Gemini's CNY blanks in week 6 (8–14 Feb) and its post-CNY network change (Items 6 and Issue 005 Item 7) apply.
- **Xeneta contract guidance (via HSN, 18 Dec):** demand growth is 3.25% (range 2.5–4.0%) against fleet growth of 6.8%. Xeneta suggests index-linked contracts for high-volume lanes and naming the service string, because "a Cape routing adds about a week compared with Suez". It also advises checking that bunker surcharge mechanisms fall with fuel. It quotes Hapag-Lloyd CEO Rolf Habben Jansen (LinkedIn): "in a market that can change dramatically within just a few months, fixed twelve-month contracts are not always the best solution". Xeneta's blog (14 Dec) says buyers "may want to hold their signature until after Lunar New Year".
- **Carrier stance (Loadstar RSS excerpts):** Yang Ming "is going into 2027 contract talks expecting to win higher prices on both Asia-Europe and Transpacific trades" (14 Dec). Peter Tirschwell (17 Dec) describes "container lines' growing resistance to any limits on the timing, amount and their ability to impose Peak Season Surcharge or other fees during the life of the contract". Xeneta (Loadstar, 15 Dec): "only 22% of the vessel arrivals it tracked in November were on time".
- **US–China:** the trade truce expires 10 January (Freightos, BIMCO). Freightos expects an extension. This is relevant only through transpacific capacity shifting to other lanes.
**What changed vs Issue 005:** January tariffs are now known, and contract-season commentary has moved from "avoid fixing at the peak" to concrete tools (index-linking, string-level terms, PSS caps).
**Key figures:**
- CNY 6 Feb 2027; effective booking cut-off mid-January (Freightos)
- January Med FAK validity ends 14 Jan (MSC, CMA CGM)
- Xeneta 2027: spot −30%, contract −5% vs Q3 2026
**Date:** 14–18 Dec 2026
**Sources:**
- Hellenic Shipping News / Xeneta, "How to get more value from your 2027 container contracts", https://www.hellenicshippingnews.com/how-to-get-more-value-from-your-2027-container-contracts/, 18 Dec 2026 [xeneta-contracts]
- [xeneta-outlook] (URL in Item 2); [freightos-1215] (URL in Item 3)
- The Loadstar (RSS excerpts): "Yang Ming eyes hike in transpacific and Asia-Europe contract rates", https://theloadstar.com/yang-ming-eyes-hike-in-transpacific-and-asia-europe-contract-rates/, 14 Dec 2026 [loadstar-ym]; "Peter Tirschwell: Fixed rates fade into the sunset", https://theloadstar.com/peter-tirschwell-fixed-rates-fade-into-the-sunset/, 17 Dec 2026 [loadstar-tirschwell]; "Contracts 2027: shippers need to weigh the price of unreliable shipping", https://theloadstar.com/contracts-2027-shippers-need-to-weigh-the-price-of-unreliable-shipping/, 15 Dec 2026 [loadstar-contracts]
**Quotes:**
- Xeneta: "A rate that names only the port pair does not say which one you are buying, or what happens to your transit time when the routing changes."
- Habben Jansen (via Xeneta): "more flexible approaches, greater transparency and a shared understanding of how to deal with market fluctuations can help build more sustainable relationships."
**Why it matters for Egypt shippers:** For Ramadan 2027 stock, Asia–Egypt cargo should be booked by mid-January, at January FAK levels that expire on 14 January. For 2027 contracts, the forecasts in Items 2 and 9 support short or index-linked terms that name the service and routing (Suez vs Cape), with caps on mid-contract PSS. Carriers are pushing in the other direction, so expect resistance.
**Status:** VERIFIED for Xeneta, Freightos and carrier tariff dates. PARTIAL for the Loadstar commentary (RSS excerpts only).

---

## 13. Bunkers: Global 20 Ports VLSFO $785.50 (21 Dec, −$3.50 vs 11 Dec); Fujairah $786.00; Singapore $775.50; Brent $88.59 (+$4.05); MSC January GFS edges up to $311/TEU
**Summary:** Ship & Bunker's Global 20 Ports Average for VLSFO was $785.50/t on 21 December 2026 (11 Dec, Issue 005: $789.00), near the low of its 22 Sep–21 Dec range ($779.50). Fujairah VLSFO was $786.00 (783.00), Singapore $775.50 (780.50), Rotterdam $632.00 (629.50), Piraeus $738.00 (742.50) and Istanbul $903.00. Global 20 MGO was $1,203.00 (1,213.50). Brent was $88.59/bbl (84.54). ENGINE (via HSN, 19 Dec) says that on 16 December Singapore VLSFO averaged $769 and Fujairah $778, with Singapore's December average to date at $791 (77% above January). ING sees Brent averaging $77 in 2027. Against that, MSC's January Global Fuel Surcharge rises to $311/TEU (December $304), and ONE sets an Emergency Fuel Surcharge from 15 January (Item 4).
**What changed vs Issue 005:** fuel was flat (the four-week fall paused) and Brent rose about $4. Surcharges did not fall: MSC's GFS rose $7/TEU.
**Key figures (21 Dec 2026, USD/t; change vs 11 Dec derived from Issue 005):**
- Global 20 Ports: VLSFO $785.50 (−3.50); HSFO $628.00; MGO $1,203.00 (−10.50)
- Fujairah VLSFO $786.00 (+3.00); MGO $1,328.50
- Singapore $775.50 (−5.00). Rotterdam $632.00 (+2.50). Piraeus $738.00 (−4.50). Gibraltar $681.00
- Brent $88.59/bbl (+4.05)
**Date:** Prices of 21 Dec 2026 (page fetched 22 Dec); ENGINE 16–19 Dec
**Sources:**
- Ship & Bunker, Prices page, https://shipandbunker.com/prices (values dated "Dec 21") [sab]
- Hellenic Shipping News / ENGINE, "East of Suez bunker prices head into 2027 up by more than half on January", https://www.hellenicshippingnews.com/east-of-suez-bunker-prices-head-into-2027-up-by-more-than-half-on-january/, 19 Dec 2026 [engine-eos]
- [cn-msc-jan], [cn-one-efs] (URLs in Item 4)
**Quotes:**
- ENGINE: "Prices have fallen for two months."
- Xeneta [xeneta-outlook]: "Singapore bunker prices rose 84% after February, then stayed largely flat from late April. Surcharges kept climbing."
**Why it matters for Egypt shippers:** Fuel has fallen about $125/t since November (derived from the MABUX $911 on 1 Nov in Issue 004), but January fuel surcharges are flat to higher. Ask carriers which index and lag their BAF/GFS uses before accepting Q1 surcharges.
**Status:** VERIFIED.

---

## Additional verified context (short)
- **Chinese and NYSHEX indices (11 Dec, reported 15 Dec):** SCFI 3,715.63 (+3.03%); CCFI 1,917.29 (+1.67%); NCFI 2,550.87 (+3.02%). NYFI Asia–N. Europe 3,179.68 (+5.71%), Asia–USWC 6,382.08 (−7.74%), Asia–USEC 7,636.09 (−3.27%). Closes last week's gap on the 11 Dec SCFI. The 18 Dec SCFI and NCFI values were not readable (the HSN NCFI post is a PDF link only). https://container-news.com/container-freight-indexes-rise-as-asia-europe-strengthens-and-transpacific-weakness-persists/, 15 Dec 2026 [cn-indices-1215]. The Loadstar (RSS excerpt, 15 Dec) says the SCFI "reached a two-year high on Friday" [loadstar-bottlenecks].
- **Panama Canal:** Neopanamax draft cut to 49 ft in late December (S&P [platts-overcap]). gCaptain (15 Dec) reports long-term slots are sold out through early April; headline only, article not read. Context only.
- **Hapag-Lloyd/ZIM:** Hapag-Lloyd and FIMI revised their bid for ZIM: "New ZIM" would have 25 vessels (was 16), ~2m TEU annual capacity, and Israel carrying capacity 1.5× current (Container News, 14 Dec). Relevant to East Med (Haifa/Ashdod) network design. https://container-news.com/hapag-lloyd-and-fimi-submit-revised-zim-acquisition-proposal-with-25-vessel-israeli-fleet/
- **Saudi ports:** Hapag-Lloyd will charge SAR37 per container for customer-induced rollovers after gate-in in Saudi Arabia from 1 January (US trades 9 January); Bayan clearance is due 48h before ETA (Container News, 17 Dec). Relevant to Egypt–Jeddah cargo. https://container-news.com/hapag-lloyd-introduces-container-renomination-charges-in-saudi-arabia/
- **Black Sea:** IMO MSC 112 condemned Russian attacks on shipping in the Black Sea (gCaptain [gc-imo]). HSN carries "Global wheat trade braces for more Black Sea disruption" (22 Dec; headline only). Relevant to Egypt's grain imports.
- **Not changed from Issue 005:** Premier FE3 first Suez transit (5 Jan), FE4 (late Jan), FP2 (9 Feb); ONE Damietta–Latakia feeder (early Feb); Maersk week-6 CNY blanks; EU ETS ENVI report; Iran's PGSA Israel-call ban from 1 Jan (still read only in a Splash RSS excerpt last week; no update found).

---

## Key dates next 8 weeks (verified)
- **Late Dec:** MSC EMUSA drops Damietta [cn-msc-emusa]. Panama Neopanamax draft 49 ft [platts-overcap]
- **30 Dec:** EU Deforestation Regulation applies (Issue 005)
- **1 Jan 2027:** MSC FE→Med/N. Africa FAK (East Med $8,100/40') [cn-msc-jan]. CMA CGM Asia→Med FAK (East Med $8,700/40'; 1–14 Jan) [cn-cma-med-jan]. CMA CGM Asia→N. Europe FAK $7,000/40' + PSS $1,000/TEU [cn-cma-ne-jan]. Maersk FE→N. Europe PSS $2,000/40' [cn-maersk-ne-pss]. Maersk FE→Oman PSS (Korea 3 Jan) [cn-maersk-oman]. MSC GFS $311/TEU. Hapag-Lloyd Saudi renomination charge. Iran PGSA Israel-call ban, as announced (claim; Issue 005)
- **Jan 2027:** Yang Ming slots on RES/CRX China–Jeddah–Aqaba–Sokhna [cn-ym-redsea]
- **5 Jan:** Premier FE3 first southbound Suez transit (Issue 004/005)
- **7 Jan:** CMA CGM Indian subcontinent→Med/N. Africa FAK +$500 [cn-cma-isc-jan]
- **10 Jan:** US–China trade truce expires [freightos-1215], [cn-bimco]
- **14 Jan:** MSC and CMA CGM January Med FAKs expire at the latest
- **15 Jan:** Hapag-Lloyd India/Sri Lanka/Bangladesh→Europe/Med +$1,000 [cn-hl-isc]. ONE Emergency Fuel Surcharge revision [cn-one-efs]
- **Mid-Jan:** Freightos' effective CNY booking cut-off [freightos-1215]. Gemini SE4/AE19 adds Hong Kong (Damietta/Port Said loop) [cn-gemini-hk]. Gemini AE1/AE2/AE3 Suez switch complete (Issue 005)
- **Late Jan:** Premier FE4 returns via Suez (Issue 005)
- **Early Feb:** ONE Damietta–Latakia feeder (Issue 005)
- **6 Feb:** Chinese New Year. **8–14 Feb (week 6):** Gemini CNY blanks (Issue 005). **After CNY:** Gemini 2027 network phase-in begins [maersk-gemini-2027]. **9 Feb:** Premier FP2 first westbound Suez transit (Issue 004)
- **End Q1 2027:** Hapag-Lloyd targets 100% Suez routing [platts-overcap]; BIMCO expects the Suez return completed [cn-bimco]
- **Apr–May 2027:** Premier 2027 network with Damietta/Sokhna calls [cn-premier-2027]

---

## Not verified / dropped
- **Hosts refused or blocked this week:**
  - theloadstar.com article pages: Cloudflare managed challenge, HTTP 403 on every article. Last week article pages loaded. RSS feed pages 1–8 loaded and are used for excerpts only.
  - dailynewsegypt.com: agent proxy 403. It loaded last week, so no Daily News Egypt reporting this week.
  - suezcanal.gov.eg: HTTP 403.
  - seatrade-maritime.com, shipuniverse.com: agent proxy 403.
  - maersk.com: timed out.
  - Not attempted (refused in earlier weeks): msc.com, cma-cgm.com, hapag-lloyd.com, ajot.com, sea-intelligence.com, ukmto.org, splash247.com article pages (RSS used), english.ahram.org.eg, egypttoday.com, sis.gov.eg.
- **Xeneta weekly update dated 17–19 Dec:** not on xeneta.com/news; guessed URLs for 16–22 Dec returned 404. No FE–Med/FE–N. Europe level this week.
- **Freightos update dated 22 Dec:** not on the Freightos WordPress feed when checked on 22 Dec.
- **Drewry Red Sea Diversion Tracker:** not updated since 8 Dec; no weekly Suez container count this week.
- **SCFI/CCFI/NCFI of 18 Dec:** not found on a fetchable page (HSN's NCFI post is a PDF link only; search results referred only to the 11 Dec figures).
- **Maersk January FE→Med PSS, and January Asia–Med FAK/GRI from Hapag-Lloyd, ONE, Evergreen and COSCO:** not found on any fetchable page.
- **Hapag-Lloyd India–Europe table:** 20' rates above 40' rates in Container News' table; only the "+$1,000" headline used.
- ***Lilac* attacker, casualty count and whether the ship sank:** sources conflict (UKMTO "sunk"; Djibouti port authority "burning and drifting"; 4 vs 7 missing). Not resolved.
- **Houthi claimed strikes on Jeddah (9 and 12 Dec):** unconfirmed (Windward).
- **China–Houthi safe-passage arrangement:** anonymous Western officials via Bloomberg; denied by China.
- **Iran's mine-strike claims (13 Dec):** unconfirmed per JMIC; CENTCOM denies.
- **Sea-Intelligence 2027 blank-sailing analysis, Braemar charter index, Yang Ming contract comments, Tirschwell column, Xeneta–Loadstar CNY piece, SCFI "two-year high":** Loadstar RSS excerpts only; figures inside the articles not read.
- **Egypt fuel price rise of 9 Dec (size):** not read on an Egyptian source; only Maersk's reference via Container News.
- **Container News premium analyses** ("How Middle Eastern ports are hedging against insecurity", 22 Dec, and others): paywalled; not used.
- **Gemini 2027 rotations and Egypt calls:** not yet published by the carriers.
- **War-risk premiums for the Red Sea/Jeddah:** no figure on any fetched page (the Hormuz figure, ~7%, is in Item 8).
- **Egyptian port statistics for November:** none found (only 2025 annual figures via Euronews).
