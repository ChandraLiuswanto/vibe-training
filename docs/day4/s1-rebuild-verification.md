# Day 4 · Session 1 rebuild verification

This record describes the visual rebuild and image passes before the plain-English copy revision. For current slide titles, counts and render checks, see the [deck report](s1-report.md) and [clarity review](s1-clarity-review.md). The rebuild preserved the 15-slide sequence, 120 minutes of notes (40 minutes of guided practice), the first review’s read-only limits, and separate approval for any fix. No production data, security scan, participant app, or agent review was used in verification.

The composition reference guided the two dark typographic bookends, full-width prompt, and annotated finding. The original footer-adjusted reference governs the 1600 × 900 stage, Noto Sans, warm white, ink and red, and the single footer at x=1536 (right edge) and y=838. Grouping the open and close together and both checklists together still leaves **13 layout families**; no family repeats consecutively. Slide 4 pairs a server-configuration example with a real GitHub Docs warning. Slide 5 places the OWASP excerpt below the permissions matrix. Slides 7, 10 and 13 place a supporting image, annotation or mockup on the right; slide 6 places the screenshot below the flow.

| Slide | Layout family | Visible words | Notes (min) |
|---:|---|---:|---:|
| 01 | Statement opener with sample dashboard | 30 | 5 |
| 02 | Two-column comparison | 32 | 5 |
| 03 | Scope ledger | 30 | 6 |
| 04 | Credential boundary with GitHub warning | 40 | 5 |
| 05 | Permissions matrix with OWASP excerpt | 53 | 6 |
| 06 | Horizontal process with OWASP table excerpt | 39 | 5 |
| 07 | Numbered audit checklist with rack photo | 37 | 5 |
| 08 | Reference index | 26 | 6 |
| 09 | Full-width prompt | 92 | 8 |
| 10 | Annotated finding | 38 | 6 |
| 11 | Decision fork | 25 | 5 |
| 12 | Before, after and unchanged error response | 33 | 5 |
| 13 | Verification checklist with sample dashboard | 38 | 8 |
| 14 | Four-step practice sequence | 52 | 40 |
| 15 | Typographic statement closer | 23 | 5 |

Counts include headers, footers, labels, numbered steps, source credits and words in the three documentation images. Slide 5 exceeds 40 words because it preserves both the comparison table and the verbatim source rule. Slide 9 is the other exception: the entire prompt stays selectable in one place because it carries the six checks, read-only scope, evidence and status instructions, and approval gate. Slide 14 is within the 60-word exercise budget. The secret name, dashboard access, date range, and price-endpoint findings and checks are examples, not verified behavior of an app.

## What passed

- Captured and inspected all 15 Orca renders at 1600 × 900. Checked the prompt and longest title at full size, and inspected the 390 × 844 phone capture. All slide text and footer bounds passed at 1600 × 900, 1280 × 720, 1440 × 1000, 390 × 844 and 320 × 568. Portrait uses the same centered, letterboxed stage, so dense text is small on a phone.
- Physical keyboard events through Orca confirmed arrow navigation, Home/End, the first/last limits, visible Tab focus, and **N** then **Escape**. Fourteen inactive slides remained inert.
- The local file opened with the browser offline. Orca reported no non-data resource loads, embedded Noto Sans loaded, and reduced motion disabled the slide animation. The two OWASP references require a connection when opened.
- Exported 15 landscape PDF pages (1200 × 675.12 pt). Each has its approved title and one numbered footer in order; notes are absent.

## Image-led pass checks

- Reviewed all 15 renders in the contact sheet and both updated slides at 1600 × 900. Checked all slide bounds and the numbered footer at 1600 × 900, 1280 × 720, 1440 × 1000, 390 × 844 and 320 × 568. The two new excerpts are legible at full size; dense text remains small on a portrait phone.
- Reloaded in Orca with the browser offline. All four images decoded; embedded Noto Sans loaded; no non-data resources were requested. Verified arrow navigation and limits, Home/End, **N** and **Escape**, and inertness of the 14 inactive slides.
- Chrome printed 15 landscape pages (1200 × 675.12 pt). Verified all 15 titles, one numbered footer on each page, images and credit text on pages 4–7, and no printed notes. Compared the current slides with the prior version: all original titles, notes, minutes and links remain.

## Earlier asset-pass checks

- Re-rendered and inspected all 15 slides at 1600 × 900 after adding visuals, plus the two web assets at full size. Rechecked stage centering, text and image bounds, and footer position at 1600 × 900, 1280 × 720, 1440 × 1000, 390 × 844 and 320 × 568.
- On an offline reload, both embedded images decoded (567 × 93 PNG and 409 × 620 JPEG). No non-data resources loaded; embedded Noto Sans and reduced motion passed. Rechecked physical arrow/Home/End limits, visible Tab focus and **N**/**Escape** with the new source note. Fourteen inactive slides stayed inert.
- Re-exported 15 landscape PDF pages. Verified title and one numbered footer on every page, the two images and credits on pages 6 and 7, and no notes. Compared with the pre-edit deck: every approved title and original note remains, including all timings and both original OWASP links.
- See [asset provenance and reuse terms](s1-sources.md). The dated screenshot text is also supplied in its alt text. On portrait phones, the fixed stage makes the screenshot small.

## Skill checks and limits

The stock taste layout checker ran at 1600 × 900 and 390 × 844. Its only finding at both sizes was `container: no .wrap`: this deck uses a scaled slide stage, not a scrolling page container. The five-viewport stage, text and footer checks cover the actual layout. Copy lint returned no failures and one `copy-eyebrows` warning: it counts teaching labels across the whole HTML as if they were on one page. Labels identify examples, evidence or scope, and were retained. The website finish gate, scrolling and hero-motion tests, and physical devices were not used.

## Rendered previews

Current previews in `/home/chandraliuswanto/.pi/agent/generated-images/`: `day4-s1-image-led-contact.png` (all slides), `day4-s1-image-led-slide-04.png` (GitHub warning) and `day4-s1-image-led-slide-05.png` (OWASP authorization excerpt). The `day4-s1-assets-*` and `day4-s1-rebuild-*` previews document earlier passes.
