# Ocean Freight & Container Shipping: Research Desk Notes
Coverage window: Monday 7 December to Sunday 13 December 2026. Compiled Sunday 13 December 2026 for Issue 005 ("Voyage 005", dated Monday 14 December).
Method: stories were found by browsing publisher indexes (WordPress post listings for container-news.com, gcaptain.com, hellenicshippingnews.com and dailynewsegypt.com; The Loadstar and Splash RSS feeds; the Drewry, Xeneta and Freightos index pages) and by web search, which was used only to find pages. Every figure below was read on a page fetched with plain `curl -sL --max-time 30` and extracted with `python3 -I`; WordPress JSON was used where it returns the full article body. (Container News's JSON endpoint now sits behind a redirect loop that only resolves when curl keeps cookies, so a cookie jar was used there; no user-agent was changed.) Raw pages and extracted text are saved in `/tmp/claude-0/-home-user-rockit-campaign-media/e409c415-98de-5b00-884f-7e656e00fd5a/scratchpad/research_ocean_005/raw/`. Search snippets were not used as sources. Figures marked "derived" are this desk's own arithmetic from the quoted numbers, not the source's. Baseline: Issue 004 desk notes (`newsletter/issues/2026-12-07/research/research_ocean.md`). An item from that file is repeated only where something changed, and the change is stated.

Background, as stated on the fetched pages: the Iran war continues. The Loadstar puts the Hormuz closure "now in its 10th month", and the US blockade of Iranian ports continues. This week Iranian attacks spread from the Strait into the Gulf of Oman anchorages (Item 11). On Asia–Europe, Gemini says its Suez transition is complete and Premier Alliance has now scheduled its last Far East–North Europe loop back through the canal (Item 6).

**Headline for Egypt this week:** Asia–Med rates are still rising, but more slowly on two of the three indices: Drewry's Shanghai–Genoa rose 4% to $5,793/FEU and Xeneta's Far East–Med 1.1% to $6,246. Freightos is the outlier, with daily Asia–Med prices "past $7,000/FEU". Xeneta warns that the mid-December increases could push the Med above $7,000 and set a new 2026 high. Suez container transits hit a one-year record of 68 ships in the week to 6 December (Drewry). Sea-Intelligence says Asia–Med capacity scheduled for December/January is the highest ever, at more than double its 14-year average, which is the main reason to expect a correction after Lunar New Year. Egypt-specific: President Al-Sisi opened the upgraded Ain Sokhna port (7 Dec), and ONE will connect Syria to its Far East–Med MD1 service through a Damietta–Latakia feeder from early February.

---

## 1. Drewry WCI +1% to $4,358/FEU; Shanghai–Genoa +4% to $5,793, Shanghai–Rotterdam +6% to $4,244; Drewry still expects Asia–Europe rates to rise
**Summary:** Drewry's World Container Index (WCI) composite "edged up 1%" to $4,358 per 40ft in its assessment for Thursday 10 December 2026 (last week +7% to $4,308). Asia–Europe/Med drove the rise: Shanghai–Rotterdam +6% to $4,244 and Shanghai–Genoa +4% to $5,793. Drewry says carriers "are pushing through FAK increases in mid-December" ahead of contract season and a pre-Lunar New Year surge. Container Capacity Insight shows two Asia–Europe blank sailings announced for next week, up from one this week. Drewry again names an "accelerated return to the Suez Canal route" as the main risk: ships coming via Suez arrive at the same time as ships still routed round the Cape, concentrating arrivals at European ports. It says persistent congestion "could further disrupt operations, constrain capacity and push up freight rates", and expects Asia–Europe rates to rise further. Transpacific: Shanghai–Los Angeles −3% to $6,523; Shanghai–New York stable at $7,386; Drewry expects further transpacific declines. Hormuz is named for the first time as a "key concern" alongside European port congestion. The Cancelled Sailings Tracker (11 Dec) puts Asia–Europe/Med rates +5% on the week, transpacific −1% and transatlantic stable.
**What changed vs Issue 004:** composite growth slowed from +7% to +1%. Genoa's weekly gain slowed from +16% to +4%. Rotterdam now rises faster than Genoa (+6% vs +4%), so the Med premium narrowed slightly.
**Key figures:**
- WCI composite: $4,358/FEU (+1% w/w; +$50 on $4,308, derived)
- Shanghai→Genoa: $5,793 (+4%; +$216 on $5,577, derived). Shanghai→Rotterdam: $4,244 (+6%; +$250 on $3,994, derived)
- Genoa premium over Rotterdam: $1,549/FEU (derived; last week $1,583)
- Shanghai→Genoa, four-week path: $4,436 → $4,802 → $5,577 → $5,793 (+30.6% over three weeks, derived from Issue 003/004 figures)
- Shanghai→Los Angeles $6,523 (−3%); Shanghai→New York $7,386 (stable)
- Blank sailings announced for next week: Asia–Europe 2 (this week 1); transpacific 6 (unchanged)
**Date:** Assessment of Thursday 10 Dec 2026; Cancelled Sailings Tracker 11 Dec 2026
**Sources:**
- Drewry Supply Chain Advisors, "World Container Index - 10 Dec", https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry, 10 Dec 2026 [drewry-wci]
- Drewry, "Cancelled Sailings Tracker - 11 Dec", https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/cancelled-sailings-tracker, 11 Dec 2026 [drewry-cst]
- Corroboration: The Loadstar, "Spot rates diverge, but costs set to rise during 'pre-peak season ramp-up'", https://theloadstar.com/spot-rates-diverge-but-costs-set-to-rise-during-pre-peak-season-ramp-up/, 11 Dec 2026 [loadstar-1211] (repeats the WCI lane figures)
**Quotes:**
- "The Drewry World Container Index (WCI), the benchmark widely referenced by procurement teams, edged up 1% to $4,358 per 40ft container this week, supported by rate increases on the Asia–Europe trade amid robust demand and persistent port congestion across Europe."
- "spot rates from Shanghai to Rotterdam rose 6% to $4,244 per 40ft container, while rates from Shanghai to Genoa increased 4% to $5,793 per 40ft container. Carriers are pushing through FAK increases in mid-December to strengthen their position ahead of the contract renewal season amid a pre-CNY demand surge."
- "The primary risk from an accelerated return to the Suez Canal route is the potential concentration of vessel arrivals at major European ports, as ships routed via the Suez Canal overlap with those arriving via the COGH."
- "European port congestion and continued geopolitical uncertainty in the Strait of Hormuz remain key concerns."
**Why it matters for Egypt shippers:** Shanghai–Genoa, the closest WCI proxy for Asia–East Med/Egypt imports, is up for a fourth week but by much less ($216, against $775 last week). Drewry still expects increases, and the mid-December FAKs and PSS (Item 4) have not yet shown in this reading. Asia–Egypt quotes for the second half of December should still be budgeted above early-December levels, but the pace of increase is clearly slowing.
**Status:** VERIFIED. Note: the WCI page's Chinese WeChat link title reads "本周涨7%" ("up 7% this week"). That is last week's headline left on the page; the English assessment says 1%. Use 1%.

---

## 2. Xeneta, 10 Dec: Far East–Med $6,246/FEU (+1.1%); mid-December increases "could still see spot rates threaten USD 7,000"; Far East–North Europe reliability 6.4% in December
**Summary:** Xeneta's weekly update of 11 December 2026 gives average spot rates on 10 December of $6,246/FEU Far East–Mediterranean (+1.1% w/w) and $4,043 Far East–North Europe (+3.5%). Chief Analyst Peter Sand says early data point to further mid-month increases into Europe, but smaller than those at the start of December: "signs the rate spike into Europe is starting to run out of gas". He says the mid-December increases into the Med "could still see spot rates threaten USD 7,000 per FEU and set a new high for 2026". The update focuses on service quality: on-time performance on Far East–North Europe is 6.4% in December to date (3.6% in November; 38.2% in June). Average arrival delay has fallen from 9.9 days in September to 6.6 days in December, which Sand calls "green shoots of recovery". He expects poor reliability "well into next year" even though "more services will return to the Red Sea in 2027". Fronthauls to the US were broadly flat: FE–USWC $6,995 (−0.6%), FE–USEC $9,525 (−0.5%).
**What changed vs Issue 004:** FE→Med $6,048 → $6,246; FE→N. Europe $3,839 → $4,043. Weekly growth slowed sharply (Med +17.2% last week, +1.1% this week). Last week's "peak has not yet been reached" call stands, but Xeneta now expects smaller increases. No mid-high/mid-low breakdown was published this week.
**Key figures (10 Dec 2026, USD/FEU):**
- FE→Med: $6,246 (+1.1% w/w stated). FE→N. Europe: $4,043 (+3.5% stated)
- FE→USWC: $6,995 (−0.6%). FE→USEC: $9,525 (−0.5%). N. Europe→USEC: $2,917 (0.0%)
- Med–N. Europe spread: $2,203/FEU (derived; last week $2,209)
- Schedule reliability FE→N. Europe: Dec-to-date 6.4%; Nov 3.6%; Jun 38.2%. FE→N. America: Dec-to-date 19.6%; Nov 20.1%; Mar 52.7%
- Average delay FE→N. Europe: 9.9 days (Sep) → 6.6 days (Dec)
**Date:** Rates as of 10 Dec 2026; published 11 Dec 2026
**Source:** Xeneta, "Weekly ocean freight market update 11 December 2026: schedule reliability plummets as shippers face paying elevated rates for deteriorating service levels" (Philip Hennessey), https://www.xeneta.com/news/ocean-freight-market-update-2026-12-11, 11 Dec 2026 [xeneta-1211]
**Quotes:**
- Sand: "While the mid-December increases into Europe will be significant, early Xeneta data suggests they will be less than the increases seen at the start of December. Despite signs the rate spike into Europe is starting to run out of gas, the mid-December increases into Mediterranean could still see spot rates threaten USD 7,000 per FEU and set a new high for 2026."
- Sand: "Schedule reliability on services from Far East to North Europe stands at just 6.4% in December to-date. This has plummeted from 38% in June."
- Sand: "Port congestion in Asia should ease and more services will return to the Red Sea in 2027, but shippers should expect poor schedule reliability to continue well into next year."
**Why it matters for Egypt shippers:** Asia–Med is now about $6,250 on the market average and may test $7,000 after 15 December. Reliability is the bigger story: roughly one Asia–Europe ship in 16 arrives on time. Egyptian importers should plan for late arrivals rather than late departures, and keep buffer stock and free-time negotiations in play into Q1.
**Status:** VERIFIED for levels and quotes. Caution, as in the last two weeks: Xeneta's stated changes do not reconcile with last week's published levels. Derived: FE→Med $6,048 → $6,246 is +3.3% (stated +1.1%); FE→N. Europe $3,839 → $4,043 is +5.3% (stated +3.5%); FE→USWC $7,484 → $6,995 is −6.5% (stated −0.6%). This points to revised base data. Quote current levels and Xeneta's stated changes; do not compute week-on-week from the two releases.

---

## 3. Freightos FBX, 8 Dec: Asia–Med +20%, daily rates "past $7,000/FEU", up more than 50% since mid-November; Asia–N. Europe +16% to $4,071
**Summary:** Freightos' weekly update dated 8 December 2026 (Judah Levine, Head of Research) gives weekly changes of +20% for Asia–Mediterranean (FBX13) and +16% for Asia–N. Europe (FBX11), against −9% for Asia–USWC and −6% for Asia–USEC. It says Asia–Med rates "have climbed more than 50% since mid-November", with daily rates this week "past $7,000/FEU". It calls that level "about even with its peak season high in July and far above the $4,800/FEU peak hit in January ahead of Lunar New Year 2026". Asia–N. Europe is up more than 20% in two weeks to $4,071/FEU. Freightos says demand "has not picked up significantly just yet" and that the increases rest on blanked sailings and port congestion. Carriers expect pre-LNY demand to start early "even though about two thirds of capacity have already reverted back through the Suez Canal", with "more GRIs and PSSs slated for mid-month". Lunar New Year is "ten weeks away". The FBX landing page showed a "Current FBX" global reading of $3,491.40 when fetched on 13 Dec (undated on the page; last week $3,436.20).
**What changed vs Issue 004:** Asia–Med daily rate rose from "approaching $5,800" to "past $7,000". FBX11 rose from $3,522 to $4,071.
**Key figures:**
- FBX13 Asia→Med: +20% w/w; daily rates past $7,000/FEU; >50% since mid-November. Weekly average level: see Status
- FBX11 Asia→N. Europe: $4,071/FEU (+16%)
- Asia→USEC ~$8,500 (Container News table: $8,509, −6%); Asia→USWC $6,824 (−9%)
- Freightos: ~two-thirds of Asia–Europe capacity already back via Suez
- FBX global (landing page, undated): $3,491.40
**Date:** Update of 8 Dec 2026 (updated 9 Dec; republished by Container News 9 Dec)
**Sources:**
- Freightos, "Asia – Europe ocean rates climbing, while transpac cools – December 8, 2026 Update" (Judah Levine), https://www.freightos.com/freight-resources/asia-europe-ocean-rates-climbing-while-transpac-cools-december-8-2026-update/, 8 Dec 2026 [freightos-1208]
- Container News, "Freightos Weekly Update: Asia–Europe rates surge as Transpacific prices continue to ease", https://container-news.com/freightos-weekly-update-asia-europe-rates-surge-as-transpacific-prices-continue-to-ease/, 9 Dec 2026 [cn-freightos]
- FBX page: https://www.freightos.com/enterprise/terminal/freightos-baltic-index-global-container-pricing-index/ (fetched 13 Dec) [fbx]
**Quotes:**
- "Asia – Mediterranean rates have climbed more than 50% since mid-November to an average of $6,824/FEU last week, with daily rates this week past $7,000/FEU."
- "Though demand has not picked up significantly just yet, carriers have already succeeded in introducing rate increases on Asia – Europe trades, for now supported by blanked sailings and continuing challenges with port congestion."
- "carriers are expecting pre-LNY demand to kick in early again this year even though about two thirds of capacity have already reverted back through the Suez Canal."
**Why it matters for Egypt shippers:** Freightos is the highest of the three indices. On spot bookings, Asia–Med is effectively already at $7,000, before the 14–15 December PSS/FAK take effect. Freightos repeats that demand is not driving the rise, which supports last week's advice: buy short, avoid locking 2027 contracts at December peak levels.
**Status:** VERIFIED for the percentage changes, the daily ">$7,000" and FBX11 $4,071. PARTIAL for the weekly FBX13 level. The Freightos text gives "$6,824/FEU" for both the Asia–Med average and the Asia–USWC rate, so one is probably a duplication. Container News' table of the same update gives Asia–Med $6,663 and Asia–USWC $6,824. Quote the Med as "about $6,700–6,800 weekly average, daily above $7,000". FBX global is PARTIAL (undated on page).

---

## 4. Carrier pricing for the second half of December: MSC FE→East Med FAK $7,500/40' from 15 Dec (re-read); Maersk FE→Med PSS $2,000/40' from 14 Dec (re-read); CMA CGM South Asia→Med/North Africa FAK from 15 Dec; no 1 January 2027 Med FAK found yet
**Summary:**
- **MSC (Container News, 30 Nov; re-fetched this week):** FAK from all Far East ports from 15 December 2026, "until further notice, but no later than 31 December". Eastern Med: $5,600/20' and $7,500/40'. West Med and Adriatic: $5,800/$7,500. Black Sea $5,700/$7,700. North Africa: Algeria, Libya and Tunisia $7,500/$9,500; Casablanca $6,600/$8,300. North Europe $3,920/$5,600. The rates include December's Global Fuel Surcharge ($304/TEU) and ECA surcharge ($15/TEU Med). They exclude the Carbon Limitation Surcharge ($20/TEU) and the Carbon Review Surcharge ($133/TEU Med; $90 N. Europe). "Piracy Risk and Suez Canal surcharges apply as set out in MSC's separate 4 November advisory."
- **Maersk (Container News, 26 Nov; re-fetched):** Far East→Mediterranean PSS rises to $1,000/20' and $2,000/40'–45' from a Price Calculation Date of 14 December (currently $750/$1,500). North Europe rises to $750/$1,500. Syria: €925/€1,850. Origins cover China, Hong Kong, Japan, Korea, Taiwan and Southeast Asia.
- **CMA CGM South Asia→Europe/Med/North Africa FAK (Container News, 29 Nov; re-fetched):** from 15 December, the same rate for 20' and 40'. NW India→Med $4,700; SE India/Sri Lanka/Pakistan→Med $5,300; NW India→North Africa $5,700; SE India/Sri Lanka/Pakistan→North Africa $6,300.
- **The Loadstar (11 Dec):** says this week's WCI increases "were absent of any carrier price hikes", and attributes them to capacity constraints: CargoWise booking data show Asia–Europe demand in week 50 "at 122% of pro forma capacity". It says new FAK hikes and PSSs apply "from 16 December", citing MSC FAKs of "$5,800 per 40ft on Asia-North Europe, and $7,500 per 40ft on Asia-west Mediterranean", plus Maersk's 14 December PSS (see Status on the discrepancies). It expects the pre-peak to be short, "a maximum of six weeks", ending when Chinese New Year begins on 6 February.
**What changed vs Issue 004:** the MSC and Maersk mid-December figures were carried unverified last week; both notices were re-read this week and are confirmed as stated. The MSC 15 Dec East Med FAK ($7,500) now sits $1,254 above Xeneta's FE→Med average (derived; last week $1,452) and less than $500 above Freightos' daily rate (derived). The tariff and the market have almost met.
**Key figures:**
- MSC FE→East Med: $5,600/20', $7,500/40' (15–31 Dec); FE→North Africa (Alg/Lib/Tun) $9,500/40'
- Maersk FE→Med PSS: $2,000/40' from PCD 14 Dec (was $1,500)
- CMA CGM South Asia→Med $4,700–5,300; →North Africa $5,700–6,300 per container from 15 Dec
- MSC Carbon Review Surcharge, Med: $133/TEU (unchanged since Issue 003)
- Asia–Europe week 50 demand: 122% of pro forma capacity (CargoWise, via Loadstar)
**Date:** Notices of 26–30 Nov (effective 14–15 Dec); Loadstar 11 Dec 2026
**Sources:**
- Container News, "MSC raises Far East freight rates to Europe, North Africa and Black Sea", https://container-news.com/msc-raises-far-east-freight-rates-to-europe-north-africa-and-black-sea/, 30 Nov 2026 [cn-msc-fak]
- Container News, "Maersk raises Asia–Europe peak season surcharges", https://container-news.com/maersk-raises-asia-europe-peak-season-surcharges/, 26 Nov 2026 [cn-maersk-pss]
- Container News, "CMA CGM sets new FAK rates from South Asia to Europe and North Africa", https://container-news.com/cma-cgm-sets-new-fak-rates-from-south-asia-to-europe-and-north-africa/, 29 Nov 2026 [cn-cma-isc-med]
- The Loadstar, 11 Dec 2026 [loadstar-1211] (URL in Item 1)
**Quotes:**
- Container News (MSC): "The new rates will apply until further notice, but no later than 31 December."
- Container News (Maersk): "On the Mediterranean trade, the PSS will increase to US$1,000 for 20-foot containers and US$2,000 for 40-foot and 45-foot equipment."
- Loadstar: "The increases this week were absent of any carrier price hikes and may be explained by capacity constraints – according to booking data from TMS CargoWise, demand on the Asia-Europe trades in Week 50 was at 122% of pro forma capacity."
- Loadstar: "it will likely be a relatively short peak, a maximum of six weeks – the beginning of the Chinese New Year holiday on 6 February will mark a full stop."
**Why it matters for Egypt shippers:** Two prices change this week for Asia–Egypt cargo: Maersk's Med PSS (by Price Calculation Date 14 Dec) and MSC's East Med FAK (15 Dec). Loads confirmed before then keep the lower levels. MSC's FAK expires by 31 December, so a 1 January figure is due; no carrier's January Asia–Med tariff was found on a fetchable page this week (dropped list). Rockit should ask carriers now for January validity and for which Suez Canal and piracy surcharges apply to Egypt calls.
**Status:** VERIFIED for the MSC, Maersk and CMA CGM figures as reported by Container News (carrier sites msc.com, maersk.com and cma-cgm.com were refused or not reachable). The Loadstar's MSC figures differ from Container News: N. Europe $5,800 vs $5,600, and "from 16 December" vs "from 15 December". The two sources may describe different notices, so quote each with attribution and use the Container News table for the East Med. The Loadstar's "absent of any carrier price hikes" conflicts with Drewry's "carriers are pushing through FAK increases"; attribute both.

---

## 5. Suez traffic: Drewry counts a one-year record of 68 container ships in the week to 6 Dec (+162% y/y); ONE tells the SCA it intends to restore all services via the canal; Clarksons says more than 300 container ships are back on Red Sea routes
**Summary:**
- **Drewry Red Sea Diversion Tracker (8 Dec):** 68 containerships transited the Suez Canal in either direction in the week ended 6 December, "a one-year record" and +162% on the same week of 2025. The three-week average was 62 transits (+15% on the previous three weeks). Cape of Good Hope transits fell to 110 over the latest three weeks (−20%).
- **ONE–SCA (Container News, 10 Dec, citing Egypt's State Information Service):** SCA Chairman Adm. Ossama Rabiee met Tomohiro Hosaka, Managing Director of ONE Europe and Africa, in Ismailia. They "agreed on the gradual resumption" of ONE's Suez services. Hosaka "expressed the carrier's intention to fully restore its services through the Suez Canal". No timetable was disclosed.
- **Clarksons (via Bloomberg/gCaptain, 9 Dec):** "More than 300 containerships have returned to Red Sea routes."
- **SCA's own site:** suezcanal.gov.eg returned a Cloudflare block (HTTP 403) on every page this week, including pages that loaded last week. No SCA-issued transit or revenue figures for December could be read (dropped list).
**What changed vs Issue 004:** last week's SCA figures were monthly (November: 1,550 transits, $780m). This week's evidence is Drewry's weekly container count, which is new. The Drewry tracker was stale (17 Nov) last week and was updated on 8 Dec.
**Key figures:**
- Suez container transits, week to 6 Dec: 68 (+162% y/y; implies ~26 a year earlier, derived)
- 3-week average: 62 (+15%). Cape transits over 3 weeks: 110 (−20%)
- Clarksons: >300 containerships back on Red Sea routes
- Freightos: ~two-thirds of Asia–Europe capacity back via Suez (Item 3)
**Date:** Drewry 8 Dec; Container News 10 Dec; gCaptain/Bloomberg 9 Dec 2026
**Sources:**
- Drewry, "Red Sea Diversion Tracker - 08 Dec", https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/red-sea-diversion-tracker, 8 Dec 2026 [drewry-rsdt] (also republished by Hellenic Shipping News, 9 Dec)
- Container News, "ONE and Suez Canal Authority agree on gradual resumption of shipping services", https://container-news.com/one-and-suez-canal-authority-agree-on-gradual-resumption-of-shipping-services/, 10 Dec 2026 [cn-one-sca]
- gCaptain/Bloomberg, "Container Shipping Windfall Year Set to Give Way to Vessel Glut", https://gcaptain.com/container-shipping-windfall-year-set-to-give-way-to-vessel-glut/, 9 Dec 2026 [gc-glut]
**Quotes:**
- Drewry: "During the week ended 6 Dec, a one-year record total of 68 containerships transited the Suez Canal (in either direction), up 162% when compared with the number in the same week of 2025, as the momentum of carriers going back to the Suez route continues."
- Container News: "Rabiee underlined the SCA's readiness to accommodate the gradual return of ONE's shipping services, highlighting its preparedness to operate the waterway at full capacity."
- Container News: "No specific timetable for the full resumption of ONE's services or details of additional service rotations were disclosed."
**Why it matters for Egypt shippers:** Weekly container transits are now at a one-year high and still rising, which supports more Suez revenue in December and more mainline ships passing Port Said for transshipment and feeder links. The ONE commitment is Hosaka's stated intention; the dated plan is Premier Alliance's (Item 6).
**Status:** VERIFIED (Drewry primary; ONE–SCA meeting secondary via Container News/SIS; Clarksons figure via Bloomberg). No SCA primary page this week.

---

## 6. Suez return network: Premier Alliance FE4 returns from late January, completing its Far East–North Europe switch; Maersk says Gemini AE1/AE2/AE3 "complete the Suez transition"
**Summary:**
- **Premier Alliance FE4 (Container News via DynaLiners, 13 Dec):** FE4 will resume Suez transits in both directions "from late January 2027", after FE1, FP2 and FE3. This saves two ships on the loop. The rotation is unchanged (Shanghai – Busan – Rotterdam – Hamburg – Le Havre – Shanghai). "The FE4 represents the final service in the alliance's Far East–North Europe network scheduled to return to the Suez Canal route."
- **Gemini (Maersk Europe Market Update, December 2026, via Hellenic Shipping News, 8 Dec):** "AE1, AE2, and AE3 Gemini services will now sail via the Suez Canal instead of around the Cape of Good Hope. The announced changes to the three services complete the Suez transition for our Asia-Europe network". Maersk's Asia Pacific update (same date) says the moves happen "in phases" from December 2026 to mid-January 2027 and asks customers to confirm the routing of each shipment, because Suez and Cape sailings will have different transit times during the transition.
- **ONE:** intends to "fully restore" Suez services (Item 5).
**What changed vs Issue 004:** Premier FE4 was the only Premier Far East–Europe loop left off Suez last week; it now has a return date. Maersk's own customer update replaces Alphaliner as the source for Gemini's completion, and adds that the last switches run into mid-January.
**Key figures:**
- Premier FE4: Suez both ways from late Jan 2027; −2 ships
- Premier sequence: FE3 first Suez transit 5 Jan; FE4 late Jan; FP2 9 Feb (Issue 004 dates for FE3/FP2)
- Gemini AE1/AE2/AE3: phased Dec 2026 – mid-Jan 2027
**Date:** 8–13 Dec 2026
**Sources:**
- Container News, "Premier Alliance schedules FE4 return via Suez Canal", https://container-news.com/premier-alliance-schedules-fe4-return-via-suez-canal/, 13 Dec 2026 [cn-fe4]
- Hellenic Shipping News / Maersk, "Maersk Europe Market Update December 2026", https://www.hellenicshippingnews.com/maersk-europe-market-update-december-2026/, 8 Dec 2026 [maersk-eu-dec]
- Hellenic Shipping News / Maersk, "Maersk Asia Pacific Market Update December 2026", https://www.hellenicshippingnews.com/maersk-asia-pacific-market-update-december-2026/, 8 Dec 2026 [maersk-apac-dec]
**Quotes:**
- Container News: "The Premier Alliance is set to complete the return of its Far East–North Europe services to the Suez Canal route, with the FE4 service scheduled to resume transits in both directions from late January 2027, according to DynaLiners."
- Maersk: "From December 2026 to mid-January 2027, Maersk's AE2, AE3 and AE1 services will move to the Suez route in phases, as announced on 16 November. Routings remain subject to change."
**Why it matters for Egypt shippers:** By the end of January, both Gemini and Premier will route their whole Asia–North Europe networks via Suez. Ships freed by shorter rotations (two on FE4 alone) add effective capacity just after Lunar New Year, which supports a rate correction in late Q1. For cargo already booked, ask whether each sailing is a Suez or a Cape sailing; transit times differ by one to two weeks.
**Status:** VERIFIED as reported (DynaLiners via Container News; Maersk's own text via Hellenic Shipping News, since maersk.com was not reachable).

---

## 7. Lunar New Year blank sailings published: Maersk blanks AE1, AE3, AE15 and AE18 in week 6; Drewry 48 blanks (7%) in weeks 51–2; Gemini again lowest
**Summary:** Maersk has published its Far East–Europe blank sailings for Chinese New Year. All four are in week 6 of 2027: AE1 voyage 706W (ETD Shanghai 13 Feb), AE3 706W (Shanghai 9 Feb), AE15 706W (Qingdao 8 Feb) and AE18 706W (Shanghai 14 Feb). Maersk says "coverage plans" will be in place (Container News, 13 Dec). The Loadstar says Maersk and Hapag-Lloyd announced four Gemini Asia–Europe blankings in week 6 (8–14 Feb): two Asia–North Europe and two Asia–Mediterranean. Drewry's Cancelled Sailings Tracker (11 Dec) expects 48 blank sailings out of 737 planned on the main East–West trades in weeks 51–2 (14 Dec–17 Jan), a 7% rate. The transatlantic westbound accounts for 44%, the transpacific eastbound for 38% and Asia–North Europe/Med for 19%; 93% of sailings are expected to operate, and Gemini again has the lowest projected blank rate.
**What changed vs Issue 004:** Drewry's window moved one week, and blanks rose from 37 (5%) to 48 (7%). The Asia–N. Europe/Med share rose from 16% to 19%, about 9 sailings against 6 (derived). The first named CNY blankings are new.
**Key figures:**
- Maersk week 6 blanks: AE1, AE3, AE15, AE18 (ETDs 8–14 Feb 2027); per Loadstar, two of the four Gemini blanks are Asia–Med loops
- Drewry weeks 51–2: 48 of 737 (7%); TA WB 44%, TP EB 38%, Asia–N. Europe/Med 19% (~9 sailings, derived)
- Chinese New Year begins 6 Feb 2027 (Loadstar)
**Date:** 11–13 Dec 2026
**Sources:**
- Container News, "Maersk announces blank sailings on Far East Asia to Europe services", https://container-news.com/maersk-announces-blank-sailings-on-far-east-asia-to-europe-services/, 13 Dec 2026 [cn-maersk-blanks]
- The Loadstar, 11 Dec 2026 [loadstar-1211]
- Drewry, Cancelled Sailings Tracker - 11 Dec [drewry-cst]
**Quotes:**
- Container News: "All four fall in week 6 of 2027."
- Loadstar: "Gemini partners Maersk and Hapag-Lloyd today announced four Asia-Europe sailings in Week 6 next year (8-14 February) would be blanked: two Asia-North Europe; and two Asia-Mediterranean loops."
- Drewry: "48 blank sailings are likely across major East–West trades between week 51 (14–20 December) and week 2 (11–17 January) of the 737 planned sailings, representing a 7% cancellation rate."
**Why it matters for Egypt shippers:** Asia–Med capacity will be cut in the CNY week (8–14 Feb). Egyptian importers needing goods for Ramadan 2027 should load in January and avoid the last pre-CNY sailings, which will be the fullest and most expensive. Container News does not say which of the four Maersk loops are the Med ones; confirm with the carrier.
**Status:** VERIFIED.

---

## 8. Capacity glut ahead: Sea-Intelligence says Asia–Med deployment in Dec/Jan is "more than double" its 14-year average; Clarksons sees 9.6% fleet growth in 2027
**Summary:**
- **Sea-Intelligence (Sunday Spotlight issue 794, via Container News, 10 Dec):** combined transpacific and Asia–Europe deployed capacity is scheduled at 1.31m TEU/week in December 2026 (+30.2% y/y) and 1.28m in January 2027 (+21.3%). Every lane is above its 2012–2025 range. Asia–Med shows "the sharpest deviation": +39.2% y/y in December and +34.5% in January, 65.6% above its previous January maximum. In both months it stands 103.6% and 103.4% above its 14-year monthly averages. Asia–North Europe is +19.5% in December and +5.5% in January. Sea-Intelligence: "Whether shipping lines execute these schedules in full will become clear over the coming weeks."
- **Clarksons / analysts (Bloomberg via gCaptain, 9 Dec):** the global container fleet is expected to grow 9.6% in 2027, "more than double this year's pace", against ~3.2% GDP growth (Bloomberg survey). DNB Carnegie's Jorgen Lian: "probably the worst fundamentally oversupplied shipping market that has probably ever been seen." JPMorgan's Alexia Dogani: "Rates are going to unwind very quickly, once operational inefficiencies clear." Wan Hai counters that "effective deployed capacity remains constrained".
- **Orders and deliveries:** OOCL has lined up 27 ships: twelve 11,900 TEU newbuilds at $140.5m each for delivery Q3 2029–Q4 2030, plus four 3,000 TEU ships on 15-year charters. Cosco has 165 ships (2m TEU) on order against its 3.73m TEU fleet. CMA CGM took delivery of the 24,212 TEU *CMA CGM Luxembourg* for FAL3/NEU5 (The Loadstar, 11 Dec).
- **Sogese (Italian forwarder, 10 Dec):** expects Med pricing pressure "to ease gradually in 2027" as Suez returns and about 3.5m TEU of new ships arrive.
**Key figures:**
- Asia–Med scheduled capacity: +39.2% y/y (Dec), +34.5% (Jan); ~2× the 14-year average
- Fleet growth 2027: 9.6% (Clarksons)
- OOCL: 12 × 11,900 TEU at $140.5m each, plus 4 × 3,000 TEU on charter; Cosco orderbook 2m TEU
**Date:** 9–11 Dec 2026
**Sources:**
- Container News, "Sea-Intelligence: East-West Capacity Breaks Historical Ceilings", https://container-news.com/sea-intelligence-east-west-capacity-breaks-historical-ceilings/, 10 Dec 2026 [cn-si-capacity]
- gCaptain/Bloomberg [gc-glut] (URL in Item 5)
- The Loadstar, "Wave of new tonnage hits the water as liners boost capacity", https://theloadstar.com/wave-of-new-tonnage-hits-the-water-as-liners-boost-capacity/, 11 Dec 2026 [loadstar-tonnage]
- Hellenic Shipping News / Sogese, "Italian importers face high shipping costs into 2027 even as more ships arrive, Sogese says", https://www.hellenicshippingnews.com/italian-importers-face-high-shipping-costs-into-2027-even-as-more-ships-arrive-sogese-says/, 10 Dec 2026 [sogese]
**Quotes:**
- Sea-Intelligence: "Asia‑Mediterranean (MED) exhibits the sharpest deviation, up 39.2% Y/Y in December and up 34.5% Y/Y in January (65.6% above its prior January maximum)."
- Bloomberg: "The global container fleet is expected to expand 9.6% in 2027, more than double this year's pace, as ships ordered in recent years are delivered, according to shipping services provider Clarksons."
**Why it matters for Egypt shippers:** Asia–Med rates are near 2026 highs while scheduled Asia–Med capacity is at a record. That gap usually closes after the peak. It is the strongest argument this week for short-term or index-linked Asia–Egypt contracts for 2027 rather than fixed annual rates set in December.
**Status:** VERIFIED as reported (Sea-Intelligence via Container News, since sea-intelligence.com was refused in earlier weeks; Clarksons via Bloomberg). Scheduled capacity is not executed capacity: blank sailings (Item 7) will remove some of it.

---

## 9. Congestion and service quality: winter weather and UK/Ireland backlogs (Maersk); Southern European gateways under "localised pressure"; Hormuz now in Drewry's risk list
**Summary:** Maersk's December Europe update says winter weather in the Bay of Biscay and North Atlantic "is placing renewed pressure on vessel schedules approaching North Europe". When delayed ships miss their windows, berth availability becomes "more difficult to recover". Congestion across the UK and Ireland network, rail disruption and high inland storage use mean "it will take time for normal network fluidity to return". "Localised pressure also remains possible at some German and Southern European gateways" (berth windows, productivity, labour, yard density). Xeneta's reliability data (Item 2) show FE→N. Europe on-time performance at 6.4% in December. Sogese, using Kuehne+Nagel data via Everstream, puts the average vessel wait at Genoa at about 1.13 days on 26 November, "not ... a significant vessel queue". Sogese says Med rates have risen "without a corresponding deterioration in Genoa's reported vessel waiting times". Hapag-Lloyd warned of rail delays between Zaragoza and the ports of Valencia and Barcelona (Container News headline, 8 Dec; article not read).
**What changed vs Issue 004:** last week's congestion items were Liverpool and Rijeka. This week Maersk adds weather and UK/Ireland backlogs, and Drewry adds Hormuz to its risk list.
**Key figures:**
- FE→N. Europe on-time: 6.4% (Dec to date); average delay 6.6 days (Xeneta)
- Genoa average vessel wait ~1.13 days (26 Nov; K+N via Everstream, via Sogese)
- EU Deforestation Regulation applies from 30 Dec 2026 for large and medium operators (Maersk)
**Date:** 8–11 Dec 2026
**Sources:** [maersk-eu-dec] (URL in Item 6); [xeneta-1211]; [sogese] (URL in Item 8)
**Quotes:**
- Maersk: "Given the increasing likelihood of weather-related disruption during the winter months, customers are encouraged to build additional flexibility into their supply chain planning and allow sufficient buffer for potential delays."
- Maersk: "Localised pressure also remains possible at some German and Southern European gateways due to a mix of berth-window constraints, terminal productivity, labour availability, yard density, and seasonal conditions."
- Sogese: "We are also seeing a substantial increase in freight rates into the Mediterranean without a corresponding deterioration in Genoa's reported vessel waiting times"
**Why it matters for Egypt shippers:** Egyptian exporters to Europe, especially perishables to the UK and North Europe, face winter schedule slippage and slow UK/Ireland inland clearance. Book with buffer time and check cold-chain plug availability at destination. The EUDR date (30 Dec) matters for Egyptian exporters of covered goods (e.g. wood products and coffee/cocoa re-exports): confirm traceability data with EU buyers now.
**Status:** VERIFIED for Maersk, Xeneta and Sogese statements as published. The Genoa wait time is third-hand (K+N → Everstream → Sogese) and dated 26 Nov (PARTIAL on that point). The Hapag-Lloyd rail headline was not read in full.

---

## 10. Red Sea / Bab el-Mandeb: no new verified attack on merchant shipping; Egypt's Sidi Kerir terminal resumes Saudi crude loadings after a 10-day halt; UN agencies condemn attacks in Red Sea and Hormuz
**Summary:**
- **No new incident verified:** no Red Sea or Bab el-Mandeb attack on a merchant ship dated 7–13 December was found on any fetched page. gCaptain's WordPress search for "Houthi", "Red Sea" and "Yemen" from 5 Dec returned only the Sidi Kerir story below. The Houthi threat against Saudi Red Sea ports (29 Nov, Issue 003/004) is not reported as withdrawn or acted on.
- **Sidi Kerir (Egypt, SUMED terminal on the Mediterranean; Bloomberg via gCaptain, 11 Dec):** tankers resumed loading Saudi crude at Sidi Kerir, idle since 30 November. About 18 empty tankers had been anchored nearby. One tanker completed loading on Thursday 10 Dec (≈700,000 bbl bound for Trieste), and three more, including two VLCCs, were moored on Friday. Bloomberg says the terminal became more important "after Houthi rebels in Yemen began threatening ships hauling Saudi oil through the southern Red Sea". Bloomberg gives no reason for the halt, and Saudi Aramco did not comment.
- **UN joint statement (9 Dec, via gCaptain):** IMO Secretary-General Arsenio Dominguez, ILO Director-General Gilbert F. Houngbo and UN High Commissioner for Human Rights Volker Türk "condemned attacks on civilian merchant vessels in the Strait of Hormuz, Red Sea and Black Sea".
- ***Marsa Virgo* (Gulf of Aden piracy, Issue 004):** the ship manager, Petra Shipping Services, issued a statement via Container News (7 Dec) confirming ship and crew are safe; no new facts on the incident.
**What changed vs Issue 004:** still no new verified Houthi strike. New this week: the Sidi Kerir halt and restart, an Egyptian energy-logistics signal linked by Bloomberg to the Houthi threat against Saudi shipping.
**Key figures:**
- Sidi Kerir: no crude loadings 30 Nov – 10 Dec; ~18 tankers waiting; first cargo ~700,000 bbl to Trieste
**Date:** 7–11 Dec 2026
**Sources:**
- gCaptain/Bloomberg, "Oil Loading Resumes at Key Mediterranean Port for Saudi Crude", https://gcaptain.com/oil-loading-resumes-at-key-mediterranean-port-for-saudi-crude/, 11 Dec 2026 [gc-sidikerir]
- gCaptain, "UN Leaders Urge Protection for Seafarers Facing Attacks—and Job Retaliation", https://gcaptain.com/un-leaders-urge-protection-for-seafarers-facing-attacks-and-job-retaliation/, 10 Dec 2026 [gc-un]
- Container News, "Official statement on the Marsa Virgo security incident", https://container-news.com/official-statement-on-the-marsa-virgo-security-incident/, 7 Dec 2026 [cn-marsa-virgo]
**Quotes:**
- Bloomberg: "Oil tankers resumed loading crude at Egypt's Sidi Kerir oil terminal on the Mediterranean, a key port for shipments of Saudi crude to Europe and the Americas that's been idle since the end of November."
- Bloomberg: "Until Thursday, there had been no crude loadings from Sidi Kerir since Nov. 30 and about 18 empty tankers were anchored near the terminal, the tracking data showed."
- UN officials: "Seafarers must not be targeted"
**Why it matters for Egypt shippers:** Container lines are returning to Suez because Bab el-Mandeb is open to most container traffic. The Saudi-linked risk the Houthis declared is real enough that Saudi crude is being routed through Egypt's SUMED/Sidi Kerir corridor. Keep war-risk and deviation clauses for Jeddah-routed cargo (many new Egypt–Jeddah services, Item 12).
**Status:** PARTIAL. No incidents found, but UKMTO (ukmto.org), Splash article pages and Lloyd's List were not reachable, so small incidents may be missing. The reason for the Sidi Kerir halt is not stated by Bloomberg; do not attribute it to the Houthis.

---

## 11. Hormuz and Gulf of Oman: JMIC raises Gulf of Oman threat to SUBSTANTIAL after attacks off Fujairah, Dibba and Khor Fakkan; Qatari LNG carrier set on fire; US asks for more transits but offers no extra protection; Iran announces Hormuz ban for ships calling at Israel
**Summary:**
- **Attacks (gCaptain, 7 Dec):** six tankers were attacked in four days (Fri 4 – Mon 7 Dec). Five were attacked Friday–Sunday "around the anchorages off Fujairah, Dibba and Khor Fakkan", including the Indian-flagged *Desh Viraat* (fire, crew safe). Industry reports name the Liberian-flagged *Nave Andromeda*, with "one seafarer reportedly killed" (not independently confirmed by gCaptain). On Monday 7 Dec a tanker was hit in the Strait (UKMTO). Late on 7 Dec a Qatar Gas Transport Company LNG carrier was struck about 17 km northeast of Khasab and caught fire. Qatar's foreign ministry called it "a serious escalation"; gCaptain says the strikes since Friday total seven tankers. Bloomberg says Ras Laffan was loading about two cargoes a day this month, roughly two-thirds of pre-war levels (Kpler).
- **Threat levels:** JMIC raised the Gulf of Oman to SUBSTANTIAL on 6 Dec, "citing six Iranian attacks in the region over the preceding two weeks". The Strait of Hormuz remains SEVERE.
- **US position:** CENTCOM says about 4,500 commercial vessels have transited under US protection "in recent months", without giving the period. US-assisted transits ran at about 33/day on 3–5 Dec (34/day the previous four days; NCAGS via JMIC). The US has redirected 166 vessels since July and disabled seven blockade runners, including the LPG carrier *Fogas* on 6 Dec. At a CENTCOM forum in London (9–10 Dec), Reuters' four sources say US officials "pressed shipping companies and oil traders to increase traffic … but offered no additional military support". One source cited a 96% rate of ships leaving the Gulf without being hit as the US measure of success.
- **Workarounds shifting:** ship-to-ship transfers are moving from Fujairah/Khor Fakkan towards Oman's Shinas and Sohar (Bloomberg satellite analysis, 10 Dec). CMA CGM's CIMEX3 swaps Fujairah for Khor Fakkan (Container News, 12 Dec).
- **Tally:** Dominguez told the UN Security Council (3 Dec) that 150 attacks in the Gulf and Hormuz had killed 26 seafarers as of 2 December, and that about 40 ships with nearly 600 seafarers had been abandoned in the Gulf since March.
- **Iran (claim, partial):** Splash reports (RSS excerpt, 11 Dec) that Iran's Persian Gulf Strait Authority announced that "any vessel calling at an Israeli port from January 1 will be barred from transiting the strategic waterway for two years".
**What changed vs Issue 004:** attacks moved into the Gulf of Oman anchorages at scale (JMIC upgrade). The second LNG carrier hit in a week. The US sought more transits without more protection. The PGSA Israel-call ban is new.
**Key figures:**
- 7 tankers attacked 4–7 Dec (gCaptain); 1 reported death (*Nave Andromeda*, unconfirmed)
- JMIC: Gulf of Oman SUBSTANTIAL (raised 6 Dec); Strait SEVERE
- US-assisted transits ~33/day (3–5 Dec); ~4,500 total (CENTCOM, period unspecified); 166 redirected, 7 disabled
- IMO (as of 2 Dec): 150 attacks, 26 seafarer deaths; ~40 ships abandoned
- STS pairs off Fujairah/Khor Fakkan 5.7 → 5.3 (14-day average); Shinas 1.3 → 1.7
**Date:** 6–11 Dec 2026
**Sources:**
- gCaptain, "Six Tankers Attacked in Four Days as U.S. Disables Blockade Runner and Loses F-16 Near Hormuz", https://gcaptain.com/six-tankers-attacked-in-four-days-as-u-s-disables-blockade-runner-and-loses-f-16-near-hormuz/, 7 Dec 2026 [gc-six-tankers]
- gCaptain, "LNG Tanker Ablaze After Projectile Strike in Strait of Hormuz", https://gcaptain.com/lng-tanker-ablaze-after-projectile-strike-in-strait-of-hormuz/, 7 Dec 2026; and gCaptain/Bloomberg, "Qatari LNG Tanker Attack Threatens Recovery in Exports", https://gcaptain.com/qatari-lng-tanker-attack-threatens-recovery-in-exports/, 8 Dec 2026 [gc-lng]
- gCaptain, "CENTCOM Says 4,500 Ships Have Transited Hormuz Under U.S. Military Protection", https://gcaptain.com/centcom-says-4500-ships-have-transited-hormuz-under-u-s-military-protection/, 9 Dec 2026 [gc-centcom-4500]
- gCaptain/Reuters, "U.S. Presses for More Hormuz Transits But Offers No Additional Military Support, Sources Say", https://gcaptain.com/u-s-presses-for-more-hormuz-transits-but-offers-no-additional-military-support-sources-say/, 10 Dec 2026 [gc-us-forum]
- gCaptain/Bloomberg, "Oil Tanker Shuttling Shifts Toward Oman as Fujairah Risks Mount", https://gcaptain.com/oil-tanker-shuttling-shifts-toward-oman-as-fujairah-risks-mount/, 10 Dec 2026 [gc-sts]
- gCaptain [gc-un] (UN Security Council figures; URL in Item 10)
- Container News, "CMA CGM restores Khor Fakkan call on CIMEX3 service", https://container-news.com/cma-cgm-restores-khor-fakkan-call-on-cimex3-service/, 12 Dec 2026 [cn-cimex3]
- Splash247 RSS feed, "Iran threatens two-year Hormuz ban for ships calling at Israel", https://splash247.com/iran-threatens-two-year-hormuz-ban-for-ships-calling-at-israel/, 11 Dec 2026 (feed excerpt only; article page Cloudflare-blocked) [splash-pgsa]
**Quotes:**
- gCaptain: "The Joint Maritime Information Center (JMIC) on Sunday raised its maritime threat assessment for the Gulf of Oman to SUBSTANTIAL, citing six Iranian attacks in the region over the preceding two weeks."
- Qatar foreign ministry (via Bloomberg): "This attack represents a serious escalation and reflects a reckless approach that runs counter to the principles of good neighborliness and undermines efforts to de-escalate tensions"
- Reuters: "US officials pressed shipping companies and oil traders to increase traffic through the Strait of Hormuz at a meeting this week, but offered no additional military support despite the security risks, said four people familiar with the talks."
- Marisks CEO Dimitris Maniatis (via Reuters): "Asking shipowners to be bold is not a maritime security strategy"
- Splash (RSS): "announcing that any vessel calling at an Israeli port from January 1 will be barred from transiting the strategic waterway for two years."
**Why it matters for Egypt shippers:** For Egypt–Gulf cargo, the Gulf of Oman ports this desk pointed to as workarounds (Fujairah, Khor Fakkan) are now under attack too. Oman's Sohar is becoming the fallback. Expect higher war-risk premiums and surcharges on all UAE east-coast calls. The PGSA rule, if enforced, would push carriers to separate their Israel-calling East Med loops from ships that also serve the Gulf. That could change East Med network design (and Port Said/Damietta transshipment patterns) from January.
**Status:** VERIFIED for UKMTO, JMIC, CENTCOM, Qatar foreign ministry and IMO figures as reported by gCaptain/Reuters/Bloomberg (ukmto.org not fetched). The *Nave Andromeda* death is UNCONFIRMED. Attribution of attacks to Iran is JMIC's ("Iranian attacks"); no party claimed the LNG strike. The PGSA ban is PARTIAL: it is an Iranian announcement, read only in a Splash RSS excerpt.

---

## 12. Egypt ports and services: Al-Sisi opens upgraded Ain Sokhna; ONE to link Syria via a Damietta feeder to MD1; more Red Sea services calling Sokhna and Jeddah; Alexandria–Beirut port MoU drafted
**Summary:**
- **Ain Sokhna inauguration (Daily News Egypt, 7 Dec):** President Al-Sisi inaugurated the upgraded port on Monday 7 December and said Egypt has invested more than EGP 2trn in transport infrastructure. He toured the Red Sea Container Terminal, was briefed on the new rail link to the high-speed electric railway, and met executives of Hutchison Ports, COSCO and CMA CGM. Two vessels, *Wadi El-Nil* and *Wadi El-Qamar*, joined the national fleet. He put Suez Canal traffic at "approximately 23,000 to 24,000 vessels" a year and pointed to ship services and maintenance as an investment opportunity.
- **ONE Damietta–Latakia feeder (Container News via DynaLiners, 12 Dec):** "From early February 2027, ONE will extend its network to Syria through a feeder connection between Damietta in Egypt and Latakia", linking Syrian cargo to Premier Alliance's Far East–Med MD1 service through Damietta. The feeder operator has not been disclosed.
- **Far East–Red Sea joint service (Container News, 6 Dec):** Heung-A and Sinokor join ONE as slot charterers (code SRX) on a weekly loop: eight ships averaging ~7,000 TEU (X-Press Feeders 4, T.S. Lines 3, RCL 1), rotation Shanghai – Ningbo – Nansha – Jeddah – Sokhna – Shanghai. ONE markets it as RCS. Container News' analysis (9 Dec) warns that "six companies marketing the same service do not offer six independent operational alternatives".
- **India–Red Sea:** ESL IRC3, 3 × 4,500 TEU, weekly, Nhava Sheva – Mundra – Jeddah, no start date (9 Dec). Maersk's "Blue Nile", Nhava Sheva/Mundra – Jeddah weekly from January: first vessel *GSL Melina* sails Nhava Sheva 6 Jan and Jeddah 17 Jan (7 Dec). Neither calls Egypt.
- **Alexandria:** the Alexandria Port Authority reviewed a draft MoU with the Port of Beirut, covering exchange of expertise and the Med "green maritime corridors" initiative (founders: Alexandria, Beirut, Marseille, Algeciras) (10 Dec). Arkas' Med Africa Service (seven ~1,600 TEU ships, every 10 days) starts and ends at Alexandria; from mid-December Casablanca replaces Valencia southbound (13 Dec).
- **East Med neighbours:** Arkas launches a weekly Greece–Algeria Service (Piraeus – Valencia – Algiers, 2 × 1,500 TEU, Evergreen slot charter as NAFR) in early January 2027 (12 Dec).
**What changed vs Issue 004:** last week's Egypt–Jeddah capacity build-up (COSCO, Folk/Yang Ming/Arkas, CU Lines) now adds a 7,000 TEU-class China–Jeddah–Sokhna loop with six marketers. ONE's Damietta–Syria feeder and the Sokhna inauguration are new.
**Key figures:**
- Sokhna: EGP 2trn+ national transport investment (Al-Sisi); rail link to high-speed network
- ONE: Damietta–Latakia feeder from early Feb 2027, connecting to MD1
- SRX/RCS/CRX/RSE/RCR02: 8 × ~7,000 TEU weekly China–Jeddah–Sokhna; ~56,000 TEU nominal across the loop (Container News)
- Arkas MAS: Alexandria-based, 7 × ~1,600 TEU, 10-day frequency
**Date:** 6–13 Dec 2026
**Sources:**
- Daily News Egypt, "Al-Sisi inaugurates upgraded Sokhna Port as Egypt invests EGP 2trn in transport infrastructure", https://dailynewsegypt.com/2026/12/07/al-sisi-inaugurates-upgraded-sokhna-port-as-egypt-invests-egp-2trn-in-transport-infrastructure/, 7 Dec 2026 [dne-sokhna]
- Container News, "ONE extends network to Syria and consolidates Korea–Japan services", https://container-news.com/one-extends-network-to-syria-and-consolidates-korea-japan-services/, 12 Dec 2026 [cn-one-syria]
- Container News, "Heung-A and Sinokor to take slots on weekly Far East–Red Sea service", https://container-news.com/heung-a-and-sinokor-to-take-slots-on-weekly-far-east-red-sea-service/, 6 Dec 2026 [cn-srx]
- Container News, "Beyond Suez: How container carriers are reshaping the Red Sea market", https://container-news.com/beyond-suez-how-container-carriers-are-reshaping-the-red-sea-market/, 9 Dec 2026 [cn-beyond-suez]
- Container News, "Emirates Shipping Line expands India–Red Sea network with IRC3 service", https://container-news.com/emirates-shipping-line-expands-india-red-sea-network-with-irc3-service/, 9 Dec 2026 [cn-irc3]
- Container News, "Maersk to launch weekly Blue Nile service between India and Saudi Arabia", https://container-news.com/maersk-to-launch-weekly-blue-nile-service-between-india-and-saudi-arabia/, 7 Dec 2026 [cn-blue-nile]
- Container News, "Alexandria port discuss maritime and trade cooperation with the port of Beirut", https://container-news.com/alexandria-port-discuss-maritime-and-trade-cooperation-with-the-port-of-beirut/, 10 Dec 2026 [cn-alex-beirut]
- Container News, "Arkas revises Med Africa Service with southbound Casablanca call", https://container-news.com/arkas-revises-med-africa-service-with-southbound-casablanca-call/, 13 Dec 2026 [cn-arkas-mas]
- Container News, "Arkas to launch Greece–Algeria service and reduce SAS frequency", https://container-news.com/arkas-to-launch-greece-algeria-service-and-reduce-sas-frequency/, 12 Dec 2026 [cn-arkas-gas]
**Quotes:**
- Daily News Egypt: "The president stressed that the development of Ain Sokhna Port was not the final stage of Egypt's maritime expansion plans, highlighting investment opportunities in providing services and maintenance to the approximately 23,000 to 24,000 vessels passing through the Suez Canal shipping route."
- Container News: "The connection will link Syrian cargo to the Premier Alliance's Far East–Mediterranean MD1 service through Damietta."
- Container News analysis: "Booking cargo through two different carriers offers limited protection against disruption if both use the same vessel."
**Why it matters for Egypt shippers:** Sokhna's new rail link and terminal capacity strengthen the Red Sea gateway for Cairo-bound imports. The ONE feeder makes Damietta a transshipment point for Syria, adding feeder slots and possibly new Damietta–Levant options for Egyptian exporters. When splitting Asia–Sokhna bookings across carriers for resilience, check that they are not on the same physical ship.
**Status:** VERIFIED as reported (Daily News Egypt for Sokhna; DynaLiners via Container News for services). Note: Al-Sisi's "23,000 to 24,000 vessels" figure is his statement and is not reconciled with SCA monthly counts.

---

## 13. Bunkers: Global 20 Ports VLSFO $789.00 (−$29 w/w); Fujairah $783.00; Singapore $780.50; Brent $84.54
**Summary:** Ship & Bunker's Global 20 Ports Average for VLSFO was $789.00/t on 11 December 2026, down from $818.00 on 4 December (Issue 004). This is the lowest point in the page's 14 Sep–11 Dec range. Fujairah VLSFO was $783.00 (4 Dec: $799.50), Singapore $780.50 ($838.00), Rotterdam $629.50 ($655.00) and Piraeus $742.50 ($775.00). Global 20 MGO was $1,213.50 ($1,291.50). Brent was $84.54/bbl (4 Dec: $91.47); EU allowances (EUA) €81.46.
**What changed vs Issue 004:** a fourth weekly fall, and the largest this month: Singapore −$57.50, Global 20 −$29.00 (derived). Singapore is now cheaper than Fujairah.
**Key figures (11 Dec 2026, USD/t; change vs 4 Dec derived from Issue 004):**
- Global 20 Ports: VLSFO $789.00 (−29.00); HSFO $625.00; MGO $1,213.50 (−78.00)
- Fujairah VLSFO $783.00 (−16.50); MGO $1,344.00
- Singapore VLSFO $780.50 (−57.50). Rotterdam $629.50 (−25.50). Piraeus $742.50 (−32.50). Gibraltar $692.00
- Brent $84.54/bbl (−6.93); WTI $76.95; EUA €81.46
**Date:** Prices of 11 Dec 2026 (page fetched 13 Dec)
**Source:** Ship & Bunker, Prices page, https://shipandbunker.com/prices (values dated "Dec 11") [sab]
**Quotes:**
- S&B: "Global 20 Ports VLSFO Dec 11 $789.00/mt -18.50" (change against the previous trading day)
- S&B: "Brent Dec 11 $84.54/bbl -5.64"
**Why it matters for Egypt shippers:** Fuel is down about $30/t in a week and $120/t since mid-November (MABUX $911 on 1 Nov, Issue 004; derived), while freight is at 2026 highs. Q1 2027 bunker surcharges (ONE from 1 Jan; MSC's monthly Global Fuel Surcharge) should fall. Ask carriers to show the fuel index used and check that the fall is passed through.
**Status:** VERIFIED. Piraeus is listed in the page's EMEA key-port table with the other 11 Dec rows; its own date stamp was not separately visible (minor).

---

## 14. EU ETS review: European Parliament ENVI committee adopts its report (7 Dec) widening transshipment relief; EU ports and T&E warn it favours hub-and-spoke routings
**Summary:** FEPORT and co-signatories (via Hellenic Shipping News, 11 Dec) say the European Parliament's ENVI Committee adopted its report on the ETS revision on 7 December. The report accepts the Commission's approach of expanding the list of "neighbouring container transhipment ports", calls at which do not count as an ETS "port of call". It also proposes a wider "transhipment factor" with five fixed bands, under which a call could be fully exempt "once more than 60% of unloaded containers qualify as transhipment". The ports and T&E oppose the bands, saying they would exempt EU-bound transshipment and "incentivise shipping companies to replace direct services with hub-and-spoke connections".
**Key figures:**
- ENVI report adopted 7 Dec 2026; full exemption above 60% transshipment share (ENVI amendment, as described by FEPORT)
**Date:** 11 Dec 2026
**Source:** Hellenic Shipping News / FEPORT, "ETS Review: Port and maritime logistics sector stakeholders and NGO T&E call for meaningful action to prevent relay transhipment relocation…", https://www.hellenicshippingnews.com/ets-review-port-and-maritime-logistics-sector-stakeholders-and-ngo-te-call-for-meaningful-action-to-prevent-relay-transhipment-relocation-maintain-the-environmental-integrity-of-eu-ets-and-preserve/, 11 Dec 2026 [feport-ets]
**Quotes:**
- "On December 7, the ENVI Committee of the European Parliament adopted its report on the ETS revision. The text acknowledges the risk that ports face: shipping lines could relocate certain activities to non-EU ports to avoid ETS exposure."
- "This could incentivise shipping companies to replace direct services with hub-and-spoke connections, reducing direct maritime connectivity for European ports"
**Why it matters for Egypt shippers:** Port Said is a non-EU Med transshipment hub competing with EU hubs such as Piraeus, Gioia Tauro and Valencia, so the ETS rules on transshipment affect where carriers relay cargo and what EU-ETS surcharges appear on Egypt–EU bills. This is a committee position, not law. The plenary and Council stages follow, and no change applies to bills yet.
**Status:** VERIFIED as FEPORT's description of the ENVI text (the Parliament's own document was not fetched). Background, not re-verified this week: the existing EU list of neighbouring container transshipment ports is understood to include East Port Said. Check before publishing that claim.

---

## Additional verified context (short)
- **Chinese and NYSHEX indices (4 Dec, reported 7 Dec):** SCFI 3,606.44 (+1.03%); CCFI 1,885.80 (−1.10%); NCFI 2,476.18 (−0.61%). NYFI Asia–N. Europe 3,007.86 (−1.35%), Asia–USWC 6,917.62 (−4.69%), Asia–USEC 7,894.58 (−5.29%). This closes last week's gap (4 Dec SCFI). The 11 Dec SCFI was not found on a fetchable page. https://container-news.com/container-freight-rates-rebound-as-asia-europe-spot-rates-surge/, 7 Dec 2026 [cn-indices]
- **Black Sea:** Splash (RSS excerpt, 11 Dec) reports that Putin "threatened to extend the maritime war with Ukraine across the globe", warning of retaliation against shipping "as far away as the Far East" if attacks on Russian shipping outside the Black Sea continue. Dominguez (UNSC, 3 Dec) put Black Sea/Azov attacks since July at more than 170, with at least 53 seafarers dead (gCaptain [gc-un]). Relevant to Egypt's Black Sea grain and Novorossiysk/Constanta links. Claim and threat only. [splash-putin] https://splash247.com/putin-threatens-to-take-maritime-war-global/
- **Panama Canal:** Neopanamax maximum draft cut from 50 ft to 49 ft from 27 December, daily transits held at 34 (Freightos [freightos-1208]). Context only for Egypt.
- **C.H. Robinson December Edge Report (via Container News, 8 Dec):** expects returning Suez services to "release vessels for deployment elsewhere, potentially increasing available capacity in 2027". https://container-news.com/c-h-robinson-highlights-freight-capacity-shifts-and-trade-uncertainty-heading-into-2027/
- **Carrier earnings (Bloomberg via gCaptain [gc-glut]):** Hapag-Lloyd's Q3 net income rose more than sixfold year on year; Maersk's profit tripled. SCFI is up 119% since January.
- **Not changed from Issue 004:** CMA CGM Asia→N. Europe PSS $800/TEU (14 Dec); ONE Q1 2027 bunker surcharge (1 Jan); FMC v MSC/ZIM (responses due 2 Feb 2027); Section 301 hearings from 25 Jan. No updates found.

---

## Key dates next 8 weeks (verified)
- **14 Dec:** Maersk FE→Med PSS $1,000/$2,000 (PCD) [cn-maersk-pss]. CMA CGM Asia→N. Europe PSS $800/TEU (Issue 004)
- **14–18 Dec:** IMO Maritime Safety Committee, MSC 112 [imo-cal, fetched 13 Dec]
- **15 Dec:** MSC FE→East Med FAK $5,600/$7,500 (to 31 Dec at the latest) [cn-msc-fak]. CMA CGM South Asia→Med/North Africa FAK [cn-cma-isc-med]. (Loadstar dates the MSC hikes "from 16 December" [loadstar-1211])
- **Mid-Dec:** Arkas MAS adds southbound Casablanca (Alexandria-based loop) [cn-arkas-mas]
- **23 Dec:** *HMM Dublin* leaves Hamburg, first Premier FE3 Suez sailing (Issue 004)
- **27 Dec:** Panama Canal Neopanamax draft cut to 49 ft [freightos-1208]
- **30 Dec:** EU Deforestation Regulation applies to large and medium operators [maersk-eu-dec]
- **31 Dec:** MSC mid-December FAK expires at the latest [cn-msc-fak]
- **1 Jan 2027:** Iran PGSA ban on Hormuz transit for ships calling at Israel takes effect, as announced (claim) [splash-pgsa]. ONE Q1 bunker surcharge (Issue 004)
- **Early Jan 2027:** Arkas Greece–Algeria Service (Piraeus) starts [cn-arkas-gas]
- **5 Jan:** Premier FE3 first southbound Suez transit (Issue 004). **6 Jan:** Maersk Blue Nile first sailing, Nhava Sheva [cn-blue-nile]
- **Mid-Jan:** Gemini AE1/AE2/AE3 phased Suez switch complete [maersk-apac-dec]
- **Late Jan 2027:** Premier FE4 returns via Suez [cn-fe4]
- **25 Jan:** USTR Section 301 hearings begin (Issue 004)
- **Early Feb 2027:** ONE Damietta–Latakia feeder connecting to MD1 [cn-one-syria]
- **6 Feb:** Chinese New Year begins [loadstar-1211]. **8–14 Feb (week 6):** Maersk/Gemini CNY blank sailings AE1, AE3, AE15, AE18 [cn-maersk-blanks]. **9 Feb:** Premier FP2 first westbound Suez transit (Issue 004)

---

## Not verified / dropped
- **Hosts refused this week:** suezcanal.gov.eg (Cloudflare "Attention Required", HTTP 403 on every page, including the 3 Dec page that loaded last week), so **no SCA primary news this week**; sis.gov.eg, egyptindependent.com, msc.com, ajot.com (agent proxy, not allowed); cma-cgm.com and hapag-lloyd.com news pages (HTTP 403); theloadstar.com homepage and WP API (Cloudflare 403; article pages and the RSS feed loaded and are used); splash247.com article pages (Cloudflare; RSS only). english.ahram.org.eg and egypttoday.com not attempted (known blocked). maersk.com not attempted (times out); Maersk's own updates read via Hellenic Shipping News.
- **SCA December transits/revenue, rebates, Chairman statements:** none readable. Web search found no December 2026 SCA figures. The ONE meeting is via Container News/SIS only.
- **Carrier Asia–Med/Egypt FAK or GRI effective 1 January 2027 (MSC, Maersk, CMA CGM, Hapag-Lloyd, ONE):** not found on any fetchable page. Web search returned only January 2026 MSC notices and a CMA CGM North Europe/Med→Australia/NZ FAK for 1 Jan 2027 on ajot.com (refused); none used.
- **Hapag-Lloyd Med PSS/GRI for mid-December:** not found.
- **MSC FAK discrepancy:** Loadstar ($5,800 N. Europe, from 16 Dec) vs Container News ($5,600, from 15 Dec). Not resolved; msc.com refused.
- **Freightos FBX13 weekly level:** $6,824 (Freightos text) vs $6,663 (Container News table). Not resolved (Item 3).
- **Loadstar sentence "now sit $689 lower than 2025's high point of $4,033":** internally inconsistent with the $4,244 rate quoted beside it; not used.
- **SCFI of 11 Dec:** not found on a fetchable page.
- ***Nave Andromeda* seafarer death:** industry reports only; not confirmed by gCaptain.
- **Iran PGSA Israel-call ban:** Splash RSS excerpt only; PGSA's own statement not read.
- **Red Sea incidents 7–13 Dec:** none found; UKMTO and Lloyd's List not reachable.
- **Reason for the Sidi Kerir loading halt (30 Nov–10 Dec):** not given by Bloomberg; do not attribute.
- **War-risk premiums (Red Sea, Jeddah, Gulf of Oman):** no figure on any fetched page.
- **Egyptian port statistics for November (Alexandria, Damietta, Port Said, Sokhna):** none found on accessible sites.
- **Container News premium analyses** ("What the CENTCOM's count shows for the Hormuz", "Who carries their carriers through the glut", "How the MSC–ZIM cooperation could shift…", "Why doubts will mostly speed up the near-term bypass projects"): paywalled; only the standfirsts were visible; not used.
- **Hapag-Lloyd Zaragoza–Valencia/Barcelona rail delays:** headline only (Container News, 8 Dec); not read.
- **Splash Wrap "Who carries the risk?" (11 Dec):** RSS excerpt only; it describes Washington's message as "take more risks in the Strait of Hormuz or sell your ships to someone who will". This is Splash commentary and is not used as fact; Reuters' account (Item 11) is used instead.
