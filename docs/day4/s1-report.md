# Day 4 · Session 1 — App security review

Deck: `decks/day4-s1.html`. The 15 slides keep the same order and teach Review → Inspect → Decide → Verify through an illustrative price-error example. The notes cover 120 minutes, including 40 minutes of guided practice. Press **N** for speaker notes. The facilitator prepares and tests access to approved local practice files with sample data before class. If access cannot be restricted, use slide 10. Any fix needs separate approval. See the [clarity and story review](s1-clarity-review.md) for the applied fixes and current verification.

| # | Title | Visible words | Notes (min) | Budget exception |
|---:|---|---:|---:|---|
| 01 | A working dashboard can hide security problems. | 35 | 5 | — |
| 02 | An error message can show visitors details meant for staff. | 31 | 5 | — |
| 03 | The first review must let the agent read files without changing them. | 33 | 6 | — |
| 04 | Private app keys belong in server settings. | 40 | 5 | — |
| 05 | Signing in doesn’t give someone permission to change settings. | 55 | 6 | The comparison table and verbatim OWASP rule stay together so readers can connect the viewer example to the rule. |
| 06 | The server should reject dates the app can’t use. | 40 | 5 | — |
| 07 | The review also checks software versions and hosting settings. | 39 | 5 | — |
| 08 | You can check the agent’s advice against a named guide. | 36 | 6 | — |
| 09 | A review prompt should ask for evidence and leave fixes for later. | 133 | 8 | The copyable prompt keeps the six checks, limits, evidence request, and separate approval in one block. |
| 10 | A useful finding shows where the problem is and who it affects. | 40 | 6 | — |
| 11 | Approve a fix only when the evidence shows what needs to change. | 28 | 5 | — |
| 12 | Tell the agent what it may change and what must stay the same. | 38 | 5 | — |
| 13 | A fix should solve the problem without breaking the dashboard. | 38 | 8 | — |
| 14 | Your pair can finish the review even if you approve no fix. | 58 | 40 | Within the 60-word exercise budget. |
| 15 | A review tells the owner what still needs checking. | 32 | 5 | — |

Counts omit title, notes, off-slide browser controls, and punctuation-only tokens. They include header, footer, body, diagram labels, numerals, ordered-list markers, source credits, and text in the three documentation images. Hyphenated terms and version numbers are one word.

## Rebuild checks

The opening and close use dark typography-led treatments. Slide 4 replaces three homemade icons with a cropped GitHub Docs warning. Slide 5 pairs its permissions matrix with the OWASP “Deny by Default” excerpt. Slides 6–7 retain the OWASP input-validation screenshot and Tony Webster’s server-rack photo. Slides 1 and 13 use an original Financial App mockup, and slide 12 uses an original before-and-after comparison. See [visual sources and licenses](s1-sources.md). The 13 interior slides use comparisons, tables, diagrams and teaching artifacts instead of repeating a text-and-diagram split. See [the rebuild verification](s1-rebuild-verification.md) for the layout inventory before this copy revision.

The slide 10 price-endpoint finding and the checks on slides 12–13 are explicitly illustrative, not findings that were verified in a participant’s app. The sign-in and date-range scenarios are illustrative as well. No participant app, review prompt, or fix was run as part of deck QA.
