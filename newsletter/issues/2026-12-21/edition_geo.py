"""Voyage 006 · geopolitics & policy pages. Imported by edition_content.py.
Every figure is from research/research_geopolitics.md (pages fetched 14–22 Dec 2026, Federal Register to 22 Dec).
A few earlier pages are cited only for rules still in force (marked in the source dates)."""
from part_ocean_air import P, brief

GC = "gCaptain"
FR = "Federal Register"
EAM = "EnterpriseAM"
MI = "Marine Insight"
TX = "European Commission, DG TAXUD"

SOURCES = {
    # ---------------- Iran, Hormuz, Gulf
    "imo_me": ("IMO", "Middle East: highlighted (confirmed) incidents, as at 21 December", "fetched 22 Dec 2026", "https://www.imo.org/en/mediacentre/hottopics/pages/middle-east-highlighted-incidents.aspx"),
    "gc_high": (GC, "Gulf Shipping Attacks Reach Wartime High", "18 Dec 2026", "https://gcaptain.com/gulf-shipping-attacks-reach-wartime-high/"),
    "gc_three": (GC, "Three More Ships Attacked as Gulf Shipping Security Crisis Deepens", "21 Dec 2026", "https://gcaptain.com/three-more-ships-attacked-as-gulf-shipping-security-crisis-deepens/"),
    "mi_blockade": (MI, "US Forces Divert 174 Commercial Ships And Disable 7 During Blockade Of Iran", "21 Dec 2026", "https://www.marineinsight.com/us-blockade-iran-174-ships-diverted/"),
    "gc_insure": (GC + " / Bloomberg", "Hormuz War Insurance Costs Rise After Latest Wave of Attacks", "18 Dec 2026", "https://gcaptain.com/hormuz-war-insurance-costs-rise-after-latest-wave-of-attacks/"),
    "gc_basra": (GC + " / Reuters", "Two Oil Tankers Struck By Drone At Iraq's Basra Ports", "20 Dec 2026", "https://gcaptain.com/two-oil-tankers-struck-by-drone-at-iraqs-basra-ports/"),
    "gc_qatar": (GC + " / Bloomberg", "Qatar Appears to Resume Nearly All Operable LNG Production Units", "15 Dec 2026", "https://gcaptain.com/qatar-appears-to-resume-nearly-all-operable-lng-production-units/"),
    "eam_mp18": (EAM + " MENA+", "Doha pushes for a comprehensive US-Iran deal even as Iran denies serious talks and tanker attacks mount", "18 Dec 2026", "https://enterpriseam.com/menaplus/2026/12/18/doha-pushes-for-a-comprehensive-us-iran-deal-even-as-iran-denies-serious-talks-and-tanker-attacks-mount/"),
    "eam_mp16": (EAM + " MENA+", "G20 closes as UN Secretary General vote draws near (incl. Iran's strike orders)", "16 Dec 2026", "https://enterpriseam.com/menaplus/2026/12/16/g20-closes-as-un-secretary-general-vote-draws-near/"),
    "mi_pgsa": (MI, "Iran Announces 24-Month Hormuz Ban On Ships Calling At Israeli Ports From January 2027 · still in force", "12 Dec 2026", "https://www.marineinsight.com/hormuz-ban-israeli-ports/"),
    "gc_babylon": (GC + " / Reuters", "US Treasury Lifts Sanctions On Six Companies And Nine Tankers", "19 Dec 2026", "https://gcaptain.com/us-treasury-lifts-sanctions-on-six-companies-and-nine-tankers/"),
    "gc_unlock": (GC + " / Bloomberg", "US and Mideast Oil States Discuss Unlocking Sanctioned Tankers", "16 Dec 2026", "https://gcaptain.com/us-and-mideast-oil-states-discuss-unlocking-sanctioned-tankers/"),
    "eam_nbe": (EAM, "NBE takes over Banque Misr's UAE branches a month after FinCEN warning", "21 Dec 2026", "https://enterpriseam.com/egypt/2026/12/21/nbe-takes-over-banque-misrs-uae-branches-a-month-after-fincen-warning/"),
    "eam_22": (EAM, "Edition of 22 December (Sisi–Eisenkot call; Gaza police; CBAM default values)", "22 Dec 2026", "https://enterpriseam.com/egypt/2026/12/22/735410/"),
    # ---------------- Red Sea
    "gc_lilac": (GC, "Tanker Sinks After Attack Off Djibouti, Multiple Casualties Reported", "16 Dec 2026", "https://gcaptain.com/tanker-sinks-after-attack-off-djibouti-multiple-casualties-reported/"),
    "mi_jeddah": (MI, "Ships Waiting Off Jeddah Port In Saudi Arabia Fall By About 40% After Houthi Threats", "18 Dec 2026", "https://www.marineinsight.com/jeddah-anchorage-ships-fall-houthi-threats/"),
    "gc_rasisa": (GC + " / Reuters", "Yemen's Houthis Threaten Saudi Ports After Ras Isa Operation", "19 Dec 2026", "https://gcaptain.com/yemens-houthis-threaten-saudi-ports-after-ras-isa-operation/"),
    # ---------------- diplomacy
    # ---------------- United States
    "fr_mex": (FR + " (USTR)", "Notice of Determination in the Section 301 Investigation of Mexico (91 FR 83074)", "16 Dec 2026", "https://www.federalregister.gov/documents/2026/12/16/2026-25558/notice-of-determination-in-the-section-301-investigation-of-acts-policies-and-practices-of-mexico"),
    "fr_batt": (FR + " (BIS)", "Request for Public Comments on Section 232 Investigation of Imports of Batteries and Their Derivatives", "16 Dec 2026", "https://www.federalregister.gov/documents/2026/12/16/2026-25552/notice-of-request-for-public-comments-on-section-232-national-security-investigation-of-imports-of"),
    "ustr_india": ("USTR", "Ambassador Greer Issues Statement on the U.S.-India Bilateral Trade Agreement", "14 Dec 2026", "https://ustr.gov/about/policy-offices/press-office/press-releases/2026/december/ambassador-greer-issues-statement-us-india-bilateral-trade-agreement"),
    "ustr_g20": ("USTR", "President Trump Delivers Lasting Wins for American Farmers, Workers and Businesses at the G20 Leaders' Summit", "16 Dec 2026", "https://ustr.gov/about/policy-offices/press-office/press-releases/2026/december/president-trump-delivers-lasting-wins-american-farmers-workers-and-businesses-g20-leaders-summit"),
    "fr_list": (FR, "Agency document search, 14–22 Dec: no extension of the China ship-fee pause or exclusions; no notice naming Egypt", "searched 22 Dec 2026", "https://www.federalregister.gov/api/v1/documents.json"),
    "fr_301_cn": (FR + " (USTR)", "Section 301 structural excess capacity: proposed action, China (91 FR 78284) · in force", "3 Dec 2026", "https://www.federalregister.gov/documents/2026/12/03/2026-24549/notice-of-determination-and-request-for-comments-concerning-proposed-action-in-the-section-301"),
    "fr_portfee": (FR + " (USTR)", "Section 301 maritime action: fee suspension to 9 Jan (91 FR 72608) · rule still in force", "10 Nov 2026", "https://www.federalregister.gov/documents/2026/11/10/2026-22867/notice-of-modification-of-section-301-action-chinas-targeting-of-the-maritime-logistics-and"),
    "gc_truce": (GC + " / Reuters", "China Extends US Trade Truce by Two Months · still in force", "9 Nov 2026", "https://gcaptain.com/china-extends-us-trade-truce-by-two-months/"),
    # ---------------- EU, Russia
    "taxud_tpl": (TX, "CBAM Operator's Emissions Report template is now available", "18 Dec 2026", "https://taxation-customs.ec.europa.eu/news/cbam-operators-emissions-report-template-now-available-2026-12-18_en"),
    "eam_scrap": (EAM, "EU clears us to keep importing its iron and steel scrap after its May 2027 waste export ban, but not non-ferrous metals", "17 Dec 2026", "https://enterpriseam.com/egypt/2026/12/17/eu-clears-us-to-keep-importing-its-iron-and-steel-scrap-after-its-may-2027-waste-export-ban-but-not-non-ferrous-metals/"),
    "gc_lngban": (GC + " / Bloomberg", "Europe to Cut Off No. 2 LNG Supplier Russia in Middle of Winter", "18 Dec 2026", "https://gcaptain.com/europe-to-cut-off-no-2-lng-supplier-russia-in-middle-of-winter/"),
    "gc_relist": (GC, "EU Reimposes Sanctions on Three LNG Tankers After Russian Gas Deliveries", "17 Dec 2026", "https://gcaptain.com/eu-reimposes-sanctions-on-three-lng-tankers-after-russian-gas-deliveries/"),
    "gc_skytruth": (GC, "Satellite Tracking Exposes Hundreds of Tankers Hiding Their True Locations", "15 Dec 2026", "https://gcaptain.com/satellite-images-expose-hundreds-of-tankers-hiding-their-true-locations/"),
    "mi_sulina": (MI, "Romania Blames Russia After Drone Strikes Hit 3 Merchant Ships Near Danube Mouth", "21 Dec 2026", "https://www.marineinsight.com/romania-russia-drone-strikes-merchant-ships-danube/"),
    "gc_sulina": (GC + " / Reuters", "Search For Missing Captain Continues After Black Sea Drone Strikes", "19 Dec 2026", "https://gcaptain.com/search-for-missing-captain-continues-after-black-sea-drone-strikes/"),
    "gc_rusoil": (GC + " / Bloomberg", "Refinery Attacks Push Russia's Oil Output to 23-Year Low", "21 Dec 2026", "https://gcaptain.com/refinery-attacks-push-russias-oil-output-to-23-year-low/"),
}

# Timeline events are set in edition_content.py (they draw on every desk).
TIMELINE_EVENTS = []
TIMELINE_DAYS = 56  # 21 Dec -> 15 Feb
TIMELINE_MONTHS = ((11, "JAN"), (42, "FEB"))


def timeline():
    W, H = 680, 150
    x0, x1, axis = 20, 655, 76
    days = TIMELINE_DAYS
    ly = {1: 44, 2: 14, -1: 102, -2: 130}
    g = ('<linearGradient id="tlg" x1="0" y1="0" x2="1" y2="1">' + "".join(f'<stop offset="{o}%" stop-color="{c}"/>' for c, o in
         [("#A88329", 0), ("#C09934", 17), ("#DEC163", 33), ("#F7E590", 50), ("#DEC161", 67), ("#C29B36", 83), ("#A88228", 100)]) + "</linearGradient>")
    out = [f'<defs>{g}</defs>', f'<line x1="{x0}" y1="{axis}" x2="{x1}" y2="{axis}" stroke="#1b2333" stroke-width="1.4"/>']
    for m, lab in TIMELINE_MONTHS:
        x = x0 + (x1 - x0) * m / days
        out.append(f'<text x="{x - 8}" y="{axis+14}" font-family="IBM Plex Mono" font-size="7.5" fill="#5d6577" letter-spacing="1.5" text-anchor="end">{lab}</text>')
    for e_ in TIMELINE_EVENTS:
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
def make_p_geo(timeline_src):
    return {"section": "Geopolitics & trade policy", "title": "Geopolitics & trade policy", "label": "No deal in the Gulf · January's rules", "blocks": [
        {"k": "grid", "cols": "1.15fr 1fr", "gap": "8mm", "columns": [[
            {"k": "lead", "kicker": "Washington, Tehran and Doha", "head": "Talks without negotiations, and a blockade that both sides are tightening",
             "deck": "Qatar is mediating, Iran denies “serious negotiations”, and Tehran says it has ordered strikes on US ships that come too close. Iran's rule on ships that call at Israel still starts on 1 January.",
             "text": [
                 "US Central Command said on 20 December that its forces have turned back 174 commercial ships and disabled seven trying to break the blockade of Iran, and let 122 through on humanitarian grounds, Marine Insight reports. Secretary of State Marco Rubio said energy shipments through Hormuz are about 80% restored. Iran's security council secretary Mohsen Rezaei told state television on 14 December that Tehran had issued its first orders to strike US ships that come within an unspecified distance, Reuters reported via EnterpriseAM.",
                 "Qatar's prime minister said on 17 December that Doha is still mediating towards a “comprehensive deal”. Iran's foreign minister said messages have been exchanged but there are no “serious negotiations”. We found no new statement on Iran's rule that ships calling at Israeli ports lose Hormuz access for 24 months from 1 January: it stands as announced. President Sisi held his first call with Israel's new prime minister, Gadi Eisenkot, and Gaza's new police recruits will train in Egypt.",
             ], "src": ["mi_blockade", "eam_mp16", "eam_mp18", "mi_pgsa", "eam_22"],
             "why": "Plan the first quarter on no ceasefire. Ask carriers now whether the ships on your Egypt–Gulf services call Israel, because the 1 January rule has not been withdrawn. Gaza stabilisation is being organised from Egypt: aid and reconstruction cargo, when it comes, will move through Sinai, El Arish and Port Said."},
        ], [
            {"k": "table", "caption": "Policy tracker · as of 22 December", "head": ["Issue", "Status", "Next date"],
             "rows": [
                 {"cells": ["Iran: Hormuz ban on ships calling at Israel", "Announced; no update found", "1 Jan 2027"], "src": ["mi_pgsa"]},
                 {"cells": ["EU ban on all Russian LNG", "Takes effect", "1 Jan 2027"], "src": ["gc_lngban"]},
                 {"cells": ["EU CBAM: Egyptian iron and steel defaults", "Revised; mark-up doubles to 20%", "1 Jan / 1 Feb"], "src": ["eam_22"]},
                 {"cells": ["US “overcapacity” tariffs (14 + Mexico)", "Mexico finding published 16 Dec", "5 Jan / 25 Jan"], "src": ["fr_301_cn", "fr_mex"]},
                 {"cells": ["US Section 232 probe: batteries", "Comments open", "6 Jan 2027"], "src": ["fr_batt"]},
                 {"cells": ["US port fees on Chinese ships", "Suspended; no extension found", "9 Jan 2027"], "src": ["fr_portfee", "fr_list"]},
                 {"cells": ["China's countermeasures on US goods", "Suspended; no change verified", "10 Jan 2027"], "src": ["gc_truce"]},
                 {"cells": ["EU waste-export ban", "Egypt cleared for ferrous scrap only", "21 May 2027"], "src": ["eam_scrap"]},
             ]},
            {"k": "panel", "kicker": "Washington", "title": "Deals for India and Vietnam; no paper yet for ships", "blocks": [
                P("At the G20 summit on 14–15 December, USTR says the US concluded trade deals with India, which committed to buy $500bn of US goods over five years, and with Vietnam. Presidents Trump and Xi met for the fourth time this year. But a Federal Register search to 22 December found no extension of the pause on US port fees for Chinese ships, which ends on 9 January, and no notice naming Egypt.", ["ustr_india", "ustr_g20", "fr_list"]),
            ]},
        ]]},
        {"k": "rule"},
        {"k": "kicker", "text": "Eight weeks of deadlines · key dates from this issue"},
        {"k": "html", "html": timeline()},
        {"k": "p", "text": "Sources: EnterpriseAM, Marine Insight, gCaptain, Federal Register, The Loadstar, Air Cargo News and others (pp. 14–15).", "src": timeline_src, "cls": "srcline"},
    ]}


# ------------------------------------------------------------------ war, sanctions & trade rules
p_war = {"section": "Geopolitics & trade policy", "title": "War, sanctions & trade rules", "label": "Geopolitics · continued", "blocks": [
    {"k": "grid", "cols": "1fr 1.15fr", "gap": "9mm", "style": "margin-bottom:3mm", "columns": [[
        {"k": "chart", "type": "hbar", "width_mm": 72, "max": 18, "dp": 0,
         "sub": "Orbital Risk Intelligence · ships struck in four days", "title": "The Gulf's worst four days",
         "rows": [["1–4 March", 12, "spot"], ["10–13 October", 11, "spot"], ["13–16 December", 14, "gold"]],
         "note": "Orbital's counts, via gCaptain. Seven ships were struck on 16 December alone, the most in one day this year. Orbital attributes the attacks to Iran; UKMTO names no attacker.", "src": ["gc_high"]},
    ], [
        {"k": "kicker", "text": "The week in six numbers"},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "~7%", "label": "of hull value: Hormuz war-risk premium, from about 5%", "dir": "up", "asof": "McGill via Bloomberg, 18 Dec", "src": ["gc_insure"]},
            {"value": "174", "label": "ships turned back by the US blockade; 7 disabled", "asof": "CENTCOM, 20 Dec", "src": ["mi_blockade"]},
            {"value": "~23m b/d", "label": "Middle East oil shipments, early December, near pre-war", "asof": "Kpler via Bloomberg", "src": ["gc_insure"]},
            {"value": "11 of 12", "label": "operable Qatari LNG trains active on 14 December", "asof": "Bloomberg satellite analysis", "src": ["gc_qatar"]},
            {"value": "245", "label": "tankers found broadcasting false positions, Jan 2025–Mar 2026", "asof": "SkyTruth via gCaptain", "src": ["gc_skytruth"]},
            {"value": "8.48m b/d", "label": "Russian crude output in November, lowest since 2003", "asof": "Bloomberg, 21 Dec", "src": ["gc_rusoil"]},
        ]},
    ]]},
    {"k": "flow", "n": 2, "blocks": [
        brief("Insurance", "War-risk cover costs more, and Basra joins the list", "War-risk premiums for a Hormuz transit have risen to about 7% of a ship's value from about 5%, broker McGill and Partners told Bloomberg; the wartime peak was 10%. Drones hit tankers loading near Basra on 15, 16 and 20 December, Iraqi officials told Reuters; Iraq did not name an attacker.", ["gc_insure", "gc_basra", "eam_mp18"],
              "Charterers pass premiums on. Expect dearer delivered Gulf and Iraqi crude, products and LNG in January."),
        brief("Sanctions", "Lists move both ways, and reach Egyptian banks", "The US lifted sanctions on nine tankers and six companies on 18 December, after eight tankers a week earlier, and is studying how sanctioned tankers could be sold back into legitimate trade, Bloomberg reports. The National Bank of Egypt has taken over Banque Misr's five UAE branches, which the US Treasury had proposed cutting off from dollar clearing over alleged Iran links.", ["gc_babylon", "gc_unlock", "eam_nbe"],
              "Screen ships per fixture, not per quarter. If you pay through Gulf branches, check the correspondent route."),
        brief("Black Sea", "Drones hit three ships at the Danube mouth", "Drones struck a tanker, a cargo ship and a container ship near Romania's Sulina channel on 18 December; the tanker's Turkish master was killed. Romania's president blamed Russia, which denies targeting NATO countries. About 18 ships have been struck off Romania and Bulgaria since October.", ["mi_sulina", "gc_sulina"],
              "This is the shuttle route behind Egypt's wheat imports. Black Sea war-risk cover and grain freight stay elevated."),
        brief("Energy", "The EU's Russian LNG ban starts on 1 January", "Russian LNG still meets about 7% of EU gas needs, Bloomberg reports, and the ban now covers long-term contracts too. The EU has re-listed three LNG carriers, barred from its ports since 18 December.", ["gc_lngban", "gc_relist"],
              "Russian LNG rerouted to Asia may transit Suez: agents and bunker suppliers should screen every call."),
        brief("EU rules", "New carbon values for Egyptian steel", "The Commission has revised its CBAM default values for iron and steel from Egypt, applying from 1 January, EnterpriseAM reports; the mark-up on defaults doubles to 20% in 2027. The template for producers to report actual emissions was published on 18 December. Egypt may keep importing EU ferrous scrap after May 2027, but not copper or aluminium scrap.", ["eam_22", "taxud_tpl", "eam_scrap"],
              "Steel exporters: agree with EU buyers now who files actual emissions data, or pay on defaults."),
    ]},
]}
