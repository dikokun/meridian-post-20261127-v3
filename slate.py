# Slate for THE MERIDIAN POST v2 (Path B fresh build).
# Content transcribed firsthand from the counting entry image
# (~/workspace/makefun/newsimg27/out/entry-A.png, 2x crops) and the
# research sheet (~/workspace/makefun/newsimg27/research.md section 5).
# Facts/headlines/decks are IDENTICAL to the counting entry; only the
# illustration code changed.

TOP_LEFT = "THE MERIDIAN POST \u2014 THE WORLD IN ONE DAY"
TOP_RIGHT = "44 STORIES \u00b7 7 REGIONS \u00b7 ALL FROM THIS ONE DAY"
TITLE = "Friday 27 November 2026"
KICKER = "NZ coalition falls one seat short \u00b7 US disables Iran blockade runner \u00b7 China stocks leap 4.2%"

REGIONS = [("EUROPE", 11, "#274b8f"), ("ASIA", 10, "#b02a30"), ("AMERICAS", 6, "#1e7a46"),
           ("MIDDLE EAST", 5, "#8a6d1f"), ("AFRICA", 5, "#7a4a21"), ("WORLD", 4, "#444444"),
           ("OCEANIA", 3, "#1f6f8f")]

STATS = [("65 / 130", "NZ COALITION SEATS \u2014 66 GOVERN"),
         ("+4.2%", "CSI 300: BEST DAY IN TWO YEARS"),
         ("155", "RUSSIAN DRONES FIRED AT UKRAINE"),
         ("7,297.49", "S&P 500 CLOSE, UP 1.60%"),
         ("114.81", "MALININ'S WORLD-RECORD SCORE"),
         ("\u20ac556bn", "GERMAN 2027 BUDGET, PASSED")]

TIMELINE = [("01:59", "NZ final count"), ("06:24", "China stocks close"),
            ("12:43", "Malinin record"), ("13:53", "UK cyber incident"),
            ("15:30", "Bundestag budget"), ("17:57", "Kenya verdict"),
            ("19:36", "Canada Bill 21 ruling")]

# scene key, number, place, chip, tag (in-art verdict bar), section, headline, deck, source
HEROES = [
    ("wellington", 1, "WELLINGTON", "OFFICIAL", "65 OF 130 \u2014 66 TO GOVERN",
     "OCEANIA \u00b7 ELECTION", "One Seat Short",
     "Final count: the coalition holds 65 of 130 seats, one short of the 66 that govern. Opportunity's seven MPs now hold the balance.",
     "Electoral Commission \u00b7 Reuters"),
    ("archer", 2, "GULF OF OMAN", "OFFICIAL", "PROPULSION DISABLED \u2014 CREW UNHARMED",
     "MIDDLE EAST \u00b7 IRAN WAR", "Blockade Runner Disabled",
     "Struck Thursday leaving Bandar Abbas, confirmed Friday: precision fire wrecked the Pacific Archer's propulsion. Her crew is unharmed.",
     "US Central Command \u00b7 AP"),
    ("shanghai", 3, "SHANGHAI", "REPORTED", "CHIP STOCKS +19% \u2014 A RECORD DAY",
     "ASIA \u00b7 MARKETS", "Stocks Leap 4.2%",
     "China's CSI 300 posts its best day in two years as Beijing pledges its 'national team' will backstop the market. Chip stocks jump 19%, a record.",
     "Reuters \u00b7 Xinhua"),
]

MIDS = [
    ("kyiv", 4, "KYIV", "REPORTED", "110 OF 155 DOWNED OR JAMMED",
     "EUROPE \u00b7 WAR", "155 Drones, One Night",
     "Russia's largest November salvo: 110 downed or jammed, hits at 27 sites cut power in six regions.",
     "Ukrainian Air Force \u00b7 Ukrinform"),
    ("newyork", 5, "NEW YORK", "REPORTED", "S&P 500 +1.60% \u2014 7,297.49",
     "AMERICAS \u00b7 MARKETS", "Wall Street's Best Week",
     "The S&P 500 climbs 1.60% to 7,297.49 in a half-day session; tech leads a rebound from the correction.",
     "NYSE close \u00b7 CNBC"),
    ("mombasa", 6, "MOMBASA", "OFFICIAL", "123 FOLLOWERS \u2014 MANSLAUGHTER",
     "AFRICA \u00b7 JUSTICE", "Cult Leader Guilty",
     "Convicted of manslaughter over 123 followers who starved at Shakahola. He is already serving 200 years.",
     "Mombasa court \u00b7 Reuters"),
    ("london", 7, "LONDON", "OFFICIAL", "DWP SITES DOWN AS A PRECAUTION",
     "EUROPE \u00b7 CYBER", "Benefit Sites Go Offline",
     "A cyber incident pulls DWP benefit and pension services down as a precaution.",
     "DWP \u00b7 BBC"),
    ("berlin", 8, "BERLIN", "OFFICIAL", "PASSED 317\u2013260 FOR 2027",
     "EUROPE \u00b7 BUDGET", "\u20ac556bn Budget Passes",
     "The Bundestag approves Germany's 2027 budget 317\u2013260: \u20ac210bn of borrowing, defence near \u20ac140bn.",
     "Bundestag \u00b7 Euronews"),
    ("brussels", 9, "BRUSSELS", "OFFICIAL", "UKRAINE LOAN WAITS FOR DECEMBER",
     "EUROPE \u00b7 EU SUMMIT", "Summit Ends, No Deal",
     "Talks on the \u20ac1.58tn budget break after midnight; Friday's session is cancelled. The Ukraine loan waits.",
     "European Council \u00b7 France 24"),
    ("tokyo", 10, "TOKYO", "OFFICIAL", "SHORT PROGRAMME \u2014 NHK TROPHY",
     "ASIA \u00b7 SPORT", "Skating Record: 114.81",
     "Ilia Malinin breaks Chen's short-programme world record at the NHK Trophy.",
     "NHK Trophy \u00b7 AFP"),
    ("oslo", 11, "OSLO", "OFFICIAL", "ALL DEPARTURES CANCELLED",
     "EUROPE \u00b7 AVIATION", "Airline Goes Bankrupt",
     "Norse Atlantic files for bankruptcy and cancels its departures. Norway's long-haul experiment is over.",
     "Company \u00b7 CNBC"),
    ("entebbe", 12, "ENTEBBE", "OFFICIAL", "FIRST mRNA EBOLA TRIAL IN AFRICA",
     "AFRICA \u00b7 HEALTH", "Ebola Vaccine Trial Opens",
     "Africa's first mRNA Ebola vaccine trial opens. DR Congo's outbreak has killed more than 5,700.",
     "UVRI \u00b7 Euronews"),
    ("seoul", 13, "SEOUL", "OFFICIAL", "SENT BACK ACROSS THE SEA BORDER",
     "ASIA \u00b7 KOREAS", "Six Fishermen Sent Home",
     "Six North Koreans found drifting on a wooden boat chose to return, and were sent back over the sea border.",
     "Unification Ministry \u00b7 Yonhap"),
]

# number, place, text, flag bands (top..bottom colours; "dot:#c00" = white flag + red disc)
BRIEFS = [
    (14, "Gaza", "Hamas chief's son survives a dawn strike", ["#000000", "#ffffff", "#007a3d"]),
    (15, "Hormuz", "Iran says two tankers struck its naval mines", ["#239f40", "#ffffff", "#da0000"]),
    (16, "Tokyo", "Inflation runs at 2.9% as the Nikkei jumps 2.11%", ["#ffffff", "dot:#bc002d", "#ffffff"]),
    (17, "Madrid", "Campaigning ends; Spain votes in Sunday's election", ["#aa151b", "#f1bf00", "#aa151b"]),
    (18, "Lusail", "Antonelli is fastest in Qatar Grand Prix practice", ["#8a1538", "#8a1538", "#ffffff"]),
    (19, "Melbourne", "North Melbourne seal an AFLW three-peat, 44–18", ["#00008b", "#ffffff", "#00008b"]),
    (20, "Marseille", "Fan violence prompts UEFA to open an inquiry", ["#0055a4", "#ffffff", "#ef4135"]),
    (21, "East Darfur", "RSF raids kill 14 people across Darfur and Kordofan", ["#007229", "#ffffff", "#000000"]),
    (22, "Walldorf", "SAP weighs cutting more than 10,000 jobs over AI", ["#000000", "#dd0000", "#ffcc00"]),
    (23, "Madurai", "Top court orders a lamp to be lit on a disputed hill", ["#ff9933", "#ffffff", "#138808"]),
    (24, "Paris", "France has slipped into a technical recession", ["#0055a4", "#ffffff", "#ef4135"]),
    (25, "Canary Islands", "Eight die on a migrant boat; 100 are rescued", ["#aa151b", "#f1bf00", "#aa151b"]),
    (26, "Mexico City", "Sheinbaum protests the US drug tip line plan", ["#006847", "#ffffff", "#ce1126"]),
    (27, "Kyiv", "Ukraine offers a Black Sea ceasefire to Russia", ["#005bbb", "#ffd500", "#ffd500"]),
    (28, "New York", "Gold lifts off a 15-month low to reach $3,591", ["#3c3b6e", "#ffffff", "#b22234"]),
    (29, "New York", "Black Friday online sales hit $9.7bn", ["#3c3b6e", "#ffffff", "#b22234"]),
    (30, "20+ Countries", "Amazon strikes begin on Black Friday", ["#444444", "#ffffff", "#b02a30"]),
    (31, "Christchurch", "New Zealand end day one on 246–5 against India", ["#000000", "#ffffff", "#000000"]),
    (32, "Washington", "Hackers breach a US Air Force cloud system", ["#3c3b6e", "#ffffff", "#b22234"]),
    (33, "Cupertino", "OpenAI files a countersuit against Apple", ["#3c3b6e", "#ffffff", "#b22234"]),
    (34, "S\u00e3o Paulo", "Brazilian markets rally on the new finance chief", ["#009c3b", "#ffdf00", "#002776"]),
    (35, "Taipei", "China sends warplanes as campaigning ends in Taiwan", ["#fe0000", "#ffffff", "#000095"]),
    (36, "Manila", "VP Duterte rules out resigning from office", ["#0038a8", "#ce1126", "#fcd116"]),
    (37, "Hanoi", "CPTPP opens entry talks with three new states", ["#da251d", "#ffde00", "#da251d"]),
    (38, "Islamabad", "The ADB approves $48m for farms and flood aid", ["#01411c", "#ffffff", "#01411c"]),
    (39, "Beirut", "A plan would keep UN peacekeepers on the border", ["#ed1c24", "#ffffff", "#00a651"]),
    (40, "Johannesburg", "City council elects Mashaba as the new mayor", ["#007a4d", "#ffb612", "#de3831"]),
    (41, "Plateau State", "Gunmen kill at least 17 people in village attacks", ["#008751", "#ffffff", "#008751"]),
    (42, "Bogor", "The search for 14 lost miners is called off", ["#ff0000", "#ffffff", "#ff0000"]),
    (43, "Mariana Trench", "Deepest sea eruption yet is found 6.5 km down", ["#3c3b6e", "#ffffff", "#b22234"]),
    (44, "Geneva", "WHO warns measles is back as the fight stalls", ["#da291c", "#ffffff", "#da291c"]),
]
# column layout of briefs in the ALSO zone (by story number) — v3: four
# columns of two-line briefs at a fixed 9.5px (v2 fitted one-liners down
# to 6.5px and the map-side column overflowed into the map's dot field).
BRIEF_COLS = [[14, 18, 22, 26, 30, 34, 38, 42],
              [15, 19, 23, 27, 31, 35, 39, 43],
              [16, 20, 24, 28, 32, 36, 40, 44],
              [17, 21, 25, 29, 33, 37, 41]]

DATE_CHECK_INTRO = "Every story above happened, or was first reported, on Friday 27 November 2026. Left out, because they belong to other days:"
DATE_CHECK = [
    ("Kuwait drone strike kills two Italians", "Thu 26 Nov \u2014 Thursday's strike; the summons was Friday's."),
    ("Thanksgiving storm cuts power to 961,000", "Thu 26 Nov \u2014 it struck on the holiday; Friday was clear-up."),
    ("Depardieu sent for trial, 2018 allegation", "Thu 26 Nov \u2014 the Paris court ordered it a day earlier."),
    ("Diesel tanker capsizes off Ibiza", "Thu 26 Nov \u2014 the tanker went over on Thursday."),
    ("Guinea-Bissau delays elections to 2028", "Thu 26 Nov \u2014 the junta announced it a day earlier."),
    ("UK net migration 77,000, lowest since 1997", "Thu 26 Nov \u2014 the ONS published the figures Thursday."),
    ("Cairo tanker-truck fire kills 31", "Wed 25 Nov \u2014 two days before this edition's day."),
    ("Estonia shuts Russia border crossings", "15 Nov \u2014 a fortnight old, however often reposted."),
]

FOOTER = ("HOW SURE \u2014 OFFICIAL: an authority's own count, ruling or statement \u00b7 REPORTED: carried by the named wire \u00b7 "
          "ON RECORD: a named person said it \u00b7 CLAIM: one side's account \u00b7 Scenes are drawn illustrations, not photographs")

# map pins: story number -> (lon, lat)
PINS = {1: (174.8, -41.3), 2: (57.0, 24.5), 3: (121.5, 31.2), 4: (30.5, 50.4),
        5: (-74.0, 40.7), 6: (39.7, -4.05), 7: (-0.1, 51.5), 8: (13.4, 52.5),
        9: (4.35, 50.85), 10: (139.7, 35.7), 11: (10.75, 59.9), 12: (32.5, 0.05),
        13: (127.0, 37.5)}
