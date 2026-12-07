# Day 04 · Session 02 — VPS Deployment

[Open the self-contained HTML deck](../../decks/day4-s2.html). The story repair keeps all 18 slides in order and all 120 minutes, with 12 minutes set aside for questions and demo buffer. The [clarity review](s2-clarity-review.md) maps the old titles to the new ones and records the practical takeaway for each slide. Slides 01 and 07 have separate, untimed source notes. Press `N` for notes and `Esc` to close them. Keep the notes on a private screen during delivery.

The [rebuild verification](s2-rebuild-verification.md#slide-by-slide) lists every slide’s title, layout family, rendered word count and duration. Seventeen slides use 21–40 visible non-title words, including the PuTTY crop’s text and the credits. Slide 10 uses 50 because it shows the full plan-only prompt, including what changes, what stays untouched, how to verify the result and how to recover. There are no learner exercises.

A cropped PuTTY screenshot (07) shows where an SSH tool displays the server’s fingerprint. Slide 13 traces one path from browser to reverse proxy to private app. The diagram marks HTTPS on the browser-to-proxy connection; the app still checks who can sign in. The server-rack photo remains on slide 01. See the [visual source register](s2-sources.md) for reuse terms and links.

The deck passed offline, keyboard, notes, reduced-motion and fixed-stage checks in Orca Chromium. The PDF export has 18 landscape pages and excludes notes and controls. The [verification report](s2-rebuild-verification.md#checks) links the checks to the saved previews.

## Before class

`vps.example.invalid`, `app.example.invalid`, `deploy`, and `/srv/financial-demo` are illustrative. Use synthetic records and authorized demo identities. Rehearse on an approved isolated VPS or use prepared captures for the SSH fingerprint check, service status, logs, update and recovery. Confirm the independent source of the host fingerprint and the owner’s approval before the demo. No live SSH connection, service change, firewall change or deployment was performed during verification.
