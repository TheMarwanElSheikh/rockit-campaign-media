#!/usr/bin/env python3
"""Full edition, Voyage 007 (dated 28 Dec 2026). Writes edition.json next to this file.

Every figure was read on a fetched source page between 22 and 27 December 2026 (see research/ and AUDIT_EDITION.md).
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
    "eam_netp": (EAM, "Gov't's post-IMF program: 6.8% growth by 2030, a EGP 15k wage floor and debt ceilings", "27 Dec 2026", "https://enterpriseam.com/egypt/2026/12/27/govts-post-imf-program-6-8-growth-by-2030-a-egp-15k-wage-floor-and-debt-ceilings/"),
    "wam_netp": (ZW + " / WAM", "Egypt aims for 7% growth under transformation programme", "25 Dec 2026", "https://www.zawya.com/en/economy/egypt-aims-for-7-growth-under-transformation-programme-3229373"),
    "af_zones": (ZW + " / Arab Finance", "Egypt plans 14 investment zones to create 523,000 jobs", "25 Dec 2026", "https://www.zawya.com/en/business/egypt-plans-14-investment-zones-to-create-523000-jobs-3219085"),
    "af_rostom": (ZW + " / Arab Finance", "Egypt aims to raise minimum government wage to $278.42 by FY2029/30 (incl. growth drivers)", "25 Dec 2026", "https://www.zawya.com/en/economy/egypt-aims-to-raise-minimum-government-wage-to-278.42-by-fy202930-3212074"),
    "eam_fx": (EAM, "Market table, edition of 27 December (CBE and bank dollar rates)", "27 Dec 2026", "https://enterpriseam.com/egypt/2026/12/27/most-investors-think-ai-spending-will-peak-by-2028-but-big-tech-isnt-signaling-a-slowdown/"),
    "eam_year": (EAM, "Egypt sat out the war in 2026, and still paid in pounds, gas and a rate hike", "27 Dec 2026", "https://enterpriseam.com/egypt/2026/12/27/egypt-sat-out-the-war-in-2026-and-still-paid-in-pounds-gas-and-a-rate-hike/"),
    "eam_rem": (EAM, "Why the money Egyptians abroad send home is carrying the currency", "22 Dec 2026", "https://enterpriseam.com/egypt/2026/12/22/why-the-money-egyptians-abroad-send-home-is-carrying-the-currency/"),
    "r_tbill": (ZW + " / Reuters", "Egypt to auction $750mln in 1-year t-bills on December 28, central bank says", "24 Dec 2026", "https://www.zawya.com/en/capital-markets/north-africa/egypt-to-auction-750mln-in-1-year-t-bills-on-december-28-central-bank-says-3208483"),
    "eam_0223": (EAM, "Employers and workers will pay more social insurance from January as the ceiling rises to EGP 19.3k", "23 Dec 2026", "https://enterpriseam.com/egypt/2026/12/23/employers-and-workers-will-pay-more-social-insurance-from-january-as-the-ceiling-rises-to-egp-19-3k/"),
    "af_nosi": (ZW + " / Arab Finance", "Egypt raises social insurance contributions from January 2027", "23 Dec 2026", "https://www.zawya.com/en/economy/egypt-raises-social-insurance-contributions-from-january-2027-3121002"),
    "eam_cal": (EAM, "Calendar, edition of 27 December", "27 Dec 2026", "https://enterpriseam.com/egypt/2026/12/27/735847/"),
    "eam_eta": (EAM, "FRA clears four non-banking financial firms… (edition incl. the tax authority's “No half measures” instruction)", "27 Dec 2026", "https://enterpriseam.com/egypt/2026/12/27/fra-clears-four-non-banking-financial-firms-to-run-e-kyc-contracting-and-record-keeping/"),
    "eam_mpc": (EAM, "CBE holds rates at 20%… (rates and meeting calendar) · still in force", "20 Dec 2026", "https://enterpriseam.com/egypt/2026/12/20/cbe-holds-rates-at-20-saying-octobers-preemptive-hike-keeps-policy-tight-as-the-fuel-increase-feeds-through/"),
    "eam_0224": (EAM, "Titan Egypt to burn Suez Canal ship waste as fuel in its cement kilns (edition incl. Polish wheat and the Ataqa billet licence)", "24 Dec 2026", "https://enterpriseam.com/egypt/2026/12/24/titan-egypt-to-burn-suez-canal-ship-waste-as-fuel-in-its-cement-kilns/"),
    "eam_hh": (EAM + " Hardhat", "Sokhna can now take 11 mn TEU a year, but 12.9 km of its quays still awaits operators", "23 Dec 2026", "https://enterpriseam.com/egypt/hardhats/sokhna-can-now-take-11-mn-teu-a-year-but-12-9-km-of-its-quays-still-awaits-operators/"),
    "af_nile": (ZW + " / Arab Finance", "Egypt's exports to Nile Basin countries up 6.1% in 2025", "22 Dec 2026", "https://www.zawya.com/en/economy/egypts-exports-to-nile-basin-countries-up-6.1-in-2025-3094214"),
    "af_wheat": (ZW + " / Arab Finance", "Egypt's wheat imports up 20% YoY in 2026: Supply Ministry", "24 Dec 2026", "https://www.zawya.com/en/business/egypts-wheat-imports-up-20-yoy-in-2026-supply-ministry-3197756"),
    "eam_gg": (EAM + " Going Green", "The EU carbon market impasse leaves CBAM costs unclear for Egyptian exporters as Cairo seeks more time", "15 Dec 2026", "https://enterpriseam.com/egypt/goinggreens/the-eu-carbon-market-impasse-leaves-cbam-costs-unclear-for-egyptian-exporters-as-cairo-seeks-more-time/"),
    "eurofer": ("Hellenic Shipping News / EUROFER", "EU U-turn on scrap exports to third countries is a blow to European steel decarbonisation and competitiveness", "23 Dec 2026", "https://www.hellenicshippingnews.com/eu-u-turn-on-scrap-exports-to-third-countries-is-a-blow-to-european-steel-decarbonisation-and-competitiveness/"),
    "eam_robot": (EAM, "Origin Group to assemble Chinese robots here from early 2027, targeting 50% local content by 2030", "24 Dec 2026", "https://enterpriseam.com/egypt/2026/12/24/origin-group-to-assemble-chinese-robots-here-from-early-2027-targeting-50-local-content-by-2030/"),
    "eam_mine": (EAM, "Mining authority awards 12 more blocks to six investors, seven of them for kaolin", "27 Dec 2026", "https://enterpriseam.com/egypt/2026/12/27/mining-authority-awards-12-more-blocks-to-six-investors-seven-of-them-for-kaolin/"),
    "eam_lby": (EAM + " MENA+", "Libya burns through reserves as US Fed cuts off its central bank from two-thirds of them", "23 Dec 2026", "https://enterpriseam.com/menaplus/2026/12/23/libya-burns-through-reserves-as-us-fed-cuts-off-its-central-bank-from-two-thirds-of-them/"),
}
SOURCES = {**S1, **S2, **S3}

edition_geo.TIMELINE_EVENTS[:] = [
    (0, "28 Dec", "Customs bill in Parliament", 2),
    (4, "1 Jan", "January tariffs · Iran's rule · wage floor", -2),
    (7.5, "4–5 Jan", "CBAM portal · US rule", 1),
    (10, "7 Jan", "Coptic Christmas", -1),
    (17, "14 Jan", "January Med tariffs expire", 2),
    (28, "25 Jan", "USTR tariff hearings", -2),
    (31, "28 Jan", "CBE rate decision", 1),
    (35, "1 Feb", "CBAM certificate sales", -1),
    (41, "6–8 Feb", "Lunar New Year · Ramadan (exp.)", 2, "end"),
]
p_geo = make_p_geo(["eam_sca", "cn_msc_jan", "cn_cma_jan", "mi_pgsa", "eam_netp", "taxud_portal", "scd_cbp", "eam_cal", "fr_301_cn", "eam_mpc", "taxud_price", "ls_triple"])

cover = {
    "kicker": "Cover story · the Suez Canal",
    "headline": "The canal raises its price.",
    "deck": "As container lines finish their return to the Red Sea, the Suez Canal Authority lifts its surcharges from March. Asia–Med rates hit a 2026 high, the Gulf had a record week of attacks, and Cairo launched its plan for life after the IMF. Sixteen pages on what that means for cargo that touches Egypt.",
    "standfirst": "From 15 March container ships pay a 17% surcharge on their canal dues and loaded tankers 47%. Freightos' Asia–Mediterranean index rose 4% to $7,311 per 40ft, and January tariffs of $8,100 and more start on Friday. The government's 2027–2030 programme targets 6.8% growth with no new taxes.",
    "src": ["eam_sca", "fw_fbx", "cn_msc_jan", "eam_netp"],
    "contents": [
        {"p": "02", "sec": "The briefing", "what": "60 seconds · market dashboard"},
        {"p": "03", "sec": "Ocean freight", "what": "Asia–Med $7,311 · tariffs"},
        {"p": "04", "sec": "Suez, Red Sea & Hormuz", "what": "surcharges · Jazan"},
        {"p": "05", "sec": "Carriers & costs", "what": "2027 supply · reliability"},
        {"p": "06", "sec": "Air cargo", "what": "fuel falls · cargo airport"},
        {"p": "07", "sec": "The logistics business", "what": "fake carriers · contracts"},
        {"p": "08", "sec": "Geopolitics & trade policy", "what": "Iran's 1 January rule"},
        {"p": "09", "sec": "War, sanctions & trade rules", "what": "Iraq · LNG · wheat"},
        {"p": "10", "sec": "Egypt desk", "what": "post-IMF plan · customs bill"},
        {"p": "11", "sec": "Egypt & the region", "what": "Sokhna · Morocco · Libya"},
        {"p": "12", "sec": "The toolkit", "what": "seven dates, seven questions"},
        {"p": "13", "sec": "Calendar & glossary", "what": "dates to diarise"},
        {"p": "14", "sec": "Sources", "what": "every figure, footnoted (pp. 14–15)"},
        {"p": "16", "sec": "About Rockit", "what": "services · offices · tools"},
    ],
    "status_asof": "as reported 22–27 Dec 2026",
    "status": [
        {"name": "Suez Canal", "state": "open", "label": "Dearer", "note": "Surcharges rise on 15 March; container ships to 17%.", "src": ["eam_sca"]},
        {"name": "Saudi Red Sea ports", "state": "partial", "label": "Under fire", "note": "Jazan pier and a tanker at berth hit on 20 Dec.", "src": ["mi_jazan", "sab_jazan"]},
        {"name": "Strait of Hormuz", "state": "restricted", "label": "Severe", "note": "13 ships attacked 14–20 Dec, a weekly record.", "src": ["hsn_record"]},
        {"name": "Gulf of Oman gateways", "state": "partial", "label": "Exposed", "note": "Maersk ship hit by debris off Khor Fakkan, 22 Dec.", "src": ["sab_maersk"]},
        {"name": "East Med & Israel calls", "state": "partial", "label": "1 Jan rule", "note": "Iran's ban is due on Friday; no enforcement detail.", "src": ["mi_pgsa"]},
    ],
    "numbers": [
        {"value": "17%", "label": "Suez surcharge on container ships, from 15 Mar", "src": ["eam_sca"]},
        {"value": "$7,311", "label": "Asia → Med, 40ft, Freightos (+4%)", "src": ["fw_fbx"]},
        {"value": "$8,100", "label": "MSC Far East → East Med, from 1 Jan", "src": ["cn_msc_jan"]},
        {"value": "184", "label": "Gulf shipping incidents (IMO)", "src": ["imo_me"]},
        {"value": "6.8%", "label": "Egypt's growth target for FY2029/30", "src": ["eam_netp"]},
    ],
}

# ------------------------------------------------------------------ page 2: briefing
p_brief = {"section": "The briefing", "title": "The briefing", "label": "If you read one page, read this", "blocks": [
    {"k": "grid", "cols": "1.22fr 1fr", "gap": "8mm", "columns": [[
        {"k": "kicker", "text": "From the desk"},
        P("Welcome to Voyage 007 of *The Rockit Manifest*, the last of 2026. It was a holiday week: Drewry, Xeneta and WorldACD published no new readings, and we say so where it matters. Last week we promised four follow-ups. Iran's rule on ships that call at Israel: due on Friday, still with no detail. Mid-January tariffs: none on any page we could read. The US importer rule: no court ruling, but customs will warn, not reject, until 5 May. Egypt's December inflation and 2026 exports: not yet published.", cls="drop"),
        P("Every figure is footnoted to the page we read it on. Where a claim comes from one side of a conflict, we say so. *Why it matters* and *Rockit's read* are our analysis, kept apart from the reporting. — **The Rockit desk, Cairo**"),
        {"k": "kicker", "text": "The week in 60 seconds"},
        {"k": "ticks", "items": [
            "**Suez:** canal surcharges rise on 15 March: container ships to 17% of transit dues, loaded crude and product tankers to 47%.",
            "**Ocean:** Freightos' Asia–Med index rose 4% to $7,311 per 40ft, its high for the year. Drewry and Xeneta published nothing new.",
            "**January:** East Med tariffs of $8,100 (MSC) and $8,700 (CMA CGM) per 40ft start on Friday and expire by 14 January.",
            "**Red Sea:** a pier at Jazan port and a tanker at a nearby terminal were hit on 20 December; one worker was killed.",
            "**Gulf:** a record 13 ships were attacked on 14–20 December; a Maersk container ship was hit by debris off Khor Fakkan.",
            "**Air:** jet fuel fell 5.1% to $124.24 a barrel; no weekly rate data was published over Christmas.",
            "**Egypt:** the 2027–2030 programme targets 6.8% growth with no new taxes; no fuel price rise in January; the pound is near 53.98.",
            "**Customs:** the Cabinet approved licensed centres for transit goods; Parliament debates the bill today, 28 December.",
        ], "srcs": [["eam_sca"], ["fw_fbx", "drewry", "xen_news"], ["cn_msc_jan", "cn_cma_jan"], ["mi_jazan", "sab_jazan"],
                    ["hsn_record", "sab_maersk"], ["iata_fuel", "acn_data"], ["eam_netp", "eam_fx"], ["eam_sca"]]},
    ], [
        {"k": "box", "kicker": "Rockit's read", "title": "Three moves for this week", "blocks": [
            {"k": "ticks", "items": [
                "**Importing from Asia?** Spot is $800 to $1,400 below the tariffs that start on Friday, and some forwarders say demand has peaked. Ask for the 15 January level in writing before you commit past 14 January.",
                "**Paying people or hauliers in Egypt?** The minimum wage rises 21% and social insurance contributions go up on 1 January. Expect depots and truckers to reprice; fuel is held until at least the end of March.",
                "**Exporting?** Farm exporters by air: check whether the freight rebate still applies after 31 December. To the US on delivered terms: agree with your broker which importer status it declares from 5 January.",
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
        {"value": "$7,311", "label": "Freightos FBX13 Asia → Med, per 40ft", "delta": "▲ 4% w/w", "dir": "up", "asof": "23 Dec update", "src": ["fw_fbx"]},
        {"value": "$6,670", "label": "Drewry Shanghai → Genoa, per 40ft", "delta": "no new reading", "dir": "flat", "asof": "17 Dec", "src": ["drewry"]},
        {"value": "$794.00", "label": "VLSFO per tonne, Global 20 Ports average", "delta": "▲ $8.50 since 21 Dec", "dir": "up", "asof": "25 Dec", "src": ["sb_prices"]},
        {"value": "$124.24", "label": "Jet fuel per barrel, global average (IATA)", "delta": "▼ 5.1% w/w", "dir": "down", "asof": "read 27 Dec", "src": ["iata_fuel"]},
        {"value": "17%", "label": "Suez surcharge on container ships from 15 March", "delta": "▲ 5 points", "dir": "up", "asof": "SCA via EnterpriseAM", "src": ["eam_sca"]},
        {"value": "184", "label": "Confirmed shipping incidents, Hormuz and the Middle East", "delta": "▲ 9 since 21 Dec", "dir": "flat", "asof": "IMO, 26 Dec", "src": ["imo_me"]},
        {"value": "53.98", "label": "EGP per USD, CBE rate (sell)", "delta": "54.20 on 17 Dec", "dir": "flat", "asof": "EnterpriseAM, 27 Dec", "src": ["eam_fx", "eam_mpc"]},
        {"value": "20%", "label": "CBE overnight deposit rate; next meeting 28 January", "dir": "flat", "asof": "held 17 Dec", "src": ["eam_mpc"]},
    ]},
]}

# ------------------------------------------------------------------ Egypt desk
p_egypt = {"section": "Egypt desk", "title": "Egypt desk", "label": "Post-IMF plan · customs bill · wages", "blocks": [
    {"k": "grid", "cols": "1.15fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Policy at home", "head": "After the IMF: 6.8% growth, no new taxes, nineteen laws",
         "deck": "The government launched its 2027–2030 programme on 24 December. It promises no fuel price rise in January. What it says on customs and exports, we could not read.",
         "text": [
             "The National Economic Transformation Programme sets targets for June 2030, EnterpriseAM reports from the document: growth of 6.8% (from 5.1%), investment at 19.6% of GDP (from 12.7%) with the private sector providing 67% of it, and tax revenue of 15.1% of GDP (from 13%) with no new taxes. It sets debt ceilings, a 19-law agenda and progress reports every six months. The inflation target is reported two ways: 5%, plus or minus two points, in the document, and 7% in the Cabinet's statement as WAM reports it.",
             "The prime minister said “there will be no fuel price rise in January”; the pricing committee next meets at the end of March. The investment minister announced 14 new investment zones meant to create more than 523,000 jobs. We could not open the programme document or the Cabinet's statement, so we do not report its trade, customs and port chapters.",
         ], "src": ["eam_netp", "wam_netp", "af_zones"],
         "why": "Diesel stays at its 10 December price until at least the end of March, so trucking rates should not move again on fuel this quarter. The plan leans on manufacturing and private investment, which means machinery and input imports first."},
    ], [
        {"k": "chart", "type": "hbar", "width_mm": 68, "max": 2.7, "suffix": " pts", "dp": 2,
         "sub": "Planning minister · contribution to growth, percentage points", "title": "Where the growth is meant to come from",
         "rows": [["Manufacturing", 2.23, "gold"], ["Telecoms and IT", 0.76, "spot"], ["Tourism", 0.72, "spot"], ["Agriculture", 0.41, "spot"]],
         "note": "As reported by Arab Finance from the planning minister, Ahmed Rostom.", "src": ["af_rostom"]},
        {"k": "kicker", "text": "Money & policy"},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "53.98", "label": "EGP per USD, CBE rate (sell); 54.20 on 17 Dec", "asof": "EnterpriseAM, 27 Dec", "src": ["eam_fx", "eam_mpc"]},
            {"value": "$57.57bn", "label": "foreign reserves at the end of November", "asof": "CBE via EnterpriseAM", "src": ["eam_year"]},
            {"value": "$42.5bn", "label": "remittances, January–October, a record", "asof": "EnterpriseAM, 22 Dec", "src": ["eam_rem"]},
            {"value": "$750m", "label": "one-year dollar T-bills at auction on 28 Dec", "asof": "CBE via Reuters", "src": ["r_tbill"]},
        ]},
        {"k": "kicker", "text": "Dates at home"},
        {"k": "ticks", "items": [
            "**28 Dec:** Parliament debates the customs bill.",
            "**31 Dec:** last day to apply to settle a tax dispute; partial settlements are now barred.",
            "**1 Jan:** minimum wage EGP 8,500; higher social insurance.",
            "**7 Jan:** Coptic Christmas, a Thursday. We have not seen the holiday decree.",
        ], "srcs": [["eam_sca"], ["eam_eta"], ["eam_netp", "eam_0223"], ["eam_cal"]]},
    ]]},
    {"k": "rule"},
    {"k": "grid", "cols": "1.1fr 1fr", "gap": "9mm", "columns": [[
        {"k": "box", "kicker": "Customs", "title": "A third route for cargo that is only passing through", "blocks": [
            P("On 23 December the Cabinet approved draft amendments to the Customs Law that add “a separate regime for transit goods, letting licensed centers hold them inside or outside ports and re-export them as they are or after some operations”, EnterpriseAM reports. The finance minister would license the centres. Free zones and temporary admission already allow storage and processing; this would be a third route. Parliament debates the bill on Monday 28 December. It is a draft: nothing changes until it passes and licensing rules follow.", ["eam_sca"]),
        ]},
    ], [
        {"k": "kicker", "text": "Costs from 1 January"},
        {"k": "ticks", "items": [
            "**Minimum wage:** the private-sector floor rises 21% to EGP 8,500 a month, from EGP 7,000, for about 26.5m workers.",
            "**Social insurance:** the insurable wage ceiling rises to EGP 19,300 from EGP 16,700. Employers pay 12.5% (from 12%) and employees 9.5% (from 9%).",
            "**Gas for industry:** fertiliser and methanol plants have run on about a third less gas since 8 November. We found no word on gas terms for January.",
            "**Flying out:** the departure fee at Cairo airport rises to $30 from $25 on scheduled and charter flights.",
        ], "srcs": [["eam_netp"], ["eam_0223", "af_nosi"], ["eam_year"], ["eam_0223"]]},
    ]]},
]}

# ------------------------------------------------------------------ Egypt & region
p_region = {"section": "Egypt desk", "title": "Egypt & the region", "label": "Sokhna · Morocco · Sudan · Libya", "blocks": [
    {"k": "flow", "n": 2, "blocks": [
        brief("Sokhna", "Eleven million TEU on paper, 12.9 km of quay to let", "The Cabinet puts Sokhna's target capacity at 11m TEU a year on 23 km of quays, EnterpriseAM reports. Seven terminals covering 10.1 km are taken, by operators including DP World and the Hutchison–COSCO–CMA CGM consortium; 12.9 km is still being contracted or marketed. The port handled 285,000 TEU in the first quarter of 2025, before its Red Sea Container Terminal opened. A transport economist advises watching real volumes, “not settling for the announced capacity alone”.", ["eam_hh"],
              "Berth space is no longer the limit at Sokhna. What matters is which lines call, and how the rail and road links work."),
        brief("Morocco", "A 28.13% duty on Egyptian blockboard, five more years", "Morocco's trade ministry recommends extending its anti-dumping duty on Egyptian blockboard at 28.13% for five more years, EnterpriseAM reports from the public notice, which says Egyptian exporters did not cooperate with the review. It follows cases on PVC and galvanised wire this year. The renewal still needs a joint ministerial order.", ["eam_morocco"],
              "Exporters to Morocco should answer any review questionnaire: in the PVC case the one that cooperated got the lower rate."),
        brief("Sudan", "Still the biggest market to the south", "Egypt exported $1.7bn to Nile Basin countries in 2025, up 6.1%, statistics agency CAPMAS says. Sudan took $968.8m of it (+9.6%), mainly milled products and sugar, and Kenya $330.8m. Imports from the group fell 15.6% to $1.1bn.", ["af_nile"],
              "Sudan is more than half of that trade (our arithmetic), nearly all of it by road or through Red Sea ports."),
        brief("Wheat", "Five million tonnes, and a first cargo from Poland", "Egypt imported about 5m tonnes of wheat in 2026, up 20%, the Supply Ministry says. The first cargo under a state agreement with Poland, nearly 40,000 tonnes, began loading at Gdansk on 19 December; the seller plans to carry Egyptian urea on the return trips, EnterpriseAM reports.", ["af_wheat", "eam_0224"],
              "More Baltic and Atlantic bulk arrivals at Alexandria and Damietta, and a new export pairing for fertiliser."),
        brief("EU carbon", "Egypt's exporters file emissions with GOEIC first", "Exporters must now file emissions reports with GOEIC before getting export approval, and a Damietta company has become the first CBAM verifier outside the EU, EnterpriseAM reports. An official estimate puts Egypt's possible loss at about $317m a year if exporters do not comply. European steelmakers' lobby EUROFER is attacking the EU decision that keeps scrap exports to Egypt open from May 2027.", ["eam_gg", "eurofer"],
              "Mills selling to the EU need verified data now. Scrap importers should treat EU supply as open but contested."),
        brief("Industry", "Robots, billet and kaolin", "Origin Group will assemble Chinese industrial robots in Egypt from early 2027, with all parts imported at first. Misr National Steel was offered a licence to make 500,000 tonnes of billet a year at Ataqa, for EGP 725.3m. The mining authority awarded 12 more blocks: three gold, two phosphate and seven kaolin.", ["eam_robot", "eam_0224", "eam_mine"],
              "Leads for project and breakbulk cargo: robot kits from Shenzhen, a billet line near Sokhna, minerals through Safaga."),
        brief("Libya", "Reserves fall $6bn; the dollar cut-off stands", "Libya's 2026 deficit is on course to exceed 25% of GDP, and reserves fell by about $6bn in the 11 months to November, IMF staff said on 21 December. The US Federal Reserve's halt still locks the central bank out of about two-thirds of its accessible reserves, Reuters reports via EnterpriseAM. The eastern parliament is due to vote on a 2027 budget this week.", ["eam_lby"],
              "Keep Libyan buyers on cash in advance or a letter of credit confirmed outside Libya."),
        brief("Corridors", "Iraq and Turkey fund a road to rival the canal", "Iraq and Turkey signed the minutes of a preliminary financing deal on 23 December and plan to start building the $17bn, 1,200 km Development Road from Grand Faw port to the Turkish border in January or February. Terms were not published.", ["eam_road"],
              "A long-term competitor for Gulf–Europe cargo, but years from carrying freight."),
    ]},
]}

# ------------------------------------------------------------------ toolkit
p_tool = {"section": "The toolkit", "title": "The toolkit", "label": "Practical · seven dates, seven questions", "blocks": [
    {"k": "box", "kicker": "Rockit explains", "title": "What changes on your bill between now and March, and what to ask", "style": "margin-bottom:4mm", "blocks": [
        P("Most of what moved this week takes effect on a known date. These are the dates in this issue that change what you pay or what you must file. Each carrier's or authority's own notice is what counts."),
        {"k": "html", "html": '''<table class="t" style="color:#e7e3d3;margin-top:1mm"><tr><th style="color:#a9b1c2;border-color:#d6d2c2">Date</th><th style="color:#a9b1c2;border-color:#d6d2c2">What changes</th><th style="color:#a9b1c2;border-color:#d6d2c2">What to ask</th></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>1 Jan</b></td><td style="border-color:#2c3b5c">East Med tariffs: MSC $8,100, CMA CGM $8,700 per 40ft</td><td style="border-color:#2c3b5c">The 15 January level in writing, and the surcharges on top</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>1 Jan</b></td><td style="border-color:#2c3b5c">Egypt's minimum wage EGP 8,500; higher social insurance</td><td style="border-color:#2c3b5c">Hauliers' and depots' January rate cards</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>1 Jan</b></td><td style="border-color:#2c3b5c">Iran's Hormuz ban on ships that call at Israel (announced)</td><td style="border-color:#2c3b5c">Whether the ship on your Gulf or East Med service calls Israel</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>3–4 Jan</b></td><td style="border-color:#2c3b5c">The EU's transitional CBAM portal closes on 4 January</td><td style="border-color:#2c3b5c">That your EU buyer has saved its reports, and wants your emissions data</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>5 Jan</b></td><td style="border-color:#2c3b5c">US importer-of-record declaration; warnings only until 5 May</td><td style="border-color:#2c3b5c">Which status your US broker will declare</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>14–15 Jan</b></td><td style="border-color:#2c3b5c">January Med tariffs expire; Hapag-Lloyd India +$1,000</td><td style="border-color:#2c3b5c">The mid-January rate, before you book Lunar New Year cargo</td></tr>
<tr><td style="border-color:#2c3b5c;white-space:nowrap"><b>15 Mar</b></td><td style="border-color:#2c3b5c">Suez Canal surcharge on container ships rises to 17%</td><td style="border-color:#2c3b5c">Whether, and when, your carrier's Suez surcharge changes</td></tr></table>'''},
        P("Sources: Container News (MSC, CMA CGM, Hapag-Lloyd), EnterpriseAM (wages, canal), Marine Insight (Iran), European Commission (CBAM), Supply Chain Dive (US rule).", ["cn_msc_jan", "cn_cma_jan", "eam_netp", "eam_0223", "mi_pgsa", "taxud_portal", "scd_cbp", "cn_hl_isc", "eam_sca"], cls="small"),
    ]},
    {"k": "grid", "cols": "1fr 1fr 1fr", "gap": "6mm", "columns": [[
        {"k": "kicker", "text": "If you import"},
        {"k": "ticks", "items": [
            "Benchmark Asia–Egypt quotes against about $7,300 per 40ft spot (Freightos, 23 December) and $8,100–8,700 tariffs from 1 January.",
            "Book Ramadan stock from Asia by mid-January.",
            "On bookings that call Jeddah, ask what happens if the port is skipped.",
            "Capital goods: the plan promises no new taxes, but check duty and VAT on each machine line.",
        ]},
    ], [
        {"k": "kicker", "text": "If you export"},
        {"k": "ticks", "items": [
            "Steel, aluminium, fertiliser to the EU: prepare the Commission's emissions template for your buyer.",
            "Farm goods by air: confirm the freight rebate for shipments after 31 December.",
            "To Morocco: answer trade-review questionnaires.",
            "To the US on DDP terms: confirm your importer status before 5 January.",
        ]},
    ], [
        {"k": "kicker", "text": "If you forward"},
        {"k": "ticks", "items": [
            "Re-quote inland legs for the 1 January wage and insurance changes.",
            "Add a diversion clause to Gulf and Red Sea contracts: which port, who pays.",
            "Confirm pick-ups by phone on a known number this week.",
            "Ask airlines for fuel-surcharge cuts: jet fuel has fallen two weeks running.",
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
        {"k": "table", "caption": "The next eight weeks, and two dates beyond", "head": ["Date", "Event", "Why it matters"], "num_cols": [0],
         "rows": [
             {"cells": ["28 Dec", "Parliament debates the customs bill; $750m T-bill auction", "Transit hubs; dollar funding"], "src": ["eam_sca", "r_tbill"]},
             {"cells": ["31 Dec", "Tax-dispute deadline; air-freight rebate's first phase ends", "Tax; export costs"], "src": ["eam_eta", "eam_rebate"]},
             {"cells": ["1 Jan 2027", "MSC and CMA CGM Med tariffs; Maersk N. Europe PSS", "Asia–Egypt cost"], "src": ["cn_msc_jan", "cn_cma_jan", "cn_maersk_ne"]},
             {"cells": ["1 Jan 2027", "Iran's Israel-call ban; EU Russian LNG ban; CBAM steel values", "Gulf services; EU steel"], "src": ["mi_pgsa", "gc_lngrush", "eam_22"]},
             {"cells": ["1 Jan 2027", "Minimum wage EGP 8,500; social insurance rises", "Local costs"], "src": ["eam_netp", "eam_0223"]},
             {"cells": ["3–4 Jan 2027", "CBAM portal closes; fourth-quarter certificate price", "EU buyers' paperwork"], "src": ["taxud_portal", "taxud_price"]},
             {"cells": ["5 Jan 2027", "US importer declaration; tariff hearing requests due", "US trade"], "src": ["scd_cbp", "fr_301_cn"]},
             {"cells": ["7 Jan 2027", "Coptic Christmas (decree not yet seen)", "Working days"], "src": ["eam_cal"]},
             {"cells": ["9 Jan 2027", "US port-fee pause ends unless extended on paper", "Transpacific surcharge risk"], "src": ["fr_portfee", "scd_truce"]},
             {"cells": ["14 Jan 2027", "January Med tariffs expire at the latest", "Next Asia–Med rate due"], "src": ["cn_msc_jan", "cn_cma_jan"]},
             {"cells": ["15 Jan 2027", "Hapag-Lloyd India–Europe and Med +$1,000", "India cargo"], "src": ["cn_hl_isc"]},
             {"cells": ["25 Jan 2027", "USTR tariff hearings begin", "Final US rates may follow"], "src": ["fr_301_cn"]},
             {"cells": ["28 Jan 2027", "CBE Monetary Policy Committee", "Rates and the pound"], "src": ["eam_mpc"]},
             {"cells": ["1 Feb 2027", "EU CBAM certificate sales start", "Carbon cost on EU steel"], "src": ["taxud_price"]},
             {"cells": ["February 2027", "MSC Zephyr backhaul moves to the Cape", "Egypt–Asia export transit"], "src": ["ls_zephyr"]},
             {"cells": ["6–8 Feb 2027", "Lunar New Year; Ramadan expected (moon sighting)", "Blank sailings; demand"], "src": ["ls_triple"]},
             {"cells": ["15 Mar 2027", "Higher Suez Canal surcharges apply", "Suez surcharges on freight"], "src": ["eam_sca"]},
             {"cells": ["End-Mar 2027", "Fuel pricing committee; Hapag-Lloyd's 100% Suez target", "Trucking cost; transit times"], "src": ["eam_netp", "spg_cap"]},
         ]},
    ], [
        {"k": "kicker", "text": "Glossary"},
        {"k": "html", "html": "".join(f'<div style="padding:1.5mm 0;border-bottom:.5pt solid #e3d8bd;font-size:7.9pt;line-height:1.4"><b style="font:600 7.6pt IBM Plex Mono,monospace;color:#8a6514;letter-spacing:.06em">{k}</b> · {v}</div>' for k, v in [
            ("FAK", "Freight All Kinds: a carrier's published base rate for general cargo, regardless of commodity."),
            ("PSS", "Peak Season Surcharge: an add-on charged in busy periods."),
            ("TEU / FEU", "Twenty- and forty-foot equivalent units: one 40ft box is two TEU."),
            ("WCI / FBX", "Drewry World Container Index and Freightos Baltic Index: weekly spot-rate benchmarks."),
            ("NCFI", "Ningbo Containerized Freight Index: a Chinese index in points, by route, surcharges included."),
            ("Blank sailing", "A scheduled sailing a carrier cancels, usually to match capacity to demand."),
            ("Suez surcharge", "The canal's temporary charge on top of its toll; carriers bill their own Suez surcharge to shippers."),
            ("War-risk premium", "Extra insurance for a voyage through a listed conflict area, usually a percentage of the ship's value."),
            ("Transit goods", "Cargo passing through Egypt to another country, not released for sale here."),
            ("ACID", "Advance Cargo Information Declaration: Egypt's pre-registration number for imports, filed through Nafeza."),
            ("MPC", "The Central Bank of Egypt's Monetary Policy Committee, which sets interest rates."),
            ("CBAM", "The EU's Carbon Border Adjustment Mechanism: a carbon charge on imported steel, cement, aluminium and other goods."),
            ("JMIC / UKMTO", "Naval information centres that report threats to Gulf and Red Sea shipping."),
            ("CTPAT / IOR", "US customs' supply-chain security programme / the importer of record, legally responsible for an entry."),
        ])},
    ]]},
]}

p_sources = {"section": "Sources", "title": "Sources", "label": "Every figure, footnoted", "sources_page": True, "split": 52, "blocks": [
    P("We read every page below between 22 and 27 December 2026; earlier pages cited for rules and notices still in force are marked. Claims by parties to a conflict are attributed. *Why it matters* and *Rockit's read* are our analysis."),
]}

edition = {
    "meta": {"voyage": "007", "date_long": "28 December 2026", "pages_label": "Full edition · 16 pages", "pages": 16,
             "read_window": "22 and 27 December 2026", "title": "The Rockit Manifest · Voyage 007 · Full edition"},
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
        "next": ["Whether Iran enforces its rule on ships that call at Israel from 1 January", "The mid-January Asia–Med tariffs, and the first Drewry reading since 17 December", "What Parliament does with the transit-goods customs bill", "Egypt's December inflation and 2026 export figures"],
        "cta_kicker": "Every Monday · rockit-transport.com/insights/categories/newsletter",
        "cta": "Send us a lane at **inquiry@rockit.com.eg** and get an all-in quote that names every line.",
    },
}
out = Path(__file__).with_name("edition.json")
out.write_text(json.dumps(edition, ensure_ascii=False, indent=1))
print("wrote", out, "·", len(SOURCES), "sources defined")
