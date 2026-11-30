#!/usr/bin/env python3
"""LinkedIn newsletter-edition body for a full edition (paste-ready HTML for the LinkedIn article editor).
    python3 edition_linkedin.py ../issues/<date>/edition.json --pdf PDF_URL [--web POST_URL]
Writes <issue>/linkedin/article_body.html. Same text and the same source numbers as the PDF (from
edition/sources_order.json, written by build_edition.py, so run that first). Charts are not embedded here: LinkedIn's
editor takes images by upload, so REQUEST.md lists each chart's Wix URL for the session that publishes the edition.
Plain HTML only (h2/h3/p/ul/ol/strong/em/a): LinkedIn's editor drops styles, so no brand colours are applied here.
"""
import argparse
import html
import json
import re
from pathlib import Path


def e(s):
    return html.escape(str(s), quote=True)


def md(s):
    s = re.sub(r"\s*\((?:see )?pages? \d+(?:–\d+)?\)", "", s)   # print page references mean nothing in the article
    s = re.sub(r" on page \d+", "", s)
    s = e(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    return s


def strip_tags(s):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()


class Refs:
    def __init__(self, order):
        self.order = order

    def __call__(self, ids):
        if not ids:
            return ""
        nums = sorted({self.order.index(i) + 1 for i in ids if i in self.order})
        return f"<em> [{', '.join(map(str, nums))}]</em>" if nums else ""


def html_block(h, R):
    if "<svg" in h:
        return ""
    if "<table" in h:
        rows = re.findall(r"<tr>(.*?)</tr>", h, re.S)
        items = []
        for r in rows[1:]:
            cells = [strip_tags(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)]
            if cells:
                items.append(f"<li><strong>{e(cells[0])}.</strong> " + " ".join(e(c) + ("." if not c.endswith(".") else "") for c in cells[1:]) + "</li>")
        return "<ul>" + "".join(items) + "</ul>"
    divs = re.findall(r"<div[^>]*>(.*?)</div>", h, re.S)
    if len(divs) > 2:  # glossary-style list
        out = []
        for d in divs:
            m = re.match(r"\s*<b[^>]*>(.*?)</b>\s*·?\s*(.*)", d, re.S)
            if m:
                out.append(f"<li><strong>{e(strip_tags(m.group(1)))}</strong>: {e(strip_tags(m.group(2)))}</li>")
            elif strip_tags(d):
                out.append(f"<li>{e(strip_tags(d))}</li>")
        return "<ul>" + "".join(out) + "</ul>"
    t = strip_tags(h)
    if t.startswith("Why it matters"):
        return f"<p><strong>Why it matters: </strong>{e(t[len('Why it matters'):].strip())}</p>"
    return f"<p>{e(t)}</p>" if t else ""


def block(b, R):
    k = b["k"]
    why = lambda w: f"<p><strong>Why it matters: </strong>{md(w)}</p>" if w else ""
    if k == "p":
        if b.get("cls") == "srcline":
            return ""
        return f"<p>{md(b['text'])}{R(b.get('src'))}</p>"
    if k == "lead":
        out = [f"<h3>{md(b['head'])}</h3>"]
        if b.get("deck"):
            out.append(f"<p><em>{md(b['deck'])}</em></p>")
        for i, t in enumerate(b["text"]):
            out.append(f"<p>{md(t)}{R(b.get('src')) if i == len(b['text']) - 1 else ''}</p>")
        out.append(why(b.get("why")))
        return "".join(out)
    if k == "brief":
        head = f"{e(b['tag'])}: {md(b['head'])}" if b.get("tag") else md(b["head"])
        body = "".join(f"<p>{md(t)}{R(b.get('src')) if i == len(b['text']) - 1 else ''}</p>" for i, t in enumerate(b["text"]))
        return f"<h3>{head}</h3>{body}{why(b.get('why'))}"
    if k == "chart":
        dp = b.get("dp", 0)
        fmt = lambda v: b.get("prefix", "") + f"{v:,.{dp}f}" + b.get("suffix", "")
        rows = "".join(f"<li>{e(r[0])}: <strong>{e(r[3] if len(r) > 3 else fmt(r[1]))}</strong></li>" for r in b["rows"])
        note = f"<p><em>{md(b['note'])}</em>{R(b.get('src'))}</p>" if b.get("note") else f"<p>{R(b.get('src'))}</p>"
        return f"<h3>{md(b['title'])}</h3><p><em>{e(b.get('sub', ''))}</em></p><ul>{rows}</ul>{note}"
    if k == "table":
        cap = f"<h3>{e(b['caption'])}</h3>" if b.get("caption") else ""
        items = "".join("<li><strong>" + md(r["cells"][0]) + ":</strong> " + " · ".join(md(c) for c in r["cells"][1:]) + R(r.get("src")) + "</li>" for r in b["rows"])
        note = f"<p><em>{md(b['note'])}</em></p>" if b.get("note") else ""
        return f"{cap}<ul>{items}</ul>{note}"
    if k == "tiles":
        items = []
        for t in b["items"]:
            extra = " · ".join(x for x in [t.get("delta", ""), t.get("asof", "")] if x)
            items.append(f"<li><strong>{e(t['value'])}</strong> {md(t['label'])}{' (' + e(extra) + ')' if extra else ''}{R(t.get('src'))}</li>")
        return "<ul>" + "".join(items) + "</ul>"
    if k in ("box", "panel"):
        title = ": ".join(x for x in [e(b.get("kicker", "")), md(b.get("title", ""))] if x)
        return (f"<h3>{title}</h3>" if title else "") + "".join(block(x, R) for x in b["blocks"])
    if k == "ticks":
        srcs = b.get("srcs") or [None] * len(b["items"])
        return "<ul>" + "".join(f"<li>{md(t)}{R(srcs[i])}</li>" for i, t in enumerate(b["items"])) + "</ul>"
    if k == "h":
        return f"<h3>{md(b['text'])}</h3>"
    if k == "kicker":
        return f"<h3>{e(b['text'])}</h3>"
    if k in ("rule", "space"):
        return ""
    if k == "grid":
        return "".join(block(x, R) for col in b["columns"] for x in col)
    if k == "flow":
        return "".join(block(x, R) for x in b["blocks"])
    if k == "html":
        return html_block(b["html"], R)
    raise SystemExit(f"unknown block kind {k}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("edition")
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--web", default="")
    a = ap.parse_args()
    ed_path = Path(a.edition).resolve()
    issue = ed_path.parent
    ed = json.loads(ed_path.read_text())
    order = json.loads((issue / "edition" / "sources_order.json").read_text())
    R = Refs(order)
    m, c = ed["meta"], ed["cover"]
    out = [f'<!doctype html><meta charset="utf-8"><title>{e(c["headline"])} | The Rockit Manifest {e(m["voyage"])}</title>'
           '<body style="max-width:740px;margin:40px auto;font:17px/1.6 Georgia,serif">',
           f'<p><em>Voyage {e(m["voyage"])} · {e(m["date_long"])} · {e(m["pages_label"])} · {len(order)} sources, each read and checked</em></p>',
           f'<p><a href="{e(a.pdf)}"><strong>Download the full {m["pages"]}-page edition (PDF) ▸</strong></a></p>',
           f'<h2>{md(c["headline"])}</h2>', f'<p><em>{md(c["deck"])}</em></p>', f'<p>{md(c["standfirst"])}{R(c.get("src"))}</p>',
           f'<h3>Chokepoint status</h3><ul>' + "".join(f'<li><strong>{e(s["name"])}: {e(s["label"])}. </strong>{md(s["note"])}{R(s.get("src"))}</li>' for s in c["status"]) + "</ul>"]
    for p in ed["pages"]:
        if p.get("sources_page"):
            continue
        out.append(f"<h2>{e(p['title'])}</h2>")
        out.extend(block(b, R) for b in p["blocks"])
    out.append("<h2>Read the full edition</h2>")
    out.append(f'<p>The {m["pages"]}-page edition, with every chart and the numbered source list: <a href="{e(a.pdf)}">download the PDF</a>'
               + (f' or <a href="{e(a.web)}">read it on rockit-transport.com</a>' if a.web else "") + ".</p>")
    out.append(f'<p>{md(ed["back"]["cta"])}</p>')
    out.append("<h2>Sources</h2><ol>")
    for sid in order:
        s = ed["sources"][sid]
        out.append(f'<li>{e(s["name"])}, <a href="{e(s["url"])}">{e(s["title"])}</a>, {e(s["date"])}</li>')
    out.append("</ol>")
    out.append(f'<p><em>{e(ed["disclaimer"])}</em></p></body>')
    dest = issue / "linkedin"
    dest.mkdir(exist_ok=True)
    (dest / "article_body.html").write_text("\n".join(x for x in out if x))
    print("wrote", dest / "article_body.html", len("".join(out)), "chars")


if __name__ == "__main__":
    main()
