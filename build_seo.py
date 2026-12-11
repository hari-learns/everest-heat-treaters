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
    """One plain sentence about a page, for the guides list."""
    first = lambda t: t.split(". ")[0].rstrip(".") + "."
    if page in GRADE_BY_PAGE:
        return first(GRADE_BY_PAGE[page]["answer"])
    if page in GUIDE_BY_PAGE:
        return first(GUIDE_BY_PAGE[page]["lede"])
    for v in S.PROCESS_PAGES.values():
        if v["page"] == page:
            return first(v["lede"])
    if page == S.CONVERTER["page"]:
        return S.CONVERTER_BLURB
    return ""


# ------------------------------------------------------------- pieces ------

ART = S.ARTICLE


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


def date_of(page):
    """The date a page was written or its facts last changed (ISO), and the same date for people."""
    d = S.PAGE_DATES.get(page, S.LASTMOD)
    y, m, dd = (int(x) for x in d.split("-"))
    months = ["January", "February", "March", "April", "May", "June", "July", "August",
              "September", "October", "November", "December"]
    return d, f"{dd} {months[m - 1]} {y}"


def article_ld(page, title, desc):
    iso, _ = date_of(page)
    return {"@type": "Article", "headline": plain(title)[:110],
            "description": plain(desc),
            "url": f"{S.SITE_URL}/{page}", "mainEntityOfPage": f"{S.SITE_URL}/{page}",
            "datePublished": S.PAGE_FIRST.get(page, iso), "dateModified": iso,
            "inLanguage": "en-IN",
            "author": {"@id": S.SITE_URL + "/#business"},
            "publisher": {"@id": S.SITE_URL + "/#business"}}


def sec(h, inner):
    return f'<section class="art__sec"><h2 class="art__h">{h}</h2>{inner}</section>'


def paras(xs):
    return f'<div class="prose prose--lg">{"".join(f"<p>{x}</p>" for x in xs)}</div>'


def faq_block(faq, heading):
    """Questions written out in full, the way an article ends, not folded away."""
    if not faq:
        return "", None
    items = "".join(f'<h3 class="art__q">{q}</h3><p>{a}</p>' for q, a in faq)
    ld = {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": plain(q),
         "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faq]}
    return sec(heading, f'<div class="prose prose--lg art__faq">{items}</div>'), ld


def next_para(page):
    text = ART.get(page, {}).get("next")
    return f'<p class="art__next">{text}</p>' if text else ""


def prose_sections(sections):
    return "".join(sec(h, paras(ps)) for h, ps in sections)


def words(htm):
    import re
    return len(re.sub(r"<[^>]+>", " ", htm).split())


def head(h1, lede, trail_nav, byline="", image=None):
    media = (f'<div class="subhero__media">{B.img(image, "", eager=True, sizes="100vw")}</div>'
             if image else "")
    return f'''
<section class="subhero{"" if image else " subhero--plain"} subhero--art">
  {media}
  <div class="wrap subhero__in">
    {trail_nav}
    <h1 class="h1">{h1}</h1>
    <p class="lede">{lede}</p>
    {byline}
  </div>
</section>'''


def byline(body_html, lede, page=None):
    mins = max(2, round((words(body_html) + words(lede)) / 200))
    iso, shown = date_of(page) if page else (S.LASTMOD, S.PUBLISHED)
    return (f'<p class="byline"><span>{S.BYLINE}</span>'
            f'<span><time datetime="{iso}">{shown}</time></span>'
            f'<span>{mins} {S.MIN_READ}</span></p>')


def finish(page, title, desc, h1, lede, trail, body, image=None, extra=(), article=True):
    nav, bc = crumbs(trail)
    body = body + next_para(page)
    doc = f'''{head(h1, lede, nav, byline(body, lede, page), image)}
<article class="wrap wrap--narrow art">
{body}
</article>
{B.cta()}'''
    schema = [bc] + ([article_ld(page, title, desc)] if article else []) + [x for x in extra if x]
    return B.page(f"{page}.html", title, desc, doc, schema=schema, lastmod=date_of(page)[0])


# -------------------------------------------------------------- pages ------

def build_process(slug, d):
    p = PROC_BY_SLUG[slug]
    art = ART.get(d["page"], {})
    faq_html, faq_ld = faq_block(d["faq"], art.get("faq_h", S.L_QUESTIONS))
    ours = sec(art["ours_h"], paras(art["ours"])) if art.get("ours") else ""
    body = f'''
{prose_sections(d["sections"])}
{ours}
{faq_html}
<p class="art__back"><a class="link" href="processes.html#{slug}">{S.L_BACK_TO_ALL}</a></p>'''
    return finish(d["page"], d["title"], d["desc"], d["h1"], d["lede"],
                  [(S.L_HOME, "index"), (S.L_PROCESSES, "processes"), (d["h1"], d["page"])],
                  body, image=p["image"], extra=[faq_ld])


def build_grade(g):
    art = ART[g["page"]]
    rows = "".join(
        f'<tr><th scope="row">{c}</th><td class="mono" data-l="{S.L_COLS[1]}">{hb}</td>'
        f'<td class="mono" data-l="{S.L_COLS[2]}">{hrc}</td>'
        f'<td class="dt__note">{note}</td></tr>'
        for c, hb, hrc, note in g["rows"])
    cols = "".join(f'<th scope="col">{x}</th>' for x in S.L_COLS)
    faq_html, faq_ld = faq_block(g["faq"], f'Questions about {g["name"]}')
    body = f'''
<section class="art__sec art__open">{paras(art["intro"])}</section>
{sec(art["table_h"], f'<div class="prose prose--lg"><p>{art["table_intro"]}</p></div>'
     f'<div class="tablewrap"><table class="dt dt--grade"><thead><tr>{cols}</tr></thead><tbody>{rows}</tbody></table></div>')}
{sec(art["notes_h"], paras(art["notes"]))}
{sec(art["ours_h"], paras(art["ours"]))}
{faq_html}'''
    return finish(g["page"], g["title"], g["desc"], f'{g["name"]} hardness', g["lede"],
                  [(S.L_HOME, "index"), (S.L_GUIDES, S.HUB["page"]),
                   (f'{g["name"]} hardness', g["page"])],
                  body, extra=[faq_ld])


def build_guide(g):
    art = ART[g["page"]]
    a, b = g["cols"]
    rows = "".join(f'<tr><th scope="row">{k}</th><td>{x}</td><td>{y}</td></tr>'
                   for k, x, y in g["table"])
    faq_html, faq_ld = faq_block(g["faq"], art.get("faq_h", S.L_QUESTIONS))
    first, rest = g["sections"][:1], g["sections"][1:]
    table = sec(art["table_h"],
                f'<div class="tablewrap"><table class="dt dt--vs"><thead><tr>'
                f'<th scope="col"><span class="sr">{S.L_ASPECT}</span></th>'
                f'<th scope="col">{a}</th><th scope="col">{b}</th></tr></thead>'
                f'<tbody>{rows}</tbody></table></div>')
    body = f'''
{prose_sections(first)}
{table}
{prose_sections(rest)}
{faq_html}'''
    return finish(g["page"], g["title"], g["desc"], g["h1"], g["lede"],
                  [(S.L_HOME, "index"), (S.L_GUIDES, S.HUB["page"]), (g["h1"], g["page"])],
                  body, extra=[faq_ld])


def build_converter():
    d = S.CONVERTER
    art = ART[d["page"]]
    table = "".join(
        f'<tr><th scope="row">{c}</th><td class="mono">{v}</td>'
        f'<td class="mono">{h if h else "&mdash;"}</td></tr>' for c, v, h in S.CONVERSION)
    cols = "".join(f'<th scope="col">{x}</th>' for x in S.L_TABLE_COLS)
    data = esc(json.dumps([[c, v, h] for c, v, h in S.CONVERSION], separators=(",", ":")))
    opts = "".join(f'<option value="{k}">{l}</option>' for k, l in S.L_SCALES)
    outs = "".join(f'<div class="conv__out"><span>{l}</span><b data-conv-out="{k}">&mdash;</b></div>'
                   for k, l in S.L_SCALES)
    faq_html, faq_ld = faq_block(d["faq"], art["faq_h"])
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
{prose_sections(d["sections"][:1])}
{sec(S.L_TABLE, f'<div class="tablewrap tablewrap--tall"><table class="dt dt--conv"><thead><tr>{cols}</tr></thead><tbody>{table}</tbody></table></div>')}
{prose_sections(d["sections"][1:])}
{sec(S.L_HOW_WE_TEST, paras([d["how_we_test"]]))}
{faq_html}'''
    return finish(d["page"], d["title"], d["desc"], d["h1"], d["lede"],
                  [(S.L_HOME, "index"), (S.L_GUIDES, S.HUB["page"]), (d["h1"], d["page"])],
                  body, extra=[faq_ld])


def build_chennai():
    d = S.CHENNAI
    art = ART[d["page"]]
    services = "".join(
        f'<li><a href="{PROC_PAGE[p["slug"]]}.html">{S.PROCESS_PAGES[p["slug"]]["h1"]}</a>: '
        f'{art["services"][p["slug"]]}</li>'
        for p in C.PROCESSES)
    price = "".join(f"<p><b>{t}.</b> {x}</p>" for t, x in d["price_points"])
    steps = "".join(f"<li><b>{t}.</b> {x}</li>" for t, x in d["steps"])
    faq_html, faq_ld = faq_block(d["faq"], art["faq_h"])
    first, rest = d["sections"][:1], d["sections"][1:]
    body = f'''
{prose_sections(first)}
{sec(art["services_h"], f'<div class="prose prose--lg"><p>{art["services_intro"]}</p>'
     f'<ul class="art__list">{services}</ul><p>{art["services_dont"]}</p></div>')}
{prose_sections(rest)}
{sec(d["price_h"], f'<div class="prose prose--lg"><p>{d["price_intro"]}</p>{price}</div>')}
{sec(d["steps_h"], f'<div class="prose prose--lg"><ol class="art__list">{steps}</ol></div>')}
{faq_html}'''
    return finish(d["page"], d["title"], d["desc"], d["h1"], d["lede"],
                  [(S.L_HOME, "index"), (d["h1"], d["page"])],
                  body, image="g-charge-lift", extra=[faq_ld], article=False)


def hub_list(pages):
    return '<ul class="art__list">' + "".join(
        f'<li><a href="{p}.html">{title_of(p)}</a>. {blurb_of(p)}</li>' for p in pages) + "</ul>"


def build_hub():
    d = S.HUB
    proc = [v["page"] for v in S.PROCESS_PAGES.values()]
    grades = [g["page"] for g in S.GRADES]
    guides = [g["page"] for g in S.GUIDES]
    nav, bc = crumbs([(S.L_HOME, "index"), (S.L_GUIDES, d["page"])])
    items = [{"@type": "ListItem", "position": i + 1, "url": f"{S.SITE_URL}/{p}"}
             for i, p in enumerate([S.CONVERTER["page"]] + grades + guides + proc)]
    body = f'''
{sec(S.CONVERTER["eyebrow"].capitalize(), f'<div class="prose prose--lg">{hub_list([S.CONVERTER["page"]])}</div>')}
{sec(S.L_GRADES, f'<div class="prose prose--lg">{hub_list(grades)}</div>')}
{sec(S.L_COMPARE, f'<div class="prose prose--lg">{hub_list(guides)}</div>')}
{sec(S.L_PROCESS_PAGES, f'<div class="prose prose--lg">{hub_list(proc)}</div>')}'''
    doc = f'''{head(d["h1"], d["lede"], nav, byline(body, d["lede"]))}
<div class="wrap wrap--narrow art">
{body}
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
