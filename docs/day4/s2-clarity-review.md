# Day 4 Session 2 — Plain-English review

The reader builds with an AI agent but may never have signed in to a server. Each slide ties a term or decision to something the reader can see in the Financial App demo. The order and facilitator-only format are unchanged.

| # | Previous title | Rewritten title | What the reader can do with it |
|---|---|---|---|
| 01 | Deployment moves your app to a computer that stays online. | The Financial App can stay online when your laptop is off. | Check that the hosted copy opens after stopping the laptop copy; it still needs a running server and app. |
| 02 | Server login and app login open different doors. | The app sign-in does not give you control of the server. | Confirm the server and app accounts separately because they allow different actions. |
| 03 | SSH gives you an encrypted terminal connection to the VPS. | SSH lets you type on your laptop and run instructions on the server. | Check which machine the agent is connected to before approving instructions. |
| 04 | An SSH connection needs an address, username, and authentication method. | SSH needs the right server, account, and proof of access. | Confirm the approved host, user and method of proving access. |
| 05 | Your public key goes on the server; your private key stays on your computer. | You give the server your public key and keep your private key. | Approve transfer of the public key only; keep the private key on your device. |
| 06 | A passphrase helps protect your private key if the file is stolen. | A password for your private key helps protect it if the file is stolen. | Enter the passphrase locally; it is not a server or app password. |
| 07 | The server’s host key helps you check which machine you are connecting to. | A matching fingerprint helps you confirm you reached the right server. | Compare the full fingerprint against an independently trusted owner record and stop on a mismatch. |
| 08 | Your app needs its own workspace on the server. | A dedicated app folder makes it clear what the agent may change. | Require exact app-owned paths and leave other apps and shared settings alone. |
| 09 | App code, secrets, and persistent data need separate handling. | Replacing the app’s code must not replace anyone’s saved records. | Keep passwords, keys and records out of the folder replaced during updates. |
| 10 | Ask the agent for a deployment plan before allowing changes. | The agent’s plan tells you what you’re being asked to approve. | Ask for scope, checks and recovery; use read-only tools until specific changes are approved. |
| 11 | The server needs the tools your app depends on. | The project tells you what the server needs to run the app. | Compare the setup file with what is installed and get owner approval for what is missing. |
| 12 | A managed service keeps your app running after logout. | A service manager can keep the app running after you sign out. | Sign out and reload the site to check the app does not depend on your session. |
| 13 | A reverse proxy and HTTPS provide a secure public address. | A reverse proxy lets people open the app without exposing it directly. | Verify the public address and where it sends requests; HTTPS protects the browser connection but does not authorize access to records. |
| 14 | Firewall rules limit which services the internet can reach. | A firewall limits what the internet can reach on your server. | Ask the owner to confirm public web access, restricted SSH and no direct internet access to the app or database. |
| 15 | Check login and saved data, not just the homepage. | A working homepage does not prove people can sign in or save records. | Sign in, save a made-up record, and reopen it to check persistence. |
| 16 | Logs help you find which part failed. | Logs help you tell where a failed save stopped. | Use the time and request tag to see where the save failed; share only a redacted excerpt. |
| 17 | Updates must preserve data and leave a way back. | A safe update needs both the old code and a backup you can restore. | Check that you have the old code and a backup you can restore; the old code might not read records in a new format. |
| 18 | Deployment notes make the next update repeatable. | A handoff tells the next operator what to check and how to recover. | Write down what went live, what passed, who owns it and how to recover; include no secrets. |

## Comprehension self-review

- Could someone tell which computer runs an instruction, which key can move, and which key identifies the server? Slides 03–07 separate those jobs. In the read-aloud pass, “Compare the server’s ID codes” was too vague: readers could match just the first few characters. Slide 07 now says to compare both full fingerprints and stop if they differ. The left column points to the owner; the notes require a record from an independently trusted channel.
- Would a reader know what to authorize? Slide 10 asks what changes, what stays untouched, what to test and how to recover. The notes distinguish a planning request from tools that actually restrict changes. Slides 08 and 11 make clear that shared settings and installations are owner decisions.
- Would someone mistake a working homepage or HTTPS for a passed deployment? Slide 13 limits HTTPS to the browser connection to the public entry point. Slide 15 tests sign-in and a saved record. Slide 17 separates putting back the old code from restoring records and warns that a restore can overwrite records saved after the backup.
- The forwarding image shows the path, not the demo’s setup. The historical SSH screenshot shows where a fingerprint appears, not a value to accept.

## Applied fixes from the Opus story review

- **Start in the owner’s seat (01–02).** Learners watch and decide what to ask, approve and check. The owner sets scope, the operator carries out approved work, and the agent proposes and assists within that scope. The opener shows the five-stage route and explains why the server and account come before deployment. The notes call out the route again at each transition.
- **Follow one fictional lunch expense (01, 09, 15–17).** Separate the expense from the code, save and reopen it, and show a staged alternate branch where the save failed. Return to the successful branch for the update and restore check.
- **Use the plan as the agenda (10–17).** The facilitator follows the plan’s install/change, privacy, test and recovery questions. The single browser → proxy → app path (13) shows where HTTPS applies without introducing a server cluster. The rack photo and cropped fingerprint prompt remain.
- **Gather the decisions at handoff (18).** Record approved server and operator access, app folders and tools, public address and firewall, and backup and recovery. Add version and test results without secrets.
- **Make room for questions.** Slides 05–07 keep the key, passphrase and fingerprint distinctions with six fewer minutes. Slides 10 and 17 each reserve four minutes for questions and demo switching; 18 reserves four more within its existing time. The total stays at 120 minutes. Learners do not use any tools or access a server.

The [original Opus review](s2-opus-story-review.md) is unchanged. No audience dry run has tested its comprehension predictions.

## Verification and limits

Checked slide order, timing of every note block (120 minutes total), all slide bounds at four sizes, offline assets, keyboard navigation and notes, and the 18-page landscape print. See the [render and word-count report](s2-rebuild-verification.md). This was a self-review, not a comprehension test with business users. No deployment or recovery ran against a live VPS, so these checks do not certify the app’s security or behavior.
