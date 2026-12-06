#!/usr/bin/env python3
"""Full edition, Voyage 004 (7 Dec 2026). Writes edition.json next to this file.

Every figure was read on a fetched source page between 30 November and 7 December 2026 (see research/ and AUDIT_EDITION.md).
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
    "eam_ets1": (EAM, "Brussels adds Damietta and Abu Qir to EU carbon-scheme transshipment list", "1 Dec 2026", "https://enterpriseam.com/egypt/2026/12/01/brussels-adds-damietta-and-abu-qir-to-eu-carbon-scheme-transshipment-list/"),
    "eam_imf1": (EAM, "IMF Executive Board to consider eighth and final EFF review, third RSF review on 11 December", "1 Dec 2026", "https://enterpriseam.com/egypt/2026/12/01/imf-executive-board-to-consider-eighth-and-final-eff-review-third-rsf-review-on-11-december/"),
    "eam_imf2": (EAM, "IMF board meets 11 December on our final program reviews, with up to USD 2.3 bn on the table", "2 Dec 2026", "https://enterpriseam.com/egypt/2026/12/02/imf-board-meets-11-december-on-our-final-program-reviews-with-up-to-usd-2-3-bn-on-the-table/"),
    "zw_imf": (ZW + " / Arab Finance", "IMF board to discuss final review of Egypt's program on December 11", "3 Dec 2026", "https://www.zawya.com/en/economy/imf-board-to-discuss-final-review-of-egypts-program-on-december-11-2696656"),
    "zw_pres": (ZW + " / Egyptian Presidency", "President El-Sisi meets the PM and ministers of finance, petroleum and planning", "6 Dec 2026", "https://www.zawya.com/en/press-release/africa-press-releases/egypt-president-el-sisi-meets-the-prime-minister-and-the-ministers-of-finance-petroleum-and-planning-2825638"),
    "zw_pmi": (ZW + " / Arab Finance", "Non-oil private sector downturn widens in November: PMI", "3 Dec 2026", "https://www.zawya.com/en/economy/egypts-non-oil-private-sector-downturn-widens-in-november-as-costs-hit-8-year-high-pmi-2732598"),
    "eam_cal": (EAM, "Calendar: MPC 17 Dec; IMF EFF expiry 15 Dec; trade fairs; 2027 dates", "6 Dec 2026", "https://enterpriseam.com/egypt/2026/12/06/733615/"),
    "eam_fx": (EAM, "Emerging economies pass half of global output in 2034 (pound at about EGP 54.46/USD)", "1 Dec 2026", "https://enterpriseam.com/egypt/2026/12/01/emerging-economies-pass-half-of-global-output-in-2034-if-their-currencies-cooperate/"),
    "zw_fis": (ZW + " / Arab Finance", "Egypt records $4.5bln primary surplus in Q1 FY 2026/27", "3 Dec 2026", "https://www.zawya.com/en/economy/egypt-records-4.5bln-primary-surplus-in-q1-fy-202627-2696650"),
    "eam_scrap": (EAM, "Fighting for EU scrap (steelmakers back the government's push)", "1 Dec 2026", "https://enterpriseam.com/egypt/2026/12/01/misr-life-ins-s-retail-book-closed-53-8x-oversubscribed-second-only-to-gourmet-among-the-egxs-five-ipos-this-year/"),
    "cn_wax": (CN, "Arkas to end slot charter on Hapag-Lloyd's WAX service", "5 Dec 2026", "https://container-news.com/arkas-to-end-slot-charter-on-hapag-lloyds-wax-service/"),
    "cn_lbx": (CN, "DP World to take slots on ZIM's Levant Black Sea Express", "5 Dec 2026", "https://container-news.com/dp-world-to-take-slots-on-zims-levant-black-sea-express/"),
    "zw_gas": (ZW + " / Reuters", "Egypt still attractive to gas investors despite output slump", "30 Nov 2026", "https://www.zawya.com/en/projects/energy/egypt-still-attractive-to-gas-investors-despite-output-slump-ex-oil-minister-says-2624736"),
    "eam_arcius": (EAM + " Infrastructure", "Megaproject tracker (Arcius, Harmattan)", "3 Dec 2026", "https://enterpriseam.com/infrastructure/2026/12/03/tracking-the-gulfs-megaproject-pipeline-whats-in-talks-open-for-bids-signed-and-launched-6/"),
    "zw_iq": (ZW + " / Arab Finance", "Egypt, Iraq mull activating free trade agreement, expanding investments", "3 Dec 2026", "https://www.zawya.com/en/economy/egypt-iraq-mull-activating-free-trade-agreement-expanding-investments-2696661"),
    "zw_gcc": (ZW + " / Daily News Egypt", "Factories to get Gulf export certificates through local testing", "3 Dec 2026", "https://www.zawya.com/en/projects/egyptian-factories-to-obtain-gulf-export-certification-through-local-testing-2725921"),
    "zw_uk": (ZW + " / Arab Finance", "Egypt, UK probe deeper trade, investment ties", "1 Dec 2026", "https://www.zawya.com/en/business/egypt-uk-probe-deeper-trade-investment-ties-2647659"),
    "zw_rmg": (ZW + " / Daily News Egypt", "Egypt's garment exports projected to surpass $4bln in 2026", "2 Dec 2026", "https://www.zawya.com/en/projects/north-africa/egypts-garment-exports-projected-to-surpass-4bln-in-2026-2676731"),
    "sca_waste": ("Suez Canal Authority / SCZONE", "SCZONE and Antipollution Egypt sign ship-waste facility contract", "5 Dec 2026", "https://www.suezcanal.gov.eg/English/MediaCenter/News/Pages/SCA_5-12-2026.aspx"),
    "eam_jushi": (EAM, "Breaking a glass ceiling: Jushi weighs a Sokhna production base", "2 Dec 2026", "https://enterpriseam.com/egypt/2026/12/02/egypt-and-iraq-put-the-three-way-power-link-first-in-a-new-electricity-partnership/"),
    "zw_prometeon": (ZW + " / Daily News Egypt", "Prometeon to spend $550mln on new Alexandria tyre plant", "2 Dec 2026", "https://www.zawya.com/en/projects/prometeon-to-spend-550mln-on-new-alexandria-tyre-plant-2676722"),
    "eam_agl": (EAM, "AGL clears its last hurdle for Egytrans Nosco", "6 Dec 2026", "https://enterpriseam.com/egypt/2026/12/06/agl-clears-its-last-hurdle-for-egytrans-nosco/"),
    "zw_tanker": (ZW + " / Daily News Egypt", "Egypt weighs fuel tanker fleet expansion", "1 Dec 2026", "https://www.zawya.com/en/business/egypt-weighs-fuel-tanker-fleet-expansion-as-part-of-road-safety-measures-2652857"),
    "zw_wheat": (ZW + " / Daily News Egypt", "Cabinet lifts local wheat price to EGP 2,850 an ardeb", "3 Dec 2026", "https://www.zawya.com/en/business/egypts-cabinet-lifts-local-wheat-price-to-egp-2850-an-ardeb-for-next-harvest-2725914"),
}
SOURCES = {**S1, **S2, **S3}

cover = {
    "kicker": "Cover story · Asia → Egypt rates",
    "headline": "The Med jumps 16%.",
    "deck": "Asia–Mediterranean rates leapt again as December's increases stuck, Suez earned twice what it did a year ago, and from Thursday ships that relay at Damietta and Abu Qir pay EU carbon on the whole voyage. Sixteen pages on what that means for cargo that touches Egypt.",
    "standfirst": "Drewry's Shanghai–Genoa rate rose 16% to $5,577 per 40ft on 3 December, and Xeneta's Far East–Med average passed $6,000. Carriers have the next round filed for 14–15 December. The Suez Canal took $780m in November, up 105%, and Hapag-Lloyd says its return will be complete in the first quarter.",
    "src": ["drewry", "xeneta", "ls_fak", "sca_nov", "zw_hl"],
    "contents": [
        {"p": "02", "sec": "The briefing", "what": "60 seconds · market dashboard"},
        {"p": "03", "sec": "Ocean freight", "what": "the Med climbs · 15 December"},
        {"p": "04", "sec": "Suez, Red Sea & Hormuz", "what": "$780m · Fujairah attacks"},
        {"p": "05", "sec": "Carriers & costs", "what": "carbon deal delayed · fuel"},
        {"p": "06", "sec": "Air cargo", "what": "peak highs · Cairo–Liège"},
        {"p": "07", "sec": "The logistics business", "what": "US tariffs · fleets · deals"},
        {"p": "08", "sec": "Geopolitics & trade policy", "what": "US tariffs on the record"},
        {"p": "09", "sec": "War, sanctions & trade rules", "what": "shadow fleet · Gulf · Yemen"},
        {"p": "10", "sec": "Egypt desk", "what": "EU carbon from 10 Dec · IMF"},
        {"p": "11", "sec": "Egypt & the region", "what": "Jeddah links · energy · partners"},
        {"p": "12", "sec": "The toolkit", "what": "the EU carbon line, explained"},
        {"p": "13", "sec": "Calendar & glossary", "what": "dates to diarise"},
        {"p": "14", "sec": "Sources", "what": "every figure, footnoted (pp. 14–15)"},
        {"p": "16", "sec": "About Rockit", "what": "services · offices · tools"},
    ],
    "status_asof": "as reported 30 Nov–6 Dec 2026",
    "status": [
        {"name": "Suez Canal", "state": "open", "label": "Recovering", "note": "1,550 transits in November (+33.6%); Gemini fully back.", "src": ["sca_nov", "ls_gemini"]},
        {"name": "Bab el-Mandeb", "state": "restricted", "label": "Piracy season", "note": "No ship attack verified this week; piracy risk runs to March.", "src": ["gc_pirates"]},
        {"name": "Saudi Red Sea ports", "state": "partial", "label": "Claimed target", "note": "Houthis say they hit Jeddah on 29 Nov; Riyadh has not confirmed.", "src": ["zw_jed"]},
        {"name": "Strait of Hormuz", "state": "restricted", "label": "Restricted", "note": "339 transits a week (~65% below pre-war); Fujairah hit 4–5 Dec.", "src": ["gc_imo151", "gc_fujairah"]},
        {"name": "East Med & Black Sea", "state": "restricted", "label": "Attacks", "note": "Russian ro-ro presumed sunk off El Alamein; Dardanelles shut 1–2 Dec.", "src": ["gc_baltic", "gc_dardanelles"]},
    ],
    "numbers": [
        {"value": "$5,577", "label": "Shanghai → Genoa, 40ft (+16%)", "src": ["drewry"]},
        {"value": "$6,048", "label": "Far East → Med average, 3 Dec", "src": ["xeneta"]},
        {"value": "$780m", "label": "Suez revenue, November (+105%)", "src": ["sca_nov"]},
        {"value": "$3.50/kg", "label": "Global air spot, +32% y/y", "src": ["xen_air"]},
        {"value": "10 Dec", "label": "EU carbon on Damietta relays", "src": ["eam_ets1"]},
    ],
}

# ------------------------------------------------------------------ page 2: briefing
p_brief = {"section": "The briefing", "title": "The briefing", "label": "If you read one page, read this", "blocks": [
    {"k": "grid", "cols": "1.22fr 1fr", "gap": "8mm", "columns": [[
        {"k": "kicker", "text": "From the desk"},
        P("Welcome to Voyage 004 of *The Rockit Manifest*. Last week we promised four follow-ups. The mid-December Asia–Egypt increases: the market is moving towards them, with Shanghai–Genoa up 16%. IMO's carbon talks: no deal, and no global carbon price before 2030. The IMF: its Board meets on 11 December. Hapag-Lloyd's 2027 fuel surcharge: we could not find it on any page we could read, so it stays on our list.", cls="drop"),
        P("Every figure is footnoted to the page we read it on. Where a claim comes from one side of a conflict, we say so. *Why it matters* and *Rockit's read* are our analysis, kept apart from the reporting. — **The Rockit desk, Cairo**"),
        {"k": "kicker", "text": "The week in 60 seconds"},
        {"k": "ticks", "items": [
            "**Ocean:** Drewry Shanghai–Genoa +16% to $5,577 per 40ft; Xeneta Far East–Med $6,048; the global index rose 7%, its first rise in six weeks.",
            "**December:** the 1 December increases “largely stuck”; the next round, including MSC's $7,500 East Med tariff, is filed for 14–15 December.",
            "**Suez:** 1,550 transits and $780m in November, up 105%; Hapag-Lloyd completes its return in the first quarter.",
            "**Red Sea:** the Houthis say they attacked Jeddah port on 29 November; Saudi Arabia has not confirmed it.",
            "**Hormuz:** 151 incidents confirmed by the IMO; tankers hit off Fujairah on 4–5 December.",
            "**Carbon:** IMO did not adopt its Net-Zero Framework; from 10 December the EU treats Damietta and Abu Qir as transshipment hubs, EnterpriseAM reports.",
            "**Air:** global spot $3.50 per kg in November, up 32% on the year, while demand growth slowed to 3%.",
            "**Money:** IMF Board on 11 December; CBE meets 17 December; the pound at about 54.46 per dollar.",
        ], "srcs": [["drewry", "xeneta"], ["ls_fak", "cn_msc_dec2"], ["sca_nov", "zw_hl"], ["zw_jed"],
                    ["gc_imo151", "gc_fujairah"], ["imo_cal", "eam_ets1"], ["xen_air"], ["eam_imf1", "eam_cal", "eam_fx"]]},
    ], [
        {"k": "box", "kicker": "Rockit's read", "title": "Three moves for this week", "blocks": [
            {"k": "ticks", "items": [
                "**Importing from Asia?** Get cargo sailing before 14 December if you can. After that Maersk's Med surcharge rises to $2,000 per 40ft, and MSC's East Med tariff to $7,500 from 15 December.",
                "**Exporting to the EU via a Damietta or Abu Qir relay?** For sailings from 10 December, ask for the EU carbon (ETS) line on its own, and compare it with a direct call.",
                "**Selling to the US on delivered terms?** From 5 January the importer of record needs CTPAT validation or a validated broker. Check yours now.",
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
        {"value": "$4,308", "label": "Drewry WCI composite, per 40ft", "delta": "▲ 7% w/w", "dir": "up", "asof": "3 Dec", "src": ["drewry"]},
        {"value": "$6,048", "label": "Far East → Med spot (Xeneta), per 40ft", "delta": "▲ 17.2% w/w", "dir": "up", "asof": "3 Dec", "src": ["xeneta"]},
        {"value": "$5,577", "label": "Drewry Shanghai → Genoa, per 40ft", "delta": "▲ 16% w/w", "dir": "up", "asof": "3 Dec", "src": ["drewry"]},
        {"value": "$818", "label": "VLSFO per tonne, Global 20 Ports average", "delta": "▼ $6.50 w/w", "dir": "down", "asof": "4 Dec", "src": ["sb_prices"]},
        {"value": "$3.50/kg", "label": "Global air spot rate (Xeneta)", "delta": "▲ 8% m/m · +32% y/y", "dir": "up", "asof": "November", "src": ["xen_air"]},
        {"value": "339 / wk", "label": "Hormuz transits (UKMTO)", "delta": "~65% below pre-war", "dir": "flat", "asof": "week to 25 Nov", "src": ["gc_imo151"]},
        {"value": "1,550", "label": "Suez transits, November", "delta": "▲ 33.6% y/y", "dir": "flat", "asof": "SCA", "src": ["sca_nov"]},
        {"value": "~54.46", "label": "EGP per USD", "delta": "no bank rate readable", "dir": "flat", "asof": "EnterpriseAM, 1 Dec", "src": ["eam_fx"]},
    ]},
]}

# ------------------------------------------------------------------ Egypt desk
p_egypt = {"section": "Egypt desk", "title": "Egypt desk", "label": "EU carbon from 10 Dec · IMF · activity", "blocks": [
    {"k": "grid", "cols": "1.15fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Ports & carbon", "head": "From Thursday, a Damietta relay carries EU carbon for the whole voyage",
         "deck": "EnterpriseAM has now set out how the EU's listing of Damietta and Abu Qir works, and who pays.",
         "text": [
             "From 10 December the EU treats Damietta and Abu Qir as “neighbouring container transshipment ports” under its Emissions Trading System, alongside East Port Said and Morocco's Tanger Med. A stop at a listed hub “no longer counts as a port call”, EnterpriseAM explains, “so the voyage is counted from the last unlisted port, often in Asia”. For a ship sailing from Asia to Europe, that means paying for half the emissions of the whole trip, not just the short final leg.",
             "The ports qualify because they are within 300 nautical miles of an EU port and transshipment is more than 65% of their container throughput; East Port Said alone handled 79% of Egypt's transshipment in 2024. A former Customs Authority official, Badawy Ibrahim, says shipping prices will rise “by the same financial amount paid by maritime shipping lines, or slightly less”, and expects more ports, possibly Alexandria and El Dekheila, to be listed; that is his view, not an EU plan. We could not read the EU regulation itself.",
         ], "src": ["eam_ets1", "eam_mp_ets"],
         "why": "Europe-bound boxes relayed at Damietta or Abu Qir can now carry a much larger ETS charge. Egyptian cargo loaded at Damietta for a direct EU call is a different case: ask each carrier how it applies the charge from 10 December. Page 12 lists the questions to ask."},
    ], [
        {"k": "chart", "type": "vbar", "width_mm": 68, "height_mm": 30, "min": 40, "max": 52, "dp": 1, "kind": "gold",
         "sub": "S&P Global Egypt PMI · 50 = no change", "title": "Activity shrinks faster",
         "rows": [["October", 47.2], ["November", 46.4]],
         "note": "A five-month low. Input-cost inflation hit its highest since July 2018; firms named freight and energy costs among the drivers.", "src": ["zw_pmi"]},
        {"k": "kicker", "text": "Money & policy"},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "11 Dec", "label": "IMF Board on the final reviews: about $2.3bn", "asof": "EnterpriseAM, Arab Finance", "src": ["eam_imf1", "eam_imf2", "zw_imf"]},
            {"value": "17 Dec", "label": "CBE rate meeting; rates rose 100 bp in late October", "asof": "EnterpriseAM; S&P Global", "src": ["eam_cal", "zw_pmi"]},
            {"value": "~54.46", "label": "EGP per USD (no bank or CBE rate could be read)", "asof": "EnterpriseAM, 1 Dec", "src": ["eam_fx"]},
            {"value": "EGP 242bn", "label": "primary surplus, July–September", "asof": "Finance Ministry via Arab Finance", "src": ["zw_fis"]},
        ]},
        {"k": "kicker", "text": "Trade fairs and missions"},
        {"k": "ticks", "items": [
            "**7–10 Dec:** Food Africa, Fresh Africa and Interpack MEA, EIEC, Cairo.",
            "**17–20 Dec:** Handling Expo, MacTech and Airtech, EIEC.",
            "**From 23 Jan:** Baghdad International Fair, with Egypt taking part.",
        ], "srcs": [["eam_cal"], ["eam_cal"], ["zw_iq"]]},
    ]]},
    {"k": "rule"},
    {"k": "grid", "cols": "1.1fr 1fr", "gap": "9mm", "columns": [[
        {"k": "box", "kicker": "The IMF and the pound", "title": "Four days before the programme ends", "blocks": [
            P("The IMF's Executive Board meets on Friday 11 December on the eighth and final review of Egypt's loan programme and the third climate-facility review, EnterpriseAM and Arab Finance report. Approval would release about $1.5bn plus up to $800m. The programme expires on 15 December. The Fund wants the exchange rate kept flexible, with the CBE stepping in only against “excessive volatility”, and timely fuel-price changes to reach cost recovery.", ["eam_imf1", "eam_imf2", "zw_imf"]),
            P("The President has asked for the final details of the 2027–2030 Economic Transformation Programme to be announced at Cairo University on 12 December.", ["zw_pres"]),
        ]},
    ], [
        {"k": "kicker", "text": "Customs & trade rules watch"},
        {"k": "ticks", "items": [
            "**Gulf certificates at home:** a three-year deal lets factories test for Saudi SASO, G-Mark and energy-efficiency certificates in Egypt, without sending samples abroad.",
            "**Forwarding deal:** the Competition Authority cleared MSC-owned AGL's purchase of Egytrans Nosco without conditions; the tender-offer deadline is 21 December.",
            "**Fuel tankers:** the President floated doubling the tanker fleet to about 7,000 so tankers can run in set hours, at a cost of EGP 25–30bn.",
            "**No new customs, ACI or Nafeza decree** dated 30 November–6 December was found on any page we could read.",
        ], "srcs": [["zw_gcc"], ["eam_agl"], ["zw_tanker"], None]},
    ]]},
]}

# ------------------------------------------------------------------ Egypt & region
p_region = {"section": "Egypt desk", "title": "Egypt & the region", "label": "Jeddah links · energy · partners", "blocks": [
    {"k": "flow", "n": 2, "blocks": [
        brief("Red Sea", "More Jeddah links for Sokhna and Safaga", "Folk Maritime has added slot charterers: Yang Ming will sell a weekly Sokhna–Jeddah service as Red Sea Express, and Arkas a Safaga–Jeddah sailing every ten days. COSCO's RES1 shuttle runs one ship of about 1,800 TEU every nine days, smaller than the “up to 2,200 TEU” reported last week. CU Lines now runs its China–Jeddah–Sokhna loop alone, and Wan Hai joins Emirates Shipping Line's India–Jeddah–Aqaba service from mid-December.", ["cn_folk", "cn_sokhna", "cn_rex", "cn_irc2"],
              "More brands, but much of it is the same Folk ship: check whether two quotes are for the same vessel. Every one of these routes calls at Jeddah, the port the Houthis claim to have attacked."),
        brief("Mediterranean", "EMED2 keeps Port Said and Alexandria", "CMA CGM's EMED2 has dropped Antalya and Iskenderun and now runs Beirut–Port Said–Alexandria–Limassol–Tripoli–Lattakia with two ships of about 1,000 TEU. Arkas leaves Hapag-Lloyd's Damietta–West Africa WAX loop; Hapag-Lloyd keeps the full rotation. ZIM's Israel–Black Sea loop, now with DP World slots, still has no Egyptian call.", ["cn_emed2", "cn_wax", "cn_lbx"],
              "Levant feeders from Port Said and Alexandria stay. Cargo for Türkiye from Alexandria should look to CMA CGM's EGAL loop."),
        brief("EU rules", "Steel's two EU problems", "The CBAM extension to 417 steel- and aluminium-heavy products from 2028 (page 8) reaches Egypt's metal fabricators. Separately, five steelmakers, including Ezz and Suez Steel, back the government's push against a proposed EU cut-off of scrap exports to Egypt: the EU stops waste exports to non-OECD countries from 21 May 2027 unless they qualify for its list, due by end-2026.", ["eam_cbam", "eam_scrap", "eam_mp_ets"],
              "Fabricators exporting to the EU need verified emissions data before 2028. Scrap flows from EU ports to Alexandria and Damietta are at risk from May 2027."),
        brief("Energy", "Gas planned a year ahead", "The Petroleum Minister briefed the President on securing gas and crude “throughout 2027”, combining existing contracts with new multi-year supply deals. Egypt produced 3.09bn cubic metres of gas in September, 12.5% less than a year earlier (JODI via Reuters). BP and XRG's joint venture Arcius plans $1bn next year to bring the Harmattan field on stream before mid-2028.", ["zw_pres", "zw_gas", "eam_arcius"],
              "Gas-heavy exporters, such as fertiliser, steel and ceramics, stay exposed to rationing through 2027. Expect irregular export programmes."),
        brief("Partners", "Trucks to Iraq, garments to Kenya", "Egypt and Iraq discussed easier entry for Egyptian trucks into Iraq and “activating” their free trade agreement; no rule has been published. Egypt and the UK discussed rules of origin and customs cooperation. Garment exports are expected to pass $4bn this year, and a 30-company mission goes to Kenya with containers shipped to Nairobi.", ["zw_iq", "zw_uk", "zw_rmg"],
              "A road route to Iraq via Jordan would avoid Hormuz altogether. East Africa needs consolidation and inland-delivery quotes."),
        brief("Industry", "New plants near the ports", "Prometeon plans about $550m for a new tyre plant in Alexandria adding 1.5m truck and construction tyres a year; its existing plant exports nearly 70% of its output. China's Jushi is weighing a $1.4bn fibreglass base at Sokhna, with nothing decided. SCZONE signed a contract for a ship-waste reception facility at East Port Said.", ["zw_prometeon", "eam_jushi", "sca_waste"],
              "Expect project machinery through Alexandria first, then tyre export boxes from 2027–28."),
        brief("Grain", "Fewer wheat cargoes this season", "The Cabinet raised local wheat procurement prices to up to EGP 2,850 per ardeb. Daily News Egypt, citing USDA and S&P Global, says imports are forecast to fall about 23% to 12m tonnes this season; 2.37m tonnes arrived in the first four months against 5.26m a year earlier.", ["zw_wheat"],
              "Bulk wheat import volumes are running at under half of last year's pace. Plan discharge capacity and grain-truck fleets accordingly."),
    ]},
]}

# ------------------------------------------------------------------ toolkit
p_tool = {"section": "The toolkit", "title": "The toolkit", "label": "Practical · the EU carbon line", "blocks": [
    {"k": "box", "kicker": "Rockit explains", "title": "The EU carbon line on an Egypt relay: what changes, and when", "style": "margin-bottom:4mm", "blocks": [
        P("The EU's Emissions Trading System charges shipping lines for half the emissions of a voyage between a non-EU port and the EU. Until now a relay at Damietta or Abu Qir counted as the start of the voyage. From 10 December it does not, so the charge reaches back to the last port before Egypt that is not on the list, often in Asia, as EnterpriseAM reports. These are the dates in this issue that change what you pay; each carrier's own notice is what counts."),
        {"k": "html", "html": '''<table class="t" style="color:#e7e3d3;margin-top:1mm"><tr><th style="color:#a9b1c2;border-color:#d6d2c2">Date</th><th style="color:#a9b1c2;border-color:#d6d2c2">What changes</th><th style="color:#a9b1c2;border-color:#d6d2c2">What to ask</th></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>10 Dec</b></td><td style="border-color:#2c3b5c">Damietta and Abu Qir join the EU ETS transshipment list (reported)</td><td style="border-color:#2c3b5c">The ETS line per box, for a relay and for a direct call</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>14 Dec</b></td><td style="border-color:#2c3b5c">Maersk Med peak surcharge $2,000 per 40ft; CMA CGM North Europe PSS $800 per TEU</td><td style="border-color:#2c3b5c">Which date counts: Maersk uses the first-leg departure</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>15 Dec</b></td><td style="border-color:#2c3b5c">MSC East Med tariff $7,500 per 40ft; other carriers' next round</td><td style="border-color:#2c3b5c">Piracy, Suez and carbon charges on top, in writing</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>1 Jan</b></td><td style="border-color:#2c3b5c">First-quarter bunker surcharges (ONE published)</td><td style="border-color:#2c3b5c">The fuel index and period behind the charge</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>5 Jan</b></td><td style="border-color:#2c3b5c">US rule: foreign importers of record need CTPAT or a validated broker</td><td style="border-color:#2c3b5c">Your US broker's CTPAT status, before you ship DDP</td></tr></table>'''},
        P("Sources: EnterpriseAM (EU ETS), Container News (Maersk, CMA CGM, MSC, ONE), The Loadstar (next round), Air Cargo News (US rule).", ["eam_ets1", "cn_maersk_pss", "cn_cma_pss", "cn_msc_dec2", "ls_fak", "cn_one_obs", "acn_usimport"], cls="small"),
    ]},
    {"k": "grid", "cols": "1fr 1fr 1fr", "gap": "6mm", "columns": [[
        {"k": "kicker", "text": "If you import"},
        {"k": "ticks", "items": [
            "Benchmark Asia–Egypt quotes against $5,600–6,000 per 40ft spot (Drewry, Freightos, Xeneta), dated 1–3 December.",
            "Book Asia cargo to sail before 14 December where you can.",
            "Keep quotes short-dated: Freightos says the rise is likely driven more by blank sailings and congestion than by demand, which can reverse.",
            "Price FX risk around 11, 15 and 17 December: IMF, programme expiry, CBE.",
        ]},
    ], [
        {"k": "kicker", "text": "If you export"},
        {"k": "ticks", "items": [
            "To the EU via a relay: ask for the ETS line on bookings sailing after 10 December.",
            "Steel and aluminium goods to the EU: start collecting verified emissions data now for 2028.",
            "Appliances to the Gulf: SASO and G-Mark tests can now be done in Egypt.",
            "To the US on DDP terms: confirm CTPAT before 5 January.",
        ]},
    ], [
        {"k": "kicker", "text": "If you forward"},
        {"k": "ticks", "items": [
            "Check whether two Jeddah feeder quotes are the same Folk ship.",
            "Screen charters for the Iranian route and Iran's “non-compliant” list.",
            "Keep a 9–10 January reopener in Asia- and US-lane quotes.",
            "Fix air contracts short or index-linked: rates are at the year's highs.",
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
             {"cells": ["7–10 Dec", "Food Africa, Fresh Africa, Interpack MEA, Cairo", "Food export buyers in town"], "src": ["eam_cal"]},
             {"cells": ["10 Dec", "Damietta, Abu Qir on EU ETS transshipment list", "Carbon cost on Europe legs"], "src": ["eam_ets1"]},
             {"cells": ["11 Dec", "IMF Board: final reviews, about $2.3bn", "FX liquidity"], "src": ["eam_imf2", "zw_imf"]},
             {"cells": ["12 Dec", "2027–2030 Economic Transformation Programme announced", "Policy direction after the IMF"], "src": ["zw_pres"]},
             {"cells": ["14 Dec", "Maersk Med PSS $2,000; CMA CGM N. Europe PSS", "Asia–Egypt cost"], "src": ["cn_maersk_pss", "cn_cma_pss"]},
             {"cells": ["15 Dec", "MSC East Med FAK $7,500; IMF programme expires", "Rates; the pound"], "src": ["cn_msc_dec2", "eam_cal"]},
             {"cells": ["Mid-Dec", "ESL–Wan Hai India–Jeddah–Aqaba service starts", "India–Red Sea options"], "src": ["cn_irc2"]},
             {"cells": ["16 Dec", "Freightos annual meeting", "Rate-index provider governance"], "src": ["ls_fos"]},
             {"cells": ["17 Dec", "CBE Monetary Policy Committee", "Rates and the pound"], "src": ["eam_cal"]},
             {"cells": ["17–20 Dec", "Handling Expo, MacTech, Airtech, Cairo", "Warehouse and handling kit"], "src": ["eam_cal"]},
             {"cells": ["21 Dec", "AGL tender-offer deadline for Egytrans Nosco", "MSC enters Egyptian forwarding"], "src": ["eam_agl"]},
             {"cells": ["1 Jan 2027", "Q1 bunker surcharges; CBAM in Norway & Iceland; min. wage EGP 8,500", "Fuel and local costs"], "src": ["cn_one_obs", "ec_cbam_no", "eam_cal"]},
             {"cells": ["5 Jan 2027", "US tariff hearing requests due; CBP importer rule; Premier FE3 via Suez", "US trade; Suez capacity"], "src": ["fr_301_cn", "acn_usimport", "ls_premier"]},
             {"cells": ["9–10 Jan 2027", "US port-fee pause and China's truce end", "Transpacific surcharge risk"], "src": ["fr_portfee", "gc_truce"]},
             {"cells": ["January 2027", "IMO draft legal text on shipping carbon", "Next step to 2030 rules"], "src": ["gc_mepc85"]},
             {"cells": ["23 Jan 2027", "Baghdad International Fair opens", "Egypt–Iraq trade"], "src": ["zw_iq"]},
             {"cells": ["25 Jan 2027", "USTR hearings on the new tariffs begin", "Final rates may follow"], "src": ["fr_301_cn"]},
             {"cells": ["29 Jan 2027", "EU pesticide limits cut to detection level", "Fresh produce exports"], "src": ["eam_cal"]},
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
            ("Transshipment list", "EU list of non-EU hubs near Europe where a call does not count as the start of the voyage for ETS purposes."),
            ("CBAM", "The EU's Carbon Border Adjustment Mechanism: a carbon charge on imports of steel, aluminium and other goods."),
            ("MEPC", "The IMO's Marine Environment Protection Committee, where shipping's global carbon rules are negotiated."),
            ("Gemini / Premier", "Alliances: Maersk with Hapag-Lloyd; HMM, ONE and Yang Ming."),
            ("UKMTO / JMIC", "Naval reporting centres for Gulf and Red Sea shipping."),
            ("Section 301", "US trade law used to impose tariffs on countries found to burden US commerce."),
            ("CTPAT / IOR", "US customs' supply-chain security programme / the importer of record, legally responsible for an entry."),
            ("PMI", "Purchasing Managers' Index: a monthly survey of business activity; below 50 means activity is shrinking."),
        ])},
    ]]},
]}

p_sources = {"section": "Sources", "title": "Sources", "label": "Every figure, footnoted", "sources_page": True, "split": 55, "blocks": [
    P("We read every page below between 30 November and 7 December 2026; earlier pages cited for rules still in force are marked. Claims by parties to a conflict are attributed. *Why it matters* and *Rockit's read* are our analysis."),
]}

edition = {
    "meta": {"voyage": "004", "date_long": "7 December 2026", "pages_label": "Full edition · 16 pages", "pages": 16,
             "read_window": "30 November and 7 December 2026", "title": "The Rockit Manifest · Voyage 004 · Full edition"},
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
        "next": ["The IMF Board's 11 December decision, and what it means for the pound", "Did the 14–15 December Asia–Egypt increases stick?", "The first ETS charges on Damietta and Abu Qir relays", "Hapag-Lloyd's 2027 fuel surcharge, if it is published"],
        "cta_kicker": "Every Monday · rockit-transport.com/insights/categories/newsletter",
        "cta": "Send us a lane at **inquiry@rockit.com.eg** and get an all-in quote that names every line.",
    },
}
out = Path(__file__).with_name("edition.json")
out.write_text(json.dumps(edition, ensure_ascii=False, indent=1))
print("wrote", out, "·", len(SOURCES), "sources defined")
