# Session 02 visual review

**Pass against the approved visual reference.** I opened `decks/day4-s2.html#5` as a local file in the Orca headless browser, waited for its embedded Noto Sans, and compared its 1600 × 900 screenshot with the approved PNG. I reviewed a contact sheet of all 18 slides and checked their text bounds in the browser.

## Slide 5 comparison

| Element | Approved PNG | Browser render |
|---|---|---|
| Header ink/red mark bounds | x64–317, y49–65 | x64–318, y49–65 |
| Title | x64; glyphs y132–262 | x64; glyphs y130–260, CSS title top y115 |
| Title and footer rules | y300–301 and y802 | Same y positions; spans x64–1535, 1 px shorter at the right edge |
| Body start | kicker y357, first line y412 | Same |
| Diagram bounds | roughly x820–1514, y370–706 | x820–1515, y370–706 |
| Footer glyphs | x1359–1535, y844–855 | x1358–1535, y844–855; `VPS DEPLOYMENT / 05`, no bottom-left footer |

The approved slide copy in the deck makes the second title line wider and leaves fewer lines in the left body than the reference artwork; there is no collision and no reason to substitute the mockup wording. Other visual differences are minor: the left takeaway starts 3 px higher; the laptop base sits about 5–6 px lower; the server lights and arrowhead are slightly larger. The darker red for small text is a useful contrast correction; decorative red and the canvas match the reference colors.

## Across the deck

- The all-slide contact sheet shows consistent furniture and no visible overlaps. Browser checks found no title past the y300 rule, no body or SVG text outside the content bounds, and no overlapping SVG label rectangles. All footers put the right edge at x1536 and the line box at y838.
- Optional copy/layout polish: slide 8 wraps `alone.` onto its own line and slide 12 wraps `app.` onto its own line. Both fit. If revising, avoid a per-slide font reduction just to remove those wraps.
- Slide 5 stays at 1280 × 720 on a 1280 × 720 viewport; at 390 × 844 it scales to 390 × 219.375 and centers vertically. Mobile controls sit in the top letterbox rather than over the slide. Title line breaks are unchanged.
- ArrowRight at slide 18 stayed on slide 18; ArrowLeft returned to 17, where 17 inactive slides were inert. The browser loaded Noto Sans from the file and recorded no HTTP(S) resource loads. Timing metadata sums to 120 minutes. Counting visible text outside headings, including chrome and SVG labels, gives 28–40 words per slide; slide 5 is the 40-word maximum.

## Evidence and scope

- [Slide 5, 1600 × 900](/var/tmp/orca-browser-screenshots/97afe409-9f73-45a3-90e3-10a02204774d-screenshot.png)
- [All 18 slides, contact sheet](/var/tmp/orca-browser-screenshots/day4-s2-contact-sheet-20261206.png)
- [Slide 5, 390 × 844](/var/tmp/orca-browser-screenshots/a1e3adc3-977f-496c-adfc-e9f9a703c506-screenshot.png)

This was a read-only visual spot check with all-slide bounds and thumbnail coverage. I did not test PDF pagination, notes interaction, reduced motion, or complete keyboard/focus behavior.
