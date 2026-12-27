# Research desk: Air cargo and logistics sector, 22 – 27 December 2026

Compiled Sunday 27 December 2026 for The Rockit Manifest, Issue 007 ("Voyage 007", dated Monday 28 December). Every figure below was read on a page fetched with plain `curl -sL --max-time 30` and extracted with `python3 -I`. Raw pages (HTML plus extracted .txt) are in `/tmp/claude-0/s/864160072066/scratchpad/research_air_007/raw/`, and scripts are in `/tmp/claude-0/s/864160072066/scratchpad/research_air_007/scripts/`. The file name for each source is given in brackets. Web search was used only to find pages; no figure below comes from a search snippet. Arithmetic of my own is marked "derived". Items published before 22 December are flagged as such and are used only where they fill a gap in Issue 006.

This was a holiday week. Several regular data releases were not published, and that is stated plainly in each item and in "Not verified / dropped".

Baseline: Issue 006 (`issues/2026-12-21/research/research_air_logistics.md`). Items from that file are repeated only if they changed. Status changes since last week:
- **WorldACD week 51 (14–20 December)** was NOT published on any allowed host by 27 December (Air Cargo News feed, Data page and site search; STAT Times feeds). Week 52 is not out. No WorldACD year-end review beyond the full-year figures already in Issue 006 (item 1 there). There is no WorldACD item this week.
- **TAC Index / BAI**: no weekly reading for the week to 21 December was found on an allowed host. A search result points to a −0.5% reading on aircargoweek.com, a host refused in earlier weeks; it is NOT verified and not used (see "Not verified"). TAC's own commentary is still the 2 December one.
- **Jet fuel**: IATA's monitor moved again. It now reads $124.24/bbl, down 5.1% week on week, against $130.86 (−9.5%) last week (item 1).
- **US CBP foreign Importer of Record rule** (last week's item 9): no court ruling and no further CBP delay was found on an allowed host. New detail on what CBP conceded on 11 December: entries that fail the new test get warning messages, not rejections, until 5 May (item 4).
- **US–China truce**: last week's key date "9–10 January 2027: truce expires" is superseded. The truce was extended to 10 July 2027 (item 4).
- **IEEPA refunds**: new figures on what CBP's CAPE portal has certified so far, and the 60 + 30 day timetable (item 4).
- **Gulf / Hormuz**: attacks on shipping widened again, from Iraq's oil terminals to the UAE east coast, Oman and a Saudi Red Sea terminal (item 2). Last week's count of 14 vessels struck in Hormuz since 1 December is not updated by the sources; the new counts are on a different basis.
- **Egypt**: EgyptAir Cargo's Urumqi–Cairo service has NO new operating details (same STAT Times article, unchanged). New this week: a draft customs law on transit goods, a plan to turn the Administrative Capital airport into a privately run cargo airport, and the MSC-owned AGL bid for Egytrans Nosco (item 3).
- **IATA**: November air cargo data has NOT been released (pressroom checked 27 December; the latest release is dated 17 December).
- **Xeneta**: no new air release since 4 December.

Host access this week: aircargonews.net (feed pages 1–3, Data page, site search and articles), stattimes.com (RSS feeds and articles), freightwaves.com (feed, wp-json search and articles), gcaptain.com, iata.org, tacindex.com (home page and feed), xeneta.com, enterpriseam.com and supplychaindive.com loaded. theloadstar.com was read through its main RSS feed only (`/feed/`, pages 1–4), as instructed; articles were not requested, and Loadstar material below is marked "feed excerpt only". The Loadstar air category feed and the STAT Times site search returned HTTP 403 from the sites themselves. Air Cargo News's wp-json API returned 401 ("Access to REST API disabled"). The proxy refused (connect_rejected, HTTP 403): www.strtrade.com, www.aeroroutes.com, centreforaviation.com, worldtradescanner.com, www.cbp.gov, www.peacocktariffconsulting.com, www.ncbfaa.org, federalregister.gov (redirects to unblock.federalregister.gov), www.balticexchange.com, www.thenationalnews.com and logistik-heute.de. dashboard.tacindex.com did not load. aircargoweek.com, ajot.com, www.freshplaza.com and www.dhl.com were not retried (refused in earlier weeks).

---

## 1. Rates and fuel: IATA jet fuel $124.24/bbl, −5.1% w/w (second weekly fall in a row); no WorldACD or BAI weekly published; Freightos index shows Middle East–Europe at $1.90/kg in mid-December

**Summary:** IATA's Jet Fuel Price Monitor now reports that the global average jet fuel price "last week fell 5.1% compared to the week before to $124.24/bbl". The page carries no date. Last week's reading was $130.86, so the new figure is consistent with the following week (derived check below). Neither WorldACD (week 51) nor TAC Index (week to 21 December) published a weekly reading on an allowed host. The only rate data published in the window is in a STAT Times feature (24 December) quoting the Freightos Air Index: Far East/China–North America rose from $5.75/kg in mid-October to $10.75/kg at the start of December "before easing moderately", and China–Europe from $3.60/kg to $5.40/kg. On the lanes that matter for Egypt-adjacent perishables, the rise was far smaller: Africa–Europe went from $2.60/kg to $3.00/kg by mid-December, and Middle East–Europe from $1.65/kg to $1.90/kg. DHL Global Forwarding is cited as saying that tight capacity has kept South African air freight rates elevated.

**What changed vs Issue 006:** Fuel moved from $130.86 (−9.5%) to $124.24 (−5.1%). The Freightos lane rates are new to this file (Issue 006 used WorldACD and TAC). There is no new WorldACD or BAI reading, so last week's figures (week 50; BAI +3.3% to 14 December) stand as the latest verified.

**Key figures:**
- IATA jet fuel: $124.24/bbl, −5.1% w/w. Derived check: 130.86 × 0.949 = 124.19, consistent (rounding) with last week's $130.86 being the prior week; the week is therefore probably the one ending 18 December (derived, not stated by IATA)
- Derived: $124.24 is 14.1% below the $144.61 read two issues ago (124.24 / 144.61 = 0.859)
- Freightos Air Index (via STAT Times): Far East/China–North America $5.75/kg (mid-October) → $10.75/kg (start of December), +87% derived; China–Europe $3.60 → $5.40/kg, +50% derived
- Africa–Europe $2.60 → $3.00/kg (mid-October to mid-December), +15% derived; Middle East–Europe $1.65 → $1.90/kg, +15% derived

**Date:** IATA page fetched 27 December 2026 (undated); STAT Times feature 24 December 2026

**Sources:**
- IATA, "Jet Fuel Price Monitor", https://www.iata.org/en/publications/economics/fuel-monitor/ (fetched 27 December 2026; page undated) [iata_fuel]
- STAT Times, "Christmas on a clock: When festive cargo misses its flight", https://www.stattimes.com/air-cargo/christmas-on-a-clock-when-festive-cargo-misses-its-flight-12945633 (24 December 2026) [st_xmas]
- Air Cargo News, Data section index, https://www.aircargonews.net/data/ (fetched 27 December 2026; latest WorldACD story 21 December, latest rates story 15 December) [acn_data]

**Quotes:**
- "The global average jet fuel price last week fell 5.1% compared to the week before to $124.24/bbl." (IATA)
- "The squeeze was real but mild. Africa to Europe rates rose from $2.60 per kg in mid-October to $3.00 per kg by mid-December, and Middle East to Europe from $1.65 per kg to $1.90 per kg." (STAT Times, citing the Freightos Air Index)

**Why it matters for Egypt shippers:** Jet fuel has now fallen in each of the last two weekly readings and is about 14% below the level of two issues ago. That strengthens the case made last week for asking carriers and GSAs to cut fuel surcharges on Cairo lanes from January. The Freightos figures show that Middle East–Europe and Africa–Europe rates rose only about 15% through the peak, against 50–87% on the Asia lanes, so Egyptian exporters to Europe did not face the worst of the peak pricing.

**Status:** VERIFIED for the IATA figure and for the Freightos figures as reported by STAT Times (Freightos' own index page was not fetched). NOT PUBLISHED: WorldACD week 51 and week 52; BAI week to 21 December on an allowed host. The IATA week is inferred.

---

## 2. Gulf and Hormuz: attacks spread to Iraq's oil terminals, the UAE east coast, Oman and a Saudi Red Sea terminal; 233 vessel incidents since 1 March; Qatar Airways Cargo takes its 31st 777F

**Summary:** Attacks on commercial shipping widened during the week. gCaptain (22 December) reports seven vessels struck between Sunday 20 December and Tuesday 22 December, counted from the JMIC advisory of 20 December. They include a tanker alongside Saudi Arabia's Jizan oil terminal in the southern Red Sea (Sunday), and an LNG carrier and a cargo ship off Khor Fakkan, UAE (Tuesday). The Jizan strike is the first reported Red Sea incident since the JMIC's last corroborated one on 24 August; responsibility "has not been established". It followed Houthi threats on 19 December telling workers to leave Saudi Red Sea ports. On 23 December UKMTO issued three more warnings. Iraq confirmed that the tankers Flora and Wildebeest were targeted by drones south of Basra, after Ophelia I and Trident 9 the day before. Nakilat confirmed that the 217,000-cubic-metre Q-Flex LNG carrier Al Shamal was struck. On 24 December UKMTO reported two more incidents off Oman: a tanker struck at anchor 22 nautical miles north of Sohar with "multiple casualties", and a second incident off Shinas in which a tug, not the tanker, took the impact. The JMIC had recorded 233 confirmed vessel incidents since 1 March as of 20 December, including 12 vessels struck in the Strait of Hormuz since the start of December. US forces disabled the Panama-flagged Ken G on 22 December, the eighth commercial vessel disabled in the blockade of Iran since July. On 27 December EnterpriseAM reported two deaths and 24 injuries in Riyadh from the debris of an intercepted Houthi missile, the first deaths there since October. On the air side, Qatar Airways Cargo took delivery of its 31st Boeing 777 freighter. Its first two Mammoth 777-200LRMF conversions are finished but are still in post-production work; the first had been expected in service in the first quarter of 2026. In an EnterpriseAM interview, Wolfgang Lehmacher (formerly of the World Economic Forum) said that shipping lines will need three to six months to rebuild Gulf services once Hormuz reopens.

**What changed vs Issue 006:** Last week: 14 vessels struck in Hormuz since 1 December, and Emirates and Etihad adding freighters. New: the attacks now reach Iraq's export terminals, LNG carriers, Oman and the Red Sea; Riyadh was hit by missile debris; Qatar's freighter fleet reached 31 777Fs; and there is a first timetable for a post-Hormuz recovery.

**Key figures:**
- 7 vessels reported struck 20–22 December (gCaptain, from UKMTO and JMIC); 3 more UKMTO warnings on 23 December; 2 more incidents on 24 December
- JMIC: 233 confirmed vessel incidents since 1 March (as of 20 December); 12 vessels struck in Hormuz since the start of December (same advisory as last week's figure)
- US Central Command: about 4,500 commercial vessels transited Hormuz under US military protection by 10 December
- Ken G: eighth commercial vessel disabled by US forces since July
- Riyadh, 27 December: 2 killed, 24 injured by intercepted missile debris (Saudi Civil Defense, via EnterpriseAM)
- Qatar Airways Cargo: 31 × 777F (third delivery since January 2025); 34 × 777-8F on order; 5 × 777-200LRMF due from Jetran/Mammoth; more than 2,930 engine shipments since its aerospace product launched in 2025
- DHL: 13 Mammoth 777-200LRMFs to enter its network in total (two delivered, August and November)
- Lehmacher: three to six months to rebuild Gulf liner services after reopening; Gulf war-risk cover rose from about 0.25% of a ship's value to as much as 10%; Jebel Ali volumes fell 90% in the second quarter; AD Ports' UAE terminals 22% used in the second quarter

**Date:** 22–27 December 2026

**Sources:**
- gCaptain, "LNG Tanker Set Ablaze as Fresh Attacks Rock Middle East Shipping", https://gcaptain.com/lng-tanker-set-ablaze-as-fresh-attacks-rock-middle-east-shipping/ (22 December 2026) [gc_ablaze]
- gCaptain, "Tanker Attacks Mount Off Iraq as Gulf Shipping Faces Sustained Onslaught", https://gcaptain.com/tanker-attacks-mount-off-iraq-as-gulf-shipping-faces-sustained-onslaught/ (23 December 2026) [gc_iraq]
- gCaptain (Reuters), "Two Tankers Attacked Off Oman, UKMTO Says", https://gcaptain.com/two-tankers-attacked-off-oman-ukmto-says/ (24 December 2026) [gc_oman]
- gCaptain, "Five Stories That Shook the Maritime World in 2026", https://gcaptain.com/five-stories-that-shook-the-maritime-world-in-2026/ (23 December 2026) [gc_five]
- EnterpriseAM KSA, "THIS MORNING: Two women killed, 24 injured by intercepted missile debris in Riyadh", https://enterpriseam.com/ksa/2026/12/27/this-morning-two-women-killed-24-injured-by-intercepted-missile-debris-in-riyadh/ (27 December 2026) [eam_riyadh]
- Air Cargo News, "Qatar Airways Cargo adds 31st Boeing 777 freighter", https://www.aircargonews.net/freighter-operator/2026/12/qatar-airways-cargo-adds-31st-boeing-777-freighter/ (22 December 2026) [acn_qr31]
- Air Cargo News, "Mammoth's 777-200LRMFs undergo post-conversion work before delivery to Qatar", https://www.aircargonews.net/freighter-conversions-mro/2026/12/qatar-bound-mammoth-777-200-freighters-undergo-post-production-work/ (24 December 2026) [acn_mammoth]
- EnterpriseAM, "Gulf shipping services will take up to six months to rebuild once Hormuz reopens, says Wolfgang Lehmacher", https://enterpriseam.com/infrastructure/2026/12/24/gulf-shipping-services-will-take-up-to-six-months-to-rebuild-once-hormuz-reopens-says-wolfgang-lehmacher/ (24 December 2026) [eam_lehmacher]

**Quotes:**
- "The latest strikes highlight the persistent threat to commercial shipping well beyond the strait itself, extending from Iraqi oil export infrastructure in the northern Persian Gulf to the UAE's eastern coast and Saudi Arabia's Red Sea ports." (gCaptain)
- "Shippers should name alternative ports, and who pays to divert, in their 2027 contracts." (Wolfgang Lehmacher, via EnterpriseAM)
- "Post-production maintenance, end-customer requested mods, and conversion related product improvements are being performed in the lead up to delivery." (Brian McCarthy, Mammoth Freighters)

**Why it matters for Egypt shippers:** Two things changed for Egypt. First, the UAE east coast (Khor Fakkan, Fujairah) and Oman's Sohar, the ports used to bypass Hormuz, were themselves hit this week, so the overland and sea-air workarounds for Gulf cargo are less safe than they were. Second, a tanker was struck at Jizan in the Red Sea after four months without a corroborated Red Sea attack. Any renewed Red Sea risk bears directly on the Suez return that Issue 006 flagged as a factor for 2027 air demand. While this lasts, air freight to and from the Gulf stays the dependable option, and Gulf carriers keep adding freighters. The ocean and geopolitics desks should carry the detail.

**Status:** VERIFIED (UKMTO, JMIC, Iraqi and Nakilat statements via gCaptain; carrier and Mammoth statements via Air Cargo News; Saudi Civil Defense via EnterpriseAM). Attribution for the Jizan and other strikes is not established. The incident counts come from different advisories and cannot be added into one total. Lehmacher's figures are one analyst's, partly citing Howden Re, Clarksons, BIMCO and Xeneta.

---

## 3. Egypt: cabinet approves customs-law change to let licensed logistics centres store and process transit goods; Administrative Capital airport to become a privately run cargo airport; MSC's AGL bids EGP 12.25 a share for Egytrans Nosco; no new detail on Urumqi–Cairo

**Summary:** EnterpriseAM (27 December) reports that the cabinet approved, at its weekly meeting on Wednesday 23 December, draft amendments to the customs law that create a separate regime for transit goods. Foreign companies could store and "lightly process" goods in centres licensed by the finance minister, inside or outside ports, and re-export them as they are or after some operations. Parliament is due to debate the bill on Monday (28 December, derived). The government's new National Economic Transformation Program (2027–2030), announced on Thursday 24 December, says the Administrative Capital airport "becomes a privately run cargo airport and logistics city", and that 11 airports will be offered for private management and operation, with the state keeping ownership. In corporate news, Africa Global Logistics (AGL), MSC's pan-African logistics arm, filed a draft mandatory tender offer on 20 December for up to 100% of the EGX-listed Egytrans Nosco at EGP 12.25 a share in cash, with a 75% floor. EnterpriseAM values the offer at about EGP 2.76bn. It lapses unless shareholders approve a voluntary delisting; the board has decided to call an EGM. On air routes: the STAT Times article on EgyptAir Cargo's Urumqi–Cairo service is unchanged, with the start date, aircraft, frequency and capacity still undisclosed. A STAT Times article of 1 December (missed last week) adds that My Freighter's weekly Cairo–Liège freighter carries fresh fruit and vegetables. Air Cargo News repeated on 22 December that the service launched "earlier this month". For context, the first phase of Egypt's export-rebate programme, which pays 25% of air freight to Europe and 50% to the UK for agricultural exports, "runs to the end of 2026" (EnterpriseAM, 8 November). The second phase starts in July 2027.

**What changed vs Issue 006:** The customs draft, the cargo-airport plan and the AGL offer are new. Urumqi–Cairo: no change. Cairo–Haikou–Dubai: still unverified (aeroroutes.com was refused by the proxy this week). Cairo–Cardiff: nothing new. Cairo–Liège: commodity detail added.

**Key figures:**
- Customs draft: approved by cabinet 23 December; Parliament debate 28 December (derived from "Monday")
- Airports: Administrative Capital airport to be a privately run cargo airport and logistics city; 11 airports offered for private management
- AGL / Egytrans Nosco: EGP 12.25 a share, up to 100%, 75% floor; about EGP 2.76bn (EnterpriseAM's calculation); 18.4% premium to EGP 10.35, the last close before the news in June; filed 20 December, one day before the 21 December deadline; Egyptian Competition Authority approval unconditional; AGL plans to merge the company into an Egyptian subsidiary within a year
- Holders when AGL first offered: Nosco-related parties 29.8%, National Investment Bank 18.3%, Leheta family 8.7%, free float 43.2%
- Export rebate: 25% of air freight to Europe and 50% to the UK (agricultural exports); 50% of sea and land freight to Africa, Latin America, Australia, Southeast Asia and Russia; first phase to end of 2026, second from July 2027
- My Freighter Cairo–Liège: weekly; fresh fruit and vegetables

**Date:** 20–27 December 2026 (My Freighter 1 December and rebate 8 November are background)

**Sources:**
- EnterpriseAM Egypt, issue of 27 December 2026, "Gov't sets post-IMF KPIs: 6.8% growth by 2030, EGP 15k wage floor" (includes "A change of customs" and "Also in the program"), https://enterpriseam.com/egypt/issues/govt-sets-post-imf-kpis-6-8-growth-by-2030-egp-15k-wage-floor/ (27 December 2026) [eam_issue27]
- EnterpriseAM Egypt, "AGL files its Egytrans Nosco tender offer at EGP 12.25 a share, the top of its June range", https://enterpriseam.com/egypt/2026/12/21/agl-files-its-egytrans-nosco-tender-offer-at-egp-12-25-a-share-the-top-of-its-june-range/ (21 December 2026) [eam_agl1]
- EnterpriseAM Egypt, "Egytrans Nosco to ask shareholders to vote on delisting once Africa Global Logistics' offer succeeds", https://enterpriseam.com/egypt/2026/12/22/egytrans-nosco-to-ask-shareholders-to-vote-on-delisting-once-africa-global-logistics-offer-succeeds/ (22 December 2026) [eam_agl2]
- STAT Times, "EgyptAir Cargo connects Urumqi and Cairo with new cargo service", https://www.stattimes.com/latest-news/egyptair-cargo-connects-urumqi-and-cairo-with-new-cargo-service-12936216 (22 December 2026; refetched 27 December, unchanged) [st_egypt_urc]
- STAT Times, "My Freighter starts weekly fresh produce flights from Cairo to Liège", https://www.stattimes.com/air-cargo/my-freighter-starts-weekly-fresh-produce-flights-from-cairo-to-liège-12857601 (1 December 2026) [st_myf_lgg]
- Air Cargo News, "My Freighter appoints Pacific Air as GSA in South Korea", https://www.aircargonews.net/freighter-operator/2026/12/my-freighter-appoints-pacific-air-as-gsa-in-south-korea/ (22 December 2026) [acn_myf_gsa]
- EnterpriseAM Egypt, "The government is raising export rebates by an average of 35% and picking up as much as half the freight bill to new markets", https://enterpriseam.com/egypt/2026/11/08/the-government-is-raising-export-rebates-by-an-average-of-35-and-picking-up-as-much-as-half-the-freight-bill-to-new-markets/ (8 November 2026) [eam_rebate]

**Quotes:**
- "The bill adds a separate regime for transit goods, letting licensed centers hold them inside or outside ports and re-export them as they are or after some operations." (EnterpriseAM)
- "Airports: The Administrative Capital airport becomes a privately run cargo airport and logistics city, and 11 airports are offered for private management and operation; the state keeps ownership" (EnterpriseAM, summarising the government programme)
- "However, the types of cargo being handled, commence date and the extent of the capacity deployed on the route have not yet been disclosed." (STAT Times, on Urumqi–Cairo; unchanged)

**Why it matters for Egypt shippers:** The transit-goods regime, if Parliament passes it, would let forwarders and 3PLs run licensed hubs in Egypt for cargo that is passing through, including light processing before re-export. That is the legal basis for regional distribution and sea-air business that Egypt has lacked outside free zones. A private cargo airport at the Administrative Capital would be a second cargo gateway for Greater Cairo. The AGL bid would put one of Egypt's oldest listed logistics companies inside MSC's group. Agricultural exporters should check with their freight forwarder whether air shipments after 31 December still qualify for the 25% (Europe) and 50% (UK) freight rebate, because the published first phase ends with 2026.

**Status:** VERIFIED for the customs draft, the programme line on airports and the AGL offer (EnterpriseAM, citing cabinet, FRA and EGX documents that were not fetched). The customs bill is a draft; the airport plan has no dates or operator. PARTIAL for Urumqi–Cairo (no operating details, unchanged). The rebate status after 31 December is not confirmed by any source read.

---

## 4. US customs and trade (update): CBP to warn, not reject, non-compliant importer entries until 5 May; no court ruling found; US–China truce extended to 10 July 2027; CAPE has certified about $140bn of IEEPA refunds

**Summary:** No ruling by the Court of International Trade on the NCBFAA's request to block CBP's foreign Importer of Record rule was found on an allowed host, and no new CBP delay. The rule still takes effect on 5 January 2027. Supply Chain Dive (15 December, missed last week) sets out what CBP conceded in a notice posted on Friday 11 December (date derived). Companies must still declare from 5 January whether they are a US or foreign importer of record. But CBP will take a "phased enforcement" approach: its ACE system will generate warning messages through 5 May "instead of rejecting entries that don't meet the requirements". Foreign importers may also, for now, use brokers that are CTPAT-certified but not yet validated. CBP has not said for how long, only that it "will establish and publicly announce a reasonable cutoff date". The NCBFAA's complaint says about 20% of brokers are validated, more than 500 applications are pending and another 150 to 200 are being prepared. On tariffs, US Treasury Secretary Scott Bessent said on 23 December that the US and China will extend their trade truce by six months, to 10 July 2027; China's Ministry of Commerce confirmed the extension without details. On IEEPA refunds, Supply Chain Dive (23 December) adds that the 18 December order gives CBP 60 days to adjust its systems and a further 30 days to tell the court it can begin paying. The CAPE portal has so far certified about $140bn of refunds across 43 million entries. A Justice Department appeal filed in June on the court's jurisdiction over finally liquidated entries is still pending; the government has questioned the class certification but has not formally appealed it. On Section 301, comments are due on 5 January and USTR hearings begin on 25 January; the proposed duties range from 15% to 35% and cover China, the EU and 12 other partners (Supply Chain Dive, 25 November). FreightWaves (23 December) reports Freightos' view that shippers may already be frontloading ahead of possible tariff increases in February.

**What changed vs Issue 006:** Last week: the injunction request, the 31 July delay request and the refund order. New: the practical effect of CBP's concessions (warnings to 5 May; certified brokers accepted), the truce extension, the $140bn and 43 million entries, the extra 30 days, and the 25 January hearing date.

**Key figures:**
- CBP rule effective 5 January 2027; ACE warnings instead of rejections through 5 May 2027; CTPAT-certified (not yet validated) brokers accepted until a cutoff date to be announced
- About 20% of customs brokers CTPAT-validated; more than 500 applications pending plus 150 to 200 in preparation (NCBFAA complaint)
- US–China truce extended six months to 10 July 2027 (previously to 10 January 2027)
- IEEPA refunds: CAPE has certified roughly $140bn across 43 million entries; more than $30bn more under the class action; CBP has 60 days plus 30 days from 18 December (derived: 16 February and 18 March 2027)
- Section 301: comments due 5 January 2027; hearings from 25 January 2027; proposed duties 15% to 35%; up to 20% for China and 15% for the EU

**Date:** 23 December 2026 (truce, refunds); 15 December and 25 November for the CBP notice and Section 301 timetable

**Sources:**
- Supply Chain Dive, "CBP eases upcoming import rule changes after stakeholder outcry", https://www.supplychaindive.com/news/cbp-eases-upcoming-import-rule-changes-after-stakeholder-outcry/877220/ (15 December 2026) [scd_cbp]
- Supply Chain Dive, "US, China extend trade truce by six months as talks continue", https://www.supplychaindive.com/news/us-china-extend-trade-truce-by-six-months-as-talks-continue/886770/ (23 December 2026) [scd_truce]
- Supply Chain Dive, "Court paves path for $30B of additional tariff refunds", https://www.supplychaindive.com/news/court-paves-path-for-30b-of-additional-tariff-refunds/886607/ (23 December 2026) [scd_refund]
- Supply Chain Dive, "US readies tariffs over manufacturing capacity, production concerns", https://www.supplychaindive.com/news/us-readies-tariffs-over-manufacturing-capacity-production-concerns/875639/ (25 November 2026) [scd_301]
- FreightWaves, "Demand and tariff fears push Asia-US ocean container spot rates up 3% to $6,811", https://www.freightwaves.com/news/demand-and-tariff-fears-push-asia-us-ocean-container-spot-rates-up-3-to-6811 (23 December 2026) [fw_ocean3]

**Quotes:**
- "This extension, while welcome, still looks too short," (Deborah Elms, Hinrich Foundation, via Supply Chain Dive)
- The extension avoids "unnecessary disruption to the economy, while we intensify our efforts to restore critical industries," (Scott Bessent, via Supply Chain Dive)
- "Enjoy it. Prepare for it. But don't confuse a court order with a bank deposit." (Pete Mento, Baker Tilly, on the refund order, via Supply Chain Dive)

**Why it matters for Egypt shippers:** For Egyptian exporters shipping DDP to the US, 5 January is now less of a cliff than it looked last week: entries that fail the new importer test should draw a warning, not a rejection, until 5 May. The declaration itself still starts on 5 January, so exporters should confirm with their US broker this week which status they will declare and whether the broker is CTPAT-certified or validated. The truce extension removes the risk of a January snap-back in US–China tariffs, which lowers the chance of a sudden frontloading rush competing for Asia-origin air space in early January. The Section 301 duties, possible from February, remain the live risk.

**Status:** VERIFIED for the CBP notice as reported by Supply Chain Dive, the truce extension, the refund figures and the Section 301 timetable. CBP's own notice and the court docket could not be read (www.cbp.gov and other legal hosts refused). NOT FOUND: any court ruling or further CBP delay between 22 and 27 December. A search result (strtrade.com, refused) says CBP intends to delay full enforcement of the validated-broker requirement to July 2028 and that the Justice Department asked for the injunction request to be withdrawn; this is NOT verified and should not be used.

---

## 5. Freighter capacity: SriLankan seeks wet-leased freighters from 1 March for Middle East, Europe and Africa; UPS and FedEx gain Hong Kong rights; The Loadstar warns small forwarders could be squeezed out of main-deck space

**Summary:** SriLankan Airlines, which has not flown its own freighters since 2017, issued a request for information for a six-month ACMI (wet lease) contract starting on 1 March 2027. It wants to expand cargo across South Asia, Southeast Asia, the Middle East, Europe and Africa from Colombo, and expects about 300 block hours per aircraft per month; the number and type of aircraft are open. The US Department of Transportation gave UPS six more weekly fifth-freedom freighter frequencies from Hong Kong (two to Hanoi, four to Bengaluru), bringing its total to 25 of the 64 allocated to US cargo airlines, and gave FedEx one more to Clark in the Philippines. The Loadstar (22 December; feed excerpt only) reports that smaller forwarders could be squeezed out of the main-deck market as integrators and large forwarders lock in dedicated freighters. It counts a combined 41 Boeing freighters committed this month by UPS, FedEx and My Freighter, alongside DSV's Air Atlanta charter, "despite forecasts of a softer air cargo market next year". ATSG delivered a second A321 converted freighter to Poland's Warsaw Cargo.

**What changed vs Issue 006:** Follows last week's item 11 (UPS order, Atlas/NCA, DSV/Air Atlanta). New: a South Asian carrier coming into the wet-lease market for Middle East and Africa lanes, new intra-Asia rights for the integrators, and the first analysis of what the order wave means for smaller forwarders.

**Key figures:**
- SriLankan: six-month ACMI from 1 March 2027; about 300 block hours per aircraft per month; belly network 37 destinations in 21 countries; base Colombo
- UPS: +6 weekly Hong Kong fifth-freedom frequencies (2 Hanoi with 767-300F, 4 Bengaluru with 747), 25 in total; 64 allocated to US cargo airlines under the US–Hong Kong agreement
- FedEx: +1 weekly Hong Kong–Clark (4 in total), 767-300, from the end of March
- 41 Boeing freighters committed in December by UPS, FedEx and My Freighter (The Loadstar). Derived check against Issue 006: UPS 20 + FedEx 16 + My Freighter 5 = 41

**Date:** 22–24 December 2026

**Sources:**
- Air Cargo News, "SriLankan seeks to reintroduce freighter operations through ACMI partnership", https://www.aircargonews.net/business/2026/12/srilankan-airlines-seeks-more-freighter-capacity-through-acmi-partnership/ (24 December 2026) [acn_srilankan]
- FreightWaves, "UPS and FedEx win additional Hong Kong air traffic rights", https://www.freightwaves.com/news/ups-and-fedex-win-additional-hong-kong-air-traffic-rights (23 December 2026) [fw_hk]
- The Loadstar, "Freighter spending spree could squeeze out smaller forwarders", https://theloadstar.com/freighter-spending-spree-could-squeeze-out-smaller-forwarders/ (22 December 2026; feed excerpt only) [ls_spree]
- Air Cargo News, "ATSG delivers second A321P2F to Warsaw Cargo", https://www.aircargonews.net/freighter-operator/2026/12/atsg-delivers-second-a321p2f-to-warsaw-cargo/ (22 December 2026; headline and standfirst only) [acn_warsaw]

**Quotes:**
- "The objective of this RFI is to identify suitable aircraft capacity and obtain technical, operational and commercial proposals to support the airline's planned expansion of cargo operations across South Asia, Southeast Asia, the Middle East, Europe and Africa." (SriLankan Airlines RFI, via Air Cargo News)
- "Smaller freight forwarders could find themselves increasingly squeezed out of the main-deck market as the integrators and major forwarders race to secure dedicated freighter capacity, despite forecasts of a softer air cargo market next year." (The Loadstar)

**Why it matters for Egypt shippers:** Much of the new main-deck capacity is controlled by integrators and the largest forwarders and will not be sold on the open market. Independent Egyptian forwarders should secure block-space or allotment agreements with carriers serving Cairo for 2027 now, and not rely on spot space. SriLankan's plan could add a Colombo freighter link into the Middle East and Africa from March, relevant to garments, tea and perishables moving between South Asia and the region.

**Status:** VERIFIED for SriLankan and the Hong Kong rights. PARTIAL for The Loadstar's analysis (feed excerpt only; the 41-aircraft count matches Issue 006's verified orders).

---

## 6. Early-2027 crunch (update): frontloading ahead of February tariffs may already be lifting pre-Lunar New Year demand; perishables compete with consumer goods on the Middle East–Europe leg; no new Ramadan or Valentine's capacity reporting

**Summary:** No publisher on an allowed host carried new reporting in the window on Ramadan or Valentine's Day air capacity. Two items add to last week's picture. First, FreightWaves (23 December) reports Freightos' view that shippers may be frontloading ahead of possible Section 301 tariff increases in February, which "could explain the early start to the pre-LNY demand bump". The Loadstar (18 December; feed excerpt only, just before the window) likewise reports fears that a pre-Lunar New Year rush could worsen port congestion, with the holiday starting on 6 February. Second, STAT Times' Christmas feature (24 December) explains where perishables and consumer goods collide: East African and some southern African perishables usually route to Europe through the Middle East, as does much Asia–Europe volume, so "flowers and vegetables compete with consumer goods" on the Middle East–Europe leg. It reports that the squeeze this peak was "real but mild" (rates in item 1). DHL Global Forwarding is cited as saying seasonal demand is particularly strong from Latin America and Africa, with berries and flowers from Central America and North Africa. The US–China truce extension (item 4) removes one reason for a January rush.

**What changed vs Issue 006:** Last week established the overlap of Lunar New Year (6 February), Ramadan (expected about 8 February) and Valentine's Day (14 February). New: evidence that the pre-Lunar New Year build-up has started early for tariff reasons, and a description of the Middle East–Europe leg as the place where perishables and Asia–Europe cargo compete.

**Key figures:**
- Lunar New Year 6 February 2027 (unchanged); possible Section 301 tariff increases in February (Freightos, via FreightWaves)
- Middle East–Europe $1.65 → $1.90/kg and Africa–Europe $2.60 → $3.00/kg, mid-October to mid-December (Freightos Air Index via STAT Times; see item 1)
- Winter air peak "usually begins after Golden Week in late October and runs to the last minute holiday inventory shipments in mid-December" (STAT Times)

**Date:** 18–24 December 2026

**Sources:**
- FreightWaves [fw_ocean3] (23 December 2026)
- STAT Times [st_xmas] (24 December 2026)
- The Loadstar, "Fears a pre-CNY shipping rush could increase port congestion", https://theloadstar.com/fears-a-pre-cny-shipping-rush-could-increase-port-congestion/ (18 December 2026; feed excerpt only; ocean-focused) [ls_cny]

**Quotes:**
- "The U.S. inquest into China export dumping could explain the early start to the pre-LNY demand bump." (FreightWaves, on Freightos' view)
- "When both want space on the same Middle East to Europe leg, flowers and vegetables compete with consumer goods." (STAT Times)
- "The major perishable markets for the most part do not overlap with these peak season lanes." (Judah Levine, Freightos, via STAT Times)

**Why it matters for Egypt shippers:** Last week's advice stands and is slightly more urgent: Asia-origin space for Ramadan stock should be booked in the first half of January, because tariff-driven frontloading is filling the same pre-holiday window. Egyptian flower and produce exporters ship on the same Middle East–Europe capacity that Asia–Europe consumer goods use, so Valentine's allocations to Europe should be fixed in writing before mid-January.

**Status:** PARTIAL. No new Ramadan or Valentine's capacity data was published; the Ramadan date remains "expected" (Issue 006). The frontloading view is Freightos' interpretation. The Loadstar item is a feed excerpt only.

---

## 7. Cargo crime and cyber risk: DHL's Trend Radar warns on fake-carrier fraud; more than 30,500 cargo crime incidents in Europe in 2024–25 with losses above €860m; US holiday theft window runs to 3 January

**Summary:** STAT Times (26 December) reports on DHL's Logistics Trend Radar 8.0, which describes "fake carrier" fraud: criminals get into transport or booking systems, steal identities, alter shipment data and then collect the cargo with what looks like the right paperwork. TAPA figures cited by DHL show more than 30,500 cargo crime incidents in Europe across 2024 and 2025, with losses above €860m. CrowdStrike's 2026 Global Threat Report (all industries) is cited for an average of 29 minutes for an intruder to move from the first compromised system to another in 2025, with 82% of detections malware-free. DHL's assessment is that "Cybersecurity threats have outpaced conventional defence models." The Loadstar (24 December; feed excerpt only) ran a retrospective on how Expeditors kept freight moving after its February 2022 cyber attack. The US theft-risk window flagged last week (23 December – 3 January) is still open. No new cyber incident at a logistics company was found in the window, and there is no update on last week's ANA Cargo incident.

**What changed vs Issue 006:** Last week's item 12 listed ANA Cargo as the third logistics cyber incident in two weeks. New: European loss figures and a description of the fraud method that links cyber intrusion to physical theft.

**Key figures:**
- Europe: more than 30,500 cargo crime incidents in 2024 and 2025; losses above €860m (TAPA, cited by DHL, via STAT Times)
- CrowdStrike: average "breakout" time 29 minutes in 2025, fastest 27 seconds; 82% of detections malware-free; AI-enabled attacks +89%; valid-account misuse in 35% of cloud incidents
- US holiday theft window 23 December – 3 January (Overhaul, via The Loadstar; Issue 006)

**Date:** 24–26 December 2026

**Sources:**
- STAT Times, "The thief who arrives with the right paperwork", https://www.stattimes.com/air-cargo/the-thief-who-arrives-with-the-right-paperwork-12950223 (26 December 2026) [st_thief]
- The Loadstar, "How to keep freight moving in an outage: lessons from Expeditors", https://theloadstar.com/how-to-keep-freight-moving-in-an-outage-lessons-from-expeditors/ (24 December 2026; feed excerpt only) [ls_expeditors]

**Quotes:**
- "The crime begins on a screen and ends at a loading bay." (STAT Times)
- "Cybersecurity threats have outpaced conventional defence models." (DHL Logistics Trend Radar 8.0, via STAT Times)

**Why it matters for Egypt shippers:** Fake-carrier fraud works on any lane where pick-up instructions arrive by email or portal. Egyptian exporters handing cargo to trucks at European airports, and importers collecting at Cairo, should confirm driver, vehicle and release details through a second channel (a known phone number), especially over the holiday period when staffing is thin.

**Status:** VERIFIED for the STAT Times article (third-party figures as cited there; DHL's and CrowdStrike's reports were not fetched). PARTIAL for Expeditors (feed excerpt only).

---

## 8. Forwarders and logistics corporate: Freightos board survives founder's challenge (market value about $29m); Forto post-mortems continue; Nippon Express and Aramex sign Japan–Middle East/Africa MoU; DHL Express doubles SAF deal; UniUni collapses

**Summary:** Freightos shareholders rejected founder Zvi Schreiber's four proposals at the 16 December annual meeting, leaving chairman Udo Lange in place: 36% voted to remove him. The shares closed at about 56 cents on 17 December, for a market value of roughly $29m, and Nasdaq has given the company until 10 May 2027 to get back above $1. On Forto, there is no news of a buyer or of the administrator's plans on an allowed host. The Loadstar continued its series (feed excerpts only): part two (21 December) says Forto had announced investments of more than $600m by March 2022, and a 23 December piece says newer AI freight-tech start-ups have concluded that selling technology to forwarders may be a better business than competing with them. Nippon Express Holdings and Aramex signed an MoU to develop business between Japan and the Middle East and Africa, with a joint working group. DHL Express doubled its sustainable aviation fuel agreement with India's SAF One from 25,000 to 50,000 tonnes a year over 10 years, with deliveries from 2029. Swissport confirmed that its global cargo chief, Steven Polmans, is leaving after a year. Dachser plans to buy French temperature-controlled haulier Chabas (feed excerpt only). Parcel carrier UniUni stopped operating in Canada on Wednesday 23 December, a week after leaving the US market. Nothing new was found on DSV, Kuehne+Nagel or Maersk's logistics business in the window, and no new strike.

**What changed vs Issue 006:** Last week: Forto's filing, K+N/Freja, DSV integration, the EAT strike and ANA. New: the Freightos vote and its financial position (Freightos supplied last week's 2027 forecast), the NX–Aramex tie-up, and a second failure of a venture-backed logistics company in two weeks (UniUni).

**Key figures:**
- Freightos: 36% for removing the chairman; other proposals 37.4%, 41.5% and 31.1%; 61.8% of shares represented; share price about $0.56 and market value about $29m (17 December); Q3 revenue $7.8m (+2%), net loss $2.3m; Nasdaq deadline 10 May 2027
- Forto: more than $600m of announced investment by March 2022 (The Loadstar; FreightWaves said "more than $590m raised" last week)
- DHL Express / SAF One: 50,000 t a year for 10 years (500,000 t in total), from a plant at Kakinada, India, deliveries from 2029; DHL target 30% SAF by 2030
- UniUni: Canadian last-mile service ceased at 5 p.m. on Wednesday 23 December (source via FreightWaves)

**Date:** 21–26 December 2026 (Freightos meeting 16 December, reported 23 December)

**Sources:**
- FreightWaves, "Freightos shareholders reject founder's board challenge, though each proposal drew 30%-plus support", https://www.freightwaves.com/news/freightos-shareholders-reject-founders-board-challenge-though-each-proposal-drew-30-plus-support (23 December 2026) [fw_freightos_sh]
- The Loadstar, "After Forto: did venture capital get freight forwarding wrong?" (21 December 2026; feed excerpt only) [ls_forto2]; "After Forto: has AI changed the economics of freight technology?" (23 December 2026; feed excerpt only) [ls_forto3]; "Dachser to acquire Chabas in France" (24 December 2026; feed excerpt only) [ls_dachser]
- Air Cargo News, "Nippon Express and Aramex to partner on Japan-Middle East trade", https://www.aircargonews.net/freight-forwarder/2026/12/nippon-express-and-aramex-to-partner-on-japan-middle-east-trade/ (23 December 2026) [acn_nx_aramex]
- Air Cargo News, "DHL Express expands agreement with SAF One", https://www.aircargonews.net/environment/2026/12/dhl-express-expands-agreement-with-saf-one/ (22 December 2026) [acn_dhl_saf]
- Air Cargo News, "Steven Polmans to leave Swissport role", https://www.aircargonews.net/people/2026/12/steven-polmans-to-leave-swissport-role/ (23 December 2026) [acn_polmans]
- FreightWaves, "Parcel carrier UniUni ceases Canada operations, completing collapse", https://www.freightwaves.com/news/parcel-carrier-uniuni-ceases-canada-operations-completing-collapse (26 December 2026) [fw_uniuni]

**Quotes:**
- "The [Nippon Express] Group brings extensive experience in global freight forwarding, and we see considerable potential in combining our respective capabilities." (Amadou Diallo, Aramex)
- "I repeatedly argued that profitability should come through growth, while keeping expenses around flat, but the board set growth aside and tried to get there by cutting costs," (Zvi Schreiber, on Freightos; his own view)

**Why it matters for Egypt shippers:** The MoU names the Middle East and Africa as its target markets. If it turns into a working alliance, Egyptian shippers who use Aramex could get better Japan and Far East connections through Nippon Express's network. Freightos, whose digital marketplace connects airlines, forwarders and shippers, is under financial pressure, and Forto has failed. Forwarders that depend on a single digital platform for airline bookings should keep a direct booking route with their carriers.

**Status:** VERIFIED for Freightos, NX–Aramex, DHL Express, Swissport and UniUni. PARTIAL for the Forto and Dachser items (feed excerpts only). Schreiber's valuation claims are his own calculations. NOT FOUND: Forto buyer or administrator news; DSV, K+N or Maersk logistics news; new strikes.

---

## 9. Inland Europe and MENA road/rail: Maersk sets Rhine low-water surcharges of up to €1,400 per 40ft; nothing new verified on MENA corridors

**Summary:** The Loadstar (22 December; feed excerpt only) reports that Maersk issued a tariff update on 21 December with a surcharge ladder tied to the Kaub gauge on the Rhine. It starts at €60 per 40ft and could reach €1,400 per 40ft as water levels fall, and Maersk warned that low water is making the river "an increasingly unviable cargo route". For MENA, no new road or rail development was verified in the window. A report that Iraq and Turkey finalised their Development Road plan on 24 December is on a host the proxy refused (thenationalnews.com). EnterpriseAM's weekly round-up notes that Saudi Arabia Railways signed a SAR 1.2bn contract with CAF for 10 more passenger trains (50 on order), which is not a freight item.

**What changed vs Issue 006:** Last week's item 10 covered the EU's 44-tonne truck agreement and the 22nd Russia sanctions package. New: a winter low-water problem on the Rhine, which affects inland delivery in Germany, Switzerland and eastern France.

**Key figures:**
- Maersk Rhine low-water surcharge: from €60 per 40ft, rising to as much as €1,400 per 40ft (Kaub gauge; The Loadstar)
- Saudi Arabia Railways: SAR 1.2bn for 10 passenger trains; 50 trains on order (EnterpriseAM)

**Date:** 21–24 December 2026

**Sources:**
- The Loadstar, "Concern grows that low water on the Rhine is making barges unviable", https://theloadstar.com/concern-grows-that-low-water-on-the-rhine-is-making-barges-unviable/ (22 December 2026; feed excerpt only) [ls_rhine]
- EnterpriseAM, "Khazna's Berlin plans, Argentina LNG's ECA talks, and Humain's countdown" (weekly megaproject recap), https://enterpriseam.com/infrastructure/2026/12/24/khaznas-berlin-plans-argentina-lngs-eca-talks-and-humains-countdown/ (24 December 2026) [eam_mega]

**Quotes:**
- "Maersk has introduced a steep surcharge ladder that could see charges hit €1,400 for 40ft boxes travelling along the Rhine, warning that low water levels are rendering the river an increasingly unviable cargo route." (The Loadstar)

**Why it matters for Egypt shippers:** Containers bound for inland Germany or Switzerland via Rotterdam or Antwerp often finish the journey by Rhine barge. Exporters quoting delivered prices to inland European buyers for January should check whether their carrier applies a low-water surcharge, or ask for rail or truck on-carriage.

**Status:** PARTIAL (Loadstar feed excerpt only; Maersk's tariff notice was not fetched). The MENA road/rail items are not verified or not relevant; this item is thin and can be dropped by the editor.

---

## Not verified / dropped

- **WorldACD week 51 (14–20 December) and week 52:** Not published on an allowed host by 27 December. Air Cargo News's Data page and feed show the 21 December week-50 story as the latest; STAT Times feeds have nothing after 14 December. A web search found no week-51 report anywhere. No separate WorldACD year-end review was found.
- **TAC Index / BAI, week to 21 December:** A search result attributes to aircargoweek.com a reading of −0.5% for the seven days to 21 December, leaving the index +23.2% over 12 months. aircargoweek.com was refused in earlier weeks and was not retried; www.balticexchange.com was refused this week; dashboard.tacindex.com did not load. NOT verified; do not print. TAC's monthly commentary is still 2 December (tacindex.com feed).
- **IATA November 2026 air cargo data:** Not released (pressroom fetched 27 December; latest releases 15 and 17 December, neither on cargo). Search results (not fetched) suggest the October data came out on 30 November and that last year's November data came out on 8 January, so early January is likely.
- **Xeneta air:** No new release (xeneta.com/news: latest air item 4 December, "Is Lower Global Airfreight Growth in November the First Sign of a Weakening Market?"; latest of any kind 16 December). A search result (ibtimes.co.uk, not fetched) says Xeneta forecasts 2027 air rates down 5–10%; not verified this week.
- **2027 outlooks:** No new air outlook in the window. The Loadstar feed carries "Scan Global: The freight market paradox heading into 2027" (25 December; feed excerpt only, no figures in the excerpt). Lehmacher's ocean figures (container fleet +9.6% in 2027 per Clarksons, about 9% per BIMCO; Xeneta ocean spot −30%, contract −5%) are for the ocean desk. STAT Times' "No crystal ball: Air cargo's 2026 and the road to 2027" is dated 10 December (before the window; not used).
- **CBP importer rule, court outcome:** No ruling found. Leads on refused hosts, not verified: strtrade.com (CBP "intends to delay full enforcement" of the validated-broker requirement to July 2028; DOJ asked for withdrawal of the injunction request) and ajot.com ("NCBFAA pushes forward with CIT injunction"). www.cbp.gov, www.ncbfaa.org and federalregister.gov were refused.
- **EgyptAir Cargo Cairo–Haikou–Dubai (DWC), A330F, twice weekly from 19 December:** Still only on aeroroutes.com (refused by the proxy this week). Not verified. No report of a first flight was found.
- **EgyptAir Cargo Urumqi–Cairo details:** A search result points to a CAPA item (centreforaviation.com, refused) and to earlier aeroroutes schedule notices; none could be read. No operating details verified.
- **Cairo airport cargo, Cairo–Cardiff:** Nothing new in the window on an allowed host.
- **EU customs / ICS2 / parcel duty:** No new EU decision or implementation step in the window. A search returned only background on the €3 per-item duty in force since 1 July 2026 (to run until 1 July 2028). Nothing on ICS2.
- **Iraq–Turkey Development Road (24 December):** On thenationalnews.com, refused. Not verified.
- **Forto buyer / administrator:** A search result on logistik-heute.de (refused) names a provisional administrator; not verified. No buyer reported.
- **Strikes:** No new strike in the window. Search results on Heathrow ground handlers and DHL's Cincinnati hub appear to be from earlier years; a Kenyan aviation-union strike notice (15 December) was a search result only.
- **The Loadstar full articles:** Not requested this week (RSS only, as instructed). Feed excerpts not used beyond the items above include "China exporting cheaper goods to the US as more tariffs loom" (import value down almost 33%, tonnage down 9% since April 2025, per Walter Kemmsies), "Logistics SMEs facing an information gap", the Swissport exclusive and the year-in-review podcast.
- **Ocean and geopolitics items** (Suez Canal surcharges from 15 March 2027, Asian port congestion, schedule reliability, MSC Zephyr, transpacific rates $6,811/FEU, Black Sea attacks, LNG market, US blockade enforcement, Cuba): for the ocean and geopolitics desks.
- **US-domestic items** (truckload rates, tender rejections, rail traffic, Hub Group, CloudTrucks, USPS, UP–NS): not relevant to MENA.
- **Minor or outside scope, not used:** Glasgow Prestwick 2027 plans; TIDE Cargo/LATAM GSSA; Hybrid Air Vehicles administration; SAASA Santiago; National Air Cargo Penang office; Avianca Cargo interview; Emirates SkyCargo humanitarian MoU renewal; Mammoth's China 777 conversion line; Blue Dart's 757 50,000-cycle check; DHL's data-centre logistics articles; FDP Mexico–Edmonton; Alaska Air Cargo; people moves (WestJet Cargo, DHL Express Malaysia).
- **Hosts refused this week (proxy connect_rejected 403):** www.strtrade.com, www.aeroroutes.com, centreforaviation.com, worldtradescanner.com, www.cbp.gov, www.peacocktariffconsulting.com, www.ncbfaa.org, federalregister.gov, www.balticexchange.com, www.thenationalnews.com, logistik-heute.de. Site-side blocks: theloadstar.com category feed (403), stattimes.com search (403), aircargonews.net wp-json (401).

---

## Key dates, next 8 weeks (verified only)

- **To 3 January 2027:** US cargo-theft risk window over the two Friday holidays (Issue 006; feed excerpt)
- **28 December 2026:** Egypt's Parliament due to debate the customs-law amendment on transit goods (item 3; derived from "Monday"); FAA Boeing 757 inspection AD takes effect (Issue 003)
- **31 December 2026:** First phase of Egypt's export-rebate programme (25% of air freight to Europe, 50% to the UK) runs "to the end of 2026" (item 3; status after that date not confirmed)
- **1 January 2027:** AGOA benefits at risk for South Africa (Issue 005); Egypt's private-sector minimum wage rises to EGP 8.5k (EnterpriseAM, 27 December)
- **Early January 2027:** IATA November air cargo data likely (not announced; see "Not verified"); Emirates SkyCargo Dubai–Hong Kong–Anchorage–Chicago freighter "early next year" (Issue 006)
- **5 January 2027:** CBP foreign Importer of Record rule takes effect, with warnings not rejections until 5 May (item 4); Section 301 comments due (item 4)
- **25 January 2027:** USTR Section 301 hearings begin (item 4)
- **February 2027:** Section 301 tariffs possible (item 4; forecast)
- **6 February 2027:** Lunar New Year; **about 8 February:** Ramadan expected to begin; **14 February:** Valentine's Day (Issue 006)
- **16 February 2027:** CBP's 60 days to adapt CAPE for the IEEPA class refunds end (derived from 18 December; item 4)

Removed from last week's list: "9–10 January 2027: US–China truce expires". The truce now runs to 10 July 2027 (item 4).

Outside the 8-week window: SriLankan ACMI freighter contract from 1 March 2027 (item 5); CBP 30-day notice to the court after the 60 days, about 18 March 2027 (derived; item 4); FedEx Hong Kong–Clark from the end of March (item 5); CBP warning period ends 5 May 2027 (item 4); Freightos Nasdaq deadline 10 May 2027 (item 8); US–China truce to 10 July 2027 (item 4); second phase of Egypt's export-rebate programme from July 2027 (item 3); requested CBP delay to 31 July 2027 (Issue 006).
