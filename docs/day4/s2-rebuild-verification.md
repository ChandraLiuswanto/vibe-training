# Day 4 Session 2 — Layout rebuild verification

[Open the self-contained deck](../../decks/day4-s2.html). The story repair keeps the 18-slide sequence and 120 minutes of facilitator notes, including 12 minutes for questions and demo buffer. The two visual source notes are untimed. There are no learner exercises or pentesting activities.

## Slide-by-slide

Counts include labels, step numbers, header, footer, credits, and nine words in the PuTTY crop. Titles, notes and controls outside the stage are excluded. Standalone punctuation is not a word.

| # | Current title | Layout family / teaching job | Words | Min | Exception |
|---|---|---|---:|---:|---|
| 01 | The Financial App can stay online when your laptop is off. | Dark bookend with photo · introduce the route and running example | 36 | 5 | — |
| 02 | The app sign-in does not give you control of the server. | Comparison · separate the two accounts | 30 | 5 | — |
| 03 | SSH lets you type on your laptop and run instructions on the server. | Architecture · trace the encrypted terminal connection | 23 | 6 | — |
| 04 | SSH needs the right server, account, and proof of access. | Terminal specimen · read an SSH profile | 30 | 5 | — |
| 05 | You give the server your public key and keep your private key. | Key map · distinguish what stays from what moves | 31 | 5 | — |
| 06 | A password for your private key helps protect it if the file is stolen. | Focus · connect the passphrase to the local key | 24 | 4 | — |
| 07 | A matching fingerprint helps you confirm you reached the right server. | Paired evidence · compare an independent source and a historical client-prompt crop | 38 | 7 | — |
| 08 | A dedicated app folder makes it clear what the agent may change. | Containment · show the app boundary on a shared host | 21 | 5 | — |
| 09 | Replacing the app’s code must not replace anyone’s saved records. | Matrix · sort by what changes and what survives | 40 | 7 | — |
| 10 | The agent’s plan tells you what you’re being asked to approve. | Prompt specimen · model a plan-only request | 50 | 13 | Full prompt keeps scope, testing and recovery in view. |
| 11 | The project tells you what the server needs to run the app. | Checklist · compare requirements to installed tools | 32 | 5 | — |
| 12 | A service manager can keep the app running after you sign out. | Status panel and timeline · show the app continuing after logout | 32 | 7 | — |
| 13 | A reverse proxy lets people open the app without exposing it directly. | Architecture · trace one browser-to-app request | 35 | 6 | — |
| 14 | A firewall limits what the internet can reach on your server. | Matrix · compare access policy by service | 29 | 6 | — |
| 15 | A working homepage does not prove people can sign in or save records. | Sequence · show the facilitator’s workflow check | 29 | 9 | — |
| 16 | Logs help you tell where a failed save stopped. | Evidence · match two logs for one illustrative request | 36 | 7 | — |
| 17 | A safe update needs both the old code and a backup you can restore. | Sequence · order backup, release and verification | 39 | 12 | — |
| 18 | A handoff tells the next operator what to check and how to recover. | Typographic bookend · collect the owner’s decisions | 35 | 6 | — |
| | **Total** | | | **120** | |

## Checks

- **Composition:** Inspected all 18 slides on the print contact sheet and full-size slides 01 and 13. The deck keeps 14 layout tags, two dark bookends, and no consecutive repeats. Slide 13 replaces the side-by-side image and text with a single architecture diagram. Slide IDs, layout tags, titles, numbered footers and the browser script match the previous deck.
- **Stage:** In Orca Chromium, all 18 slides fit the centered 16:9 stage without title or body overflow at 1600×900, 1280×720, 1365×768 and 390×844. Warm white, ink, red, Noto Sans and the shared footer and credit positions are unchanged.
- **Interaction:** Checked hash navigation, Arrow Right, Home/End, inactive slides remaining inert, N opening the right notes and Escape closing them. Bounds checks used reduced-motion emulation.
- **Offline and print:** The local file loaded the embedded font and both images with offline emulation on and no external requests. Chrome printed 18 landscape pages (1200 × 675.12 pt), each with its numbered footer and without notes or controls.

## Previews and limits

The updated previews are `day4-s2-story-contact.png` and `day4-s2-story-slide-{01,13}.png` in /home/chandraliuswanto/.pi/agent/generated-images/. See the [clarity review](s2-clarity-review.md) for the title map and [visual sources](s2-sources.md) for the licenses.

The SSH profile, file path, fingerprints, app status, logs and saved record are examples. No live infrastructure, physical projector, screen reader or non-Chromium browser was tested. Phone checks covered fit, not comfortable reading.
