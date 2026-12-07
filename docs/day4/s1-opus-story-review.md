# Day 4 · S1 — independent story and comprehension review

Scope: `decks/day4-s1.html` only, all 15 slides with their speaker notes. I made no edits to the deck. Lenses: presentation-creator (spine, one message per slide, prerequisites), clarity review mode, and project `AGENTS.md`.

**Evidence labels.** **[Fact]** means text quoted from the deck or reports. **[Judgment]** is my reading as a reviewer. **[Untested]** is a prediction about comprehension that has not been checked with real participants. No participant has seen this deck, and no agent run, prompt, or fix was executed (s1-report.md says so too). `financial-app/` contains only docs, so I could not check any example against real code.

## Verdict

The individual sentences are now plain. The deck still reads as **two lessons glued together**, so the owner's complaint ("can't understand the point of each slide") is still likely. **[Judgment]** Slides 9–15 teach the session goal well, as one coherent workflow: prompt → finding → decide → bounded fix → check → record. Slides 2 and 4–8 come first, though, and take 30 minutes. They tour five security topics (live settings, keys, permissions, dates, dependencies/hosting, OWASP) before the learner knows what job those topics serve. None of those topics becomes the worked example. The example used in 10–13 (error details shown to visitors) is never set up earlier. Safety caveats appear on almost every slide and compete with the four-step lesson.

The fix is a small resequence and reframe, not another rewrite.

## Top findings (ranked)

1. **The point of slides 4–7 only appears on slide 9.** **[Fact]** Slide 9's prompt lists "sign-in, who can see or change data, where private keys are kept, how the server checks inputs, which software versions…, saved hosting settings". Slides 4–7 explain exactly those checks, but none of them says so. **[Untested]** A business user sees four unrelated security lectures. **Fix:** add one framing line or a small tag on 4–7, such as "What the review prompt checks: 1 of 4". In slide 3's note, say "The prompt you'll copy asks the agent to check four things; here is what each means." Alternatively, show the prompt (slide 9) first and use 4–7 to unpack it.

2. **No early map of the four-step job.** **[Fact]** Review → Inspect → Decide → Verify first appears on slide 14, at 01:15. Slide 1 says only "Ask for a review before you approve any fix." **[Judgment]** This is the main cause of the "what's the point of this slide" problem: learners have no frame to place each slide in. **Fix:** put slide 14's four-step strip into slide 1 or 2 as a preview and refer back to it on later slides ("We are at Inspect").

3. **The worked example is split up. The thread (error details) starts on slide 10 without any setup.** **[Fact]** Slide 1 hooks on "who else has access to app data". Slide 5 uses viewer permissions and slide 6 uses dates. Slides 10–13 then switch to "Code sends technical error details to the browser". Detailed errors are mentioned only in passing in the notes for slides 2 and 7. **Fix (smallest):** name the error-message example once on slide 1 or 2 (for example: "Today's example: what a visitor sees when a price fails to load"), so slide 10 pays off something already set up. Do not invent a new finding.

4. **Slide 3's prerequisite (read-only access) is the step a nontechnical user is least able to do, and the deck never shows how.** **[Fact]** Slide 3: "Set and test read-only access before you paste the prompt." Notes: "Use read-only tool permissions or a read-only practice copy and check before class…". **[Untested]** Participants won't know which setting to change in their agent tool, so practice may stall at minute 01:15. **Fix:** make the read-only copy facilitator prep (said explicitly), or add one concrete instruction for the agent tool used in class. If neither is possible, the slide 10 fallback becomes the main path, and the timing should say so.

5. **Safety caveats bury the lesson.** **[Fact]** Limits or "can't prove/unverified" language appears on slides 2, 3, 7, 9, 10, 11, 12, 13, 14 and 15. Slide 2 and slide 15 make the same point ("may not see live settings" / "can't prove the live app is safe"). **[Judgment]** Each caveat is accurate, but repeating them shifts the message from "here's how to run a review" to "be careful". **Fix:** state the limits once at the start (slide 3) and once at the end (slide 15). Move slide 2's message into slide 15 or into slide 9's "say what you couldn't check", and keep the rest in the notes.

6. **The "check the evidence" step assumes users can read code.** **[Fact]** Slide 10: "Ask for file and lines". Its notes say "Read enough surrounding code…". Slide 14 says "Read the code for one finding". **[Untested]** Many business users can open a file but cannot judge it. **Fix:** give them an action they can take: "Ask the agent to quote the lines and explain them in plain words, then check that the quote is really in that file." This keeps the scope and needs no new claims.

7. **Slide 8 (OWASP guide) is a detour for this audience.** **[Fact]** Its action is "Ask which section supports the advice." **[Judgment]** Nontechnical users can't judge whether an OWASP section fits, and the slide serves no step in the four-step job. Slides 5 and 6 already show OWASP excerpts. **Fix:** cut the slide and move one sentence ("ask the agent to cite a named guide section") into slide 9's notes. That frees 6 minutes for practice.

8. **Slide 7 asks for actions the audience cannot check.** **[Fact]** "lockfile", "current security notice that names affected versions", and a stock server-rack photo that "is not your host". **[Judgment]** The photo is decoration, and the dependency-version check is the least actionable check for this audience. **Fix:** keep the slide as two plain questions and accept "unverified" as the expected answer. Consider replacing the photo with nothing, or with the two-question list alone.

9. **Jargon remains in the worked example.** **[Fact]** Slide 12: "Status code (result number)" and "Keep unrelated work." Slide 13: "Use a safe local test." Slide 9: "probe the network". **[Untested]** "Keep unrelated work" and "safe local test" are the most likely to be misread. **Fix:** say "Don't undo other changes in the project" and "Only use a test that already exists. If none exists, mark it 'not run'."

10. **The timing works on paper, but practice is tight.** **[Fact]** 75 minutes of instruction, then 40 minutes of practice (8 review / 10 inspect / 10 decide / 9 verify / 3 share), then a 5-minute close. **[Judgment]** An 8-minute agent review of a real app, plus setting permissions, is optimistic, and the verify step will often end as "not run". Cutting slide 8 and trimming 2/7 would give practice about 10 more minutes. **[Untested]** This needs one dry run.

## Slide-by-slide takeaway audit

"Clear?" means whether a business reader could say the point, why it matters, and what to do next.

| # | Title (short) | One-line takeaway the reader should carry | Clear? | Recommendation |
|---:|---|---|---|---|
| 1 | Working dashboard can hide problems | A dashboard that works doesn't show you who can see the data, so ask for a review before fixing anything. | Partly: the hook is about access, but the example is about errors | Keep; add a four-step preview and name the example |
| 2 | Agent may not see live settings | The agent only knows what it read, so ask it what it couldn't see. | Point clear, timing early | Move into 9/15 or merge with 3 |
| 3 | Read without changing | First, set things up so the agent can read files but not change them. | Why yes, how no | Keep; say who sets it up and how |
| 4 | Private keys in server settings | Ask where keys are stored by name, never by value. | Yes, but not linked to the job | Keep; tag as "check 1 of the prompt" |
| 5 | Sign-in ≠ permission | Logging in is not the same as being allowed to change things, so ask where the server checks both. | Mostly | Keep; tag |
| 6 | Server rejects bad dates | The server, not just the browser, must refuse inputs it can't use. | Yes, the clearest example | Keep; tag |
| 7 | Other people's code and hosting | Ask which versions and live settings it couldn't check, and expect "unverified". | Weak | Trim; drop or justify the photo |
| 8 | Named security guide | Ask the agent which guide section backs its advice. | Weak for this audience | Cut; move one line to notes on 9 |
| 9 | Review prompt | Paste this prompt to get findings with evidence and no edits. | Yes | Keep |
| 10 | Useful finding | A good finding says where, what the code shows, and who's affected. | Yes, if "read code" becomes "have it quote and explain" | Keep; adjust the evidence check |
| 11 | Approve only with evidence | Approve one small fix only if the evidence holds up; waiting is fine. | Yes | Keep |
| 12 | Say what may change | Tell the agent the one thing to change and what must stay the same. | Mostly; jargon | Keep; plainer last line |
| 13 | Fix without breaking | Check that the fix works and that normal prices still show. | Mostly; "safe local test" is vague | Keep; clarify "not run" |
| 14 | Pair practice | Do the four steps on your app; deciding not to fix also counts. | Yes; the title undersells the activity | Keep; optional title "Run the four steps on your own app" |
| 15 | Owner record | Hand the owner what you read, decided and tested, plus what's still unchecked. | Yes | Keep; take over slide 2's caveat |

## Recommended minimal story sequence

No new claims are needed, and the result has 14 slides:

1. **1** Hook + four-step preview (Review → Inspect → Decide → Verify) + "today's example: what a visitor sees when a price fails to load".
2. **3** Set read-only access first (who sets it up and how; fallback = slide 10).
3. **9** The prompt (moved earlier, so learners see the tool before its parts). Its notes absorb slide 2 ("say what you couldn't see") and slide 8 ("cite a guide section").
4. **4, 5, 6, 7** "What the prompt checks", tagged 1–4 of 4, with 7 trimmed.
5. **10 → 11 → 12 → 13** Worked example (Inspect → Decide → Fix → Verify), now paying off the example named on slide 1.
6. **14** Practice.
7. **15** Owner record + the single "a local review can't prove the live app is safe" caveat.

If moving slide 9 is too disruptive, keep the current order and make only fixes 1–3, 5 and 7 from the findings. That covers most of the expected gain.

## Limitations

- I worked from the extracted slide text, notes and image alt text. I did not render the deck in a browser, so I did not judge layout or visual legibility.
- The comprehension claims are reviewer predictions. Running the deck past one or two nontechnical participants, or doing a dry run with the actual agent tool, is the only way to confirm findings 4, 6 and 10.
- I did not recount word budgets and relied on `s1-report.md` for them.
