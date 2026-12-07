#!/usr/bin/env python3
"""Lays out the search pages from content_seo.py, and writes sitemap.xml,
robots.txt and llms.txt. Called from build.py; holds no copy of its own.

The pages are flat files (en8-hardness.html, served as /en8-hardness) so the
relative asset paths the rest of the site uses keep working.
"""
import html
import json
import os

import content as C
import content_seo as S

B = None  # the build module, handed in by build.py


def esc(s):
    return html.escape(str(s), quote=True)


def plain(s):
    """Visible HTML string -> plain text for schema and meta."""
    return html.unescape(s.replace("<b>", "").replace("</b>", ""))


PROC_BY_SLUG = {p["slug"]: p for p in C.PROCESSES}
GRADE_BY_PAGE = {g["page"]: g for g in S.GRADES}
GUIDE_BY_PAGE = {g["page"]: g for g in S.GUIDES}
PROC_PAGE = {k: v["page"] for k, v in S.PROCESS_PAGES.items()}

# chips on process pages ("EN24", "304"...) -> the grade page that covers them
CHIP_TO_GRADE = {
    "EN8": "en8-hardness", "EN19": "en19-hardness", "EN24": "en24-hardness",
    "EN31": "en31-hardness", "C45": "c45-hardness",
    "16MnCr5": "16mncr5-hardness", "20MnCr5": "20mncr5-hardness",
    "17-4 PH": "17-4-ph-hardness", "304": "ss-304-316-hardness",
    "316": "ss-304-316-hardness", "410": "ss-410-420-hardness",
}


def title_of(page):
    """The headline of any search page, for link cards."""
    if page in GRADE_BY_PAGE:
        return f'{GRADE_BY_PAGE[page]["name"]} hardness'
    if page in GUIDE_BY_PAGE:
        return GUIDE_BY_PAGE[page]["h1"]
    for v in S.PROCESS_PAGES.values():
        if v["page"] == page:
            return v["h1"]
    if page == S.CONVERTER["page"]:
        return S.CONVERTER["h1"]
    return page


def blurb_of(page):
    if page in GRADE_BY_PAGE:
        return GRADE_BY_PAGE[page]["family"]
    if page in GUIDE_BY_PAGE:
        return GUIDE_BY_PAGE[page]["lede"].split(". ")[0] + "."
    for v in S.PROCESS_PAGES.values():
        if v["page"] == page:
            return v["lede"].split(". ")[0] + "."
    if page == S.CONVERTER["page"]:
        return S.CONVERTER["lede"].split(". ")[0] + "."
    return ""


# ------------------------------------------------------------- pieces ------

def crumbs(trail):
    """trail: [(label, page or None)], last one is the current page."""
    items, ld = [], []
    for i, (label, page) in enumerate(trail):
        url = S.SITE_URL + "/" + ("" if page in (None, "index") else page)
        ld.append({"@type": "ListItem", "position": i + 1,
                   "name": plain(label), "item": url})
        if i < len(trail) - 1:
            href = "index.html" if page == "index" else f"{page}.html"
            items.append(f'<li><a href="{href}">{label}</a></li>')
        else:
            items.append(f'<li aria-current="page">{label}</li>')
    nav = (f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>')
    return nav, {"@type": "BreadcrumbList", "itemListElement": ld}


def article_ld(page, title, desc):
    return {"@type": "Article", "headline": plain(title)[:110],
            "description": plain(desc),
            "url": f"{S.SITE_URL}/{page}", "mainEntityOfPage": f"{S.SITE_URL}/{page}",
            "datePublished": S.LASTMOD, "dateModified": S.LASTMOD,
            "inLanguage": "en-IN",
            "author": {"@id": S.SITE_URL + "/#business"},
            "publisher": {"@id": S.SITE_URL + "/#business"}}


def faq_block(faq):
    if not faq:
        return "", None
    items = "".join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>'
                    for q, a in faq)
    ld = {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": plain(q),
         "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faq]}
    return f'''<section class="art__sec">
  <h2 class="art__h">{S.L_QUESTIONS}</h2>
  <div class="faqs">{items}</div>
</section>''', ld


def cards(pages, heading=S.L_RELATED):
    pages = [p for p in pages if p]
    if not pages:
        return ""
    items = "".join(
        f'<a class="rcard" href="{p}.html"><b>{title_of(p)}</b>'
        f'<span>{blurb_of(p)}</span></a>' for p in pages)
    return f'''<section class="art__sec">
  <h2 class="art__h">{heading}</h2>
  <div class="rcards">{items}</div>
</section>'''


def prose_sections(sections):
    return "".join(
        f'<section class="art__sec"><h2 class="art__h">{h}</h2>'
        f'<div class="prose prose--lg">{"".join(f"<p>{x}</p>" for x in paras)}</div></section>'
        for h, paras in sections)


def head(eyebrow, h1, lede, trail_nav, image=None):
    media = (f'<div class="subhero__media">{B.img(image, "", eager=True, sizes="100vw")}</div>'
             if image else "")
    return f'''
<section class="subhero{"" if image else " subhero--plain"} subhero--art">
  {media}
  <div class="wrap subhero__in">
    {trail_nav}
    <p class="eyebrow">{eyebrow}</p>
    <h1 class="h1">{h1}</h1>
    <p class="lede">{lede}</p>
  </div>
</section>'''


def finish(page, title, desc, eyebrow, h1, lede, trail, body, image=None, extra=()):
    nav, bc = crumbs(trail)
    faq_ld = [x for x in extra if x]
    doc = f'''{head(eyebrow, h1, lede, nav, image)}
<div class="wrap wrap--narrow art">
{body}
<p class="art__date">{S.L_UPDATED} <time datetime="{S.LASTMOD}">{S.LASTMOD}</time></p>
</div>
{B.cta()}'''
    return B.page(f"{page}.html", title, desc, doc,
                  schema=[bc, article_ld(page, title, desc)] + faq_ld)


def grade_chips(names):
    out = []
    for n in names:
        g = CHIP_TO_GRADE.get(html.unescape(n))
        out.append(f'<a class="chip chip--link" href="{g}.html">{n}</a>' if g
                   else f'<span class="chip">{n}</span>')
    return "".join(out)


# -------------------------------------------------------------- pages ------

def build_process(slug, d):
    p = PROC_BY_SLUG[slug]
    pts = "".join(f"<li>{x}</li>" for x in p["points"])
    faq_html, faq_ld = faq_block(d["faq"])
    body = f'''
{prose_sections(d["sections"])}
<section class="art__sec howbox">
  <h2 class="art__h">{S.L_HOW_WE_RUN}</h2>
  <p>{p["example"]}</p>
  <ul class="ticks">{pts}</ul>
</section>
<section class="art__sec">
  <h2 class="art__h">{S.L_GRADES_FOR}</h2>
  <div class="chips">{grade_chips(p["suits"])}</div>
</section>
<section class="art__sec">
  <h2 class="art__h">{S.L_WHAT_YOU_GET}</h2>
  <div class="prose prose--lg"><p>{S.L_REPORT}</p></div>
</section>
{faq_html}
{cards(d["guides"] + [S.CONVERTER["page"]])}
<p class="art__back"><a class="link" href="processes.html#{slug}">{S.L_BACK_TO_ALL}</a></p>'''
    return finish(d["page"], d["title"], d["desc"], S.L_PROCESSES, d["h1"], d["lede"],
                  [(S.L_HOME, "index"), (S.L_PROCESSES, "processes"), (d["h1"], d["page"])],
                  body, image=p["image"], extra=[faq_ld])


def build_grade(g):
    rows = "".join(
        f'<tr><th scope="row">{c}</th><td class="mono">{hb}</td>'
        f'<td class="mono">{hrc}</td><td>{note}</td></tr>'
        for c, hb, hrc, note in g["rows"])
    cols = "".join(f'<th scope="col">{x}</th>' for x in S.L_COLS)
    notes = "".join(f"<p>{x}</p>" for x in g["notes"])
    procs = "".join(
        f'<a class="chip chip--link" href="{PROC_PAGE[s]}.html">{PROC_BY_SLUG[s]["name"]}</a>'
        for s in g["processes"])
    faq_html, faq_ld = faq_block(g["faq"])
    body = f'''
<section class="art__sec">
  <div class="answer"><p class="answer__k">{S.L_SHORT_ANSWER}</p><p>{g["answer"]}</p></div>
  <p class="art__aka">{g["aka"]}</p>
</section>
<section class="art__sec">
  <h2 class="art__h">{S.L_BY_CONDITION}</h2>
  <div class="tablewrap"><table class="dt"><thead><tr>{cols}</tr></thead><tbody>{rows}</tbody></table></div>
</section>
<section class="art__sec">
  <h2 class="art__h">{S.L_GOOD_TO_KNOW}</h2>
  <div class="prose prose--lg">{notes}</div>
</section>
<section class="art__sec">
  <h2 class="art__h">{S.L_WE_TREAT}</h2>
  <div class="prose prose--lg"><p>{S.L_WE_TREAT_TEXT.format(name=g["name"])}</p></div>
  <div class="chips">{procs}</div>
</section>
{faq_html}
{cards(g["related"] + [S.CONVERTER["page"]])}'''
    return finish(g["page"], g["title"], g["desc"], g["family"],
                  f'{g["name"]} hardness', g["lede"],
                  [(S.L_HOME, "index"), (S.L_GUIDES, S.HUB["page"]),
                   (f'{g["name"]} hardness', g["page"])],
                  body, extra=[faq_ld])


def build_guide(g):
    a, b = g["cols"]
    rows = "".join(f'<tr><th scope="row">{k}</th><td>{x}</td><td>{y}</td></tr>'
                   for k, x, y in g["table"])
    faq_html, faq_ld = faq_block(g["faq"])
    body = f'''
<section class="art__sec">
  <h2 class="art__h">{S.L_SIDE_BY_SIDE}</h2>
  <div class="tablewrap"><table class="dt dt--vs"><thead><tr><th scope="col"><span class="sr">{S.L_ASPECT}</span></th>
  <th scope="col">{a}</th><th scope="col">{b}</th></tr></thead><tbody>{rows}</tbody></table></div>
</section>
{prose_sections(g["sections"])}
{faq_html}
{cards(g["links"])}'''
    return finish(g["page"], g["title"], g["desc"], S.L_COMPARE, g["h1"], g["lede"],
                  [(S.L_HOME, "index"), (S.L_GUIDES, S.HUB["page"]), (g["h1"], g["page"])],
                  body, extra=[faq_ld])


def build_converter():
    d = S.CONVERTER
    table = "".join(
        f'<tr><th scope="row">{c}</th><td class="mono">{v}</td>'
        f'<td class="mono">{h if h else "&mdash;"}</td></tr>' for c, v, h in S.CONVERSION)
    cols = "".join(f'<th scope="col">{x}</th>' for x in S.L_TABLE_COLS)
    data = esc(json.dumps([[c, v, h] for c, v, h in S.CONVERSION], separators=(",", ":")))
    opts = "".join(f'<option value="{k}">{l}</option>' for k, l in S.L_SCALES)
    outs = "".join(f'<div class="conv__out"><span>{l}</span><b data-conv-out="{k}">&mdash;</b></div>'
                   for k, l in S.L_SCALES)
    faq_html, faq_ld = faq_block(d["faq"])
    body = f'''
<section class="art__sec">
  <form class="conv" data-conv="{data}" data-oor="{esc(S.L_OUT_OF_RANGE)}" onsubmit="return false">
    <div class="conv__in">
      <label><span class="form__lbl">{d["tool_label"]}</span>
        <input type="number" inputmode="decimal" step="any" value="40" data-conv-val aria-label="Hardness value"></label>
      <label><span class="form__lbl">&nbsp;</span><select data-conv-scale aria-label="Scale">{opts}</select></label>
    </div>
    <div class="conv__outs" aria-live="polite">{outs}</div>
    <p class="conv__msg" data-conv-msg hidden></p>
  </form>
  <p class="art__note">{d["note"]}</p>
</section>
<section class="art__sec">
  <h2 class="art__h">{S.L_TABLE}</h2>
  <div class="tablewrap tablewrap--tall"><table class="dt dt--conv"><thead><tr>{cols}</tr></thead><tbody>{table}</tbody></table></div>
</section>
{prose_sections(d["sections"])}
<section class="art__sec">
  <h2 class="art__h">{S.L_HOW_WE_TEST}</h2>
  <div class="prose prose--lg"><p>{d["how_we_test"]}</p></div>
</section>
{faq_html}
{cards(["en8-hardness", "en24-hardness", "en31-hardness", "hardening-vs-tempering"])}'''
    return finish(d["page"], d["title"], d["desc"], d["eyebrow"], d["h1"], d["lede"],
                  [(S.L_HOME, "index"), (S.L_GUIDES, S.HUB["page"]), (d["h1"], d["page"])],
                  body, extra=[faq_ld])


def build_chennai():
    d = S.CHENNAI
    facts = "".join(
        f'<div class="fact"><b>{v}</b><span>{l}</span></div>' for v, l in d["facts"])
    services = "".join(
        f'<a class="ptile" href="{PROC_PAGE[p["slug"]]}.html">'
        f'{B.img(p["image"], "", sizes="(max-width:640px) 50vw, 25vw")}'
        f'<h3 class="ptile__name">{p["name"]}</h3></a>' for p in C.PROCESSES)
    price = "".join(f'<div class="feat"><h3>{t}</h3><p>{x}</p></div>'
                    for t, x in d["price_points"])
    steps = "".join(f'<li><b>{t}</b><span>{x}</span></li>' for t, x in d["steps"])
    faq_html, faq_ld = faq_block(d["faq"])
    nav, bc = crumbs([(S.L_HOME, "index"), (d["h1"], d["page"])])
    doc = f'''{head(d["eyebrow"], d["h1"], d["lede"], nav, "g-charge-lift")}
<section class="sec sec--tight">
  <div class="wrap">
    <div class="facts">{facts}</div>
  </div>
</section>
<section class="sec sec--tight">
  <div class="wrap">
    {B.sec_head(S.L_SERVICES, C.H_PROCESSES)}
    <div class="ptiles">{services}</div>
  </div>
</section>
<div class="wrap wrap--narrow art">
{prose_sections(d["sections"])}
<section class="art__sec">
  <h2 class="art__h">{d["price_h"]}</h2>
  <div class="prose prose--lg"><p>{d["price_intro"]}</p></div>
  <div class="feats feats--2 feats--flat">{price}</div>
</section>
<section class="art__sec">
  <h2 class="art__h">{d["steps_h"]}</h2>
  <ol class="steps">{steps}</ol>
</section>
{faq_html}
{cards(["hardness-conversion-chart", "case-hardening-vs-through-hardening", "en24-hardness"])}
</div>
{B.cta()}'''
    return B.page(f'{d["page"]}.html', d["title"], d["desc"], doc,
                  schema=[bc] + ([faq_ld] if faq_ld else []))


def build_hub():
    d = S.HUB
    proc = [v["page"] for v in S.PROCESS_PAGES.values()]
    grades = [g["page"] for g in S.GRADES]
    guides = [g["page"] for g in S.GUIDES]
    nav, bc = crumbs([(S.L_HOME, "index"), (S.L_GUIDES, d["page"])])
    items = [{"@type": "ListItem", "position": i + 1, "url": f"{S.SITE_URL}/{p}"}
             for i, p in enumerate([S.CONVERTER["page"]] + grades + guides + proc)]
    doc = f'''{head(d["eyebrow"], d["h1"], d["lede"], nav)}
<div class="wrap art art--wide">
{cards([S.CONVERTER["page"]], S.CONVERTER["eyebrow"])}
{cards(grades, S.L_GRADES)}
{cards(guides, S.L_COMPARE)}
{cards(proc, S.L_PROCESS_PAGES)}
</div>
{B.cta()}'''
    return B.page(f'{d["page"]}.html', d["title"], d["desc"], doc,
                  schema=[bc, {"@type": "ItemList", "itemListElement": items}])


def build_all(build_module):
    global B
    B = build_module
    made = [build_chennai(), build_hub(), build_converter()]
    made += [build_process(k, v) for k, v in S.PROCESS_PAGES.items()]
    made += [build_grade(g) for g in S.GRADES]
    made += [build_guide(g) for g in S.GUIDES]
    return made


# ------------------------------------------------------- index files -------

def write_index_files(build_module):
    root = build_module.ROOT
    urls = "".join(
        f"  <url><loc>{build_module.url_of(p)}</loc><lastmod>{m}</lastmod></url>\n"
        for p, m in build_module.SITEMAP)
    with open(os.path.join(root, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                 '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                 f"{urls}</urlset>\n")
    with open(os.path.join(root, "robots.txt"), "w", encoding="utf-8") as fh:
        if C.NOINDEX:
            fh.write("User-agent: *\nDisallow: /\n")
        else:
            fh.write(f"User-agent: *\nAllow: /\n\nSitemap: {S.SITE_URL}/sitemap.xml\n")

    lines = [f"# {plain(C.NAME)}", "",
             f"> {plain(C.DESCRIPTION)}", "",
             f"Address: {plain(C.ADDRESS_ONE_LINE)}. Phone: {C.PHONE}. "
             f"Email: {C.EMAIL}.", "", "## Main pages"]
    for h, l in C.NAV + [C.CONTACT_PAGE]:
        lines.append(f"- [{plain(l)}]({build_module.url_of(h)})")
    lines.append(f"- [{plain(S.CHENNAI['h1'])}]({S.SITE_URL}/{S.CHENNAI['page']})")
    lines += ["", "## Processes"]
    lines += [f"- [{plain(v['h1'])}]({S.SITE_URL}/{v['page']}): {plain(v['lede'])}"
              for v in S.PROCESS_PAGES.values()]
    lines += ["", "## Hardness by grade"]
    lines += [f"- [{plain(g['name'])} hardness]({S.SITE_URL}/{g['page']}): {plain(g['answer'])}"
              for g in S.GRADES]
    lines += ["", "## Tools and comparisons",
              f"- [{plain(S.CONVERTER['h1'])}]({S.SITE_URL}/{S.CONVERTER['page']})"]
    lines += [f"- [{plain(g['h1'])}]({S.SITE_URL}/{g['page']})" for g in S.GUIDES]
    with open(os.path.join(root, "llms.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
