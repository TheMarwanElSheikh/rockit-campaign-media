"""Voyage 004 · geopolitics & policy pages. Imported by edition_content.py.
Every figure is from research/research_geopolitics.md (pages fetched 30 Nov–6 Dec 2026, Federal Register to 7 Dec).
A few earlier pages are cited only for rules still in force (marked in the source dates)."""
from part_ocean_air import P, brief

GC = "gCaptain"
FR = "Federal Register"
EAM = "EnterpriseAM"
MI = "Marine Insight"

SOURCES = {
    # ---------------- United States
    "fr_301_cn": (FR + " (USTR)", "Section 301 structural excess capacity: proposed action, China (91 FR 78284)", "3 Dec 2026", "https://www.federalregister.gov/documents/2026/12/03/2026-24549/notice-of-determination-and-request-for-comments-concerning-proposed-action-in-the-section-301"),
    "fr_301_eu": (FR + " (USTR)", "Section 301 structural excess capacity: proposed action, EU (91 FR 78178)", "3 Dec 2026", "https://www.federalregister.gov/documents/2026/12/03/2026-24543/notice-of-determination-and-request-for-comments-concerning-proposed-action-in-the-section-301"),
    "fr_list": (FR, "Agency document search, 30 Nov–7 Dec: no extension of China ship-fee pause or exclusions", "searched 6–7 Dec 2026", "https://www.federalregister.gov/api/v1/documents.json"),
    "fr_poly": (FR + " (BIS)", "HTSUS clarifications for polysilicon duties (Proclamation 11052)", "7 Dec 2026", "https://www.federalregister.gov/documents/2026/12/07/2026-24712/notice-of-clarifications-to-the-harmonized-tariff-schedule-of-the-united-states-for-duties-imposed"),
    "fr_portfee": (FR + " (USTR)", "Section 301 maritime action: fee suspension to 9 Jan (91 FR 72608) · rule still in force", "10 Nov 2026", "https://www.federalregister.gov/documents/2026/11/10/2026-22867/notice-of-modification-of-section-301-action-chinas-targeting-of-the-maritime-logistics-and"),
    "gc_truce": (GC + " / Reuters", "China Extends US Trade Truce by Two Months · still in force", "9 Nov 2026", "https://gcaptain.com/china-extends-us-trade-truce-by-two-months/"),
    # ---------------- EU and IMO
    "taxud_news": ("European Commission, DG TAXUD", "Commission welcomes political agreement on the strengthening of the Carbon Border Adjustment Mechanism", "1 Dec 2026", "https://taxation-customs.ec.europa.eu/news_en"),
    "taxud_def": ("European Commission, DG TAXUD", "CBAM definitive regime", "fetched 6 Dec 2026", "https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism/cbam-definitive-regime_en"),
    "taxud_price": ("European Commission, DG TAXUD", "Price of CBAM certificates", "fetched 6 Dec 2026", "https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism/price-cbam-certificates_en"),
    "eam_cbam": (EAM, "EU lawmakers agree to extend carbon border levy to 417 product categories from 2028", "3 Dec 2026", "https://enterpriseam.com/egypt/2026/12/03/eu-lawmakers-agree-to-extend-carbon-border-levy-to-417-steel-and-aluminum-heavy-product-categories-from-2028/"),
    "eam_mp_ets": (EAM + " MENA+", "Brussels hits two Egyptian ports with EU carbon fees (and EU scrap curbs)", "2 Dec 2026", "https://enterpriseam.com/menaplus/2026/12/02/brussels-hits-two-egyptian-ports-with-eu-carbon-fees-their-real-target-china/"),
    "ec_cbam_no": ("European Commission, DG TAXUD", "Extension of CBAM to Iceland and Norway · still in force", "18 Nov 2026", "https://taxation-customs.ec.europa.eu/news/extension-cbam-iceland-and-norway-2026-11-18_en"),
    # ---------------- Gulf, Yemen, piracy
    "gc_gulfexp": (GC + " / Reuters", "Gulf Oil Exports Edge Down in November as Ship Attacks Stay Near Record High", "3 Dec 2026", "https://gcaptain.com/gulf-oil-exports-edge-down-in-november-as-ship-attacks-stay-near-record-high/"),
    "gc_qatar": (GC + " / Reuters", "Hormuz Disruption To Delay Qatar's North Field Expansion", "5 Dec 2026", "https://gcaptain.com/hormuz-disruption-to-delay-qatars-north-field-expansion/"),
    "gc_vitol": (GC + " / Bloomberg", "Iran War to Create Lasting Risk Premium for LNG Flow, Vitol Says", "2 Dec 2026", "https://gcaptain.com/iran-war-to-create-lasting-risk-premium-for-lng-flow-vitol-says/"),
    "eam_opec": (EAM, "Opec+ shunts the 2027 quota fight to June", "2 Dec 2026", "https://enterpriseam.com/egypt/2026/12/02/opec-shunts-the-2027-quota-fight-to-june-leaving-the-gulfs-market-share-map-unsettled-as-surplus-builds/"),
    "eam_mp_houthi": (EAM + " MENA+", "Houthis float Oman-mediated peace proposal to Saudi Arabia", "2 Dec 2026", "https://enterpriseam.com/menaplus/2026/12/02/houthis-float-oman-mediated-peace-proposal-to-saudi-arabia-even-as-cross-border-attacks-continue/"),
    "mi_unsc": (MI, "Indian seafarer addresses UN Security Council on maritime security", "4 Dec 2026", "https://www.marineinsight.com/merchant-navy-captain-first-indian-seafarer-un-security-council/"),
    # ---------------- Russia, shadow fleet
    "gc_atalanta": (GC, "EU Takes Russian Shadow Fleet Crackdown to Indian Ocean With First Tanker Boarding", "1 Dec 2026", "https://gcaptain.com/eu-takes-russian-shadow-fleet-crackdown-to-indian-ocean-with-first-tanker-boarding/"),
    "gc_soufia": (GC, "EU Releases Stateless Shadow Fleet Tanker Following Landmark Indian Ocean Boarding", "2 Dec 2026", "https://gcaptain.com/eu-releases-stateless-shadow-fleet-tanker-following-landmark-indian-ocean-boarding/"),
    "gc_paris": (GC, "More Than 20 Nations Agree to Step Up Boardings of Russia's Shadow Fleet", "4 Dec 2026", "https://gcaptain.com/more-than-20-nations-agree-to-step-up-boardings-of-russias-shadow-fleet/"),
    "gc_putin": (GC + " / Reuters", "Russia's Putin Fast-tracks Ship Registrations to Expand Fleet", "3 Dec 2026", "https://gcaptain.com/russias-putin-fast-tracks-ship-registrations-to-expand-fleet/"),
    # ---------------- multilateral
    "wto_tnc": ("WTO", "DG urges members to turn engagement into results", "30 Nov 2026", "https://www.wto.org/english/news_e/news26_e/tnc_30nov26_570_e.htm"),
    "gc_unctad": (GC, "UNCTAD Forecasts Zero Growth in Global Maritime Trade in 2026", "30 Nov 2026", "https://gcaptain.com/unctad-forecasts-zero-growth-in-global-maritime-trade-in-2026/"),
}


def timeline():
    W, H = 680, 150
    x0, x1, axis = 20, 655, 76
    days = 56  # 7 Dec -> 1 Feb
    ev = [(3, "10 Dec", "EU carbon on Damietta relays", 2), (4, "11 Dec", "IMF Board vote", -1),
          (7.5, "14–15 Dec", "Maersk PSS · MSC FAK $7,500", 1), (10, "17 Dec", "CBE rate decision", -2),
          (25, "1 Jan", "Q1 fuel surcharges", 1, "start"), (29, "5 Jan", "US tariff comments · CBP rule", -1),
          (33.5, "9–10 Jan", "US port-fee pause & China truce end", 2), (49, "25 Jan", "USTR tariff hearings", -2, "end"),
          (53, "29 Jan", "EU pesticide limits", 1)]
    ly = {1: 44, 2: 14, -1: 102, -2: 130}
    g = ('<linearGradient id="tlg" x1="0" y1="0" x2="1" y2="1">' + "".join(f'<stop offset="{o}%" stop-color="{c}"/>' for c, o in
         [("#A88329", 0), ("#C09934", 17), ("#DEC163", 33), ("#F7E590", 50), ("#DEC161", 67), ("#C29B36", 83), ("#A88228", 100)]) + "</linearGradient>")
    out = [f'<defs>{g}</defs>', f'<line x1="{x0}" y1="{axis}" x2="{x1}" y2="{axis}" stroke="#1b2333" stroke-width="1.4"/>']
    for m, lab in ((0, "DEC"), (25, "JAN")):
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
p_geo = {"section": "Geopolitics & trade policy", "title": "Geopolitics & trade policy", "label": "US tariffs · the January cliff", "blocks": [
    {"k": "grid", "cols": "1.15fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Washington", "head": "The new US tariffs are on the record. The January cliff is unchanged",
         "deck": "All 14 “overcapacity” proposals were published in the Federal Register on 3 December. Five weeks before the China truce deadlines, we found no notice extending them.",
         "text": [
             "The US Trade Representative's 14 proposed Section 301 actions on “structural excess capacity”, announced on 25 November, were published as separate Federal Register notices on 3 December. The China notice proposes “additional duties on all products of China except as provided in this notice”; the EU notice uses the same formula. None is a final action. Requests to appear at the hearings are due by 5 January; hearings start on 25 January. Egypt is not among the 14, and no Federal Register document in the week names Egypt in a trade measure.",
             "A Federal Register search of documents from USTR, Treasury, Commerce and CBP published 30 November–7 December found no extension of the pause on US fees for Chinese-built and Chinese-operated ships, or of the 178 China tariff exclusions. Both end on 9 January; China's pause on its countermeasures ends on 10 January. Separately, the US clarified its polysilicon tariff for goods entered from 4 December, and Commerce issued trade-remedy decisions on Chinese tin mill products and on chromium trioxide from India and Türkiye.",
         ], "src": ["fr_301_cn", "fr_301_eu", "fr_list", "fr_portfee", "gc_truce", "fr_poly"],
         "why": "Nothing new applies before late January, but the dates are now fixed. Keep a reopener clause in any Asia- or US-lane quote that runs past 9 January. Egyptian apparel and home textiles could gain in the US if the duties on Asian suppliers are finalised."},
    ], [
        {"k": "table", "caption": "Policy tracker · as of 7 December", "head": ["Issue", "Status", "Next date"],
         "rows": [
             {"cells": ["US “overcapacity” tariffs (14 economies)", "Published 3 Dec; comments open", "5 Jan / 25 Jan 2027"], "src": ["fr_301_cn", "fr_301_eu"]},
             {"cells": ["US port fees on Chinese ships (Section 301)", "Suspended; no extension found", "9 Jan 2027"], "src": ["fr_portfee", "fr_list"]},
             {"cells": ["China's countermeasures on US goods", "Suspended; no change verified", "10 Jan 2027"], "src": ["gc_truce"]},
             {"cells": ["IMO Net-Zero Framework", "Not adopted; draft text due", "Jan 2027 · Oct 2027"], "src": ["imo_cal", "gc_mepc85"]},
             {"cells": ["EU CBAM in Norway & Iceland", "Agreed", "1 Jan 2027"], "src": ["ec_cbam_no"]},
             {"cells": ["EU CBAM: 417 more steel & aluminium goods", "Political deal 1 Dec; adoption pending", "1 Jan 2028"], "src": ["taxud_news", "eam_cbam"]},
             {"cells": ["EU waste exports to non-OECD (incl. scrap)", "Stop unless country listed", "21 May 2027"], "src": ["eam_mp_ets"]},
         ]},
        {"k": "panel", "kicker": "Brussels", "title": "The EU widens its carbon border", "blocks": [
            P("EU lawmakers agreed on 30 November to extend the carbon border levy, CBAM, to 417 downstream products made with steel and aluminium from 1 January 2028, the Commission said. EnterpriseAM, citing the Commission's release, says covered imports would rise from €111bn to about €265bn; the products have not been named. CBAM's definitive regime has applied since January 2026; from 2027 certificate prices are published weekly.", ["taxud_news", "eam_cbam", "taxud_def", "taxud_price"]),
        ]},
    ]]},
    {"k": "rule"},
    {"k": "kicker", "text": "Eight weeks of deadlines · key dates from this issue"},
    {"k": "html", "html": timeline()},
    {"k": "p", "text": "Sources: EnterpriseAM; Container News; Federal Register; CBP via Air Cargo News; DG TAXUD; Reuters via gCaptain. Full references on pages 14–15.", "src": ["eam_mp_ets", "cn_maersk_pss", "cn_msc_dec2", "fr_301_cn", "fr_portfee", "gc_truce", "ec_cbam_no", "acn_usimport"], "cls": "srcline"},
]}

# ------------------------------------------------------------------ war, sanctions & trade rules
p_war = {"section": "Geopolitics & trade policy", "title": "War, sanctions & trade rules", "label": "Geopolitics · continued", "blocks": [
    {"k": "grid", "cols": "1fr 1.15fr", "gap": "9mm", "style": "margin-bottom:3mm", "columns": [[
        {"k": "chart", "type": "vbar", "width_mm": 72, "height_mm": 36, "min": 0, "max": 100, "prefix": "€", "dp": 2, "kind": "gold",
         "sub": "DG TAXUD · CBAM certificate price, € per tonne CO₂", "title": "What a CBAM certificate costs",
         "rows": [["Q1 2026", 75.36], ["Q2 2026", 75.28], ["Q3 2026", 82.32]],
         "note": "Quarterly prices so far. The Q4 price is due on 4 January; from 2027 prices are published weekly.", "src": ["taxud_price"]},
    ], [
        {"k": "kicker", "text": "The week in four numbers"},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "18.4m b/d", "label": "Gulf oil loadings, 1–25 Nov (>83% of pre-war)", "asof": "Vortexa via Reuters", "src": ["gc_gulfexp"]},
            {"value": "20+", "label": "nations agree to step up shadow-fleet boardings", "asof": "Paris, 4 Dec", "src": ["gc_paris"]},
            {"value": "6 / 22", "label": "ships and seafarers held by pirates, W. Indian Ocean", "asof": "IMO chief at the UN, 3 Dec", "src": ["mi_unsc"]},
            {"value": "~3,000", "label": "ships on Russia's register; Putin fast-tracks more", "asof": "Reuters, 3 Dec", "src": ["gc_putin"]},
        ]},
    ]]},
    {"k": "flow", "n": 2, "blocks": [
        brief("Shadow fleet", "Boardings reach the Arabian Sea", "The EU's Operation Atalanta made its first flag check on a suspected Russian shadow-fleet tanker in the Arabian Sea on 1 December, found it flagless and let it continue. On 4 December more than 20 countries agreed in Paris to step up boardings and to target Russia's imports of refined products from third countries; the US was not on the published list. President Putin signed a decree fast-tracking registration under the Russian flag.", ["gc_atalanta", "gc_soufia", "gc_paris", "gc_putin"],
              "Enforcement is moving into Egypt's own corridors. Firms handling Russian-linked oil products should check their exposure before the Paris plan becomes rules."),
        brief("Gulf energy", "A lasting premium on gas", "Gulf crude and product loadings averaged 18.4m barrels a day in 1–25 November, about 1m below October, Vortexa data show. QatarEnergy said parts of its North Field expansion will be delayed because equipment cannot be shipped through Hormuz. Vitol said buyers “saw about 20% of the world's LNG disappear”. EnterpriseAM reports OPEC+ kept output flat through the first quarter.", ["gc_gulfexp", "gc_qatar", "gc_vitol", "eam_opec"],
              "Egypt imports LNG; a lasting risk premium keeps its energy bill high into 2027. Large project equipment for the Gulf will keep moving via Red Sea ports and overland."),
        brief("Yemen", "A Houthi peace offer, and more missiles", "The Houthis' political leader said the group sent Saudi Arabia a peace proposal through Omani mediators, calling for a full ceasefire and the reopening of ports and airports, EnterpriseAM reports; Riyadh had not replied. On 1 December Saudi air defences said they intercepted two cruise missiles, 11 drones and a ballistic missile.", ["eam_mp_houthi"],
              "Talks are the first sign of de-escalation since July, but nothing is agreed. Keep the Jeddah precautions on page 11."),
        brief("Piracy", "The UN hears from the sea", "At a UN Security Council debate on 3 December the IMO's Secretary-General said six hijacked ships and 22 seafarers are still held in the western Indian Ocean. The naval reporting centre JMIC rates the Gulf of Aden threat “substantial” and expects conditions to favour pirates through March.", ["mi_unsc", "gc_pirates"],
              "Gulf of Aden security surcharges on Asia–Suez services are likely to stay until the monsoon ends."),
        brief("Outlook", "UNCTAD: no trade growth this year", "UNCTAD expects seaborne trade to be flat in 2026 and to grow 3.2% in 2027; Cape diversions have made Asia–Europe voyages about 30% longer. At the WTO, the Director-General called 2027 “a pivotal preparatory year” before the next ministerial conference in 2028.", ["gc_unctad", "wto_tnc"],
              "A full Suez return would free the ships now tied up on longer voyages, which would put pressure on rates."),
    ]},
]}
