# Day 4 · Session 1 — plain-English review

The prior slides named review topics but often left readers to work out what a finding meant for someone using their Financial App. The rewrite ties the checks to familiar actions: viewing prices, changing settings, choosing dates, and seeing a message when a price fails to load. The 15-slide order and 120-minute schedule are unchanged.

| # | Before | Now | What to carry to the app |
|---:|---|---|---|
| 01 | A working app still needs a security review. | A working dashboard can hide security problems. | Review, inspect, decide and verify before treating an agent’s suggestion as a fix. |
| 02 | Your agent can review the app, but it can miss problems. | An error message can show visitors details meant for staff. | Ask what the app sends a visitor when a price fails to load. |
| 03 | A useful review starts with clear scope and no automatic changes. | The first review must let the agent read files without changing them. | Use the facilitator’s tested read-only setup on approved files with sample data, or use slide 10. |
| 04 | Secrets should stay out of browser code, Git, and chat. | Private app keys belong in server settings. | If the app uses a private service key, ask the agent where and under what name it’s stored without asking it to show the key. |
| 05 | Login and data permissions need separate checks. | Signing in doesn’t give someone permission to change settings. | Ask where the server checks who signed in and where it decides whether they may change a setting. |
| 06 | The server must validate input before using it. | The server should reject dates the app can’t use. | Ask where the server rejects a range that ends before it starts and what the visitor sees. |
| 07 | Dependencies and deployment settings also need review. | The review also checks software versions and hosting settings. | Ask about known version problems and saved settings for detailed errors. Ask the owner about live settings the agent couldn’t see. |
| 08 | GitHub security resources give your agent concrete guidance. | You can check the agent’s advice against a named guide. | Use a Cheat Sheet section for how to check dates or an ASVS requirement for what to check about viewer permissions. |
| 09 | One clear prompt starts a structured app review. | A review prompt should ask for evidence and leave fixes for later. | In enforced read-only mode, ask for safe quoted evidence, a plain explanation of who it affects, and a list of what couldn’t be checked. |
| 10 | Useful findings explain the problem, location, and impact. | A useful finding shows where the problem is and who it affects. | Match the quote to the cited file. Ask what would establish that the details reach visitors rather than only staff. |
| 11 | Review the findings before approving changes. | Approve a fix only when the evidence shows what needs to change. | Approve one small, safe change if the evidence supports it; otherwise record why you’re waiting. |
| 12 | Small fixes are easier to inspect and undo. | Tell the agent what it may change and what must stay the same. | For the example, change the error message only and check that the status code and normal price reply stay the same. |
| 13 | Checking the fix also means checking normal app behavior. | A fix should solve the problem without breaking the dashboard. | Compare the dashboard before and after, check the revised message with an existing safe local test, and mark any check you didn’t run. |
| 14 | Your turn starts with asking the agent to review your app. | Your pair can finish the review even if you approve no fix. | Inspect one finding, make or decline a small fix, and record what your pair checked. |
| 15 | An agent review reduces uncertainty but does not certify security. | A review tells the owner what still needs checking. | Give the owner the evidence, decision, test results and next check without claiming the live app is safe. |

## Copy self-review

I read the slides and notes in order for what a reader would say or do next. The date example was the weakest verbal explanation: “Friday through Monday when Monday is earlier” can sound like a normal weekend. The notes now use June 20 as the start and June 10 as the end; the slide shows who rejects that request and what the visitor should do. The approval example still distinguishes the technical result number from the message people see, and the notes give the presenter exact words for asking the agent to edit only one of them.

The GitHub warning and both OWASP screenshots still show their source wording, with a plain-language explanation next to or beneath them. The server photo remains labeled as an example. All four embedded images, their alternative text and credits, and the original links are unchanged. No participant data or confirmed app finding appears in the examples. The [deck report](s1-report.md) lists current word counts, including the reference-table and copyable-prompt exceptions.

## Applied fixes from the independent story review

- Slides 1–2 introduce the four-step map and the price-error example. Slides 10–13 use the same example to move from evidence to a decision, a bounded fix, and checks of both the failure message and the normal price display.
- Slides 4–7 name the four groups covered by the prompt on slide 9. Slide 8 keeps both OWASP links and gives each a job: check date-validation advice against the Cheat Sheet Series or find the ASVS requirement that applies to viewer permissions. The embedded date excerpt is available offline.
- Slide 3 assigns setup to the facilitator and gives a way to test file boundaries before class. Pairs use slide 10 if the tool can’t be restricted or if they don’t have a usable finding after the first ten practice minutes. The example requires no agent, files, or edits.
- Slides 9–10 and 14 ask for safe quoted lines and a plain explanation. Finding a matching quote doesn’t verify the conclusion; participants record missing evidence rather than guess. Setup and the copyable prompt keep the operational limits; the close carries the reminder about what a local review cannot establish.
- The original 15-slide order and 120-minute schedule remain. Practice is still 40 minutes, with a review cutoff and time for questions and catch-up in the walkthrough and share-out. The [independent Opus review](s1-opus-story-review.md) is unchanged.

## Verification of the story repair

- Opened the local deck in Orca and rendered all 15 slides at 1600 × 900 in headless Chromium. Inspected the contact sheet and full-size slides 2 and 14. Checked stage centering, title and body separation, text bounds, and footer placement on all slides at 1600 × 900, 1280 × 720, 1440 × 1000, 390 × 844 and 320 × 568. The fixed stage letterboxes on portrait phones; dense text remains small there.
- Loaded with Chromium offline: the embedded Noto Sans and four images loaded without outside runtime requests. Checked arrow keys, Home, End, control clicks, Tab between the OWASP links, direct slide links, **N**, **Escape**, inert inactive slides, and reduced motion.
- Printed 15 landscape pages with current titles and numbered footers, images on pages 4–7, and no printed speaker notes. Compared embedded assets, alt text, credits, links, layouts, CSS and JavaScript against the pre-repair deck. Checked that note timings and practice subdivisions still add up.
- No classroom dry run, participant read-through, real app review, actual fix, security scan, or physical-phone test was performed.

Previews in `/home/chandraliuswanto/.pi/agent/generated-images/`: `day4-s1-story-contact.png`, `day4-s1-story-slide-02.png`, `day4-s1-story-slide-14.png`.
