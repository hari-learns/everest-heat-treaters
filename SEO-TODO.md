# SEO-TODO — everestheattreaters.com

## 2026-12-11 — daily run: 2 new grade pages, converter retitled

**Research (~$0.09, DataForSEO India volumes; Google India suggestions free):**
2,489 suggestions, 732 kept for steel grades, processes, local and hardness
scales, 245 with volume. Files in `~/Documents/projects/everest-heat-treaters-notes/research/` (`ac-2026-12-11.csv`,
`volumes-2026-12-11.csv`). Biggest: "rockwell c hardness" 4,400; "induction
hardening" 1,300; "brinell hardness to hrc" 1,300; "hardening process" 1,300;
"tempering process" 880. Missing grades: EN9 330, OHNS 320, EN1A 290,
EN353 160, 42CrMo4 150, EN36 70.

| Item | Status | Date |
|---|---|---|
| /en9-hardness: supply 180–230 BHN (stockist datasheet), 30–40 HRC our range (materials table), vs EN8 | live | 2026-12-11 |
| /en1a-hardness: equivalents 230M07, 11SMn30/1.0715, 9SMn28, SAE 1213/1215 (Smiths Metal, Lucefin), 107–169 BHN (11SMn30), 1.5–2 mm case from our six-hour soak | live | 2026-12-11 |
| /en19-hardness: FAQ "Is EN19 the same as 4140 / 42CrMo4, and can it be hardened?" | live | 2026-12-11 |
| /hardness-conversion-chart: title and h1 lead with "Brinell to Rockwell C (HRC)" (4,400 + 1,300 searches); facts unchanged, date kept | live | 2026-12-11 |
| Links to the new pages from EN8, C45, hardening and tempering, case hardening, materials, guides hub | live | 2026-12-11 |
| Per-page dates: `PAGE_DATES` in content_seo.py feeds the byline, Article schema and sitemap lastmod; only changed pages move | live | 2026-12-11 |
| Build with a Python that has Pillow (system python3 lacks it, which drops image width/height on every page): `~/Documents/projects/listing-studio/.venv/bin/python build.py` | note | 2026-12-11 |
| Spam check (folder mirror of the flat site) exit 0; verify.py all checks passed | done | 2026-12-11 |
| Pushed 368969c; GitHub Pages live: 4 pages 200, sitemap 37 URLs; IndexNow 200 (6 URLs) | done | 2026-12-11 |
| Only the site is public now: built into docs/, GitHub Pages switched from main / to main /docs (owner OK 11 Dec). SEO-TODO.md, README.md, build.py return 404; all pages 200. Old root copies backed up in everest-heat-treaters-notes/old-root-site-2026-12-11 | done | 2026-12-11 |
| EN353 page: held, sources disagree on its chemistry and equivalent (815M17 vs 655M13); question 2 in the client question file (notes folder) | blocked: client | 2026-12-11 |
| OHNS page (320/month): not in their materials list; question 1 | blocked: client | 2026-12-11 |
| Not doing: induction hardening, nitriding, vacuum hardening pages (they don't run these processes) | not doing | 2026-12-11 |
| Search Console and Bing Webmaster still not set up (needs the owner's Google sign-in); nothing to request indexing with until then | blocked: login | 2026-12-11 |

**Next run candidates:** EN36 and SAE 8620 grade pages (they case harden
both; sourced case and core values needed), a "hardening process" explainer
only if it says something the hardening-and-tempering page doesn't (else
deepen that page), EN353 and OHNS once the client answers.


## 2026-12-07 — search pages shipped

**Research (DataForSEO, India, ~$0.11):** Everest was not in the top 20 for any
buyer search. The Google map pack for "heat treatment Chennai" shows Devi Metal
Process, AHTPL, Star, Ambattur Heat Treaters, Madras Heat Treaters; organic is
all directories (Justdial and similar). Grade hardness searches are ranked by
weak pages (ResearchGate, Scribd, small trader blogs) and are winnable.

**Shipped (27 new pages):**
- `/heat-treatment-chennai`: service + location page
- 8 process pages: hardening-and-tempering, case-hardening, stress-relieving,
  annealing, normalising, solution-annealing, precipitation-hardening, stabilising
- 12 grade pages: en8, en19, en24, en31, c45, 16mncr5, 20mncr5, d2, h13,
  17-4-ph, ss-304-316, ss-410-420 (`-hardness`)
- `/hardness-conversion-chart`: working HRC/HB/HV converter (ASTM E140 table)
- 4 comparisons: hardening-vs-tempering, annealing-vs-normalising,
  case-hardening-vs-through-hardening, carburising-vs-nitriding
- `/heat-treatment-guides`: hub
- Site-wide: canonical, og:url, LocalBusiness JSON-LD on every page,
  sitemap.xml with lastmod, robots.txt, llms.txt, footer Guides column,
  links from processes and materials pages

**Same day, second pass:** every search page rewritten to read as a written
article: byline and date, an opening that answers in plain sentences, headings
written for that page, what we do with it at the works, questions written out
(not folded), and a closing paragraph with links in place of link-card grids.
Grade and comparison tables stack on phones.

**Done after deploy:**
- [x] IndexNow pinged (key file `53f507a32e7f99303bc07177b0e01cb0.txt` at root)

**Needs the user (login):**
- [ ] Google Search Console: add property everestheattreaters.com (DNS or HTML
      file), submit `https://everestheattreaters.com/sitemap.xml`, request
      indexing for /heat-treatment-chennai, /hardness-conversion-chart, /en8-hardness
- [ ] Bing Webmaster Tools: import from GSC

**Needs the client:**
- [ ] Google reviews: 8 reviews (5.0) vs competitors' 18-57. The map pack is
      where the Chennai buyers click. Ask every repeat customer for one review;
      target 25 in 3 months.
- [ ] Google Business Profile: website link to /heat-treatment-chennai or home,
      categories "Heat treatment service" + "Metal finisher", add photos monthly
- [ ] Justdial / IndiaMART / TradeIndia listings with the same name, address,
      phone and a link back (the directories own page 1)

**Check in 4-6 weeks:**
- [ ] GSC coverage: all 35 URLs indexed?
- [ ] Positions for "en8 hardness", "hardness conversion chart",
      "heat treatment chennai", "stress relieving chennai"
- [ ] Next pages if grade pages pick up: EN36, EN353, SAE 8620, OHNS, SS 431
