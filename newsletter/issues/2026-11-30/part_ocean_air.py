"""Voyage 003 · ocean, Red Sea/Hormuz, carriers & costs, air, logistics pages. Imported by edition_content.py.
Every figure is from research/research_ocean.md or research/research_air_logistics.md (pages fetched 23–30 Nov 2026)."""
CN = "Container News"
GC = "gCaptain"
LS = "The Loadstar"
ACN = "Air Cargo News"
ST = "STAT Times"
FW = "FreightWaves"
SB = "Ship & Bunker"
SP = "Splash247"

SOURCES = {
    # ---------------- ocean
    "drewry": ("Drewry", "World Container Index – 26 Nov", "26 Nov 2026", "https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry"),
    "drewry19": ("Drewry", "World Container Index – 19 Nov (as read for Voyage 002)", "19 Nov 2026", "https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry"),
    "drewry_blank": ("Drewry", "Cancelled Sailings Tracker – 27 Nov", "27 Nov 2026", "https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/cancelled-sailings-tracker"),
    "freightos25": ("Freightos", "Transpac ocean rates finally ease; US tariff announcement coming – November 25, 2026 Update", "26 Nov 2026", "https://www.freightos.com/freight-resources/transpac-ocean-rates-finally-ease-us-tariff-announcement-coming-but-new-duties-could-be-months-away-november-25-2026-update/"),
    "xeneta27": ("Xeneta", "Weekly ocean freight market update, 27 November 2026", "27 Nov 2026", "https://www.xeneta.com/news/ocean-freight-market-update-2026-11-27"),
    "cn_msc_dec2": (CN, "MSC raises Far East freight rates to Europe, North Africa and Black Sea", "29 Nov 2026", "https://container-news.com/msc-raises-far-east-freight-rates-to-europe-north-africa-and-black-sea/"),
    "cn_msc_fak": (CN, "MSC raises December FAK rates to Mediterranean and Black Sea", "12 Nov 2026", "https://container-news.com/msc-raises-december-fak-rates-to-mediterranean-and-black-sea/"),
    "cn_maersk_pss": (CN, "Maersk raises Asia–Europe peak season surcharges", "26 Nov 2026", "https://container-news.com/maersk-raises-asia-europe-peak-season-surcharges/"),
    "cn_cma_sa": (CN, "CMA CGM sets new FAK rates from South Asia to Europe and North Africa", "29 Nov 2026", "https://container-news.com/cma-cgm-sets-new-fak-rates-from-south-asia-to-europe-and-north-africa/"),
    "cn_suez_rev": (CN, "Suez Canal revenues double as vessel traffic rises in November", "26 Nov 2026", "https://container-news.com/suez-canal-revenues-double-as-vessel-traffic-rises-in-november/"),
    "sca_hapag": ("Suez Canal Authority", "Adm. Rabiee discusses ways of promoting cooperation in fields of common interest", "23 Nov 2026", "https://www.suezcanal.gov.eg/English/MediaCenter/News/Pages/sca-23-11-2026.aspx"),
    "sca_evergreen": ("Suez Canal Authority", "Adm. Rabiee discusses mechanisms of increasing EVERGREEN's traffic through the Suez Canal", "29 Nov 2026", "https://www.suezcanal.gov.eg/English/MediaCenter/News/Pages/Sca_29-11-2026.aspx"),
    "cn_evergreen": (CN, "Evergreen eyes full return to Suez Canal as talks advance", "30 Nov 2026", "https://container-news.com/evergreen-eyes-full-return-to-suez-canal-as-talks-advance/"),
    "cn_fal1": (CN, "Ocean Alliance set to route FAL1 via Suez in both directions", "29 Nov 2026", "https://container-news.com/ocean-alliance-set-to-route-fal1-via-suez-in-both-directions/"),
    "cn_gemini": (CN, "Maersk and Hapag-Lloyd return three more Gemini services to Suez", "17 Nov 2026", "https://container-news.com/maersk-and-hapag-lloyd-return-three-more-gemini-services-to-suez/"),
    "gc_maersk_one": (GC + " / The Loadstar", "Maersk and ONE Eye Landmark Global North-South Shipping Alliance", "24 Nov 2026", "https://gcaptain.com/maersk-and-one-eye-landmark-global-north-south-shipping-alliance/"),
    "gc_houthi29": (GC + " / Reuters", "Houthis Threaten Saudi Red Sea Ports As Coalition Mounts 'Military Response'", "29 Nov 2026", "https://gcaptain.com/houthis-threaten-saudi-red-sea-ports-as-coalition-mounts-military-response/"),
    "gc_marsa": (GC + " / Reuters", "Armed Individuals Exit Ship Off Yemen With Crew Safe", "28 Nov 2026", "https://gcaptain.com/armed-individuals-exit-ship-off-yemen-with-crew-safe/"),
    "sp_marsa": (SP, "Somali pirates abandon hijacked boxship off Yemen", "30 Nov 2026", "https://splash247.com/somali-pirates-abandon-hijacked-boxship-off-yemen/"),
    "gc_cmtf": (GC, "Red Sea and Indian Ocean Nations Advance Plans for Combined Maritime Security Force", "25 Nov 2026", "https://gcaptain.com/red-sea-and-indian-ocean-nations-advance-plans-for-combined-maritime-security-force/"),
    "gc_hormuz24": (GC, "Four More Ships Attacked as Iran Widens Hormuz Crackdown to Tugboats", "24 Nov 2026", "https://gcaptain.com/four-more-ships-attacked-as-iran-widens-hormuz-crackdown-to-tugboats/"),
    "gc_swedish": (GC, "Swedish Club Urges Ships to Avoid Strait of Hormuz as Security Situation Deteriorates", "24 Nov 2026", "https://gcaptain.com/swedish-club-urges-ships-to-avoid-strait-of-hormuz-as-security-situation-deteriorates/"),
    "gc_vortexa": (GC + " / Bloomberg", "Hormuz Tanker Traffic Rises This Month Even as Attacks Increase", "26 Nov 2026", "https://gcaptain.com/hormuz-tanker-traffic-rises-this-month-even-as-attacks-increase/"),
    "gc_archer": (GC + " / Reuters", "US Disables Ship Trying To Leave Iran, As Tehran Vows To Confront Blockade", "28 Nov 2026", "https://gcaptain.com/us-disables-ship-trying-to-leave-iran-as-tehran-vows-to-confront-blockade/"),
    "sp_mines": (SP, "Iran claims fresh tanker strikes", "30 Nov 2026", "https://splash247.com/iran-claims-fresh-tanker-strikes/"),
    "cn_seaint": (CN, "Sea-Intelligence: Global Schedule Reliability Drops -3.7 PP M/M in October 2026", "30 Nov 2026", "https://container-news.com/sea-intelligence-global-schedule-reliability-drops-3-7-pp-m-m-in-october-2026/"),
    "cn_egal": (CN, "CMA CGM streamlines Baltic feeder and adds Antalya to EGAL", "28 Nov 2026", "https://container-news.com/cma-cgm-streamlines-baltic-feeder-and-adds-antalya-to-egal/"),
    "cn_zim_lbx": (CN, "ZIM restarts Levant Black Sea Express without Alexandria call", "27 Nov 2026", "https://container-news.com/zim-restarts-levant-black-sea-express-without-alexandria-call/"),
    "cn_jolly": (CN, "Messina Line adds Sohar call to Jolly Line service", "29 Nov 2026", "https://container-news.com/messina-line-adds-sohar-call-to-jolly-line-service/"),
    "cn_esl": (CN, "ESL launches IRC2 service linking India with Jeddah and Aqaba", "28 Nov 2026", "https://container-news.com/esl-launches-irc2-service-linking-india-with-jeddah-and-aqaba/"),
    "cn_msc_gulf": (CN, "MSC to launch Shaheen and restore Clanga as it shortens Shikra", "28 Nov 2026", "https://container-news.com/msc-to-launch-shaheen-and-restore-clanga-as-it-shortens-shikra/"),
    "sb_prices": (SB, "Bunker prices – Global 20 Ports Average (values dated 27 Nov)", "27 Nov 2026", "https://shipandbunker.com/prices"),
    "sb_prices20": (SB, "Bunker prices – Global 20 Ports Average (values dated 20 Nov, as read for Voyage 002)", "20 Nov 2026", "https://shipandbunker.com/prices"),
    "imo_cal": ("IMO", "Meeting summaries and calendar (MEPC 85)", "accessed 30 Nov 2026", "https://www.imo.org/en/MediaCentre/MeetingSummaries/Pages/Default.aspx"),
    "sp_imo": (SP, "All to play for as IMO convenes for crunch climate talks", "30 Nov 2026", "https://splash247.com/all-to-play-for-as-imo-convenes-for-crunch-climate-talks/"),
    "gc_s301": (GC + " / Bloomberg", "U.S. Targets China, EU With New Tariffs Citing Overcapacity", "25 Nov 2026", "https://gcaptain.com/u-s-targets-china-eu-with-new-tariffs-citing-overcapacity/"),
    "cn_scfi": (CN, "Container freight rates fall as Transpacific weakness deepens", "24 Nov 2026", "https://container-news.com/container-freight-rates-fall-as-transpacific-weakness-deepens/"),
    "cn_ningbo_me": (CN, "Ningbo–Middle East freight rates surge 453.5% YoY", "25 Nov 2026", "https://container-news.com/ningbo-middle-east-freight-rates-surge-453-5-yoy-as-container-shipping-enters-a-two-speed-market/"),
    "sp_tugs": (SP, "French ports brace for open-ended tugboat strike", "30 Nov 2026", "https://splash247.com/french-ports-brace-for-open-ended-tugboat-strike/"),
    "sp_aqaba": (SP, "Jordan extends relaxation of Aqaba container import rules", "30 Nov 2026", "https://splash247.com/jordan-extends-relaxation-of-aqaba-container-import-rules/"),
    "cn_hapag_tr": (CN, "Hapag-Lloyd suspends selected petroleum export bookings from Türkiye", "26 Nov 2026", "https://container-news.com/hapag-lloyd-suspends-selected-petroleum-export-bookings-from-turkiye/"),
    "cn_maersk24k": (CN, "Maersk confirms order for twelve 24,000 TEU containerships", "27 Nov 2026", "https://container-news.com/maersk-confirms-order-for-twelve-24000-teu-containerships/"),
    "cn_unctad": (CN, "UNCTAD sees maritime trade stalling as container volumes grow", "29 Nov 2026", "https://container-news.com/unctad-sees-maritime-trade-stalling-as-container-volumes-grow/"),
    "cn_msc_ss": (CN, "MSC to apply peak season surcharge on European short-sea trades", "29 Nov 2026", "https://container-news.com/msc-to-apply-peak-season-surcharge-on-european-short-sea-trades/"),
    # ---------------- air & logistics
    "iata_oct": ("IATA", "Air Cargo Demand Up 4.6% in October (Press Release No. 53)", "30 Nov 2026", "https://www.iata.org/en/pressroom/2026-releases/11-30-air-cargo-demand-up-in-october/"),
    "acn_rate7": (ACN, "Global average airfreight rate increases for seventh week (WorldACD wk 46)", "23 Nov 2026", "https://www.aircargonews.net/data/2026/11/global-average-airfreight-rate-increases-for-seventh-week/"),
    "st_rate47": (ST, "Transatlantic and Asia-US lanes drive air cargo rate surge (WorldACD wk 47)", "30 Nov 2026", "https://www.stattimes.com/air-cargo/transatlantic-and-asia-us-lanes-drive-air-cargo-rate-surge-12853433"),
    "acn_apac": (ACN, "APAC demand and rates remain high, but no seasonal peak", "30 Nov 2026", "https://www.aircargonews.net/data/2026/11/apac-demand-and-rates-remain-high-but-no-seasonal-peak/"),
    "acn_egy": (ACN, "EgyptAir Cargo launches Cardiff freighter flights", "30 Nov 2026", "https://www.aircargonews.net/freighter-operator/2026/11/egyptair-cargo-launches-cardiff-freighter-flights/"),
    "ls_redfri": (LS, "'Black Friday or Red Friday?' Ecommerce air hubs take a capacity hit", "27 Nov 2026", "https://theloadstar.com/black-friday-or-red-friday-ecommerce-air-hubs-take-a-capacity-hit/"),
    "acn_euhubs": (ACN, "EU cargo hubs see freighter capacity decline", "26 Nov 2026", "https://www.aircargonews.net/cargo-airport/2026/11/eu-cargo-hubs-see-freighter-capacity-decline/"),
    "acn_tpac": (ACN, "Freighters shift to the transpacific as Asia-Europe e-commerce falls", "24 Nov 2026", "https://www.aircargonews.net/editorial/2026/11/freighters-shift-to-the-transpacific-as-asia-europe-e-commerce-falls/"),
    "fw_shein": (FW, "Shein feels impact of EU import fees as revenue slides 6%", "25 Nov 2026", "https://www.freightwaves.com/news/shein-feels-impact-of-eu-import-fees-as-revenue-slides-6"),
    "iata_fuel": ("IATA", "Jet Fuel Price Monitor", "accessed 30 Nov 2026", "https://www.iata.org/en/publications/economics/fuel-monitor/"),
    "acn_2027": (ACN, "Air cargo volumes forecast to grow 2-4% and rates to slide in 2027", "23 Nov 2026", "https://www.aircargonews.net/supply-chains/2026/11/air-cargo-volumes-forecast-to-grow-2-4-and-rates-to-slide-in-2027/"),
    "ls_dawb": (LS, "Smaller forwarders struggle to secure alternative terms under IATA air waybill rules", "25 Nov 2026", "https://theloadstar.com/smaller-forwarders-struggle-to-secure-alternative-terms-under-iata-air-waybill-rules/"),
    "ls_nvidia": (LS, "Nvidia halts server shipments to Asian markets as new US export rules bite", "26 Nov 2026", "https://theloadstar.com/nvidia-halts-server-shipments-to-asian-markets-as-new-us-export-rules-bite/"),
    "fw_expd": (FW, "Been a long time: Expeditors meets analysts, discloses revenue shares", "27 Nov 2026", "https://www.freightwaves.com/news/been-a-long-time-expeditors-meets-analysts-discloses-revenue-shares"),
    "ls_belg": (LS, "Air traffic strike disrupts Liège and Brussels cargo ahead of Black Friday", "23 Nov 2026", "https://theloadstar.com/air-traffic-strike-disrupts-liege-and-brussels-cargo-ahead-of-black-friday/"),
    "ls_gru": (LS, "Brazil's biggest air cargo gateway hit by backlog as trucks wait days to unload", "25 Nov 2026", "https://theloadstar.com/brazils-biggest-air-cargo-gateway-hit-by-backlog-as-trucks-wait-days-to-unload/"),
    "acn_757": (ACN, "FAA orders inspections of Boeing 757 fuselage repairs", "25 Nov 2026", "https://www.aircargonews.net/freighter-operator/2026/11/faa-orders-inspections-of-some-boeing-757s-amid-fuselage-crack-concerns/"),
    "acn_norse": (ACN, "Norse Atlantic files for bankruptcy", "27 Nov 2026", "https://www.aircargonews.net/airlines/2026/11/norse-atlantic-files-for-bankruptcy/"),
    "acn_astral": (ACN, "Astral partners with Zeal to launch India-Kenya 767 freighter route", "27 Nov 2026", "https://www.aircargonews.net/freighter-operator/2026/11/astral-partners-with-zeal-to-launch-india-kenya-767-freighter-route/"),
    "acn_lhfra": (ACN, "Lufthansa Cargo to bring Frankfurt handling back in house", "23 Nov 2026", "https://www.aircargonews.net/ground-handler/2026/11/lufthansa-cargo-to-bring-frankfurt-handling-back-in-house/"),
    "st_inpost": (ST, "InPost completes €7.8bn consortium acquisition", "23 Nov 2026", "https://www.stattimes.com/logistics/inpost-completes-78bn-consortium-acquisition-1361376"),
    "ls_wtc": (LS, "WiseTech targets big forwarders for CargoWise price switch ahead of AI fee", "27 Nov 2026", "https://theloadstar.com/wisetech-targets-big-forwarders-for-cargowise-price-switch-ahead-of-ai-fee/"),
    "st_dsvcx": (ST, "DSV, Cathay Cargo commit to 13,155 tonnes of SAF", "26 Nov 2026", "https://www.stattimes.com/air-cargo/dsv-cathay-cargo-commit-to-13155-tonnes-of-saf-12842637"),
    "ls_bgd": (LS, "Bangladesh garment makers turn to airfreight as buyers shop elsewhere", "23 Nov 2026", "https://theloadstar.com/bangladesh-garment-makers-turn-to-airfreight-as-buyers-shop-elsewhere/"),
    "ls_africa": (LS, "New and expanding trade flows give African airfreight sector a boost", "23 Nov 2026", "https://theloadstar.com/new-and-expanding-trade-flows-give-african-airfreight-sector-a-boost/"),
}


def P(text, src=None, cls=""):
    return {"k": "p", "text": text, "src": src, "cls": cls}


def brief(tag, head, text, src, why_=None):
    b = {"k": "brief", "tag": tag, "head": head, "text": text if isinstance(text, list) else [text], "src": src}
    if why_:
        b["why"] = why_
    return b


# ------------------------------------------------------------------ ocean freight
p_ocean = {"section": "Ocean freight", "title": "Ocean freight", "label": "Rates · December tariffs · surcharges", "blocks": [
    {"k": "grid", "cols": "1.18fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Lead · Asia → Mediterranean", "head": "Up again, and up again in December",
         "deck": "For a second week every Asia–Med indicator rose while the global index fell. Carriers have already filed the next step for mid-December.",
         "text": [
             "Drewry's World Container Index fell 3% to $4,032 per 40ft on 26 November, its fifth weekly fall, because transpacific rates dropped again. Shanghai–Genoa, Drewry's closest proxy for Egypt's Mediterranean ports, rose 8% to $4,802, after 6% the week before. Shanghai–Rotterdam held at $3,485.",
             "Freightos, which last week still showed Asia–Med flat, now has it up 20% to about $5,200 per 40ft, with daily rates up another $300; it warns prices could “backslide in the near term”. Xeneta's average for Far East–Mediterranean was $5,114 on 26 November, $1,721 above North Europe. Xeneta's chief analyst expects Med spot to rise “a further 10-15% at the start of December”. That is a forecast, not a fact yet, and Xeneta also says Far East–Med capacity is up 6.7% on a month ago."
         ], "src": ["drewry", "freightos25", "xeneta27"],
         "why": "MSC's tariff to the East Med rises from $6,500 to $7,500 per 40ft on 15 December, and Maersk's Med peak surcharge from $1,500 to $2,000 on 14 December. Cargo that can sail from Asia before 14 December avoids both steps. The spread between tariff and market average is about $2,400, so there is room to negotiate, but not much time."},
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 66, "max": 8200, "prefix": "$",
         "sub": "US$ per 40ft · Asia → Egypt / East Med", "title": "Market vs December tariff",
         "legend": [["spot", "Spot index (market average)"], ["gold", "Published tariff (FAK)"]],
         "rows": [["Drewry · Shanghai → Genoa · 26 Nov", 4802, "spot"], ["Xeneta · Far East → Med · 26 Nov", 5114, "spot"],
                  ["Freightos FBX13 · Asia → Med · wk to ~23 Nov", 5200, "spot", "~$5,200"],
                  ["MSC FAK · Far East → E. Med · 1–14 Dec", 6500, "gold"], ["MSC FAK · Far East → E. Med · 15–31 Dec", 7500, "gold"]],
         "note": "Spot = weekly market averages. FAK = published base tariff; MSC's piracy-risk, Suez and carbon surcharges come on top.",
         "src": ["drewry", "xeneta27", "freightos25", "cn_msc_fak", "cn_msc_dec2"]},
        {"k": "chart", "type": "hbar", "width_mm": 66, "max": 5600, "prefix": "$",
         "sub": "Drewry WCI · US$ per 40ft", "title": "Genoa pulls away from Rotterdam",
         "rows": [["Shanghai → Genoa · 19 Nov", 4436, "spot"], ["Shanghai → Genoa · 26 Nov", 4802, "gold"],
                  ["Shanghai → Rotterdam · 19 Nov", 3496, "spot"], ["Shanghai → Rotterdam · 26 Nov", 3485, "gold"]],
         "note": "Genoa's premium over Rotterdam: $940 on 19 Nov, $1,317 on 26 Nov (our arithmetic).", "src": ["drewry19", "drewry"]},
    ]]},
    {"k": "space", "mm": 1.2},
    {"k": "table", "caption": "December rate actions to Egypt and the Med · as announced", "head": ["Carrier", "Trade", "Charge", "Amount (20' / 40')", "Effective"], "num_cols": [3],
     "rows": [
         {"cells": ["MSC", "Far East → East Med", "FAK", "$5,100 / $6,500", "1–14 Dec"], "src": ["cn_msc_fak"]},
         {"cells": ["MSC", "Far East → East Med", "FAK", "$5,600 / $7,500", "15–31 Dec"], "src": ["cn_msc_dec2"]},
         {"cells": ["MSC", "Far East → Algeria, Libya, Tunisia / Casablanca", "FAK", "$7,500 / $9,500 · $6,600 / $8,300", "15–31 Dec"], "src": ["cn_msc_dec2"]},
         {"cells": ["MSC", "Med surcharges outside the FAK", "Carbon / piracy / Suez", "$20 + $133 per TEU; piracy & Suez per 4 Nov advisory", "December"], "src": ["cn_msc_dec2"]},
         {"cells": ["Maersk", "Far East → Mediterranean", "Peak season surcharge", "$750 / $1,500 → $1,000 / $2,000", "PCD 14 Dec"], "src": ["cn_maersk_pss"]},
         {"cells": ["Maersk", "Far East → North Europe", "Peak season surcharge", "$500 / $1,000 → $750 / $1,500", "1 Dec → 14 Dec"], "src": ["cn_maersk_pss"]},
         {"cells": ["CMA CGM", "India, Sri Lanka, Pakistan → Med / N. Africa", "FAK (same per 20' or 40')", "$4,700–5,300 / $5,700–6,300", "15 Dec"], "src": ["cn_cma_sa"]},
         {"cells": ["Many carriers", "Asia → Med (Drewry's summary)", "FAK", "$6,400–6,800 per 40'", "1 Dec"], "src": ["drewry"]},
     ], "note": "As reported by Container News and Drewry; carriers' own sites could not be read. Maersk's notice does not list destination countries; we assume Egypt is in scope, as on 23 November. Maersk's PCD is the first-leg departure date at booking. CMA CGM's December Asia–Med tariff could not be verified."},
]}

# ------------------------------------------------------------------ Suez, Red Sea, Hormuz
p_straits = {"section": "Suez, Red Sea & Hormuz", "title": "Suez, Red Sea & Hormuz", "label": "Canal revenue doubles · threats spread", "blocks": [
    {"k": "grid", "cols": "1.2fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "The canal", "head": "Suez earns twice as much as a year ago",
         "deck": "November revenue doubled and more lines are coming back. In Yemen, the Houthis named Jeddah as a target for the second week running.",
         "text": [
             "The Suez Canal Authority's figures for 1–24 November show $593m in revenue, up 101.2% from $295m a year earlier, on 1,194 transits (+34.8%) and 72m net tonnes against 37m, Container News reports. On 29 November its chairman, Adm. Ossama Rabiee, met Evergreen's Egypt agent to discuss the line's “full return to the Suez Canal within the upcoming period”; no timetable was given.",
             "The Ocean Alliance's FAL1 will route its westbound leg via Suez too (DynaLiners), and Gemini's NE1 is due to make its first Suez sailing from Ningbo around 4 December.",
             "On 29 November the Houthis threatened Saudi Red Sea ports, “including Jeddah”, over what they said was a Saudi attack on the Ras Isa fuel terminal, Reuters reports; the coalition announced a “military response” without confirming a Ras Isa strike. In the Gulf of Aden, armed men boarded the boxship *Marsa Virgo* on 28 November, then left.",
         ], "src": ["cn_suez_rev", "sca_hapag", "sca_evergreen", "cn_evergreen", "cn_fal1", "cn_gemini", "gc_houthi29", "gc_marsa", "sp_marsa"],
         "why": "More canal traffic means more Port Said options, but the threat to Saudi ports is spreading. Keep Cape and war-risk clauses in Red Sea contracts, and ask what happens to Jeddah-bound boxes if calls are suspended."},
    ], [
        {"k": "tiles", "cols": 2, "items": [
            {"value": "$593m", "label": "Suez revenue, 1–24 Nov (+101.2% y/y)", "asof": "SCA via Container News", "src": ["cn_suez_rev"]},
            {"value": "1,194", "label": "Suez transits, 1–24 Nov (+34.8%)", "asof": "SCA via Container News", "src": ["cn_suez_rev"]},
            {"value": "60", "label": "ships through the canal last week (types not stated)", "asof": "Drewry, 26 Nov", "src": ["drewry"]},
            {"value": "30", "label": "Hapag-Lloyd transits, Aug–Nov", "asof": "SCA, 23 Nov", "src": ["sca_hapag"]},
        ]},
        {"k": "box", "kicker": "Gulf of Aden", "title": "Piracy creeps towards Yemen", "blocks": [
            P("Armed men boarded the Panama-flagged *Marsa Virgo* about 64 nm southwest of Balhaf on 28 November and left; the 19 crew are safe. Splash says the attack came from Yemeni territory rather than Somalia and counts at least 16 Somali piracy attacks since April; Reuters says it was not clear who was behind it. Regional states plan a combined task force, with its legal basis to be written in 2027.", ["sp_marsa", "gc_marsa", "gc_cmtf"]),
        ]},
    ]]},
    {"k": "rule"},
    {"k": "h", "text": "Hormuz: ten tankers hit in a week; traffic at a quarter of normal"},
    {"k": "flow", "n": 2, "blocks": [
        P("The Joint Maritime Information Center (JMIC) said seven tankers were struck in the Strait between 16 and 22 November; UKMTO then reported three more, plus a strike on a bulk carrier anchored off Khor Fakkan. JMIC counted 114 US-facilitated transits on 19–21 November, 38 a day, against about 138 a day in 2025, and about 218 ships waiting east of the Strait. The IMO counts 141 confirmed incidents in Hormuz and the wider region and 25 seafarer deaths. The Swedish Club told members to avoid non-essential transits.", ["gc_hormuz24", "gc_swedish"]),
        {"k": "tiles", "cols": 2, "items": [
            {"value": "38 / day", "label": "US-facilitated Hormuz transits, 19–21 Nov (2025: ~138)", "asof": "JMIC", "src": ["gc_hormuz24"]},
            {"value": "17", "label": "verified tanker strikes in November", "asof": "JMIC via Splash, 30 Nov", "src": ["sp_mines"]},
            {"value": "141", "label": "confirmed incidents in the region; 25 seafarers killed", "asof": "IMO, 23 Nov", "src": ["gc_hormuz24"]},
            {"value": "~218", "label": "ships waiting at anchor east of the Strait", "asof": "JMIC, 22 Nov", "src": ["gc_hormuz24"]},
        ]},
        P("US Central Command said it disabled the Palau-flagged *Pacific Archer* in the Gulf of Oman on 26 November after it left Bandar Abbas. An adviser to Iran's Supreme Leader said the Strait would not reopen and Iran would not let the blockade stand. Iran claimed four tankers hit mines on 28–29 November; JMIC recorded no newly confirmed attack. Iran also added 26 tugboats to its list of “non-compliant” vessels.", ["gc_archer", "sp_mines", "gc_hormuz24"]),
        {"k": "html", "html": '<div class="why"><b>Why it matters</b>Cargo for Jebel Ali or Dammam still moves only under US escort at about a quarter of normal traffic. For Egypt–Gulf cargo, keep planning on Khor Fakkan, Fujairah and Sohar with trucking: Messina now adds Sohar to its Alexandria–Jeddah Jolly Line (page 11).</div>'},
    ]},
]}

# ------------------------------------------------------------------ carriers & costs
p_costs = {"section": "Carriers & costs", "title": "Carriers & costs", "label": "Fuel · reliability · carbon · tariffs", "blocks": [
    {"k": "grid", "cols": "1fr 1fr", "gap": "8mm", "columns": [[
        brief("Fuel", "Bunkers fall again; surcharges don't", "Ship & Bunker's Global 20 Ports average put VLSFO at $824.50 a tonne on 27 November, $13.50 below a week earlier (Singapore $831.50, Rotterdam $687); Fujairah edged up to $804. MGO fell to $1,322. Brent was $90.84. MSC's December fuel surcharge stays at $304 per TEU inside its FAK.", ["sb_prices", "sb_prices20", "cn_msc_dec2"],
              "Ask carriers to show the fuel index behind every BAF or GFS line in December and January quotes."),
        {"k": "chart", "type": "hbar", "width_mm": 76, "max": 1000, "prefix": "$", "dp": 2,
         "sub": "Ship & Bunker · VLSFO, US$ per tonne", "title": "What a tonne of fuel costs now",
         "rows": [["Global 20 Ports · 20 Nov", 838.0, "spot"], ["Global 20 Ports · 27 Nov", 824.5, "gold"], ["Fujairah · 27 Nov", 804.0, "spot"],
                  ["Singapore · 27 Nov", 831.5, "spot"], ["Rotterdam · 27 Nov", 687.0, "spot"]],
         "note": "MGO averaged $1,322 per tonne on 27 November.", "src": ["sb_prices20", "sb_prices"]},
        brief("Carbon · IMO", "Climate talks open without a deal text", "MEPC 85 runs from 30 November to 4 December, IMO's calendar shows. The working group that met on 23–27 November “concluded without agreement on a compromise text”, Splash reports, making adoption of the Net-Zero Framework this week less likely; one path it describes is agreement in principle now, adoption in 2027 and entry into force in 2029.", ["imo_cal", "sp_imo"],
              "No global carbon charge on freight bills yet. EU ETS charges already apply: MSC's carbon review surcharge to the Med is $133 per TEU."),
        brief("Asia → Middle East", "Gulf-bound boxes cost five times last year", "Ningbo–Middle East rates averaged $5,243.69 per 40ft in October, up 453.5% year on year, Container News reports from DynaLiners data; the NCFI Red Sea lane was up 168.7%. Maersk's $1,000 per TEU peak surcharge from the Far East to the Middle East has applied since 16 November.", ["cn_ningbo_me"],
              "Asia–Gulf freight is now dearer than Asia–Med. For Gulf-bound cargo, compare a Red Sea gateway plus Saudi trucking (page 11)."),
    ], [
        brief("Reliability", "More than half of all ships arrived late", "Sea-Intelligence puts global schedule reliability at 46.6% in October, the lowest since September 2022; Maersk led the big carriers at 61.7%, Wan Hai trailed at 21.9%. By alliance, Gemini (66.3%) and MSC (65.7%) ran well ahead of Ocean (41.0%) and Premier (40.9%). Drewry expects 47 blank sailings out of 725 on the main East–West trades from 30 November to 3 January.", ["cn_seaint", "drewry_blank"],
              "For time-critical Asia–Egypt cargo, reliability is worth paying for: the gap between alliances is 25 points."),
        {"k": "chart", "type": "hbar", "width_mm": 76, "max": 80, "suffix": "%", "dp": 1,
         "sub": "Sea-Intelligence · on-time arrivals, Sep/Oct 2026", "title": "Who arrives on time",
         "rows": [["Gemini (Maersk, Hapag-Lloyd)", 66.3, "gold"], ["MSC", 65.7, "gold"], ["Ocean Alliance", 41.0, "spot"], ["Premier Alliance", 40.9, "spot"]],
         "note": "Global average, October: 46.6%. Not comparable with Drewry's East–West figure quoted in Voyage 002.", "src": ["cn_seaint"]},
        brief("Med ports", "A tug strike threat in France; Aqaba opens up", "French CGT maritime unions have called a 72-hour tug strike that could become open-ended; a 24-hour strike on 6 November halted vessel movements at Marseille-Fos. Jordan extended its suspension of the rule that containerised imports must enter via Aqaba. MSC adds a peak surcharge on European short-sea trades from 7 December.", ["sp_tugs", "sp_aqaba", "cn_msc_ss"],
              "Egypt–France services calling Fos may be delayed this week; ask for the vessel's tug status."),
        brief("Ships", "Maersk orders twelve 24,000 TEU ships", "Maersk confirmed twelve 24,000 TEU ships for delivery in 2030–31. UNCTAD expects seaborne trade to stall this year (0% after +1.9%) while container trade grows 3.3%.", ["cn_maersk24k", "cn_unctad"]),
    ]]},
]}

# ------------------------------------------------------------------ air cargo
p_air = {"section": "Air cargo", "title": "Air cargo", "label": "October data · rates · a new Cairo freighter", "blocks": [
    {"k": "grid", "cols": "1.2fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Air freight", "head": "Africa and the Middle East are the weak spots",
         "deck": "IATA's October figures show growth slowing in peak season. Egypt sits on the two weakest lane groups, and Gulf-linked rates are 70% above last year.",
         "text": [
             "Global air cargo demand rose 4.6% in October and capacity just 0.3%, IATA said today, down from 7.8% growth in September. African carriers were the weakest region, with demand down 3.4% and capacity down 8.3%; Middle Eastern carriers grew 1.9%. Europe–Middle East traffic fell 17.9% and Middle East–Asia 12.7%, both for an eighth month. IATA's chief economist said the slowdown “needs to be carefully watched” and that new US tariffs will add pressure.",
             "WorldACD's worldwide average rose for a seventh week to $3.49 per kg in week 46 (9–15 November), 32% above last year. In week 47, Middle East & South Asia origin rates rose 4% to $4.37 per kg, 70% up year on year, which WorldACD links to the US–Iran conflict. Europe–US averaged $4.58 per kg, up 66%, as transatlantic winter capacity fell about 15%.",
         ], "src": ["iata_oct", "acn_rate7", "st_rate47"],
         "why": "Gulf-hub routings stay expensive, and African carrier capacity is shrinking. For Egyptian exporters, direct freighters from Cairo and home-carrier space on Gulf carriers are the reliable options this winter."},
        {"k": "box", "kicker": "New from Cairo", "title": "EgyptAir Cargo flies a freighter to Cardiff", "blocks": [
            P("EgyptAir Cargo has started a Cairo–Cardiff service with an A330-200 converted freighter carrying about 60 tonnes. The first flight landed on 26 November with about 52 tonnes of farm produce and perishables. Swissport handles it, with trucking to other UK airports. The report gives two different frequencies: check the schedule before booking.", ["acn_egy"]),
        ]},
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 76, "max": 20, "suffix": "%", "dp": 1,
         "sub": "IATA · October 2026 · demand (CTK) year on year", "title": "Where air cargo grew, and shrank",
         "rows": [["Asia → North America", 13.5, "spot"], ["Latin American carriers", 10.3, "spot"], ["World", 4.6, "gold"], ["Middle Eastern carriers", 1.9, "spot"],
                  ["African carriers", -3.4, "gold", "−3.4%"], ["Middle East → Asia", -12.7, "spot", "−12.7%"], ["Europe → Middle East", -17.9, "spot", "−17.9%"]],
         "note": "Bars show the size of the change; negative values are marked −. Africa's capacity fell 8.3%.", "src": ["iata_oct"]},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "$3.49/kg", "label": "WorldACD global average, week 46", "delta": "▲ 2% w/w · +32% y/y", "dir": "up", "asof": "9–15 Nov", "src": ["acn_rate7"]},
            {"value": "$4.37/kg", "label": "MESA origin spot, week 47", "delta": "▲ 4% w/w · +70% y/y", "dir": "up", "asof": "16–22 Nov", "src": ["st_rate47"]},
            {"value": "−3.4%", "label": "African carriers' demand, October (capacity −8.3%)", "asof": "IATA", "src": ["iata_oct"]},
            {"value": "$142.29", "label": "Jet fuel per barrel, global average (−8.1% w/w)", "asof": "IATA monitor; week not dated", "src": ["iata_fuel"]},
        ]},
    ]]},
    {"k": "rule"},
    {"k": "flow", "n": 2, "blocks": [
        brief("2027 contracts", "Don't lock in November", "Xeneta expects air demand to grow 2–4% in 2027 and rates to fall 5–10%, mostly in the second half, but says rates hold near 2026 levels if the Middle East does not recover. Transport Intelligence advised shippers not to lock November rates into 12-month contracts.", ["acn_2027", "ls_redfri"],
              "Prefer shorter or index-linked terms for 2027 air contracts."),
        brief("Europe", "Freighters leave the e-commerce hubs", "Aevean says freighter capacity from Asia and the Middle East into Europe fell 15% year on year in the two weeks to 24 November: Budapest −36%, Paris CDG −27%, Liège −24%, while Cologne rose 16%. Rotate data show EU e-commerce imports still 39% below June in October.", ["ls_redfri", "acn_tpac"]),
    ]},
]}

# ------------------------------------------------------------------ the logistics business
p_logi = {"section": "The logistics business", "title": "The logistics business", "label": "Liability · e-commerce · AI · deals", "blocks": [
    {"k": "grid", "cols": "1fr 1fr", "gap": "8mm", "columns": [[
        {"k": "box", "kicker": "Rockit's read", "title": "What changed for forwarders this week", "blocks": [
            P("First, small forwarders cannot get airlines to change the new Direct Air Waybill liability terms, so we confirm each carrier's terms before tendering. Second, the biggest e-commerce seller is moving Europe's parcels into bulk freight and local warehouses: the model for Egyptian online sellers to the EU."),
        ]},
        {"k": "space", "mm": 3},
        brief("Liability", "DAWB: big forwarders get exemptions, small ones don't", "Some airlines are agreeing other liability terms with large forwarders under IATA's revised Direct Air Waybill framework, The Loadstar reports, but smaller forwarders lack the leverage. Under the rules, in force since 1 July, a forwarder tendering for a shipper named on the airline's waybill takes on that shipper's obligations unless agreed otherwise. IATA declined to answer questions; FIATA renewed its call for a review on 23 November.", ["ls_dawb"],
              "Egyptian exports paid by letter of credit often name the shipper on the airline's waybill. Get each airline's terms in writing and check your insurance covers shipper-type liability."),
        brief("E-commerce", "Shein's Europe sales fall 27.6%", "Shein's European revenue fell 27.6% to $2.98bn in Q3 after it raised prices to absorb the EU's €3 per-item duty and €2 handling fee. Its local warehouses already handle more than 40% of European deliveries, heading for about 50% by year-end.", ["fw_shein"]),
        brief("Hubs", "Strikes and backlogs", "A national strike closed Belgian airspace on 23 November, the 11th to hit it in 11 months; about 70 Liège flights were affected. São Paulo Guarulhos built a backlog after a police operation. The FAA ordered inspections of some Boeing 757 fuselage repairs from 28 December; more than 250 of about 450 757s in service are freighters.", ["ls_belg", "ls_gru", "acn_757"],
              "For perishables to Europe, keep Amsterdam or Frankfurt as a fallback to Liège and Brussels."),
    ], [
        {"k": "table", "caption": "Deals and moves · 20–27 Nov", "head": ["Company", "What happened"],
         "rows": [
             {"cells": ["Lufthansa Cargo ← Fiege", "Buys Fiege's Frankfurt cargo-handling unit; antitrust approval pending; €600m hub upgrade"], "src": ["acn_lhfra"]},
             {"cells": ["InPost", "€7.8bn takeover by Advent, FedEx and partners completed; delisted"], "src": ["st_inpost"]},
             {"cells": ["WiseTech (CargoWise)", "Offers 16 big forwarders “Value Packs” pricing tied to AI labour savings; one has signed"], "src": ["ls_wtc"]},
             {"cells": ["Expeditors", "Technology is 35% of gross revenue; CFO: AI is “absolutely” driving results"], "src": ["fw_expd"]},
         ]},
        brief("AI cargo", "US chip licences bite", "Since 19 November the US requires licences for some advanced chips to Malaysia, Singapore, Thailand, Indonesia and Brazil. The Loadstar, citing the FT, reports that Nvidia told partners to stop shipping servers with its chips to the four Asian countries; the companies did not comment and no volumes were given.", ["ls_nvidia"],
              "If AI hardware flows slow, freighters could return to other lanes in 2027. A possibility to watch, not a forecast."),
        brief("Sourcing", "Bangladesh loses $254m of orders", "Bangladesh's garment exporters' association says buyers moved confirmed orders for 59 million garments, worth $254m, to other countries after weeks of wage unrest; factories are paying for air freight to keep the rest.", ["ls_bgd"],
              "An opening for Egyptian apparel exporters, who are days, not weeks, from European buyers."),
    ]]},
    {"k": "p", "text": "Africa view: Kenya Airways says African air cargo growth is structural, not a spill-over from ocean disruption; IATA's October data show African carriers' demand down 3.4%.", "src": ["ls_africa", "iata_oct"]},
]}
