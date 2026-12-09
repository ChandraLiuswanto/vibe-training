# Day 4 Course Continuity Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make App Security and VPS Deployment continue the same Financial App course and carry one review record into a demonstrated release decision.

**Architecture:** Keep both existing offline HTML decks. Update course navigation and source copy, add two printable HTML teaching artifacts, and use static and Chromium checks against the actual shipped files.

**Tech Stack:** HTML/CSS/JS, Python standard library for static checks, local Chromium for browser checks.

**Spec:** `docs/superpowers/specs/2026-12-09-day4-continuity-design.md`

## Global Constraints

- Work in `vibe-training` on `day4-continuity` only. No application or infrastructure changes, real credentials/data, or live deployment. Do not touch untracked unrelated work.
- Keep S1 at 15 slides, 120 minutes including 40 minutes of practice; S2 at 18 slides, 120 minutes, facilitator-only, with question/demo-switch buffer. Preserve numbered anchors, notes, keyboard controls and offline deck assets.
- Present the headline sequence below for approval before HTML changes. Apply the project’s word budgets; document deliberate exceptions.

## Review Focus

- Offline class or missing participant app: the synthetic S1 case runs without an agent and yields the same review record as the local review path (Task 2).
- Agent instruction mistaken for permission: read-only limits are tested first; an actual edit needs separate approval (Task 2).
- S1 complete but deployment evidence missing: S2 holds that release and distinctly identifies a different, staged candidate (Task 3).
- Demo path confused with Finance Lab: artifacts are marked illustrative; the local app is not used as a public release (Task 3).
- Moving between decks with relative links: follow every newly added course/handoff link from the files directly; none depends on a web server (Tasks 1–3).

## Headline sequence for approval

The table shows the intended headlines in order, including retained headlines. Content can change under a retained headline.

| # | S1 App Security | S2 VPS Deployment |
|---|---|---|
| 1 | A working Financial App can still hide security problems | The Financial App can stay online when your laptop is off |
| 2 | An error message can show visitors details meant for staff | The app sign-in does not give you control of the server |
| 3 | A read-only review checks four areas without changing the app | SSH lets you type on your laptop and run instructions on the server |
| 4 | Private app keys belong in server settings | SSH needs the right server, account, and proof of access |
| 5 | Signing in doesn’t give someone permission to change settings | Only your public key goes to the server |
| 6 | The server should reject dates the app can’t use | A passphrase helps protect the private key if it’s stolen |
| 7 | Local files show declared settings, not what’s running live | A trusted fingerprint helps you confirm which server answered |
| 8 | A guide supports the rule; app evidence supports the finding | The app folder defines scope; account permissions enforce it |
| 9 | A review prompt should ask for evidence and leave fixes for later | Replacing the app’s code must not replace anyone’s saved records |
| 10 | The evidence supports a local finding, not a claim about the live app | Hold the release until required checks have evidence |
| 11 | Approve a fix only when the evidence shows what needs to change | The project tells you what the server needs to run the app |
| 12 | Tell the agent what it may change and what must stay the same | A service manager can keep the app running after you sign out |
| 13 | A fix should solve the problem without breaking the dashboard | A reverse proxy lets people open the app without exposing it directly |
| 14 | Your pair can finish the review even if you approve no fix | A firewall controls what can be reached, not who can sign in |
| 15 | The review record tells the owner what still needs checking | The release check proves more than a working homepage |
| 16 | — | Logs help you tell where a failed save stopped |
| 17 | — | A safe update needs both the old code and a backup you can restore |
| 18 | — | A handoff records what went live, what passed, and how to recover |

## Task 1: Publish one course route

**Files:** `README.md`, `decks/day3-s3.html`, `decks/session-1-external-data-visual.html`, `decks/session-2-web-scraping-visual.html`, `decks/session-3-admin-visual.html`; align affected text in `docs/outlines/day3-s3-v2.md`, `docs/outlines/day3-outline.md`, `docs/copy/day3-s3-v2.md`, `docs/copy/day4-s2-web-scraping.md`, and any other active source actually containing a changed closing cue. Leave historical reports/plans untouched.

**Interface:** Day 3 → external data → web news → sign-in/roles/activity history → S1 App Security → S2 VPS Deployment. Existing lead-in titles and content stay intact; local README links point to the live paths named in the spec.

- [ ] Define and run the route check: README lists the actual lead-in and Day 4 filenames in teaching order; stale VPS filename is absent as a live link; admin no longer points directly to deployment; Day 3 closing notes and slide agree. Confirm current copy fails.
- [ ] Update the README and closing cues; keep scraping → admin and external data → scraping wherever they already match. Keep old VPS only as reference. If a deck duplicates notes/slide text in runtime data, update every active copy and verify browser output.
- [ ] Re-run the route check, open changed closes in Chromium, verify all local targets, and commit only the route files.

## Task 2: Give both S1 practice paths the same evidence decision

**Files:** `decks/day4-s1.html`, new `handouts/day4-s1-worked-case.html`, `docs/day4/s1-report.md`.

**Interface:** A synthetic price-error case produces **scope/claim → evidence → decision → tests → open items**. Preserve the `#10` worked case and `#14` practice anchors; link the handout from the exercise or evidence slide, and keep key evidence visible even without it.

- [ ] Define and run S1 acceptance checks: 15 slides, 120 note minutes, 40 on slide 14; practice copy and fallback named; slide 10 includes inspectable synthetic evidence plus an unsupported live claim; the handout has the same fields and a working local link. Confirm the current files fail the new checks.
- [ ] Update slides and notes per the spec. Use a short fictional source excerpt and a redacted fictional local response showing the same detail; don't simulate a live check or provide reproduction steps. Show local evidence vs guidance vs unknown deployment state. S1 timings: slides 1–15 = `5,5,6,5,6,5,4,4,7,10,5,5,8,40,5`; align visible note time ranges. Rebalance the slide 10 decision demo, not pair time.
- [ ] Verify both practice routes against the fields, read the prompt guardrails in context, open and print-preview the handout and render all 15 slides, check notes interaction and update the report with title/count/exception and verification changes. Commit S1 files only.

## Task 3: Turn the S1 record into an S2 release decision

**Files:** `decks/day4-s2.html`, new `handouts/day4-s2-run-sheet.html`, `docs/day4/s2-report.md`, and updated active S2 slide/count register or a clearly dated replacement linked by the report. Keep historical reviews historical.

**Interface:** Consume Task 2’s record. The staged records use the same synthetic watchlist item throughout; call the held candidate `Demo A` and the separately approved candidate `Demo B`. The filled handoff names version, operator, address, evidence, unresolved items, and recovery decision; no secrets.

- [ ] Define and run S2 acceptance checks: 18 slides, 120 minutes, note substeps agree with totals; no lunch-expense remnants; slide 10 uses the review record and holds Demo A, slide 15 shows Demo B before/after plus ordinary-user success and admin refusal, slide 18 points to a filled handoff. Confirm the current files fail the new checks.
- [ ] Revise the slides and notes, keeping the start in the owner’s seat and authorization limited to the facilitator. Replace the historical fingerprint crop with a readable staged comparison; put folder vs permissions and firewall vs account checks on screen. Use S2 timings `6,4,4,4,4,3,5,5,7,17,5,7,6,6,12,7,12,6`; preserve at least 12 minutes of questions/demo buffer, with approval and recovery decisions in the relevant notes. Label all staged views and results. Remove or update source credits if imagery changes.
- [ ] Open and print-preview the run sheet and dry-walk the staged flow offline using only its assets and the deck. Verify the same item and role outcomes recur in the plan, workflow, log example, recovery and handoff; never call them live results. Render all 18 slides, verify notes controls, and update report and source register as needed. Commit S2 files only.

## Final verification

- [ ] Load modified Day 3 and lead-in handoffs and both Day 4 decks from local files. Exercise hash jumps, first/last navigation and open/close notes; inspect all Day 4 renders at 1600×900 and smaller dense slides, checking clipping, artifacts and captions. Verify both print previews and exact numbered anchors. Record actual checks and limits; no deploy or classroom test implied.
- [ ] Run `git diff --check main...HEAD`, confirm branch with `git branch --show-current`, compare `main` to its starting `7f181ec` and check only intended files were committed. Request the execution route’s final review before reporting.
