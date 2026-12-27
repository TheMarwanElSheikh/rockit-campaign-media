"""Voyage 007 · ocean, Suez/Red Sea/Hormuz, carriers & costs, air, logistics pages. Imported by edition_content.py.
Every figure is from research/research_ocean.md, research/research_air_logistics.md or research/research_egypt.md
(pages fetched 22–27 Dec 2026). A few earlier pages are cited only for notices still in force (marked in the source dates)."""
CN = "Container News"
GC = "gCaptain"
LS = "The Loadstar (feed excerpt)"
ACN = "Air Cargo News"
ST = "STAT Times"
FW = "FreightWaves"
SB = "Ship & Bunker"
HSN = "Hellenic Shipping News"
EAM = "EnterpriseAM"
SCD = "Supply Chain Dive"

SOURCES = {
    # ---------------- ocean rates
    "drewry": ("Drewry", "World Container Index - 17 Dec (page unchanged on 27 Dec; no 24 Dec edition)", "fetched 27 Dec 2026", "https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry"),
    "drewry_cst": ("Drewry", "Cancelled Sailings Tracker - 18 Dec (page unchanged on 27 Dec)", "fetched 27 Dec 2026", "https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/cancelled-sailings-tracker"),
    "freightos": ("Freightos", "Transpac ocean rates rebounding on possible frontloading – December 15, 2026 Update (title as published)", "23 Dec 2026", "https://www.freightos.com/freight-resources/transpac-ocean-rates-rebounding-on-possible-frontloading-december-15-2026-update/"),
    "fw_fbx": (FW, "Demand and tariff fears push Asia-US ocean container spot rates up 3% to $6,811", "23 Dec 2026", "https://www.freightwaves.com/news/demand-and-tariff-fears-push-asia-us-ocean-container-spot-rates-up-3-to-6811"),
    "ncfi": (HSN + " / Ningbo Shipping Exchange", "Ningbo Containerized Freight Index Report, 18 December 2026", "22 Dec 2026", "https://www.hellenicshippingnews.com/ningbo-containerized-freight-index-report-18-december-2026/"),
    "xen_news": ("Xeneta", "News index (latest weekly ocean update: 11 December)", "fetched 27 Dec 2026", "https://www.xeneta.com/news"),
    "cn_msc_jan": (CN, "MSC raises Far East freight rates to Europe, North Africa and Black Sea for January · still in force", "18 Dec 2026", "https://container-news.com/msc-raises-far-east-freight-rates-to-europe-north-africa-and-black-sea-for-january/"),
    "cn_cma_jan": (CN, "CMA CGM raises Asia–Mediterranean freight rates for January · still in force", "17 Dec 2026", "https://container-news.com/cma-cgm-raises-asia-mediterranean-freight-rates-for-january/"),
    "cn_hl_isc": (CN, "Hapag-Lloyd raises freight rates from Indian subcontinent to Europe · still in force", "16 Dec 2026", "https://container-news.com/hapag-lloyd-raises-freight-rates-from-indian-subcontinent-to-europe/"),
    "cn_maersk_ne": (CN, "Maersk raises Far East Asia–North Europe peak season surcharge · still in force", "15 Dec 2026", "https://container-news.com/maersk-raises-far-east-asia-north-europe-peak-season-surcharge/"),
    "ls_rhine": (LS, "Concern grows that low water on the Rhine is making barges unviable", "22 Dec 2026", "https://theloadstar.com/concern-grows-that-low-water-on-the-rhine-is-making-barges-unviable/"),
    # ---------------- Suez, Red Sea, Gulf
    "eam_sca": (EAM, "Suez Canal raises temporary surcharges on 12 vessel classes from 15 March 2027 (edition incl. “A change of customs”)", "27 Dec 2026", "https://enterpriseam.com/egypt/2026/12/27/suez-canal-raises-temporary-surcharges-on-12-vessel-classes-from-15-march-2027/"),
    "spg_cap": (HSN + " / S&P Global", "Overcapacity looms for global container shipping in 2027", "22 Dec 2026", "https://www.hellenicshippingnews.com/overcapacity-looms-for-global-container-shipping-in-2027/"),
    "ls_cape": (LS, "Asian port congestion restricts capacity released by Suez transit returns", "23 Dec 2026", "https://theloadstar.com/asian-port-congestion-restricts-capacity-released-by-suez-transit-returns/"),
    "ls_zephyr": (LS, "MSC's Zephyr service to become Asia-Europe-West Africa string", "22 Dec 2026", "https://theloadstar.com/mscs-zephyr-service-to-become-asia-europe-west-africa-string/"),
    "sab_jazan": (SB, "Tanker Hit by Unknown Projectile Off Saudi Arabia", "22 Dec 2026", "https://shipandbunker.com/news/emea/546983-tanker-hit-by-unknown-projectile-off-saudi-arabia"),
    "hsn_houthi": (HSN + " / Investing.com", "Iran says two more tankers hit Hormuz mines; Houthis threaten Saudi Red Sea ports", "21 Dec 2026", "https://www.hellenicshippingnews.com/iran-says-two-more-tankers-hit-hormuz-mines-houthis-threaten-saudi-red-sea-ports/"),
    "sab_maersk": (SB, "Maersk Boxship Hit by Debris Off UAE Coast: Report", "24 Dec 2026", "https://shipandbunker.com/news/emea/527974-maersk-boxship-hit-by-debris-off-uae-coast-report"),
    "eam_leh": (EAM + " Infrastructure", "Gulf shipping services will take up to six months to rebuild once Hormuz reopens, says Wolfgang Lehmacher", "24 Dec 2026", "https://enterpriseam.com/infrastructure/2026/12/24/gulf-shipping-services-will-take-up-to-six-months-to-rebuild-once-hormuz-reopens-says-wolfgang-lehmacher/"),
    # ---------------- carriers & costs
    "ls_si": (LS, "Ocean carrier schedule reliability at its worst since Covid", "23 Dec 2026", "https://theloadstar.com/ocean-carrier-schedule-reliability-at-its-worst-since-covid/"),
    "fw_f27": (FW, "Freightos 2027 forecast: Ocean rates likely to ease as overcapacity looms, air cargo holds steady", "21 Dec 2026", "https://www.freightwaves.com/news/freightos-2027-forecast-ocean-rates-likely-to-ease-as-overcapacity-looms-air-cargo-holds-steady"),
    "sb_prices": (SB, "Bunker prices (Global 20 Ports, Fujairah, Singapore, Rotterdam, Piraeus, Istanbul), values dated 25 Dec", "fetched 27 Dec 2026", "https://shipandbunker.com/prices"),
    "sb_prev": (SB, "Bunker prices, values dated 21 Dec (read for Voyage 006)", "fetched 22 Dec 2026", "https://shipandbunker.com/prices"),
    "hsn_engine": (HSN + " / ENGINE", "Recap 2026: Hormuz war reshaped East of Suez bunker markets", "23 Dec 2026", "https://www.hellenicshippingnews.com/recap-2026-hormuz-war-reshaped-east-of-suez-bunker-markets/"),
    "mi_hengli": ("Marine Insight", "China's Hengli To Build Maersk's First Ever 24,000 TEU Container Ships", "22 Dec 2026", "https://www.marineinsight.com/hengli-maersk-24000-teu-container-ships/"),
    # ---------------- air
    "iata_fuel": ("IATA", "Jet Fuel Price Monitor (undated weekly reading)", "fetched 27 Dec 2026", "https://www.iata.org/en/publications/economics/fuel-monitor/"),
    "iata_prev": ("IATA", "Jet Fuel Price Monitor, readings of $144.61 and $130.86 (read for Voyages 005 and 006)", "fetched 13 and 22 Dec 2026", "https://www.iata.org/en/publications/economics/fuel-monitor/"),
    "st_xmas": (ST, "Christmas on a clock: When festive cargo misses its flight (Freightos Air Index figures)", "24 Dec 2026", "https://www.stattimes.com/air-cargo/christmas-on-a-clock-when-festive-cargo-misses-its-flight-12945633"),
    "acn_data": (ACN, "Data section index (latest WorldACD story 21 Dec; latest rates story 15 Dec)", "fetched 27 Dec 2026", "https://www.aircargonews.net/data/"),
    "eam_rebate": (EAM, "The government is raising export rebates by an average of 35% and picking up as much as half the freight bill to new markets · still in force", "8 Nov 2026", "https://enterpriseam.com/egypt/2026/11/08/the-government-is-raising-export-rebates-by-an-average-of-35-and-picking-up-as-much-as-half-the-freight-bill-to-new-markets/"),
    "ls_triple": (LS, "Triple holiday overlap may spark new year air cargo capacity squeeze · dates unchanged", "17 Dec 2026", "https://theloadstar.com/triple-holiday-overlap-may-spark-new-year-air-cargo-capacity-squeeze/"),
    "scd_cbp": (SCD, "CBP eases upcoming import rule changes after stakeholder outcry", "15 Dec 2026", "https://www.supplychaindive.com/news/cbp-eases-upcoming-import-rule-changes-after-stakeholder-outcry/877220/"),
    "scd_truce": (SCD, "US, China extend trade truce by six months as talks continue", "23 Dec 2026", "https://www.supplychaindive.com/news/us-china-extend-trade-truce-by-six-months-as-talks-continue/886770/"),
    "scd_refund": (SCD, "Court paves path for $30B of additional tariff refunds", "23 Dec 2026", "https://www.supplychaindive.com/news/court-paves-path-for-30b-of-additional-tariff-refunds/886607/"),
    "ls_spree": (LS, "Freighter spending spree could squeeze out smaller forwarders", "22 Dec 2026", "https://theloadstar.com/freighter-spending-spree-could-squeeze-out-smaller-forwarders/"),
    "acn_srilankan": (ACN, "SriLankan seeks to reintroduce freighter operations through ACMI partnership", "24 Dec 2026", "https://www.aircargonews.net/business/2026/12/srilankan-airlines-seeks-more-freighter-capacity-through-acmi-partnership/"),
    "fw_hk": (FW, "UPS and FedEx win additional Hong Kong air traffic rights", "23 Dec 2026", "https://www.freightwaves.com/news/ups-and-fedex-win-additional-hong-kong-air-traffic-rights"),
    # ---------------- logistics business
    "st_thief": (ST, "The thief who arrives with the right paperwork", "26 Dec 2026", "https://www.stattimes.com/air-cargo/the-thief-who-arrives-with-the-right-paperwork-12950223"),
    "fw_fsh": (FW, "Freightos shareholders reject founder's board challenge, though each proposal drew 30%-plus support", "23 Dec 2026", "https://www.freightwaves.com/news/freightos-shareholders-reject-founders-board-challenge-though-each-proposal-drew-30-plus-support"),
    "acn_nx": (ACN, "Nippon Express and Aramex to partner on Japan-Middle East trade", "23 Dec 2026", "https://www.aircargonews.net/freight-forwarder/2026/12/nippon-express-and-aramex-to-partner-on-japan-middle-east-trade/"),
    "acn_saf": (ACN, "DHL Express expands agreement with SAF One", "22 Dec 2026", "https://www.aircargonews.net/environment/2026/12/dhl-express-expands-agreement-with-saf-one/"),
    "acn_polmans": (ACN, "Steven Polmans to leave Swissport role", "23 Dec 2026", "https://www.aircargonews.net/people/2026/12/steven-polmans-to-leave-swissport-role/"),
    "fw_uniuni": (FW, "Parcel carrier UniUni ceases Canada operations, completing collapse", "26 Dec 2026", "https://www.freightwaves.com/news/parcel-carrier-uniuni-ceases-canada-operations-completing-collapse"),
    "acn_qr31": (ACN, "Qatar Airways Cargo adds 31st Boeing 777 freighter", "22 Dec 2026", "https://www.aircargonews.net/freighter-operator/2026/12/qatar-airways-cargo-adds-31st-boeing-777-freighter/"),
    "eam_agl": (EAM, "AGL files its Egytrans Nosco tender offer at EGP 12.25 a share, the top of its June range", "21 Dec 2026", "https://enterpriseam.com/egypt/2026/12/21/agl-files-its-egytrans-nosco-tender-offer-at-egp-12-25-a-share-the-top-of-its-june-range/"),
}


def P(text, src=None, cls=""):
    return {"k": "p", "text": text, "src": src, "cls": cls}


def brief(tag, head, text, src, why_=None):
    b = {"k": "brief", "tag": tag, "head": head, "text": text if isinstance(text, list) else [text], "src": src}
    if why_:
        b["why"] = why_
    return b


# ------------------------------------------------------------------ ocean freight
p_ocean = {"section": "Ocean freight", "title": "Ocean freight", "label": "Asia–Med $7,311 · tariffs start Friday", "blocks": [
    {"k": "grid", "cols": "1.18fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Lead · Asia → Mediterranean", "head": "Asia–Med reaches its high for the year, at a slower climb",
         "deck": "Only one benchmark published over Christmas. It rose 4%, and the first forwarders say demand has peaked. The January tariffs still start on Friday.",
         "text": [
             "Freightos' weekly Asia–Mediterranean index rose 4% to $7,311 per 40ft in the update it published on 23 December. The lane is up 70%, more than $3,000, since early November, and hit its highest level of the year on 21 December, FreightWaves reports. Freightos says rates are “now supported by pre-LNY demand”, with the Mediterranean “possibly also helped by a higher rate of blanked sailings”.",
             "It adds that “some forwarders are already seeing signs that the pre-holiday demand is past its peak”, while carriers expecting more volume in early January “have announced increases of $1,000/FEU or more”. Drewry published no index for 24 December, so Shanghai–Genoa stands at $6,670, from 17 December. Xeneta has published no weekly update since 11 December.",
         ], "src": ["freightos", "fw_fbx", "drewry", "xen_news"],
         "why": "The East Med tariffs that start on 1 January sit about $800 (MSC) and $1,400 (CMA CGM) above the Freightos index (our arithmetic). If demand has peaked, the mid-January round may be softer. Avoid committing volume at the 1 January tariff beyond its 14 January expiry."},
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 66, "max": 9800, "prefix": "$",
         "sub": "US$ per 40ft · Asia → Egypt / East Med", "title": "Market vs January tariff",
         "legend": [["spot", "Spot index (market average)"], ["gold", "Published tariff (FAK)"]],
         "rows": [["Drewry · Shanghai → Genoa · 17 Dec", 6670, "spot"], ["FBX13 · Asia → Med · 23 Dec update", 7311, "spot"],
                  ["MSC FAK · Far East → E. Med · 1–14 Jan", 8100, "gold"], ["CMA CGM FAK · Asia → E. Med · 1–14 Jan", 8700, "gold"]],
         "note": "Spot = market averages on different dates. FAK = published base tariff, as reported on 17–18 December; surcharges come on top.",
         "src": ["drewry", "fw_fbx", "cn_msc_jan", "cn_cma_jan"]},
        {"k": "chart", "type": "hbar", "width_mm": 66, "max": 7.4, "suffix": "%", "dp": 2,
         "sub": "Ningbo index (NCFI) · change in the week to 18 Dec", "title": "The Red Sea leg rises, the Med leg stalls",
         "rows": [["Red Sea", 6.37, "gold"], ["Middle East", 2.40, "spot"], ["Europe", 1.94, "spot"],
                  ["North Africa", 0.54, "spot"], ["West Med", 0.31, "spot"], ["East Med", 0.17, "gold"]],
         "note": "Index points from Ningbo, surcharges included; not dollar rates. The composite rose 2.37% to 2,611.45.", "src": ["ncfi"]},
    ]]},
    {"k": "space", "mm": 2},
    {"k": "table", "caption": "Rate actions in force from January · as announced", "head": ["Carrier", "Trade", "Charge", "Amount (20' / 40')", "Effective"], "num_cols": [3],
     "rows": [
         {"cells": ["MSC", "Far East → East Med", "FAK", "$5,900 / $8,100", "1–14 Jan"], "src": ["cn_msc_jan"]},
         {"cells": ["CMA CGM", "Asia → East Med", "FAK", "$7,000 / $8,700", "1–14 Jan"], "src": ["cn_cma_jan"]},
         {"cells": ["CMA CGM", "Asia → North Africa", "FAK", "$7,700 / $10,600", "1–14 Jan"], "src": ["cn_cma_jan"]},
         {"cells": ["Maersk", "Far East → North Europe", "Peak season surcharge", "$1,000 / $2,000", "1 Jan"], "src": ["cn_maersk_ne"]},
         {"cells": ["Hapag-Lloyd", "India, Colombo, Chittagong → Europe, Med", "Rate increase", "+$1,000 per container", "15 Jan"], "src": ["cn_hl_isc"]},
         {"cells": ["Maersk", "Rhine barge legs (low water)", "Surcharge ladder", "€60 to €1,400 per 40ft", "From 21 Dec notice"], "src": ["ls_rhine"]},
     ], "note": "January levels as Container News reported them on 15–18 December; not re-read this week. We found no mid-January Asia–Med notice on any page we could read."},
    {"k": "kicker", "text": "Around the market · latest readings"},
    {"k": "tiles", "cols": 4, "items": [
        {"value": "$4,497", "label": "Freightos Asia → North Europe, per 40ft", "delta": "▲ 1% w/w", "dir": "up", "asof": "23 Dec update", "src": ["fw_fbx"]},
        {"value": "+70%", "label": "Asia → Med since early November (more than $3,000)", "dir": "up", "asof": "Freightos, 23 Dec", "src": ["freightos"]},
        {"value": "$6,811", "label": "Freightos Asia → US West Coast, per 40ft", "delta": "▲ 3% w/w", "dir": "up", "asof": "23 Dec update", "src": ["fw_fbx"]},
        {"value": "7%", "label": "East–West sailings cancelled, 21 Dec–24 Jan (not updated)", "asof": "Drewry, 18 Dec", "src": ["drewry_cst"]},
    ]},
]}

# ------------------------------------------------------------------ Suez, Red Sea, Hormuz
p_straits = {"section": "Suez, Red Sea & Hormuz", "title": "Suez, Red Sea & Hormuz", "label": "Surcharges up · Jazan · Khor Fakkan", "blocks": [
    {"k": "grid", "cols": "1.2fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "The canal", "head": "As the lines come back, the canal raises its surcharges",
         "deck": "From 15 March 2027 container ships pay a 17% surcharge on their transit dues, five points more. Tankers pay ten points more.",
         "text": [
             "Twelve Suez Canal Authority circulars dated 23 December raise the temporary surcharge charged on top of the normal toll, EnterpriseAM reports. Container ships go to 17%, “charged on their total transit dues, which include the fee for containers stacked on deck”. Loaded crude and product tankers go to 47%, LNG carriers to 29% and dry bulk ships to 27%. The authority calls the rise temporary and says it can be amended or cancelled.",
             "The return continues. The Loadstar reports a claim that “just north of 1%” of the world's container fleet still sails around the Cape, and Hapag-Lloyd expects to reach “100% by the end of Q1 2027”, S&P Global reports; Maersk said in November it had resumed more than two-thirds of its former Suez transits. One service is going the other way: from February MSC's Asia–Med Zephyr will sail its backhaul via the Cape to add West African calls.",
         ], "src": ["eam_sca", "ls_cape", "spg_cap", "ls_zephyr"],
         "why": "For a container ship the change lifts total canal dues by about 4.5% (our arithmetic: from 112% to 117% of the toll). Carriers usually pass canal costs on in a Suez surcharge, so expect notices before 15 March, and ask now how each carrier will apply it."},
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 70, "max": 52, "suffix": "%", "dp": 0,
         "sub": "Suez Canal Authority · temporary surcharge from 15 March 2027", "title": "What each ship type will pay on top",
         "rows": [["Loaded crude and product tankers", 47, "spot"], ["Most other ships", 31, "spot"], ["LNG carriers", 29, "spot"], ["Dry bulk ships", 27, "spot"], ["Container ships", 17, "gold"]],
         "note": "Per EnterpriseAM; circulars not read. LPG and chemical tankers 42%, empty tankers 37%.", "src": ["eam_sca"]},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "$6.4bn", "label": "canal revenue the SCA chairman expects for 2026", "asof": "SCA via EnterpriseAM", "src": ["eam_sca"]},
            {"value": "~1%", "label": "of the container fleet still sailing via the Cape (a claim)", "asof": "The Loadstar, 23 Dec", "src": ["ls_cape"]},
        ]},
        {"k": "box", "kicker": "Red Sea", "title": "Jazan is hit twice; Jeddah is named", "blocks": [
            P("On 20 December a projectile hit a pier at Jazan port, killing one worker; the port kept working, Saudi Arabia's energy ministry said. The same day UKMTO reported a tanker struck at an oil terminal about 35 nautical miles away; responsibility “has not been established”. The Houthis say all Saudi Red Sea ports, Jeddah included, are targets; no hit on Jeddah is reported.", ["mi_jazan", "sab_jazan", "gc_ablaze", "hsn_houthi"]),
        ]},
    ]]},
    {"k": "rule"},
    {"k": "h", "text": "Hormuz and the Gulf: a record week, and a container ship"},
    {"k": "flow", "n": 2, "blocks": [
        P("At least 13 vessels, mostly tankers, were attacked between 14 and 20 December, the most in any week reported to UKMTO since the war began, BBC Verify found. On 24 December a tanker at anchor north of Sohar was hit, with “multiple casualties”. Maersk told Reuters its container ship *Charlotte Maersk* “sustained superficial damage after being hit by what was believed to be debris” on 22 December while waiting off Khor Fakkan.", ["hsn_record", "gc_oman", "sab_maersk"]),
        {"k": "tiles", "cols": 2, "items": [
            {"value": "184", "label": "confirmed incidents in the region; 32 seafarers killed", "asof": "IMO, 26 Dec", "src": ["imo_me"]},
            {"value": "~33 / day", "label": "ships the US helped through Hormuz in December", "asof": "US Navy data via BBC", "src": ["hsn_record"]},
        ]},
        P("Iran's ban on ships that call at Israeli ports is due on 1 January; we found no carrier statement about it. Once the Strait reopens, lines will need three to six months to rebuild Gulf services, adviser Wolfgang Lehmacher told EnterpriseAM.", ["mi_pgsa", "eam_leh"]),
        {"k": "html", "html": '<div class="why"><b>Why it matters</b>Khor Fakkan and Sohar are the gateways Egypt–Gulf cargo uses to stay outside the Strait, and ships have now been hit waiting at both. Expect war-risk surcharges on Gulf cargo to stay or rise. On bookings that call Jeddah, ask what happens if the port is skipped.</div>'},
    ]},
]}

# ------------------------------------------------------------------ carriers & costs
p_costs = {"section": "Carriers & costs", "title": "Carriers & costs", "label": "2027 supply · reliability 48% · fuel", "blocks": [
    {"k": "grid", "cols": "1fr 1fr", "gap": "8mm", "columns": [[
        brief("Capacity", "More ships are coming, and fuel sets the floor", "S&P Global puts the container-ship orderbook at 40.7% of the fleet and expects capacity to grow about 10% in 2027. Platts' container index was $6,783 per 40ft on 14 December, more than three times a year earlier and below September's record of $8,024. Freightos expects rates to fall in 2027 but not to 2025 levels while fuel stays dear: “The first test is expected after Lunar New Year.”", ["spg_cap", "fw_f27"],
              "The forecasts agree on direction, not timing. Keep 2027 contracts short or index-linked until rates are tested in February."),
        {"k": "chart", "type": "vbar", "width_mm": 76, "height_mm": 34, "min": 0, "max": 70, "suffix": "%", "dp": 1, "kind": "gold",
         "sub": "Sea-Intelligence via The Loadstar · ships arriving on time, all trades", "title": "Fewer than half of ships are on time",
         "rows": [["Nov 2025", 64.0], ["Oct 2026", 47.8], ["Nov 2026", 48.2]],
         "note": "November is as reported: 48.2%, up 0.4 points on October and down 15.8 on a year earlier. The other two bars are our arithmetic from those changes.", "src": ["ls_si"]},
        brief("Fuel", "Ship fuel edges up; Istanbul jumps", "VLSFO averaged $794.00 a tonne across Ship & Bunker's Global 20 Ports on 25 December, $8.50 more than on 21 December. Brent was $87.99 a barrel on 24 December. Fuel-market firm ENGINE says VLSFO at the main East of Suez hubs has averaged 67–79% more in December than in January.", ["sb_prices", "sb_prev", "hsn_engine"],
              "Fuel is roughly flat into January, so it gives carriers no new case for a higher fuel surcharge in the mid-January round."),
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 76, "max": 1000, "prefix": "$", "dp": 2,
         "sub": "Ship & Bunker · VLSFO, US$ per tonne · 25 Dec", "title": "What a tonne of fuel costs now",
         "rows": [["Global 20 Ports · 21 Dec", 785.5, "spot"], ["Global 20 Ports · 25 Dec", 794.0, "gold"], ["Istanbul", 952.0, "spot"],
                  ["Fujairah", 788.5, "spot"], ["Singapore", 776.0, "spot"], ["Piraeus", 739.0, "spot"], ["Rotterdam", 641.5, "spot"]],
         "note": "Istanbul was $903.00 on 21 December; the $49 rise is as shown on the page. MGO averaged $1,190, down $13.", "src": ["sb_prices", "sb_prev"]},
        brief("Lunar New Year", "Congestion in Asia is absorbing the Suez gain", "Chinese New Year starts on 6 February. Freightos says most Asia–Europe capacity is back in the Red Sea, yet prices are about double last year's, because the gain is “muted by sticky congestion in the Far East which is likely to worsen over the LNY period”. Drewry's cancelled-sailings tracker was not updated; it still shows 7% of East–West sailings cancelled to 24 January.", ["freightos", "drewry_cst"],
              "For Ramadan stock, book Asian cargo by mid-January and allow extra days at the origin port."),
        brief("Europe inland", "Low water on the Rhine gets a price", "Maersk issued a surcharge ladder on 21 December tied to the Kaub gauge on the Rhine, The Loadstar reports: from €60 per 40ft, rising to as much as €1,400 as the water falls.", ["ls_rhine"],
              "Exporters quoting delivered prices to inland Germany or Switzerland via Rotterdam or Antwerp should ask about rail or truck for the last leg."),
    ]]},
    {"k": "space", "mm": 2},
    {"k": "kicker", "text": "Capacity and cost · four readings"},
    {"k": "tiles", "cols": 4, "items": [
        {"value": "48.2%", "label": "of ships on time worldwide in November", "delta": "▼ 15.8 pts y/y", "dir": "up", "asof": "Sea-Intelligence via The Loadstar", "src": ["ls_si"]},
        {"value": "40.7%", "label": "container-ship orderbook as a share of the fleet", "asof": "S&P Global, 22 Dec", "src": ["spg_cap"]},
        {"value": "$794.00", "label": "VLSFO per tonne, Global 20 Ports", "delta": "▲ $8.50 since 21 Dec", "dir": "up", "asof": "25 Dec", "src": ["sb_prices"]},
        {"value": "12", "label": "ships of 24,000 TEU Maersk ordered at Hengli, its first; due 2030–31", "asof": "Marine Insight, 22 Dec", "src": ["mi_hengli"]},
    ]},
]}

# ------------------------------------------------------------------ air cargo
p_air = {"section": "Air cargo", "title": "Air cargo", "label": "No Christmas data · fuel falls again", "blocks": [
    {"k": "grid", "cols": "1.2fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Air freight", "head": "The data took Christmas off. Jet fuel kept falling.",
         "deck": "WorldACD and TAC Index published no weekly reading we could verify. IATA's fuel monitor fell again, and Freightos' figures show the peak barely touched the lanes Egypt uses.",
         "text": [
             "IATA's monitor puts the global average jet fuel price at $124.24 a barrel, down 5.1% on the week before. It is the second weekly fall, and 14% below the $144.61 we read two issues ago (our arithmetic). WorldACD's figures for the week to 20 December were not on any page we could read by 27 December, nor was a new TAC Index reading.",
             "The rates published this week come from a STAT Times feature quoting the Freightos Air Index. China–North America rose from $5.75 per kg in mid-October to $10.75 at the start of December, and China–Europe from $3.60 to $5.40. Africa–Europe went from $2.60 to $3.00 by mid-December and Middle East–Europe from $1.65 to $1.90.",
         ], "src": ["iata_fuel", "iata_prev", "acn_data", "st_xmas"],
         "why": "Rates from Egypt's region to Europe rose about 15% through the peak, against 50% and 87% on the Asian lanes (our arithmetic). With fuel down twice running, ask airlines and their agents for fuel-surcharge cuts on Cairo lanes from January."},
        {"k": "space", "mm": 3},
        {"k": "box", "kicker": "From Cairo", "title": "A cargo airport in the plan, and a rebate that runs out", "blocks": [
            P("The 2027–2030 programme says the Administrative Capital airport “becomes a privately run cargo airport and logistics city”; no date is given. The first phase of the export rebate, which pays 25% of air freight to Europe and 50% to the UK on farm exports, “runs to the end of 2026”.", ["eam_netp", "eam_rebate"]),
        ]},
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 76, "max": 12.5, "prefix": "$", "suffix": "/kg", "dp": 2,
         "sub": "Freightos Air Index via STAT Times · US$ per kg at the peak", "title": "The peak was an Asian story",
         "rows": [["China → North America", 10.75, "spot"], ["China → Europe", 5.40, "spot"],
                  ["Africa → Europe", 3.00, "gold"], ["Middle East → Europe", 1.90, "gold"]],
         "note": "Asian lanes at the start of December, the other two in mid-December. In mid-October they were $5.75, $3.60, $2.60 and $1.65.", "src": ["st_xmas"]},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "$124.24", "label": "jet fuel per barrel, global average", "delta": "▼ 5.1% w/w", "dir": "down", "asof": "IATA, read 27 Dec", "src": ["iata_fuel"]},
            {"value": "+15%", "label": "Africa and Middle East → Europe rates, mid-Oct to mid-Dec", "dir": "up", "asof": "our arithmetic on Freightos", "src": ["st_xmas"]},
            {"value": "41", "label": "Boeing freighters committed in December by UPS, FedEx and My Freighter", "asof": "The Loadstar, 22 Dec", "src": ["ls_spree"]},
            {"value": "1 Mar", "label": "SriLankan wants wet-leased freighters, for the Middle East and Africa too", "asof": "Air Cargo News, 24 Dec", "src": ["acn_srilankan"]},
        ]},
        {"k": "space", "mm": 1},
        {"k": "panel", "kicker": "Planning", "title": "Tariff fears start the rush early", "blocks": [
            P("Freightos thinks shippers may be moving cargo ahead of possible US tariff increases in February. Lunar New Year (6 February), Ramadan, expected two days later, and Valentine's Day draw on the same weeks.", ["fw_fbx", "ls_triple"]),
        ]},
    ]]},
    {"k": "rule"},
    {"k": "flow", "n": 2, "blocks": [
        brief("US imports", "Warnings, not rejections, until 5 May", "The US rule on foreign importers of record still starts on 5 January; we found no court ruling. But US customs will send warning messages through 5 May “instead of rejecting entries that don't meet the requirements”, and will for now accept brokers that are certified but not yet validated, Supply Chain Dive reports.", ["scd_cbp"],
              "Exporters selling to the US on delivered (DDP) terms must still declare their importer status from 5 January. Confirm it with your US broker this week."),
        brief("Capacity", "The biggest buyers are locking up the freighters", "The Loadstar counts 41 Boeing freighters committed this month by UPS, FedEx and My Freighter and warns that smaller forwarders could be “squeezed out of the main-deck market”. UPS won six more weekly freighter slots from Hong Kong.", ["ls_spree", "fw_hk"],
              "Independent forwarders should fix block-space agreements on Cairo lanes for 2027 now, and not rely on spot space."),
    ]},
]}

# ------------------------------------------------------------------ the logistics business
p_logi = {"section": "The logistics business", "title": "The logistics business", "label": "Fake carriers · Freightos · Gulf contracts", "blocks": [
    {"k": "grid", "cols": "1fr 1fr", "gap": "8mm", "columns": [[
        {"k": "box", "kicker": "Rockit's read", "title": "What changed for forwarders this week", "blocks": [
            P("A quiet week for deals and a useful one for housekeeping: confirm pick-up instructions through a second channel while offices are thinly staffed, and check what your 2027 contracts say about diverted cargo."),
        ]},
        brief("Cargo crime", "The thief who arrives with the right paperwork", "DHL's latest trend report describes “fake carrier” fraud: criminals get into booking or transport systems, alter shipment data and collect the cargo with documents that look correct. It cites more than 30,500 cargo crime incidents in Europe in 2024 and 2025, with losses above €860m, STAT Times reports.", ["st_thief"],
              "Confirm driver, vehicle and release details by phone on a number you already know, above all in holiday weeks."),
        brief("Contracts", "Name the alternative port, and who pays", "Wolfgang Lehmacher, a logistics adviser, told EnterpriseAM that war-risk cover in the Gulf rose from about 0.25% of a ship's value to as much as 10%, and that Jebel Ali's volumes fell 90% in the second quarter. His advice: “Shippers should name alternative ports, and who pays to divert, in their 2027 contracts.”", ["eam_leh"],
              "Add a diversion clause to Gulf and Red Sea contracts now. It costs less to agree before a port is skipped than after."),
    ], [
        {"k": "table", "caption": "Deals and moves · 20–26 Dec", "head": ["Company", "What happened"],
         "rows": [
             {"cells": ["AGL (MSC) / Egytrans Nosco", "Offer filed at EGP 12.25 a share, 75% minimum; delisting vote to come"], "src": ["eam_agl"]},
             {"cells": ["Nippon Express / Aramex", "Agreement to develop Japan–Middle East and Africa business"], "src": ["acn_nx"]},
             {"cells": ["Qatar Airways Cargo", "Takes its 31st Boeing 777 freighter"], "src": ["acn_qr31"]},
             {"cells": ["DHL Express", "Doubles its SAF One fuel deal to 50,000 tonnes a year, from 2029"], "src": ["acn_saf"]},
             {"cells": ["Swissport", "Global cargo chief Steven Polmans to leave after a year"], "src": ["acn_polmans"]},
             {"cells": ["UniUni", "Parcel carrier stops operating in Canada, a week after leaving the US"], "src": ["fw_uniuni"]},
         ]},
        brief("US trade", "The China truce is extended to July", "US Treasury Secretary Scott Bessent said on 23 December that the US and China will extend their trade truce by six months, to 10 July 2027; China's commerce ministry confirmed it without details, Supply Chain Dive reports. About $140bn of US tariff refunds on 43m entries have been certified so far.", ["scd_truce", "scd_refund"],
              "A January snap-back in US–China tariffs is off the table, which removes one reason for a rush on Asian air and ocean space."),
        brief("Platforms", "Freightos keeps its board, at 56 cents a share", "Freightos shareholders rejected its founder's four proposals on 16 December; 36% voted to remove the chairman. The shares closed near 56 cents, valuing it at about $29m; Nasdaq has given it until 10 May to get back above $1, FreightWaves reports.", ["fw_fsh"],
              "Forwarders that book airlines through one digital marketplace should keep a direct booking route as well."),
    ]]},
    {"k": "space", "mm": 2},
    {"k": "kicker", "text": "Air and logistics in four numbers"},
    {"k": "tiles", "cols": 4, "items": [
        {"value": ">€860m", "label": "cargo crime losses in Europe, 2024 and 2025 (TAPA, via DHL)", "asof": "STAT Times, 26 Dec", "src": ["st_thief"]},
        {"value": "~$29m", "label": "Freightos' market value after its shareholder vote", "asof": "FreightWaves, 23 Dec", "src": ["fw_fsh"]},
        {"value": "10 Jul", "label": "new end date of the US–China trade truce (2027)", "asof": "US Treasury, 23 Dec", "src": ["scd_truce"]},
        {"value": "~$140bn", "label": "US tariff refunds certified so far, on 43m entries", "asof": "Supply Chain Dive, 23 Dec", "src": ["scd_refund"]},
    ]},
]}
