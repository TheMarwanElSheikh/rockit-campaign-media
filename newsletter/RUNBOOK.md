# The Rockit Manifest: weekly runbook

> **Brand rules are permanent. Read `brand/BRAND.md` first.**
> - Gold is ALWAYS the metallic gradient defined in `brand/rockit-logo.svg`, never a flat yellow.
> - Logo: ONLY the owner's files, as supplied. Use `brand/rockit-logo` (vector SVG where possible) and always on a light surface: never a dark panel behind the logo (owner, 16 Nov 2026). Gold comes from the logo SVG's own gradient. If the files are missing, the build stops: ask the owner, never substitute.
> - The builder enforces both. Do not override them.

The scheduled tasks follow this file. Times are Cairo time (Africa/Cairo).

## IDs

| Thing | ID |
|---|---|
| Wix site (rockit-transport.com) | `0e184a47-8d16-405a-9018-42d1181fadd1` |
| Wix blog author member | `949f2ce3-157e-4cec-b043-a8b019d88fa0` |
| LinkedIn (Windsor `linkedin_organic`) | `18956661` |
| Facebook Page (Windsor `facebook_organic`) | `102089469414840` |
| Instagram (Windsor `instagram`) | `17841456872839570` |
| Google Business (Windsor `google_my_business`) | `locations/16077331135089168616` |
| Repo / branch | `TheMarwanElSheikh/rockit-campaign-media` @ `claude/admiring-euler-5zszx7`, folder `newsletter/` |

## The full edition (the standard from Voyage 001 onward)

The owner's standard: a full, professional newsletter of **at least 4 pages**. The current format is 16 A4 pages, and it must cover:
- current logistics-sector news;
- freight and shipping news;
- world politics as it affects freight and trade;
- an Egypt desk;
- practical material.

Build it every week as follows.

1. **Research, Sunday morning.** Run four research desks in parallel, using the briefs that produced `issues/2026-11-16/research/`:
   - ocean and shipping;
   - air cargo and the logistics business;
   - geopolitics and trade policy;
   - Egypt and the region.

   Each item must be read on a fetched page and recorded with its URL, date, a quote and a status. Search snippets alone never count.
2. **Write.** Copy `issues/<last>/edition_content.py` to `issues/<date>/` and rewrite every page with this week's verified items. Each source gets a short id in `SOURCES`, and every figure cites one.
3. **Build:**
   ```bash
   python3 issues/<date>/edition_content.py
   python3 tools/build_edition.py issues/<date>/edition.json
   node tools/render_edition.js issues/<date>
   ```
   `render_edition.js` exits non-zero if any page's content overflows its frame. Fix the overflow by rebalancing pages; never let content clip.
4. **Review.** Look at every `edition/page_NN.png` and fix any collisions, wraps or empty areas. Then write `AUDIT_EDITION.md`.
5. **Publish.** The PDF (`edition/edition.pdf`) is the flagship. The website post, the email draft and the social posts carry the issue's headline items and link to it.

Brand: the builder uses only the owner's logo files (`rockit-logo`, always on a white or paper surface; vector `logo.svg` in the PDF) and the `gold-swoosh` gradient. Small text on cream uses #8a6514, small text on navy #DEC163.

## Sunday 14:00: research, write, audit, stage

1. **Repo.** Pull the branch. Create `issues/<next Monday ISO date>/`. Issue number = previous + 1.
2. **Research the last 7 days.** Fetch primary pages with plain `curl` (no custom user-agent) into the scratchpad, and extract text with `python3 -I`. Minimum set:
   - Drewry WCI page
   - Xeneta weekly update
   - Freightos weekly update
   - SCA news
   - Container News (carrier FAK/PSS to the Med and Egypt)
   - The Loadstar / gCaptain / Splash247
   - EnterpriseAM (CBE, inflation, Egypt trade)
   - TAC Index
   - Any Egyptian customs decree news
3. **Write `content.json`** in the same schema as Issue 001 (revision 2: manifest design).
   - Lead story with "So what, for you" for importers, exporters and agents.
   - 6–9 numbers.
   - Egypt desk ×3 and World desk ×3.
   - Actions: shippers ×4 and agents ×4.
   - Dates for the next ~8 weeks.
   - One "Rockit explains" item linking an existing rockit-transport.com post.
   - One "Lost in Forwarding" excuse.
   - Per-channel social copy.
4. **Audit.** Write `AUDIT.md`: one row per claim, with the source page read and a status (P/T/R/S).
   - Remove anything not verified, and list the removals.
   - Never print a figure from a search snippet alone.
   - No RTSL job data, rates, customer names, or claims about RTSL that cannot be supported.
5. **Build and render.**
   - Run `python3 tools/build_issue.py issues/<date>/content.json`.
   - Run `node tools/render_covers.js issues/<date>`.
   - Look at every chart, slide, cover and the email preview, and fix any label collisions before staging.
6. **Commit and push.** Note the commit SHA. The image URL is `https://cdn.jsdelivr.net/gh/TheMarwanElSheikh/rockit-campaign-media@<sha>/newsletter/issues/<date>/visuals/<file>`. Set `img_base` in content.json to that folder URL, then rebuild so email.html points at it.
7. **Stage on Wix** (nothing public yet):
   - Import the visuals (charts, route map, ACID-style explainer graphic, cover) via `POST /site-media/v1/files/import` from the jsDelivr commit URL, and swap the `@key` image ids in `ricos.json` for the returned media ids.
   - Add the service link line to `ricos.json` (owner approved, 9 Dec 2026; same as live on 001–004). Its own
     paragraph right after the PDF link, and again right after "Send us a lane", with real links:
     "Moving cargo through Egypt this week? [Get A Quote](https://www.rockit-transport.com/get-a-quote) ·
     [Customs Clearance](https://www.rockit-transport.com/customs-clearance) ·
     [Ocean Freight](https://www.rockit-transport.com/ocean-freight) ·
     [Air Freight](https://www.rockit-transport.com/air-freight)"
     The bottom one ends with " · [Subscribe On LinkedIn](https://www.linkedin.com/newsletters/the-rockit-manifest-7528155028130504705/)".
     SEO meta description = whole sentences of the edition's standfirst (never cut mid-sentence). These lines go on
     the website post only: leave them out of the PDF and the LinkedIn edition, which must match each other.
     Reference: `Rockit Website/site-maintenance/seo-brief-2026-12/LOG.md`.
   - To change a post that is already published: PATCH the draft with `action: "UPDATE"`, read the draft back, then
     `POST /blog/v3/draft-posts/{id}/publish`. `UPDATE_PUBLISH` does not keep content changes.
   - Create the blog draft (`POST /blog/v3/draft-posts`, `publish: false`, slug `rockit-manifest-<NNN>-<topic>`).
   - File it under the newsletter category: `categoryIds: ["23f3ec1c-cf6b-4d10-ad83-869b0e20376c"]` ("The Rockit Manifest", slug `newsletter`). Every issue then appears on the newsletter page, https://www.rockit-transport.com/insights/categories/newsletter.
   - Schedule it natively: `PATCH /blog/v3/draft-posts/{id}` with `action: "UPDATE_SCHEDULE"` and `scheduledPublishDate` = Monday 08:00:00Z (10:00 Cairo, EET). Read it back and confirm `status: SCHEDULED`.
   - Create the HTML email campaign draft (`POST /email-marketing/v1/campaigns`). Never publish it.
     The email has no separate logo header above the cover image: the cover already carries the owner's logo, and two
     read as a duplicate header (owner, 22 Dec 2026). `tools/edition_email.py` builds it this way; the logo stays in the footer.
8. **Write `publish_plan.json`** with the exact Windsor params (same shape as Issue 001), commit and push.
9. **Post the preview in the session:** the headline, the numbers, the cover image and what was removed in the audit. Say that it publishes Monday 10:00 unless the user replies "hold".

## Monday 10:00: publish

1. **Check for "hold".** If the user replied "hold" (or otherwise objected) since staging, do nothing except report.
2. **Find the plan.** Open `issues/<today>/publish_plan.json`. If it is missing, report and stop. Never improvise an issue on Monday.
3. **Publish in order.**
   - Wix: the post goes live natively at 10:00:00. Verify with `GET /blog/v3/posts/{id}` (`firstPublishedDate` present). Only if it is not live, publish it with `POST /blog/v3/draft-posts/{id}/publish`.
   - Then Facebook, Instagram (stories) and Google Business via Windsor with the exact params. No ordinary LinkedIn post.
4. **Failures.** If a step fails, do not retry with altered content. Report it with the error.
5. **Report.** Give the result per channel, with links. Remind the user that the email draft is ready to send by hand in Wix Email Marketing.

## Constraints to remember

- Wix Email Marketing is on the free plan: 200 emails a month, no API scheduling and no contact labels. The user chose to send the email by hand.
- `english.ahram.org.eg` and `egypttoday.com` return 403 to automated requests. `maersk.com` times out. Use corroborating reachable sources.


## Design system (revision 2, from Issue 001)

**Concept: the issue is a cargo manifest.**
- Header fields: Voyage, ETD, Shipper, Consignee: You, Contents, Sources.
- A gold "VERIFIED · N SOURCES" stamp.
- Sections are numbered "Line 01…06".

**Reader path:**
1. The 60-second manifest, with Import / Export / Agents tags.
2. Line 01 · The straight answer, with a chart.
3. Line 02 · Feature, with a chart.
4. Line 03 · By the numbers: six tiles, with ▲ red = costs more and ▼ green = costs less.
5. Line 04 · Egypt desk, with the visual.
6. Line 05 · World desk.
7. Line 06 · Your move, split into Import / Export / Forward.
8. The calendar.
9. Rockit explains, with a diagram.
10. The Thesaurus of Excuses: a dictionary entry in the Lost in Forwarding voice.
11. The sign-off: "That's the manifest. Everything on it, we checked. Anything not on it, ask us."

**Voice:**
- Short statement. A beat. The point.
- No forecasts dressed up as facts.
- Every number links to its source.

**Charts:**
- Palette checked with the dataviz validator: the spot series is blue (`#3f6db3` on light, `#5c84c6` on dark). The filed/Rockit series is the logo-gold gradient (centred on `#C09934` on light and `#B18B2D` on dark).
- Direct labels on every bar, and honest zero baselines.
- Light 600px PNGs rendered at 2×.

**Social (owner, 16 Dec 2026, from Voyage 006):**
- Instagram: **stories, not a feed carousel.** All 8 pages as 1080×1920 story frames (`edition/web/story_01..08.jpg`),
  posted one story per frame in page order (Windsor `instagram_create_story`, `image_url` only: stories take no caption).
  Sunday staging makes them with `python3 tools/make_stories.py issues/<date>`: each 1080×1350 carousel slide, unchanged,
  centred on cream (#efe9d9) with a soft shadow, the same layout as `newsletter/stories/manifest-v00N-*.jpg`. Import them
  into Wix Media with the other images (READY + HTTP 200) and put the static.wixstatic.com URLs in `publish_plan.json`.
  The API cannot add stories to a highlight: the owner adds them to the "Newsletter" highlight in the Instagram app.
  Stories may not appear in Windsor `get_data`; for the duplicate check also read `get_action_history` for this issue's
  story URLs before posting.
- Facebook: the regular feed photo post with `slide_01.jpg`, unchanged.
- Google Business (owner, 16 Dec 2026, from Voyage 006): the local post matches that week's Facebook feed post. `photo_url` is the same image as the Facebook step (`slide_01`, not `cover_full_4x3`). `summary` is the Facebook caption with its last line (the article URL) removed, and "Read it online or download the PDF:" replaced by "Tap Learn more to read it online or download the PDF." (at most 1,500 characters). `cta_type` is LEARN_MORE and `cta_url` is the article URL. Sunday staging writes these values into publish_plan.json. Voyages 001–005 were changed to this format on 16 Dec.
- LinkedIn: only the newsletter edition (owner, 23 Nov 2026); no ordinary image post.

## LinkedIn newsletter edition (every issue)

The Manifest is also published as an edition of the LinkedIn newsletter "The Rockit Manifest"
(https://www.linkedin.com/newsletters/the-rockit-manifest-7528155028130504705/, company page 18956661).
LinkedIn has no API for newsletter editions and Windsor `linkedin_organic` can only make ordinary posts, so an
image post is NOT a substitute. The edition is published through a logged-in LinkedIn browser on the owner's Mac:

1. After the website post is live, check that EVERY imported Wix media file reads `operationStatus: READY`
   and returns HTTP 200 (charts 2 and 6 of Voyage 002 failed silently). Re-import any that failed.
2. Build `issues/<date>/linkedin/article_body.html` (clean HTML of the web edition) and push it.
3. `send_message` to the session "Marketing — LinkedIn campaign (fork)" (session_01NsrmibBJHfjLX8Sq4Ft9Dy since 7 Dec 2026; scheduled task trig_01ERVZnPuZYdZ3zAB6kef7G3 fires into it every Monday 10:52 Cairo) with:
   title, PDF URL on rockit-transport.com/_files/ugd/…, website post URL, article_body.html URL, cover and chart
   media ids on static.wixstatic.com, and the intro text. Its method is in `newsletter/README.md` on the owner's SSD.
4. That session runs only while it is open in the Claude app on the Mac: tell the owner to open it, and to type
   a go-ahead there if it does not start by itself. Record the linkedin.com/pulse URL in publish_log.json.

Newsletter logo on LinkedIn: `brand/linkedin/newsletter_logo.png` (owner approved 23 Nov 2026). Never a plain
white square behind the logo; the owner rejected it as unprofessional.

## Website check after publishing (every issue)

Do not report the website as updated from the API alone. After the post is live:
1. Every Wix media file used by the post (cover, charts, timeline, PDF) reads `operationStatus: READY` and returns
   HTTP 200. Re-import any that failed and republish.
2. Render https://www.rockit-transport.com/insights/categories/newsletter (the "Newsletter" menu page) and the post
   in Chromium. The page must show this week's voyage number, date and headline in the "New this week" card,
   in "This week's issue" and first in the archive, with no broken images. Check one other language and mobile.
3. If the owner reports the page still shows the old issue, ask which page and device, and compare with a fresh
   render before changing anything.


## Scheduled tasks (from 24 Nov 2026)

Scheduled tasks no longer fire into the original "Weekly Newsletter" session: on 23 Nov it was limited to the owner's
trusted devices, and every task aimed at it since then failed with ACCESS_DENIED. All tasks now run in the runner session
**"Rockit Manifest – weekly runner"** (session_01Nsrmia94ZmyDMV8xYCYUzo). The runner must never call
`confirm_repository_trust` or `send_message`, or it would be locked the same way.

| Task | When (Cairo) | Where | What |
|---|---|---|---|
| Rockit Manifest – Sunday staging (runner) | Sun 13:47 | runner | research, 16-page edition, Wix draft scheduled for Mon 10:00, email draft, publish_plan.json, `linkedin/REQUEST.md` + `article_body.html` |
| Rockit Manifest – Monday 10:00 publish (runner) | Mon 10:05 | runner | website check, Facebook feed post, Instagram stories (8 frames), Google Business. **No LinkedIn image post.** |
| Rockit Manifest – LinkedIn newsletter edition (Mac) | Mon 11:00 | owner's Mac session "Marketing — LinkedIn campaign (fork)" | reads `issues/<date>/linkedin/REQUEST.md` from GitHub and publishes the edition; asks the owner to confirm. Runs only while that session is open on the Mac. |
| LiF dispatcher 09:30 / 19:00 | daily | runner | Lost in Forwarding slots, with the no-duplicates check (`campaign_tools/posted.json` + live channel) |

On LinkedIn the Manifest goes out only as the newsletter edition (owner, 23 Nov 2026). The ordinary image post is no
longer made.
