"""Voyage 004 · ocean, Red Sea/Hormuz, carriers & costs, air, logistics pages. Imported by edition_content.py.
Every figure is from research/research_ocean.md or research/research_air_logistics.md (pages fetched 30 Nov–6 Dec 2026)."""
CN = "Container News"
GC = "gCaptain"
LS = "The Loadstar"
ACN = "Air Cargo News"
ST = "STAT Times"
FW = "FreightWaves"
SB = "Ship & Bunker"

SOURCES = {
    # ---------------- ocean
    "drewry": ("Drewry", "World Container Index - 03 Dec", "3 Dec 2026", "https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry"),
    "drewry_cst": ("Drewry", "Cancelled Sailings Tracker - 04 Dec", "4 Dec 2026", "https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/cancelled-sailings-tracker"),
    "freightos": ("Freightos", "New tariffs could spur more frontloading – December 1, 2026 Update", "1 Dec 2026", "https://www.freightos.com/freight-resources/new-tariffs-could-spur-more-frontloading-december-1-2026-update/"),
    "xeneta": ("Xeneta", "Weekly ocean freight market update, 4 December 2026", "4 Dec 2026", "https://www.xeneta.com/news/ocean-freight-market-update-2026-12-04"),
    "ls_fak": (LS, "Shippers should brace for spot rate hikes and tighter space pre-Xmas", "4 Dec 2026", "https://theloadstar.com/shippers-should-brace-for-spot-rate-hikes-and-tighter-space-pre-xmas/"),
    "cn_cma_pss": (CN, "CMA CGM sets December peak season surcharges for North Europe and West Africa", "2 Dec 2026", "https://container-news.com/cma-cgm-sets-december-peak-season-surcharges-for-north-europe-and-west-africa/"),
    "cn_cma_isc": (CN, "CMA CGM raises Indian subcontinent–Gulf FAK rates by US$1,000 per container", "1 Dec 2026", "https://container-news.com/cma-cgm-raises-indian-subcontinent-gulf-fak-rates-by-us1000-per-container/"),
    "cn_msc_dec2": (CN, "MSC raises second-half December FAK rates from the Far East to the Mediterranean", "27 Nov 2026", "https://container-news.com/msc-raises-second-half-december-fak-rates-from-far-east-to-mediterranean/"),
    "cn_maersk_pss": (CN, "Maersk raises peak season surcharges from the Far East to North Europe and the Mediterranean", "27 Nov 2026", "https://container-news.com/maersk-raises-peak-season-surcharges-from-far-east-to-north-europe-and-mediterranean/"),
    "sca_nov": ("Suez Canal Authority", "Adm. Rabiee discusses ways of promoting cooperation with the Secretary-General of the ICS (November statistics)", "3 Dec 2026", "https://www.suezcanal.gov.eg/English/MediaCenter/News/Pages/Sca_3-12-2026.aspx"),
    "ls_premier": (LS, "Premier Alliance to route two more Asia-Europe services through Suez", "2 Dec 2026", "https://theloadstar.com/premier-alliance-to-route-two-more-asia-europe-services-through-suez/"),
    "ls_gemini": (LS, "Gemini partners to cut more port calls as congestion drags down reliability", "1 Dec 2026", "https://theloadstar.com/gemini-partners-to-cut-more-port-calls-as-congestion-drags-down-reliability/"),
    "cn_dhl": (CN, "DHL Multimodal OceanExpress returns to Suez Canal route", "30 Nov 2026", "https://container-news.com/dhl-multimodal-oceanexpress-returns-to-suez-canal-route/"),
    "gc_pirates": (GC, "Pirates Abandon Containership in Gulf of Aden, All Crew Safe", "30 Nov 2026", "https://gcaptain.com/pirates-abandon-containership-in-gulf-of-aden-all-crew-safe/"),
    "gc_baltic": (GC + " / Reuters", "Russian Cargo Ship Feared Sunk Near Egypt After Crew Rescued", "1 Dec 2026", "https://gcaptain.com/russian-cargo-ship-feared-sunk-near-egypt-after-crew-rescued/"),
    "gc_imo151": (GC, "IMO Confirms More Than 150 Ship Incidents as Attacks Surge Around Strait of Hormuz", "3 Dec 2026", "https://gcaptain.com/imo-confirms-more-than-150-ship-incidents-as-attacks-surge-around-strait-of-hormuz/"),
    "gc_glasgow": (GC, "LNG Carrier Struck by Projectile in Strait of Hormuz", "2 Dec 2026", "https://gcaptain.com/lng-carrier-struck-by-projectile-in-strait-of-hormuz/"),
    "gc_fujairah": (GC + " / Reuters", "Tanker Struck By Unidentified Projectile Off UAE", "5 Dec 2026", "https://gcaptain.com/tanker-struck-by-unidentified-projectile-off-uae/"),
    "gc_centcom": (GC, "U.S. Destroys Second Iranian Mine-Laying Drone as Hormuz Threat Persists", "4 Dec 2026", "https://gcaptain.com/u-s-destroys-second-iranian-mine-laying-drone-as-hormuz-threat-persists/"),
    "gc_toll": (GC, "Growing Ship Traffic Signals Acceptance of Iran's Hormuz Toll Scheme", "3 Dec 2026", "https://gcaptain.com/people-are-willing-to-accept-the-iranian-traffic-system-lloyds-list-intelligence/"),
    "cn_liverpool": (CN, "Major container lines turn to Liverpool amid UK port congestion", "4 Dec 2026", "https://container-news.com/major-container-lines-turn-to-liverpool-amid-uk-port-congestion/"),
    "cn_rijeka": (CN, "Maersk routes cargo via Indjija and Leget amid Rijeka congestion", "6 Dec 2026", "https://container-news.com/maersk-routes-cargo-via-indjija-and-leget-amid-rijeka-congestion/"),
    "cn_emed2": (CN, "CMA CGM drops Antalya and Iskenderun from EMED2 service", "6 Dec 2026", "https://container-news.com/cma-cgm-drops-antalya-and-iskenderun-from-emed2-service/"),
    "cn_sokhna": (CN, "Sokhna gains new shipping links as CU Lines exits China–Philippines slot agreement", "5 Dec 2026", "https://container-news.com/sokhna-gains-new-shipping-links-as-cu-lines-exits-china-philippines-slot-agreement/"),
    "cn_folk": (CN, "Folk Maritime adds Yang Ming and Arkas as slot charterers between Egypt and Jeddah", "5 Dec 2026", "https://container-news.com/folk-maritime-adds-yang-ming-and-arkas-as-slot-charterers-between-egypt-and-jeddah/"),
    "cn_rex": (CN, "CU Lines to operate Red Sea Express alone after X-Press Feeders exits", "5 Dec 2026", "https://container-news.com/cu-lines-to-operate-red-sea-express-alone-after-x-press-feeders-exits/"),
    "cn_irc2": (CN, "Emirates Shipping Line and Wan Hai to launch India–Red Sea service", "5 Dec 2026", "https://container-news.com/emirates-shipping-line-and-wan-hai-to-launch-india-red-sea-service/"),
    "cn_maersk_fee": (CN, "Maersk revises export booking fees for worldwide shipments", "1 Dec 2026", "https://container-news.com/maersk-revises-export-booking-fees-for-worldwide-shipments/"),
    "sb_prices": (SB, "Bunker prices (Global 20 Ports, Fujairah, Singapore, Rotterdam), values dated 4 Dec", "fetched 6 Dec 2026", "https://shipandbunker.com/prices"),
    "cn_mabux": (CN, "MABUX: Bunker prices face downward pressure in December", "2 Dec 2026", "https://container-news.com/mabux-bunker-prices-face-downward-pressure-in-december/"),
    "cn_one_obs": (CN, "ONE revises bunker surcharge for first quarter 2027", "2 Dec 2026", "https://container-news.com/one-revises-bunker-surcharge-for-first-quarter-2027/"),
    "gc_mepc85": (GC, "IMO pushes global shipping emissions deal into 2027", "4 Dec 2026", "https://gcaptain.com/imo-pushes-global-shipping-emissions-deal-into-2027-as-net-zero-framework-remains-in-limbo/"),
    "ics_mepc85": ("Hellenic Shipping News / ICS", "ICS Welcomes Progress Towards Global GHG Reduction Agreement for International Shipping", "5 Dec 2026", "https://www.hellenicshippingnews.com/ics-welcomes-progress-towards-global-ghg-reduction-agreement-for-international-shipping/"),
    "wsc_mepc85": ("Hellenic Shipping News / WSC", "WSC: IMO progress puts emissions deal back within reach", "5 Dec 2026", "https://www.hellenicshippingnews.com/wsc-progress-at-imo-puts-global-emissions-agreement-back-within-reach-but-key-elements-remain-to-be-defined/"),
    "imo_cal": ("IMO", "Marine Environment Protection Committee (MEPC 85), 30 November to 4 December 2026: meeting summary", "fetched 6 Dec 2026", "https://www.imo.org/en/mediacentre/meetingsummaries/pages/mepc-85-meeting-summary.aspx"),
    "zw_jed": ("Zawya / Reuters", "Yemen's Houthis say they attacked Saudi Arabia's Jeddah port", "30 Nov 2026", "https://www.zawya.com/en/world/yemens-houthis-say-they-attacked-saudi-arabias-jeddah-port-2621295"),
    "zw_hl": ("Zawya / Reuters", "Hapag-Lloyd to make full return to Suez Canal in early 2027, CEO says", "1 Dec 2026", "https://www.zawya.com/en/business/hapag-lloyd-to-make-full-return-to-suez-canal-in-early-2027-ceo-says-2665490"),
    "gc_fmc": (GC, "FMC launches enforcement action against MSC and ZIM over undisclosed shipping agreement", "3 Dec 2026", "https://gcaptain.com/fmc-launches-enforcement-action-against-msc-and-zim-over-undisclosed-shipping-agreement/"),
    "gc_dardanelles": (GC, "Russian shadow fleet tanker strikes bridge, temporarily shutting Dardanelles to shipping", "2 Dec 2026", "https://gcaptain.com/russian-shadow-fleet-tanker-strikes-bridge-temporarily-shutting-dardanelles-to-shipping/"),
    # ---------------- air & logistics
    "xen_air": ("Xeneta", "Is lower airfreight growth in November the first sign of a weakening market?", "4 Dec 2026", "https://www.xeneta.com/news/is-lower-global-airfreight-growth-in-november-the-first-sign-of-a-weakening-market"),
    "tac_dec": ("TAC Index", "Jet fuel prices fall, but air freight rates keep rising", "2 Dec 2026", "https://www.tacindex.com/air-freight-rates-costs-latest-december-2026/"),
    "acn_novhigh": (ACN, "Airfreight rates on key lanes reach high for the year in November", "3 Dec 2026", "https://www.aircargonews.net/data/2026/12/airfreight-rates-on-key-lanes-reach-high-for-the-year-in-november/"),
    "acn_tariff": (ACN, "Proposed US tariffs could ramp up pressure on air cargo", "2 Dec 2026", "https://www.aircargonews.net/supply-chains/2026/12/proposed-us-tariff-could-ramp-up-pressure-on-air-cargo/"),
    "acn_dimerco": (ACN, "Dimerco warns Taiwan-US AI air cargo boom unlikely to repeat in 2027", "2 Dec 2026", "https://www.aircargonews.net/supply-chains/2026/12/dimerco-warns-taiwan-us-ai-air-cargo-boom-unlikely-to-repeat-in-2027/"),
    "acn_usimport": (ACN, "New US import rule puts forwarders and supply chains at risk", "3 Dec 2026", "https://www.aircargonews.net/freight-forwarder/2026/12/new-us-import-rule-puts-forwarders-and-supply-chains-at-risk/"),
    "st_afa": (ST, "AfA urges CBP to delay new foreign importer rules", "4 Dec 2026", "https://www.stattimes.com/air-cargo/afa-urges-cbp-to-delay-new-foreign-importer-rules-12864776"),
    "ls_mum": (LS, "Mumbai airfreight rates soar as freighters divert from airport bottlenecks", "30 Nov 2026", "https://theloadstar.com/mumbai-airfreight-rates-soar-as-freighters-divert-from-airport-bottlenecks/"),
    "acn_afkl": (ACN, "AF KLM Cargo temporarily shifts freighters from Navi Mumbai to Bengaluru", "2 Dec 2026", "https://www.aircargonews.net/cargo-airport/2026/12/af-klm-cargo-temporarily-shifts-freighters-from-navi-mumbai-to-bengaluru/"),
    "acn_lh_nmi": (ACN, "Lufthansa Cargo to gradually resume Navi Mumbai freighter flights", "30 Nov 2026", "https://www.aircargonews.net/airlines/2026/11/lufthansa-cargo-to-gradually-resume-navi-mumbai-freighter-flights/"),
    "st_myf": (ST, "My Freighter starts weekly fresh produce flights from Cairo to Liège", "1 Dec 2026", "https://www.stattimes.com/air-cargo/my-freighter-starts-weekly-fresh-produce-flights-from-cairo-to-li%C3%A8ge-12857601"),
    "ls_wash": (LS, "Air freight's new growth engine has a Washington problem", "4 Dec 2026", "https://theloadstar.com/air-freights-new-engine-has-a-washington-problem/"),
    "acn_fedex": (ACN, "FedEx signs up for 777-8Fs and 777Fs to replace MD-11Fs", "2 Dec 2026", "https://www.aircargonews.net/editorial/2026/12/fedex-signs-up-for-777-8fs-and-777fs-to-replace-md-11fs/"),
    "ls_777": (LS, "Widebody freighters in demand as 777 monthly dry lease-rate tops $800,000 a month", "3 Dec 2026", "https://theloadstar.com/widebody-freighters-in-demand-as-777-leases-top-800000-a-month/"),
    "acn_tk": (ACN, "Turkish Cargo eyes China further with Shenzhen Airport MoU", "1 Dec 2026", "https://www.aircargonews.net/editorial/2026/12/turkish-cargo-eyes-china-further-with-shenzhen-airport-mou/"),
    "st_dhlbw": (ST, "DHL networks handle record volumes during Black Week 2026", "2 Dec 2026", "https://www.stattimes.com/air-cargo/dhl-networks-handle-record-volumes-during-black-week-2026-12858717"),
    "ls_eaf": (LS, "Shifting trade flows bring airfreight opportunities for East Africa", "1 Dec 2026", "https://theloadstar.com/shifting-trade-flows-bring-airfreight-opportunities-for-east-africa/"),
    "ls_wtc": (LS, "'WiseTech is not for sale', says spokesman, as rumours fly", "2 Dec 2026", "https://theloadstar.com/wisetech-is-not-for-sale-says-spokesman-as-rumours-fly/"),
    "ls_fos": (LS, "Freightos faces shareholder showdown as founder turns up the heat", "3 Dec 2026", "https://theloadstar.com/freightos-faces-shareholder-showdown-as-founder-turns-up-the-heat/"),
    "st_dachser": (ST, "DACHSER and HPT acquire majority stake in JN Spedition", "1 Dec 2026", "https://www.stattimes.com/logistics/dachser-and-hpt-acquire-majority-stake-in-jn-spedition-12857510"),
    "acn_delmar": (ACN, "Delmar acquires assets of TullTrans Global Logistics", "1 Dec 2026", "https://www.aircargonews.net/business/2026/12/delmar-acquires-assets-of-tulltrans-global-logistics/"),
}


def P(text, src=None, cls=""):
    return {"k": "p", "text": text, "src": src, "cls": cls}


def brief(tag, head, text, src, why_=None):
    b = {"k": "brief", "tag": tag, "head": head, "text": text if isinstance(text, list) else [text], "src": src}
    if why_:
        b["why"] = why_
    return b


# ------------------------------------------------------------------ ocean freight
p_ocean = {"section": "Ocean freight", "title": "Ocean freight", "label": "The Med climbs · the 15 December round", "blocks": [
    {"k": "grid", "cols": "1.18fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Lead · Asia → Mediterranean", "head": "December's increases stuck",
         "deck": "Every Asia–Med indicator jumped this week, the global index rose for the first time in six weeks, and carriers have another round filed for 15 December.",
         "text": [
             "Drewry's World Container Index rose 7% to $4,308 per 40ft on 3 December, its first rise after five weekly falls, “driven by higher rates on the Asia–Europe trade route”. Shanghai–Genoa, Drewry's closest proxy for Egypt's Mediterranean ports, rose 16% to $5,577; Shanghai–Rotterdam rose 15% to $3,994. Drewry expects rates to rise further in the coming weeks.",
             "Xeneta's Far East–Mediterranean average reached $6,048 per 40ft on 3 December, against $3,839 into North Europe; its chief analyst Peter Sand says “the peak has not yet been reached”. Freightos has Asia–Med up 28% since mid-November, with daily rates “approaching $5,800”, a level last seen in mid-August. The Loadstar says the 1 December tariff increases “largely stuck”, and forwarders expect spot rates to stay high for the rest of the year.",
         ], "src": ["drewry", "xeneta", "freightos", "ls_fak"],
         "why": "The market is now closing on the published tariff: the gap between MSC's 15 December East Med rate ($7,500) and Xeneta's average ($6,048) is about $1,450, down from about $2,400 a week ago (our arithmetic). Cargo that sails from Asia before 14 December still avoids Maersk's and MSC's next steps."},
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 66, "max": 8200, "prefix": "$",
         "sub": "US$ per 40ft · Asia → Egypt / East Med", "title": "Market vs December tariff",
         "legend": [["spot", "Spot index (market average)"], ["gold", "Published tariff (FAK)"]],
         "rows": [["Drewry · Shanghai → Genoa · 3 Dec", 5577, "spot"], ["Freightos FBX13 · Asia → Med · daily, 1 Dec", 5800, "spot", "~$5,800"],
                  ["Xeneta · Far East → Med · 3 Dec", 6048, "spot"],
                  ["MSC FAK · Far East → E. Med · 1–14 Dec", 6500, "gold"], ["MSC FAK · Far East → E. Med · 15–31 Dec", 7500, "gold"]],
         "note": "Spot = market averages. FAK = published base tariff; MSC's piracy-risk, Suez and carbon surcharges come on top.",
         "src": ["drewry", "freightos", "xeneta", "cn_msc_dec2"]},
        {"k": "chart", "type": "hbar", "width_mm": 66, "max": 6400, "prefix": "$",
         "sub": "Drewry WCI · US$ per 40ft", "title": "Genoa climbs faster than Rotterdam",
         "rows": [["Shanghai → Genoa · 26 Nov", 4802, "spot"], ["Shanghai → Genoa · 3 Dec", 5577, "gold"],
                  ["Shanghai → Rotterdam · 26 Nov", 3485, "spot"], ["Shanghai → Rotterdam · 3 Dec", 3994, "gold"]],
         "note": "Genoa's premium over Rotterdam: $1,317 on 26 Nov, $1,583 on 3 Dec (our arithmetic).", "src": ["drewry"]},
    ]]},
    {"k": "space", "mm": 4},
    {"k": "table", "caption": "December rate actions to Egypt and the Med · as announced", "head": ["Carrier", "Trade", "Charge", "Amount (20' / 40')", "Effective"], "num_cols": [3],
     "rows": [
         {"cells": ["MSC", "Far East → East Med", "FAK", "$5,600 / $7,500", "15–31 Dec"], "src": ["cn_msc_dec2"]},
         {"cells": ["Maersk", "Far East → Mediterranean", "Peak season surcharge", "$1,000 / $2,000", "PCD 14 Dec"], "src": ["cn_maersk_pss"]},
         {"cells": ["CMA CGM", "Asia → North Europe", "Peak season surcharge", "$800 per TEU", "loaded from 14 Dec"], "src": ["cn_cma_pss"]},
         {"cells": ["CMA CGM", "Indian subcontinent ↔ Gulf", "FAK", "+$1,000 per container", "1 Dec"], "src": ["cn_cma_isc"]},
         {"cells": ["Several carriers", "Asia → Europe and Med", "FAK + PSS", "next round", "15 Dec"], "src": ["ls_fak"]},
         {"cells": ["Maersk", "Exports from Egypt", "Booking fee", "$47 / $94 (special equipment)", "reported 1 Dec"], "src": ["cn_maersk_fee"]},
     ], "note": "As reported by Container News and The Loadstar; carriers' own notices could not be read. MSC's and Maersk's mid-December figures were reported on 27 November and no change was found this week. Maersk's booking fee: $94 applies to open-top and flat-rack units; its start date was not legible on the page we read."},
    {"k": "kicker", "text": "Around the market · latest readings"},
    {"k": "tiles", "cols": 4, "items": [
        {"value": "$6,515", "label": "Far East → Med, Xeneta mid-high (where shippers pay up for space)", "delta": "▲ 19.7% w/w", "dir": "up", "asof": "3 Dec", "src": ["xeneta"]},
        {"value": "$3,522", "label": "Asia → North Europe, Freightos FBX", "delta": "level, 1 Dec", "dir": "flat", "asof": "Freightos", "src": ["freightos"]},
        {"value": "~$7,500", "label": "Asia → US West Coast, Freightos FBX", "delta": "▼ 7% w/w", "dir": "down", "asof": "1 Dec", "src": ["freightos"]},
        {"value": "$855", "label": "Gap between Xeneta's Med mid-high and mid-low (was $486)", "delta": "a widening spread", "dir": "flat", "asof": "3 Dec", "src": ["xeneta"]},
    ]},
]}

# ------------------------------------------------------------------ Suez, Red Sea, Hormuz
p_straits = {"section": "Suez, Red Sea & Hormuz", "title": "Suez, Red Sea & Hormuz", "label": "A $780m November · Gulf attacks spread", "blocks": [
    {"k": "grid", "cols": "1.2fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "The canal", "head": "Suez's best November in years: $780m",
         "deck": "Full-month figures confirm the canal's income has doubled. Gemini is back in full; the Premier Alliance follows from January.",
         "text": [
             "The Suez Canal Authority says 1,550 ships transited in November, up 33.6% on a year earlier, carrying 94.4m net tonnes (+95%) and paying $780m, against $380m in November 2025 (+105%).",
             "Alphaliner says Gemini, the Maersk–Hapag-Lloyd network, has now moved its whole Far East–Europe network back to Suez, The Loadstar reports; Hapag-Lloyd's CEO told Reuters its own return will be complete in the first quarter. The Premier Alliance (HMM, ONE, Yang Ming) will send its FE3 loop through the canal from 5 January and FP2 from 9 February; its Mediterranean services are already back in the Red Sea.",
             "In the Red Sea we found no verified attack on a merchant ship in the week. The Houthis said on 29 November that they attacked Jeddah port; Saudi Arabia has not confirmed it, and we found no report of damage or of a carrier suspending Jeddah calls. Pirates who boarded a boxship in the Gulf of Aden left it on 30 November with all crew safe, and naval reporting centres put the piracy risk season at December to March.",
         ], "src": ["sca_nov", "ls_gemini", "zw_hl", "ls_premier", "zw_jed", "gc_pirates"],
         "why": "More big ships through Suez means more Port Said and Damietta options from Asia, and shorter transit times. It also means more capacity on Asia–Europe, which in time should cap rates. Keep war-risk clauses on Red Sea legs: Jeddah has gone from threatened port to claimed target."},
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 70, "max": 900, "prefix": "$", "suffix": "m", "dp": 0,
         "sub": "Suez Canal Authority · November revenue", "title": "The canal's income has doubled",
         "rows": [["November 2025", 380, "spot"], ["November 2026", 780, "gold"]],
         "note": "Transits 1,160 → 1,550 (+33.6%); net tonnage 48.8m → 94.4m (+95%).", "src": ["sca_nov"]},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "1,550", "label": "Suez transits in November (+33.6% y/y)", "asof": "SCA, 3 Dec", "src": ["sca_nov"]},
            {"value": "5 Jan", "label": "Premier Alliance FE3 first Suez transit", "asof": "The Loadstar", "src": ["ls_premier"]},
            {"value": "19 days", "label": "DHL OceanExpress Shenzhen → Koper via Suez", "asof": "Container News", "src": ["cn_dhl"]},
            {"value": "Dec–Mar", "label": "Gulf of Aden piracy risk season", "asof": "JMIC via gCaptain", "src": ["gc_pirates"]},
        ]},
        {"k": "box", "kicker": "Off Egypt's coast", "title": "A Russian ship feared sunk off El Alamein", "blocks": [
            P("Reuters reports that the sanctioned Russian ro-ro *Baltic Leader*, bound for Port Said, is presumed sunk about 180 km north of El Alamein after an attack on 11 November that unnamed sources attribute to Ukraine; its 15 crew were rescued. Reuters could not confirm the attack, and neither Russia nor Ukraine commented.", ["gc_baltic"]),
        ]},
    ]]},
    {"k": "rule"},
    {"k": "h", "text": "Hormuz: attacks reach the Fujairah anchorages"},
    {"k": "flow", "n": 2, "blocks": [
        P("The IMO now counts 151 confirmed ship incidents in and around the Strait since 28 February, and 26 seafarers killed. An LNG carrier, the *Glasgow*, was hit by a projectile on 2 December, and on 4–5 December UKMTO reported three tanker incidents east of Fujairah, in the Gulf of Oman, outside the Strait; crews were reported safe. UKMTO counted 339 transits in the week to 25 November, about 65% below pre-war levels.", ["gc_imo151", "gc_glasgow", "gc_fujairah"]),
        {"k": "tiles", "cols": 2, "items": [
            {"value": "151", "label": "confirmed incidents in the region; 26 seafarers killed", "asof": "IMO, 3 Dec", "src": ["gc_imo151"]},
            {"value": "239", "label": "ships on Iran's “non-compliant” list (was 126)", "asof": "Ambrey via gCaptain", "src": ["gc_toll"]},
        ]},
        P("US Central Command says its forces destroyed Iranian mine-laying sea drones on 29 November and 3 December and that the main transit routes “remain clear of sea mines”. Iran's Revolutionary Guards said several tankers hit mines; Reuters could not verify those claims. Lloyd's List Intelligence says about 30% of monthly transits on Iran's northern route are now ships not linked to Iran.", ["gc_centcom", "gc_toll"]),
        {"k": "html", "html": '<div class="why"><b>Why it matters</b>The Gulf of Oman ports that Egypt–Gulf cargo has been using to avoid Hormuz, such as Fujairah and Khor Fakkan, are now within range too. Ask for war-risk cover terms on any Gulf leg, and keep a Saudi Red Sea landbridge option for Gulf cargo.</div>'},
    ]},
]}

# ------------------------------------------------------------------ carriers & costs
p_costs = {"section": "Carriers & costs", "title": "Carriers & costs", "label": "Carbon deal delayed · fuel · congestion", "blocks": [
    {"k": "grid", "cols": "1fr 1fr", "gap": "8mm", "columns": [[
        brief("Carbon · IMO", "No global carbon price for shipping until 2030", "The IMO's environment committee (MEPC 85, 30 November–4 December) did not adopt the Net-Zero Framework. gCaptain reports that the new path is a draft legal text in January, possible adoption in October 2027, entry into force in 2029 and application from 1 January 2030. The shipping chambers ICS and WSC welcomed the progress; WSC says liner shipping has invested more than $200bn in over 1,350 dual-fuel ships.", ["gc_mepc85", "ics_mepc85", "wsc_mepc85", "imo_cal"],
              "No global carbon charge on freight bills before 2030. EU ETS charges already apply on Europe voyages and, from 10 December, on relays via Damietta and Abu Qir (page 10)."),
        {"k": "chart", "type": "hbar", "width_mm": 76, "max": 1000, "prefix": "$", "dp": 2,
         "sub": "Ship & Bunker · VLSFO, US$ per tonne · 4 Dec", "title": "What a tonne of fuel costs now",
         "rows": [["Global 20 Ports · 27 Nov", 824.5, "spot"], ["Global 20 Ports · 4 Dec", 818.0, "gold"], ["Fujairah", 799.5, "spot"],
                  ["Singapore", 838.0, "spot"], ["Rotterdam", 655.0, "spot"]],
         "note": "MGO averaged $1,291.50 per tonne; Brent $91.47 a barrel on 4 December.", "src": ["sb_prices"]},
        brief("Fuel", "Bunkers drift lower; Q1 surcharges reset", "VLSFO averaged $818 a tonne across Ship & Bunker's Global 20 Ports on 4 December, down $6.50 in a week; Fujairah was $799.50. The MABUX world index fell $86 in November. ONE has published its first-quarter 2027 bunker surcharges, effective 1 January.", ["sb_prices", "cn_mabux", "cn_one_obs"],
              "Ask every carrier for the fuel index behind its Q1 2027 BAF before signing contracts."),
    ], [
        brief("Capacity", "Fewer cancelled sailings, more congestion", "Drewry expects 37 of 723 sailings on the main East–West trades to be cancelled between 7 December and 10 January, 5%; only 16% of them are on Asia–North Europe and the Med. Hapag-Lloyd's CEO says port congestion is now the main challenge. Lines are switching UK calls to Liverpool, and Maersk is moving Rijeka cargo by rail to inland Serbian and Hungarian terminals.", ["drewry_cst", "ls_gemini", "cn_liverpool", "cn_rijeka"],
              "Ships are sailing, but they queue at European ports. Allow extra days at destination for exports to the UK and the Adriatic."),
        {"k": "chart", "type": "vbar", "width_mm": 76, "height_mm": 34, "min": 0, "max": 8000, "prefix": "$", "dp": 0, "kind": "gold",
         "sub": "Xeneta · Far East spot, US$ per 40ft · 3 Dec", "title": "From the Far East, the Med now pays most into Europe",
         "rows": [["→ North Europe", 3839], ["→ Med", 6048], ["→ US West Coast", 7484]],
         "note": "Transpacific rates fell; Asia–Europe and Med rose (Xeneta).", "src": ["xeneta"]},
        brief("Regulators", "US regulator acts against MSC and ZIM", "The US Federal Maritime Commission has ordered MSC and ZIM to show cause over an unfiled 2024 agreement it says covers capacity and blank sailings; responses are due 2 February. No wrongdoing has been determined.", ["gc_fmc"]),
        brief("Black Sea", "Dardanelles shut for a night", "A sanctioned Russian tanker sailing in ballast from Egypt to Georgia lost power and hit a pier of the Çanakkale Bridge on 1 December; traffic through the Dardanelles was suspended until it was refloated on 2 December.", ["gc_dardanelles"],
              "Egypt–Black Sea services can lose a day to such closures; build slack into wheat and steel schedules."),
    ]]},
    {"k": "space", "mm": 2},
    {"k": "kicker", "text": "Capacity and cost · four readings"},
    {"k": "tiles", "cols": 4, "items": [
        {"value": "37 / 723", "label": "East–West sailings cancelled, 7 Dec–10 Jan (5%)", "asof": "Drewry, 4 Dec", "src": ["drewry_cst"]},
        {"value": "3%", "label": "Gemini's projected blank-sailing rate, the lowest", "asof": "Drewry", "src": ["drewry_cst"]},
        {"value": "4 ships", "label": "freed by Premier's FE3 and FP2 Suez return (15→13, 21→19)", "asof": "Alphaliner via The Loadstar", "src": ["ls_premier"]},
        {"value": "$825.35", "label": "MABUX world VLSFO index end-November (was $911.35)", "delta": "▼ $86 in November", "dir": "down", "asof": "Container News, 2 Dec", "src": ["cn_mabux"]},
    ]},
]}

# ------------------------------------------------------------------ air cargo
p_air = {"section": "Air cargo", "title": "Air cargo", "label": "Peak-season highs · a Cairo–Liège freighter", "blocks": [
    {"k": "grid", "cols": "1.2fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Air freight", "head": "Rates hit the year's highs as demand cools",
         "deck": "November air rates topped every peak since 2024, while volume growth halved. Analysts read it as a market near its turning point.",
         "text": [
             "Xeneta's November figures show air cargo demand up 3% year on year, down from 6% in October, with capacity flat. Its global spot rate rose 8% in the month to $3.50 per kg, 32% above last year. Asia–Europe capacity routed via the Middle East is still 22% below a year ago. Xeneta asks whether this is “the first sign of a weakening market”.",
             "TAC Index's global Baltic Air Freight Index rose 8.9% in the four weeks to 30 November and is 26.2% higher than a year ago, above every peak since 2024. Hong Kong–North America averaged $8.29 per kg, Frankfurt–North America $3.28 (+51.9%). Jet fuel fell for a fifth week, about 26% in a month, though still 58% dearer than a year ago, TAC says, citing IATA and Platts.",
         ], "src": ["xen_air", "tac_dec", "acn_novhigh"],
         "why": "Rates are at their peak while demand is slowing: a poor moment to fix 12-month air contracts. For 2027, prefer shorter or index-linked terms, and keep Gulf-hub routings under review while Middle East capacity is 22% down."},
        {"k": "box", "kicker": "New from Cairo", "title": "A weekly fresh-produce freighter to Liège", "blocks": [
            P("My Freighter has started a weekly freighter from Cairo to Liège for fresh fruit and vegetables, STAT Times reports. The report does not give the aircraft, the payload or the first flight date, so check the schedule before booking.", ["st_myf"]),
        ]},
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 76, "max": 9, "prefix": "$", "suffix": "/kg", "dp": 2,
         "sub": "Air spot rates, November 2026 · US$ per kg", "title": "What a kilo costs to fly",
         "rows": [["Hong Kong → North America (TAC)", 8.29, "spot"], ["NE Asia → North America (Xeneta)", 6.88, "spot"],
                  ["Hong Kong → Europe (TAC)", 5.86, "spot"], ["Global spot (Xeneta)", 3.50, "gold"], ["Frankfurt → North America (TAC)", 3.28, "spot"]],
         "note": "TAC figures are November monthly averages; Xeneta's are November spot averages.", "src": ["acn_novhigh", "xen_air"]},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "$3.50/kg", "label": "Global air spot rate, November (Xeneta)", "delta": "▲ 8% m/m · +32% y/y", "dir": "up", "asof": "4 Dec", "src": ["xen_air"]},
            {"value": "+3%", "label": "Air demand growth, November (October +6%)", "asof": "Xeneta", "src": ["xen_air"]},
            {"value": "−22%", "label": "Asia–Europe capacity routed via the Middle East", "asof": "Xeneta", "src": ["xen_air"]},
            {"value": "−26%", "label": "Jet fuel, month to 27 Nov (+58% y/y)", "asof": "TAC, citing IATA/Platts", "src": ["tac_dec"]},
        ]},
        {"k": "space", "mm": 3},
        {"k": "panel", "kicker": "Looking ahead", "title": "Xeneta's view of 2027", "blocks": [
            P("Xeneta expects air demand to grow 2–4% in 2027 and supply 3–5%, with rates 5–10% lower, mostly in the second half “as Gulf capacity returns”. Asia–Europe is “the main drag”: China's low-value and e-commerce exports to Europe fell 55% year on year in October, after the EU's €3 per-item duty and €2 handling fee.", ["xen_air"]),
        ]},
    ]]},
    {"k": "rule"},
    {"k": "flow", "n": 2, "blocks": [
        brief("US imports", "A new US rule for foreign importers from 5 January", "From 5 January foreign companies acting as US Importer of Record must be validated under the US customs security programme CTPAT, or use a validated broker, the Airforwarders Association says; CBP found more than 60,000 non-compliant foreign importers and only 643 of 3,100 active brokers validated. The association asked for a delay to 31 July 2027.", ["acn_usimport", "st_afa"],
              "Egyptian exporters who sell to the US on delivered (DDP) terms act as importer of record. Check your US broker's CTPAT status now."),
        brief("Mumbai", "India's airfreight hub jams", "Freighters are avoiding Navi Mumbai's new airport and ex-Mumbai rates are up at least 20% since September, The Loadstar reports. Lufthansa Cargo restarted Navi Mumbai freighters on 5 December; Air France-KLM moved its freighters to Bengaluru.", ["ls_mum", "acn_lh_nmi", "acn_afkl"],
              "Indian inputs for Egyptian factories flown via Mumbai may take longer and cost more until spring."),
    ]},
]}

# ------------------------------------------------------------------ the logistics business
p_logi = {"section": "The logistics business", "title": "The logistics business", "label": "US tariffs · AI cargo · fleets · deals", "blocks": [
    {"k": "grid", "cols": "1fr 1fr", "gap": "8mm", "columns": [[
        {"k": "box", "kicker": "Rockit's read", "title": "What changed for forwarders this week", "blocks": [
            P("Two US decisions matter for our exporters. New Section 301 tariffs could push Asian air cargo into a pre-tariff rush, and the new importer-of-record rule from 5 January affects anyone selling to the US on delivered terms. Neither touches Egyptian goods directly; both change the US competitive picture."),
        ]},
        {"k": "space", "mm": 3},
        brief("Tariffs", "A rush before the new US duties", "Air analytics firm Aevean estimates that about 69% of US air imports by weight from the 14 economies named in the proposed Section 301 tariffs would face higher duties. Dimerco expects air demand to spike before Christmas and after New Year; comments on the proposals close on 5 January and hearings start in late January.", ["acn_tariff", "acn_dimerco"],
              "Egypt is not on the list. Egyptian apparel and home textiles could look cheaper to US buyers if the duties are finalised."),
        brief("AI cargo", "Data centres are now 5% of air cargo", "Aevean puts data-centre air cargo at about 107,000 tonnes a month, roughly 5% of global volume, The Loadstar reports in an analysis piece; Dimerco warns the Taiwan–US AI boom will not repeat in 2027.", ["ls_wash", "acn_dimerco"]),
        brief("Peak season", "DHL's Black Week record", "DHL Express handled more than 10.2m shipments in Black Week, about 23% more than in a typical week, and DHL's German parcel network handled about 12.8m parcels on 1 December, its busiest day of the year, STAT Times reports.", ["st_dhlbw"],
              "Express networks into Europe are at peak load through mid-December. Book samples and urgent parts early and allow extra days."),
    ], [
        {"k": "table", "caption": "Deals and moves · 30 Nov–4 Dec", "head": ["Company", "What happened"],
         "rows": [
             {"cells": ["FedEx", "Orders 8 Boeing 777Fs and 8 777-8Fs to replace MD-11s by 2032"], "src": ["acn_fedex"]},
             {"cells": ["Turkish Cargo", "Signs MoU with Shenzhen airport; seven weekly freighters"], "src": ["acn_tk"]},
             {"cells": ["Dachser and HPT", "Buy 60% of Danish forwarder JN Spedition"], "src": ["st_dachser"]},
             {"cells": ["Delmar", "Buys the assets of TullTrans Global Logistics"], "src": ["acn_delmar"]},
             {"cells": ["WiseTech", "Denies reports that it is for sale"], "src": ["ls_wtc"]},
             {"cells": ["Freightos", "Founder challenges the board before the 16 Dec AGM"], "src": ["ls_fos"]},
         ]},
        brief("Freighters", "Converted 777s lease for over $800,000 a month", "Appraiser IBA puts monthly leases for converted 777 freighters “well north” of $800,000, and estimates the Middle East conflict hit about 12% of capacity; IATA data cited by IBA show Middle East–Europe traffic down 16.6% in January–August.", ["ls_777"],
              "Widebody freighter capacity stays scarce and expensive into 2027. Charters out of Cairo will not get cheaper soon."),
        brief("Africa", "East African exporters find new lanes", "DHL Express says its new-energy business in sub-Saharan Africa is up 20% year on year, including solar exports from Kenya and Nigeria to the US; Kenya Airways says flowers, fruit and vegetables to Europe remain its strongest demand.", ["ls_eaf"]),
    ]]},
    {"k": "space", "mm": 2},
    {"k": "kicker", "text": "Air and logistics in four numbers"},
    {"k": "tiles", "cols": 4, "items": [
        {"value": "16", "label": "widebody freighters ordered by FedEx to replace MD-11s", "asof": "Air Cargo News, 2 Dec", "src": ["acn_fedex"]},
        {"value": "107,000 t", "label": "data-centre air cargo a month, about 5% of global volume", "asof": "Aevean via The Loadstar", "src": ["ls_wash"]},
        {"value": "~12%", "label": "of global air cargo capacity hit by the Middle East conflict at the start", "asof": "IBA via The Loadstar", "src": ["ls_777"]},
        {"value": "69%", "label": "of US air imports by weight from the 14 economies facing higher duties", "asof": "Aevean via Air Cargo News", "src": ["acn_tariff"]},
    ]},
]}
