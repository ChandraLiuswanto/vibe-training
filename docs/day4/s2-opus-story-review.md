# Day 4 · S2 — independent story and comprehension review

Scope: `decks/day4-s2.html` only, all 18 slides and every speaker note, read directly. I made no edits. Lenses: presentation-creator (spine, one message per slide, prerequisites, glance test), clarity review mode, and project `AGENTS.md`. Audience: nontechnical Financial App builders who watch a facilitator demo. There are no learner exercises.

**Labels.** **[Fact]** is quoted deck text or arithmetic. **[Judgment]** is my reading as a reviewer. **[Untested]** is a comprehension prediction that no participant has checked. No live demo, SSH session or deployment was run (s2-report.md confirms this), and I did not render the deck.

## Verdict

S2 hangs together better than S1. Its order follows the real job: connect → place → plan → install → keep running → expose → test → diagnose → update → hand off. Each slide's title states a single claim, and each new term is defined in the notes when it first appears. **[Judgment]** The deck still has three problems that keep a business owner from seeing the point of each slide:

1. Learners never get told what their own role is. The slides say "you", "operator", "owner", "agent" and "facilitator", and the learner is never told which of these they are.
2. The first 43 minutes (slides 2–7) teach how to sign in to a server securely before anything about the app happens. The connection step is large and abstract, but there's no route map, so learners can't see how far through the job they are.
3. The demo is a series of "prepared views" and "staged" captures with no running example. A concrete thread (one made-up expense record from save to failure to update) appears only from slide 9 onward.

Small framing additions fix most of this. A rewrite is not needed.

## Prioritized findings

1. **The learner's role is unclear.** **[Fact]** Slide 1 notes: "nobody gets server access." Slides 2, 4, 7, 8, 11, 13, 14 and 17 send decisions to "the owner". Slide 6: "The authorized operator enters it." Slide 3: "Before approving any agent action". **[Untested]** A participant who built their own Financial App is probably both the owner and the person approving the agent's work, so "ask the owner" may sound like someone else's job. **Fix:** add one sentence to slide 1 (on the slide or in the notes): "You are the owner who approves the agent's plan. The operator runs the server. Today you watch and learn what to ask and check." Then the "ask the owner" lines read as "decisions you make".

2. **No route map, and the connection section is heavy.** **[Fact]** Slides 3–7 (SSH, address, key pair, passphrase, fingerprint) take 33 of 120 minutes. Add slide 2 and the session reaches 43 minutes before the app folder appears. **[Judgment]** For people who will approve rather than operate, the key pair (slide 5), passphrase (slide 6) and host fingerprint (slide 7) are three different mechanisms in a row, and the notes themselves have to explain which direction each one proves. **Fix (smallest):** show the five-step trace from slide 18's notes ("verify the server, get specific approval, check that the app runs after sign-out, test what users do, and leave a way to recover") as a strip on slide 1, and mark the current stage on later slides. Optionally merge slides 5 and 6 into one slide ("Keep the private key on your laptop, locked with a passphrase"), which saves about 6 minutes without dropping a safety point.

3. **The demo has no single running example.** **[Fact]** Slide 9 notes: "after someone enters an expense". Slide 15: "Save a made-up record". Slide 16: "Save failed". Slide 17: "test sign-in and a made-up record". Most other notes say "Show a prepared view" or "staged". **[Judgment]** The expense record is a good thread, but it isn't named until slide 9 and comes back as a generic "record". **Fix:** name one example on slide 1 (for example, "one made-up expense, e.g. a sample lunch receipt": the specifics must be synthetic and decided by the facilitator) and use the same wording on slides 9, 15, 16 and 17. That links the testing, logs and update slides as one story.

4. **Slide 10's plan prompt is the agent's main moment, but the slides after it don't point back to it.** **[Fact]** The prompt asks what the agent would "install or change, … leave alone, how you'd test sign-in and saved records, and how you'd recover". Slides 11–17 answer those parts in order. **[Judgment]** Learners won't notice that the later slides unpack the plan. **Fix:** in slide 10's notes, say "The next seven slides walk through each part of this answer." Optionally label slides 11–17 with the plan part each one covers (install, keep running, open to the web, test, recover).

5. **Imagery adds explanation load in two places.** **[Fact]** Slide 1's rack photo needs a disclaimer ("not our demo server"). Slide 7's PuTTY crop is "historical… older fingerprint format… never as evidence". Slide 13's diagram needs "CLIENT means browser and CLUSTER means a group of servers… we do not need a group of servers." **[Judgment]** Each image needs a caveat before it can help, and slide 13's caveat is the costliest. **Fix:** keep slide 7 because it really does show where the fingerprint appears. Replace slide 13's diagram with a one-path browser → front door → app sketch that uses the slide's own words, and consider removing the rack photo or keeping it as decoration only. Both are layout changes and don't touch the story.

6. **Jargon load is high, although each term is defined.** **[Fact]** In order, the deck introduces VPS, SSH, terminal, encryption, port, public/private key, `.pub`, passphrase, fingerprint, key type, service manager, systemd, reverse proxy, HTTPS, certificate, firewall, logs, request ID, SQLite and database storage changes. **[Untested]** That is about 20 terms in two hours with no hands-on use. **Fix:** cut the terms the audience doesn't need to recognise to make a decision: "port" (slide 4), "systemd" (slide 12), "key type" (slide 7) and "SQLite" (slide 17) can be said by the operator in a capture rather than taught. Keep the rest.

7. **No slide gathers the owner's decisions.** **[Fact]** These decisions are spread across the notes: which account (2), approved connection details (4), trusted fingerprint (7), app folders (8), backup location (9), missing tools (11), public address (13), firewall rules (14), backup restore and recovery option (17). **[Judgment]** This is the most practical thing a business owner can take away, and it is never shown as a list. **Fix:** make slide 18's visible text, or a handout, a short "owner approves" checklist taken from those notes. That would add no new claims.

8. **The timing adds up, but there is no audience interaction or buffer.** **[Fact]** The slide durations sum to exactly 120 minutes (5+5+6+5+7+6+9+5+7+10+5+7+6+6+9+7+9+6). Questions are only on slide 18 ("Take questions without adding another lab"), with no time set aside, and there is no break. **[Judgment]** Two hours of facilitator talk for a nontechnical audience risks losing attention, and live or staged demo switching usually overruns. **Fix:** take 6 minutes from merging slides 5 and 6 and about 3 minutes from slide 7, and use them for two short "what would you approve?" check-ins, after slide 10 and after slide 17. These are prompts for discussion, not exercises.

9. **The safety caveats are justified but live mostly in the notes.** **[Judgment]** Unlike S1, the slide text stays focused, and the caveats sit in the notes where the facilitator can choose what to say. Slide 13's line "HTTPS protects the connection to that door" plus its note that HTTPS "does not decide who may sign in" is a good example. No change is needed, except that slide 5's last on-slide sentence ("Prove you have the private one without sending it") is hard to parse at a glance. Suggested wording: "The server checks your key without the private file ever leaving your laptop."

## Slide-by-slide takeaways

| # | Title (short) | One-line takeaway for a business owner | Clear? | Recommendation |
|---:|---|---|---|---|
| 1 | Online when laptop is off | Deploying means the app runs on a rented server, so people can use it while your laptop is off. | Yes | Keep; add role line, route map, named example |
| 2 | App sign-in ≠ server control | Using the app and running the server need different accounts and permissions. | Yes | Keep |
| 3 | SSH runs your typing on the server | SSH sends your instructions to the server over a scrambled line, so check which computer the agent is on. | Mostly | Keep |
| 4 | Right server, account, proof | Signing in needs the right address, the right account and proof that you're allowed. | Yes | Keep; drop "port" |
| 5 | Public key to server | Only the public key goes to the server, and the private key never leaves your laptop. | Mostly; last line hard to read | Keep or merge with 6 |
| 6 | Passphrase | Lock the private key with a password that only you type, never the agent. | Yes | Merge with 5 |
| 7 | Fingerprint | Before connecting, check that the server's code matches the owner's record, and stop if it doesn't. | Mostly; image needs caveat | Keep; trim 3 min |
| 8 | Dedicated app folder | The agent should work only in the app's own folder, and the owner limits access to it. | Yes | Keep |
| 9 | Code vs secrets vs records | Updating the app must not wipe saved records or expose passwords, and backups are a separate question. | Yes | Keep; name the example expense |
| 10 | Agent's plan | Ask the agent for a read-only plan first, then approve only the specific steps. | Yes | Keep; add "next slides walk this plan" |
| 11 | Project lists what's needed | The project's setup file says what the server must have, and the owner approves anything missing. | Mostly | Keep |
| 12 | Service manager | A service manager keeps the app running after you sign out. | Yes | Keep; drop "systemd" from what's taught |
| 13 | Reverse proxy | People reach the app through a public front door, and HTTPS protects that trip. | Partly; diagram costs explanation | Keep; simplify the visual |
| 14 | Firewall | Only the website and approved operators should be reachable from the internet. | Yes | Keep |
| 15 | Homepage isn't proof | Test that you can sign in, save, and see the same record again. | Yes, the strongest slide | Keep |
| 16 | Logs | Match the time and tag in the logs to see where a failed save stopped. | Mostly | Keep; use the same named record |
| 17 | Safe update | Before updating, have old code and a backup you can actually restore. | Yes | Keep |
| 18 | Handoff | Leave the next person what's live, what passed, and how to recover, with no secrets. | Yes | Keep; add owner-decision checklist |

## Smallest story improvements (ranked by expected gain)

1. Slide 1: add the role sentence, the five-step route strip and the named synthetic example (findings 1–3).
2. Slide 10 notes: add the bridge "the next slides walk through this plan" (finding 4).
3. Slide 18: show the owner-decision checklist, drawn from the existing notes (finding 7).
4. Merge slides 5 and 6, and use the time saved for two discussion check-ins (findings 2 and 8).
5. Simplify the slide 13 visual and drop the non-decision terms (findings 5 and 6).

The order of the remaining slides can stay as it is.

## S1 handoff (brief)

S1 ends with "a review tells the owner what still needs checking", and S2 uses "owner" throughout, so the two decks share a vocabulary. S2 doesn't refer back to S1's review → decide → verify loop, although slides 10, 15 and 17 are the same loop applied to deployment. One sentence in slide 10's notes could make that link. This is optional, and S2 works without it.

## Limitations

- I read the extracted slide text, notes and image alt text without opening the deck in a browser, so this review doesn't judge layout, legibility or visual quality.
- The comprehension predictions (findings 1, 6 and 8) are untested and need a dry run with one or two nontechnical participants.
- I didn't check the technical accuracy of the SSH, proxy and backup guidance beyond its internal consistency, and I didn't recount the word budgets.
