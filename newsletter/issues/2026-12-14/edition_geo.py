"""Voyage 005 · geopolitics & policy pages. Imported by edition_content.py.
Every figure is from research/research_geopolitics.md (pages fetched 7–13 Dec 2026, Federal Register to 14 Dec).
A few earlier pages are cited only for rules still in force (marked in the source dates)."""
from part_ocean_air import P, brief

GC = "gCaptain"
FR = "Federal Register"
EAM = "EnterpriseAM"
MI = "Marine Insight"

SOURCES = {
    # ---------------- Iran, Israel, Gulf
    "mi_pgsa": (MI, "Iran Announces 24-Month Hormuz Ban On Ships Calling At Israeli Ports From January 2027", "12 Dec 2026", "https://www.marineinsight.com/hormuz-ban-israeli-ports/"),
    "eam_shut": (EAM, "As the war at sea drives up our energy bill, delayed solar plants may be our quickest relief", "9 Dec 2026", "https://enterpriseam.com/egypt/2026/12/09/as-the-war-at-sea-drives-up-our-energy-bill-delayed-solar-plants-may-be-our-quickest-relief/"),
    "gc_wright": (GC + " / Bloomberg", "US Wants More Oil Tankers Through Strait Of Hormuz", "12 Dec 2026", "https://gcaptain.com/us-wants-more-oil-tankers-through-strait-of-hormuz/"),
    "gc_bessent": (GC + " / Reuters", "Bessent Claims Victory Over Iranian Oil Exports as Treasury Expands Sanctions", "8 Dec 2026", "https://gcaptain.com/bessent-claims-victory-over-iranian-oil-exports-as-treasury-expands-sanctions/"),
    "gc_delist": (GC, "U.S. Removes Eight Tankers From Sanctions List in Latest OFAC Review", "7 Dec 2026", "https://gcaptain.com/u-s-removes-eight-tankers-from-sanctions-list-in-latest-ofac-review/"),
    "gc_goldman": (GC + " / Bloomberg", "Gulf Oil Exports to Rise Despite Tanker Attacks, Goldman Says", "11 Dec 2026", "https://gcaptain.com/gulf-oil-exports-to-rise-despite-tanker-attacks-goldman-says/"),
    "gc_iea": (GC + " / Reuters", "World Oil Market to See Smaller Surplus in 2027", "11 Dec 2026", "https://gcaptain.com/world-oil-market-to-see-smaller-surplus-in-2027/"),
    # ---------------- Red Sea
    "an_farasan": ("Hellenic Shipping News / Arab News", "Coalition Launches Military Operation Against Houthis Amid Escalating Hostilities", "6 Dec 2026", "https://www.hellenicshippingnews.com/coalition-launches-military-operation-against-houthis-amid-escalating-hostilities/"),
    "zw_kingdom": ("Zawya / Reuters", "Saudi Kingdom Tower damaged, 13 injured in latest Houthi attack on a Riyadh landmark", "9 Dec 2026", "https://www.zawya.com/en/world/saudi-kingdom-tower-damaged-13-injured-in-latest-houthi-attack-on-a-riyadh-landmark-2884394"),
    # ---------------- United States
    "ustr_mex": ("USTR", "USTR Makes Determinations in Section 301 Investigation of Mexico Relating to Structural Excess Capacity", "11 Dec 2026", "https://ustr.gov/about/policy-offices/press-office/press-releases/2026/december/ustr-makes-determinations-section-301-investigation-mexico-relating-structural-excess-capacity-and"),
    "ustr_oped": ("USTR", "Op-Ed by Ambassador Jamieson Greer: Why Trump's targeted tariffs are needed", "11 Dec 2026", "https://ustr.gov/about/policy-offices/press-office/press-releases/2026/december/op-ed-ambassador-jamieson-greer-why-trumps-targeted-tariffs-are-needed"),
    "gc_nrf": (GC, "U.S. Container Imports Smash Record as Fresh Tariff Threat Extends Peak Shipping Season", "9 Dec 2026", "https://gcaptain.com/u-s-container-imports-smash-record-as-fresh-tariff-threat-extends-peak-shipping-season/"),
    "fr_list": (FR, "Agency document search, 7–14 Dec: no change to the 14 proposals; no extension of the China ship-fee pause or exclusions", "searched 13–14 Dec 2026", "https://www.federalregister.gov/api/v1/documents.json"),
    "fr_301_cn": (FR + " (USTR)", "Section 301 structural excess capacity: proposed action, China (91 FR 78284) · in force", "3 Dec 2026", "https://www.federalregister.gov/documents/2026/12/03/2026-24549/notice-of-determination-and-request-for-comments-concerning-proposed-action-in-the-section-301"),
    "fr_portfee": (FR + " (USTR)", "Section 301 maritime action: fee suspension to 9 Jan (91 FR 72608) · rule still in force", "10 Nov 2026", "https://www.federalregister.gov/documents/2026/11/10/2026-22867/notice-of-modification-of-section-301-action-chinas-targeting-of-the-maritime-logistics-and"),
    "gc_truce": (GC + " / Reuters", "China Extends US Trade Truce by Two Months · still in force", "9 Nov 2026", "https://gcaptain.com/china-extends-us-trade-truce-by-two-months/"),
    "fr_syria": (FR + " (BIS)", "Revisions to Syria's Country Group Status Under the Export Administration Regulations", "10 Dec 2026", "https://www.federalregister.gov/documents/2026/12/10/2026-25027/revisions-to-syrias-country-group-status-under-the-export-administration-regulations"),
    # ---------------- EU, Russia, multilateral
    "taxud_no": ("European Commission, DG TAXUD", "Norway and Iceland sign agreement to join CBAM Common Central Platform procurement arrangement", "10 Dec 2026", "https://taxation-customs.ec.europa.eu/news/norway-and-iceland-sign-agreement-join-cbam-common-central-platform-procurement-arrangement-2026-12-10_en"),
    "hsn_ets": ("Hellenic Shipping News", "EU Parliament delays ETS reform vote to January or February: spokesperson", "10 Dec 2026", "https://www.hellenicshippingnews.com/eu-parliament-delays-ets-reform-vote-to-january-or-february-spokesperson/"),
    "gc_yamal": (GC, "Yamal LNG Delivers 200th Cargo to EU as Import Ban Approaches", "9 Dec 2026", "https://gcaptain.com/yamal-lng-delivers-200th-cargo-to-eu-as-import-ban-approaches/"),
    "splash_82": ("Splash247 (feed excerpt)", "Russia claims strikes on 82 ships in six weeks", "10 Dec 2026", "https://splash247.com/russia-claims-strikes-on-82-ships-in-six-weeks/"),
    "splash_putin": ("Splash247 (feed excerpt)", "Putin threatens to take maritime war global", "11 Dec 2026", "https://splash247.com/putin-threatens-to-take-maritime-war-global/"),
}


def timeline():
    W, H = 680, 150
    x0, x1, axis = 20, 655, 76
    days = 56  # 14 Dec -> 8 Feb
    ev = [(1, "15 Dec", "MSC FAK $7,500 · IMF programme ends", 2), (2, "16 Dec", "New industrial gas prices", -2),
          (3, "17 Dec", "CBE rate decision", 1), (10, "24 Dec", "Post-IMF economic plan", -1),
          (18, "1 Jan", "Iran's Israel-call ban · EU Russian LNG ban", 2), (22, "5 Jan", "US CBP rule · tariff comments", -1),
          (26.5, "9–10 Jan", "US port-fee pause & China truce end", 1), (42, "25 Jan", "USTR tariff hearings", -2),
          (54, "6–8 Feb", "Lunar New Year · Ramadan (exp.)", 2, "end")]
    ly = {1: 44, 2: 14, -1: 102, -2: 130}
    g = ('<linearGradient id="tlg" x1="0" y1="0" x2="1" y2="1">' + "".join(f'<stop offset="{o}%" stop-color="{c}"/>' for c, o in
         [("#A88329", 0), ("#C09934", 17), ("#DEC163", 33), ("#F7E590", 50), ("#DEC161", 67), ("#C29B36", 83), ("#A88228", 100)]) + "</linearGradient>")
    out = [f'<defs>{g}</defs>', f'<line x1="{x0}" y1="{axis}" x2="{x1}" y2="{axis}" stroke="#1b2333" stroke-width="1.4"/>']
    for m, lab in ((18, "JAN"), (49, "FEB")):
        x = x0 + (x1 - x0) * m / days
        out.append(f'<text x="{x - 8}" y="{axis+14}" font-family="IBM Plex Mono" font-size="7.5" fill="#5d6577" letter-spacing="1.5" text-anchor="end">{lab}</text>')
    for e_ in ev:
        d, date, label, lv = e_[:4]
        x = x0 + (x1 - x0) * d / days
        y = ly[lv]
        anchor = e_[4] if len(e_) > 4 else ("end" if x > 560 else "start")
        dx = -4 if anchor == "end" else 4
        y_end = y + 14 if lv > 0 else y - 11
        out.append(f'<line x1="{x:.1f}" y1="{axis}" x2="{x:.1f}" y2="{y_end}" stroke="#c9b98f" stroke-width=".8"/>')
        out.append(f'<circle cx="{x:.1f}" cy="{axis}" r="5" fill="url(#tlg)" stroke="#1b2333" stroke-width=".8"/>')
        out.append(f'<text x="{x+dx:.1f}" y="{y}" text-anchor="{anchor}" font-family="IBM Plex Mono" font-weight="600" font-size="8.4" fill="#8a6514">{date}</text>')
        out.append(f'<text x="{x+dx:.1f}" y="{y+11}" text-anchor="{anchor}" font-family="Inter" font-size="8.6" fill="#1b2333">{label}</text>')
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="display:block;overflow:visible">{"".join(out)}</svg>'


# ------------------------------------------------------------------ geopolitics & policy
p_geo = {"section": "Geopolitics & trade policy", "title": "Geopolitics & trade policy", "label": "Iran's Israel-call ban · January", "blocks": [
    {"k": "grid", "cols": "1.15fr 1fr", "gap": "8mm", "columns": [[
        {"k": "lead", "kicker": "Tehran and Jerusalem", "head": "From 1 January, an Israeli port call could cost a ship the Strait of Hormuz",
         "deck": "Iran says ships that call at Israel will be barred from Hormuz for two years. The same week, Israel changed government.",
         "text": [
             "Iran's Persian Gulf Strait Authority, the body Tehran set up in May to issue Hormuz transit permits, announced that from 1 January any vessel of any flag that calls at an Israeli port will be barred from the strait for 24 months, Marine Insight reports. The existing ban on ships linked to Israel by cargo, ownership or charter stays. It has not said how it would identify such ships or enforce the rule; Israel and the US had not commented. Tehran says the strait “stays shut” until the US lifts its blockade and sanctions, EnterpriseAM reports.",
             "In Israel, the Knesset voted 58–50 on 10 December to install a government led by former army chief Gadi Eisenkot, ending Benjamin Netanyahu's premiership, EnterpriseAM reports. Egypt's foreign minister used his first call with the new foreign minister, Yair Lapid, to press for aid access to Gaza and early reconstruction.",
         ], "src": ["mi_pgsa", "eam_shut", "eam_cal"],
         "why": "This is an East Med issue: many feeders and tankers call Port Said, Damietta, Alexandria, Haifa and Ashdod on the same rotation. If owners split Israel-calling ships from Gulf-trading ones, space on mixed services could tighten. Ask carriers now whether the ships on your Egypt–Gulf services call Israel. Gaza reconstruction, if it starts, would run through Egyptian ports and roads."},
    ], [
        {"k": "table", "caption": "Policy tracker · as of 14 December", "head": ["Issue", "Status", "Next date"],
         "rows": [
             {"cells": ["Iran: Hormuz ban on ships calling at Israel", "Announced; enforcement unclear", "1 Jan 2027"], "src": ["mi_pgsa"]},
             {"cells": ["US “overcapacity” tariffs (14 + Mexico)", "Proposed; Mexico found 11 Dec", "5 Jan / 25 Jan"], "src": ["fr_301_cn", "ustr_mex"]},
             {"cells": ["US port fees on Chinese ships", "Suspended; no extension found", "9 Jan 2027"], "src": ["fr_portfee", "fr_list"]},
             {"cells": ["China's countermeasures on US goods", "Suspended; no change verified", "10 Jan 2027"], "src": ["gc_truce"]},
             {"cells": ["EU ban on Russian LNG (long-term contracts)", "Takes effect", "1 Jan 2027"], "src": ["gc_yamal"]},
             {"cells": ["EU CBAM in Norway & Iceland", "Agreed; platform signed 7 Dec", "1 Jan / 1 Feb"], "src": ["taxud_no"]},
             {"cells": ["EU carbon-market (ETS) reform", "No deal; Parliament vote delayed", "Jan–Feb 2027"], "src": ["eam_sk", "hsn_ets"]},
             {"cells": ["US export controls on Syria", "Eased for most goods", "in force 8 Dec"], "src": ["fr_syria"]},
         ]},
        {"k": "panel", "kicker": "Washington", "title": "Mexico joins the tariff list", "blocks": [
            P("USTR found on 11 December that Mexico's “structural excess capacity” burdens US commerce, the 15th such finding, and will propose action “at a future date”. Ambassador Greer wrote that there is “significant space” to settle the issues by negotiation. US container imports hit a record 2.41m TEU in October as retailers front-load. A Federal Register search to 14 December found no change to the 14 published proposals and no notice naming Egypt.", ["ustr_mex", "ustr_oped", "gc_nrf", "fr_list"]),
        ]},
    ]]},
    {"k": "rule"},
    {"k": "kicker", "text": "Eight weeks of deadlines · key dates from this issue"},
    {"k": "html", "html": timeline()},
    {"k": "p", "text": "Sources: Container News, EnterpriseAM, Marine Insight, gCaptain, Federal Register, The Loadstar, Air Cargo News (pp. 14–15).", "src": ["cn_msc_fak", "eam_imf", "eam_gas", "eam_cal", "mi_pgsa", "gc_yamal", "ls_cbp", "fr_portfee", "gc_truce", "fr_301_cn", "acn_2027"], "cls": "srcline"},
]}

# ------------------------------------------------------------------ war, sanctions & trade rules
p_war = {"section": "Geopolitics & trade policy", "title": "War, sanctions & trade rules", "label": "Geopolitics · continued", "blocks": [
    {"k": "grid", "cols": "1fr 1.15fr", "gap": "9mm", "style": "margin-bottom:3mm", "columns": [[
        {"k": "chart", "type": "hbar", "width_mm": 72, "max": 110, "suffix": "%", "dp": 0,
         "sub": "Goldman Sachs · % of 2025 average", "title": "Gulf energy exports recover",
         "legend": [["spot", "November"], ["gold", "December (forecast)"]],
         "rows": [["Crude · Nov", 93, "spot"], ["Crude · Dec", 98, "gold"], ["Products · Nov", 54, "spot"], ["Products · Dec", 62, "gold"],
                  ["LNG · Nov", 47, "spot"], ["LNG · Dec", 57, "gold"]],
         "note": "Goldman's note of 11 December, via Bloomberg. It warns strikes on export facilities could reduce exports.", "src": ["gc_goldman"]},
    ], [
        {"k": "kicker", "text": "The week in six numbers"},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "2.5m b/d", "label": "IEA's 2027 oil surplus, cut from 3.8m", "asof": "IEA via Reuters, 11 Dec", "src": ["gc_iea"]},
            {"value": "< $85", "label": "Brent on 11 December, lowest since August", "dir": "down", "asof": "Reuters", "src": ["gc_iea"]},
            {"value": "82", "label": "ships Russia claims to have struck since early November", "asof": "Gerasimov, via Splash", "src": ["splash_82"]},
            {"value": "~46", "label": "LNG carriers via Suez to move Yamal cargoes to Asia", "asof": "analysis via gCaptain", "src": ["gc_yamal"]},
            {"value": "~4,500", "label": "ships through Hormuz under US protection, period not given", "asof": "CENTCOM, 9 Dec", "src": ["gc_centcom"]},
            {"value": "166", "label": "ships turned back by the US blockade since July; 7 disabled", "asof": "CENTCOM", "src": ["gc_centcom"]},
        ]},
    ]]},
    {"k": "flow", "n": 2, "blocks": [
        brief("Washington", "More transits, no more escorts", "US Energy Secretary Chris Wright confirmed the US wants more tankers through Hormuz: “It does take more ships.” Treasury Secretary Bessent said “Iran has no oil on the water” as Treasury sanctioned a network it says tried to break the blockade, and blocked two tankers. A day earlier OFAC removed eight tankers from its list in an administrative review.", ["gc_wright", "gc_bessent", "gc_delist"],
              "The list moves both ways: re-screen ships and counterparties on every Gulf fixture, not just new ones."),
        brief("Red Sea", "Saudi ports in the line of fire", "The Saudi-led coalition said a Houthi ballistic missile hit the marine pier at Farasan port on 5 December, with limited damage, and announced a “decisive military response”. A projectile damaged Riyadh's Kingdom Tower on 9 December, injuring 13, Reuters reports. We found no report of damage at Jeddah, or of a carrier suspending Jeddah calls.", ["an_farasan", "zw_kingdom"],
              "A confirmed hit on a Saudi Red Sea port makes the threat to Jeddah, Sokhna's main relay partner, more concrete. Keep war-risk clauses and a Port Said alternative."),
        brief("Black Sea", "Russia threatens to take the sea war “global”", "Russia's chief of general staff claimed strikes on 82 ships and 156 Ukrainian port targets since early November, and President Putin threatened retaliation against shipping “as far away as the Far East”, Splash reports; both are claims by a party to the conflict.", ["splash_82", "splash_putin"],
              "Black Sea war-risk cover for wheat and steel will stay expensive and patchy."),
        brief("Energy", "The EU's Russian LNG ban starts on 1 January", "Yamal LNG delivered its 200th EU cargo of the year on 8 December. From January, keeping winter volumes moving to Asia could need about 46 conventional carriers via Suez or 61 via the Cape, an analysis cited by gCaptain estimates.", ["gc_yamal"],
              "More winter LNG transits through Suez would bring business, and sanctions checks, to Egyptian agents."),
        brief("Rules", "Syria opens; the EU's carbon reform stalls", "The US moved Syria to a lighter export-control group from 8 December: most ordinary goods with US content no longer need a licence. EU states failed to agree the ETS reform after Italy, Romania and Greece objected, EnterpriseAM reports citing the FT; Parliament's vote slipped to January or February.", ["fr_syria", "eam_sk", "hsn_ets", "taxud_no"],
              "Syria-bound cargo via Damietta, which ONE will feed from February, needs fewer US licences, but sanctions screening still applies."),
    ]},
]}
