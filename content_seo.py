#!/usr/bin/env python3
"""Copy for the search pages: the Chennai services page, one page per process,
the grade hardness pages, the hardness converter and the comparison guides.

Like content.py, this holds words and numbers only; build_seo.py lays them out.

RULES FOR THIS FILE
  - No process temperatures. The client asked (Sep 2026) that none appear on
    the site. Hardness, case depth and times they gave us are fine.
  - Only processes Everest runs. Induction, nitriding and vacuum are named
    only to say plainly that Everest does not do them.
  - Hardness figures are standard published values (BS 970, EN 10083,
    EN 10084, ISO 683-17, ASTM A240 / A564, ASTM E140 / IS 4258) or the
    "typical result" column of MATERIALS in content.py. Where a value depends
    on section size, the page says so.
  - Titles and descriptions are plain text (they are escaped); body strings
    are HTML.
"""

SITE_URL = "https://everestheattreaters.com"
LASTMOD = "2026-12-07"   # date these pages were written / last changed
# Pages written or whose facts changed after 7 Dec 2026: their own date (byline, Article schema, sitemap).
# Change a date only when the facts on that page change.
PAGE_DATES = {
    "en9-hardness": "2026-12-11",
    "en1a-hardness": "2026-12-11",
    "en19-hardness": "2026-12-11",   # added: EN19 vs 4140 / 42CrMo4
}
# First publication date, where it differs from the date above.
PAGE_FIRST = {"en19-hardness": "2026-12-07"}

# Structured data for the business, used on every page.
STREET = "S. No. 315/1, Meppur Road, Malayambakkam, Nazarathpettai"
CITY = "Chennai"
POSTCODE = "600123"
REGION = "Tamil Nadu"
FOUNDED = "2005"
MAPS_URL = "https://www.google.com/maps?cid=17007817243602852752"
OPENING_HOURS = "Mo-Sa 09:00-19:00"

# ------------------------------------------------------------ the hub ------

HUB = dict(
    page="heat-treatment-guides",
    title="Heat Treatment Guides, Grade Hardness & Conversion Chart | Everest Heat Treaters",
    desc="Plain-English guides to heat treatment from a Chennai heat treater: "
         "process pages, hardness by steel grade (EN8, EN19, EN24, EN31, C45 "
         "and more), a hardness converter and side-by-side comparisons.",
    eyebrow="Guides",
    h1="Heat treatment, explained by the people who do it",
    lede="What each process does, what hardness each grade reaches, and how "
         "to convert between Rockwell, Brinell and Vickers. Written on the "
         "furnace floor in Chennai, for buyers, designers and students.",
)

# ------------------------------------------------------ chennai page -------

CHENNAI = dict(
    page="heat-treatment-chennai",
    title="Heat Treatment Services in Chennai | Everest Heat Treaters",
    desc="ISO 9001:2015 heat treatment company in Chennai since 2005: hardening "
         "and tempering, case hardening, annealing, normalising, stress "
         "relieving and solution annealing, with a hardness report on every batch.",
    eyebrow="Chennai &middot; Since 2005",
    h1="Heat treatment services in Chennai",
    lede="A commercial heat treatment works in Nazarathpettai, on the western "
         "edge of Chennai, treating steel and stainless parts for manufacturers "
         "since 2005. ISO 9001:2015 certified, about 200 tonnes a month, and "
         "a hardness report with every batch.",
    facts=[
        ("2005", "Treating metal in Chennai since"),
        ("200 t", "Through the furnaces every month"),
        ("1,000 kg", "Per furnace charge"),
        ("3 m", "Longest part, in the bogie hearth"),
    ],
    sections=[
        ("Where we are",
         ["The works is on Meppur Road in Malayambakkam, Nazarathpettai, just "
          "off the Chennai&ndash;Bengaluru highway near Poonamallee. That puts "
          "it a short drive from the industrial belts at Thirumazhisai, "
          "Irungattukottai, Sriperumbudur and Oragadam, and within easy reach "
          "of the rest of the city.",
          "Most customers send work in on their own vehicle with a delivery "
          "challan and collect it with the test report. Parts also come in "
          "from across Tamil Nadu and further afield."]),
        ("What we treat",
         ["Carbon, alloy and tool steels, stainless steels and special alloys: "
          "shafts, gears, pins, bushes, valve bodies and trim, forgings, "
          "castings and welded fabrications. Batches run from a single "
          "prototype to steady production.",
          "About 200 tonnes a month goes through the furnaces, in charges of "
          "800 to 1,000 kg. The bogie hearth takes parts up to 3 metres long, "
          "and case hardening runs in our own gas carburising pit furnaces. "
          "Hardness is tested in-house on Rockwell, Brinell and optical "
          "Brinell machines."]),
    ],
    price_h="What sets the price per kg",
    price_intro="Commercial heat treatment in Chennai is usually charged by "
                "weight, and there is no single rate per kg. These are the "
                "things that move it, so you know what to send for a firm quote:",
    price_points=[
        ("The process", "A short stress relieving cycle costs less than case "
         "hardening, which needs hours of carburising before it is hardened."),
        ("The grade and section", "Thick sections and high-alloy grades need "
         "longer soaks, and some grades need an extra step."),
        ("The quantity", "A full charge spreads the furnace time; a few "
         "small pieces can sometimes ride with a compatible batch."),
        ("What you need back", "Straightening, case-depth checks or a "
         "microstructure report add work beyond the standard hardness report."),
    ],
    steps_h="Sending work to us",
    steps=[
        ("Tell us the job", "Grade, weight, size and the hardness or case "
         "depth you need. A drawing helps most."),
        ("Get a quote and a date", "We confirm the process, the price and a "
         "realistic delivery date. Conventional work is usually two to three days."),
        ("Send the parts", "With your delivery challan. Each lot is logged on "
         "arrival so it never mixes with another customer&rsquo;s."),
        ("Collect with the report", "Every batch goes back with its hardness "
         "report from our in-house Rockwell and Brinell testers."),
    ],
    faq=[
        ("Do you take small quantities?",
         "Yes. Single pieces, prototypes and trial lots are normal work here."),
        ("What is the turnaround?",
         "Most conventional work takes two to three days. Long cycles such as "
         "deep case hardening take longer, and we give you the date when we quote."),
        ("Do you do induction hardening, nitriding or vacuum hardening?",
         "No. We run hardening and tempering, gas carburising, annealing, "
         "normalising, stress relieving, solution annealing, age hardening and "
         "stabilising. If your part needs one of the others we will tell you so."),
        ("Can you tell me which treatment my part needs?",
         "Yes. Tell us what the part does and how it fails, and our "
         "metallurgist will specify the treatment."),
    ],
)

# ------------------------------------------------------ process pages ------
# Keyed by the slug in content.PROCESSES. Each page goes deeper than the
# section on processes.html and links back to it.

PROCESS_PAGES = {
    "hardening-tempering": dict(
        page="hardening-and-tempering",
        title="Hardening and Tempering of Steel in Chennai | Everest Heat Treaters",
        desc="Hardening and tempering (quench and temper) for EN8, EN19, EN24, "
             "EN31, C45, 410 and tool steels in Chennai. Oil quenched, tempered "
             "to the hardness on your drawing, with a test report.",
        h1="Hardening and tempering",
        lede="Quench and temper: the treatment that turns a medium-carbon or "
             "alloy steel into a strong, tough part at exactly the hardness the "
             "drawing asks for.",
        sections=[
            ("Why steel is hardened, then tempered",
             ["When steel is heated through its transformation range and then "
              "cooled fast, it forms martensite, the hardest structure the "
              "grade can reach. As-quenched martensite is also brittle and full "
              "of stress, so a hardened part is never used as it comes out of "
              "the quench.",
              "Tempering reheats it to a lower temperature. The higher the "
              "tempering temperature, the more hardness is traded for "
              "toughness. That is how the same EN24 bar can leave as a 30 HRC "
              "shaft or a 45 HRC pin: the hardening is the same, the tempering "
              "is not."]),
            ("When you need it",
             ["Shafts, axles, pins, studs, bolts, gears in through-hardening "
              "grades, tool and die parts, and anything that must carry load "
              "without bending or wearing quickly. If your drawing gives a "
              "hardness in HRC or BHN for a medium-carbon or alloy steel, this "
              "is usually the treatment behind it."]),
            ("What limits the hardness",
             ["Carbon content sets how hard the steel can get; alloying sets how "
              "deep that hardness goes into a thick section. Plain carbon steels "
              "such as EN8 and C45 harden only near the surface of a thick bar, "
              "while EN19 and EN24 harden much deeper. If a hardness is asked "
              "for that the grade and section cannot reach, we tell you before "
              "the batch runs."]),
        ],
        guides=["hardening-vs-tempering", "case-hardening-vs-through-hardening"],
        faq=[
            ("Is hardening and tempering the same as quenching and tempering?",
             "Yes. Both names describe the same two steps: harden by quenching, "
             "then temper to the required hardness."),
            ("Which quench do you use?",
             "Oil for most alloy and carbon steels, water where the grade needs "
             "it. Both tanks are stirred by impellers so the whole charge cools evenly."),
            ("Will the part distort?",
             "Some movement is normal in any quench. Long, thin or uneven "
             "sections move most; tell us the straightness you need and we will "
             "say what is realistic."),
        ],
    ),
    "case-hardening": dict(
        page="case-hardening",
        title="Case Hardening & Gas Carburising Services in Chennai | Everest Heat Treaters",
        desc="Gas carburising and case hardening in pit furnaces in Chennai for "
             "EN36, EN353, SAE 8620, 16MnCr5, 20MnCr5 and EN1A. Hard 58–62 HRC "
             "case over a tough core, case depth to your drawing.",
        h1="Case hardening and gas carburising",
        lede="A hard, wear-resistant skin over a tough core. Carbon is diffused "
             "into the surface in our gas carburising pit furnaces, then the "
             "part is hardened and tempered.",
        sections=[
            ("How case hardening works",
             ["Low-carbon steels stay tough but cannot get very hard. "
              "Carburising soaks the part in a carbon-rich atmosphere so carbon "
              "diffuses into the surface. After hardening, only that "
              "carbon-rich layer, the case, becomes hard, typically 58&ndash;62 "
              "HRC, while the core stays tough enough to take shock.",
              "Case depth is set mainly by time at temperature. At our works a "
              "six-hour soak gives a case of about 1.5 to 2 mm; longer cycles "
              "go deeper."]),
            ("Where it is used",
             ["Gears and pinions, cam and pin surfaces, sprockets, splined "
              "shafts, bushes and wear parts: anything that must resist "
              "surface wear and contact load without snapping."]),
            ("Case only, for machining",
             ["When a part needs carbon in the surface but must be machined "
              "before it is hardened, we carburise and let it cool in the "
              "furnace. It comes out soft enough to machine and is hardened later."]),
        ],
        guides=["case-hardening-vs-through-hardening", "carburising-vs-nitriding"],
        faq=[
            ("What case depth can you give?",
             "About 1.5 to 2 mm from a six-hour soak, and deeper with longer "
             "cycles. Tell us the effective case depth on your drawing."),
            ("Which steels can be case hardened?",
             "Low-carbon and case-hardening grades: EN1A, EN36, EN353, SAE 8620, "
             "16MnCr5, 20MnCr5 and similar."),
            ("Do you offer nitriding?",
             "No, we carburise. Nitriding is a different process; our guide on "
             "carburising vs nitriding explains when each suits."),
        ],
    ),
    "stress-relieving": dict(
        page="stress-relieving",
        title="Stress Relieving & Post Weld Heat Treatment (PWHT) in Chennai | Everest Heat Treaters",
        desc="Furnace stress relieving and post weld heat treatment (PWHT) for "
             "weldments, valve bodies, castings and fabrications up to 3 m long "
             "in our bogie hearth furnace in Chennai.",
        h1="Stress relieving and post weld heat treatment",
        lede="Welding, heavy machining and forming leave stress locked inside a "
             "part. Stress relieving lets it go without changing the hardness, "
             "so the part keeps its shape and does not crack later.",
        sections=[
            ("What stress relieving does",
             ["The part is heated slowly to a temperature below its "
              "transformation range, held until the whole section is even, and "
              "cooled slowly. The structure and hardness stay as they were; only "
              "the residual stress relaxes.",
              "Without it, a welded frame can spring out of line when it is "
              "machined, and a weld can crack in service."]),
            ("Post weld heat treatment (PWHT)",
             ["PWHT is stress relieving done after welding, usually because a "
              "code or the welding procedure requires it. We run it in the "
              "furnace, where the whole part, base metal and weld together, "
              "comes up and down evenly. The bogie hearth takes work up to "
              "3,000 &times; 900 &times; 450 mm."]),
            ("Typical work",
             ["Valve bodies with weld build-up, fabricated frames and brackets, "
              "castings, heavily machined parts and anything that must hold "
              "tight dimensions after machining."]),
        ],
        guides=["annealing-vs-normalising"],
        faq=[
            ("Does stress relieving reduce hardness?",
             "It is done below the temperature that changes the structure, so "
             "hardness is essentially unchanged."),
            ("Do you do on-site PWHT?",
             "No. We do furnace PWHT at our works, for parts that fit our "
             "furnaces."),
            ("What decides the cycle?",
             "The base material, the weld and the welding procedure or code you "
             "are working to. Send us the WPS if you have one."),
        ],
    ),
    "annealing": dict(
        page="annealing",
        title="Annealing of Steel — Process and Services in Chennai | Everest Heat Treaters",
        desc="Annealing makes steel soft for machining and forming. Furnace "
             "annealing for carbon, alloy and 410 stainless steels, forgings and "
             "castings in Chennai.",
        h1="Annealing",
        lede="Annealing is the softest a steel gets. It removes hardness left by "
             "forging, cold work or an earlier treatment, so the part machines "
             "and forms easily.",
        sections=[
            ("The annealing process",
             ["The steel is heated to its annealing temperature, held until it "
              "is even all the way through, and then cooled very slowly, inside "
              "the furnace. That slow cool is what leaves it soft and free of "
              "internal stress.",
              "High-carbon steels such as EN31 get a spheroidising anneal, "
              "which turns the carbides into small rounded particles and gives "
              "the best machinability before hardening."]),
            ("When to anneal",
             ["Before machining a forging that came out too hard, before cold "
              "forming, to correct a part that was hardened by mistake, or to "
              "reset a part so it can be hardened again."]),
        ],
        guides=["annealing-vs-normalising"],
        faq=[
            ("What is the difference between annealing and normalising?",
             "Both heat the steel above its transformation range. Annealing "
             "cools slowly in the furnace for maximum softness; normalising "
             "cools in air for a finer, more even grain."),
            ("Can stainless steel be annealed?",
             "Yes. Martensitic grades like 410 are annealed and furnace cooled. "
             "Austenitic grades like 304 and 316 get solution annealing instead."),
        ],
    ),
    "normalising": dict(
        page="normalising",
        title="Normalising (Normalizing) & Tempering of Forgings in Chennai | Everest Heat Treaters",
        desc="Normalising and tempering of forgings, castings and carbon steels "
             "in Chennai: a refined, uniform grain after forging, held for the "
             "section thickness and cooled in air.",
        h1="Normalising and tempering",
        lede="Normalising (normalizing in American spelling) refines the coarse, "
             "uneven grain left by forging or casting, so the steel machines "
             "evenly and responds predictably to any later treatment.",
        sections=[
            ("The normalising process",
             ["The part is heated above its transformation range, held for a "
              "time set by its thickness, and cooled in still air. Air cooling "
              "is faster than the furnace cool of annealing, which gives a finer, "
              "more uniform grain and slightly higher strength.",
              "At our works a 50 mm section holds about two hours before it "
              "comes out to cool. Where the specification asks, the part is "
              "tempered afterwards."]),
            ("When to normalise",
             ["After forging, almost always; after casting, for steel castings; "
              "and before hardening, so the hardening response is even. Railway "
              "and heavy-engineering forgings are a large part of this work."]),
        ],
        guides=["annealing-vs-normalising"],
        faq=[
            ("Normalising or normalizing?",
             "Same process. Normalising is the British and Indian spelling; "
             "normalizing is American."),
            ("Why temper after normalising?",
             "Some grades and specifications ask for it, to relieve stress and "
             "bring hardness into a set range."),
        ],
    ),
    "solution-annealing": dict(
        page="solution-annealing",
        title="Solution Annealing of Stainless Steel (304, 316, 321, 347) in Chennai | Everest Heat Treaters",
        desc="Solution annealing of austenitic stainless steel in Chennai: "
             "restores corrosion resistance after welding and relieves induced "
             "magnetism. Quenched within 20 seconds of leaving the furnace.",
        h1="Solution annealing of stainless steel",
        lede="For austenitic, non-magnetic stainless steels such as 304, 316, 321 "
             "and 347. It dissolves carbides back into the metal and a fast "
             "quench keeps them there, restoring corrosion resistance.",
        sections=[
            ("Why stainless needs solution annealing",
             ["Welding, hot work or a long time at the wrong temperature can let "
              "chromium carbides form along the grain boundaries. The metal "
              "next to them loses chromium and can corrode from the inside, a "
              "problem called sensitisation.",
              "Solution annealing heats the steel high enough to dissolve those "
              "carbides, then quenches it fast so they cannot form again. It "
              "also softens the steel and relieves the magnetism that welding "
              "and cold work bring into austenitic grades."]),
            ("How we run it",
             ["The charge is held for a time set by thickness, often around two "
              "hours, and goes from the furnace into the quench within 20 seconds. "
              "That speed is what fixes the structure."]),
        ],
        guides=[],
        faq=[
            ("Does solution annealing harden stainless steel?",
             "No. Austenitic stainless cannot be hardened by heat treatment; "
             "solution annealing leaves it at its softest, most corrosion-resistant state."),
            ("Will it remove magnetism from 304 or 316?",
             "Yes, magnetism induced by welding or cold work is relieved."),
        ],
    ),
    "age-hardening": dict(
        page="precipitation-hardening",
        title="Age Hardening & Precipitation Hardening (17-4 PH, 718) in Chennai | Everest Heat Treaters",
        desc="Age hardening and precipitation hardening of 17-4 PH stainless and "
             "718 nickel alloy in Chennai, to conditions such as H900, H1025 and "
             "H1150, solution treated first.",
        h1="Age hardening and precipitation hardening",
        lede="Some alloys do not harden by quenching. They are solution treated, "
             "then held for long periods at a lower temperature while fine "
             "particles form inside the metal and raise its strength.",
        sections=[
            ("How precipitation hardening works",
             ["After solution treatment the alloying elements are dissolved "
              "evenly in the metal. During ageing they come out as particles "
              "far too small to see, which block the movement that lets metal "
              "deform. The result is high strength and hardness without a quench.",
              "The ageing condition decides the balance. For 17-4 PH, H900 is "
              "the hardest and strongest, and H1150 the toughest and softest."]),
            ("How we run it",
             ["Take 718: after solution treatment it soaks for ten hours at the "
              "first ageing step, is furnace cooled to the second, held there "
              "for eight hours, and then air cooled. 17-4 PH and the other PH "
              "stainless steels are aged to the condition your drawing names."]),
        ],
        guides=[],
        faq=[
            ("Is age hardening the same as precipitation hardening?",
             "Yes. The two names describe the same process."),
            ("Which grades do you age harden?",
             "17-4 PH and other PH stainless steels, and nickel alloys such as 718."),
        ],
    ),
    "stabilising": dict(
        page="stabilising",
        title="Stabilising Heat Treatment for 321 and 347 Stainless | Everest Heat Treaters",
        desc="Stabilising heat treatment of titanium- and niobium-stabilised "
             "stainless steels F321 and F347, protecting against grain-boundary "
             "corrosion in welded and high-temperature service.",
        h1="Stabilising heat treatment",
        lede="For the stabilised stainless grades 321 and 347, which carry "
             "titanium or niobium. Stabilising lets those elements lock up the "
             "carbon before chromium can.",
        sections=[
            ("Why stabilise",
             ["In ordinary stainless steel, carbon can combine with chromium at "
              "the grain boundaries, leaving the steel open to corrosion there. "
              "Titanium in 321 and niobium in 347 bond with carbon more readily "
              "than chromium does. A stabilising treatment makes sure they do, "
              "so the chromium stays where it protects the steel.",
              "It matters most for parts that are welded or that run hot in "
              "service, such as valve and process-plant components."]),
            ("How we run it",
             ["We stabilise F321 and F347 to the cycle their specification sets, "
              "and report the result with the batch."]),
        ],
        guides=[],
        faq=[
            ("Which grades need stabilising?",
             "Mainly 321 (titanium stabilised) and 347 (niobium stabilised), "
             "including forged F321 and F347."),
        ],
    ),
}

# --------------------------------------------------------- grade pages -----
# rows: (condition, hardness as usually quoted, approx other scale, note)

GRADES = [
    dict(
        page="en8-hardness", name="EN8",
        title="EN8 Hardness in HRC and BHN After Heat Treatment | Everest Heat Treaters",
        desc="EN8 (080M40) hardness by condition: as supplied, annealed, "
             "hardened and tempered (201–255 BHN, condition R) and small "
             "sections at 25–35 HRC. EN8D included. From a Chennai heat treater.",
        aka="080M40 &middot; EN8D is 080A42 &middot; close to C40/C45 and AISI 1040",
        family="Medium-carbon steel",
        lede="EN8 is the everyday medium-carbon engineering steel: shafts, studs, "
             "keys, pins and general machined parts. Here is what hardness it "
             "reaches in each condition, and what it can and cannot do.",
        answer="Hardened and tempered EN8 is usually 201&ndash;255 BHN (BS 970 "
               "condition R), which is up to about 25 HRC. Small sections can be "
               "tempered to 25&ndash;35 HRC. As supplied it is softer, around "
               "150&ndash;210 BHN.",
        rows=[
            ("As rolled or normalised", "150–210 BHN", "below 20 HRC", "The usual supply condition"),
            ("Annealed", "under about 200 BHN", "below 20 HRC", "Softest, for machining"),
            ("Hardened &amp; tempered, condition R", "201–255 BHN", "up to about 25 HRC", "700–850 N/mm² tensile"),
            ("Hardened &amp; tempered, small sections", "250–330 BHN", "25–35 HRC", "Thin sections only"),
            ("As quenched surface, before tempering", "—", "about 50–55 HRC", "Surface only on thick bar"),
        ],
        notes=["EN8 has low hardenability: in a thick bar only the outer layer "
               "hardens fully and the core stays much softer. For high hardness "
               "through a large section, use EN19 or EN24.",
               "EN8D is the same steel with a tighter carbon range (080A42), and "
               "reaches the same values."],
        processes=["hardening-tempering", "normalising", "annealing"],
        related=["c45-hardness", "en19-hardness"],
        faq=[("What is EN8 hardness in HRC?",
              "Hardened and tempered EN8 is usually up to about 25 HRC in "
              "standard bar (201–255 BHN), and 25–35 HRC in small sections."),
             ("Can EN8 be case hardened?",
              "It is not a case-hardening grade. For a hard case over a tough "
              "core, use EN36, SAE 8620, 16MnCr5 or 20MnCr5.")],
    ),
    dict(
        page="en9-hardness", name="EN9",
        title="EN9 Material Hardness in HRC and BHN | Everest Heat Treaters",
        desc="EN9 (070M55) hardness: about 180–230 BHN as supplied, and 30–40 HRC "
             "after hardening and tempering at our Chennai works. How it compares with EN8.",
        aka="070M55 &middot; medium-carbon steel, 0.55% carbon by its BS 970 name",
        family="Medium-carbon steel",
        lede="EN9 is EN8's harder cousin: more carbon, so it reaches a higher "
             "hardness after heat treatment, and wears better. Here is what it "
             "reads in each condition, and where it stops.",
        answer="As supplied, rolled or bright drawn, EN9 is usually 180&ndash;230 "
               "BHN, which is at or below 20 HRC. We harden and temper it to "
               "30&ndash;40 HRC (about 286&ndash;371 BHN), set by what your "
               "drawing asks for.",
        rows=[
            ("As supplied (rolled or cold drawn)", "180–230 BHN", "up to about 20 HRC", "Supplier datasheet range"),
            ("Hardened &amp; tempered at our works", "286–371 BHN", "30–40 HRC", "Our usual range for EN9"),
        ],
        notes=["The 070M55 name carries the chemistry: 55 means about 0.55% carbon "
               "and 070 means about 0.70% manganese. EN8 (080M40) has about 0.40% "
               "carbon, which is why EN9 ends up harder after the same treatment.",
               "Like EN8 it is a plain carbon steel, so a thick bar hardens less in "
               "the core than at the surface. If the whole section has to be hard, "
               "an alloy grade such as EN19 or EN24 is the better choice; tell us "
               "the section and we will say what EN9 can reach.",
               "Supply hardness is from a steel stockist's EN9 datasheet "
               "(180&ndash;230 HB as rolled or drawn); the 30&ndash;40 HRC range is "
               "what we harden and temper EN9 to at the works. The BHN figures are "
               "from the ASTM E140 table in our hardness converter."],
        processes=["hardening-tempering", "normalising", "annealing"],
        related=["en8-hardness", "c45-hardness"],
        faq=[("What is EN9 material hardness in HRC?",
              "Hardened and tempered, we usually take EN9 to 30–40 HRC. As supplied "
              "it is about 180–230 BHN, which is at or below 20 HRC."),
             ("Is EN9 harder than EN8?",
              "Yes, after the same treatment. EN9 has about 0.55% carbon against "
              "EN8's 0.40%, so it reaches a higher hardness and wears better, "
              "with a little less toughness.")],
    ),
    dict(
        page="en1a-hardness", name="EN1A",
        title="EN1A Equivalent Material and Hardness | Everest Heat Treaters",
        desc="EN1A (230M07) equivalents: 11SMn30 / 1.0715 and SAE 1215. Soft as "
             "supplied; we case harden it to a 1.5–2 mm case. From a Chennai heat treater.",
        aka="230M07 &middot; 11SMn30 / 1.0715 &middot; 9SMn28 &middot; SAE 1213 / 1215",
        family="Free-cutting low-carbon steel",
        lede="EN1A is the free-cutting steel that machine shops run on autos and "
             "CNC lathes for small turned parts. It is soft and low in carbon, so "
             "it cannot be through hardened; it gets its hardness from case "
             "hardening.",
        answer="EN1A is 230M07 in BS 970, and its usual equivalents are 11SMn30 "
               "(1.0715) in Europe and SAE 1213 or 1215 in the US. As supplied it "
               "is soft, around 107&ndash;169 BHN. To make it hard on the "
               "surface, we carburise it: a six-hour soak in our pit furnace "
               "builds a case about 1.5 to 2 mm deep.",
        rows=[
            ("As supplied (bright drawn)", "about 107–169 BHN", "below 20 HRC", "Published range for 11SMn30"),
            ("Case hardened &amp; tempered", "—", "—", "Case about 1.5–2 mm deep after a six-hour carburising soak at our works"),
        ],
        notes=["Equivalent names: Smiths Metal's EN1A sheet lists 230M07, 9SMn28, "
               "11SMn30 (Werkstoff 1.0715) and SAE 1213 / 1215. Some stockists also "
               "call EN1A Pb (leaded) 12L14, which is a different, leaded grade; "
               "say which one you have when you send parts.",
               "Why it will not through harden: with only about 0.14% carbon at "
               "most, there is not enough carbon to form hard martensite. "
               "Carburising adds carbon to the surface only, so you get a hard "
               "skin over a soft, tough core.",
               "Free-cutting grades carry sulphur (about 0.27&ndash;0.33% in "
               "11SMn30) to break chips. That also makes them poor for welding "
               "and for parts that take heavy shock; for those, a case-hardening "
               "alloy such as EN36 or 16MnCr5 is the better start."],
        processes=["case-hardening", "annealing"],
        related=["16mncr5-hardness", "20mncr5-hardness"],
        faq=[("What is the equivalent of EN1A material?",
              "230M07 in BS 970, 11SMn30 (1.0715) or 9SMn28 in European standards, "
              "and SAE 1213 or 1215 in the US. The leaded version is sometimes sold "
              "as 12L14."),
             ("Can EN1A be hardened?",
              "Not through hardened: it has too little carbon. It is case hardened "
              "instead; we carburise it for six hours for a case about 1.5 to 2 mm deep.")],
    ),
    dict(
        page="en19-hardness", name="EN19",
        title="EN19 Hardness in HRC and BHN (EN19T, 42CrMo4) | Everest Heat Treaters",
        desc="EN19 (709M40, 42CrMo4, AISI 4140) hardness: annealed up to 241 BHN, "
             "EN19T 248–302 BHN (24–32 HRC), hardened and tempered to 28–40 HRC.",
        aka="709M40 &middot; 42CrMo4 / 1.7225 &middot; close to AISI 4140",
        family="Chromium-molybdenum alloy steel",
        lede="EN19 is a chromium-molybdenum steel that hardens deeper than "
             "carbon steels, which is why it is the default for medium-duty "
             "shafts, gears and high-tensile bolts.",
        answer="EN19 is usually supplied as EN19T at 248&ndash;302 BHN, about "
               "24&ndash;32 HRC. Hardened and tempered it is typically taken to "
               "28&ndash;40 HRC, depending on the strength the part needs.",
        rows=[
            ("Annealed", "up to 241 BHN", "below about 23 HRC", "For machining"),
            ("EN19T (condition T)", "248–302 BHN", "about 24–32 HRC", "850–1000 N/mm², common supply"),
            ("EN19V (condition V)", "293–352 BHN", "about 31–38 HRC", "1000–1150 N/mm²"),
            ("Hardened &amp; tempered, typical range", "—", "28–40 HRC", "Set by tempering"),
            ("As quenched, small section", "—", "about 54–58 HRC", "Never used untempered"),
        ],
        notes=["EN19 holds its hardness well into the section, but very large "
               "diameters still harden less at the core. Tell us the section "
               "and we will say what is reachable.",
               "Choosing between EN19 and EN24: EN24 has nickel and hardens even "
               "deeper and tougher, for heavier sections and higher strength."],
        processes=["hardening-tempering", "annealing", "normalising"],
        related=["en24-hardness", "en8-hardness"],
        faq=[("What is EN19 hardness in HRC?",
              "As supplied (EN19T) about 24–32 HRC; hardened and tempered "
              "typically 28–40 HRC."),
             ("What is the difference between EN19 and EN24?",
              "EN24 adds nickel, so it hardens deeper and stays tougher at the "
              "same hardness. It is used for heavier sections and higher strength."),
             ("Is EN19 the same as 4140 or 42CrMo4, and can it be hardened?",
              "They are close equivalents: EN19 is 709M40 in BS 970, 42CrMo4 "
              "(1.7225) in European standards and near AISI 4140. All three are "
              "hardened and tempered the same way, typically to 28–40 HRC.")],
    ),
    dict(
        page="en24-hardness", name="EN24",
        title="EN24 Hardness in HRC and BHN After Heat Treatment (EN24T) | Everest Heat Treaters",
        desc="EN24 (817M40, close to AISI 4340) hardness: EN24T 248–302 BHN "
             "(24–32 HRC), conditions up to Z at 444+ BHN, and hardened and "
             "tempered to 32–45 HRC.",
        aka="817M40 &middot; 1.6582 / 34CrNiMo6 class &middot; close to AISI 4340",
        family="Nickel-chromium-molybdenum alloy steel",
        lede="EN24 is the high-strength nickel-chromium-molybdenum steel for "
             "heavily loaded shafts, gears, axles and pins. It hardens deeply "
             "and stays tough, even at high hardness.",
        answer="EN24 is usually supplied as EN24T at 248&ndash;302 BHN, about "
               "24&ndash;32 HRC. Hardened and tempered it is typically taken to "
               "32&ndash;45 HRC; its highest standard condition, Z, is 444 BHN "
               "and above, roughly 47 HRC.",
        rows=[
            ("Annealed", "up to about 248 BHN", "about 24 HRC or less", "For machining"),
            ("EN24T (condition T)", "248–302 BHN", "about 24–32 HRC", "850–1000 N/mm², common supply"),
            ("EN24V (condition V)", "293–352 BHN", "about 31–38 HRC", "1000–1150 N/mm²"),
            ("EN24W (condition W)", "311–375 BHN", "about 33–40 HRC", "1075–1225 N/mm²"),
            ("Condition Z", "444 BHN and above", "about 47 HRC and above", "1550 N/mm² minimum"),
            ("Hardened &amp; tempered, typical range", "—", "32–45 HRC", "Oil quenched"),
        ],
        notes=["EN24 is oil quenched. Its nickel content keeps it tough at "
               "hardness levels where other steels would be brittle.",
               "For parts that also need a very hard surface, EN24 can be "
               "hardened and tempered first and surface hardened elsewhere; ask "
               "us about the sequence."],
        processes=["hardening-tempering", "annealing", "normalising"],
        related=["en19-hardness", "en31-hardness"],
        faq=[("What is EN24 hardness in HRC?",
              "As supplied (EN24T) about 24–32 HRC. Hardened and tempered "
              "typically 32–45 HRC, and above 47 HRC in condition Z."),
             ("What does the T in EN24T mean?",
              "It is the BS 970 tensile condition: T is 850–1000 N/mm², which "
              "is 248–302 BHN.")],
    ),
    dict(
        page="en31-hardness", name="EN31",
        title="EN31 Hardness in HRC After Heat Treatment (52100, 100Cr6) | Everest Heat Treaters",
        desc="EN31 bearing steel (535A99, 100Cr6, SAE 52100) hardness: "
             "spheroidise annealed up to 207 BHN, hardened and tempered to "
             "58–63 HRC. From a Chennai heat treater.",
        aka="535A99 &middot; 100Cr6 / 1.3505 &middot; SAE 52100",
        family="High-carbon chromium bearing steel",
        lede="EN31 is the high-carbon chromium steel used for bearings, rollers, "
             "punches, gauges and wear parts. It reaches very high hardness, "
             "which is what it is chosen for.",
        answer="Hardened and tempered EN31 is usually 58&ndash;63 HRC. Before "
               "machining it is spheroidise annealed to 207 BHN or less.",
        rows=[
            ("Spheroidise annealed", "up to 207 BHN", "below 20 HRC", "For machining"),
            ("Hardened &amp; tempered, wear parts", "—", "58–63 HRC", "Low-temperature temper"),
            ("Hardened &amp; tempered, tougher service", "—", "about 55–58 HRC", "Higher temper"),
            ("As quenched", "—", "about 63–66 HRC", "Never used untempered"),
        ],
        notes=["EN31 should be annealed before machining; in the as-rolled "
               "state it is hard on tools.",
               "At 60+ HRC it has little toughness, so sharp corners and sudden "
               "section changes are the usual cause of cracking. We will flag "
               "them before the batch runs."],
        processes=["hardening-tempering", "annealing"],
        related=["d2-hardness", "en24-hardness"],
        faq=[("What is EN31 hardness in HRC?",
              "58–63 HRC after hardening and tempering, the range most bearing "
              "and wear parts use."),
             ("Can EN31 be machined after hardening?",
              "Only by grinding. Machine it in the annealed state, then harden.")],
    ),
    dict(
        page="c45-hardness", name="C45",
        title="C45 Steel Hardness in HRC and BHN After Heat Treatment | Everest Heat Treaters",
        desc="C45 (1.0503, close to AISI 1045 and EN8/EN9) hardness: annealed "
             "up to 207 BHN, quenched and tempered, and a surface hardness of "
             "55 HRC minimum after surface hardening.",
        aka="1.0503 &middot; close to AISI 1045 &middot; between EN8 and EN9",
        family="Medium-carbon steel",
        lede="C45 is the European medium-carbon steel used for shafts, gears, "
             "bolts and general machined parts. It is very close to AISI 1045.",
        answer="Quenched and tempered C45 in standard bar is around "
               "200&ndash;250 BHN, up to about 24 HRC. Small parts hardened "
               "and lightly tempered reach 45&ndash;55 HRC, and its surface "
               "hardness after surface hardening is 55 HRC minimum.",
        rows=[
            ("Annealed", "up to 207 BHN", "below 20 HRC", "For machining"),
            ("Normalised", "about 170–210 BHN", "below 20 HRC", "As supplied"),
            ("Quenched &amp; tempered, up to 16 mm", "about 210–250 BHN", "up to about 24 HRC", "700–850 N/mm²"),
            ("Hardened, lightly tempered, small parts", "—", "45–55 HRC", "Thin sections"),
            ("Surface hardened", "—", "55 HRC minimum", "EN 10083-2"),
        ],
        notes=["Like EN8, C45 hardens only near the surface of a thick bar. Its "
               "quenched and tempered strength drops as the section grows: "
               "EN 10083-2 gives 650–800 N/mm² for 16–40 mm and 630–780 N/mm² "
               "for 40–100 mm."],
        processes=["hardening-tempering", "normalising", "annealing"],
        related=["en8-hardness", "en19-hardness"],
        faq=[("What is C45 hardness in HRC?",
              "Quenched and tempered bar is up to about 24 HRC; small hardened "
              "parts reach 45–55 HRC; surface-hardened C45 is 55 HRC minimum."),
             ("Is C45 the same as EN8?",
              "They are close. C45 has slightly more carbon than EN8 and sits "
              "between EN8 and EN9.")],
    ),
    dict(
        page="16mncr5-hardness", name="16MnCr5",
        title="16MnCr5 Hardness After Case Hardening (HRC) | Everest Heat Treaters",
        desc="16MnCr5 (1.7131) case hardening steel: annealed up to 207 BHN, "
             "case 58–62 HRC after carburising, core about 28–40 HRC depending "
             "on section.",
        aka="1.7131 &middot; close to SAE 5115",
        family="Case-hardening steel",
        lede="16MnCr5 is a manganese-chromium case-hardening steel for gears, "
             "pinions, shafts and pins in automotive transmissions and "
             "general machinery.",
        answer="After carburising, hardening and tempering, 16MnCr5 has a case "
               "of 58&ndash;62 HRC over a core of about 28&ndash;40 HRC, "
               "depending on section size.",
        rows=[
            ("Annealed (+A)", "up to 207 BHN", "below 20 HRC", "For machining"),
            ("Treated for ferrite-pearlite (+FP)", "140–187 BHN", "below 20 HRC", "Best machinability"),
            ("Case after carburising, hardening &amp; tempering", "—", "58–62 HRC", "Surface"),
            ("Core after case hardening", "—", "about 28–40 HRC", "Set by section"),
        ],
        notes=["Case depth is ordered on the drawing, often as effective case "
               "depth to 550 HV. A six-hour carburising soak at our works gives "
               "about 1.5 to 2 mm."],
        processes=["case-hardening", "annealing"],
        related=["20mncr5-hardness", "en8-hardness"],
        faq=[("What is 16MnCr5 hardness in HRC?",
              "Case 58–62 HRC after case hardening; core about 28–40 HRC."),
             ("16MnCr5 or 20MnCr5?",
              "20MnCr5 has more carbon, giving a stronger core for heavier "
              "sections and loads.")],
    ),
    dict(
        page="20mncr5-hardness", name="20MnCr5",
        title="20MnCr5 Hardness in HRC After Case Hardening | Everest Heat Treaters",
        desc="20MnCr5 (1.7147, close to SAE 5120) hardness: annealed up to 217 "
             "BHN, case 58–62 HRC after carburising, core about 32–45 HRC.",
        aka="1.7147 &middot; close to SAE 5120",
        family="Case-hardening steel",
        lede="20MnCr5 is the stronger-cored sibling of 16MnCr5, used for gears, "
             "crown wheels, shafts and heavy-duty transmission parts.",
        answer="Case hardened 20MnCr5 has a case of 58&ndash;62 HRC and a core "
               "of about 32&ndash;45 HRC, depending on section. Annealed it is "
               "217 BHN or less.",
        rows=[
            ("Annealed (+A)", "up to 217 BHN", "below 20 HRC", "For machining"),
            ("Treated for ferrite-pearlite (+FP)", "152–201 BHN", "below 20 HRC", "Best machinability"),
            ("Case after carburising, hardening &amp; tempering", "—", "58–62 HRC", "Surface"),
            ("Core after case hardening", "—", "about 32–45 HRC", "Set by section"),
        ],
        notes=["20MnCr5 takes a deeper effective case than 16MnCr5 in the same "
               "cycle and supports it with a stronger core, which is why it is "
               "chosen for larger gears."],
        processes=["case-hardening", "annealing"],
        related=["16mncr5-hardness", "en24-hardness"],
        faq=[("What is 20MnCr5 hardness in HRC?",
              "58–62 HRC at the case after case hardening, with a core of about "
              "32–45 HRC."),
             ("What is the equivalent of 20MnCr5?",
              "1.7147 in Europe; SAE 5120 is the closest American grade.")],
    ),
    dict(
        page="d2-hardness", name="D2",
        title="D2 Tool Steel Hardness in HRC After Heat Treatment (and D3) | Everest Heat Treaters",
        desc="D2 (1.2379, X153CrMoV12) and D3 (1.2080) cold work tool steel "
             "hardness: annealed up to about 255 BHN, hardened and tempered to "
             "58–62 HRC.",
        aka="1.2379 / X153CrMoV12 &middot; D3 is 1.2080 / X210Cr12",
        family="High-carbon high-chromium cold work tool steel",
        lede="D2 is the cold work tool steel for blanking and forming dies, "
             "punches, shear blades and wear plates. D3 is its harder, less "
             "tough relative.",
        answer="Hardened and tempered D2 is usually 58&ndash;62 HRC. Annealed it "
               "is about 255 BHN or less. D3 reaches the same working range.",
        rows=[
            ("D2 annealed", "up to about 255 BHN", "about 25 HRC or less", "For machining"),
            ("D2 hardened &amp; tempered", "—", "58–62 HRC", "Typical die hardness"),
            ("D3 annealed", "up to about 250 BHN", "about 24 HRC or less", "For machining"),
            ("D3 hardened &amp; tempered", "—", "58–62 HRC", "High wear, lower toughness"),
        ],
        notes=["Tool steels are tempered at least twice so the structure is "
               "stable and the die keeps its size in use."],
        processes=["hardening-tempering", "annealing"],
        related=["h13-hardness", "en31-hardness"],
        faq=[("What is D2 hardness in HRC?",
              "58–62 HRC after hardening and tempering."),
             ("D2 or D3?",
              "D3 resists wear slightly better but is more brittle; D2 is the "
              "more forgiving choice for most dies.")],
    ),
    dict(
        page="h13-hardness", name="H13",
        title="H13 Tool Steel Hardness in HRC After Heat Treatment | Everest Heat Treaters",
        desc="H13 (1.2344, X40CrMoV5-1) hot work tool steel hardness: annealed "
             "up to about 229 BHN, hardened and tempered to 44–52 HRC for die "
             "casting, forging and extrusion dies.",
        aka="1.2344 / X40CrMoV5-1 &middot; AISI H13",
        family="Chromium hot work tool steel",
        lede="H13 is the hot work tool steel for die casting dies, extrusion "
             "tooling and forging dies, chosen for its toughness and resistance "
             "to heat checking.",
        answer="Hardened and tempered H13 is usually 44&ndash;52 HRC, lower for "
               "tough die-casting dies and higher for wear-critical tools. "
               "Annealed it is about 229 BHN or less.",
        rows=[
            ("Annealed", "up to about 229 BHN", "below about 21 HRC", "For machining"),
            ("Hardened &amp; tempered, die casting", "—", "about 44–48 HRC", "Toughness first"),
            ("Hardened &amp; tempered, forging &amp; extrusion", "—", "about 46–52 HRC", "More wear resistance"),
        ],
        notes=["H13 is tempered more than once. The final hardness is a trade "
               "between toughness against cracking and resistance to wear."],
        processes=["hardening-tempering", "annealing"],
        related=["d2-hardness", "en24-hardness"],
        faq=[("What is H13 hardness in HRC?",
              "44–52 HRC after hardening and tempering, depending on the tool."),],
    ),
    dict(
        page="17-4-ph-hardness", name="17-4 PH",
        title="17-4 PH Hardness: H900, H1025, H1150 Conditions in HRC | Everest Heat Treaters",
        desc="17-4 PH stainless (630, 1.4542) hardness by condition per ASTM "
             "A564: H900 40 HRC min, H925 38, H1025 35, H1075 32, H1100 31, "
             "H1150 28 HRC.",
        aka="UNS S17400 &middot; Type 630 &middot; 1.4542",
        family="Precipitation-hardening stainless steel",
        lede="17-4 PH is a stainless steel that hardens by ageing rather than "
             "quenching. The condition letter and number, such as H900 or H1150, "
             "says how it was aged and what hardness it has.",
        answer="17-4 PH in H900 is 40 HRC minimum, the hardest standard "
               "condition. H1025 is 35 HRC minimum and H1150 is 28 HRC minimum "
               "(ASTM A564).",
        rows=[
            ("Condition A (solution treated)", "363 BHN max", "38 HRC max", "As supplied"),
            ("H900", "388 BHN min", "40 HRC min", "Highest strength"),
            ("H925", "375 BHN min", "38 HRC min", ""),
            ("H1025", "331 BHN min", "35 HRC min", ""),
            ("H1075", "311 BHN min", "32 HRC min", ""),
            ("H1100", "302 BHN min", "31 HRC min", ""),
            ("H1150", "277 BHN min", "28 HRC min", "Tougher, better stress-corrosion resistance"),
        ],
        notes=["Higher ageing conditions trade strength for toughness and "
               "resistance to stress-corrosion cracking. Valve and oil-and-gas "
               "specifications often call for H1150 or H1150D for that reason."],
        processes=["age-hardening", "solution-annealing"],
        related=["ss-304-316-hardness", "ss-410-420-hardness"],
        faq=[("What is 17-4 PH H900 hardness?",
              "40 HRC minimum (388 BHN minimum) per ASTM A564."),
             ("What does H1150 mean?",
              "It names the ageing condition. The higher the number, the softer "
              "and tougher the steel; H1150 is the toughest standard condition, "
              "28 HRC minimum.")],
    ),
    dict(
        page="ss-304-316-hardness", name="SS 304 and 316",
        title="SS 304 and 316 Hardness (HRB, BHN) — Can They Be Hardened? | Everest Heat Treaters",
        desc="Stainless steel 304 hardness is 92 HRB / 201 BHN max and 316 is "
             "95 HRB / 217 BHN max (ASTM A240). Why austenitic stainless cannot "
             "be hardened by heat treatment.",
        aka="304: 1.4301 &middot; 316: 1.4401 &middot; austenitic stainless",
        family="Austenitic stainless steel",
        lede="304 and 316 are the everyday austenitic stainless steels. They "
             "are soft, tough and corrosion resistant, and heat treatment does "
             "not harden them.",
        answer="Annealed 304 is 92 HRB / 201 BHN maximum and 316 is 95 HRB / "
               "217 BHN maximum under ASTM A240. Typical sheet and bar is "
               "about 70&ndash;90 HRB.",
        rows=[
            ("304, annealed (ASTM A240 max)", "201 BHN max", "92 HRB max", ""),
            ("316, annealed (ASTM A240 max)", "217 BHN max", "95 HRB max", ""),
            ("Cold worked", "higher", "can exceed 20 HRC", "Hardened by deformation, not heat"),
            ("After solution annealing", "lowest", "softest state", "Corrosion resistance restored"),
        ],
        notes=["Austenitic stainless has no transformation to martensite on "
               "quenching, so it cannot be hardened by heat treatment. Only "
               "cold work raises its hardness.",
               "What heat treatment does for 304 and 316 is solution "
               "annealing: restoring corrosion resistance and removing "
               "magnetism after welding or forming."],
        processes=["solution-annealing", "stabilising"],
        related=["ss-410-420-hardness", "17-4-ph-hardness"],
        faq=[("Can SS 304 be hardened by heat treatment?",
              "No. It can only be hardened by cold work. Heat treatment "
              "(solution annealing) softens it and restores corrosion resistance."),
             ("Which stainless steels can be hardened?",
              "Martensitic grades such as 410 and 420, and precipitation-"
              "hardening grades such as 17-4 PH.")],
    ),
    dict(
        page="ss-410-420-hardness", name="SS 410 and 420",
        title="SS 410 and 420 Hardness in HRC After Heat Treatment | Everest Heat Treaters",
        desc="Martensitic stainless 410 and 420 hardness: 410 annealed up to "
             "217 BHN (ASTM A240), hardened and tempered to about 40–50 HRC; "
             "420 reaches about 50 HRC.",
        aka="410: 1.4006 &middot; 420: 1.4021 / 1.4028 &middot; martensitic stainless",
        family="Martensitic stainless steel",
        lede="410 and 420 are the stainless steels that can be hardened like "
             "carbon steel: valve trim, pump shafts, cutlery and surgical tools.",
        answer="Hardened and tempered 410 and 420 are typically 40&ndash;50 HRC; "
               "420, with more carbon, reaches the top of that range. Annealed "
               "410 is 217 BHN / 96 HRB maximum.",
        rows=[
            ("410 annealed (ASTM A240 max)", "217 BHN max", "96 HRB max", "Furnace cooled"),
            ("410 hardened &amp; tempered", "—", "about 40–45 HRC", "Set by tempering"),
            ("420 hardened &amp; tempered", "—", "about 45–50 HRC", "More carbon, harder"),
        ],
        notes=["One band of tempering temperatures lowers both toughness and "
               "corrosion resistance in these grades, so it is avoided. Valve "
               "specifications usually set a maximum hardness instead, for "
               "example 22 HRC under NACE MR0175 for sour service."],
        processes=["hardening-tempering", "annealing"],
        related=["ss-304-316-hardness", "17-4-ph-hardness"],
        faq=[("What is SS 410 hardness in HRC?",
              "About 40–45 HRC hardened and tempered; annealed it is 96 HRB maximum."),
             ("What is SS 420 hardness in HRC?",
              "About 45–50 HRC hardened and tempered.")],
    ),
]

# ------------------------------------------------- hardness converter ------
# ASTM E140 Table 1 (non-austenitic steels), Rockwell C range, rounded.
# (HRC, HV, HB 3000 kgf). Brinell is not used above about 600 HB, so it is
# left blank there.
CONVERSION = [
    (68, 940, None), (67, 900, None), (66, 865, None), (65, 832, None),
    (64, 800, None), (63, 772, None), (62, 746, None), (61, 720, None),
    (60, 697, None), (59, 674, None), (58, 653, None), (57, 633, 595),
    (56, 613, 577), (55, 595, 560), (54, 577, 543), (53, 560, 525),
    (52, 544, 512), (51, 528, 496), (50, 513, 481), (49, 498, 469),
    (48, 484, 455), (47, 471, 443), (46, 458, 432), (45, 446, 421),
    (44, 434, 409), (43, 423, 400), (42, 412, 390), (41, 402, 381),
    (40, 392, 371), (39, 382, 362), (38, 372, 353), (37, 363, 344),
    (36, 354, 336), (35, 345, 327), (34, 336, 319), (33, 327, 311),
    (32, 318, 301), (31, 310, 294), (30, 302, 286), (29, 294, 279),
    (28, 286, 271), (27, 279, 264), (26, 272, 258), (25, 266, 253),
    (24, 260, 247), (23, 254, 243), (22, 248, 237), (21, 243, 231),
    (20, 238, 226),
]

CONVERTER = dict(
    page="hardness-conversion-chart",
    title="Brinell to Rockwell C (HRC) Conversion Chart | Everest Heat Treaters",
    desc="Convert hardness between Rockwell C (HRC), Brinell (BHN/HB) and "
         "Vickers (HV) for steel, with a full conversion table from 20 to 68 "
         "HRC based on ASTM E140 and IS 4258.",
    eyebrow="Hardness converter",
    h1="Hardness conversion chart: Rockwell C (HRC), Brinell (BHN) and Vickers (HV)",
    lede="Type a value on any scale to see the others, or read the full table "
         "below. For steels, from 20 to 68 HRC.",
    tool_label="Convert",
    note="Conversions between hardness scales are approximate. They hold for "
         "carbon and alloy steels (ASTM E140 Table 1; IS 4258 is the Indian "
         "standard), not for austenitic stainless, non-ferrous metals or thin "
         "case-hardened layers. When a drawing specifies a scale, test on that scale.",
    sections=[
        ("Rockwell, Brinell and Vickers in one paragraph each",
         ["<b>Rockwell C (HRC)</b> presses a diamond cone into the steel and "
          "measures how deep it goes. It is quick, needs little surface "
          "preparation and is the usual scale for hardened steel from about "
          "20 HRC upwards.",
          "<b>Brinell (BHN or HB)</b> presses a 10 mm ball with a 3,000 kgf load "
          "and measures the width of the dent. The large dent averages out "
          "the grain, so it suits forgings, castings and softer, annealed or "
          "tempered steel.",
          "<b>Vickers (HV)</b> uses a small diamond pyramid. It covers the "
          "whole range from soft to very hard and is the scale for case depth "
          "traverses and thin layers."]),
        ("Rules of thumb",
         ["In the middle of the range, BHN is roughly ten times HRC: 30 HRC is "
          "about 286 BHN, 40 HRC about 371 BHN. The ratio drifts at both ends, "
          "so use the table rather than the rule for anything that matters.",
          "Tensile strength in N/mm² is roughly 3.4 times BHN for carbon and "
          "low-alloy steels, which is how BS 970 conditions such as EN24T map "
          "to a hardness range."]),
    ],
    how_we_test="At our works every batch is checked on Rockwell, Brinell and "
                "optical Brinell testers, and the reading goes on the report on "
                "the scale your drawing asks for.",
    faq=[
        ("How do I convert HRC to BHN?",
         "Find the HRC value in the table and read across. For example 30 HRC "
         "is about 286 BHN and 40 HRC about 371 BHN."),
        ("How do I convert BHN to HRC?",
         "Type the BHN value into the converter. 250 BHN is about 24.5 HRC and "
         "300 BHN about 32 HRC. Below about 226 BHN the steel is under 20 HRC "
         "and the Rockwell B scale is used instead."),
        ("Why is there no BHN above 57 HRC?",
         "Brinell testing is not used above about 600 HB; the ball itself "
         "starts to deform. Use HRC or HV for very hard steel."),
    ],
)

# ---------------------------------------------------------- the guides -----

GUIDES = [
    dict(
        page="hardening-vs-tempering",
        title="Hardening vs Tempering: The Difference Explained | Everest Heat Treaters",
        desc="The difference between hardening and tempering of steel: what "
             "each does to hardness and toughness, why they are always done "
             "together, and a side-by-side table.",
        h1="Hardening vs tempering",
        lede="Hardening makes steel as hard as it can be. Tempering gives some "
             "of that back for toughness. One without the other is almost "
             "never what a part needs.",
        cols=("Hardening", "Tempering"),
        table=[
            ("Purpose", "Make the steel hard and strong", "Make hardened steel tough and stable"),
            ("Heating", "Above the transformation range", "Below the transformation range"),
            ("Cooling", "Fast, in oil, water or polymer", "Usually in air"),
            ("Hardness", "Rises to the grade&rsquo;s maximum", "Comes down to the required value"),
            ("Toughness", "Low; the part is brittle", "Restored"),
            ("Internal stress", "High", "Relieved"),
            ("Done on its own?", "No, always followed by tempering", "Only after hardening"),
        ],
        sections=[
            ("Why they always go together",
             ["A freshly quenched part is at its hardest and most brittle, and "
              "it is full of stress. Left like that it can crack on the bench, "
              "or in service at the first shock. Tempering is done soon after "
              "the quench, and it is where the final hardness is actually set.",
              "So when a drawing says &ldquo;harden and temper to 40&ndash;45 "
              "HRC&rdquo;, the hardening makes it possible and the tempering "
              "lands it there. EN24 shafts, EN31 rollers and D2 dies all go "
              "through the same two steps, tempered to different hardness."]),
            ("A worked example",
             ["EN31 as quenched is about 63&ndash;66 HRC. A low temper brings it "
              "to 60&ndash;63 HRC for a bearing race; a higher temper to about "
              "55&ndash;58 HRC for a part that takes more shock. Same steel, "
              "same hardening, different tempering."]),
        ],
        links=["hardening-and-tempering", "en31-hardness", "hardness-conversion-chart"],
        faq=[
            ("Does tempering reduce hardness?",
             "Yes, a little or a lot depending on the tempering temperature. "
             "That is its purpose: hardness is traded for toughness."),
            ("Can you temper steel that has not been hardened?",
             "It has little effect. Tempering acts on the hard structure that "
             "hardening creates."),
        ],
    ),
    dict(
        page="annealing-vs-normalising",
        title="Annealing vs Normalising (Normalizing): Difference Explained | Everest Heat Treaters",
        desc="Annealing and normalising both heat steel above its "
             "transformation range. The difference is the cooling, and it "
             "changes hardness, grain and machinability. Side-by-side table.",
        h1="Annealing vs normalising",
        lede="Both heat the steel above its transformation range and both "
             "soften and refine it. The difference is how it cools, and that "
             "changes what you get.",
        cols=("Annealing", "Normalising"),
        table=[
            ("Cooling", "Very slowly, inside the furnace", "In still air, outside the furnace"),
            ("Hardness", "Lowest the grade can reach", "Slightly higher than annealed"),
            ("Grain", "Coarser", "Finer and more uniform"),
            ("Strength", "Lower", "Higher"),
            ("Machinability", "Best for high-carbon steels", "Good for low and medium carbon"),
            ("Time in the furnace", "Long, it cools inside", "Shorter, it cools outside"),
            ("Typical use", "Soften before machining or forming", "Refine grain after forging or casting"),
        ],
        sections=[
            ("When to choose which",
             ["Choose <b>annealing</b> when you need the softest possible steel: "
              "to machine a hard forging, to cold form, or to reset a part for "
              "re-hardening. High-carbon steels such as EN31 get a spheroidising "
              "anneal for the best machinability.",
              "Choose <b>normalising</b> after forging or casting, when the grain "
              "is coarse and uneven. It gives a finer, stronger and more "
              "consistent structure, and a more even response if the part is "
              "hardened later."]),
            ("Normalising or normalizing?",
             ["The same process. Normalising is the British and Indian spelling, "
              "normalizing the American one."]),
        ],
        links=["annealing", "normalising", "stress-relieving"],
        faq=[
            ("Which is softer, annealed or normalised steel?",
             "Annealed. The slow furnace cool gives the softest structure."),
            ("Is stress relieving the same as annealing?",
             "No. Stress relieving stays below the transformation range and "
             "leaves hardness unchanged; annealing goes above it and softens the steel."),
        ],
    ),
    dict(
        page="case-hardening-vs-through-hardening",
        title="Case Hardening vs Through Hardening: Which Does Your Part Need? | Everest Heat Treaters",
        desc="Case hardening gives a hard surface and tough core on low-carbon "
             "steel; through hardening hardens medium-carbon and alloy steel "
             "across the section. Comparison, grades and typical parts.",
        h1="Case hardening vs through hardening",
        lede="Two ways to make a steel part hard. One hardens only a skin over a "
             "tough core; the other hardens the whole section. The steel you "
             "choose usually decides which.",
        cols=("Case hardening", "Through hardening"),
        table=[
            ("Steels", "Low carbon: EN36, 8620, 16MnCr5, 20MnCr5, EN1A",
             "Medium carbon and alloy: EN8, EN19, EN24, EN31, C45"),
            ("How", "Carburise the surface, then harden and temper", "Harden and temper"),
            ("Surface hardness", "58–62 HRC", "Set by grade and temper, e.g. 28–45 HRC"),
            ("Core", "Tough, lower hardness", "Close to the surface hardness"),
            ("Best at", "Wear and contact load with shock", "Strength across the whole section"),
            ("Typical parts", "Gears, pinions, cam and pin surfaces", "Shafts, axles, bolts, dies"),
            ("Cycle time", "Longer; carburising takes hours", "Shorter"),
        ],
        sections=[
            ("How to decide",
             ["If the part wears against something and also takes shock, as gear "
              "teeth do, case hardening is usually right: the hard case resists "
              "wear and the tough core stops the tooth snapping.",
              "If the part has to carry load through its whole section, such as "
              "a shaft in torsion or a high-tensile bolt, through hardening an "
              "alloy steel like EN19 or EN24 is usually right."]),
            ("Case depth",
             ["Case depth is specified on the drawing, often as effective case "
              "depth to 550 HV. At our works a six-hour carburising soak gives "
              "about 1.5 to 2 mm."]),
        ],
        links=["case-hardening", "hardening-and-tempering", "20mncr5-hardness"],
        faq=[
            ("Can EN8 be case hardened?",
             "It is not a case-hardening grade. Use a low-carbon grade such as "
             "EN36, 8620 or 20MnCr5."),
            ("Is case hardening more expensive?",
             "Usually, because the carburising cycle runs for hours before the "
             "part is hardened."),
        ],
    ),
    dict(
        page="carburising-vs-nitriding",
        title="Carburising vs Nitriding: Differences in Case Depth, Hardness & Distortion | Everest Heat Treaters",
        desc="Carburising adds carbon and is quenched for a deep 58–62 HRC case; "
             "nitriding adds nitrogen at lower temperature for a thin, very hard "
             "case with little distortion. Side-by-side comparison.",
        h1="Carburising vs nitriding",
        lede="Both put a hard case on steel by adding an element to the surface. "
             "Carburising adds carbon and needs a quench; nitriding adds "
             "nitrogen and does not. That one difference drives everything else.",
        cols=("Carburising", "Nitriding"),
        table=[
            ("Element added", "Carbon", "Nitrogen"),
            ("Quench needed", "Yes, then temper", "No"),
            ("Case depth", "Deep, often 0.5–2 mm and more", "Thin, typically 0.1–0.6 mm"),
            ("Surface hardness", "58–62 HRC", "Very high, about 500–1,100 HV by steel"),
            ("Distortion", "More, because of the quench", "Very little"),
            ("Steels", "Low-carbon case-hardening grades", "Nitriding and alloy steels, e.g. EN41B, EN19, H13"),
            ("Best at", "Heavy contact load, gears", "Wear and fatigue with tight dimensions"),
        ],
        sections=[
            ("Which one for your part",
             ["Carburising suits gears and heavily loaded parts that need a deep "
              "case to carry contact stress. Nitriding suits finished parts that "
              "cannot move in heat treatment, such as long thin shafts, dies and "
              "precision components, where its thin case is enough.",
              "Carburising is spelt carburizing in American usage; it is the same process."]),
            ("What we run",
             ["We run gas carburising in our own pit furnaces. We do not offer "
              "nitriding; if your part needs it, we will say so when you ask."]),
        ],
        links=["case-hardening", "case-hardening-vs-through-hardening", "16mncr5-hardness"],
        faq=[
            ("Which is harder, carburised or nitrided steel?",
             "Nitrided surfaces are usually harder, but the case is much "
             "thinner. Carburised cases are deeper and carry more load."),
            ("Does Everest Heat Treaters do nitriding?",
             "No. We do gas carburising and case hardening."),
        ],
    ),
]

# ------------------------------------------------------ links and labels ---

FOOTER_GUIDES = [
    ("heat-treatment-chennai", "Heat treatment in Chennai"),
    ("hardness-conversion-chart", "Hardness conversion chart"),
    ("heat-treatment-guides", "All guides"),
]
MORE_ABOUT = "More on"
GRADE_LINKS_TITLE = "Hardness by grade, in detail"
CONVERTER_SHORT = "HRC / BHN / HV converter"
CONVERTER_BLURB = ("A calculator and a full table for converting between Rockwell C, "
                   "Brinell and Vickers on steel, from 20 to 68 HRC.")

L_HOME = "Home"
L_GUIDES = "Guides"
L_PROCESSES = "Processes"
L_GRADES = "Hardness by grade"
L_COMPARE = "Comparisons"
L_PROCESS_PAGES = "Processes, one by one"
L_QUESTIONS = "Common questions"
L_RELATED = "Read next"
L_SHORT_ANSWER = "The short answer"
L_BY_CONDITION = "Hardness by condition"
L_COLS = ("Condition", "Brinell / as quoted", "Rockwell", "Note")
L_GOOD_TO_KNOW = "Good to know"
L_WE_TREAT = "How we treat it"
L_WE_TREAT_TEXT = ("We treat {name} regularly. Send the drawing and the hardness "
                   "you need; the batch comes back with its hardness report.")
L_HOW_WE_RUN = "How we run it at our works"
L_GRADES_FOR = "Grades we commonly treat this way"
L_BACK_TO_ALL = "All eight processes on one page"
L_REPORT = ("Every batch goes back with a hardness report from our in-house "
            "Rockwell and Brinell testers. Case depth and microstructure reports "
            "are available on request.")
L_WHAT_YOU_GET = "What you get back"
L_SIDE_BY_SIDE = "Side by side"
L_ASPECT = "&nbsp;"
L_TABLE = "The full table, 20 to 68 HRC"
L_TABLE_COLS = ("Rockwell C (HRC)", "Vickers (HV)", "Brinell (BHN / HB)")
L_SCALES = (("hrc", "HRC"), ("hb", "BHN / HB"), ("hv", "HV"))
L_OUT_OF_RANGE = "Outside 20–68 HRC; this table does not cover it."
L_HOW_WE_TEST = "How we report hardness"
L_PRICE = "Ask for a quote"
L_SERVICES = "What we run"
L_UPDATED = "Updated"


# ------------------------------------------------- article copy ------------
# The words that make each page read as a written article rather than a
# template: an opening in plain sentences, headings written for that page,
# what we do with it at the works, and a closing paragraph that points on.
# Keyed by page. Links are written as page.html; build.py strips the .html.

def a(page, text):
    return f'<a href="{page}.html">{text}</a>'


BYLINE = "Everest Heat Treaters, Chennai"
PUBLISHED = "7 December 2026"
MIN_READ = "min read"

ARTICLE = {
    # ---------------------------------------------------------- grades ----
    "en8-hardness": dict(
        intro=["Ask for EN8 hardened and tempered and, in normal bar sizes, "
               "expect 201&ndash;255 BHN. That is BS 970 condition R, and it "
               "works out at up to about 25 HRC. Small sections can be tempered "
               "harder, to 25&ndash;35 HRC. The bar as it comes from the mill "
               "is softer, usually 150&ndash;210 BHN.",
               "On drawings you will also see it as 080M40. EN8D is 080A42, the "
               "same steel with a tighter carbon range, and it reaches the same "
               "figures. The nearest grades abroad are C40/C45 and AISI 1040."],
        table_h="EN8 hardness, condition by condition",
        table_intro="Brinell figures are the BS 970 ranges; the Rockwell column "
                    "is converted and rounded. Below 20 HRC the Rockwell C scale "
                    "stops meaning much, so the table says so instead of "
                    "giving a number.",
        notes_h="Why a thick EN8 bar won&rsquo;t harden through",
        notes=["EN8 has low hardenability. In a thick bar the quench only "
               "reaches full hardness in the outer layer, and the core stays "
               "much softer, whatever the drawing asks for. That is why the "
               "higher figures in the table are for small sections only.",
               "If you need high hardness right through a large section, "
               f"{a('en19-hardness', 'EN19')} or {a('en24-hardness', 'EN24')} "
               "will do what EN8 can&rsquo;t. If you need a hard wearing surface "
               "on a tough core, a case-hardening steel is the better answer, "
               "and EN8 isn&rsquo;t one."],
        ours_h="Sending EN8 to us",
        ours=[f"We {a('hardening-and-tempering', 'harden and temper')} EN8, "
              f"{a('normalising', 'normalise')} it after forging and "
              f"{a('annealing', 'anneal')} it when a part has to be machined "
              "soft. Put the hardness you need on the drawing along with the "
              "section size, and if the two don&rsquo;t agree we will tell you "
              "before the batch runs. The parts go back with a hardness report "
              "from our own Rockwell and Brinell testers."],
        next=f"If EN8 can&rsquo;t reach the hardness you need, "
             f"{a('en9-hardness', 'EN9')} goes a step harder with more carbon, and "
             f"{a('en19-hardness', 'EN19')} hardens right through a thicker section. "
             f"{a('c45-hardness', 'C45')} is its closest European cousin, and "
             f"the {a('hardness-conversion-chart', 'hardness conversion chart')} "
             "turns any figure here into HRC, BHN or HV.",
    ),
    "en9-hardness": dict(
        intro=["EN9 is usually bought rolled or bright drawn, and in that state "
               "it reads about 180&ndash;230 BHN, which is at or just under 20 "
               "HRC. When we harden and temper it, the usual target is "
               "30&ndash;40 HRC, about 286&ndash;371 BHN, set by the strength "
               "and wear the part needs.",
               "On drawings it is 070M55. The name carries the chemistry: 55 "
               "means about 0.55% carbon and 070 means about 0.70% manganese. "
               f"That extra carbon over {a('en8-hardness', 'EN8')} (080M40, "
               "about 0.40% carbon) is the whole difference: after the same "
               "treatment EN9 ends up harder and wears better, with a little "
               "less toughness."],
        table_h="EN9 hardness, as supplied and after heat treatment",
        table_intro="The supply range is from a steel stockist&rsquo;s EN9 "
                    "datasheet. The hardened and tempered range is what we "
                    "take EN9 to at our works. Brinell and Rockwell are paired "
                    "using the ASTM E140 table in our "
                    f"{a('hardness-conversion-chart', 'hardness converter')}.",
        notes_h="What EN9 can&rsquo;t do",
        notes=["EN9 is a plain carbon steel, so its hardenability is low. In a "
               "thick bar the quench reaches full hardness only near the "
               "surface, and the core stays softer. The higher end of the "
               "range is for modest sections.",
               "If the whole section has to be hard, "
               f"{a('en19-hardness', 'EN19')} or {a('en24-hardness', 'EN24')} "
               "will reach it where EN9 won&rsquo;t. If you need a hard wearing "
               "surface over a tough core, use a case-hardening steel."],
        ours_h="Sending EN9 to us",
        ours=[f"We {a('hardening-and-tempering', 'harden and temper')} EN9, "
              f"{a('normalising', 'normalise')} it after forging and "
              f"{a('annealing', 'anneal')} it when it has to be machined soft. "
              "Put the hardness you need and the section size on the drawing; "
              "if EN9 can&rsquo;t reach the figure at that size, we will tell "
              "you before the batch runs. Parts go back with a hardness report "
              "from our own Rockwell and Brinell testers."],
        next=f"Compare it with {a('en8-hardness', 'EN8 hardness')} and "
             f"{a('c45-hardness', 'C45')}, its nearest neighbours, or turn any "
             f"figure here into another scale with the "
             f"{a('hardness-conversion-chart', 'hardness conversion chart')}.",
    ),
    "en1a-hardness": dict(
        intro=["EN1A is 230M07 in BS 970. Its usual equivalents are 11SMn30 "
               "(Werkstoff 1.0715) and 9SMn28 in European standards, and SAE "
               "1213 or 1215 in the US. Some stockists also sell a leaded "
               "version, EN1A Pb, and call it 12L14; that is a different grade, "
               "so say which one you have.",
               "It is a free-cutting low-carbon steel, made for autos and CNC "
               "lathes: small turned parts, bushes, pins, fittings. As supplied "
               "it is soft, around 107&ndash;169 BHN. It cannot be through "
               "hardened, but it can be case hardened, and that is how most "
               "EN1A parts get their wearing surface."],
        table_h="EN1A as supplied and after case hardening",
        table_intro="The supply range is the published figure for 11SMn30. "
                    "The case depth is what our six-hour carburising soak "
                    "builds on EN1A at the works.",
        notes_h="Why EN1A won&rsquo;t through harden",
        notes=["With about 0.14% carbon at most, there is not enough carbon in "
               "EN1A to form hard martensite when it is quenched. Carburising "
               "puts carbon into the surface only, so the part ends up with a "
               "hard skin over a soft, tough core.",
               "Free-cutting grades carry sulphur, about 0.27&ndash;0.33% in "
               "11SMn30, so the chips break short on the lathe. The same "
               "sulphur makes them poor for welding and for parts that take "
               "heavy shock. For those, start from a case-hardening alloy such "
               f"as {a('16mncr5-hardness', '16MnCr5')} or "
               f"{a('20mncr5-hardness', '20MnCr5')}."],
        ours_h="Case hardening EN1A at our works",
        ours=[f"We {a('case-hardening', 'case harden')} EN1A in our pit "
              "furnace. A six-hour carburising soak builds a case about 1.5 to "
              "2 mm deep; the parts are then hardened and tempered. Put the "
              "case depth you need on the drawing, and we will tell you if it "
              "needs a longer or shorter soak. Parts go back with a hardness "
              "report."],
        next=f"For a tougher core under the case, read "
             f"{a('16mncr5-hardness', '16MnCr5 hardness')} or "
             f"{a('20mncr5-hardness', '20MnCr5')}; for how a case differs from "
             f"through hardening, read "
             f"{a('case-hardening-vs-through-hardening', 'case hardening vs through hardening')}.",
    ),
    "en19-hardness": dict(
        intro=["EN19 usually arrives as EN19T, already hardened and tempered at "
               "the mill to 248&ndash;302 BHN, about 24&ndash;32 HRC. When it is "
               "hardened and tempered for a particular part, the target is "
               "usually somewhere between 28 and 40 HRC, set by how strong the "
               "part needs to be.",
               "It is a chromium-molybdenum steel: 709M40 in BS 970, 42CrMo4 "
               "(1.7225) in Europe, and very close to AISI 4140. The chromium "
               "and molybdenum let it harden deeper than EN8 or C45, which is "
               "why so many medium-duty shafts, gears and high-tensile bolts "
               "are made from it."],
        table_h="EN19 hardness by condition",
        table_intro="T and V are BS 970 tensile conditions and the Brinell "
                    "ranges belong to them. The hardened and tempered range is "
                    "a typical working range, not a limit.",
        notes_h="EN19 or EN24?",
        notes=["EN19 holds its hardness well into the section, but a very large "
               "diameter will still be softer in the middle than at the surface. "
               "Tell us the section and we will tell you what the core will reach.",
               f"The usual alternative is {a('en24-hardness', 'EN24')}. It adds "
               "nickel, so it hardens deeper and stays tougher at the same "
               "hardness. For heavy sections, or a part that takes shock at high "
               "strength, EN24 is the safer choice. For most medium-duty work "
               "EN19 is enough."],
        ours_h="Sending EN19 to us",
        ours=[f"We {a('hardening-and-tempering', 'harden and temper')} EN19, oil "
              "quenched, and temper it to the hardness on your drawing. Forgings "
              f"can be {a('normalising', 'normalised')} first, and bar that is "
              f"too hard to machine can be {a('annealing', 'annealed')}. Each "
              "batch goes back with its hardness report."],
        next=f"{a('en24-hardness', 'EN24 hardness')} is the next step up, and "
             f"{a('en8-hardness', 'EN8')} the plainer steel below it. To turn a "
             "BHN figure from a mill certificate into HRC, use the "
             f"{a('hardness-conversion-chart', 'hardness conversion chart')}.",
    ),
    "en24-hardness": dict(
        intro=["EN24 is usually bought as EN24T, at 248&ndash;302 BHN, about "
               "24&ndash;32 HRC. Hardened and tempered for a heavily loaded "
               "part, it is typically taken to 32&ndash;45 HRC. BS 970 goes up "
               "to condition Z, 444 BHN and above, roughly 47 HRC.",
               "It is 817M40 in BS 970, in the 34CrNiMo6 family in Europe, and "
               "close to AISI 4340. Nickel, chromium and molybdenum together "
               "let it harden deep into a big section and still stay tough. "
               "That is why it ends up in axles, heavy shafts, gears and pins "
               "that must not break."],
        table_h="EN24 hardness by condition",
        table_intro="Each lettered condition is a BS 970 tensile range, and the "
                    "Brinell range goes with it. The Rockwell column is "
                    "converted and rounded.",
        notes_h="What makes EN24 different",
        notes=["EN24 is oil quenched. Its nickel keeps it tough at hardness "
               "levels where a plain carbon steel would be brittle, so it can "
               "run harder with less risk of cracking.",
               "If a part also needs a very hard surface, EN24 is hardened and "
               "tempered first and surface hardened afterwards. We don&rsquo;t "
               "run the surface hardening step ourselves, but we can tell you "
               "the order to do things in."],
        ours_h="Sending EN24 to us",
        ours=["EN24 is the steel we use to explain our own "
              f"{a('hardening-and-tempering', 'hardening and tempering')}: it is "
              "brought up to its hardening temperature, held until the whole "
              "section is through, quenched in oil, then tempered to your "
              "drawing and checked before it leaves. Bar that needs machining "
              f"first can be {a('annealing', 'annealed')}."],
        next=f"Compare it with {a('en19-hardness', 'EN19')} if you are choosing "
             f"between the two, or with {a('en31-hardness', 'EN31')} if the part "
             "needs wear resistance more than toughness. The "
             f"{a('hardness-conversion-chart', 'conversion chart')} covers every "
             "value in the table.",
    ),
    "en31-hardness": dict(
        intro=["Hardened and tempered, EN31 is usually 58&ndash;63 HRC. That "
               "high hardness is the whole reason it is used. Before machining "
               "it should be spheroidise annealed, to 207 BHN or less.",
               "It is the classic bearing steel: 535A99 in BS 970, 100Cr6 "
               "(1.3505) in Europe and SAE 52100 in America. Rollers, races, "
               "punches, gauges and wear parts are its usual jobs."],
        table_h="EN31 hardness by condition",
        table_intro="The annealed figure is the usual supply maximum. The "
                    "hardened ranges are working values; the temper decides "
                    "where in them a part lands.",
        notes_h="Hard, and with that, brittle",
        notes=["EN31 should always be annealed before it is machined. As rolled "
               "it is hard on tools and the finish suffers.",
               "At 60 HRC and above it has little toughness. Sharp internal "
               "corners and sudden changes of section are the usual reason a "
               "hardened EN31 part cracks, so we look for them on the drawing "
               "and say so before the batch runs. If the part takes shock, a "
               "higher temper, to about 55&ndash;58 HRC, buys back some "
               "toughness."],
        ours_h="Sending EN31 to us",
        ours=[f"We {a('annealing', 'anneal')} EN31 for machining, then "
              f"{a('hardening-and-tempering', 'harden and temper')} it, with a "
              "stabilising step so it holds its size, to the hardness on your "
              "drawing."],
        next=f"For a tool steel that reaches the same hardness with more wear "
             f"resistance, see {a('d2-hardness', 'D2')}. "
             f"{a('hardening-vs-tempering', 'Hardening vs tempering')} uses EN31 "
             "as its worked example.",
    ),
    "c45-hardness": dict(
        intro=["Quenched and tempered C45 in ordinary bar sizes comes out around "
               "200&ndash;250 BHN, up to about 24 HRC. Small parts hardened and "
               "only lightly tempered reach 45&ndash;55 HRC, and EN 10083-2 "
               "gives a minimum of 55 HRC at the surface after surface hardening.",
               "C45 is 1.0503 in the European numbering and very close to AISI "
               f"1045. In British terms it sits between {a('en8-hardness', 'EN8')} and {a('en9-hardness', 'EN9')}. It is the "
               "everyday European steel for shafts, gears, bolts and general "
               "machined parts."],
        table_h="C45 hardness by condition",
        table_intro="Figures follow EN 10083-2. Strength, and with it hardness, "
                    "falls as the section grows, which is why the quenched and "
                    "tempered row says up to 16 mm.",
        notes_h="Section size changes the answer",
        notes=["Like EN8, C45 hardens only near the surface of a thick bar. Its "
               "quenched and tempered strength drops as the section grows: "
               "EN 10083-2 gives 650&ndash;800 N/mm&sup2; for 16&ndash;40 mm and "
               "630&ndash;780 N/mm&sup2; for 40&ndash;100 mm.",
               "So a hardness that is easy on a 12 mm pin can be out of reach "
               "on a 60 mm shaft. When that happens the answer is usually a "
               f"deeper-hardening alloy such as {a('en19-hardness', 'EN19')}."],
        ours_h="Sending C45 to us",
        ours=[f"We {a('hardening-and-tempering', 'harden and temper')} C45, "
              f"{a('normalising', 'normalise')} it after forging and "
              f"{a('annealing', 'anneal')} it for machining. Send the section "
              "size with the hardness you need and we will confirm what is "
              "reachable before we start."],
        next=f"{a('en8-hardness', 'EN8')} is the nearest British grade. To compare "
             "a BHN figure with an HRC one, use the "
             f"{a('hardness-conversion-chart', 'hardness conversion chart')}.",
    ),
    "16mncr5-hardness": dict(
        intro=["After carburising, hardening and tempering, 16MnCr5 has a case "
               "of 58&ndash;62 HRC over a core of about 28&ndash;40 HRC. Where "
               "the core lands depends mostly on section size: thin parts end "
               "up near the top of that range, heavy ones near the bottom.",
               "It is 1.7131, close to SAE 5115, a manganese-chromium "
               "case-hardening steel for gears, pinions, shafts and pins, "
               "especially in automotive transmissions."],
        table_h="16MnCr5 hardness before and after case hardening",
        table_intro="The first two rows are supply conditions from EN 10084 "
                    "(+A annealed, +FP treated for ferrite-pearlite). The last "
                    "two are typical results after case hardening.",
        notes_h="Specifying the case",
        notes=["Case depth is ordered on the drawing, usually as effective case "
               "depth: the depth at which hardness falls to 550 HV. Give us that "
               "and the surface hardness, and we can set the cycle.",
               "As a guide, a six-hour carburising soak at our works gives a "
               "case of about 1.5 to 2 mm. Longer soaks go deeper."],
        ours_h="Sending 16MnCr5 to us",
        ours=[f"16MnCr5 goes through our {a('case-hardening', 'case hardening')}: "
              "gas carburised in the pit furnace, then hardened and tempered. If "
              "you need to machine it after carburising, we can let it cool in "
              "the furnace so it comes out soft, and harden it later."],
        next=f"{a('20mncr5-hardness', '20MnCr5')} is the same family with a "
             "stronger core. "
             f"{a('case-hardening-vs-through-hardening', 'Case hardening vs through hardening')} "
             "explains when a case-hardening grade is the right choice at all.",
    ),
    "20mncr5-hardness": dict(
        intro=["Case hardened 20MnCr5 has a case of 58&ndash;62 HRC and a core "
               "of about 32&ndash;45 HRC, depending on section. Annealed for "
               "machining it is 217 BHN or less.",
               "It is 1.7147, close to SAE 5120. With a little more carbon than "
               "16MnCr5, it is the choice for bigger gears, crown wheels and "
               "heavy-duty transmission shafts, where the core has to hold up "
               "a deeper case."],
        table_h="20MnCr5 hardness before and after case hardening",
        table_intro="Supply conditions are from EN 10084. The case and core rows "
                    "are typical after carburising, hardening and tempering.",
        notes_h="Why the stronger core matters",
        notes=["20MnCr5 takes a deeper effective case than 16MnCr5 in the same "
               "cycle and supports it with a stronger core.",
               "A hard case over a core that is too soft can collapse under "
               "heavy contact load. The stronger core is what prevents that on "
               "larger gears, and it is the main reason to pick 20MnCr5 over "
               "16MnCr5."],
        ours_h="Sending 20MnCr5 to us",
        ours=[f"We {a('case-hardening', 'case harden')} 20MnCr5 in our gas "
              "carburising pit furnaces and harden and temper it afterwards. "
              "Tell us the effective case depth and surface hardness on your "
              "drawing. A six-hour soak gives about 1.5 to 2 mm; deeper cases "
              "take longer."],
        next=f"Read {a('16mncr5-hardness', '16MnCr5')} for the lighter-duty "
             "sibling, or "
             f"{a('case-hardening-vs-through-hardening', 'case hardening vs through hardening')} "
             "if you are still choosing a grade.",
    ),
    "d2-hardness": dict(
        intro=["D2 is normally hardened and tempered to 58&ndash;62 HRC. "
               "Annealed, as it arrives for machining, it is about 255 BHN or "
               "less. D3 works in the same hardness range.",
               "D2 is 1.2379 (X153CrMoV12), the high-carbon, high-chromium cold "
               "work steel for blanking and forming dies, punches, shear blades "
               "and wear plates. D3, 1.2080 (X210Cr12), carries more carbon and "
               "chromium. It resists wear a little better and is more brittle."],
        table_h="D2 and D3 hardness",
        table_intro="Annealed figures are typical supply maximums. The hardened "
                    "range is the usual working hardness for dies and punches.",
        notes_h="Tempering a die properly",
        notes=["Tool steels are tempered at least twice. The second temper deals "
               "with structure left over from the first, so the die is stable "
               "and keeps its size in use.",
               "Choosing between the two: D3 for pure abrasive wear with little "
               "shock, D2 for almost everything else. D2 is the more forgiving "
               "steel."],
        ours_h="Sending D2 to us",
        ours=[f"We {a('hardening-and-tempering', 'harden and temper')} D2 and D3 "
              f"dies, punches and blades, and {a('annealing', 'anneal')} them "
              "when a tool needs reworking. Tell us what the tool does and we "
              "will suggest where in the 58&ndash;62 HRC range to aim."],
        next=f"{a('h13-hardness', 'H13')} is the hot work counterpart. "
             f"{a('en31-hardness', 'EN31')} reaches similar hardness and is used "
             "for smaller wear parts.",
    ),
    "h13-hardness": dict(
        intro=["H13 is usually hardened and tempered to 44&ndash;52 HRC. Die "
               "casting dies sit at the low end, where toughness matters most; "
               "forging and extrusion tools that need more wear resistance go "
               "higher. Annealed, it is about 229 BHN or less.",
               "It is 1.2344 (X40CrMoV5-1), the chromium hot work steel for die "
               "casting dies, extrusion tooling and forging dies, chosen because "
               "it stands up to heat checking and thermal shock."],
        table_h="H13 hardness by kind of tool",
        table_intro="These are typical working ranges, not limits in a standard.",
        notes_h="Toughness or wear: picking the number",
        notes=["H13 is tempered more than once. The final hardness is a trade "
               "between toughness against cracking and resistance to wear.",
               "A die that cracked early usually wanted to be softer; one that "
               "washed out or wore early can go harder. If you have a die that "
               "failed, tell us how, and we will suggest the hardness to try next."],
        ours_h="Sending H13 to us",
        ours=[f"We {a('hardening-and-tempering', 'harden and temper')} H13, with "
              f"more than one temper, and {a('annealing', 'anneal')} it for "
              "machining or rework. The hardness report goes back with the tool."],
        next=f"{a('d2-hardness', 'D2')} covers the cold work side. "
             f"{a('en24-hardness', 'EN24')} is worth reading if the part is a "
             "holder or bolster rather than the die itself.",
    ),
    "17-4-ph-hardness": dict(
        intro=["In condition H900, 17-4 PH is 40 HRC minimum, the hardest of its "
               "standard conditions. H1025 is 35 HRC minimum and H1150 is 28 HRC "
               "minimum. All of these come from ASTM A564.",
               "17-4 PH (UNS S17400, Type 630, 1.4542) is a stainless steel that "
               "gets its strength from ageing, not from a quench. The letter and "
               "number after it, H900 or H1150, tell you which ageing condition "
               "it was given, and with that, its hardness."],
        table_h="17-4 PH hardness by condition",
        table_intro="Minimums per ASTM A564. Condition A is the solution treated "
                    "state the material is supplied in.",
        notes_h="Why specifications ask for H1150",
        notes=["Higher ageing conditions trade strength for toughness and "
               "resistance to stress-corrosion cracking. Valve and oil-and-gas "
               "specifications often call for H1150 or H1150D for that reason."],
        ours_h="Sending 17-4 PH to us",
        ours=[f"We {a('solution-annealing', 'solution treat')} and "
              f"{a('precipitation-hardening', 'age')} 17-4 PH to the condition "
              "your drawing names, from H900 to H1150, and test it before it "
              "goes back."],
        next=f"{a('ss-410-420-hardness', 'SS 410 and 420')} are the stainless "
             f"grades that harden by quenching instead, and "
             f"{a('ss-304-316-hardness', 'SS 304 and 316')} explains why the "
             "everyday grades can&rsquo;t be hardened at all.",
    ),
    "ss-304-316-hardness": dict(
        intro=["Annealed 304 is 92 HRB / 201 BHN at most, and 316 is 95 HRB / "
               "217 BHN at most, under ASTM A240. Ordinary sheet and bar usually "
               "tests at about 70&ndash;90 HRB.",
               "If you came here to find out how to harden 304 or 316: heat "
               "treatment can&rsquo;t. These austenitic grades (1.4301 and "
               "1.4401) don&rsquo;t form martensite when they are quenched, so "
               "the only thing that makes them harder is cold work."],
        table_h="304 and 316 hardness",
        table_intro="Note the Rockwell B scale. Annealed austenitic stainless is "
                    "too soft for Rockwell C.",
        notes_h="What heat treatment does for them instead",
        notes=[f"What heat treatment does do for 304 and 316 is "
               f"{a('solution-annealing', 'solution annealing')}. It dissolves "
               "the chromium carbides that welding leaves at the grain "
               "boundaries, restores corrosion resistance and removes the "
               "magnetism that welding and forming bring in.",
               "Cold worked parts can test well above the annealed figures, past "
               "20 HRC in heavily worked material. Solution annealing takes "
               "them back to the softest state."],
        ours_h="Sending 304 or 316 to us",
        ours=["We solution anneal 304 and 316: held for a time set by "
              "thickness, often around two hours, then into the quench within "
              "20 seconds. The stabilised grades 321 and 347 also get "
              f"{a('stabilising', 'stabilising')} where their specification "
              "asks for it."],
        next=f"If you need a stainless steel that can be hardened, read "
             f"{a('ss-410-420-hardness', 'SS 410 and 420')} or "
             f"{a('17-4-ph-hardness', '17-4 PH')}.",
    ),
    "ss-410-420-hardness": dict(
        intro=["Hardened and tempered, 410 and 420 are typically 40&ndash;50 "
               "HRC, with 420 at the top of that range because it carries more "
               "carbon. Annealed 410 is 217 BHN / 96 HRB at most under ASTM A240.",
               "These are the martensitic stainless steels: 1.4006 for 410, "
               "1.4021 or 1.4028 for 420. Unlike 304, they harden like carbon "
               "steel, which is why they turn up in valve trim, pump shafts, "
               "cutlery and surgical tools."],
        table_h="410 and 420 hardness",
        table_intro="Annealed figures are ASTM A240 maximums; the hardened "
                    "ranges are typical working values.",
        notes_h="The tempering range to avoid",
        notes=["One band of tempering temperatures lowers both toughness and "
               "corrosion resistance in these grades, so it is avoided. Valve "
               "specifications usually set a maximum hardness instead, for "
               "example 22 HRC under NACE MR0175 for sour service."],
        ours_h="Sending 410 or 420 to us",
        ours=[f"We {a('hardening-and-tempering', 'harden and temper')} 410 and "
              f"420, and {a('annealing', 'anneal')} them, letting them cool "
              "inside the furnace and taking them out only once they are cool. "
              "If the part is for sour service, give us the maximum hardness "
              "from your specification."],
        next=f"{a('17-4-ph-hardness', '17-4 PH')} is the other hardenable "
             f"stainless family. {a('ss-304-316-hardness', 'SS 304 and 316')} "
             "covers the grades that can&rsquo;t be hardened.",
    ),

    # -------------------------------------------------------- processes ---
    "hardening-and-tempering": dict(
        ours_h="How we run it",
        ours=["Take EN24. We bring it up to its hardening temperature, hold it "
              "until the full section is through, and quench it in oil. It is "
              "then tempered to the hardness on your drawing and checked before "
              "it leaves, and the report goes back with the parts.",
              f"The grades we commonly treat this way are {a('en24-hardness', 'EN24')}, "
              f"{a('en19-hardness', 'EN19')}, {a('en8-hardness', 'EN8')}, {a('en9-hardness', 'EN9')}, "
              f"{a('en31-hardness', 'EN31')}, {a('c45-hardness', 'C45')} and "
              f"{a('ss-410-420-hardness', '410 stainless')}."],
        faq_h="Questions about hardening and tempering",
        next=f"{a('hardening-vs-tempering', 'Hardening vs tempering')} explains "
             "why the two steps always go together. If your part needs a hard "
             "skin over a tough core instead, read "
             f"{a('case-hardening-vs-through-hardening', 'case hardening vs through hardening')}.",
    ),
    "case-hardening": dict(
        ours_h="How we run it",
        ours=[f"Take {a('en1a-hardness', 'EN1A')}. We carburise it in the pit furnace, where a six-hour "
              "soak builds a case about 1.5 to 2 mm deep. For case hardening "
              "and tempering, the charge is then brought down to its hardening "
              "temperature, soaked for an hour and quenched in oil or water, "
              "depending on the grade. When only the case is wanted, the parts "
              "cool inside the furnace and come out ready for machining.",
              "The grades that come to us for it are EN1A, EN36, EN353, SAE "
              f"8620, {a('16mncr5-hardness', '16MnCr5')} and "
              f"{a('20mncr5-hardness', '20MnCr5')}."],
        faq_h="Questions about case hardening",
        next=f"{a('case-hardening-vs-through-hardening', 'Case hardening vs through hardening')} "
             "helps if you are still choosing a grade, and "
             f"{a('carburising-vs-nitriding', 'carburising vs nitriding')} "
             "explains the process we don&rsquo;t run.",
    ),
    "stress-relieving": dict(
        ours_h="How we run it",
        ours=["Most of our stress relieving is welded work. A cast valve body "
              "with weld built up on top, for example, carries different "
              "stresses in the base metal and in the weld. We hold the whole "
              "part at the temperature its grade and welding procedure call "
              "for, then cool it slowly so both relax evenly."],
        faq_h="Questions about stress relieving",
        next=f"{a('annealing-vs-normalising', 'Annealing vs normalising')} covers "
             "the two treatments most often confused with stress relieving. "
             "Both soften the steel; stress relieving doesn&rsquo;t.",
    ),
    "annealing": dict(
        ours_h="How we run it",
        ours=["Take 410 stainless. We bring it to its annealing temperature, "
              "soak it for its section, then let it cool inside the furnace and "
              "take it out only once it has cooled.",
              f"Besides 410 we anneal {a('en31-hardness', 'EN31')}, "
              f"{a('en8-hardness', 'EN8')} and {a('c45-hardness', 'C45')}, and "
              "forgings and castings that came out too hard to machine."],
        faq_h="Questions about annealing",
        next=f"{a('annealing-vs-normalising', 'Annealing vs normalising')} sets "
             f"the two side by side. If the part is welded and only needs its "
             f"stress taken out, read {a('stress-relieving', 'stress relieving')}.",
    ),
    "normalising": dict(
        ours_h="What comes to us",
        ours=[f"Mostly forgings, in {a('en8-hardness', 'EN8')}, "
              f"{a('en19-hardness', 'EN19')}, {a('c45-hardness', 'C45')} and "
              "other carbon steels. The temperature follows the grade and the "
              "standard; the holding time follows the thickness."],
        faq_h="Questions about normalising",
        next=f"{a('annealing-vs-normalising', 'Annealing vs normalising')} "
             "explains how the two differ and when to choose each.",
    ),
    "solution-annealing": dict(
        faq_h="Questions about solution annealing",
        next=f"{a('ss-304-316-hardness', 'SS 304 and 316 hardness')} explains why "
             "these grades soften rather than harden, and "
             f"{a('stabilising', 'stabilising')} covers 321 and 347.",
    ),
    "precipitation-hardening": dict(
        faq_h="Questions about age hardening",
        next=f"{a('17-4-ph-hardness', '17-4 PH hardness')} lists the hardness for "
             "every condition from H900 to H1150.",
    ),
    "stabilising": dict(
        faq_h="Questions about stabilising",
        next=f"Stabilised grades are also {a('solution-annealing', 'solution annealed')}, "
             f"and {a('ss-304-316-hardness', 'SS 304 and 316 hardness')} explains "
             "the grain-boundary problem in the ordinary grades.",
    ),

    # ---------------------------------------------------------- guides ----
    "hardening-vs-tempering": dict(
        table_h="The two steps side by side",
        faq_h="Other questions",
        next=f"For the process as we run it, see "
             f"{a('hardening-and-tempering', 'hardening and tempering')}. "
             f"{a('en31-hardness', 'EN31 hardness')} has the full figures for the "
             "worked example above.",
    ),
    "annealing-vs-normalising": dict(
        table_h="Annealing and normalising compared",
        faq_h="Other questions",
        next=f"Each has its own page: {a('annealing', 'annealing')} and "
             f"{a('normalising', 'normalising')}. If what you need is to take "
             "the stress out of a welded part without softening it, that is "
             f"{a('stress-relieving', 'stress relieving')}.",
    ),
    "case-hardening-vs-through-hardening": dict(
        table_h="How the two compare",
        faq_h="Other questions",
        next=f"{a('case-hardening', 'Case hardening')} and "
             f"{a('hardening-and-tempering', 'hardening and tempering')} describe "
             f"each process as we run it. {a('20mncr5-hardness', '20MnCr5 hardness')} "
             "shows case and core figures for a typical gear steel.",
    ),
    "carburising-vs-nitriding": dict(
        table_h="Carburising and nitriding compared",
        faq_h="Other questions",
        next=f"Read {a('case-hardening', 'case hardening')} for how we carburise, "
             f"and {a('case-hardening-vs-through-hardening', 'case hardening vs through hardening')} "
             "if you are deciding whether the part needs a case at all.",
    ),

    # ---------------------------------------------------- the converter ---
    "hardness-conversion-chart": dict(
        faq_h="Converting hardness: common questions",
        next=f"To see these numbers against real grades, read "
             f"{a('en8-hardness', 'EN8')}, {a('en24-hardness', 'EN24')} or "
             f"{a('en31-hardness', 'EN31')} hardness. Every guide is listed on "
             f"the {a('heat-treatment-guides', 'guides page')}.",
    ),

    # ---------------------------------------------------- chennai page ----
    "heat-treatment-chennai": dict(
        services_h="What we run",
        services_intro="Eight processes, all in our own furnaces. Each has its "
                       "own page if you want the detail:",
        services={
            "hardening-tempering": "quenched and tempered to the hardness on your "
                                   "drawing, for carbon, alloy, tool and 410 stainless steels.",
            "case-hardening": "gas carburised in our own pit furnaces, for a hard "
                              "case over a tough core.",
            "annealing": "the softest state, for machining and forming, including "
                         "spheroidise annealing of EN31.",
            "normalising": "a fine, even grain after forging or casting, tempered "
                           "where the specification asks.",
            "stress-relieving": "furnace stress relieving and PWHT for weldments and "
                                "castings up to 3 m long.",
            "solution-annealing": "for 304, 316, 321, 347 and duplex, quenched "
                                  "within 20 seconds of leaving the furnace.",
            "age-hardening": "17-4 PH, other PH stainless steels and 718, aged to "
                             "the condition on your drawing.",
            "stabilising": "for F321 and F347, to the cycle their specification sets.",
        },
        services_dont="We don&rsquo;t do induction hardening, nitriding or "
                      "vacuum hardening. If your part needs one of those, we "
                      "will say so rather than send it elsewhere quietly.",
        faq_h="Before you send work",
        next=f"If you already know the grade, the hardness pages give the "
             f"figures: {a('en8-hardness', 'EN8')}, {a('en19-hardness', 'EN19')}, "
             f"{a('en24-hardness', 'EN24')}, {a('en31-hardness', 'EN31')} and "
             f"more. Everything is listed on the {a('heat-treatment-guides', 'guides page')}.",
    ),
}
