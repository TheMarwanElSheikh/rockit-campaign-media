"""Voyage 007 · geopolitics & policy pages. Imported by edition_content.py.
Every figure is from research/research_geopolitics.md (pages fetched 22–27 Dec 2026, Federal Register listings to 29 Dec).
A few earlier pages are cited only for rules still in force (marked in the source dates)."""
from part_ocean_air import P, brief

GC = "gCaptain"
FR = "Federal Register"
EAM = "EnterpriseAM"
MI = "Marine Insight"
HSN = "Hellenic Shipping News"
TX = "European Commission, DG TAXUD"

SOURCES = {
    # ---------------- Iran, Hormuz, Gulf
    "imo_me": ("IMO", "Middle East: highlighted (confirmed) incidents, as at 26 December", "fetched 27 Dec 2026", "https://www.imo.org/en/mediacentre/hottopics/pages/middle-east-highlighted-incidents.aspx"),
    "hsn_record": (HSN + " / BBC", "Hormuz ship attacks reach new weekly record", "23 Dec 2026", "https://www.hellenicshippingnews.com/hormuz-ship-attacks-reach-new-weekly-record/"),
    "gc_ablaze": (GC, "LNG Tanker Set Ablaze as Fresh Attacks Rock Middle East Shipping", "22 Dec 2026", "https://gcaptain.com/lng-tanker-set-ablaze-as-fresh-attacks-rock-middle-east-shipping/"),
    "gc_oman": (GC + " / Reuters", "Two Tankers Attacked Off Oman, UKMTO Says", "24 Dec 2026", "https://gcaptain.com/two-tankers-attacked-off-oman-ukmto-says/"),
    "gc_twolng": (GC + " / Bloomberg", "Two LNG Tanker Attacks Near Hormuz Jolt European Gas Market", "23 Dec 2026", "https://gcaptain.com/two-lng-tanker-attacks-near-hormuz-jolt-european-gas-market/"),
    "gc_lngfleet": (GC + " / Bloomberg", "Mideast LNG Export Recovery Hinges on Aging and Vulnerable Fleet", "23 Dec 2026", "https://gcaptain.com/mideast-lng-export-recovery-hinges-on-aging-and-vulnerable-fleet/"),
    "mi_iraq": (MI, "Iraq Suffers Over $700 Million In Damage Following Attacks On Oil Tankers", "26 Dec 2026", "https://www.marineinsight.com/iraq-700-million-damage-tanker-attacks/"),
    "mi_basra3": (MI, "3 Oil Tankers Hit By Drones Off Iraq's Basra Port In A Single Day", "24 Dec 2026", "https://www.marineinsight.com/oil-tankers-drone-attacks-basra-iraq/"),
    "gc_eighth": (GC, "U.S. Forces Disable Panama-Flagged Ship in Eighth Blockade Enforcement Strike Since July", "22 Dec 2026", "https://gcaptain.com/u-s-forces-disable-panama-flagged-ship-in-eighth-blockade-enforcement-strike-since-july/"),
    "eam_trump": (EAM + " MENA+", "Trump says no 'immediate plan' for fresh Iran strikes, agrees with Eisenkot on Gaza + Syria plans", "23 Dec 2026", "https://enterpriseam.com/menaplus/2026/12/23/trump-says-no-immediate-plan-for-fresh-iran-strikes-agrees-with-eisenkot-on-gaza-syria-plans/"),
    "hsn_oil": (HSN + " / Investing.com", "Oil snaps five-day rally as Trump says no immediate plan to attack Iran", "23 Dec 2026", "https://www.hellenicshippingnews.com/oil-snaps-five-day-rally-as-trump-says-no-immediate-plan-to-attack-iran/"),
    "hsn_irgc": (HSN + " / Press TV", "Four oil tankers ablaze in Strait of Hormuz for illegal crude oil transfer: IRGC", "23 Dec 2026", "https://www.hellenicshippingnews.com/four-oil-tankers-ablaze-in-strait-of-hormuz-for-illegal-crude-oil-transfer-irgc/"),
    "mi_pgsa": (MI, "Iran Announces 24-Month Hormuz Ban On Ships Calling At Israeli Ports From January 2027 · still in force", "12 Dec 2026", "https://www.marineinsight.com/hormuz-ban-israeli-ports/"),
    # ---------------- Red Sea, East Med
    "mi_jazan": (MI, "Projectile Strike On Saudi Arabia's Jazan Port Pier Kills Filipino Worker And Injures 2 Others", "22 Dec 2026", "https://www.marineinsight.com/jazan-port-pier-projectile-strike-worker-killed/"),
    # ---------------- United States
    "hsn_anth": (HSN + " / S&P Global Platts", "US to impose 100% tariff on anthracite coal imports", "24 Dec 2026", "https://www.hellenicshippingnews.com/us-to-impose-100-tariff-on-anthracite-coal-imports/"),
    "fr_cosco": (FR + " (FMC)", "COSCO Shipping Lines Co., Ltd.: investigation for compliance with 46 U.S.C. 41102(c) and 41104(a) (91 FR 84660)", "22 Dec 2026", "https://www.federalregister.gov/documents/2026/12/22/2026-26062/cosco-shipping-lines-co-ltd-investigation-for-compliance-with-46-usc-41102c-and-41104a-under-the"),
    "fr_batt": (FR + " (BIS)", "Section 232 investigation of batteries: extension of comment period (public inspection, publication 29 Dec)", "filed 23 Dec 2026", "https://www.federalregister.gov/public-inspection/2026-26454/request-for-comments-section-232-national-security-investigation-of-imports-of-batteries-and-their"),
    "fr_list": (FR, "Agency document search, 22–29 Dec: no extension of the China ship-fee pause or exclusions; no notice naming Egypt", "searched 27 Dec 2026", "https://www.federalregister.gov/api/v1/documents.json"),
    "fr_301_cn": (FR + " (USTR)", "Section 301 structural excess capacity: proposed action, China (91 FR 78284) · in force", "3 Dec 2026", "https://www.federalregister.gov/documents/2026/12/03/2026-24549/notice-of-determination-and-request-for-comments-concerning-proposed-action-in-the-section-301"),
    "fr_portfee": (FR + " (USTR)", "Section 301 maritime action: fee suspension to 9 Jan (91 FR 72608) · rule still in force", "10 Nov 2026", "https://www.federalregister.gov/documents/2026/11/10/2026-22867/notice-of-modification-of-section-301-action-chinas-targeting-of-the-maritime-logistics-and"),
    "eam_morocco": (EAM, "Morocco moves to extend 28.13% anti-dumping duty on Egyptian blockboard for five more years", "23 Dec 2026", "https://enterpriseam.com/egypt/2026/12/23/morocco-moves-to-extend-28-13-anti-dumping-duty-on-egyptian-blockboard-for-five-more-years/"),
    # ---------------- EU, Russia, Black Sea
    "taxud_leg": (TX, "CBAM legislation and guidance (no December amendment or Egypt values listed)", "fetched 27 Dec 2026", "https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism/cbam-legislation-and-guidance_en"),
    "taxud_portal": (TX, "CBAM Transitional Declarant Portal closes on 4 January 2027", "22 Dec 2026", "https://taxation-customs.ec.europa.eu/news/cbam-transitional-declarant-portal-closes-4-january-2027-2026-12-22_en"),
    "taxud_price": (TX, "Price of CBAM certificates", "fetched 27 Dec 2026", "https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism/price-cbam-certificates_en"),
    "eam_22": (EAM, "Edition of 22 December (CBAM default values for Egyptian steel) · still in force", "22 Dec 2026", "https://enterpriseam.com/egypt/2026/12/22/735410/"),
    "hsn_22pkg": (HSN + " (P&I club notice)", "Sanctions – EU adopts 22nd Russia sanctions package", "23 Dec 2026", "https://www.hellenicshippingnews.com/sanctions-eu-adopts-22nd-russia-sanctions-package/"),
    "gc_euins": (GC, "EU Expands Shadow Fleet Crackdown With Russian Tanker Insurance Restrictions", "22 Dec 2026", "https://gcaptain.com/eu-expands-shadow-fleet-crackdown-with-russian-tanker-insurance-restrictions/"),
    "gc_lngrush": (GC + " / Bloomberg", "Russian LNG Rushes To Make It To EU Before Looming Import Ban", "26 Dec 2026", "https://gcaptain.com/russian-lng-rushes-to-make-it-to-eu-before-looming-import-ban/"),
    "hsn_wheat": (HSN + " / S&P Global Platts", "Global wheat trade braces for more Black Sea disruption", "22 Dec 2026", "https://www.hellenicshippingnews.com/global-wheat-trade-braces-for-more-black-sea-disruption/"),
    "eam_road": (EAM + " MENA+", "Iraq + Turkey to break ground on USD 17 bn Development Road in early 2027 after reaching financing agreement", "25 Dec 2026", "https://enterpriseam.com/menaplus/2026/12/25/iraq-turkey-to-break-ground-on-usd-17-bn-development-road-in-early-2027-after-reaching-financing-agreement/"),
}

# Timeline events are set in edition_content.py (they draw on every desk).
TIMELINE_EVENTS = []
TIMELINE_DAYS = 56  # 28 Dec -> 22 Feb
TIMELINE_MONTHS = ((4, "JAN"), (35, "FEB"))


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
def make_p_geo(timeline_src, tracker_extra=None):
    return {"section": "Geopolitics & trade policy", "title": "Geopolitics & trade policy", "label": "Iran's 1 January rule · no talks", "blocks": [
        {"k": "grid", "cols": "1.15fr 1fr", "gap": "8mm", "columns": [[
            {"k": "lead", "kicker": "Tehran and Washington", "head": "Iran's rule on Israeli port calls starts on Friday, with no word on how",
             "deck": "From 1 January, Iran says, a ship that calls at an Israeli port loses Hormuz passage for two years. We found no enforcement detail and no carrier response. Washington says it plans no new strikes; nobody is negotiating.",
             "text": [
                 "We found no new statement this week from Iran's strait authority on the rule it announced on 12 December, no detail of how it would identify Israeli port calls, and no carrier's reply. The only reference was a warning from the Revolutionary Guards' navy on 22 December that ships must not pass “without coordination with the Persian Gulf Strait Authority”, Iran's Press TV reported.",
                 "After meeting Israel's prime minister, Gadi Eisenkot, on 22–23 December, President Trump said the US has no “immediate plan” for new strikes on Iran, Bloomberg reported via EnterpriseAM; Brent fell 3.6% to $90.56 a barrel. No talks or truce were reported on any page we read. On 22 December a US aircraft disabled the bulk carrier *Ken G* in the Gulf of Oman, the eighth ship disabled under the blockade; US Central Command counts 175 turned back.",
             ], "src": ["mi_pgsa", "hsn_irgc", "eam_trump", "hsn_oil", "gc_eighth"],
             "why": "Owners whose ships call at both Israeli and Gulf ports have to choose a trade for each ship before Friday. For Egypt the exposure is East Med feeders that link Ashdod or Haifa with Port Said, Damietta or Alexandria: ask your carrier which ships are on your rotation in January."},
        ], [
            {"k": "table", "caption": "Policy tracker · as of 27 December", "head": ["Issue", "Status", "Next date"],
             "rows": [
                 {"cells": ["Iran: Hormuz ban on ships calling at Israel", "Announced; no enforcement detail", "1 Jan 2027"], "src": ["mi_pgsa"]},
                 {"cells": ["EU ban on all Russian LNG", "Takes effect", "1 Jan 2027"], "src": ["gc_lngrush"]},
                 {"cells": ["EU CBAM: Egyptian iron and steel defaults", "Adopted; values not yet published", "1 Jan / 4 Jan"], "src": ["eam_22", "taxud_leg"]},
                 {"cells": ["US “overcapacity” tariffs (14 + Mexico)", "No new notice", "5 Jan / 25 Jan"], "src": ["fr_301_cn", "fr_list"]},
                 {"cells": ["US–China truce; US port fees on Chinese ships", "Truce extended to 10 Jul; no fee notice yet", "9 Jan 2027"], "src": ["scd_truce", "fr_portfee", "fr_list"]},
                 {"cells": ["US Section 232: anthracite coal", "100% tariff proclaimed", "11 Jan 2027"], "src": ["hsn_anth"]},
                 {"cells": ["US Section 232 probe: batteries", "Comment period being extended", "after 6 Jan"], "src": ["fr_batt"]},
                 {"cells": ["EU ban on tankers with Russian P&I cover", "Adopted 17 Dec", "19 Mar 2027"], "src": ["hsn_22pkg"]},
             ] + (tracker_extra or [])},
            {"k": "panel", "kicker": "Washington", "title": "A truce extended by announcement, not yet on paper", "blocks": [
                P("The US Treasury Secretary said on 23 December that the US–China trade truce will run six more months, to 10 July 2027; both sides are to issue their own notices. The Federal Register listings to 29 December do not yet extend the pause on US port fees for Chinese-built and Chinese-operated ships, which is written to end on 9 January, and none names Egypt. The Federal Maritime Commission ordered COSCO to show cause in a compliance investigation. A 100% tariff on most anthracite coal starts on 11 January.", ["scd_truce", "fr_list", "fr_portfee", "fr_cosco", "hsn_anth"]),
            ]},
        ]]},
        {"k": "rule"},
        {"k": "kicker", "text": "Eight weeks of deadlines · key dates from this issue"},
        {"k": "html", "html": timeline()},
        {"k": "p", "text": "Sources: EnterpriseAM, Marine Insight, gCaptain, Federal Register, DG TAXUD, Container News and others (pp. 14–15).", "src": timeline_src, "cls": "srcline"},
    ]}


# ------------------------------------------------------------------ war, sanctions & trade rules
p_war = {"section": "Geopolitics & trade policy", "title": "War, sanctions & trade rules", "label": "Geopolitics · continued", "blocks": [
    {"k": "grid", "cols": "1fr 1.15fr", "gap": "9mm", "style": "margin-bottom:3mm", "columns": [[
        {"k": "chart", "type": "hbar", "width_mm": 72, "max": 230, "dp": 0,
         "sub": "IMO register · confirmed incidents, Hormuz and the Middle East", "title": "The count keeps climbing",
         "rows": [["3 Dec", 151, "spot"], ["11 Dec", 157, "spot"], ["21 Dec", 175, "spot"], ["26 Dec", 184, "gold"]],
         "note": "The IMO's own register, as read for Voyages 004 to 007. Seafarers killed: 26, 27, 30 and now 32. The IMO names no attacker.", "src": ["imo_me"]},
    ], [
        {"k": "kicker", "text": "The week in six numbers"},
        {"k": "tiles", "cols": 2, "items": [
            {"value": "13", "label": "ships attacked on 14–20 Dec, the most in any week of the war", "asof": "BBC Verify, from UKMTO reports", "src": ["hsn_record"]},
            {"value": ">$700m", "label": "damage from tanker attacks off Iraq, Baghdad's estimate", "asof": "Iraqi government, 24 Dec", "src": ["mi_iraq"]},
            {"value": "5", "label": "LNG carriers struck in December, of about 50 serving the Gulf", "asof": "Bloomberg, 23 Dec", "src": ["gc_lngfleet"]},
            {"value": "~11.7m b/d", "label": "oil through Hormuz, about 68% of the pre-war average", "asof": "Kpler via BBC", "src": ["hsn_record"]},
            {"value": "735", "label": "vessels on the EU's Russia sanctions list, after 74 more", "asof": "P&I club notice, 23 Dec", "src": ["hsn_22pkg"]},
            {"value": "$286.50", "label": "wheat per tonne landed in Egypt, up 16.5% since July", "dir": "up", "asof": "Platts, 11 Dec", "src": ["hsn_wheat"]},
        ]},
    ]]},
    {"k": "flow", "n": 2, "blocks": [
        brief("Iraq", "Baghdad counts the damage and goes to Tehran", "Three tankers were hit by drones south of Basra within about three hours on 23 December, Iraq's security media cell said. A government spokesperson put the damage above $700m and said Iraq would send a delegation to Tehran.", ["mi_basra3", "mi_iraq"],
              "The risk is now at the anchorage itself. Ask suppliers of Iraqi crude and fuel oil which waiting area a cargo will use."),
        brief("LNG", "Gas carriers become targets", "Two LNG carriers were hit on 22 December, one set on fire off Khor Fakkan; nobody was hurt. Bloomberg counts at least five struck this month, about one in ten of the ships that carry Gulf gas; repairs often take 100 days or more, Kpler says.", ["gc_ablaze", "gc_twolng", "gc_lngfleet"],
              "Egypt buys spot LNG in this market: each hit removes a ship for months and keeps industrial energy costs exposed."),
        brief("Sanctions", "From March, a tanker's insurer can bar it from EU services", "The EU's 22nd Russia package, adopted on 17 December, added 74 vessels. From 19 March 2027 its port, services and insurance bans also apply to any crude, product or LNG tanker with P&I cover from a Russian insurer, a P&I club notice says. The EU's ban on all Russian LNG starts on 1 January.", ["hsn_22pkg", "gc_euins", "gc_lngrush"],
              "Agents, bunker suppliers and terminals with EU owners or insurers: add “who is the P&I insurer?” to pre-arrival checks."),
        brief("Black Sea", "Cheap at the quay, dear in Alexandria", "We could verify neither a holiday truce at sea nor a new strike on a merchant ship this week. S&P Global expects the Black Sea's deep-sea ports to stay shut until July. Wheat landed in Egypt is up 16.5% since July while the price at Black Sea ports fell 23%; two Egyptian buyers told Platts they are holding off 2027 purchases.", ["hsn_wheat"],
              "Expect fewer, later Black Sea grain cargoes at Damietta and Alexandria, and more long-haul parcels from Australia and Argentina."),
        brief("EU rules", "Egyptian steel starts January without its carbon number", "The Commission's revised CBAM default values for Egyptian iron and steel are due to apply from 1 January, but they were not on its customs legislation page on 27 December. The transitional portal closes on 4 January, when the fourth-quarter certificate price is also due; the third-quarter price was €82.32.", ["eam_22", "taxud_leg", "taxud_portal", "taxud_price"],
              "Quote on the mill's verified emissions where you can, and write contracts so the carbon cost adjusts when the values appear."),
    ]},
]}
