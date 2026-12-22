"""Voyage 006 · ocean, Suez/Red Sea/Hormuz, carriers & costs, air, logistics pages. Imported by edition_content.py.
Every figure is from research/research_ocean.md or research/research_air_logistics.md (pages fetched 14–22 Dec 2026).
A few earlier pages are cited only for notices still in force (marked in the source dates)."""
CN = "Container News"
GC = "gCaptain"
LS = "The Loadstar (feed excerpt)"
ACN = "Air Cargo News"
ST = "STAT Times"
FW = "FreightWaves"
SB = "Ship & Bunker"
HSN = "Hellenic Shipping News"

SOURCES = {
    # ---------------- ocean rates
    "drewry": ("Drewry", "World Container Index - 17 Dec", "17 Dec 2026", "https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry"),
    "drewry_prev": ("Drewry", "World Container Index, 19 Nov to 10 Dec (read for Voyages 002–005)", "19 Nov–10 Dec 2026", "https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry"),
    "drewry_cst": ("Drewry", "Cancelled Sailings Tracker - 18 Dec", "18 Dec 2026", "https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/cancelled-sailings-tracker"),
    "freightos": ("Freightos", "Transpac and Asia-Europe ocean rates continue to diverge – December 15, 2026 Update", "15 Dec 2026", "https://www.freightos.com/freight-resources/transpac-and-asia-europe-ocean-rates-continue-to-diverge-december-15-2026-update/"),
    "baltic": (HSN + " / Baltic Exchange", "Container Report – Week 51", "21 Dec 2026", "https://www.hellenicshippingnews.com/container-report-week-51-2/"),
    "xen_out": ("Xeneta", "2026 broke the budget. 2027 gives buyers a window to rebuild it.", "14 Dec 2026", "https://www.xeneta.com/blog/2026-broke-the-budget-2027-gives-buyers-a-window-to-rebuild-it"),
    "xen_srs": ("Xeneta", "Xeneta Schedule Reliability Scorecard - November 2026", "15 Dec 2026", "https://www.xeneta.com/blog/xeneta-schedule-reliability-scorecard-november-2026"),
    "xen_con": (HSN + " / Xeneta", "How to get more value from your 2027 container contracts", "18 Dec 2026", "https://www.hellenicshippingnews.com/how-to-get-more-value-from-your-2027-container-contracts/"),
    "cn_msc_jan": (CN, "MSC raises Far East freight rates to Europe, North Africa and Black Sea for January", "18 Dec 2026", "https://container-news.com/msc-raises-far-east-freight-rates-to-europe-north-africa-and-black-sea-for-january/"),
    "cn_cma_jan": (CN, "CMA CGM raises Asia–Mediterranean freight rates for January", "17 Dec 2026", "https://container-news.com/cma-cgm-raises-asia-mediterranean-freight-rates-for-january/"),
    "cn_cma_isc": (CN, "CMA CGM revises Indian subcontinent freight rates to Europe, North Africa and Latin America", "21 Dec 2026", "https://container-news.com/cma-cgm-revises-indian-subcontinent-freight-rates-to-europe-north-africa-and-latin-america/"),
    "cn_hl_isc": (CN, "Hapag-Lloyd raises freight rates from Indian subcontinent to Europe", "16 Dec 2026", "https://container-news.com/hapag-lloyd-raises-freight-rates-from-indian-subcontinent-to-europe/"),
    "cn_maersk_ne": (CN, "Maersk raises Far East Asia–North Europe peak season surcharge", "15 Dec 2026", "https://container-news.com/maersk-raises-far-east-asia-north-europe-peak-season-surcharge/"),
    "cn_one_efs": (CN, "ONE revises Emergency Fuel Surcharge across global trades", "16 Dec 2026", "https://container-news.com/one-revises-emergency-fuel-surcharge-across-global-trades/"),
    # ---------------- Suez, networks, capacity
    "cn_sca": (CN, "Suez Canal revenues double as vessel traffic surges in first half of December", "17 Dec 2026", "https://container-news.com/suez-canal-revenues-double-as-vessel-traffic-surges-in-first-half-of-december/"),
    "ww_suez": (HSN + " / Windward", "Container Ships Return to the Suez, Now Using it as Often as the Cape", "21 Dec 2026", "https://www.hellenicshippingnews.com/container-ships-return-to-the-suez-now-using-it-as-often-as-the-cape/"),
    "cn_bimco": (CN, "BIMCO warns of significant container shipping oversupply in 2027 and 2028", "18 Dec 2026", "https://container-news.com/bimco-warns-of-significant-container-shipping-oversupply-in-2027-and-2028/"),
    "cn_premier": (CN, "HMM and Yang Ming unveil 2027 East-West networks with planned Suez Canal return", "15 Dec 2026", "https://container-news.com/hmm-and-yang-ming-unveil-2027-east-west-networks-with-planned-suez-canal-return/"),
    "maersk_gem": (HSN + " / Maersk", "Maersk and Hapag-Lloyd build further resilience into customers' supply chains with updated Gemini network", "16 Dec 2026", "https://www.hellenicshippingnews.com/maersk-and-hapag-lloyd-build-further-resilience-into-customers-supply-chains-with-updated-gemini-network/"),
    "sb_prices": (SB, "Bunker prices (Global 20 Ports, Fujairah, Singapore, Rotterdam, Piraeus), values dated 21 Dec", "fetched 22 Dec 2026", "https://shipandbunker.com/prices"),
    "sb_prev": (SB, "Bunker prices, values dated 11 Dec (read for Voyage 005)", "fetched 13 Dec 2026", "https://shipandbunker.com/prices"),
    # ---------------- Egypt ports & services (ocean desk)
    "cn_epic": (CN, "CMA CGM adds Port Said and revises EPIC service rotation", "20 Dec 2026", "https://container-news.com/cma-cgm-adds-port-said-and-revises-epic-service-rotation/"),
    "cn_kmtc": (CN, "KMTC to take slots on Far East–Red Sea service", "21 Dec 2026", "https://container-news.com/kmtc-to-take-slots-on-far-east-red-sea-service/"),
    "cn_ym": (CN, "Yang Ming expands China–Red Sea coverage through slot agreement", "20 Dec 2026", "https://container-news.com/yang-ming-expands-china-red-sea-coverage-through-slot-agreement/"),
    "cn_cul": (CN, "CU Lines restructures Red Sea network and introduces ME3 service", "14 Dec 2026", "https://container-news.com/cu-lines-restructures-red-sea-network-and-introduces-me3-service/"),
    "cn_emusa": (CN, "MSC reshapes three services across Mediterranean and Asia–US trades", "14 Dec 2026", "https://container-news.com/msc-reshapes-three-services-across-mediterranean-and-asia-us-trades/"),
    "cn_inland": (CN, "Maersk to raise inland transport rates in Egypt retroactively", "15 Dec 2026", "https://container-news.com/maersk-to-raise-inland-transport-rates-in-egypt-retroactively/"),
    "en_ports": (HSN + " / Euronews", "Egypt expands port capacity as global shipping giants invest", "20 Dec 2026", "https://www.hellenicshippingnews.com/egypt-expands-port-capacity-as-global-shipping-giants-invest/"),
    "or_egypt": (HSN + " / Ocean-Rate (press release)", "Container prices into Egypt run up to 20 times export rates, carrier data shows", "14 Dec 2026", "https://www.hellenicshippingnews.com/container-prices-into-egypt-run-up-to-20-times-export-rates-carrier-data-shows/"),
    # ---------------- air
    "st_wk49": (ST, "Global air cargo growth slows as rates remain elevated", "14 Dec 2026", "https://www.stattimes.com/air-cargo/global-air-cargo-growth-slows-as-rates-remain-elevated-12906494"),
    "acn_wk49": (ACN, "Global air cargo volume growth slows as Asia-Europe trade slumps", "14 Dec 2026", "https://www.aircargonews.net/data/2026/12/global-air-cargo-volume-growth-slows-as-asia-europe-trade-slumps/"),
    "acn_peak": (ACN, "Air cargo 2027 peak season comes to an end (the body says 2026)", "21 Dec 2026", "https://www.aircargonews.net/data/2026/12/air-cargo-2027-peak-season-comes-to-an-end/"),
    "acn_fuel": (ACN, "Rates still on the rise despite declining jet fuel prices", "15 Dec 2026", "https://www.aircargonews.net/data/2026/12/rates-still-on-the-rise-despite-declining-jet-fuel-prices/"),
    "iata_fuel": ("IATA", "Jet Fuel Price Monitor (undated weekly reading)", "fetched 22 Dec 2026", "https://www.iata.org/en/publications/economics/fuel-monitor/"),
    "fw_freightos": (FW, "Freightos 2027 forecast: Ocean rates likely to ease as overcapacity looms, air cargo holds steady", "21 Dec 2026", "https://www.freightwaves.com/news/freightos-2027-forecast-ocean-rates-likely-to-ease-as-overcapacity-looms-air-cargo-holds-steady"),
    "ls_triple": (LS, "Triple holiday overlap may spark new year air cargo capacity squeeze", "17 Dec 2026", "https://theloadstar.com/triple-holiday-overlap-may-spark-new-year-air-cargo-capacity-squeeze/"),
    "st_urc": (ST, "EgyptAir Cargo connects Urumqi and Cairo with new cargo service", "22 Dec 2026", "https://www.stattimes.com/latest-news/egyptair-cargo-connects-urumqi-and-cairo-with-new-cargo-service-12936216"),
    "acn_myf": (ACN, "My Freighter signs commitment for five Boeing 777-8 freighters (incl. Cairo–Liège)", "14 Dec 2026", "https://www.aircargonews.net/freighter-operator/2026/12/my-freighter-signs-commitment-for-five-boeing-777-8-freighters/"),
    "acn_ek": (ACN, "Emirates SkyCargo grows freighter network by 60% in 2026", "17 Dec 2026", "https://www.aircargonews.net/airlines/2026/12/emirates-skycargo-grows-freighter-network-by-60-in-2026/"),
    "eam_uae": ("EnterpriseAM UAE", "Emirati airlines are adding freighters to win back Asia-Europe transit cargo the war pushed elsewhere", "16 Dec 2026", "https://enterpriseam.com/uae/2026/12/16/emirati-airlines-are-adding-freighters-to-win-back-asia-europe-transit-cargo-the-war-pushed-elsewhere/"),
    "acn_bru": (ACN, "Brussels Airport bucks the trend with cargo volumes on the rise", "15 Dec 2026", "https://www.aircargonews.net/cargo-airport/2026/12/brussels-airport-bucks-the-trend-with-cargo-volumes-on-the-rise/"),
    "acn_nbo": (ACN, "DHL GF adds Nairobi-Liege airfreight service supporting perishables", "15 Dec 2026", "https://www.aircargonews.net/editorial/2026/12/dhl-gf-adds-nairobi-liege-airfreight-service-supporting-perishables/"),
    "fw_cbp": (FW, "Customs brokers ask court to pause US crackdown on foreign importers", "14 Dec 2026", "https://www.freightwaves.com/news/customs-brokers-ask-court-to-pause-us-crackdown-on-foreign-importers"),
    "fw_ieepa": (FW, "Trade court extends IEEPA tariff refunds to importers who never sued, opening door to $30 billion", "21 Dec 2026", "https://www.freightwaves.com/news/trade-court-extends-ieepa-tariff-refunds-to-importers-who-never-sued-opening-door-to-30-billion"),
    "st_cap27": (ST, "Global air cargo capacity to outpace demand in 2027", "14 Dec 2026", "https://www.stattimes.com/air-cargo/air-cargo-capacity-to-outpace-demand-in-2027-12903395"),
    "acn_ana": (ACN, "ANA Cargo suspends domestic cargo acceptance after cyber attack", "14 Dec 2026", "https://www.aircargonews.net/airlines/2026/12/ana-cargo-suspends-domestic-cargo-acceptance-after-cyber-attack/"),
    "acn_eat": (ACN, "Pilot union announces warning strike at DHL airline EAT", "17 Dec 2026", "https://www.aircargonews.net/freighter-operator/2026/12/pilot-union-announces-warning-strike-at-dhl-airline-eat/"),
    "acn_euin": (ACN, "Air cargo set to benefit from EU-India trade deal", "18 Dec 2026", "https://www.aircargonews.net/supply-chains/2026/12/air-cargo-set-to-benefit-from-eu-india-trade-deal/"),
    "fw_forto": (FW, "Forto, Berlin digital freight forwarder once valued at $2.1 billion, files for insolvency", "17 Dec 2026", "https://www.freightwaves.com/news/forto-berlin-digital-freight-forwarder-once-valued-at-2-1-billion-files-for-insolvency"),
    "fw_freja": (FW, "Kuehne+Nagel to buy Nordic motor carrier Freja", "18 Dec 2026", "https://www.freightwaves.com/news/kuehnenagel-to-buy-nordic-motor-carrier-freja"),
    "acn_ups": (ACN, "UPS orders Boeing 777Fs and 777-8Fs", "17 Dec 2026", "https://www.aircargonews.net/freighter-operator/2026/12/ups-orders-boeing-777fs-and-777-8fs/"),
    "acn_dsv": (ACN, "DSV selects Air Atlanta for charter network", "21 Dec 2026", "https://www.aircargonews.net/freighter-operator/2026/12/dsv-selects-air-atlanta-for-charter-network/"),
}


def P(text, src=None, cls=""):
    return {"k": "p", "text": text, "src": src, "cls": cls}


def brief(tag, head, text, src, why_=None):
    b = {"k": "brief", "tag": tag, "head": head, "text": text if isinstance(text, list) else [text], "src": src}
    if why_:
        b["why"] = why_
    return b


# ------------------------------------------------------------------ ocean freight
p_ocean = {"section": "Ocean freight", "title": "Ocean freight", "label": "Genoa +15% · January tariffs from $8,100", "blocks": [
    {"k": "grid", "cols": "1.18fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Lead · Asia → Mediterranean", "head": "Genoa jumps 15%, and January is already priced higher",
         "deck": "The mid-December surcharges landed in the indices. Two carriers have now published East Med tariffs for 1 to 14 January, at $8,100 and $8,700 per 40ft.",
         "text": [
             "Drewry's World Container Index rose 6% to $4,609 per 40ft on 17 December, its highest since July. Shanghai–Genoa, Drewry's closest proxy for Egypt's Mediterranean ports, rose 15% to $6,670 “following the implementation of carrier surcharges”; it is up 50% in four weeks (our arithmetic). Shanghai–Rotterdam also rose 15%, to $4,869. Because carriers “have announced higher FAK rates and PSS for January”, Drewry “expects rates to increase further in the coming weeks”.",
             "Freightos put Asia–Mediterranean rates up 6% to “more than $7,000” on 15 December, up 60% since mid-November; the Baltic Exchange's week-51 report gives $7,406. Freightos says the rises “may have been supported more by congestion and capacity reductions than demand increases so far”. Xeneta published no weekly update this week; its last Far East–Med reading is $6,246, from 10 December.",
         ], "src": ["drewry", "drewry_prev", "freightos", "baltic"],
         "why": "MSC's January East Med tariff is about $1,400 above Drewry's Genoa reading and CMA CGM's about $2,000 above it (our arithmetic). Both expire by 14 January, so another revision is due just before the Lunar New Year cut-off. Get the validity dates of any quote in writing."},
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 66, "max": 9800, "prefix": "$",
         "sub": "US$ per 40ft · Asia → Egypt / East Med", "title": "Market vs January tariff",
         "legend": [["spot", "Spot index (market average)"], ["gold", "Published tariff (FAK)"]],
         "rows": [["Drewry · Shanghai → Genoa · 17 Dec", 6670, "spot"], ["FBX13 · Asia → Med · week 51", 7406, "spot"],
                  ["MSC FAK · Far East → E. Med · 1–14 Jan", 8100, "gold"], ["CMA CGM FAK · Asia → E. Med · 1–14 Jan", 8700, "gold"]],
         "note": "Spot = market averages. FAK = published base tariff; MSC's piracy-risk, Suez and carbon surcharges come on top.",
         "src": ["drewry", "baltic", "cn_msc_jan", "cn_cma_jan"]},
        {"k": "chart", "type": "hbar", "width_mm": 66, "max": 7400, "prefix": "$",
         "sub": "Drewry WCI · Shanghai → Genoa · US$ per 40ft", "title": "Up 50% in four weeks",
         "rows": [["19 Nov", 4436, "spot"], ["26 Nov", 4802, "spot"], ["3 Dec", 5577, "spot"], ["10 Dec", 5793, "spot"], ["17 Dec", 6670, "gold"]],
         "note": "Genoa's premium over Rotterdam widened to $1,801 from $1,549 a week earlier (our arithmetic).", "src": ["drewry", "drewry_prev"]},
    ]]},
    {"k": "space", "mm": 4},
    {"k": "table", "caption": "Rate actions to Egypt and the Med · as announced", "head": ["Carrier", "Trade", "Charge", "Amount (20' / 40')", "Effective"], "num_cols": [3],
     "rows": [
         {"cells": ["MSC", "Far East → East Med", "FAK", "$5,900 / $8,100", "1–14 Jan"], "src": ["cn_msc_jan"]},
         {"cells": ["CMA CGM", "Asia → East Med", "FAK", "$7,000 / $8,700", "1–14 Jan"], "src": ["cn_cma_jan"]},
         {"cells": ["CMA CGM", "Asia → North Africa", "FAK", "$7,700 / $10,600", "1–14 Jan"], "src": ["cn_cma_jan"]},
         {"cells": ["CMA CGM", "India, Pakistan, Sri Lanka → Med", "FAK increase", "+$500 per container", "7 Jan"], "src": ["cn_cma_isc"]},
         {"cells": ["Hapag-Lloyd", "India, Colombo, Chittagong → Europe, Med", "Rate increase", "+$1,000 per container", "15 Jan"], "src": ["cn_hl_isc"]},
         {"cells": ["Maersk", "Far East → North Europe", "Peak season surcharge", "$1,000 / $2,000", "1 Jan"], "src": ["cn_maersk_ne"]},
     ], "note": "As reported by Container News; carriers' own notices could not be read. MSC's rates include its January fuel surcharge. We found no January Asia–Med notice from Maersk, Hapag-Lloyd, ONE, Evergreen or COSCO."},
    {"k": "kicker", "text": "Around the market · latest readings"},
    {"k": "tiles", "cols": 4, "items": [
        {"value": "$4,609", "label": "Drewry WCI composite, highest since July", "delta": "▲ 6% w/w", "dir": "up", "asof": "17 Dec", "src": ["drewry"]},
        {"value": "$4,869", "label": "Shanghai → Rotterdam, Drewry", "delta": "▲ 15% w/w", "dir": "up", "asof": "17 Dec", "src": ["drewry"]},
        {"value": "+60%", "label": "China → Med spot since 1 October (North Europe +14%)", "dir": "up", "asof": "Xeneta, 14 Dec", "src": ["xen_out"]},
        {"value": "$6,316", "label": "Shanghai → Los Angeles, Drewry", "delta": "▼ 3% w/w", "dir": "down", "asof": "17 Dec", "src": ["drewry"]},
    ]},
]}

# ------------------------------------------------------------------ Suez, Red Sea, Hormuz
p_straits = {"section": "Suez, Red Sea & Hormuz", "title": "Suez, Red Sea & Hormuz", "label": "Canal revenue doubles · Djibouti", "blocks": [
    {"k": "grid", "cols": "1.2fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "The canal and its southern gate", "head": "Suez revenue doubles, then a tanker is sunk off Djibouti",
         "deck": "Half of container ships' Asia–Europe crossings now go through the canal. On 16 December a tanker was hit near Bab el-Mandeb, and the Houthis again told ships to leave Saudi Red Sea ports.",
         "text": [
             "The Suez Canal Authority's chairman said 726 ships transited on 1–15 December, 36.7% more than a year earlier, earning $373m (+100.5%), Container News reports. Windward's tracking shows container ships used Suez for 50% of their Suez-or-Cape crossings in the two weeks to 6 December, up from 29% in September.",
             "On 16 December a tanker was struck by a projectile about 33 nautical miles north-east of Djibouti; UKMTO reported “multiple casualties and the tanker being sunk”. Security firm Vanguard named it as the *Lilac*. Accounts of the missing differ. No one has claimed the attack. On 19 December the Houthis' spokesman urged shipping companies to “immediately evacuate their ships” from Saudi Red Sea ports. Ships waiting off Jeddah fell about 40%, Windward says, while the port kept working.",
         ], "src": ["cn_sca", "ww_suez", "gc_lilac", "gc_rasisa", "mi_jeddah"],
         "why": "One sinking does not reverse the canal's recovery, but it gives carriers and insurers a reason to slow it. Several China–Sokhna services call Jeddah first: check the war-risk and deviation clauses on those bookings, and ask each carrier whether a sailing goes via Suez or the Cape."},
    ], [
        {"k": "chart", "type": "vbar", "width_mm": 70, "height_mm": 24, "min": 0, "max": 60, "suffix": "%", "dp": 0, "kind": "gold",
         "sub": "Windward · Suez share of container ships' Suez + Cape crossings", "title": "Half of crossings now use Suez",
         "rows": [["Sep", 29], ["Oct", 37], ["Nov", 47], ["To 6 Dec", 50]],
         "note": "Windward's own counts. Most East Asian lines stayed on the Cape route.", "src": ["ww_suez"]},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "726", "label": "Suez transits, 1–15 Dec, all ship types (+36.7%)", "asof": "SCA via Container News", "src": ["cn_sca"]},
            {"value": "$373m", "label": "canal revenue, 1–15 Dec (+100.5% y/y)", "asof": "SCA via Container News", "src": ["cn_sca"]},
            {"value": "~11 days", "label": "saved by a Suez passage against the Cape route", "asof": "Windward", "src": ["ww_suez"]},
            {"value": "19", "label": "ships at Jeddah anchorage on 15 Dec; normal is 25–38", "asof": "Windward", "src": ["mi_jeddah"]},
        ]},
        {"k": "box", "kicker": "2027 networks", "title": "Damietta and Sokhna on Premier's map", "blocks": [
            P("HMM and Yang Ming published 2027 networks routed via Suez, to start in April–May: Damietta is on five loops and Sokhna on two, and the carriers keep the option to re-route. Gemini's redesigned network follows Lunar New Year; its Egypt calls are not yet published.", ["cn_premier", "maersk_gem"]),
        ]},
    ]]},
    {"k": "rule"},
    {"k": "h", "text": "Hormuz: the worst week of the war for ships"},
    {"k": "flow", "n": 2, "blocks": [
        P("Fifteen ships were struck in the Gulf from 12 to 18 December, seven of them on 16 December, the most in one day this year, Orbital Risk Intelligence counts. The attacks reached Iraq's Basra loading area and waters off Saudi Arabia. Three more ships were hit on 20–21 December, one off Sohar in Oman. The IMO now lists 175 confirmed incidents and 30 seafarers killed. The naval centre JMIC keeps the threat level at SEVERE; UKMTO puts traffic about 80% below pre-war levels.", ["gc_high", "gc_three", "imo_me"]),
        {"k": "tiles", "cols": 2, "items": [
            {"value": "175", "label": "confirmed incidents in the region; 30 seafarers killed", "asof": "IMO, 21 Dec", "src": ["imo_me"]},
            {"value": "~33 / day", "label": "US-assisted transits, 17–19 Dec", "asof": "NCAGS via gCaptain", "src": ["gc_three"]},
        ]},
        P("For containers, Xeneta says Jebel Ali's scheduled capacity is 97% below its pre-war level. In November ships waited on average 4.0 days at Fujairah, 4.4 at Sohar and 2.3 at Khor Fakkan.", ["xen_out", "xen_srs"]),
        {"k": "html", "html": '<div class="why"><b>Why it matters</b>Every UAE east-coast and Omani gateway that Egypt–Gulf cargo uses to avoid the Strait is now congested and inside the attack zone. Allow four days or more of port waiting, expect war-risk surcharges to rise in January, and keep the Saudi Red Sea landbridge as the alternative, with its own risk at Jeddah.</div>'},
    ]},
]}

# ------------------------------------------------------------------ carriers & costs
p_costs = {"section": "Carriers & costs", "title": "Carriers & costs", "label": "2027 oversupply · reliability · fuel flat", "blocks": [
    {"k": "grid", "cols": "1fr 1fr", "gap": "8mm", "columns": [[
        brief("Capacity", "The forecasts agree: too many ships in 2027", "BIMCO expects the container fleet to grow 6.5–7.5% in 2027 while demand for ships falls 1–3%, because voyages shorten as lines return to Suez. The orderbook is a record 15.9m TEU, 46% of the fleet. Xeneta forecasts spot rates 30% below, and long-term rates 5% below, their third-quarter 2026 levels.", ["cn_bimco", "xen_out"],
              "Expect lower but more volatile Asia–Egypt rates after Lunar New Year, with blank sailings rather than steady falls."),
        {"k": "chart", "type": "vbar", "width_mm": 76, "height_mm": 34, "min": 0, "max": 26, "suffix": "%", "dp": 0, "kind": "gold",
         "sub": "Xeneta · share of ships arriving on time, November", "title": "One Asia–Europe ship in 25 is on time",
         "rows": [["Global", 22], ["Far East–Europe", 4], ["Gemini", 2], ["Premier", 5]],
         "note": "Gemini and Premier figures are for Far East–Europe; Gemini was at 53% in July. Average delay on the lane: 7.5 days.", "src": ["xen_srs"]},
        brief("Fuel", "Fuel is flat, surcharges are not", "VLSFO averaged $785.50 a tonne across Ship & Bunker's Global 20 Ports on 21 December, $3.50 less than on 11 December. Brent rose about $4 to $88.59 a barrel. MSC's fuel surcharge for January rises to $311 per TEU from $304, and ONE revises its emergency fuel surcharge from 15 January.", ["sb_prices", "sb_prev", "cn_msc_jan", "cn_one_efs"],
              "Ask each carrier which fuel index and time lag its surcharge follows before you accept first-quarter levels."),
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 76, "max": 1000, "prefix": "$", "dp": 2,
         "sub": "Ship & Bunker · VLSFO, US$ per tonne · 21 Dec", "title": "What a tonne of fuel costs now",
         "rows": [["Global 20 Ports · 11 Dec", 789.0, "spot"], ["Global 20 Ports · 21 Dec", 785.5, "gold"], ["Fujairah", 786.0, "spot"],
                  ["Singapore", 775.5, "spot"], ["Piraeus", 738.0, "spot"], ["Rotterdam", 632.0, "spot"]],
         "note": "MGO averaged $1,203 per tonne on 21 December, down $10.50 since 11 December.", "src": ["sb_prices", "sb_prev"]},
        brief("Lunar New Year", "The real deadline is mid-January", "Chinese New Year starts on 6 February. Freightos says the “real Chinese New Year deadline is mid-January”. Drewry expects 7% of East–West sailings to be cancelled between 21 December and 24 January, and counts one Asia–Europe blank sailing next week, down from three this week.", ["freightos", "drewry_cst", "drewry"],
              "For Ramadan stock, book Asian cargo by mid-January, at tariffs that expire on 14 January."),
        brief("Contracts", "Name the string, link to an index", "Xeneta advises 2027 buyers to use index-linked contracts on big lanes and to name the service, because “a Cape routing adds about a week compared with Suez”. It quotes Hapag-Lloyd's chief executive: fixed twelve-month contracts “are not always the best solution”. Scheduled Suez transits are 8.8 days shorter than the Cape, but delays absorb most of the gain.", ["xen_con", "xen_srs"],
              "Plan on sailed transit times, keep free time at destination, and cap mid-contract surcharges where you can."),
    ]]},
    {"k": "space", "mm": 2},
    {"k": "kicker", "text": "Capacity and cost · four readings"},
    {"k": "tiles", "cols": 4, "items": [
        {"value": "7%", "label": "East–West sailings cancelled, 21 Dec–24 Jan", "asof": "Drewry, 18 Dec", "src": ["drewry_cst"]},
        {"value": "15.9m TEU", "label": "container-ship orderbook, a record (46% of fleet)", "asof": "BIMCO", "src": ["cn_bimco"]},
        {"value": "$785.50", "label": "VLSFO per tonne, Global 20 Ports", "delta": "▼ $3.50 since 11 Dec", "dir": "down", "asof": "21 Dec", "src": ["sb_prices"]},
        {"value": "−30%", "label": "Xeneta's 2027 spot forecast vs Q3 2026", "dir": "flat", "asof": "Xeneta, 14 Dec", "src": ["xen_out"]},
    ]},
]}

# ------------------------------------------------------------------ air cargo
p_air = {"section": "Air cargo", "title": "Air cargo", "label": "The peak ends · fuel falls · Urumqi–Cairo", "blocks": [
    {"k": "grid", "cols": "1.2fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Air freight", "head": "The peak is over. The prices are not.",
         "deck": "Volumes fell in the week to 13 December and WorldACD called the end of the season. Rates still rose, even as jet fuel dropped almost a tenth in a week.",
         "text": [
             "WorldACD says the 2026 peak season “has come to an end”: volumes fell 2% in the week to 13 December, with every origin region down except North America. A week earlier the worldwide spot rate was $4.22 per kg, 37% above last year, and spot rates out of the Middle East and South Asia were 70% higher. For the full year WorldACD puts tonnage up 5% and rates up 24%, “driven by the crisis in the Arabian Gulf”.",
             "TAC Index's Baltic Air Freight Index rose 3.3% in the week to 14 December, Air Cargo News reports, while IATA's monitor shows jet fuel down 9.5% in a week to $130.86 a barrel, 18.5% below a month earlier. For 2027, Freightos expects air rates to “look much like 2026” while the Strait of Hormuz stays closed.",
         ], "src": ["acn_peak", "st_wk49", "acn_wk49", "acn_fuel", "iata_fuel", "fw_freightos"],
         "why": "Fuel is almost a fifth cheaper than a month ago and all-in rates are still rising. Ask airlines and their agents for fuel-surcharge cuts on Cairo lanes now. WorldACD warns it “may be premature” to budget for lower rates in 2027."},
        {"k": "box", "kicker": "From Cairo", "title": "A cargo link to Urumqi, and a weekly Liège freighter", "blocks": [
            P("EgyptAir Cargo has launched a regular cargo service between Urumqi and Cairo, STAT Times reports from an announcement by China's ambassador; the start date, aircraft and frequency have not been disclosed. My Freighter began weekly Cairo–Liège freighter flights this month.", ["st_urc", "acn_myf"]),
        ]},
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 76, "max": 10, "prefix": "$", "suffix": "/kg", "dp": 2,
         "sub": "WorldACD · spot rates, US$ per kg · week to 6 Dec", "title": "What a kilo costs to fly",
         "rows": [["Japan → US", 8.99, "spot"], ["Asia Pacific → US", 8.21, "spot"],
                  ["Asia Pacific → Europe", 5.42, "spot"], ["Worldwide", 4.22, "gold"]],
         "note": "Asia Pacific–Europe fell 1% in the week, its first fall since August; tonnage on the lane was 19% below last year.", "src": ["st_wk49", "acn_wk49"]},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "−2%", "label": "air volumes, week to 13 Dec, week on week", "asof": "WorldACD", "src": ["acn_peak"]},
            {"value": "+70%", "label": "spot rates from the Middle East and South Asia, y/y", "delta": "▲ costs more", "dir": "up", "asof": "WorldACD, week to 6 Dec", "src": ["st_wk49"]},
            {"value": "$130.86", "label": "jet fuel per barrel, global average", "delta": "▼ 9.5% w/w", "dir": "down", "asof": "IATA", "src": ["iata_fuel", "acn_fuel"]},
            {"value": "+24%", "label": "air cargo rates, full-year 2026 (tonnage +5%)", "asof": "WorldACD", "src": ["acn_peak"]},
        ]},
        {"k": "space", "mm": 3},
        {"k": "panel", "kicker": "Planning", "title": "Three holidays, one window", "blocks": [
            P("Lunar New Year (6 February), Ramadan, expected two days later, and Valentine's Day fall together for the first time since the mid-1990s, The Loadstar reports. Importers restocking from Asia and flower exporters will want the same space.", ["ls_triple"]),
        ]},
    ]]},
    {"k": "rule"},
    {"k": "flow", "n": 2, "blocks": [
        brief("US imports", "Brokers go to court over the 5 January rule", "The US customs brokers' association has asked the trade court to block the rule that foreign importers of record must be CTPAT members or use a validated broker from 5 January; more than 70 trade groups want it delayed to 31 July. More than 500 validation applications are pending. Separately, a trade-court order of 18 December could open more than $30bn of tariff refunds to importers who never sued.", ["fw_cbp", "fw_ieepa"],
              "Do not count on the court: exporters selling to the US on delivered (DDP) terms should confirm a validated broker before 5 January."),
        brief("E-commerce", "Europe's parcel freighters keep leaving", "Brussels Airport's cargo rose 9.3% in November to 75,477 tonnes, with Africa growing on the export side. Europe's e-commerce imports by air were still 39% below June's level in October, Rotate data shows.", ["acn_bru"],
              "Fewer e-commerce freighters leaves more room at the hubs Egyptian exporters use. Use it when negotiating first-quarter rates."),
    ]},
]}

# ------------------------------------------------------------------ the logistics business
p_logi = {"section": "The logistics business", "title": "The logistics business", "label": "Forto fails · EU–India · Gulf freighters", "blocks": [
    {"k": "grid", "cols": "1fr 1fr", "gap": "8mm", "columns": [[
        {"k": "box", "kicker": "Rockit's read", "title": "What changed for forwarders this week", "blocks": [
            P("Three things matter for our customers. The booking deadline for Lunar New Year is mid-January, and this year it is also the deadline for Ramadan stock. The US importer rule still starts on 5 January unless a court stops it. And a digital forwarder once valued at $2.1bn ran out of money: ask who holds your cargo, and your cash."),
        ]},
        {"k": "space", "mm": 3},
        brief("Forwarders", "A $2.1bn digital forwarder files for insolvency", "Berlin's Forto, which raised more than $590m, filed for insolvency on 16 December; operations continue for now. A source told FreightWaves its net revenue was about $10m a year against $60m of operating costs.", ["fw_forto"],
              "A booking platform is not a balance sheet. Check any new provider's payment terms and who issues the bill of lading."),
        brief("Trade deals", "India gets duty-free air access to the EU", "The EU and India signed their free trade agreement on 16 December. Consultancy Aevean calculates that the duty-free share of India's air exports to the EU rises from 29% to 91% when it takes effect, expected in 2027.", ["acn_euin"],
              "Indian apparel, textiles and pharma compete with Egypt's in Europe: the tariff edge narrows from 2027."),
        brief("Africa", "A weekly freighter for Kenya's growers", "DHL Global Forwarding runs a weekly Nairobi–Liège freighter with about 100 tonnes a flight for flowers and produce.", ["acn_nbo"],
              "Kenyan produce now lands at the same Belgian gateway as Cairo's new freighter, before Valentine's Day."),
    ], [
        {"k": "table", "caption": "Deals and moves · 14–21 Dec", "head": ["Company", "What happened"],
         "rows": [
             {"cells": ["Kuehne+Nagel", "Buys Danish road group Freja: 1,200 staff, $820.5m sales"], "src": ["fw_freja"]},
             {"cells": ["UPS", "Orders eight 777Fs and twelve 777-8Fs, from 2028"], "src": ["acn_ups"]},
             {"cells": ["DSV", "Long-term charter of an Air Atlanta 747-400 freighter"], "src": ["acn_dsv"]},
             {"cells": ["ANA Cargo", "Suspected cyber attack halts domestic cargo acceptance"], "src": ["acn_ana"]},
             {"cells": ["DHL (EAT Leipzig)", "Pilots hold a 12-hour warning strike, 17–18 Dec"], "src": ["acn_eat"]},
         ]},
        brief("Gulf hubs", "Emirates adds freighters while Dubai's cargo shrinks", "Emirates SkyCargo's freighter network grew from just over 40 destinations in March to 68, with 21 freighters, including a new Dubai–Casablanca–Paris rotation. Dubai International's cargo fell nearly a quarter in January–September, EnterpriseAM reports, and analysts cite UAE import yields 60–80% higher since the war began.", ["acn_ek", "eam_uae"],
              "Gulf carriers will be hunting transit cargo in 2027, including Asia–North Africa. Ask for quotes via Dubai as well as direct."),
        brief("2027 outlook", "More air capacity than demand", "On a Flexport webinar, Xeneta forecast air capacity growing 3–5% in 2027 against demand of 2–4%, and consultancy Aevean 5–7% against 3–5%. Aevean said capacity grew just under 2.5% this year because the Gulf conflict cut flying hours. Data-centre cargo rose from about 4% of air tonnage in 2025 to nearly 7% in 2026.", ["st_cap27"],
              "Tender air freight in the first quarter with index-linked clauses, not fixed twelve-month rates."),
    ]]},
    {"k": "space", "mm": 2},
    {"k": "kicker", "text": "Air and logistics in four numbers"},
    {"k": "tiles", "cols": 4, "items": [
        {"value": "$2.1bn", "label": "Forto's last valuation, before insolvency on 16 Dec", "asof": "FreightWaves", "src": ["fw_forto"]},
        {"value": "91%", "label": "of India → EU air trade duty-free under the new deal (29% now)", "asof": "Aevean via Air Cargo News", "src": ["acn_euin"]},
        {"value": "68", "label": "Emirates SkyCargo freighter destinations (just over 40 in March)", "asof": "Emirates, 17 Dec", "src": ["acn_ek"]},
        {"value": ">$30bn", "label": "US tariff refunds a court order could open to non-litigants", "asof": "FreightWaves, 21 Dec", "src": ["fw_ieepa"]},
    ]},
]}
