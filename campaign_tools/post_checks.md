# Lost in Forwarding: post checks (cloud runner, read-only)

One entry per scheduled LiF day: was today's post on each channel, once, at about 10:00 Cairo? Source: Windsor get_data
(facebook_organic post_message, instagram media_caption, linkedin_organic share_text).

## Thu 26 Nov 2026 · "All-in rate"
Checked late, on 30 Nov 2026 15:35 Cairo (the 10:20 check on 26 Nov was cut off by a worker restart; Windsor's trial plan
also refuses force_refresh, so it reads the cached copy).

| Channel | Result | Post |
|---|---|---|
| Facebook (102089469414840) | found once | 102089469414840_1125809573708825, 2026-11-26T08:00:02Z |
| Instagram (17841456872839570) | found once | 18046849742832970, https://www.instagram.com/p/DgMoDZUh_g8/, 2026-11-26T08:00:13Z |
| LinkedIn (18956661) | found once | urn:li:share:7530655227470008320 (Windsor date 2026-11-26) |

Nothing missing, nothing doubled.

## Tue 1 Dec 2026 · "ETA: next week"
Checked 1 Dec 2026 10:21 Cairo.

| Channel | Result | Post |
|---|---|---|
| Facebook (102089469414840) | found once | 102089469414840_1125810077042108, 2026-12-01T08:00:07Z |
| Instagram (17841456872839570) | found once | 18082844789404836, https://www.instagram.com/p/DgZgCDGngvm/, 2026-12-01T08:00:14Z |
| LinkedIn (18956661) | found once | urn:li:share:7530655291697332224 (Windsor date 2026-12-01) |

Nothing missing, nothing doubled.

## Thu 3 Dec 2026 · "Noted with thanks"
Not checked: the 10:20 check was interrupted before the Windsor reads ran (an approval prompt went unanswered, then the worker restarted).

## Tue 8 Dec 2026 · "On board"
Checked 8 Dec 2026 10:21 Cairo.

| Channel | Result | Post |
|---|---|---|
| Facebook (102089469414840) | found once | 102089469414840_1125810990375350, 2026-12-08T08:00:01Z |
| Instagram (17841456872839570) | found once | 18188913649422436, https://www.instagram.com/p/DgrhmDtPqhx/, 2026-12-08T08:00:13Z |
| LinkedIn (18956661) | found once | urn:li:share:7530655422899458048 (Windsor date 2026-12-08) |

Nothing missing, nothing doubled.

## Thu 10 Dec 2026 · "In transit"
Checked 10 Dec 2026 10:21 Cairo.

| Channel | Result | Post |
|---|---|---|
| Facebook (102089469414840) | found once | 102089469414840_1125811447041971, 2026-12-10T08:00:01Z |
| Instagram (17841456872839570) | found once | 18061891334567000, https://www.instagram.com/p/DgwrLOtsvL9/, 2026-12-10T08:00:08Z |
| LinkedIn (18956661) | found once | urn:li:share:7530659011013079040 (Windsor date 2026-12-10) |

Nothing missing, nothing doubled.

## Tue 15 Dec 2026 · "Minor delay"
Checked 15 Dec 2026 10:21 Cairo. **Not checked.**

| Channel | Result | Post |
|---|---|---|
| Facebook (102089469414840) | not checked | Windsor get_data refused |
| Instagram (17841456872839570) | not checked | Windsor get_data refused |
| LinkedIn (18956661) | not checked | Windsor get_data refused |

Windsor answered "reads are paused": the account is on the Free plan (1 account) with 7 connected. Reads resume about a minute after an upgrade to Standard or after 6 accounts are disconnected. Nothing was posted, edited or deleted.
