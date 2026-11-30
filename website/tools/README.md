# rockit-transport.com tools

The seven tools on rockit-transport.com are Wix Studio **Embed HTML** elements. Wix serves each one as an iframe from
`https://www-rockit-transport-com.filesusr.com/html/<file>.html`. The Wix REST API cannot edit these elements, and
until 30 Nov 2026 there was no copy of their code anywhere else.

| Page | Embed file | Copy here |
|---|---|---|
| /container-tracking | `949f2c_547fe7d896b847863b46afe0b9a66b2e` | `originals/container-tracking.html` |
| /vessel-schedules | `949f2c_25b511c482afafadd62cd07a1455c11e` | `originals/vessel-schedules.html` |
| /load-calculator | `949f2c_de17b64adf271a33f79070aea5b8a48c` | `originals/load-calculator.html` |
| /vessel-tracking | `949f2c_4bbde6842aec97c7dc2b50586632c309` | `originals/vessel-tracking.html` |
| /flight-tracking | `949f2c_175621c4acf5ce2c89cd1363bdd81edd` | `originals/flight-tracking.html` (fixed: `flight-tracking.html`) |
| /chargeable-weight | `949f2c_fffe2c9d5ed12eabd0d96c937d6920f1` | `originals/chargeable-weight.html` |
| /duties-taxes-calculator | `949f2c_5f50a2616cc9b942b9ca2212854b05d8` | `originals/duties-taxes-calculator.html` |

`originals/` holds the files exactly as Wix served them on 30 Nov 2026. Do not edit them; they are the backup.

## Flight tracking fix (30 Nov 2026)

Faults found by testing the live tool with real flights:

1. Passenger flights were labelled with the airline's cargo brand ("UA2455 · United Cargo"), because flight numbers were
   resolved through the air waybill carrier list.
2. Only the ~75 airlines in that list could be found by their IATA flight number: MH781 (Malaysia Airlines) showed
   "Not airborne" while the same flight entered as MAS781 was live.
3. After a search found nothing, the map was left empty: the nearby aircraft were cleared and never reloaded.
4. Each live result waited for a third-party route lookup (`vrs-standing-data.adsb.lol`) with no timeout, so a slow
   route service left the result on "Looking for …" indefinitely. Backend calls had no timeout either.
5. If the map library failed to load, no flight data was shown at all.

What changed (`build/patch-flight-tracking.py` applies every change to the original and checks each match):

- Flight numbers resolve through the cargo list first, then a checked list of regional carriers (Air Cairo, Nile Air,
  Air Arabia Egypt, AlMasria, Nesma, Air Sinai, flynas, flyadeal, SalamAir, Jazeera, flydubai, Air Arabia, Wizz Air,
  TUI, SunExpress, FedEx, UPS), then the OpenFlights table of active airlines (`build/openflights-active-airlines.txt`,
  from the `airline-codes` npm package). The backend checks four callsigns per request, so candidates are sent in
  batches of four, most likely first.
- The card names the airline from the callsign that matched, so it can never name the wrong airline.
- The live card is drawn at once; the route is added when it arrives (4 s timeout). Backend calls time out after 12 s.
- After a miss, nearby aircraft come back and keep refreshing.
- If cdnjs does not deliver Leaflet, unpkg and then jsDelivr are tried; flight data is shown even without a map.
- Every English string the translation layer matches on is unchanged, so all six languages keep working.

## How it is deployed

`dist/flight-tracking.txt` (identical to `flight-tracking.html`) is uploaded to the site's Media Manager, and the
site's custom code embed **"Rockit tools: fixed tool code"** swaps it into the iframe at page load. It does this only
while the iframe still points at the original embed file above: if the element's code is ever replaced in Wix Studio,
the file name changes, the swap stops, and the editor's version shows.

To make the fix native instead, paste `flight-tracking.html` into the flight tracking Embed HTML element in Wix Studio,
publish, then delete the custom code embed.
