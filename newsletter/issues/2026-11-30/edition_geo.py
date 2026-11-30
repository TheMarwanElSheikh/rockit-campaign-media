"""Voyage 003 · geopolitics & policy pages. Imported by edition_content.py.
Every figure is from research/research_geopolitics.md (pages fetched 23–30 Nov 2026)."""
from part_ocean_air import P, brief

GC = "gCaptain"
SP = "Splash247"
FR = "Federal Register"

SOURCES = {
    "ustr_301": ("USTR", "USTR Makes Determinations and Proposes Actions in 14 Section 301 Investigations Relating to Structural Excess Capacity", "25 Nov 2026", "https://ustr.gov/about/policy-offices/press-office/press-releases/2026/november/ustr-makes-determinations-and-proposes-actions-14-section-301-investigations-relating-structural"),
    "gc_s301": (GC + " / Bloomberg", "U.S. Targets China, EU With New Tariffs Citing Overcapacity", "25 Nov 2026", "https://gcaptain.com/u-s-targets-china-eu-with-new-tariffs-citing-overcapacity/"),
    "ustr_bot": ("USTR", "Readout of the First Meeting of the Agricultural Working Group, US–China Board of Trade", "25 Nov 2026", "https://ustr.gov/about/policy-offices/press-office/press-releases/2026/november/readout-first-meeting-agricultural-working-group-under-framework-us-china-board-trade"),
    "fr_api": (FR, "Document search, 21–30 Nov: no extension of the China ship-fee suspension or exclusions", "searched 30 Nov 2026", "https://www.federalregister.gov/api/v1/documents.json"),
    "fr_portfee": (FR + " (USTR)", "Section 301 maritime action: fee suspension to 9 Jan (91 FR 72608)", "10 Nov 2026", "https://www.federalregister.gov/documents/2026/11/10/2026-22867/notice-of-modification-of-section-301-action-chinas-targeting-of-the-maritime-logistics-and"),
    "gc_truce": (GC + " / Reuters", "China Extends US Trade Truce by Two Months", "9 Nov 2026", "https://gcaptain.com/china-extends-us-trade-truce-by-two-months/"),
    "ustr_brazil": ("USTR", "Public comment on proposed modifications to the Section 301 action regarding Brazil", "25 Nov 2026", "https://ustr.gov/about/policy-offices/press-office/press-releases/2026/november/ustr-invites-public-comment-proposed-modifications-section-301-action-regarding-brazils-unreasonable"),
    "wto_ds646": ("WTO", "Brazil requests dispute panel regarding additional duties imposed by the United States", "24 Nov 2026", "https://www.wto.org/english/news_e/news26_e/dsb_24nov26_563_e.htm"),
    "ustr_agoa": ("USTR", "Intent to remove Rwanda and South Africa from AGOA", "2 Nov 2026", "https://ustr.gov/about/policy-offices/press-office/press-releases/2026/november/ambassador-greer-issues-statement-president-trumps-intent-terminate-rwanda-and-south-africa-agoa"),
    "ec_cbam_no": ("European Commission, DG TAXUD", "Extension of CBAM to Iceland and Norway", "18 Nov 2026", "https://taxation-customs.ec.europa.eu/news/extension-cbam-iceland-and-norway-2026-11-18_en"),
    "sp_tally": (SP, "Hormuz tanker strike tally hits 17 this month", "27 Nov 2026", "https://splash247.com/hormuz-tanker-strike-tally-hits-17-this-month/"),
    "sp_adnoc": (SP, "Abu Dhabi restricts tanker movements amid mounting Gulf security concerns", "26 Nov 2026", "https://splash247.com/abu-dhabi-restricts-tanker-movements-amid-mounting-gulf-security-concerns/"),
    "gc_rastanura": (GC + " / Bloomberg", "Satellites Show Saudi Oil Loadings In Gulf Pick Up After Lull", "29 Nov 2026", "https://gcaptain.com/satellites-show-saudi-oil-loadings-in-gulf-pick-up-after-lull/"),
    "gc_ofac": (GC, "U.S. Targets Financial Networks Behind Iran's Tanker Fleet and Oil Trade", "23 Nov 2026", "https://gcaptain.com/u-s-targets-financial-networks-behind-irans-tanker-fleet-and-oil-trade/"),
    "gc_cyber": (GC + " / Reuters", "U.S. Probes Suspected Iranian Cyberattacks on Up to 50 Ships, WSJ Reports", "23 Nov 2026", "https://gcaptain.com/u-s-probes-suspected-iranian-cyberattacks-on-up-to-50-ships-wsj-reports/"),
    "sp_tolls": (SP, "Shipping industry draws red line on strait transit fees", "27 Nov 2026", "https://splash247.com/shipping-industry-draws-red-line-on-strait-transit-fees/"),
    "gc_libya": (GC + " / Reuters", "Ukraine Sinks Russian Warship in Libya as Conflict Spreads Beyond Europe", "23 Nov 2026", "https://gcaptain.com/ukraine-sinks-russian-warship-in-libya-as-conflict-spreads-beyond-europe/"),
    "gc_italy": (GC + " / Reuters", "Italy Rebukes Ukraine Over Attacks on Russian Ships in Libya", "25 Nov 2026", "https://gcaptain.com/italy-rebukes-ukraine-over-attacks-on-russian-ships-in-libya/"),
    "gc_libya_coord": (GC + " / Reuters", "Ukraine's Attack On Russian Ship Was Not Coordinated With Partners", "28 Nov 2026", "https://gcaptain.com/ukraines-attack-on-russian-ship-was-not-coordinated-with-partners/"),
    "sp_baltic": (SP, "Germany warns Kyiv against further ship strikes in the Baltic", "30 Nov 2026", "https://splash247.com/germany-warns-kyiv-against-further-ship-strikes-in-the-baltic/"),
    "sp_lng": (SP, "British sanctions put $390m of Dynagas charter revenues at risk", "25 Nov 2026", "https://splash247.com/british-sanctions-put-390m-of-dynagas-charter-revenues-at-risk/"),
    "imo_flags": ("IMO", "Tackling fraudulent registries together", "25 Nov 2026", "https://www.imo.org/en/MediaCentre/PressBriefings/Pages/Tackling-fraudulent-registries-together.aspx"),
    "wto_g20": ("WTO", "Trade-facilitating measures help offset rise in new G20 trade restrictions", "23 Nov 2026", "https://www.wto.org/english/news_e/news26_e/tmg20_23nov26_559_e.htm"),
    "wto_sg": ("WTO", "EU launches safeguard investigation into certain composite input materials", "23 Nov 2026", "https://www.wto.org/english/news_e/news26_e/safe_eec_23nov26_561_e.htm"),
    "sp_unctad": (SP, "Longer voyages mask stagnating seaborne trade: UNCTAD", "27 Nov 2026", "https://splash247.com/longer-voyages-mask-stagnating-seaborne-trade-unctad/"),
    "eam_eufood": ("EnterpriseAM", "Tougher EU food import rules start in January; pesticides the top reason our exports get flagged", "23 Nov 2026", "https://enterpriseam.com/egypt/2026/11/23/tougher-eu-food-import-rules-start-in-january-and-pesticides-are-already-the-number-one-reason-our-exports-get-flagged/"),
    "fr_antiq": (FR + " (CBP)", "Extension of Import Restrictions on Archaeological and Ethnological Material of Egypt", "23 Nov 2026", "https://www.federalregister.gov/documents/2026/11/23/2026-23795/extension-of-import-restrictions-imposed-on-archaeological-and-ethnological-material-of-egypt"),
    "fr_cbp_anprm": (FR + " (CBP)", "Heightened Import Disclosures for Supply Chain Visibility; Extension of Comment Period", "27 Nov 2026", "https://www.federalregister.gov/documents/2026/11/27/2026-24149/heightened-import-disclosures-for-supply-chain-visibility-extension-of-comment-period"),
    "fr_entity": (FR + " (BIS)", "Additions to the Entity List (Malaysia, Singapore, Thailand)", "25 Nov 2026", "https://www.federalregister.gov/documents/2026/11/25/2026-23999/additions-to-the-entity-list"),
}


def timeline():
    W, H = 680, 150
    x0, x1, axis = 20, 655, 76
    days = 56  # 30 Nov -> 25 Jan
    ev = [(0, "30 Nov", "IMO MEPC 85 opens", 1), (14, "14 Dec", "Maersk Med PSS $2,000", -1, "end"),
          (15, "15 Dec", "MSC FAK $7,500 · IMF deadline", 2), (17, "17 Dec", "CBE rate decision", -2),
          (32, "1 Jan", "CBAM Norway · min. wage", 1, "end"), (36, "5 Jan", "US tariff comments due", -1),
          (40.5, "9–10 Jan", "US port-fee pause & China truce end", 2), (56, "25 Jan", "USTR tariff hearings", -2)]
    ly = {1: 44, 2: 14, -1: 102, -2: 130}
    g = ('<linearGradient id="tlg" x1="0" y1="0" x2="1" y2="1">' + "".join(f'<stop offset="{o}%" stop-color="{c}"/>' for c, o in
         [("#A88329", 0), ("#C09934", 17), ("#DEC163", 33), ("#F7E590", 50), ("#DEC161", 67), ("#C29B36", 83), ("#A88228", 100)]) + "</linearGradient>")
    out = [f'<defs>{g}</defs>', f'<line x1="{x0}" y1="{axis}" x2="{x1}" y2="{axis}" stroke="#1b2333" stroke-width="1.4"/>']
    for m, lab in ((4, "DEC"), (32, "JAN")):
        x = x0 + (x1 - x0) * m / days
        out.append(f'<text x="{x}" y="{axis+12}" font-family="IBM Plex Mono" font-size="7.5" fill="#5d6577" letter-spacing="1.5">{lab}</text>')
    for e_ in ev:
        d, date, label, lv = e_[:4]
        x = x0 + (x1 - x0) * d / days
        y = ly[lv]
        anchor = e_[4] if len(e_) > 4 else ("end" if x > 520 else "start")
        dx = -4 if anchor == "end" else 4
        y_end = y + 14 if lv > 0 else y - 11
        out.append(f'<line x1="{x:.1f}" y1="{axis}" x2="{x:.1f}" y2="{y_end}" stroke="#c9b98f" stroke-width=".8"/>')
        out.append(f'<circle cx="{x:.1f}" cy="{axis}" r="5" fill="url(#tlg)" stroke="#1b2333" stroke-width=".8"/>')
        out.append(f'<text x="{x+dx:.1f}" y="{y}" text-anchor="{anchor}" font-family="IBM Plex Mono" font-weight="600" font-size="8.4" fill="#8a6514">{date}</text>')
        out.append(f'<text x="{x+dx:.1f}" y="{y+11}" text-anchor="{anchor}" font-family="Inter" font-size="8.6" fill="#1b2333">{label}</text>')
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="display:block;overflow:visible">{"".join(out)}</svg>'


# ------------------------------------------------------------------ geopolitics & policy
p_geo = {"section": "Geopolitics & trade policy", "title": "Geopolitics & trade policy", "label": "New US tariffs · the January cliff", "blocks": [
    {"k": "grid", "cols": "1.15fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Washington", "head": "New US tariffs on 14 economies. Egypt is not one of them",
         "deck": "USTR proposed “overcapacity” duties on China, the EU and twelve Asian economies. Nothing applies before late January, but the dates now sit on top of the China truce cliff.",
         "text": [
             "On 25 November US Trade Representative Jamieson Greer found under Section 301 that the policies of 14 economies on “structural excess capacity” burden US commerce, and proposed tariffs: up to 20% on China, 15% on the EU, up to 15% on Japan, Korea, Switzerland and Taiwan, up to 18% on Bangladesh, Cambodia, Indonesia, Malaysia and Thailand, up to 20% on Singapore, up to 25% on India (17% with a deal) and up to 35% on Vietnam (20% with a deal). Comments are due by 5 January; hearings start on 25 January.",
             "A senior US official told Bloomberg the China rate could double to 40% if talks fail, and that final action could come “as early as January”. China's foreign ministry called it “political maneuvering”; the European Commission said it “strongly” rejects the idea that Europe is a source of overcapacity.",
             "Separately, a first US–China Board of Trade farm working group met in Beijing. A Federal Register search for 21–30 November found no extension of the pause on US fees for Chinese ships or of 178 China tariff exclusions, so both still end on 9 January; China's countermeasure pause ends on 10 January.",
         ], "src": ["ustr_301", "gc_s301", "ustr_bot", "fr_api", "fr_portfee", "gc_truce"],
         "why": "Egyptian apparel, home textiles and building materials could gain an edge in the US over Bangladesh, Vietnam and India if the duties are finalised. Asian surplus may also be pushed towards the Middle East and Africa. Keep a reopener clause in any Asia-lane quote that runs past 9 January."},
    ], [
        {"k": "table", "caption": "Policy tracker · as of 30 November", "head": ["Issue", "Status", "Next date"],
         "rows": [
             {"cells": ["US “overcapacity” tariffs (14 economies)", "Proposed; comments open", "5 Jan / 25 Jan 2027"], "src": ["ustr_301"]},
             {"cells": ["US port fees on Chinese ships (Section 301)", "Suspended; no extension found", "9 Jan 2027"], "src": ["fr_portfee", "fr_api"]},
             {"cells": ["China's 24% extra tariff on US goods", "Suspended; no change verified", "10 Jan 2027"], "src": ["gc_truce"]},
             {"cells": ["US 301 on Brazil: +10% aircraft, sugar", "Proposed; Brazil at WTO (DS646)", "14 Jan 2027"], "src": ["ustr_brazil", "wto_ds646"]},
             {"cells": ["AGOA: Rwanda and South Africa", "US intends removal", "1 Jan 2027"], "src": ["ustr_agoa"]},
             {"cells": ["EU CBAM in Norway & Iceland", "Agreed", "1 Jan 2027"], "src": ["ec_cbam_no"]},
             {"cells": ["IMO Net-Zero Framework", "MEPC 85; no compromise text", "4 Dec 2026"], "src": ["imo_cal", "sp_imo"]},
         ]},
        {"k": "panel", "kicker": "The Iran war", "title": "The blockade reaches Dubai's payment houses", "blocks": [
            P("US Central Command said it disabled the *Pacific Archer* after it left Bandar Abbas on 26 November. On 23 November Treasury sanctioned 22 entities and 8 individuals it says move Iran's oil money, including several Dubai trading firms. Iran's navy commander said “our ports are active today”. We found no report of US–Iran talks in the week.", ["gc_archer", "gc_ofac"]),
        ]},
    ]]},
    {"k": "rule"},
    {"k": "kicker", "text": "Eight weeks of deadlines · key dates from this issue"},
    {"k": "html", "html": timeline()},
    {"k": "p", "text": "Sources: IMO; Container News; EnterpriseAM; USTR; Federal Register; Reuters via gCaptain. Full references on pages 14–15.", "src": ["imo_cal", "cn_maersk_pss", "cn_msc_dec2", "ustr_301", "fr_portfee", "gc_truce", "ec_cbam_no"], "cls": "srcline"},
]}

# ------------------------------------------------------------------ war, sanctions & trade defence
p_war = {"section": "Geopolitics & trade policy", "title": "War, sanctions & trade rules", "label": "Geopolitics · continued", "blocks": [
    {"k": "grid", "cols": "1fr 1.15fr", "gap": "9mm", "style": "margin-bottom:3mm", "columns": [[
        {"k": "chart", "type": "vbar", "width_mm": 72, "height_mm": 36, "min": 0, "max": 240, "dp": 0, "kind": "gold",
         "sub": "WTO · new G20 restrictive measures", "title": "More barriers in six months than in all of 2025",
         "rows": [["All of 2025", 194], ["H1 2026", 206]],
         "note": "G20 export restrictions hit a record 4.8% of G20 exports ($711bn). Many new trade-easing steps were temporary responses to the Hormuz closure.", "src": ["wto_g20"]},
    ], [
        {"k": "kicker", "text": "The week in four numbers"},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "7.6m t", "label": "Ukrainian grain exports this season (11.5m t a year ago)", "asof": "Ukraine govt, via Splash", "src": ["sp_baltic"]},
            {"value": "587", "label": "ships listed as “false flag” in IMO's database", "asof": "IMO, 25 Nov", "src": ["imo_flags"]},
            {"value": "30", "label": "people and firms sanctioned over Iran's oil money (22 + 8)", "asof": "US Treasury, 23 Nov", "src": ["gc_ofac"]},
            {"value": "90 days", "label": "Abu Dhabi's restriction on tankers near its terminals", "asof": "Splash, 26 Nov", "src": ["sp_adnoc"]},
        ]},
    ]]},
    {"k": "flow", "n": 2, "blocks": [
        brief("Mediterranean", "The sea war reaches Libya", "President Zelensky said Ukraine used seven naval drones on 22 November to sink the Russian corvette *Merkury* at Benghazi and hit the cargo ship *Angara*, which he said carried weapons. Italy's foreign minister called it a violation of Libya's sovereignty; Zelensky said it was not coordinated with European partners. Splash reports two bulk carriers with more than 100,000 tonnes of grain were struck in the Black Sea on 26 November, without saying by whom.", ["gc_libya", "gc_italy", "gc_libya_coord", "sp_baltic"],
              "Russian-linked cargo calls in the eastern Med now carry strike risk, next door to Egypt. Wheat importers should keep spreading origins."),
        brief("Gulf ports", "Abu Dhabi and Ras Tanura tighten up", "ADNOC's ports authority barred tankers without business at its terminals from its waters for an initial 90 days, with documents due 72 hours before arrival at Ruwais, Das and three other terminals. Saudi forces said they intercepted four drones fired at the Ras Tanura export terminal on 25 November; Bloomberg says satellite images show damage.", ["sp_adnoc", "gc_rastanura"],
              "Gulf-loaded fuel and LPG for Egypt may see longer laycans and demurrage."),
        brief("Straits", "Shipping draws a line on transit fees", "Eight shipping associations, including BIMCO, ICS and the World Shipping Council, backed the EU's “No Fees, No Tolls” push against charges for passing Hormuz, Splash reports; more than 60 countries have signed up. Suez dues, charged for an artificial canal, are a different legal category.", ["sp_tolls"]),
        brief("Sanctions", "UK insurers out of Russian LNG from 1 January", "From 1 January British P&I and hull insurers may no longer cover Russian-origin LNG cargoes without a licence, Splash reports, citing an SEC filing; the EU lets some old contracts run to July 2027. IMO now lists 587 ships as false flags.", ["sp_lng", "imo_flags"],
              "Add flag and P&I checks to every charter KYC."),
        brief("Trade rules", "EU safeguard probe; US pressure on Brazil", "The EU opened a safeguard investigation into “certain composite input materials” on 23 November, with about 21 days for submissions. USTR proposed an extra 10% on Brazilian aircraft and a higher sugar tariff for all origins; at the WTO the US blocked Brazil's first panel request.", ["wto_sg", "ustr_brazil", "wto_ds646"],
              "Safeguards apply to all origins, Egypt included; check whether your products are in scope."),
        brief("Outlook", "UNCTAD: trade flat, ships sail further", "UNCTAD's Review of Maritime Transport expects no growth in seaborne trade this year after 1.9% in 2025, while tonne-miles rise 1.5% because ships sail longer routes around disrupted chokepoints, Splash reports. It warns of container overcapacity if carriers return to Suez en masse; the container orderbook is 36% of the fleet.", ["sp_unctad"],
              "A full Suez return would push rates down. The Red Sea risk on page 4 is what stands in the way."),
    ]},
]}
