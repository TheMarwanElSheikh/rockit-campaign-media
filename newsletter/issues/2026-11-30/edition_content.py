#!/usr/bin/env python3
"""Full edition, Voyage 003 (30 Nov 2026). Writes edition.json next to this file.

Every figure was read on a fetched source page between 23 and 30 November 2026 (see research/ and AUDIT_EDITION.md).
Ocean, Red Sea/Hormuz, carriers, air and logistics pages live in part_ocean_air.py; geopolitics in edition_geo.py;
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
CN = "Container News"

S3 = {
    "sca_rev": ("Suez Canal Authority", "Adm. Rabiee: 'REZK's technology is the first of its kind in Egypt' (November navigation statistics)", "24 Nov 2026", "https://www.suezcanal.gov.eg/English/MediaCenter/News/Pages/24-11-2026(2).aspx"),
    "zw_maersk": (ZW + " / Arab Finance", "El-Sisi, Maersk CEO discuss group's plan for full return to Suez Canal route", "26 Nov 2026", "https://www.zawya.com/en/business/el-sisi-maersk-ceo-discuss-groups-plan-for-full-return-to-suez-canal-route-2529292"),
    "eam_ets": (EAM, "EU adds Egypt's Damietta and Abu Qir ports to its carbon list for container transshipment", "30 Nov 2026", "https://enterpriseam.com/egypt/2026/11/30/eu-adds-egypts-damietta-and-abu-qir-ports-to-its-carbon-list-for-container-transshipment/"),
    "eam_cal": (EAM, "Calendar: MPC 17 Dec; IMF EFF expiry 15 Dec; Cairo trade fairs", "30 Nov 2026", "https://enterpriseam.com/egypt/2026/11/30/732937/"),
    "zw_egp": (ZW + " / Reuters", "Egypt's Everest Properties unveils $276mln commercial and logistics expansion plan (USD 1 = EGP 54.42)", "30 Nov 2026", "https://www.zawya.com/en/projects/construction/egypts-everest-properties-unveils-276mln-commercial-and-logistics-expansion-plan-2647742"),
    "eam_imf": (EAM, "IMF staff-level agreement on the final review: up to USD 2.3 bn", "19 Nov 2026", "https://enterpriseam.com/egypt/2026/11/19/imf-staff-and-the-government-reached-agreement-on-the-final-review-putting-up-to-usd-2-3-bn-on-the-table-before-the-program-expires/"),
    "zw_tbills": (ZW + " / Arab Finance", "Central Bank of Egypt unveils $1.7bln T-bills on November 26", "26 Nov 2026", "https://www.zawya.com/en/economy/central-bank-of-egypt-unveils-1.7bln-t-bills-on-november-26-2555231"),
    "eam_rostom": (EAM, "The center is holding: growth 4.9% in 1Q, 5.2–5.4% projected", "30 Nov 2026", "https://enterpriseam.com/egypt/2026/11/30/house-communications-committee-recommends-blocking-gta-6/"),
    "zw_fdi": (ZW + " / Daily News Egypt", "Egypt's net FDI reaches $18bln in FY2025/26", "30 Nov 2026", "https://www.zawya.com/en/business/north-africa/egypts-net-fdi-reaches-18bln-in-fy202526-2621652"),
    "zw_res1": (ZW + " / Arab Finance", "Saudi Arabia adds RES1 shipping service linking Jeddah to Egypt's Sokhna ports", "30 Nov 2026", "https://www.zawya.com/en/business/saudi-arabia-adds-res1-shipping-service-linking-jeddah-to-egypts-sokhna-ports-2634044"),
    "zw_cabinet": (ZW + " / Daily News Egypt", "Cabinet opens $548mln industrial finance scheme to working capital, approves Alexandria cruise terminal concession", "26 Nov 2026", "https://www.zawya.com/en/projects/cabinet-opens-548mln-industrial-finance-scheme-to-working-capital-approves-alexandria-cruise-terminal-concession-2549248"),
    "eam_inputs": (EAM, "Inputs now bankable: half of the EGP 30 bn facility moves to working capital", "26 Nov 2026", "https://enterpriseam.com/egypt/2026/11/26/ifc-lends-edita-usd-25-mn-to-more-than-double-its-iraq-capacity-adding-lines-and-a-plant-within-two-years/"),
    "zw_fz": (ZW + " / Arab Finance", "Minister outlines plans for 3 new public free zones in Upper Egypt", "23 Nov 2026", "https://www.zawya.com/en/economy/egyptian-minister-of-investment-and-foreign-trade-outlines-plans-for-3-new-public-free-zones-in-upper-egypt-2450041"),
    "eam_jeddah": (EAM + " Infrastructure", "DP World's Jeddah South Container Terminal handles a record 242.1k TEUs in October", "25 Nov 2026", "https://enterpriseam.com/infrastructure/2026/11/25/dp-worlds-jeddah-south-container-terminal-handles-a-record-242-1k-teus-in-october/"),
    "eam_mariners": (EAM + " Infrastructure", "Notice to the mariners", "30 Nov 2026", "https://enterpriseam.com/infrastructure/2026/11/30/notice-to-the-mariners/"),
    "eam_msc_ksa": (EAM + " Infrastructure", "MSC plans to double cargo on its Saudi route around Hormuz", "25 Nov 2026", "https://enterpriseam.com/infrastructure/2026/11/25/msc-plans-to-double-cargo-on-its-saudi-route-around-hormuz/"),
    "eam_trella": (EAM, "Trella closes USD 22 mn pre-Series C to fund regional expansion", "30 Nov 2026", "https://enterpriseam.com/egypt/2026/11/30/trella-closes-usd-22-mn-pre-series-c-to-fund-regional-expansion/"),
    "eam_aqm": (EAM, "African stamp at home: GOEIC admitted to the Arso Quality Mark scheme", "25 Nov 2026", "https://enterpriseam.com/egypt/2026/11/25/afdb-lines-up-usd-770-mn-of-new-egypt-financing-for-a-december-board-decision/"),
    "zw_scrap": (ZW + " / Arab Finance", "Egypt seeks EU approval to import ferrous, non-ferrous metal scrap", "23 Nov 2026", "https://www.zawya.com/en/economy/commodities/egypt-seeks-eu-approval-to-import-ferrous-non-ferrous-metal-scrap-2458922"),
    "zw_alexfert": (ZW + " / Arab Finance", "Valmore confirms natural gas price adjustment for AlexFert until end-2026", "23 Nov 2026", "https://www.zawya.com/en/business/egypt-valmore-confirms-natural-gas-price-adjustment-for-alexfert-until-end-2026-2443024"),
    "eam_lng": (EAM, "Three LNG cargoes bound for Egypt turn away as Europe outbids Cairo", "23 Nov 2026", "https://enterpriseam.com/egypt/2026/11/23/three-lng-cargoes-bound-for-egypt-turn-away-as-europe-outbids-cairo/"),
    "eam_iraq": (EAM, "Iraq weighs supplying Egypt with 10 mn barrels of crude as the two agree to lift visas", "24 Nov 2026", "https://enterpriseam.com/egypt/2026/11/24/iraq-weighs-supplying-egypt-with-10-mn-barrels-of-crude-as-the-two-agree-to-lift-visas/"),
    "zw_iraq": (ZW + " / Arab Finance", "Egypt, Iraq sign agreements to strengthen bilateral cooperation across key sectors", "24 Nov 2026", "https://www.zawya.com/en/economy/egypt-iraq-sign-agreements-to-strengthen-bilateral-cooperation-across-key-sectors-2479365"),
    "zw_jordan": (ZW + " / The Jordan Times", "Jordan, Egypt seek to boost trade, investment ties at joint business council meeting", "27 Nov 2026", "https://www.zawya.com/en/economy/investment/jordan-egypt-seek-to-boost-trade-investment-ties-at-joint-business-council-meeting-2563469"),
    "zw_africa": (ZW + " / Daily News Egypt", "Egyptian investment in Africa stands at $14bln and set to grow, says Abdelatty", "30 Nov 2026", "https://www.zawya.com/en/business/egyptian-investment-in-africa-stands-at-14bln-and-set-to-grow-says-abdelatty-2621124"),
    "eam_xfm": (EAM, "Xin Feng Ming breaks ground on USD 800 mn polyester complex in Sokhna", "26 Nov 2026", "https://enterpriseam.com/egypt/2026/11/26/xin-feng-ming-breaks-ground-on-usd-800-mn-polyester-complex-in-sokhna-as-gm-starts-groove-production/"),
    "cn_halima": (CN, "One dead, three missing after cargo ship Halima sinks off Cuba", "30 Nov 2026", "https://container-news.com/one-dead-three-missing-after-cargo-ship-halima-sinks-off-cuba/"),
    "eam_ringroad": (EAM, "Suspect responsible for Ring Road crash arrested", "26 Nov 2026", "https://enterpriseam.com/egypt/2026/11/26/suspect-responsible-for-ring-road-crash-arrested/"),
    "eam_rebate": (EAM, "Export rebates up 35%; state pays up to half the freight to new markets", "8 Nov 2026", "https://enterpriseam.com/egypt/2026/11/08/the-government-is-raising-export-rebates-by-an-average-of-35-and-picking-up-as-much-as-half-the-freight-bill-to-new-markets/"),
    "eam_wage": (EAM, "Private-sector minimum wage EGP 8.5k from January", "16 Nov 2026", "https://enterpriseam.com/egypt/2026/11/16/the-headlines-from-this-morning-22/"),
    "cn_hapag_fak": (CN, "Hapag-Lloyd raises Far East–Europe freight rates from December", "15 Nov 2026", "https://container-news.com/hapag-lloyd-raises-far-east-europe-freight-rates-from-december/"),
    "sb_hapag_mfs": ("Ship & Bunker", "Hapag-Lloyd to Introduce New Marine Fuel Surcharge from 2027", "19 Nov 2026", "https://shipandbunker.com/news/world/135496-hapag-lloyd-to-introduce-new-marine-fuel-surcharge-from-2027"),
}
SOURCES = {**S1, **S2, **S3}

cover = {
    "kicker": "Cover story · Asia → Egypt rates",
    "headline": "The Med pays more. Again.",
    "deck": "Asia–Mediterranean freight rose for a second week while the global index fell, and carriers have filed $7,500 a box for the second half of December. Suez earns twice what it did a year ago, just as the Houthis name Jeddah as a target. Sixteen pages on what that means for cargo that touches Egypt.",
    "standfirst": "Drewry's Shanghai–Genoa rate rose 8% to $4,802 per 40ft on 26 November, and Freightos has Asia–Med up 20% to about $5,200. MSC's tariff to the East Med rises to $7,500 per 40ft from 15 December, and Maersk's Med peak surcharge to $2,000 from 14 December. The Suez Canal took $593m in the first 24 days of November, up 101%.",
    "src": ["drewry", "freightos25", "cn_msc_dec2", "cn_maersk_pss", "sca_rev"],
    "contents": [
        {"p": "02", "sec": "The briefing", "what": "60 seconds · market dashboard"},
        {"p": "03", "sec": "Ocean freight", "what": "Asia–Med up again · December tariffs"},
        {"p": "04", "sec": "Suez, Red Sea & Hormuz", "what": "canal revenue doubles"},
        {"p": "05", "sec": "Carriers & costs", "what": "fuel · reliability · carbon"},
        {"p": "06", "sec": "Air cargo", "what": "October data · a Cairo freighter"},
        {"p": "07", "sec": "The logistics business", "what": "liability · e-commerce · AI"},
        {"p": "08", "sec": "Geopolitics & trade policy", "what": "new US tariffs · the cliff"},
        {"p": "09", "sec": "War, sanctions & trade rules", "what": "Libya · Gulf ports · LNG"},
        {"p": "10", "sec": "Egypt desk", "what": "EU carbon list · Suez · the pound"},
        {"p": "11", "sec": "Egypt & the region", "what": "ports · food rules · partners"},
        {"p": "12", "sec": "The toolkit", "what": "beat the mid-December step-up"},
        {"p": "13", "sec": "Calendar & glossary", "what": "dates to diarise"},
        {"p": "14", "sec": "Sources", "what": "every figure, footnoted (pp. 14–15)"},
        {"p": "16", "sec": "About Rockit", "what": "services · offices · tools"},
    ],
    "status_asof": "as reported 23–30 Nov 2026",
    "status": [
        {"name": "Suez Canal", "state": "open", "label": "Recovering", "note": "1,194 transits on 1–24 Nov (+34.8%); revenue doubled.", "src": ["sca_rev", "zw_maersk"]},
        {"name": "Bab el-Mandeb", "state": "restricted", "label": "Risk rising", "note": "Boxship boarded off Yemen on 28 Nov; Houthis push towards the strait.", "src": ["gc_marsa", "gc_houthi29"]},
        {"name": "Saudi Red Sea ports", "state": "partial", "label": "Threatened", "note": "Houthis named Jeddah as a target on 29 Nov; no strike verified.", "src": ["gc_houthi29"]},
        {"name": "Strait of Hormuz", "state": "restricted", "label": "Restricted", "note": "~38 escorted transits a day (2025: ~138); 17 tanker strikes in Nov.", "src": ["gc_hormuz24", "sp_mines"]},
        {"name": "Black Sea & east Med", "state": "restricted", "label": "Attacks", "note": "Grain ships struck 26 Nov (Splash); Russian warship sunk off Libya.", "src": ["sp_baltic", "gc_libya"]},
    ],
    "numbers": [
        {"value": "$4,802", "label": "Shanghai → Genoa, 40ft (+8%)", "src": ["drewry"]},
        {"value": "$7,500", "label": "MSC East Med tariff, 15 Dec", "src": ["cn_msc_dec2"]},
        {"value": "$593m", "label": "Suez revenue, 1–24 Nov", "src": ["sca_rev"]},
        {"value": "$4.37/kg", "label": "Gulf & S. Asia air, +70% y/y", "src": ["st_rate47"]},
        {"value": "54.42", "label": "EGP per USD, 30 Nov", "src": ["zw_egp"]},
    ],
}

# ------------------------------------------------------------------ page 2: briefing
p_brief = {"section": "The briefing", "title": "The briefing", "label": "If you read one page, read this", "blocks": [
    {"k": "grid", "cols": "1.22fr 1fr", "gap": "8mm", "columns": [[
        {"k": "kicker", "text": "From the desk"},
        P("Welcome to Voyage 003 of *The Rockit Manifest*, our Monday review for exporters, importers, manufacturers and fellow forwarders who move cargo through Egypt. Last week we said we would follow up four stories. December's Asia–Egypt tariffs are rising, and the market is following them. The Red Sea threat to Saudi ports came back, naming Jeddah. IMO's climate talks open today with no deal text on the table. Hapag-Lloyd publishes its 2027 fuel surcharge tomorrow, so that one waits for next week.", cls="drop"),
        P("Every figure is footnoted to the page we read it on. Where a claim comes from one side of a conflict, we say so. *Why it matters* and *Rockit's read* are our analysis, kept apart from the reporting. — **The Rockit desk, Cairo**"),
        {"k": "kicker", "text": "The week in 60 seconds"},
        {"k": "ticks", "items": [
            "**Ocean:** Asia–Med rose again: Drewry Shanghai–Genoa +8% to $4,802 per 40ft, Freightos +20% to about $5,200, Xeneta $5,114. The global index fell 3%.",
            "**December:** MSC's East Med tariff goes from $6,500 to $7,500 per 40ft on 15 December; Maersk's Med peak surcharge from $1,500 to $2,000 on 14 December.",
            "**Suez:** $593m of revenue in 1–24 November, up 101%; Maersk told President El-Sisi its whole network returns “over the coming months”.",
            "**Red Sea:** the Houthis threatened Saudi Red Sea ports including Jeddah on 29 November; a boxship was boarded off Yemen.",
            "**Hormuz:** ten tankers hit in a week; escorted traffic about 38 ships a day against about 138 in 2025.",
            "**Policy:** the US proposed new tariffs on 14 economies; Egypt is not one. Comments close 5 January.",
            "**Egypt:** Damietta and Abu Qir join the EU's carbon list for transshipment ports from 10 December, EnterpriseAM reports.",
            "**Money:** $1 = EGP 54.42 (Reuters, 30 Nov); IMF programme expires 15 December; CBE meets 17 December.",
        ], "srcs": [["drewry", "freightos25", "xeneta27"], ["cn_msc_fak", "cn_msc_dec2", "cn_maersk_pss"], ["sca_rev", "zw_maersk"], ["gc_houthi29", "gc_marsa"],
                    ["gc_hormuz24"], ["ustr_301"], ["eam_ets"], ["zw_egp", "eam_cal"]]},
    ], [
        {"k": "box", "kicker": "Rockit's read", "title": "Three moves for this week", "blocks": [
            {"k": "ticks", "items": [
                "**Importing from Asia?** Get cargo sailing before 14 December if you can. After that date Maersk's Med surcharge rises by $500, and MSC's tariff rises by $1,000 from 15 December.",
                "**Exporting to the EU via Damietta?** From 10 December, ask for the EU carbon (ETS) line on its own, and compare a direct call with a Damietta relay.",
                "**Shipping via Jeddah?** Ask for a plan B: a direct Sokhna call or a Port Said relay. Confirm your war-risk cover on the Red Sea leg.",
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
        {"value": "$4,032", "label": "Drewry WCI composite, per 40ft", "delta": "▼ 3% w/w", "dir": "down", "asof": "26 Nov", "src": ["drewry"]},
        {"value": "$5,114", "label": "Far East → Med spot (Xeneta), per 40ft", "delta": "▲ 1.2% w/w", "dir": "up", "asof": "26 Nov", "src": ["xeneta27"]},
        {"value": "$4,802", "label": "Drewry Shanghai → Genoa, per 40ft", "delta": "▲ 8% w/w", "dir": "up", "asof": "26 Nov", "src": ["drewry"]},
        {"value": "$824.50", "label": "VLSFO per tonne, Global 20 Ports average", "delta": "▼ $13.50", "dir": "down", "asof": "27 Nov", "src": ["sb_prices", "sb_prices20"]},
        {"value": "$3.49/kg", "label": "WorldACD global air rate", "delta": "▲ 2% w/w · +32% y/y", "dir": "up", "asof": "week 46", "src": ["acn_rate7"]},
        {"value": "38 / day", "label": "US-escorted Hormuz transits", "delta": "2025 average ~138", "dir": "flat", "asof": "JMIC, 19–21 Nov", "src": ["gc_hormuz24"]},
        {"value": "1,194", "label": "Suez transits, 1–24 Nov", "delta": "▲ 34.8% y/y", "dir": "flat", "asof": "SCA", "src": ["sca_rev"]},
        {"value": "54.42", "label": "EGP per USD", "delta": "53.39 official on 12 Nov", "dir": "up", "asof": "Reuters, 30 Nov", "src": ["zw_egp"]},
    ]},
]}

# ------------------------------------------------------------------ Egypt desk
p_egypt = {"section": "Egypt desk", "title": "Egypt desk", "label": "EU carbon list · Suez · the pound", "blocks": [
    {"k": "grid", "cols": "1.15fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Ports & carbon", "head": "Damietta and Abu Qir join the EU's carbon list",
         "deck": "From 10 December, ships that stop at the two ports on their way to Europe will pay more for carbon, EnterpriseAM reports.",
         "text": [
             "EnterpriseAM reported today that a new EU regulation adds Damietta and Abu Qir to the EU Emissions Trading System's list of “neighbouring container transshipment ports”, effective 10 December. Shipping lines that call at them on the way to Europe “will pay more for carbon”. A former Customs Authority official told the paper that EU enforcement targets “circumvention by Asian exporters, especially by the Chinese”, and that passing the cost on to cargo owners “is a certainty”. We could not read the regulation itself.",
             "On the canal, the Suez Canal Authority's own figures for 1–24 November show 1,194 transits (+34.8%), 72m net tonnes (+92.2%) and $593m of revenue (+101.2%). Tonnage is growing far faster than ship numbers, which suggests larger ships are returning first. Maersk's CEO Vincent Clerc told President El-Sisi the group is working towards the return of “its entire network” to Suez “over the coming months”.",
         ], "src": ["eam_ets", "sca_rev", "zw_maersk"],
         "why": "Damietta is a relay hub for Egypt's own boxes, not only for transshipment. From 10 December, ask for the ETS charge as its own line on Europe-bound quotes, and compare a direct call with a Damietta relay."},
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 68, "max": 700, "prefix": "$", "suffix": "m", "dp": 0,
         "sub": "Suez Canal Authority · revenue, 1–24 November", "title": "The canal's income has doubled",
         "rows": [["1–24 Nov 2025", 295, "spot"], ["1–24 Nov 2026", 593, "gold"]],
         "note": "Transits 886 → 1,194 (+34.8%); net tonnage 37m → 72m (+92.2%). The SCA does not break figures down by ship type.", "src": ["sca_rev"]},
        {"k": "kicker", "text": "Money & policy"},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "54.42", "label": "EGP per USD, 30 Nov (53.39 official on 12 Nov)", "asof": "Reuters via Zawya", "src": ["zw_egp"]},
            {"value": "20%", "label": "CBE overnight deposit rate; next MPC 17 Dec", "asof": "EnterpriseAM calendar", "src": ["eam_cal"]},
            {"value": "~$2.3bn", "label": "IMF money awaiting Board approval; programme ends 15 Dec", "asof": "no Board date found", "src": ["eam_imf", "eam_cal"]},
            {"value": "EGP 15bn", "label": "of the 15% industrial loan scheme now for working capital", "asof": "Cabinet, 25 Nov", "src": ["eam_inputs", "zw_cabinet"]},
        ]},
        {"k": "kicker", "text": "Trade fairs in Cairo"},
        {"k": "ticks", "items": [
            "**7–10 Dec:** Food Africa, Fresh Africa and Interpack MEA, Egypt International Exhibition Center (EIEC).",
            "**17–20 Dec:** Handling Expo, EIEC.",
            "**9–12 Jan:** Afro Plast, EIEC. **1–3 Feb:** Agri Expo, CICC.",
        ], "srcs": [["eam_cal"], ["eam_cal"], ["eam_cal"]]},
    ]]},
    {"k": "rule"},
    {"k": "grid", "cols": "1.1fr 1fr", "gap": "9mm", "columns": [[
        {"k": "box", "kicker": "The pound and the IMF", "title": "Two weeks to the deadline", "blocks": [
            P("The pound has slipped from 53.39 per dollar at the last official quote we could read (12 November) to 54.42 on 30 November in a Reuters conversion, so dollar freight costs about 2% more in pounds than a fortnight ago. We found no IMF Executive Board date for the final review; the programme expires on 15 December. The CBE's last rate meeting of the year is on 17 December.", ["zw_egp", "eam_cal", "eam_imf"]),
            P("The Planning Minister put growth at 4.9% in the first quarter of the fiscal year and projects 5.2–5.4% for the year “if uncertainty and risks ease slightly”.", ["eam_rostom"]),
        ]},
    ], [
        {"k": "kicker", "text": "Customs & trade rules watch"},
        {"k": "ticks", "items": [
            "**Nafeza for trucks:** Trella says it is working with the government to bring overland freight onto Nafeza, which the Finance Ministry began in September. This is Trella's account; we read no official timetable.",
            "**Africa certificate at home:** GOEIC can now issue the African Arso Quality Mark, so exporters can certify goods for the whole continent in Egypt.",
            "**Scrap:** Egypt asked the EU to list it as a destination for EU scrap; Decree 501 of 2026 tightens scrap import licensing, testing and tracing.",
            "**No new customs, ACI or Nafeza decree** dated 23–30 November was found on any page we could read.",
        ], "srcs": [["eam_trella"], ["eam_aqm"], ["zw_scrap"], None]},
    ]]},
]}

# ------------------------------------------------------------------ Egypt & region
p_region = {"section": "Egypt desk", "title": "Egypt & the region", "label": "Ports · food rules · energy · partners", "blocks": [
    {"k": "flow", "n": 2, "blocks": [
        brief("Ports", "A second Jeddah–Sokhna shuttle; Alexandria gains Antalya", "Saudi Arabia's ports authority added COSCO's RES1 service between Jeddah and Sokhna with ships of up to 2,200 TEU. CMA CGM's EGAL loop from Alexandria now calls Antalya in Türkiye. ZIM restarted its Black Sea feeder without its Alexandria call. Messina's Jolly Line, which calls Alexandria and Jeddah, adds Sohar in Oman. The Cabinet approved moving ahead with the Alexandria cruise terminal concession.", ["zw_res1", "cn_egal", "cn_zim_lbx", "cn_jolly", "zw_cabinet"],
              "Sokhna now has two Jeddah shuttles, both through the port the Houthis named. Exporters to Romania and Bulgaria lose one direct option from Alexandria."),
        brief("Red Sea", "Jeddah is busy, and in the line of fire", "DP World's South Container Terminal at Jeddah handled a record 242,100 TEU in October. On 29 November the Houthis named Jeddah among Saudi ports they threatened to strike; we found no carrier suspending calls there.", ["eam_jeddah", "gc_houthi29"]),
        brief("Gulf", "Trucks across Saudi Arabia instead of Hormuz", "MSC's landbridge lands European cargo at Saudi Red Sea gateways and trucks it to Dammam for Gulf feeders. EnterpriseAM, citing Asharq Business, says weekly volumes are “just over 5k” and MSC wants 10k; the unit is not given. Seven OPEC+ producers said shipping and insurance now cost more than a third of an oil cargo's value.", ["eam_msc_ksa", "eam_mariners"],
              "For Sokhna-origin cargo to the Gulf, ask for a Saudi landbridge quote next to the sea route."),
        brief("Logistics", "Money flows into trucks and warehouses", "Freight platform Trella raised $22m in a pre-Series C round in which Maersk took part; it says its Egypt loads are up more than 40% this year and that Saudi cross-border lanes “matter more as maritime disruption pushes trade onto the road”. Everest Properties plans a warehouse development, “Terminal 1”, in East Cairo within a three-year plan of more than EGP 15bn.", ["eam_trella", "zw_egp"],
              "More road capacity and modern warehousing around Cairo help importers who split shipments or hold buffer stock."),
        brief("Food to the EU", "New pesticide limits from 29 January", "Pesticide residues caused 81% of the 91 EU rapid alerts on Egyptian shipments in January–August. EU inspectors check 30% of peppers and groundnuts and 20% of oranges, sugar apples and vine leaves. Limits for benomyl, carbendazim and thiophanate-methyl fall to the detection limit on 29 January; mineral-oil limits start in January.", ["eam_eufood"],
              "Cargo that sails in January but arrives after 29 January is judged by the new limits. Keep residue test certificates with the documents."),
        brief("Energy", "Fertiliser gas price runs to 31 December", "Alexandria Fertilizers disclosed that its higher gas price runs from 16 November to 31 December, not to early January as reported last week. Three LNG cargoes bound for Egypt turned away as Europe outbid Cairo. Iraq is weighing supplying 10m barrels of crude via routes that avoid Hormuz.", ["zw_alexfert", "eam_lng", "eam_iraq"],
              "Plan December urea and ammonia liftings with a policy check before New Year."),
        brief("Industry", "Sokhna grows an export plant; Upper Egypt gets free zones", "China's Xin Feng Ming broke ground on the first $280m phase of an $800m polyester complex at Sokhna; about half its output is for export. The investment minister outlined three public free zones in Beni Suef, Sohag and Aswan, plus a 133-feddan logistics zone in Beni Suef.", ["eam_xfm", "zw_fz"],
              "Expect project cargo through Sokhna in 2027 and more trucking demand from Upper Egypt to the Red Sea ports."),
        brief("Partners", "Iraq, Jordan and Africa", "Egypt and Iraq signed agreements, from pharmaceuticals to double taxation, and Iraq's prime minister said visas will be lifted. Egypt–Jordan trade was about $821m to August, of which $648.8m was Egyptian exports. The foreign minister put Egyptian investment in Africa at about $14bn.", ["zw_iraq", "eam_iraq", "zw_jordan", "zw_africa"]),
    ]},
]}

# ------------------------------------------------------------------ toolkit
p_tool = {"section": "The toolkit", "title": "The toolkit", "label": "Practical · the mid-December step-up", "blocks": [
    {"k": "box", "kicker": "Rockit explains", "title": "Beat the mid-December step-up: what changes, and when", "style": "margin-bottom:4mm", "blocks": [
        P("December's Asia–Egypt costs change in steps, and the step that applies depends on a date that is not always the one you think. These lines cover the charges announced so far. Each carrier's own notice is what counts."),
        {"k": "html", "html": '''<table class="t" style="color:#e7e3d3;margin-top:1mm"><tr><th style="color:#a9b1c2;border-color:#d6d2c2">Date</th><th style="color:#a9b1c2;border-color:#d6d2c2">What changes</th><th style="color:#a9b1c2;border-color:#d6d2c2">Which date counts</th></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>1 Dec</b></td><td style="border-color:#2c3b5c">December tariffs start: MSC East Med $6,500, Hapag-Lloyd Egypt $6,600 per 40ft</td><td style="border-color:#2c3b5c">The carrier's notice (usually the sailing or gate-in date)</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>10 Dec</b></td><td style="border-color:#2c3b5c">Damietta and Abu Qir on the EU ETS transshipment list (reported)</td><td style="border-color:#2c3b5c">The voyage to Europe; ask for the ETS line</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>14 Dec</b></td><td style="border-color:#2c3b5c">Maersk Med peak surcharge $1,500 → $2,000 per 40ft</td><td style="border-color:#2c3b5c">First-leg departure date at booking confirmation</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>15 Dec</b></td><td style="border-color:#2c3b5c">MSC East Med tariff $6,500 → $7,500 per 40ft, to 31 Dec at the latest</td><td style="border-color:#2c3b5c">MSC's notice; piracy, Suez and carbon charges come on top</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>1 Jan</b></td><td style="border-color:#2c3b5c">Hapag-Lloyd's new Marine Fuel Surcharge on 2027 contracts</td><td style="border-color:#2c3b5c">Q1 rate published 1 Dec</td></tr></table>'''},
        P("Sources: Container News (MSC, Maersk, Hapag-Lloyd), EnterpriseAM (EU ETS), Ship & Bunker (Hapag-Lloyd fuel surcharge).", ["cn_msc_fak", "cn_hapag_fak", "cn_maersk_pss", "cn_msc_dec2", "eam_ets", "sb_hapag_mfs"], cls="small"),
    ]},
    {"k": "grid", "cols": "1fr 1fr 1fr", "gap": "6mm", "columns": [[
        {"k": "kicker", "text": "If you import"},
        {"k": "ticks", "items": [
            "Benchmark Asia quotes against $4,800–5,200 per 40ft spot (Drewry, Xeneta, Freightos), dated 23–26 November.",
            "Book Asia cargo to sail before 14 December where you can.",
            "Ask for piracy-risk, Suez and carbon surcharges in writing: on MSC they sit outside the tariff.",
            "Price FX risk: $1 = EGP 54.42 on 30 November.",
        ]},
    ], [
        {"k": "kicker", "text": "If you export"},
        {"k": "ticks", "items": [
            "Fresh produce to the EU: keep residue test certificates; new limits from 29 January.",
            "Perishables to the UK: EgyptAir Cargo now flies a freighter to Cardiff; confirm the schedule.",
            "Apparel to the US and EU: buyers moved $254m of orders out of Bangladesh. Pitch your lead times.",
            "Africa: GOEIC can now issue the Arso Quality Mark at home.",
        ]},
    ], [
        {"k": "kicker", "text": "If you forward"},
        {"k": "ticks", "items": [
            "Get each airline's DAWB liability terms in writing.",
            "Screen Dubai trading houses against the 23 November US sanctions before paying Gulf invoices.",
            "Quote a Saudi landbridge next to the sea route for Gulf cargo.",
            "Keep a 9–10 January reopener in Asia- and US-lane quotes.",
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
             {"cells": ["30 Nov–4 Dec", "IMO MEPC 85, London", "Global carbon price for shipping"], "src": ["imo_cal"]},
             {"cells": ["1 Dec", "December FAKs; Hapag-Lloyd Q1 2027 fuel surcharge published", "Asia–Egypt rates; 2027 contracts"], "src": ["drewry", "sb_hapag_mfs"]},
             {"cells": ["~4 Dec", "First Gemini NE1 sailing via Suez", "Suez capacity"], "src": ["cn_gemini"]},
             {"cells": ["7 Dec", "MSC peak surcharge on European short-sea trades", "Med feeder costs"], "src": ["cn_msc_ss"]},
             {"cells": ["10 Dec", "Damietta, Abu Qir on EU ETS transshipment list (reported)", "Carbon cost on Europe legs"], "src": ["eam_ets"]},
             {"cells": ["14 Dec", "Maersk Med PSS $2,000 per 40ft", "Asia–Egypt cost"], "src": ["cn_maersk_pss"]},
             {"cells": ["15 Dec", "MSC East Med FAK $7,500; IMF programme expires", "Rates; about $2.3bn for Egypt"], "src": ["cn_msc_dec2", "eam_cal"]},
             {"cells": ["14–18 Dec", "IMO Maritime Safety Committee (MSC 112)", "Shipping safety rules"], "src": ["imo_cal"]},
             {"cells": ["17 Dec", "CBE Monetary Policy Committee", "Rates and the pound"], "src": ["eam_cal"]},
             {"cells": ["17 Dec", "WTO dispute body meets (Brazil v US)", "Trade-dispute signal"], "src": ["wto_ds646"]},
             {"cells": ["20 Dec", "ESL IRC2 India–Jeddah–Aqaba starts", "India–Red Sea options"], "src": ["cn_esl"]},
             {"cells": ["28 Dec", "FAA Boeing 757 inspection order applies", "Express feeder capacity"], "src": ["acn_757"]},
             {"cells": ["30 Dec", "Comments due on US Brazil sugar and aircraft tariffs", "Sugar prices"], "src": ["ustr_brazil"]},
             {"cells": ["31 Dec", "Fertiliser gas price period and rebate phase one end", "Urea exports; rebates"], "src": ["zw_alexfert", "eam_rebate"]},
             {"cells": ["1 Jan 2027", "Min. wage EGP 8,500; CBAM in Norway & Iceland; UK LNG insurance ban", "Local costs; EU carbon"], "src": ["eam_wage", "ec_cbam_no", "sp_lng"]},
             {"cells": ["5 Jan 2027", "Comments due on new US tariffs (14 economies)", "US sourcing shifts"], "src": ["ustr_301"]},
             {"cells": ["9–10 Jan 2027", "US port-fee pause and China's tariff truce end", "Transpacific surcharge risk"], "src": ["fr_portfee", "gc_truce"]},
             {"cells": ["25 Jan 2027", "USTR hearings on the new tariffs begin", "Final rates may follow"], "src": ["ustr_301"]},
             {"cells": ["29 Jan 2027", "EU pesticide limits cut to detection level", "Fresh produce exports"], "src": ["eam_eufood"]},
         ]},
    ], [
        {"k": "kicker", "text": "Glossary"},
        {"k": "html", "html": "".join(f'<div style="padding:1.5mm 0;border-bottom:.5pt solid #e3d8bd;font-size:7.9pt;line-height:1.4"><b style="font:600 7.6pt IBM Plex Mono,monospace;color:#8a6514;letter-spacing:.06em">{k}</b> · {v}</div>' for k, v in [
            ("FAK", "Freight All Kinds: a carrier's published base rate for general cargo, regardless of commodity."),
            ("PSS", "Peak Season Surcharge: an add-on charged in busy periods."),
            ("PCD", "Price Calculation Date: the date that decides which tariff applies (for Maersk, the first-leg departure at booking)."),
            ("TEU / FEU", "Twenty- and forty-foot equivalent units: one 40ft box is two TEU."),
            ("WCI / FBX", "Drewry World Container Index and Freightos Baltic Index: weekly spot-rate benchmarks."),
            ("EU ETS", "The EU Emissions Trading System, which charges shipping lines for carbon on voyages to and from the EU."),
            ("Transshipment list", "EU list of non-EU hubs near Europe where a call does not end the voyage for ETS purposes."),
            ("Gemini", "The Maersk–Hapag-Lloyd network partnership."),
            ("JMIC / UKMTO", "Naval reporting centres for Gulf and Red Sea shipping."),
            ("Section 301", "US trade law used to impose tariffs on countries found to burden US commerce."),
            ("DAWB", "Direct Air Waybill: an air waybill issued in the shipper's name rather than the forwarder's."),
            ("RASFF / MRL", "EU food rapid-alert system / maximum residue limit for pesticides."),
            ("Nafeza", "Egypt's single window for trade: customs, ACI filings and permits online."),
            ("AQM", "The African Arso Quality Mark, now issued in Egypt by GOEIC."),
        ])},
    ]]},
]}

p_sources = {"section": "Sources", "title": "Sources", "label": "Every figure, footnoted", "sources_page": True, "split": 56, "blocks": [
    P("We read every page below between 23 and 30 November 2026 (a few earlier pages are cited for rules still in force). Where a source reports a claim by a party to a conflict, the text says so. Analysis, marked *Why it matters* or *Rockit's read*, is ours."),
]}

edition = {
    "meta": {"voyage": "003", "date_long": "30 November 2026", "pages_label": "Full edition · 16 pages", "pages": 16,
             "read_window": "23 and 30 November 2026", "title": "The Rockit Manifest · Voyage 003 · Full edition"},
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
        "next": ["IMO MEPC 85: what was decided on shipping's carbon price", "Hapag-Lloyd's 2027 fuel surcharge, published 1 December", "Did the mid-December Asia–Egypt increases stick?", "The IMF Board vote before 15 December"],
        "cta_kicker": "Every Monday · rockit-transport.com/insights/categories/newsletter",
        "cta": "Send us a lane at **inquiry@rockit.com.eg** and get an all-in quote that names every line.",
    },
}
out = Path(__file__).with_name("edition.json")
out.write_text(json.dumps(edition, ensure_ascii=False, indent=1))
print("wrote", out, "·", len(SOURCES), "sources defined")
