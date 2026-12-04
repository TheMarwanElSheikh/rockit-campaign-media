# Header search icon placement (4 Dec 2026)

The Wix Site Search button in the site header (element id ending `_r_comp-mx3dqxki`) was positioned by Wix Studio
with `justify-self: end; margin-right: 200px`: a fixed distance from the right edge, at every width, in every language.

That placed it:

- on top of the logo on phones 320–390px wide (the owner's report, iPhone at 375px)
- on top of the language pill at 480px
- against or over the nav text and the Log In button on French, Spanish and German desktop
- at the far-left edge of the screen in Arabic at every width (a physical right margin in a right-to-left layout), on
  top of the menu button on phones

## Fix

`search-placement.embed.html` is installed as the site custom code embed **"Rockit header search placement"**
(head, essential). It measures the header and places the search button immediately before the account area (the
Log In button, or the bell and avatar when signed in), or before the language pill when that is where the room is:

- at least 12px from the account area and 8px from the logo or nav text; where the gap is tighter (≥34px) the icon
  is centred in it
- mirrored in Arabic
- on desktop, when the nav text reaches the Log In button (French, Spanish, German, Arabic), the nav slides away by the
  few pixels needed, but only into free space; it never moves towards the logo
- where there is no room at all, the search button is hidden rather than drawn over something

Only the search element is positioned; the nav is moved only in the desktop case above. It recalculates on resize,
font load, sign-in state and language changes.

Tested at 15 widths (320–1440px) × 6 languages, signed out and with a simulated signed-in account area. Hidden, for
lack of room: signed out FR/ES at 375, 390 and 480px and 1001–1100px; DE at 375 and 480px; AR at 320, 390, 480 and
1001px; signed in, 320px only.

## Undo

Delete the custom code embed "Rockit header search placement" in Wix (Settings → Custom code, or the Custom Embeds
API). Nothing else was changed.
