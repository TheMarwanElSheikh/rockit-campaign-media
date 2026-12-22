#!/usr/bin/env python3
"""Full edition, Voyage 006 (dated 21 Dec 2026, released 22 Dec). Writes edition.json next to this file.

Every figure was read on a fetched source page between 14 and 22 December 2026 (see research/ and AUDIT_EDITION.md).
Ocean, Suez/Red Sea/Hormuz, carriers, air and logistics pages live in part_ocean_air.py; geopolitics in edition_geo.py;
the cover, briefing, Egypt desk, toolkit and calendar are here.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from part_ocean_air import SOURCES as S1, P, brief, p_ocean, p_straits, p_costs, p_air, p_logi  # noqa: E402
import edition_geo  # noqa: E402
from edition_geo import SOURCES as S2, make_p_geo, p_war  # noqa: E402

EAM = "EnterpriseAM"
ZW = "Zawya"

S3 = {
    "eam_mpc": (EAM, "CBE holds rates at 20%, saying October's preemptive hike keeps policy tight as the fuel increase feeds through", "20 Dec 2026", "https://enterpriseam.com/egypt/2026/12/20/cbe-holds-rates-at-20-saying-octobers-preemptive-hike-keeps-policy-tight-as-the-fuel-increase-feeds-through/"),
    "eam_0222": (EAM, "Egytrans Nosco to ask shareholders to vote on delisting (edition incl. GOEIC decree, CBAM and the calendar)", "22 Dec 2026", "https://enterpriseam.com/egypt/2026/12/22/egytrans-nosco-to-ask-shareholders-to-vote-on-delisting-once-africa-global-logistics-offer-succeeds/"),
    "zw_goeic": (ZW + " / Arab Finance", "Egypt amends registration rules for foreign companies exporting to local market", "21 Dec 2026", "https://www.zawya.com/en/economy/egypt-amends-registration-rules-for-foreign-companies-exporting-to-local-market-3085811"),
    "zw_g20": (ZW + " / Daily News Egypt", "Egypt's trade with G20 countries rises 24.2% to $98.9bln in 10M 2026", "15 Dec 2026", "https://www.zawya.com/en/economy/egypts-trade-with-g20-countries-rises-24.2-to-98.9bln-in-10m-2026-2942310"),
    "zw_agri": (ZW + " / Arab Finance", "Egypt's agricultural exports rise to $11.5bln in 2026", "16 Dec 2026", "https://www.zawya.com/en/economy/egypts-agricultural-exports-rise-to-11.5bln-in-2026-2942028"),
    "eam_saf": (EAM, "Egypt is expanding Safaga Port to give Upper Egypt's exporters a closer way out to sea", "16 Dec 2026", "https://enterpriseam.com/egypt/2026/12/16/egypt-is-expanding-safaga-port-to-give-upper-egypts-exporters-a-closer-way-out-to-sea/"),
    "zw_scz": (ZW + " / Arab Finance", "Egypt: SCZONE secures $18.43bln in investment contracts since July 2022", "16 Dec 2026", "https://www.zawya.com/en/business/transport-logistics/egypt-sczone-secures-18.43bln-in-investment-contracts-since-july-2022-2976715"),
    "eam_cln": (EAM, "Another battery plant comes to Sokhna, a USD 50 mn lithium-ion unit from India's CLN Energy", "15 Dec 2026", "https://enterpriseam.com/egypt/2026/12/15/another-battery-plant-comes-to-sokhna-a-usd-50-mn-lithium-ion-unit-from-indias-cln-energy/"),
    "eam_axle": (EAM, "Overloaded trucks to face new fees and fines to protect roads, but not yet", "14 Dec 2026", "https://enterpriseam.com/egypt/2026/12/14/overloaded-trucks-to-face-new-fees-and-fines-to-protect-roads-but-not-yet/"),
    "eam_agl": (EAM, "AGL files its Egytrans Nosco tender offer at EGP 12.25 a share, the top of its June range", "21 Dec 2026", "https://enterpriseam.com/egypt/2026/12/21/agl-files-its-egytrans-nosco-tender-offer-at-egp-12-25-a-share-the-top-of-its-june-range/"),
    "eam_afdb": (EAM, "AfDB approves USD 500 mn concessional loan for first phase of Egypt's budget support program", "20 Dec 2026", "https://enterpriseam.com/egypt/2026/12/20/afdb-approves-usd-500-mn-concessional-loan-for-first-phase-of-egypts-budget-support-program/"),
    "zw_eta": (ZW, "Taxpayers have until 31 December to apply for tax dispute settlements: Egypt's ETA", "14 Dec 2026", "https://www.zawya.com/en/economy/taxpayers-have-until-31-december-to-apply-for-tax-dispute-settlements-egypts-eta-2941080"),
    "zw_jazan": (ZW + " / Reuters", "Saudi Arabia says one killed, two wounded in attack on Jazan port", "21 Dec 2026", "https://www.zawya.com/en/world/saudi-arabia-says-one-killed-two-wounded-in-attack-on-jazan-port-3085827"),
    "zw_rsx": (ZW, "Jeddah Islamic Port adds 7,000-TEU shipping service linking Saudi Arabia with China and Egypt", "17 Dec 2026", "https://www.zawya.com/en/business/industry/jeddah-islamic-port-adds-7000-teu-shipping-service-linking-saudi-arabia-with-china-and-egypt-2996729"),
    "zw_libya": (ZW + " / Reuters", "Libya faces import-financing squeeze after US suspends central bank transfers", "18 Dec 2026", "https://www.zawya.com/en/economy/banking-and-insurance/libya-faces-import-financing-squeeze-after-us-suspends-central-bank-transfers-3061709"),
    "zw_imsbc": (ZW + " / OBT (press release)", "Mineral exporters have less than three weeks to get cargo paperwork ready for new IMSBC rules", "14 Dec 2026", "https://www.zawya.com/en/press-release/research-studies/mineral-exporters-have-less-than-three-weeks-to-get-cargo-paperwork-ready-for-new-imsbc-rules-2941775"),
}
SOURCES = {**S1, **S2, **S3}

edition_geo.TIMELINE_EVENTS[:] = [
    (3, "24 Dec", "Post-IMF economic plan", 2),
    (11, "1 Jan", "January tariffs · Iran's Israel-call rule · CBAM steel values", -2),
    (15, "5 Jan", "US importer rule", 1),
    (19.5, "9–10 Jan", "US port-fee pause & China truce end", -1),
    (24, "14 Jan", "January Med tariffs expire", 2),
    (35, "25 Jan", "USTR tariff hearings", -2),
    (38, "28 Jan", "CBE rate decision", 1),
    (42, "1 Feb", "CBAM certificate sales", -1),
    (48, "6–8 Feb", "Lunar New Year · Ramadan (exp.)", 2, "end"),
]
p_geo = make_p_geo(["eam_0222", "cn_msc_jan", "cn_cma_jan", "mi_pgsa", "eam_22", "fw_cbp", "fr_portfee", "gc_truce", "fr_301_cn", "eam_mpc", "ls_triple"])

cover = {
    "kicker": "Cover story · Asia → Egypt rates",
    "headline": "January opens at $8,100.",
    "deck": "Asia–Mediterranean spot rates jumped 15% and carriers published January tariffs above them. Suez revenue doubled, a tanker was sunk off Djibouti, the Gulf had its worst week of the war, and the Central Bank held rates. Sixteen pages on what that means for cargo that touches Egypt.",
    "standfirst": "MSC's Far East–East Med tariff goes to $8,100 per 40ft on 1 January and CMA CGM's to $8,700, after Drewry's Shanghai–Genoa rate rose 15% to $6,670. The Suez Canal earned $373m in the first half of December, twice last year's figure. In Cairo, the Central Bank kept its deposit rate at 20%.",
    "src": ["cn_msc_jan", "cn_cma_jan", "drewry", "cn_sca", "eam_mpc"],
    "contents": [
        {"p": "02", "sec": "The briefing", "what": "60 seconds · market dashboard"},
        {"p": "03", "sec": "Ocean freight", "what": "Genoa +15% · January tariffs"},
        {"p": "04", "sec": "Suez, Red Sea & Hormuz", "what": "revenue doubles · Djibouti"},
        {"p": "05", "sec": "Carriers & costs", "what": "2027 oversupply · reliability"},
        {"p": "06", "sec": "Air cargo", "what": "the peak ends · Urumqi–Cairo"},
        {"p": "07", "sec": "The logistics business", "what": "Forto · EU–India · deals"},
        {"p": "08", "sec": "Geopolitics & trade policy", "what": "no deal in the Gulf"},
        {"p": "09", "sec": "War, sanctions & trade rules", "what": "insurance · Black Sea"},
        {"p": "10", "sec": "Egypt desk", "what": "rates held · importer register"},
        {"p": "11", "sec": "Egypt & the region", "what": "Sokhna · inland rates · Libya"},
        {"p": "12", "sec": "The toolkit", "what": "your landed cost, line by line"},
        {"p": "13", "sec": "Calendar & glossary", "what": "dates to diarise"},
        {"p": "14", "sec": "Sources", "what": "every figure, footnoted (pp. 14–15)"},
        {"p": "16", "sec": "About Rockit", "what": "services · offices · tools"},
    ],
    "status_asof": "as reported 14–22 Dec 2026",
    "status": [
        {"name": "Suez Canal", "state": "open", "label": "Recovering", "note": "726 transits on 1–15 Dec; revenue doubled on last year.", "src": ["cn_sca"]},
        {"name": "Bab el-Mandeb", "state": "restricted", "label": "Attack", "note": "Tanker sunk off Djibouti, 16 Dec; attacker unconfirmed.", "src": ["gc_lilac"]},
        {"name": "Saudi Red Sea ports", "state": "partial", "label": "Under fire", "note": "Jazan pier hit 20 Dec; Houthis tell ships to leave.", "src": ["zw_jazan", "gc_rasisa"]},
        {"name": "Strait of Hormuz", "state": "restricted", "label": "Severe", "note": "15 ships struck 12–18 Dec, a wartime high.", "src": ["gc_high"]},
        {"name": "East Med & Israel calls", "state": "partial", "label": "1 Jan rule", "note": "Iran's ban on ships that call at Israel stands as announced.", "src": ["mi_pgsa"]},
    ],
    "numbers": [
        {"value": "$6,670", "label": "Shanghai → Genoa, 40ft (+15%)", "src": ["drewry"]},
        {"value": "$8,100", "label": "MSC Far East → East Med, from 1 Jan", "src": ["cn_msc_jan"]},
        {"value": "$373m", "label": "Suez revenue, 1–15 Dec (+100.5%)", "src": ["cn_sca"]},
        {"value": "175", "label": "Gulf shipping incidents (IMO)", "src": ["imo_me"]},
        {"value": "20%", "label": "CBE deposit rate, held 17 Dec", "src": ["eam_mpc"]},
    ],
}

# ------------------------------------------------------------------ page 2: briefing
p_brief = {"section": "The briefing", "title": "The briefing", "label": "If you read one page, read this", "blocks": [
    {"k": "grid", "cols": "1.22fr 1fr", "gap": "8mm", "columns": [[
        {"k": "kicker", "text": "From the desk"},
        P("Welcome to Voyage 006 of *The Rockit Manifest*, dated Monday 21 December and sent a day late; it covers pages we read up to 22 December. Last week we promised four follow-ups. The Central Bank: it held rates on 17 December. Asia–Med past $7,000: yes, at $7,406 on the Freightos index. Carriers and Iran's rule on ships that call at Israel: no carrier statement on any page we could read. Egypt's 2026 export figures: not yet published.", cls="drop"),
        P("Every figure is footnoted to the page we read it on. Where a claim comes from one side of a conflict, we say so. *Why it matters* and *Rockit's read* are our analysis, kept apart from the reporting. — **The Rockit desk, Cairo**"),
        {"k": "kicker", "text": "The week in 60 seconds"},
        {"k": "ticks", "items": [
            "**Ocean:** Drewry Shanghai–Genoa +15% to $6,670 per 40ft; the Freightos Asia–Med index at $7,406. Xeneta published no update.",
            "**January:** MSC's Far East–East Med tariff goes to $8,100 per 40ft on 1 January, CMA CGM's to $8,700; both expire by 14 January.",
            "**Suez:** 726 transits and $373m of revenue on 1–15 December, double last year; half of container crossings now use the canal.",
            "**Red Sea:** a tanker was sunk off Djibouti on 16 December, attacker unconfirmed; the Houthis told ships to leave Saudi Red Sea ports.",
            "**Hormuz:** 15 ships struck on 12–18 December, the most of the war; war-risk cover is about 7% of a ship's value.",
            "**Air:** the peak is over, with volumes down 2% in a week; jet fuel fell 9.5%; EgyptAir Cargo launched Urumqi–Cairo.",
            "**Egypt:** the Central Bank held its deposit rate at 20%; the pound averaged EGP 54.20 per dollar; the next meeting is 28 January.",
            "**Customs:** importers of licensed brands can now join the GOEIC register, with approval deemed after five business days.",
        ], "srcs": [["drewry", "baltic"], ["cn_msc_jan", "cn_cma_jan"], ["cn_sca", "ww_suez"], ["gc_lilac", "gc_rasisa"],
                    ["gc_high", "gc_insure"], ["acn_peak", "iata_fuel", "st_urc"], ["eam_mpc"], ["zw_goeic", "eam_0222"]]},
    ], [
        {"k": "box", "kicker": "Rockit's read", "title": "Three moves for this week", "blocks": [
            {"k": "ticks", "items": [
                "**Importing from Asia?** For Ramadan stock, book by mid-January. Get the validity dates of any January quote in writing: the published tariffs expire on 14 January.",
                "**Moving cargo inside Egypt?** Maersk will raise inland rates retroactively from 9 December. Ask every carrier and haulier for the new rate card, and keep accruals open.",
                "**Exporting steel to the EU, or anything to Libya?** Agree who files actual carbon data before 1 January. For Libyan buyers, ask for cash in advance or a letter of credit confirmed outside Libya.",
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
        {"value": "$4,609", "label": "Drewry WCI composite, per 40ft", "delta": "▲ 6% w/w", "dir": "up", "asof": "17 Dec", "src": ["drewry"]},
        {"value": "$6,670", "label": "Drewry Shanghai → Genoa, per 40ft", "delta": "▲ 15% w/w", "dir": "up", "asof": "17 Dec", "src": ["drewry"]},
        {"value": "$7,406", "label": "Freightos FBX13 Asia → Med, per 40ft", "delta": "▲ $332 w/w", "dir": "up", "asof": "Baltic Exchange, week 51", "src": ["baltic"]},
        {"value": "$785.50", "label": "VLSFO per tonne, Global 20 Ports average", "delta": "▼ $3.50 since 11 Dec", "dir": "down", "asof": "21 Dec", "src": ["sb_prices"]},
        {"value": "$4.22/kg", "label": "Worldwide air spot rate (WorldACD)", "delta": "▲ 1% w/w · +37% y/y", "dir": "up", "asof": "week to 6 Dec", "src": ["st_wk49"]},
        {"value": "20%", "label": "CBE overnight deposit rate, held on 17 December", "dir": "flat", "asof": "CBE via EnterpriseAM", "src": ["eam_mpc"]},
        {"value": "726", "label": "Suez transits, 1–15 Dec, all ship types", "delta": "▲ 36.7% y/y", "dir": "flat", "asof": "SCA via Container News", "src": ["cn_sca"]},
        {"value": "54.20", "label": "EGP per USD, CBE average market rate (sell)", "dir": "flat", "asof": "17 Dec, via EnterpriseAM", "src": ["eam_mpc"]},
    ]},
]}

# ------------------------------------------------------------------ Egypt desk
p_egypt = {"section": "Egypt desk", "title": "Egypt desk", "label": "Rates held at 20% · importer register · truck loads", "blocks": [
    {"k": "grid", "cols": "1.15fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Money at home", "head": "The Central Bank holds at 20%",
         "deck": "Most local analysts expected another rise after November's inflation and the fuel increase. The pound is steadier than in October, and the next decision is on 28 January.",
         "text": [
             "The Central Bank's Monetary Policy Committee left its overnight deposit rate at 20% and its lending rate at 21% on 17 December. Four of the six local analysts polled by EnterpriseAM had expected a one-point rise. The bank said October's rise keeps policy tight enough while the fuel increase feeds through. It expects December inflation to rise and to start falling in the first quarter of 2027.",
             "The Central Bank's average market rate was EGP 54.20 per dollar on 17 December, against 56.09 on 29 October, EnterpriseAM reports from the bank's data. The IMF programme expired on 15 December. The African Development Bank approved a $500m concessional loan, and the government's 2027–2030 economic programme is due on 24 December.",
         ], "src": ["eam_mpc", "eam_afdb", "eam_0222"],
         "why": "Pound financing costs stay where they are until at least 28 January. December's inflation figure, the first to include the fuel rise, comes out in January: keep pound quotes short until then."},
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 68, "max": 24, "prefix": "$", "suffix": "bn", "dp": 1,
         "sub": "CAPMAS · imports from G20 countries, Jan–Oct 2026", "title": "Where Egypt's imports come from",
         "rows": [["China", 19.1, "gold"], ["United States", 15.4, "spot"], ["Saudi Arabia", 9.6, "spot"], ["Russia", 6.7, "spot"], ["Germany", 4.4, "spot"]],
         "note": "Imports from the G20 rose 26.1% to $78.3bn; exports to it rose 17.7% to $20.6bn.", "src": ["zw_g20"]},
        {"k": "kicker", "text": "Money & policy"},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "20%", "label": "overnight deposit rate; lending rate 21%", "asof": "CBE, 17 Dec", "src": ["eam_mpc"]},
            {"value": "28 Jan", "label": "next rate meeting (27 Jan if the 28th is a holiday)", "asof": "CBE schedule", "src": ["eam_mpc"]},
            {"value": "54.20", "label": "EGP per USD, CBE average market rate (sell)", "asof": "17 Dec, via EnterpriseAM", "src": ["eam_mpc"]},
            {"value": "$500m", "label": "African Development Bank budget-support loan", "asof": "EnterpriseAM, 20 Dec", "src": ["eam_afdb"]},
        ]},
        {"k": "kicker", "text": "Dates at home"},
        {"k": "ticks", "items": [
            "**24 Dec:** the 2027–2030 economic programme is unveiled.",
            "**31 Dec:** last day to apply to settle a pending tax dispute.",
            "**1 Jan:** private-sector minimum wage rises to EGP 8,500.",
            "**7 Jan:** Coptic Christmas, a Thursday.",
        ], "srcs": [["eam_0222"], ["zw_eta"], ["eam_0222"], ["eam_0222"]]},
    ]]},
    {"k": "rule"},
    {"k": "grid", "cols": "1.1fr 1fr", "gap": "9mm", "columns": [[
        {"k": "box", "kicker": "Imports", "title": "Licensed brands can join the importer register", "blocks": [
            P("Ministerial Decree 559 of 2026 opens GOEIC's register of foreign suppliers to companies licensed to use someone else's trademark, alongside factories and brand owners. Goods for trade are released only if they come from a registered source. Registration now takes effect on filing unless GOEIC issues a reasoned rejection within five business days, and suppliers can file through Egyptian embassies and consulates.", ["zw_goeic", "eam_0222"]),
        ]},
    ], [
        {"k": "kicker", "text": "Customs & trade rules watch"},
        {"k": "ticks", "items": [
            "**Truck loads (draft):** 13.5 tonnes an axle, 5% over free, then EGP 35 per extra tonne up to 30% over, and fines beyond. Officials say the draft is not final; no start date.",
            "**EU scrap:** Egypt may keep importing EU iron and steel scrap after the EU's waste-export ban of 21 May 2027, but not copper or aluminium scrap.",
            "**Bulk cargo:** revised IMSBC Code schedules become mandatory on 1 January; check moisture certificates for mineral cargoes.",
            "**Forwarding deal:** MSC's logistics arm AGL filed its offer for Egytrans Nosco at EGP 12.25 a share, with a 75% minimum; the board will call a delisting vote.",
        ], "srcs": [["eam_axle"], ["eam_scrap"], ["zw_imsbc"], ["eam_agl", "eam_0222"]]},
    ]]},
]}

# ------------------------------------------------------------------ Egypt & region
p_region = {"section": "Egypt desk", "title": "Egypt & the region", "label": "Sokhna · inland rates · Safaga · Libya", "blocks": [
    {"k": "flow", "n": 2, "blocks": [
        brief("Inland", "Maersk raises Egyptian inland rates, backdated", "After the fuel price rise, Maersk will revise its inland transport rates in Egypt, Container News reports. Spot shipments moved since 9 December will be charged retroactively through a surcharge, and contract rates adjusted from the same date. No percentage has been given.", ["cn_inland"],
              "Invoices for moves already made will be revised upward. Hold accruals open and ask for the new rate card in writing."),
        brief("Sokhna", "A terminal with 1.7m TEU, and more factories", "Sokhna's Red Sea Container Terminal has first-phase capacity of 1.7m TEU a year, Euronews reports, and Egyptian ports handled 11.1m TEU in 2025 (+24.3%), 6.7m of it transit. The Suez Canal zone says it has contracted $18.43bn of projects since July 2022. India's CLN Energy will start a $50m battery plant at Sokhna in March.", ["en_ports", "zw_scz", "eam_cln"],
              "New plants mean machinery imports first. Transit is about 60% of Egypt's boxes (our arithmetic), so volumes follow the Suez recovery."),
        brief("Red Sea", "Seven sellers, one ship", "KMTC is taking slots on the weekly Shanghai–Ningbo–Nansha–Jeddah–Sokhna loop of eight ships of about 7,000 TEU, which seven companies now sell (our count). Yang Ming joins a second China–Jeddah–Aqaba–Sokhna loop in January. CU Lines starts a Sokhna–Alexandria–Turkey feeder.", ["cn_kmtc", "cn_ym", "cn_cul"],
              "Splitting Asia–Sokhna bookings across carriers is not a backup if both are on the same ship. Ask for the vessel name."),
        brief("Med ports", "Port Said gains a call, Damietta loses one", "CMA CGM's Europe–India EPIC service adds a westbound call at Port Said. From late December MSC's Med–US East Coast loop no longer calls Damietta. Premier's 2027 network would bring Damietta five mainline calls from April–May (page 4).", ["cn_epic", "cn_emusa", "cn_premier"],
              "Exporters to the US east coast via Damietta should check their January routing with MSC now."),
        brief("Saudi ports", "Jazan is hit; Jeddah gets a new China–Egypt loop", "A projectile hit a pier at Jazan port on 20 December, killing one worker; Saudi officials said operations were not affected, Reuters reports. Saudi ports announced a Red Sea Express service of 7,000 TEU linking Jeddah with China and Egypt; the Egyptian port is not named.", ["zw_jazan", "zw_rsx"],
              "Jeddah is Sokhna's main relay partner. Keep war-risk clauses, and a Port Said alternative."),
        brief("Safaga", "A container terminal for Upper Egypt", "Safaga 2, run by AD Ports' Noatum under a 30-year concession, is designed for up to 450,000 TEU and 5m tonnes of dry bulk a year, EnterpriseAM reports; the Transport Ministry has set aside EGP 2.5bn for Red Sea port upgrades. No opening date was given.", ["eam_saf"],
              "A shorter route to the Gulf for Upper Egypt's exporters than trucking to Sokhna, once it opens."),
        brief("Trade", "Imports cost 20 times exports, by the box", "Egypt's trade with G20 countries rose 24.2% to $98.9bn in January–October, CAPMAS says; farm exports reached about $11.5bn in 2026. Booking platform Ocean-Rate found a 40ft offered at $9,178 from Ningbo to Damietta and $465 from Alexandria to Rotterdam on 12–13 December; these are its own online searches, not an index.", ["zw_g20", "zw_agri", "or_egypt"],
              "Cheap backhaul space is an opening for exporters to Europe while the imbalance lasts."),
        brief("Libya", "Letters of credit under strain", "The US Federal Reserve has suspended dollar transfers with Libya's central bank, Reuters reports; a Libyan official said the bank “will be unable to cover” letters of credit. The dinar fell to almost 12 per dollar on the unofficial market, from 9 in October.", ["zw_libya"],
              "Exporters by road through Salloum or by sea to Benghazi and Misrata: ask for cash in advance or a letter of credit confirmed outside Libya."),
    ]},
]}

# ------------------------------------------------------------------ toolkit
p_tool = {"section": "The toolkit", "title": "The toolkit", "label": "Practical · your landed cost, line by line", "blocks": [
    {"k": "box", "kicker": "Rockit explains", "title": "Four weeks of cost changes, and what to ask about each", "style": "margin-bottom:4mm", "blocks": [
        P("Between now and the middle of January, several lines on a typical import or export bill change: ocean tariffs, inland haulage, carbon paperwork for the EU, and rules at Hormuz and in the US. These are the dates in this issue that change what you pay. Each carrier's or authority's own notice is what counts."),
        {"k": "html", "html": '''<table class="t" style="color:#e7e3d3;margin-top:1mm"><tr><th style="color:#a9b1c2;border-color:#d6d2c2">Date</th><th style="color:#a9b1c2;border-color:#d6d2c2">What changes</th><th style="color:#a9b1c2;border-color:#d6d2c2">What to ask</th></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>From 9 Dec</b></td><td style="border-color:#2c3b5c">Maersk's Egyptian inland rates, revised retroactively</td><td style="border-color:#2c3b5c">The new inland rate card, and which moves are re-invoiced</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>1 Jan</b></td><td style="border-color:#2c3b5c">East Med tariffs: MSC $8,100, CMA CGM $8,700 per 40ft</td><td style="border-color:#2c3b5c">Validity dates in writing, and the surcharges on top</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>1 Jan</b></td><td style="border-color:#2c3b5c">New EU carbon (CBAM) default values for Egyptian steel</td><td style="border-color:#2c3b5c">Who files the mill's actual emissions, and by when</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>1 Jan</b></td><td style="border-color:#2c3b5c">Iran's Hormuz ban on ships that call at Israel (announced)</td><td style="border-color:#2c3b5c">Whether the ship on your Gulf service calls Israel</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>5 Jan</b></td><td style="border-color:#2c3b5c">US rule on foreign importers of record (court challenge pending)</td><td style="border-color:#2c3b5c">Your US broker's CTPAT status, before you ship DDP</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>14–15 Jan</b></td><td style="border-color:#2c3b5c">January tariffs expire; Hapag-Lloyd India +$1,000; ONE fuel surcharge</td><td style="border-color:#2c3b5c">The mid-January rate, before you book Lunar New Year cargo</td></tr></table>'''},
        P("Sources: Container News (Maersk, MSC, CMA CGM, Hapag-Lloyd, ONE), EnterpriseAM (CBAM), Marine Insight (Iran), FreightWaves (US rule).", ["cn_inland", "cn_msc_jan", "cn_cma_jan", "eam_22", "mi_pgsa", "fw_cbp", "cn_hl_isc", "cn_one_efs"], cls="small"),
    ]},
    {"k": "grid", "cols": "1fr 1fr 1fr", "gap": "6mm", "columns": [[
        {"k": "kicker", "text": "If you import"},
        {"k": "ticks", "items": [
            "Benchmark Asia–Egypt quotes against $6,700–7,400 per 40ft spot (Drewry, Freightos), dated 17–18 December, and $8,100–8,700 tariffs from 1 January.",
            "Book Ramadan stock from Asia by mid-January.",
            "Ask whether each booking sails via Suez or the Cape, and for the vessel name.",
            "Licensed-brand importers: check the new GOEIC register route for held shipments.",
        ]},
    ], [
        {"k": "kicker", "text": "If you export"},
        {"k": "ticks", "items": [
            "Steel to the EU: agree the emissions data route before 1 January.",
            "To Libya: cash in advance, or a letter of credit confirmed outside Libya.",
            "To the US on DDP terms: confirm a CTPAT-validated broker before 5 January.",
            "Produce by air: ask about Cairo–Liège and Cairo–Cardiff freighters before Valentine's week.",
        ]},
    ], [
        {"k": "kicker", "text": "If you forward"},
        {"k": "ticks", "items": [
            "Re-quote inland legs; state the fuel basis and who pays any overload fee.",
            "Check whether Gulf-service ships call Israel before 1 January.",
            "Re-screen tankers and counterparties per fixture: sanctions lists moved both ways this week.",
            "Ask airlines for fuel-surcharge cuts: jet fuel is 18.5% below a month ago.",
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
             {"cells": ["24 Dec", "2027–2030 economic programme unveiled", "Policy after the IMF"], "src": ["eam_0222"]},
             {"cells": ["31 Dec", "Tax-dispute settlement deadline; last Russian LNG to the EU", "Tax; gas prices"], "src": ["zw_eta", "gc_lngban"]},
             {"cells": ["1 Jan 2027", "MSC and CMA CGM Med tariffs; Maersk N. Europe PSS", "Asia–Egypt cost"], "src": ["cn_msc_jan", "cn_cma_jan", "cn_maersk_ne"]},
             {"cells": ["1 Jan 2027", "Iran's Israel-call ban; EU Russian LNG ban; CBAM steel values", "Gulf services; EU steel"], "src": ["mi_pgsa", "gc_lngban", "eam_22"]},
             {"cells": ["1 Jan 2027", "IMSBC bulk-cargo rules; minimum wage EGP 8,500", "Bulk exports; local costs"], "src": ["zw_imsbc", "eam_0222"]},
             {"cells": ["5 Jan 2027", "US importer rule; tariff hearing requests due", "US trade"], "src": ["fw_cbp", "fr_301_cn"]},
             {"cells": ["7 Jan 2027", "Coptic Christmas; CMA CGM India–Med +$500", "Working days; India cargo"], "src": ["eam_0222", "cn_cma_isc"]},
             {"cells": ["9–10 Jan 2027", "US port-fee pause and China's truce end", "Transpacific surcharge risk"], "src": ["fr_portfee", "gc_truce"]},
             {"cells": ["14 Jan 2027", "January Med tariffs expire at the latest", "Next Asia–Med rate due"], "src": ["cn_msc_jan", "cn_cma_jan"]},
             {"cells": ["15 Jan 2027", "Hapag-Lloyd India +$1,000; ONE fuel surcharge", "India and Asia cargo"], "src": ["cn_hl_isc", "cn_one_efs"]},
             {"cells": ["Mid-Jan 2027", "Effective Lunar New Year booking cut-off", "Ramadan stock"], "src": ["freightos"]},
             {"cells": ["January 2027", "Egypt's December inflation; Yang Ming joins a Sokhna loop", "The pound; Red Sea options"], "src": ["eam_mpc", "cn_ym"]},
             {"cells": ["25 Jan 2027", "USTR tariff hearings begin", "Final US rates may follow"], "src": ["fr_301_cn"]},
             {"cells": ["28 Jan 2027", "CBE Monetary Policy Committee", "Rates and the pound"], "src": ["eam_mpc"]},
             {"cells": ["1 Feb 2027", "EU CBAM certificate sales start", "Carbon cost on EU steel"], "src": ["eam_22"]},
             {"cells": ["6–8 Feb 2027", "Lunar New Year; Ramadan expected (moon sighting)", "Blank sailings; demand"], "src": ["freightos", "ls_triple"]},
             {"cells": ["After 6 Feb", "Gemini's redesigned network phases in", "Port Said, Damietta calls"], "src": ["maersk_gem"]},
             {"cells": ["Apr–May 2027", "Premier Alliance's 2027 network", "Damietta and Sokhna calls"], "src": ["cn_premier"]},
         ]},
    ], [
        {"k": "kicker", "text": "Glossary"},
        {"k": "html", "html": "".join(f'<div style="padding:1.5mm 0;border-bottom:.5pt solid #e3d8bd;font-size:7.9pt;line-height:1.4"><b style="font:600 7.6pt IBM Plex Mono,monospace;color:#8a6514;letter-spacing:.06em">{k}</b> · {v}</div>' for k, v in [
            ("FAK", "Freight All Kinds: a carrier's published base rate for general cargo, regardless of commodity."),
            ("PSS", "Peak Season Surcharge: an add-on charged in busy periods."),
            ("TEU / FEU", "Twenty- and forty-foot equivalent units: one 40ft box is two TEU."),
            ("WCI / FBX", "Drewry World Container Index and Freightos Baltic Index: weekly spot-rate benchmarks."),
            ("Blank sailing", "A scheduled sailing a carrier cancels, usually to match capacity to demand."),
            ("War-risk premium", "Extra insurance for a voyage through a listed conflict area, usually a percentage of the ship's value."),
            ("GOEIC register", "The list of foreign factories, brand owners and now licensees whose goods may be released for trade in Egypt."),
            ("ACID", "Advance Cargo Information Declaration: Egypt's pre-registration number for imports, filed through Nafeza."),
            ("MPC", "The Central Bank of Egypt's Monetary Policy Committee, which sets interest rates."),
            ("CBAM", "The EU's Carbon Border Adjustment Mechanism: a carbon charge on imported steel, cement, aluminium and other goods."),
            ("Default values", "Emissions figures the EU assumes when an importer does not declare a producer's actual emissions."),
            ("JMIC / UKMTO", "Naval information centres that rate threats to Gulf and Red Sea shipping."),
            ("PGSA", "Iran's Persian Gulf Strait Authority, which says it issues Hormuz transit permits."),
            ("CTPAT / IOR", "US customs' supply-chain security programme / the importer of record, legally responsible for an entry."),
        ])},
    ]]},
]}

p_sources = {"section": "Sources", "title": "Sources", "label": "Every figure, footnoted", "sources_page": True, "split": 52, "blocks": [
    P("We read every page below between 14 and 22 December 2026; earlier pages cited for rules and notices still in force are marked. Claims by parties to a conflict are attributed. *Why it matters* and *Rockit's read* are our analysis."),
]}

edition = {
    "meta": {"voyage": "006", "date_long": "21 December 2026", "pages_label": "Full edition · 16 pages", "pages": 16,
             "read_window": "14 and 22 December 2026", "title": "The Rockit Manifest · Voyage 006 · Full edition"},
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
        "next": ["Whether Iran enforces its 1 January rule on ships that call at Israel", "The mid-January Asia–Med tariffs, and whether spot follows them", "The court ruling on the US importer rule of 5 January", "Egypt's December inflation and 2026 export figures"],
        "cta_kicker": "Every Monday · rockit-transport.com/insights/categories/newsletter",
        "cta": "Send us a lane at **inquiry@rockit.com.eg** and get an all-in quote that names every line.",
    },
}
out = Path(__file__).with_name("edition.json")
out.write_text(json.dumps(edition, ensure_ascii=False, indent=1))
print("wrote", out, "·", len(SOURCES), "sources defined")
