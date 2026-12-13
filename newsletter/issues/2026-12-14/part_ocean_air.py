"""Voyage 005 · ocean, Suez/Red Sea/Hormuz, carriers & costs, air, logistics pages. Imported by edition_content.py.
Every figure is from research/research_ocean.md or research/research_air_logistics.md (pages fetched 7–13 Dec 2026).
A few earlier pages are cited only for notices still in force (marked in the source dates)."""
CN = "Container News"
GC = "gCaptain"
LS = "The Loadstar"
ACN = "Air Cargo News"
ST = "STAT Times"
FW = "FreightWaves"
SB = "Ship & Bunker"
HSN = "Hellenic Shipping News"

SOURCES = {
    # ---------------- ocean rates
    "drewry": ("Drewry", "World Container Index - 10 Dec", "10 Dec 2026", "https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry"),
    "drewry_prev": ("Drewry", "World Container Index - 03 Dec (read for Voyage 004)", "3 Dec 2026", "https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry"),
    "drewry_cst": ("Drewry", "Cancelled Sailings Tracker - 11 Dec", "11 Dec 2026", "https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/cancelled-sailings-tracker"),
    "drewry_rsdt": ("Drewry", "Red Sea Diversion Tracker - 08 Dec", "8 Dec 2026", "https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/red-sea-diversion-tracker"),
    "xeneta": ("Xeneta", "Weekly ocean freight market update 11 December 2026: schedule reliability plummets", "11 Dec 2026", "https://www.xeneta.com/news/ocean-freight-market-update-2026-12-11"),
    "freightos": ("Freightos", "Asia – Europe ocean rates climbing, while transpac cools – December 8, 2026 Update", "8 Dec 2026", "https://www.freightos.com/freight-resources/asia-europe-ocean-rates-climbing-while-transpac-cools-december-8-2026-update/"),
    "ls_spot": (LS, "Spot rates diverge, but costs set to rise during 'pre-peak season ramp-up'", "11 Dec 2026", "https://theloadstar.com/spot-rates-diverge-but-costs-set-to-rise-during-pre-peak-season-ramp-up/"),
    "cn_msc_fak": (CN, "MSC raises Far East freight rates to Europe, North Africa and Black Sea · notice in force", "30 Nov 2026", "https://container-news.com/msc-raises-far-east-freight-rates-to-europe-north-africa-and-black-sea/"),
    "cn_maersk_pss": (CN, "Maersk raises Asia–Europe peak season surcharges · notice in force", "26 Nov 2026", "https://container-news.com/maersk-raises-asia-europe-peak-season-surcharges/"),
    "cn_cma_med": (CN, "CMA CGM sets new FAK rates from South Asia to Europe and North Africa · notice in force", "29 Nov 2026", "https://container-news.com/cma-cgm-sets-new-fak-rates-from-south-asia-to-europe-and-north-africa/"),
    "cn_cma_pss": (CN, "CMA CGM sets December peak season surcharges for North Europe and West Africa · notice in force", "2 Dec 2026", "https://container-news.com/cma-cgm-sets-december-peak-season-surcharges-for-north-europe-and-west-africa/"),
    # ---------------- Suez, networks, capacity
    "cn_one_sca": (CN, "ONE and Suez Canal Authority agree on gradual resumption of shipping services", "10 Dec 2026", "https://container-news.com/one-and-suez-canal-authority-agree-on-gradual-resumption-of-shipping-services/"),
    "gc_glut": (GC + " / Bloomberg", "Container Shipping Windfall Year Set to Give Way to Vessel Glut", "9 Dec 2026", "https://gcaptain.com/container-shipping-windfall-year-set-to-give-way-to-vessel-glut/"),
    "cn_fe4": (CN, "Premier Alliance schedules FE4 return via Suez Canal", "13 Dec 2026", "https://container-news.com/premier-alliance-schedules-fe4-return-via-suez-canal/"),
    "maersk_eu": (HSN + " / Maersk", "Maersk Europe Market Update December 2026", "8 Dec 2026", "https://www.hellenicshippingnews.com/maersk-europe-market-update-december-2026/"),
    "maersk_ap": (HSN + " / Maersk", "Maersk Asia Pacific Market Update December 2026", "8 Dec 2026", "https://www.hellenicshippingnews.com/maersk-asia-pacific-market-update-december-2026/"),
    "cn_blanks": (CN, "Maersk announces blank sailings on Far East Asia to Europe services", "13 Dec 2026", "https://container-news.com/maersk-announces-blank-sailings-on-far-east-asia-to-europe-services/"),
    "cn_si": (CN, "Sea-Intelligence: East-West Capacity Breaks Historical Ceilings", "10 Dec 2026", "https://container-news.com/sea-intelligence-east-west-capacity-breaks-historical-ceilings/"),
    "feport": (HSN + " / FEPORT", "ETS Review: port and maritime logistics stakeholders and T&E call for action to prevent relay transhipment relocation", "11 Dec 2026", "https://www.hellenicshippingnews.com/ets-review-port-and-maritime-logistics-sector-stakeholders-and-ngo-te-call-for-meaningful-action-to-prevent-relay-transhipment-relocation-maintain-the-environmental-integrity-of-eu-ets-and-preserve/"),
    "sb_prices": (SB, "Bunker prices (Global 20 Ports, Fujairah, Singapore, Rotterdam, Piraeus), values dated 11 Dec", "fetched 13 Dec 2026", "https://shipandbunker.com/prices"),
    "sb_prev": (SB, "Bunker prices, values dated 4 Dec (read for Voyage 004)", "fetched 6 Dec 2026", "https://shipandbunker.com/prices"),
    # ---------------- Egypt ports & services (ocean desk)
    "cn_one_syria": (CN, "ONE extends network to Syria and consolidates Korea–Japan services", "12 Dec 2026", "https://container-news.com/one-extends-network-to-syria-and-consolidates-korea-japan-services/"),
    "cn_srx": (CN, "Heung-A and Sinokor to take slots on weekly Far East–Red Sea service", "6 Dec 2026", "https://container-news.com/heung-a-and-sinokor-to-take-slots-on-weekly-far-east-red-sea-service/"),
    "cn_beyond": (CN, "Beyond Suez: How container carriers are reshaping the Red Sea market", "9 Dec 2026", "https://container-news.com/beyond-suez-how-container-carriers-are-reshaping-the-red-sea-market/"),
    "cn_bluenile": (CN, "Maersk to launch weekly Blue Nile service between India and Saudi Arabia", "7 Dec 2026", "https://container-news.com/maersk-to-launch-weekly-blue-nile-service-between-india-and-saudi-arabia/"),
    "cn_alex": (CN, "Alexandria port discuss maritime and trade cooperation with the port of Beirut", "10 Dec 2026", "https://container-news.com/alexandria-port-discuss-maritime-and-trade-cooperation-with-the-port-of-beirut/"),
    # ---------------- security
    "gc_six": (GC, "Six Tankers Attacked in Four Days as U.S. Disables Blockade Runner and Loses F-16 Near Hormuz", "7 Dec 2026", "https://gcaptain.com/six-tankers-attacked-in-four-days-as-u-s-disables-blockade-runner-and-loses-f-16-near-hormuz/"),
    "gc_lng": (GC + " / Bloomberg", "Qatari LNG Tanker Attack Threatens Recovery in Exports", "8 Dec 2026", "https://gcaptain.com/qatari-lng-tanker-attack-threatens-recovery-in-exports/"),
    "mi_ummslal": ("Marine Insight", "Qatar Blames Iran For Attack On LNG Carrier Umm Slal In Strait Of Hormuz", "9 Dec 2026", "https://www.marineinsight.com/umm-slal-lng-carrier-hormuz-attack/"),
    "imo_me": ("IMO", "Middle East: highlighted (confirmed) incidents, as at 11 December", "fetched 13 Dec 2026", "https://www.imo.org/en/mediacentre/hottopics/pages/middle-east-highlighted-incidents.aspx"),
    "gc_centcom": (GC, "CENTCOM Says 4,500 Ships Have Transited Hormuz Under U.S. Military Protection", "9 Dec 2026", "https://gcaptain.com/centcom-says-4500-ships-have-transited-hormuz-under-u-s-military-protection/"),
    "gc_forum": (GC + " / Reuters", "U.S. Presses for More Hormuz Transits But Offers No Additional Military Support, Sources Say", "10 Dec 2026", "https://gcaptain.com/u-s-presses-for-more-hormuz-transits-but-offers-no-additional-military-support-sources-say/"),
    "gc_sts": (GC + " / Bloomberg", "Oil Tanker Shuttling Shifts Toward Oman as Fujairah Risks Mount", "10 Dec 2026", "https://gcaptain.com/oil-tanker-shuttling-shifts-toward-oman-as-fujairah-risks-mount/"),
    "gc_sidikerir": (GC + " / Bloomberg", "Oil Loading Resumes at Key Mediterranean Port for Saudi Crude", "11 Dec 2026", "https://gcaptain.com/oil-loading-resumes-at-key-mediterranean-port-for-saudi-crude/"),
    "gc_un": (GC, "UN Leaders Urge Protection for Seafarers Facing Attacks—and Job Retaliation", "10 Dec 2026", "https://gcaptain.com/un-leaders-urge-protection-for-seafarers-facing-attacks-and-job-retaliation/"),
    "mi_filipino": ("Marine Insight", "Six Filipino Seafarers Refuse To Sail Through Red Sea Over Armed Conflict Threat", "9 Dec 2026", "https://www.marineinsight.com/filipino-seafarers-refuse-red-sea-voyage/"),
    # ---------------- air
    "st_wacd": (ST, "WorldACD reports November air freight rate surge", "7 Dec 2026", "https://www.stattimes.com/air-cargo/worldacd-reports-november-air-freight-rate-surge-12873062"),
    "acn_diverge": (ACN, "Air cargo rates and volumes diverge in November", "7 Dec 2026", "https://www.aircargonews.net/data/2026/12/air-cargo-rates-and-volumes-diverge-in-november/"),
    "ls_hitech": (LS, "Hi-tech still soaking up airfreight capacity ahead of supply-demand imbalance", "7 Dec 2026", "https://theloadstar.com/hi-tech-still-soaking-up-airfreight-capacity-ahead-of-supply-demand-imbalance/"),
    "acn_iata27": (ACN, "IATA: Air cargo volume and rate growth to ease next year", "8 Dec 2026", "https://www.aircargonews.net/data/2026/12/iata-air-cargo-volume-and-rate-growth-to-ease-next-year/"),
    "st_iata_comp": (ST, "Air cargo gains price competitiveness despite rising yields", "10 Dec 2026", "https://www.stattimes.com/air-cargo/air-cargo-gains-price-competitiveness-despite-rising-yields-12896737"),
    "st_ai37": (ST, "AI boom pushes air cargo's share of global trade value to 37%", "10 Dec 2026", "https://www.stattimes.com/air-cargo/ai-boom-pushes-air-cargos-share-of-global-trade-value-to-37-12896628"),
    "ls_grey": (LS, "Prepare for air cargo volatility, as black swans become grey swans", "10 Dec 2026", "https://theloadstar.com/prepare-for-air-cargo-volatility-as-black-swans-become-grey-swans/"),
    "ls_asiaeu": (LS, "Demand the greatest threat to airlines serving Asia-Europe in 2027", "11 Dec 2026", "https://theloadstar.com/demand-the-greatest-threat-to-airlines-serving-asia-europe-in-2027/"),
    "acn_fra": (ACN, "Frankfurt cargo volumes feel the e-commerce pinch", "11 Dec 2026", "https://www.aircargonews.net/cargo-airport/2026/12/frankfurt-cargo-volumes-feel-the-e-commerce-pinch/"),
    "iata_fuel": ("IATA", "Jet Fuel Price Monitor (undated weekly reading)", "fetched 13 Dec 2026", "https://www.iata.org/en/publications/economics/fuel-monitor/"),
    "iata_km": ("IATA", "IATA Study Finds 73.3 Million Extra Kilometers Flown During Middle East Airspace Disruption", "8 Dec 2026", "https://www.iata.org/en/pressroom/2026-releases/12-08-iata-study-finds-73-million-extra-kilometers-flown-during-middle-east-airspace-disruption/"),
    "iata_funds": ("IATA", "Airline Blocked Funds Remain Concentrated in Africa and Middle East, with Algeria the Largest Concern", "9 Dec 2026", "https://www.iata.org/en/pressroom/2026-releases/12-09-airline-blocked-funds-remain-concentrated-africa-middle-east-algeria-largest-concern/"),
    "acn_astral": (ACN, "Astral Aviation adds Nairobi-Muscat freighter service", "10 Dec 2026", "https://www.aircargonews.net/freighter-operator/2026/12/astral-aviation-adds-nairobi-muscat-freighter-service/"),
    "ls_transnet": (LS, "'Factories standing still' after cyber hit at Transnet brings cargo chaos to ports", "9 Dec 2026", "https://theloadstar.com/factories-standing-still-after-cyber-hit-at-transnet-brings-cargo-chaos-to-ports/"),
    "acn_ai": (ACN, "Record high for AI-related air cargo volumes", "10 Dec 2026", "https://www.aircargonews.net/data/2026/12/record-high-for-ai-related-air-cargo-volumes/"),
    "ls_cbp": (LS, "Industry hits back at US CBP dash to tighten rules for importers", "8 Dec 2026", "https://theloadstar.com/industry-hits-back-at-us-cbp-dash-to-tighten-rules-for-importers/"),
    "acn_2027": (ACN, "Busy start predicted for 2027 due to US trade policy and early Chinese new year", "8 Dec 2026", "https://www.aircargonews.net/supply-chains/2026/12/busy-start-predicted-for-2027-due-to-us-trade-policy-and-early-chinese-new-year/"),
    "fw_korean": (FW, "Korean Air takes smorgasbord approach to freighter fleet", "9 Dec 2026", "https://www.freightwaves.com/news/korean-air-takes-smorgasbord-approach-to-freighter-fleet"),
    "st_msr": (ST, "EgyptAir Cargo launches Cairo–Cardiff freighter service", "7 Dec 2026", "https://www.stattimes.com/air-cargo/egyptair-cargo-launches-cairocardiff-freighter-service-12873138"),
    "fw_dhl": (FW, "DHL discloses system hacked by outside party", "11 Dec 2026", "https://www.freightwaves.com/news/dhl-discloses-system-hacked-by-outside-party"),
    "fw_geodis": (FW, "Geodis acquires Deret Group's core logistics business in France", "9 Dec 2026", "https://www.freightwaves.com/news/geodis-acquires-deret-groups-core-logistics-business-in-france"),
    "fw_passport": (FW, "Passport Global to acquire UK e-commerce shipper with parent company help", "11 Dec 2026", "https://www.freightwaves.com/news/passport-global-to-acquire-uk-e-commerce-shipper-with-parent-company-help"),
}


def P(text, src=None, cls=""):
    return {"k": "p", "text": text, "src": src, "cls": cls}


def brief(tag, head, text, src, why_=None):
    b = {"k": "brief", "tag": tag, "head": head, "text": text if isinstance(text, list) else [text], "src": src}
    if why_:
        b["why"] = why_
    return b


# ------------------------------------------------------------------ ocean freight
p_ocean = {"section": "Ocean freight", "title": "Ocean freight", "label": "The Med near $7,000 · the 14–15 December round", "blocks": [
    {"k": "grid", "cols": "1.18fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Lead · Asia → Mediterranean", "head": "The Med edges towards $7,000",
         "deck": "Asia–Med rates rose for a fourth week, more slowly on two indices and sharply on the third. The next carrier increases take effect on 14 and 15 December.",
         "text": [
             "Drewry's World Container Index “edged up 1%” to $4,358 per 40ft on 10 December. Shanghai–Genoa, Drewry's closest proxy for Egypt's Mediterranean ports, rose 4% to $5,793, after 16% the week before; Shanghai–Rotterdam rose 6% to $4,244. Drewry says carriers are “pushing through FAK increases in mid-December” ahead of contract season and Lunar New Year, and still expects rates to rise.",
             "Xeneta's Far East–Mediterranean average was $6,246 on 10 December. Its chief analyst Peter Sand sees “signs the rate spike into Europe is starting to run out of gas”, but says the mid-December increases into the Med “could still see spot rates threaten USD 7,000” and set a new high for 2026. Freightos is already there: its daily Asia–Med rates were “past $7,000” in the week of 8 December, up more than 50% since mid-November, with demand that “has not picked up significantly just yet”.",
         ], "src": ["drewry", "xeneta", "freightos"],
         "why": "The published tariff and the market have nearly met: MSC's East Med rate from 15 December ($7,500) is about $1,250 above Xeneta's average and under $500 above Freightos' daily rate (our arithmetic). Cargo that sails before 14–15 December still avoids the next step."},
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 66, "max": 8200, "prefix": "$",
         "sub": "US$ per 40ft · Asia → Egypt / East Med", "title": "Market vs mid-December tariff",
         "legend": [["spot", "Spot index (market average)"], ["gold", "Published tariff (FAK)"]],
         "rows": [["Drewry · Shanghai → Genoa · 10 Dec", 5793, "spot"], ["Xeneta · Far East → Med · 10 Dec", 6246, "spot"],
                  ["Freightos FBX13 · Asia → Med · daily, wk of 8 Dec", 7000, "spot", ">$7,000"],
                  ["MSC FAK · Far East → E. Med · 15–31 Dec", 7500, "gold"]],
         "note": "Spot = market averages. FAK = published base tariff; MSC's piracy-risk, Suez and carbon surcharges come on top.",
         "src": ["drewry", "xeneta", "freightos", "cn_msc_fak"]},
        {"k": "chart", "type": "hbar", "width_mm": 66, "max": 6400, "prefix": "$",
         "sub": "Drewry WCI · US$ per 40ft", "title": "Rotterdam catches up with Genoa",
         "rows": [["Shanghai → Genoa · 3 Dec", 5577, "spot"], ["Shanghai → Genoa · 10 Dec", 5793, "gold"],
                  ["Shanghai → Rotterdam · 3 Dec", 3994, "spot"], ["Shanghai → Rotterdam · 10 Dec", 4244, "gold"]],
         "note": "Genoa's premium over Rotterdam: $1,583 on 3 Dec, $1,549 on 10 Dec (our arithmetic).", "src": ["drewry", "drewry_prev"]},
    ]]},
    {"k": "space", "mm": 4},
    {"k": "table", "caption": "Rate actions to Egypt and the Med · as announced", "head": ["Carrier", "Trade", "Charge", "Amount (20' / 40')", "Effective"], "num_cols": [3],
     "rows": [
         {"cells": ["Maersk", "Far East → Mediterranean", "Peak season surcharge", "$1,000 / $2,000", "PCD 14 Dec"], "src": ["cn_maersk_pss"]},
         {"cells": ["MSC", "Far East → East Med", "FAK", "$5,600 / $7,500", "15–31 Dec"], "src": ["cn_msc_fak"]},
         {"cells": ["MSC", "Far East → Algeria, Libya, Tunisia", "FAK", "$7,500 / $9,500", "15–31 Dec"], "src": ["cn_msc_fak"]},
         {"cells": ["CMA CGM", "India, Sri Lanka, Pakistan → Med", "FAK (same for 20' and 40')", "$4,700–5,300", "15 Dec"], "src": ["cn_cma_med"]},
         {"cells": ["CMA CGM", "Asia → North Europe", "Peak season surcharge", "$800 per TEU", "loaded from 14 Dec"], "src": ["cn_cma_pss"]},
         {"cells": ["Maersk / Gemini", "Asia → Europe and Med", "Blank sailings (4 loops)", "AE1, AE3, AE15, AE18", "week 6 (8–14 Feb)"], "src": ["cn_blanks", "ls_spot"]},
     ], "note": "As reported by Container News and The Loadstar; carriers' own notices could not be read. MSC's rates include December fuel; its carbon, piracy and Suez surcharges are extra. The Loadstar reports MSC's North Europe FAK at $5,800 from 16 December; Container News gives $5,600 from 15 December. No carrier's 1 January Asia–Med rate was found."},
    {"k": "kicker", "text": "Around the market · latest readings"},
    {"k": "tiles", "cols": 4, "items": [
        {"value": "$4,071", "label": "Asia → North Europe, Freightos FBX11", "delta": "▲ 16% w/w", "dir": "up", "asof": "8 Dec", "src": ["freightos"]},
        {"value": "6.4%", "label": "Far East → North Europe ships on time, December to date (38.2% in June)", "dir": "flat", "asof": "Xeneta, 11 Dec", "src": ["xeneta"]},
        {"value": "122%", "label": "Asia–Europe bookings vs pro forma capacity, week 50", "dir": "flat", "asof": "CargoWise via The Loadstar", "src": ["ls_spot"]},
        {"value": "$6,523", "label": "Shanghai → Los Angeles, Drewry", "delta": "▼ 3% w/w", "dir": "down", "asof": "10 Dec", "src": ["drewry"]},
    ]},
]}

# ------------------------------------------------------------------ Suez, Red Sea, Hormuz
p_straits = {"section": "Suez, Red Sea & Hormuz", "title": "Suez, Red Sea & Hormuz", "label": "A record Suez week · Gulf of Oman", "blocks": [
    {"k": "grid", "cols": "1.2fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "The canal", "head": "Suez has its busiest container week in a year",
         "deck": "68 boxships went through in the week to 6 December. Gemini's switch is complete, Premier's last Asia–Europe loop now has a date, and ONE says it intends to come back in full.",
         "text": [
             "Drewry counted 68 container ships through the Suez Canal in the week ended 6 December, “a one-year record” and 162% more than a year earlier; over three weeks Cape of Good Hope transits fell 20%. Clarksons says more than 300 container ships are back on Red Sea routes.",
             "Maersk says moving its AE1, AE2 and AE3 loops “complete the Suez transition” for its Asia–Europe network, in phases until mid-January. The Premier Alliance's FE4 returns from late January, its last Far East–North Europe loop to do so. At a meeting in Ismailia, ONE's Europe and Africa head told the Canal Authority chairman the line intends “to fully restore its services through the Suez Canal”; no timetable was given. We could not read the Canal Authority's own site this week.",
             "In the Red Sea we found no verified attack on a merchant ship. Six Filipino seafarers at Yanbu refused to sail on through Bab el-Mandeb; UN agency heads say crews who refuse must not be dismissed.",
         ], "src": ["drewry_rsdt", "gc_glut", "maersk_ap", "cn_fe4", "cn_one_sca", "mi_filipino", "gc_un"],
         "why": "More mainline ships past Port Said means more transshipment and feeder options from Asia, and shorter transits. During the switch, Suez and Cape sailings run side by side with transit times one to two weeks apart: ask which routing each booking is on."},
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 70, "max": 80, "dp": 0,
         "sub": "Drewry · Suez container transits a week", "title": "A one-year record week",
         "rows": [["Week to 6 Dec 2025 (derived)", 26, "spot", "~26"], ["Week to 6 Dec 2026", 68, "gold"]],
         "note": "Drewry gives 68 and +162% on a year earlier; the 2025 figure is our arithmetic from those two numbers.", "src": ["drewry_rsdt"]},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "62 / wk", "label": "Suez container transits, three-week average (+15%)", "asof": "Drewry, 8 Dec", "src": ["drewry_rsdt"]},
            {"value": "300+", "label": "container ships back on Red Sea routes", "asof": "Clarksons via Bloomberg", "src": ["gc_glut"]},
            {"value": "Late Jan", "label": "Premier FE4 back via Suez, two ships fewer", "asof": "DynaLiners via Container News", "src": ["cn_fe4"]},
            {"value": "Mid-Jan", "label": "Gemini AE1, AE2, AE3 switch complete", "asof": "Maersk, 8 Dec", "src": ["maersk_ap"]},
        ]},
        {"k": "box", "kicker": "Egypt's oil corridor", "title": "Sidi Kerir loads Saudi crude again", "blocks": [
            P("Tankers resumed loading Saudi crude at Sidi Kerir, the Mediterranean end of the SUMED pipeline, on 10 December after no loadings since 30 November, Bloomberg ship-tracking shows; about 18 empty tankers had been waiting. The first cargo, about 700,000 barrels, is bound for Trieste. Bloomberg gave no reason for the pause, and Aramco did not comment.", ["gc_sidikerir"]),
        ]},
    ]]},
    {"k": "rule"},
    {"k": "h", "text": "Hormuz: the attacks move to the Gulf of Oman anchorages"},
    {"k": "flow", "n": 2, "blocks": [
        P("Seven tankers were attacked from 4 to 7 December, gCaptain counts, five of them around the Fujairah, Dibba and Khor Fakkan anchorages. The naval information centre JMIC raised the Gulf of Oman threat to SUBSTANTIAL on 6 December, citing six Iranian attacks in two weeks; the Strait stays at SEVERE. On 7 December the Qatari LNG carrier *Umm Slal* was hit and set on fire near Khasab; Qatar's foreign ministry called it “a serious escalation” and blamed Iran. The IMO now counts 157 confirmed incidents and 27 seafarers killed.", ["gc_six", "gc_lng", "mi_ummslal", "imo_me"]),
        {"k": "tiles", "cols": 2, "items": [
            {"value": "157", "label": "confirmed incidents in the region; 27 seafarers killed", "asof": "IMO, 11 Dec", "src": ["imo_me"]},
            {"value": "~33 / day", "label": "US-assisted transits, 3–5 Dec", "asof": "NCAGS via JMIC", "src": ["gc_six"]},
        ]},
        P("At a US Central Command forum in London on 9–10 December, US officials pressed owners and traders to send more ships through Hormuz but “offered no additional military support”, four sources told Reuters. Ship-to-ship transfers are drifting from Fujairah towards Oman's Shinas and Sohar, Bloomberg's satellite analysis shows. Iran's strait authority says ships that call at Israeli ports from 1 January will be barred from Hormuz for two years (page 8).", ["gc_forum", "gc_sts"]),
        {"k": "html", "html": '<div class="why"><b>Why it matters</b>The UAE east-coast ports that Egypt–Gulf cargo has used to avoid the Strait are now inside the attack zone. Expect higher war-risk premiums on Fujairah and Khor Fakkan calls, ask for cover terms in writing, and keep the Saudi Red Sea landbridge in the plan for Gulf cargo.</div>'},
    ]},
]}

# ------------------------------------------------------------------ carriers & costs
p_costs = {"section": "Carriers & costs", "title": "Carriers & costs", "label": "Record Med capacity · fuel falls · reliability", "blocks": [
    {"k": "grid", "cols": "1fr 1fr", "gap": "8mm", "columns": [[
        brief("Capacity", "More ships than ever on Asia–Med", "Sea-Intelligence says Asia–Mediterranean capacity scheduled for December is 39.2% higher than a year ago and January's 34.5% higher, both more than double the lane's 14-year averages. Clarksons expects the world container fleet to grow 9.6% in 2027, more than twice this year's pace. JPMorgan's Alexia Dogani told Bloomberg rates will “unwind very quickly, once operational inefficiencies clear”.", ["cn_si", "gc_glut"],
              "Record capacity and near-record rates rarely last together. That is the case for short or index-linked Asia–Egypt contracts in 2027, not fixed annual rates set in December."),
        {"k": "chart", "type": "vbar", "width_mm": 76, "height_mm": 34, "min": 0, "max": 45, "suffix": "%", "dp": 1, "kind": "gold",
         "sub": "Sea-Intelligence · capacity vs a year earlier", "title": "Asia–Med capacity at a record",
         "rows": [["Med · Dec", 39.2], ["Med · Jan", 34.5], ["N. Eur · Dec", 19.5], ["N. Eur · Jan", 5.5]],
         "note": "Asia → Mediterranean and Asia → North Europe. Scheduled, not sailed: blank sailings will remove some of it.", "src": ["cn_si"]},
        brief("Fuel", "Bunkers fall for a fourth week", "VLSFO averaged $789 a tonne across Ship & Bunker's Global 20 Ports on 11 December, $29 less than a week earlier and the lowest in the page's three-month range. Singapore fell $57.50 to $780.50 and is now cheaper than Fujairah ($783). Brent was $84.54 a barrel.", ["sb_prices", "sb_prev"],
              "Freight is near its 2026 high while fuel falls. Ask each carrier for the fuel index behind its first-quarter surcharge."),
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 76, "max": 1000, "prefix": "$", "dp": 2,
         "sub": "Ship & Bunker · VLSFO, US$ per tonne · 11 Dec", "title": "What a tonne of fuel costs now",
         "rows": [["Global 20 Ports · 4 Dec", 818.0, "spot"], ["Global 20 Ports · 11 Dec", 789.0, "gold"], ["Fujairah", 783.0, "spot"],
                  ["Singapore", 780.5, "spot"], ["Piraeus", 742.5, "spot"], ["Rotterdam", 629.5, "spot"]],
         "note": "MGO averaged $1,213.50 per tonne on 11 December, down $78 in a week.", "src": ["sb_prices", "sb_prev"]},
        brief("Blank sailings", "Lunar New Year cuts are published", "Drewry expects 48 of 737 sailings on the main East–West trades to be cancelled from 14 December to 17 January, 7%. Maersk and Hapag-Lloyd will blank four Gemini Asia–Europe sailings in week 6 (8–14 February), two of them on Asia–Med loops, The Loadstar reports. Chinese New Year starts on 6 February.", ["drewry_cst", "cn_blanks", "ls_spot"],
              "Importers who need goods for Ramadan should load in January and avoid the last, fullest sailings before the holiday."),
        brief("Reliability", "One Asia–Europe ship in 16 arrives on time", "Xeneta puts on-time arrivals from the Far East to North Europe at 6.4% so far in December, down from 38% in June, though average delays have shortened from 9.9 to 6.6 days since September. Maersk warns winter weather and UK and Irish congestion will slow schedules, with “localised pressure” at German and southern European gateways. It also reminds customers that the EU Deforestation Regulation applies from 30 December.", ["xeneta", "maersk_eu"],
              "Plan for late arrivals, not late departures: keep buffer stock, and negotiate free time at destination."),
    ]]},
    {"k": "space", "mm": 2},
    {"k": "kicker", "text": "Capacity and cost · four readings"},
    {"k": "tiles", "cols": 4, "items": [
        {"value": "48 / 737", "label": "East–West sailings cancelled, 14 Dec–17 Jan (7%)", "asof": "Drewry, 11 Dec", "src": ["drewry_cst"]},
        {"value": "9.6%", "label": "container fleet growth expected in 2027", "asof": "Clarksons via Bloomberg", "src": ["gc_glut"]},
        {"value": "$789", "label": "VLSFO per tonne, Global 20 Ports", "delta": "▼ $29 w/w", "dir": "down", "asof": "11 Dec", "src": ["sb_prices"]},
        {"value": "+39.2%", "label": "Asia–Med capacity scheduled for December, y/y", "dir": "flat", "asof": "Sea-Intelligence", "src": ["cn_si"]},
    ]},
]}

# ------------------------------------------------------------------ air cargo
p_air = {"section": "Air cargo", "title": "Air cargo", "label": "Rates up, volumes flat · Cairo–Cardiff", "blocks": [
    {"k": "grid", "cols": "1.2fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Air freight", "head": "Volumes stall, prices climb",
         "deck": "November's air cargo grew 2%, the weakest since March, while rates rose by almost a third. IATA expects lower rates in 2027, if the Gulf reopens.",
         "text": [
             "WorldACD's preliminary November figures show worldwide air cargo tonnage up just 2% on a year earlier, while the average rate rose 8% in the month to $3.49 per kg, 31% above last year; spot rates averaged $4.06 (+42%). In the week to 29 November, spot rates out of the Middle East and South Asia were 60% above a year earlier, and Asia Pacific–US spot passed $8 per kg for the first time this year. Capacity to and from the Gulf “remained significantly below” last year's levels.",
             "IATA expects air cargo demand to grow 3.1% in 2027, slower than this year, with rates 3% lower and revenue flat at $192bn. Restored Middle East connectivity, it says, means airlines “could carry more cargo while earning less per kilogram”. Middle East airlines' cargo traffic was still 4.5% down in January–October.",
         ], "src": ["st_wacd", "acn_diverge", "acn_iata27", "st_iata_comp"],
         "why": "December quotes on Asian and Indian cargo will stay high while Gulf capacity is short. Exporters: Africa-origin spot rates fell 18% in a week, a chance to renegotiate Europe lanes."},
        {"k": "box", "kicker": "From Cairo", "title": "EgyptAir Cargo opens a Cardiff gateway", "blocks": [
            P("EgyptAir Cargo is the first regular customer at Cardiff Airport's new cargo facility, STAT Times reports. The first scheduled flight, an A330-200F, carried 52 tonnes of Egyptian produce to the UK; the facility handles temperature-sensitive cargo. The report does not give the frequency.", ["st_msr"]),
        ]},
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 76, "max": 9, "prefix": "$", "suffix": "/kg", "dp": 2,
         "sub": "WorldACD · US$ per kg", "title": "What a kilo costs to fly",
         "rows": [["Asia Pacific → US, spot · wk 48", 8.04, "spot"], ["Worldwide spot · wk 48", 4.22, "spot"],
                  ["Worldwide spot · November", 4.06, "spot"], ["Worldwide average · November", 3.49, "gold"], ["Africa origin, spot · wk 48", 2.79, "spot"]],
         "note": "Average = spot and contract rates together. Week 48 = 23–29 November.", "src": ["st_wacd", "acn_diverge"]},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "+2%", "label": "air tonnage, November y/y (weakest since March)", "asof": "WorldACD", "src": ["st_wacd"]},
            {"value": "+42%", "label": "spot rate, November y/y, to $4.06/kg", "delta": "▲ costs more", "dir": "up", "asof": "WorldACD", "src": ["st_wacd"]},
            {"value": "−3%", "label": "IATA's 2027 forecast for air cargo rates", "asof": "IATA, 8 Dec", "src": ["acn_iata27"]},
            {"value": "37.3%", "label": "of trade value moved by air, Jan–Sep (29.5% in 2025)", "asof": "IATA, 42 countries", "src": ["st_ai37"]},
        ]},
        {"k": "space", "mm": 3},
        {"k": "panel", "kicker": "Contracts", "title": "Budget flat, tender in the new year", "blocks": [
            P("On a Flexport webinar, analysts expected 2027 air rates 5–10% lower, but Xeneta's Niall van de Wouw advised shippers to budget for flat rates because shocks are now frequent, and to favour index-linked all-in pricing. About 80% of shippers at a recent roundtable plan to tender in the first quarter.", ["ls_grey", "ls_asiaeu"]),
        ]},
    ]]},
    {"k": "rule"},
    {"k": "flow", "n": 2, "blocks": [
        brief("US imports", "The CBP rule stays on 5 January", "US Customs is going ahead with its rule that foreign importers of record must be validated under CTPAT, or use a validated broker, from 5 January; brokers must comply with its checks by 6 May. The Airforwarders Association calls it “unworkable” and says certification takes six to 18 months.", ["ls_cbp"],
              "Egyptian exporters who sell to the US on delivered (DDP) terms cannot certify in time: confirm a CTPAT-validated US broker now."),
        brief("E-commerce", "Frankfurt feels the EU parcel fees", "Frankfurt's cargo fell 3.4% in November to 180,300 tonnes, its first fall since May; freighter volumes to and from China dropped 15.4% after the EU's new per-item duty and handling fee. Middle East volumes were down 19.3%, while Africa grew about 10% on extra belly space.", ["acn_fra"],
              "Fewer China e-commerce freighters at Europe's hubs can free belly space on Europe–Africa connections."),
    ]},
]}

# ------------------------------------------------------------------ the logistics business
p_logi = {"section": "The logistics business", "title": "The logistics business", "label": "AI cargo · detours · deals", "blocks": [
    {"k": "grid", "cols": "1fr 1fr", "gap": "8mm", "columns": [[
        {"k": "box", "kicker": "Rockit's read", "title": "What changed for forwarders this week", "blocks": [
            P("Three things matter for our customers. Lunar New Year comes on 6 February, so the pre-holiday rush out of China is happening now. The US importer rule starts on 5 January for anyone selling there on delivered terms. And the 2027 outlooks we read point to lower rates, so avoid fixing annual rates at December's peak."),
        ]},
        {"k": "space", "mm": 3},
        brief("AI cargo", "A record month for AI shipments", "Aevean says AI-related air trade hit a record 192,000 tonnes in October, 62% more than a year earlier, with US imports from Vietnam up 313%. IATA says air carried 82.6% of AI-related goods by value this year.", ["acn_ai", "st_ai37"],
              "AI cargo keeps freighters on Asia–US, which is why Asia–Europe and Middle East space stays tight. Book Vietnam-origin goods early."),
        brief("Airspace", "73 million extra kilometres", "IATA says flights on routes hit by the Middle East airspace closures flew 73.3m km more than normal in March–October, though the detour had shrunk to 19 km a flight by October. Separately, $716m of airline funds are blocked from repatriation, 99.7% of it in Africa and the Middle East; Egypt is not in the top ten.", ["iata_km", "iata_funds"]),
        brief("Africa", "A cyber attack stops South Africa's ports", "Transnet declared force majeure on 6 December after a cyber attack on its terminal system; exporters say “factories are standing still” and Durban ships may wait up to 20 days. Kenya's Astral has started a weekly Nairobi–Muscat freighter.", ["ls_transnet", "acn_astral"],
              "African produce competing with Egypt's in Europe and the Gulf may switch to air for a while."),
    ], [
        {"k": "table", "caption": "Deals and moves · 7–11 Dec", "head": ["Company", "What happened"],
         "rows": [
             {"cells": ["Geodis", "Buys Deret's French logistics arm: 28 warehouses, 2,400 staff"], "src": ["fw_geodis"]},
             {"cells": ["Global-e", "To buy UK e-commerce shipper Starlinks for Passport"], "src": ["fw_passport"]},
             {"cells": ["DHL Group", "Two staff accounts hacked; operations unaffected"], "src": ["fw_dhl"]},
             {"cells": ["Korean Air", "Leases two converted 777-300 freighters for late 2027"], "src": ["fw_korean"]},
         ]},
        brief("Fuel", "The first fuel-surcharge cut", "Nippon Cargo Airlines plans to cut its long-haul fuel surcharge from ¥177 to ¥149 per kg from 16 December, based on late-November fuel prices. IATA's monitor shows jet fuel up 1.6% in its latest weekly reading, to $144.61 a barrel, after five weeks of falls.", ["ls_hitech", "iata_fuel"],
              "Ask airlines and their agents for the same cut on Cairo lanes from mid-December."),
    ]]},
    {"k": "space", "mm": 2},
    {"k": "kicker", "text": "Air and logistics in four numbers"},
    {"k": "tiles", "cols": 4, "items": [
        {"value": "192 kt", "label": "AI-related air cargo in October, a record (+62%)", "asof": "Aevean via Air Cargo News", "src": ["acn_ai"]},
        {"value": "$716m", "label": "airline funds blocked, 99.7% in Africa and the Middle East", "asof": "IATA, 9 Dec", "src": ["iata_funds"]},
        {"value": "6 Feb", "label": "Lunar New Year, 11 days earlier than in 2026", "asof": "Air Cargo News", "src": ["acn_2027"]},
        {"value": "73.3m km", "label": "extra flown around closed Mideast airspace, Mar–Oct", "asof": "IATA, 8 Dec", "src": ["iata_km"]},
    ]},
]}
