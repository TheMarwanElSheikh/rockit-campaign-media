#!/usr/bin/env python3
"""Full edition, Voyage 005 (14 Dec 2026). Writes edition.json next to this file.

Every figure was read on a fetched source page between 7 and 14 December 2026 (see research/ and AUDIT_EDITION.md).
Ocean, Suez/Red Sea/Hormuz, carriers, air and logistics pages live in part_ocean_air.py; geopolitics in edition_geo.py;
the cover, briefing, Egypt desk, toolkit and calendar are here.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from part_ocean_air import SOURCES as S1, P, brief, p_ocean, p_straits, p_costs, p_air, p_logi  # noqa: E402
from edition_geo import SOURCES as S2, p_geo, p_war  # noqa: E402

EAM = "EnterpriseAM"
ZW = "Zawya"

S3 = {
    "zw_fuel": (ZW + " / Reuters", "Egypt raises fuel prices by around 10% amid global energy market pressures", "10 Dec 2026", "https://www.zawya.com/en/business/consumer-retail/egypt-raises-fuel-prices-by-around-10-amid-global-energy-market-pressures-2900825"),
    "eam_gas": (EAM, "Inflation roars back to 14.3% in November, before fuel hikes even hit (incl. industrial gas decree)", "13 Dec 2026", "https://enterpriseam.com/egypt/2026/12/13/inflation-roars-back-to-14-3-in-november-before-fuel-hikes-even-hit/"),
    "eam_cpi": (EAM, "Inflation accelerates for the first time since July", "10 Dec 2026", "https://enterpriseam.com/egypt/2026/12/10/inflation-accelerates-for-the-first-time-since-july/"),
    "eam_fed": (EAM, "The Fed's latest hike puts the CBE in a tight spot as fuel prices go up at home", "10 Dec 2026", "https://enterpriseam.com/egypt/2026/12/10/the-feds-latest-hike-puts-the-cbe-in-a-tight-spot-as-fuel-prices-go-up-at-home/"),
    "eam_fert": (EAM, "EGX30 gains 3.14% in November (incl. nitrogen-fertiliser gas deal)", "7 Dec 2026", "https://enterpriseam.com/egypt/2026/12/07/egx30-gains-3-14-in-november-ending-its-only-back-to-back-monthly-loss-of-2026/"),
    "eam_imf": (EAM, "IMF releases our last USD 2.3 bn, with a list of what's still unfinished", "13 Dec 2026", "https://enterpriseam.com/egypt/2026/12/13/imf-releases-our-last-usd-2-3-bn-with-a-list-of-whats-still-unfinished/"),
    "zw_netp": (ZW, "Egypt reschedules National Program for Economic Transformation launch to December 24", "10 Dec 2026", "https://www.zawya.com/en/economy/egypt-reschedules-national-program-for-economic-transformation-launch-to-december-24-2898181"),
    "eam_nir": (EAM, "Short selling returns to the EGX on 17 December (net reserves data point)", "9 Dec 2026", "https://enterpriseam.com/egypt/2026/12/09/short-selling-returns-to-the-egx-on-17-december-with-three-brokers-cleared/"),
    "eam_cal": (EAM, "Cairo uses its first call with Israel's new government to press for Gaza aid (edition incl. the calendar)", "13 Dec 2026", "https://enterpriseam.com/egypt/2026/12/13/734518/"),
    "eam_ramadan": (EAM, "How to build a New Year plan that survives past Ramadan", "11 Dec 2026", "https://enterpriseam.com/egypt/2026/12/11/how-to-build-a-new-year-plan-that-survives-past-ramadan/"),
    "eam_acid": (EAM, "Customs Authority extends its ACID waiver for transit cargo until December 2027", "7 Dec 2026", "https://enterpriseam.com/egypt/2026/12/07/customs-authority-extends-its-acid-waiver-for-transit-cargo-until-december-2027/"),
    "eam_naf": (EAM, "Importers will soon track their sea cargo live on Nafeza", "7 Dec 2026", "https://enterpriseam.com/egypt/2026/12/07/importers-will-soon-track-their-sea-cargo-live-on-nafeza/"),
    "eam_roy": (EAM, "A non-final court ruling against EGP 1 bn in Customs royalty claims could help other multinationals", "8 Dec 2026", "https://enterpriseam.com/egypt/2026/12/08/a-non-final-court-ruling-against-egp-1-bn-in-customs-royalty-claims-could-help-other-multinationals-that-manufacture-here/"),
    "pres_sok": (ZW + " / Egyptian Presidency", "President El-Sisi witnesses the inauguration of Sokhna Port development project", "7 Dec 2026", "https://www.zawya.com/en/press-release/africa-press-releases/egypt-president-el-sisi-witnesses-the-inauguration-of-sokhna-port-development-project-2856953"),
    "zw_scz": (ZW + " / Reuters", "Egypt signs $1.4bln in Suez zone deals, led by Chinese tyre projects", "9 Dec 2026", "https://www.zawya.com/en/business/industry/egypt-signs-1.4bln-in-suez-zone-deals-led-by-chinese-tyre-projects-2889676"),
    "eam_garg": (EAM, "Credit Agricole Egypt lined up for EBRD green finance (incl. Irem's Gargoub port plot)", "10 Dec 2026", "https://enterpriseam.com/egypt/2026/12/10/credit-agricole-egypt-lined-up-for-up-to-usd-8-5-mn-in-ebrd-green-finance/"),
    "eam_sk": (EAM, "Saudi crude is loading again at Sidi Kerir terminal after ten days without a cargo (incl. the USD 28 bn fuel bill)", "13 Dec 2026", "https://enterpriseam.com/egypt/2026/12/13/saudi-crude-is-loading-again-at-sidi-kerir-terminal-after-ten-days-without-a-cargo/"),
    "zw_dangote": (ZW + " / Daily News Egypt", "Dangote plans 700,000-barrel-a-day refinery in Egypt", "10 Dec 2026", "https://www.zawya.com/en/projects/energy/dangote-plans-700000-barrel-a-day-refinery-in-egypt-2900916"),
    "zw_trade": (ZW + " / Arab Finance", "Egypt's trade deficit surges 42% YoY in September: CAPMAS", "8 Dec 2026", "https://www.zawya.com/en/economy/egypts-trade-deficit-surges-42-yoy-in-september-capmas-2862121"),
    "zw_chem": (ZW + " / Daily News Egypt", "Egypt's chemical, fertiliser exports exceed $11bln, target $12bln by year-end", "8 Dec 2026", "https://www.zawya.com/en/projects/egypts-chemical-fertiliser-exports-exceed-11bln-target-12bln-by-year-end-2857257"),
    "zw_mach": (ZW + " / Daily News Egypt", "Egypt targets 15 markets through machinery, equipment buyers' mission", "8 Dec 2026", "https://www.zawya.com/en/projects/egypt-targets-15-markets-through-machinery-equipment-buyers-mission-2857261"),
    "eam_sudan": (EAM, "The southern corridors: Egypt–Sudan rail consultant weeks away", "8 Dec 2026", "https://enterpriseam.com/egypt/2026/12/08/the-treasury-will-take-an-automatic-annual-cut-of-mostakbal-misrs-development-zone-surplus-and-sovereign-fund-returns/"),
    "zw_winch": (ZW + " / Daily News Egypt", "Winch Logistics targets 15,000 monthly shipments, 20,000 drivers by end-2027", "9 Dec 2026", "https://www.zawya.com/en/business/egypt-winch-logistics-targets-15000-monthly-shipments-20000-drivers-by-end-2027-2884361"),
    "eam_trucks": (EAM, "Egypt's bus and truck growth comes from the bottom of the range", "9 Dec 2026", "https://enterpriseam.com/egypt/2026/12/09/egypts-bus-and-truck-growth-comes-from-the-bottom-of-the-range-while-investment-goes-to-the-top/"),
    "eam_mawani": (EAM + " Infrastructure", "Saudi ports handle 23% more containers in November as transshipment falls", "10 Dec 2026", "https://enterpriseam.com/infrastructure/2026/12/10/saudi-ports-handle-23-more-containers-in-november-as-transshipment-falls/"),
    "eam_agl": (EAM, "AGL clears its last hurdle for Egytrans Nosco · still in force", "6 Dec 2026", "https://enterpriseam.com/egypt/2026/12/06/agl-clears-its-last-hurdle-for-egytrans-nosco/"),
    "eam_ets1": (EAM, "Brussels adds Damietta and Abu Qir to EU carbon-scheme transshipment list · in force", "1 Dec 2026", "https://enterpriseam.com/egypt/2026/12/01/brussels-adds-damietta-and-abu-qir-to-eu-carbon-scheme-transshipment-list/"),
}
SOURCES = {**S1, **S2, **S3}

cover = {
    "kicker": "Cover story · Asia → Egypt rates",
    "headline": "The Med nears $7,000.",
    "deck": "Asia–Mediterranean rates climbed for a fourth week as the next carrier increases arrive, Egypt raised fuel prices and saw inflation jump, and Iran set a new rule for ships that call at Israel. Sixteen pages on what that means for cargo that touches Egypt.",
    "standfirst": "Freightos' daily Asia–Med rate passed $7,000 per 40ft, and Xeneta says the Med could set a 2026 high after the 14–15 December increases. Suez had its busiest container week in a year. At home, diesel rose EGP 2 a litre and urban inflation reached 14.3% before the IMF released its last $2.3bn.",
    "src": ["freightos", "xeneta", "drewry_rsdt", "zw_fuel", "eam_gas", "eam_imf"],
    "contents": [
        {"p": "02", "sec": "The briefing", "what": "60 seconds · market dashboard"},
        {"p": "03", "sec": "Ocean freight", "what": "the Med near $7,000 · 14–15 Dec"},
        {"p": "04", "sec": "Suez, Red Sea & Hormuz", "what": "a record week · Gulf of Oman"},
        {"p": "05", "sec": "Carriers & costs", "what": "record capacity · fuel falls"},
        {"p": "06", "sec": "Air cargo", "what": "rates up, volumes flat · Cardiff"},
        {"p": "07", "sec": "The logistics business", "what": "AI cargo · detours · deals"},
        {"p": "08", "sec": "Geopolitics & trade policy", "what": "Iran's Israel-call ban"},
        {"p": "09", "sec": "War, sanctions & trade rules", "what": "Gulf energy · Black Sea · Syria"},
        {"p": "10", "sec": "Egypt desk", "what": "fuel +10% · inflation · IMF"},
        {"p": "11", "sec": "Egypt & the region", "what": "Sokhna · Damietta · Jeddah"},
        {"p": "12", "sec": "The toolkit", "what": "your landed cost, line by line"},
        {"p": "13", "sec": "Calendar & glossary", "what": "dates to diarise"},
        {"p": "14", "sec": "Sources", "what": "every figure, footnoted (pp. 14–15)"},
        {"p": "16", "sec": "About Rockit", "what": "services · offices · tools"},
    ],
    "status_asof": "as reported 7–13 Dec 2026",
    "status": [
        {"name": "Suez Canal", "state": "open", "label": "Recovering", "note": "68 container ships in a week, a one-year record.", "src": ["drewry_rsdt"]},
        {"name": "Bab el-Mandeb", "state": "restricted", "label": "Risk", "note": "No merchant-ship attack verified; crews refusing transits.", "src": ["mi_filipino"]},
        {"name": "Saudi Red Sea ports", "state": "partial", "label": "Under fire", "note": "Coalition says a Houthi missile hit Farasan's pier, 5 Dec.", "src": ["an_farasan"]},
        {"name": "Strait of Hormuz", "state": "restricted", "label": "Severe", "note": "Gulf of Oman raised to substantial; 7 tankers hit 4–7 Dec.", "src": ["gc_six"]},
        {"name": "East Med & Israel calls", "state": "partial", "label": "New rule", "note": "Iran says Israel callers lose Hormuz access from 1 Jan.", "src": ["mi_pgsa"]},
    ],
    "numbers": [
        {"value": "$5,793", "label": "Shanghai → Genoa, 40ft (+4%)", "src": ["drewry"]},
        {"value": ">$7,000", "label": "Asia → Med daily rate, Freightos", "src": ["freightos"]},
        {"value": "68", "label": "Suez container ships in a week", "src": ["drewry_rsdt"]},
        {"value": "14.3%", "label": "Urban inflation, November", "src": ["eam_gas"]},
        {"value": "$2.3bn", "label": "IMF's final release, 11 Dec", "src": ["eam_imf"]},
    ],
}

# ------------------------------------------------------------------ page 2: briefing
p_brief = {"section": "The briefing", "title": "The briefing", "label": "If you read one page, read this", "blocks": [
    {"k": "grid", "cols": "1.22fr 1fr", "gap": "8mm", "columns": [[
        {"k": "kicker", "text": "From the desk"},
        P("Welcome to Voyage 005 of *The Rockit Manifest*. Last week we promised four follow-ups. The IMF: its Board approved the final reviews on 11 December and released about $2.3bn. The 14–15 December increases: they take effect this week, and the market is already close to them. The first EU carbon charges on Damietta and Abu Qir relays: no carrier figure on any page we could read. Hapag-Lloyd's 2027 fuel surcharge: still not found.", cls="drop"),
        P("Every figure is footnoted to the page we read it on. Where a claim comes from one side of a conflict, we say so. *Why it matters* and *Rockit's read* are our analysis, kept apart from the reporting. — **The Rockit desk, Cairo**"),
        {"k": "kicker", "text": "The week in 60 seconds"},
        {"k": "ticks", "items": [
            "**Ocean:** Drewry Shanghai–Genoa +4% to $5,793 per 40ft; Xeneta Far East–Med $6,246; Freightos daily Asia–Med past $7,000.",
            "**This week:** Maersk's Med surcharge rises to $2,000 per 40ft from 14 December; MSC's East Med tariff to $7,500 from 15 December.",
            "**Suez:** 68 container ships in the week to 6 December, a one-year record; Gemini's switch is complete.",
            "**Hormuz:** the Gulf of Oman threat level was raised after seven tankers were hit on 4–7 December; Iran says ships that call at Israel lose Hormuz access from 1 January.",
            "**Red Sea:** the coalition says a Houthi missile hit the pier at Saudi Arabia's Farasan port; no attack on a merchant ship was verified.",
            "**Air:** November tonnage +2%, spot rates +42% to $4.06 per kg.",
            "**Egypt:** fuel up about 10% on 10 December, urban inflation 14.3% in November, the IMF's last $2.3bn released; the CBE meets on 17 December.",
            "**Customs:** transit cargo from any origin needs no ACID number until 8 December 2027; Nafeza will add live sea-cargo tracking.",
        ], "srcs": [["drewry", "xeneta", "freightos"], ["cn_maersk_pss", "cn_msc_fak"], ["drewry_rsdt", "maersk_ap"], ["gc_six", "mi_pgsa"],
                    ["an_farasan"], ["st_wacd"], ["zw_fuel", "eam_gas", "eam_imf", "eam_cal"], ["eam_acid", "eam_naf"]]},
    ], [
        {"k": "box", "kicker": "Rockit's read", "title": "Three moves for this week", "blocks": [
            {"k": "ticks", "items": [
                "**Importing from Asia?** Get confirmed loads sailing before 14–15 December where you can. For 2027, do not fix a year's rates at December's peak: Asia–Med capacity scheduled for January is a record.",
                "**Moving cargo inside Egypt?** Diesel is EGP 2 a litre dearer. Expect road rates to be re-quoted, and keep pound quotes short until after the CBE meets on 17 December.",
                "**Planning for Ramadan?** Lunar New Year falls on 6 February and Ramadan is expected around 8 February. Load Asian cargo in January, before the last and fullest sailings.",
            ]},
        ]},
        {"k": "space", "mm": 4},
        {"k": "panel", "kicker": "How to read this issue", "blocks": [
            P("Small gold numbers after a sentence point to the numbered source list on pages 14–15. Spot indices are market averages, not quotations. Tariffs (FAK) are carriers' published base rates, before local charges."),
            P("Dashboard colours show cost to you: red costs you more, green costs you less, grey is context."),
        ]},
    ]]},
    {"k": "rule"},
    {"k": "kicker", "text": "Market dashboard · latest readings"},
    {"k": "tiles", "cols": 4, "items": [
        {"value": "$4,358", "label": "Drewry WCI composite, per 40ft", "delta": "▲ 1% w/w", "dir": "up", "asof": "10 Dec", "src": ["drewry"]},
        {"value": "$6,246", "label": "Far East → Med spot (Xeneta), per 40ft", "delta": "▲ 1.1% w/w", "dir": "up", "asof": "10 Dec", "src": ["xeneta"]},
        {"value": "$5,793", "label": "Drewry Shanghai → Genoa, per 40ft", "delta": "▲ 4% w/w", "dir": "up", "asof": "10 Dec", "src": ["drewry"]},
        {"value": "$789", "label": "VLSFO per tonne, Global 20 Ports average", "delta": "▼ $29 w/w", "dir": "down", "asof": "11 Dec", "src": ["sb_prices"]},
        {"value": "$4.06/kg", "label": "Worldwide air spot rate (WorldACD)", "delta": "▲ 11% m/m · +42% y/y", "dir": "up", "asof": "November", "src": ["st_wacd"]},
        {"value": "EGP 22.50", "label": "Diesel per litre, from 10 December", "delta": "▲ EGP 2", "dir": "up", "asof": "Petroleum Ministry via Reuters", "src": ["zw_fuel"]},
        {"value": "68 / wk", "label": "Suez container transits, week to 6 Dec", "delta": "▲ 162% y/y", "dir": "flat", "asof": "Drewry", "src": ["drewry_rsdt"]},
        {"value": "~54.10", "label": "EGP per USD (Reuters conversion; no CBE rate readable)", "dir": "flat", "asof": "10 Dec", "src": ["zw_fuel"]},
    ]},
]}

# ------------------------------------------------------------------ Egypt desk
p_egypt = {"section": "Egypt desk", "title": "Egypt desk", "label": "Fuel +10% · inflation 14.3% · the IMF's last tranche", "blocks": [
    {"k": "grid", "cols": "1.15fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Costs at home", "head": "Fuel up 10%, three weeks early",
         "deck": "Diesel and petrol rose on 10 December, inflation jumped, and the IMF released its last tranche, all before the Central Bank's final meeting of the year.",
         "text": [
             "The Petroleum Ministry raised fuel prices by 9–10% in the early hours of 10 December, Reuters reports, before a freeze that was due to run to the end of the year. Diesel rose EGP 2 to EGP 22.50 a litre; 80-, 92- and 95-octane petrol now cost EGP 22.75, 24.50 and 26.50. The ministry cited dearer crude and a weaker pound; the pricing committee next meets at the end of March. From 16 December a separate decree sets gas for industry at $14 per mmbtu for cement, $8.75 for steel, non-nitrogen fertilisers and petrochemicals, and $7.75 for other industries.",
             "Annual urban inflation rose to 14.3% in November from 12.7%, above every forecast in a Reuters poll and before the fuel rise, EnterpriseAM reports from official data; core inflation also reached 14.3%. On 11 December the IMF Board approved the final reviews of Egypt's programme, releasing about $2.3bn four days before it expires; the IMF warned that “an escalation of regional conflicts could disrupt trade and investment”.",
         ], "src": ["zw_fuel", "eam_gas", "eam_cpi", "eam_imf"],
         "why": "Diesel is the biggest cost in Egyptian trucking: expect port–Cairo and Sokhna–industrial-zone road rates to be re-quoted. Cement, steel and fertiliser exporters face new gas costs from 16 December, which can move ex-works prices and loading programmes."},
    ], [
        {"k": "chart", "type": "vbar", "width_mm": 68, "height_mm": 30, "min": 0, "max": 16, "suffix": "%", "dp": 1, "kind": "gold",
         "sub": "Urban inflation, % y/y · via EnterpriseAM", "title": "Inflation jumps before the fuel rise",
         "rows": [["Oct", 12.7], ["Nov", 14.3], ["Core Oct", 13.1], ["Core Nov", 14.3]],
         "note": "Headline, then core. Monthly prices rose 1.7%, the fastest since March; food led. December will include the fuel rise.", "src": ["eam_gas", "eam_cpi"]},
        {"k": "kicker", "text": "Money & policy"},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "$2.3bn", "label": "IMF's final release; programme ends 15 Dec", "asof": "IMF via EnterpriseAM, 11 Dec", "src": ["eam_imf"]},
            {"value": "17 Dec", "label": "CBE rate meeting; overnight deposit rate 20%", "asof": "EnterpriseAM", "src": ["eam_cal", "eam_gas"]},
            {"value": "$57.57bn", "label": "net international reserves, end-November, a record", "asof": "CBE via EnterpriseAM", "src": ["eam_nir"]},
            {"value": "~54.10", "label": "EGP per USD (Reuters conversion; no CBE rate readable)", "asof": "10 Dec", "src": ["zw_fuel"]},
        ]},
        {"k": "kicker", "text": "Trade fairs in Cairo"},
        {"k": "ticks", "items": [
            "**17–20 Dec:** Handling Expo, MacTech and Airtech, EIEC.",
            "**9–12 Jan:** Afro Plast, EIEC.",
            "**1–3 Feb:** Agri Expo, CICC.",
        ], "srcs": [["eam_cal"], ["eam_cal"], ["eam_cal"]]},
    ]]},
    {"k": "rule"},
    {"k": "grid", "cols": "1.1fr 1fr", "gap": "9mm", "columns": [[
        {"k": "box", "kicker": "After the IMF", "title": "Rates, the pound and the plan", "blocks": [
            P("The US Federal Reserve raised rates by a quarter point on 9 December. Egypt's net reserves reached a record $57.57bn at the end of November. The CBE's Monetary Policy Committee meets on Thursday 17 December, with inflation above forecast and the fuel rise still to come.", ["eam_fed", "eam_nir", "eam_cal"]),
            P("The government moved the launch of its 2027–2030 economic transformation programme from 12 to 24 December. The IMF expects inflation of about 15% by the end of 2026, and Deutsche Bank raised its December forecast to about 15%.", ["zw_netp", "eam_imf", "eam_gas"]),
        ]},
    ], [
        {"k": "kicker", "text": "Customs & trade rules watch"},
        {"k": "ticks", "items": [
            "**Transit cargo:** cargo from any country can transit Egyptian ports without an ACID number until 8 December 2027, if importer and exporter are both foreign and the final destination is outside Egypt.",
            "**Nafeza:** importers will “soon” track sea cargo live, from the export port to the start of clearance; no launch date yet.",
            "**Valuation:** a non-final court ruling threw out about EGP 1bn of customs claims that added foreign royalties to raw-material values.",
            "**Forwarding deal:** the deadline for AGL's offer for Egytrans Nosco is 21 December.",
            "**Fertiliser gas:** nitrogen-fertiliser makers agreed to pay 50% more for gas under a 45-day deal from 16 November, which runs to about 31 December (our arithmetic).",
        ], "srcs": [["eam_acid"], ["eam_naf"], ["eam_roy"], ["eam_agl"], ["eam_fert"]]},
    ]]},
]}

# ------------------------------------------------------------------ Egypt & region
p_region = {"section": "Egypt desk", "title": "Egypt & the region", "label": "Sokhna · Damietta · Jeddah · trade", "blocks": [
    {"k": "flow", "n": 2, "blocks": [
        brief("Sokhna", "A new port, and tyre makers for Europe", "President Sisi inaugurated the upgraded Sokhna port and its Red Sea Container Terminal on 7 December, with a rail link to the high-speed line inside the port. Two days later, contracts worth about $1.4bn were signed in the zone, led by Sailun's $1bn plant for up to 24m tyres a year. Reuters notes that making tyres there can avoid the EU's new anti-subsidy duties on Chinese tyres.", ["pres_sok", "zw_scz"],
              "Expect machinery imports first, then steady tyre export boxes from Sokhna to Europe. Rules-of-origin papers will matter."),
        brief("Damietta", "A Syria feeder, and a Beirut link for Alexandria", "ONE will connect Syria to its Far East–Med MD1 service through a Damietta–Latakia feeder from early February. The US eased export controls on Syria from 8 December (page 9). Alexandria's port authority reviewed a draft cooperation agreement with the port of Beirut.", ["cn_one_syria", "fr_syria", "cn_alex"],
              "Damietta gains a transshipment role for Syria, and possibly new Levant slots for Egyptian exporters."),
        brief("Red Sea", "More Jeddah capacity, more of the same ships", "Heung-A and Sinokor join ONE on a weekly China–Jeddah–Sokhna loop of eight ships of about 7,000 TEU, now sold by six companies; Container News warns that six marketers “do not offer six independent operational alternatives”. Maersk's new Blue Nile service links India with Jeddah from 6 January, with no Egyptian call. Saudi ports handled 23% more boxes in November while transshipment fell 11.8%.", ["cn_srx", "cn_beyond", "cn_bluenile", "eam_mawani"],
              "When splitting Asia–Sokhna bookings across carriers for resilience, check they are not on the same ship."),
        brief("Energy", "A $28bn fuel and gas bill", "The Petroleum Minister said securing fuel and gas cost $28bn this year, against about $18bn without the regional crisis. Nigeria's Dangote Group plans a 700,000 barrel-a-day refinery in Egypt, with no site, cost or timeline given.", ["eam_sk", "zw_dangote"],
              "Energy imports are the main drain on dollars, which links fuel prices, the pound and import financing."),
        brief("Trade", "Energy drives the import bill", "Imports rose 21.2% in September to $10.6bn, led by natural gas (+87.6%), while exports rose 5.6% to $5.3bn, CAPMAS figures show. Chemical and fertiliser exports have passed $11bn this year (+33%). The trade ministry is due to publish 2026 export figures by the end of December.", ["zw_trade", "zw_chem", "zw_mach"],
              "Import growth is energy, not general cargo: container import volumes are not rising as fast as the headline bill."),
        brief("Road & rail", "Trucks, platforms and a line to Sudan", "Five Egyptian consortia are competing to study the Egypt–Sudan rail link, with a choice “weeks” away. Truck sales rose 26% in January–September, imported trucks by 83%. Digital freight platform Winch targets 15,000 trips a month by the end of 2027, citing higher fuel and operating costs.", ["eam_sudan", "eam_trucks", "zw_winch"],
              "Digital platforms help with spot domestic capacity as fuel rises; check their insurance and liability terms."),
        brief("EU carbon", "Brussels debates wider relay relief", "EnterpriseAM reported that from 10 December the EU treats Damietta and Abu Qir as transshipment hubs for its carbon scheme. On 7 December the European Parliament's environment committee backed a wider exemption for hub calls where more than 60% of unloaded boxes are transshipment, port groups say; EU ports and the NGO T&E warn it favours hub-and-spoke routings. It is a committee position, and the plenary vote has slipped to January or February.", ["eam_ets1", "feport", "hsn_ets"],
              "Nothing changes on bills yet. For Europe cargo relayed at Damietta or Abu Qir, ask each carrier for its ETS line on sailings after 10 December."),
        brief("Industry", "A heavy-lift plot on the North Coast", "Italy's Irem signed a 15-year agreement with the Alexandria Port Authority for about 200,000 m² at Gargoub, west of Marsa Matrouh, for pipeline systems, heavy steel structures and the re-export of metal units.", ["eam_garg"],
              "A new site for project and heavy-lift cargo on the western coast."),
    ]},
]}

# ------------------------------------------------------------------ toolkit
p_tool = {"section": "The toolkit", "title": "The toolkit", "label": "Practical · your landed cost, line by line", "blocks": [
    {"k": "box", "kicker": "Rockit explains", "title": "Five weeks of cost changes, and what to ask about each", "style": "margin-bottom:4mm", "blocks": [
        P("Between now and the middle of January, several lines on a typical import or export bill change: ocean surcharges, local diesel, industrial gas, the pound, and new rules at Hormuz and in the US. These are the dates in this issue that change what you pay. Each carrier's or authority's own notice is what counts."),
        {"k": "html", "html": '''<table class="t" style="color:#e7e3d3;margin-top:1mm"><tr><th style="color:#a9b1c2;border-color:#d6d2c2">Date</th><th style="color:#a9b1c2;border-color:#d6d2c2">What changes</th><th style="color:#a9b1c2;border-color:#d6d2c2">What to ask</th></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>10 Dec</b></td><td style="border-color:#2c3b5c">Diesel up EGP 2 to EGP 22.50 a litre</td><td style="border-color:#2c3b5c">Your haulier's fuel basis, and when a new road rate applies</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>14–15 Dec</b></td><td style="border-color:#2c3b5c">Maersk Med surcharge $2,000 per 40ft; MSC East Med tariff $7,500</td><td style="border-color:#2c3b5c">Which date counts, and the surcharges on top, in writing</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>16 Dec</b></td><td style="border-color:#2c3b5c">New gas prices for industry ($7.75–14 per mmbtu)</td><td style="border-color:#2c3b5c">Suppliers' ex-works price validity</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>17 Dec</b></td><td style="border-color:#2c3b5c">Central Bank rate decision</td><td style="border-color:#2c3b5c">How long a pound quote stays valid</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>1 Jan</b></td><td style="border-color:#2c3b5c">Iran's Hormuz ban on ships that call at Israel (announced)</td><td style="border-color:#2c3b5c">Whether the ship on your Gulf service calls Israel</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>5 Jan</b></td><td style="border-color:#2c3b5c">US rule: foreign importers of record need CTPAT or a validated broker</td><td style="border-color:#2c3b5c">Your US broker's CTPAT status, before you ship DDP</td></tr></table>'''},
        P("Sources: Reuters (fuel), Container News (Maersk, MSC), EnterpriseAM (gas, CBE), Marine Insight (Iran), The Loadstar (US rule).", ["zw_fuel", "cn_maersk_pss", "cn_msc_fak", "eam_gas", "eam_cal", "mi_pgsa", "ls_cbp"], cls="small"),
    ]},
    {"k": "grid", "cols": "1fr 1fr 1fr", "gap": "6mm", "columns": [[
        {"k": "kicker", "text": "If you import"},
        {"k": "ticks", "items": [
            "Benchmark Asia–Egypt quotes against $5,800–7,000 per 40ft spot (Drewry, Xeneta, Freightos), dated 8–10 December.",
            "Load before 14–15 December where you can, and before the Lunar New Year sailings.",
            "Ask whether each booking sails via Suez or the Cape: transit times differ by one to two weeks.",
            "Keep pound-priced quotes short around 17 December.",
        ]},
    ], [
        {"k": "kicker", "text": "If you export"},
        {"k": "ticks", "items": [
            "Cement, steel and fertiliser: re-price for new gas costs from 16 December.",
            "To the UK: ask EgyptAir Cargo about the Cardiff freighter for produce.",
            "To the EU via a relay: ask for the ETS line on sailings after 10 December.",
            "To the US on DDP terms: confirm a CTPAT-validated broker before 5 January.",
        ]},
    ], [
        {"k": "kicker", "text": "If you forward"},
        {"k": "ticks", "items": [
            "Re-quote road legs for the diesel rise, with the fuel basis stated.",
            "Use the ACID transit waiver for Gulf and East Africa land-bridge offers.",
            "Check whether Gulf-service ships call Israel before 1 January.",
            "Answer the royalty question on every value declaration.",
        ]},
    ]]},
    {"k": "rule"},
    {"k": "panel", "kicker": "Ask the desk", "title": "Send us a lane", "blocks": [
        P("Tell us origin, destination, commodity, volume and timing, and we will come back with an all-in quote that names every line above, with its routing, validity and the date each charge applies."),
        P("**inquiry@rockit.com.eg** · +20 2 2690 7601 · rockit-transport.com"),
        P("Offices in Cairo, Alexandria, Ain Sokhna, Port Said and Damietta."),
    ]},
]}

# ------------------------------------------------------------------ calendar & glossary
p_cal = {"section": "Calendar & glossary", "title": "Calendar & glossary", "label": "Dates to diarise · words we use", "blocks": [
    {"k": "grid", "cols": "1.25fr 1fr", "gap": "8mm", "columns": [[
        {"k": "table", "caption": "The next eight weeks", "head": ["Date", "Event", "Why it matters"], "num_cols": [0],
         "rows": [
             {"cells": ["14 Dec", "Maersk Med PSS $2,000; CMA CGM N. Europe PSS", "Asia–Egypt cost"], "src": ["cn_maersk_pss", "cn_cma_pss"]},
             {"cells": ["15 Dec", "MSC East Med FAK $7,500; IMF programme expires", "Rates; the pound"], "src": ["cn_msc_fak", "eam_cal"]},
             {"cells": ["16 Dec", "New industrial gas prices take effect", "Export ex-works prices"], "src": ["eam_gas"]},
             {"cells": ["17 Dec", "CBE Monetary Policy Committee", "Rates and the pound"], "src": ["eam_cal"]},
             {"cells": ["17–20 Dec", "Handling Expo, MacTech, Airtech, Cairo", "Warehouse and handling kit"], "src": ["eam_cal"]},
             {"cells": ["21 Dec", "AGL tender-offer deadline for Egytrans Nosco", "MSC enters Egyptian forwarding"], "src": ["eam_agl"]},
             {"cells": ["24 Dec", "2027–2030 economic programme unveiled", "Policy after the IMF"], "src": ["zw_netp", "eam_cal"]},
             {"cells": ["30 Dec", "EU Deforestation Regulation applies", "Wood, coffee, cocoa exports"], "src": ["maersk_eu"]},
             {"cells": ["31 Dec", "MSC mid-December FAK expires at the latest", "January Asia–Med rate due"], "src": ["cn_msc_fak"]},
             {"cells": ["1 Jan 2027", "Iran's Israel-call ban; EU Russian LNG ban; min. wage EGP 8,500", "Gulf services; local costs"], "src": ["mi_pgsa", "gc_yamal", "eam_cal"]},
             {"cells": ["5 Jan 2027", "US tariff hearing requests due; CBP importer rule", "US trade"], "src": ["fr_301_cn", "ls_cbp"]},
             {"cells": ["6 Jan 2027", "Maersk Blue Nile India–Jeddah first sailing", "Red Sea relay options"], "src": ["cn_bluenile"]},
             {"cells": ["9–10 Jan 2027", "US port-fee pause and China's truce end", "Transpacific surcharge risk"], "src": ["fr_portfee", "gc_truce"]},
             {"cells": ["Mid-Jan 2027", "Gemini's Suez switch complete", "Asia–Europe transit times"], "src": ["maersk_ap"]},
             {"cells": ["25 Jan 2027", "USTR tariff hearings begin", "Final US rates may follow"], "src": ["fr_301_cn"]},
             {"cells": ["Late Jan 2027", "Premier FE4 returns via Suez", "More Suez capacity"], "src": ["cn_fe4"]},
             {"cells": ["1 Feb 2027", "EU CBAM central platform opens", "Carbon border paperwork"], "src": ["taxud_no"]},
             {"cells": ["Early Feb 2027", "ONE's Damietta–Latakia feeder starts", "Syria via Damietta"], "src": ["cn_one_syria"]},
             {"cells": ["6–8 Feb 2027", "Lunar New Year; Ramadan expected (moon sighting)", "Blank sailings; demand"], "src": ["ls_spot", "cn_blanks", "eam_ramadan"]},
         ]},
    ], [
        {"k": "kicker", "text": "Glossary"},
        {"k": "html", "html": "".join(f'<div style="padding:1.5mm 0;border-bottom:.5pt solid #e3d8bd;font-size:7.9pt;line-height:1.4"><b style="font:600 7.6pt IBM Plex Mono,monospace;color:#8a6514;letter-spacing:.06em">{k}</b> · {v}</div>' for k, v in [
            ("FAK", "Freight All Kinds: a carrier's published base rate for general cargo, regardless of commodity."),
            ("PSS", "Peak Season Surcharge: an add-on charged in busy periods."),
            ("PCD", "Price Calculation Date: the date that decides which tariff applies (for Maersk, the first-leg departure at booking)."),
            ("TEU / FEU", "Twenty- and forty-foot equivalent units: one 40ft box is two TEU."),
            ("WCI / FBX", "Drewry World Container Index and Freightos Baltic Index: weekly spot-rate benchmarks."),
            ("Blank sailing", "A scheduled sailing a carrier cancels, usually to match capacity to demand."),
            ("ACID", "Advance Cargo Information Declaration: Egypt's pre-registration number for imports, filed through Nafeza."),
            ("Transit cargo", "Goods that pass through Egypt to a final destination abroad, with foreign importer and exporter."),
            ("MPC", "The Central Bank of Egypt's Monetary Policy Committee, which sets interest rates."),
            ("Core inflation", "Inflation excluding volatile items such as fruit, vegetables and regulated prices."),
            ("JMIC / UKMTO", "Naval information centres that rate threats to Gulf and Red Sea shipping."),
            ("PGSA", "Iran's Persian Gulf Strait Authority, which says it issues Hormuz transit permits."),
            ("EU ETS", "The EU Emissions Trading System, which charges shipping lines for carbon on voyages to and from the EU."),
            ("CTPAT / IOR", "US customs' supply-chain security programme / the importer of record, legally responsible for an entry."),
        ])},
    ]]},
]}

p_sources = {"section": "Sources", "title": "Sources", "label": "Every figure, footnoted", "sources_page": True, "split": 55, "blocks": [
    P("We read every page below between 7 and 14 December 2026; earlier pages cited for rules and notices still in force are marked. Claims by parties to a conflict are attributed. *Why it matters* and *Rockit's read* are our analysis."),
]}

edition = {
    "meta": {"voyage": "005", "date_long": "14 December 2026", "pages_label": "Full edition · 16 pages", "pages": 16,
             "read_window": "7 and 14 December 2026", "title": "The Rockit Manifest · Voyage 005 · Full edition"},
    "sources": {k: {"name": v[0], "title": v[1], "date": v[2], "url": v[3]} for k, v in SOURCES.items()},
    "disclaimer": "The Rockit Manifest is published every Monday by Rockit Transport Services & Logistics (RTSL), Egypt. Figures come from the named public sources on the dates shown and may change. They are not a quotation or offer. Regulatory notes are summaries, not legal advice. © 2026 RTSL.",
    "cover": cover,
    "pages": [p_brief, p_ocean, p_straits, p_costs, p_air, p_logi, p_geo, p_war, p_egypt, p_region, p_tool, p_cal, p_sources],
    "back": {
        "headline": "Rockit Transport Services & Logistics",
        "deck": "A Cairo freight forwarder moving air, ocean and inland cargo for exporters, importers, manufacturers and project shippers.",
        "columns": [
            {"h": "Services", "items": ["Air freight", "Ocean freight: FCL and LCL", "Inland freight: our own fleet", "Customs clearance", "Project logistics", "Supply chain & warehousing"]},
            {"h": "Offices", "items": ["Cairo (HQ)", "Alexandria", "Port Ain El Sokhna", "Port Said", "Damietta Port"]},
            {"h": "Free tools", "items": ["Container tracking", "Vessel schedules", "Load calculator", "Duties & taxes calculator", "Chargeable weight"]},
        ],
        "next": ["The CBE's 17 December decision, and what it means for the pound", "Did Asia–Med pass $7,000 after the 14–15 December increases?", "How carriers respond to Iran's ban on ships that call at Israel", "Egypt's 2026 export figures, if they are published"],
        "cta_kicker": "Every Monday · rockit-transport.com/insights/categories/newsletter",
        "cta": "Send us a lane at **inquiry@rockit.com.eg** and get an all-in quote that names every line.",
    },
}
out = Path(__file__).with_name("edition.json")
out.write_text(json.dumps(edition, ensure_ascii=False, indent=1))
print("wrote", out, "·", len(SOURCES), "sources defined")
