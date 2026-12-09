"""Check the shipped Day 4 course links and presentation structure."""
from pathlib import Path
import json
import re
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def require(condition, reason):
    if not condition:
        raise AssertionError(reason)


def link(source, target, document):
    require(f'href="{target}"' in document, f"{source} must link to {target}")
    url = urlsplit(target)
    path = ROOT / Path(source).parent / url.path
    require(path.is_file(), f"Missing link target: {path}")
    if url.fragment:
        require(f'id="{url.fragment}"' in path.read_text(encoding="utf-8"),
                f"Missing anchor {url.fragment} in {path}")


def route():
    files = ["session-1-external-data-visual", "session-2-web-scraping-visual",
             "session-3-admin-visual", "day4-s1", "day4-s2"]
    readme = read("README.md")
    require(f"decks/{files[2]}.html" in readme, "README still omits the admin lead-in")
    positions = [readme.index(f"(decks/{file}.html)") for file in files]
    require(positions == sorted(positions), "README route is out of order")
    require("(decks/session-3-vps-deployment-visual.html)" not in readme, "Dead README URL")
    admin = f"decks/{files[2]}.html"
    link(admin, "day4-s1.html", read(admin))
    link("decks/day3-s3.html", f"{files[0]}.html", read("decks/day3-s3.html"))


def closing_cues():
    day3 = read("decks/day3-s3.html")
    close = day3.split('data-n="20"', 1)[1].split("</section>", 1)[0]
    require(not re.search(r'class="label"[^>]*>Day 4:', close),
            "The Day 3 route must not label every lead-in as Day 4")
    admin = read("decks/session-3-admin-visual.html")
    last = admin.split('aria-label="Slide 16"', 1)[1].split("</section>", 1)[0]
    runtime = json.loads(admin.split('id="deck-data" type="application/json">', 1)[1]
                         .split("</script>", 1)[0])["slides"][-1]
    require("App Security" in last.split('class="speaker-note">', 1)[1]
            and "App Security" in runtime["notes"], "The admin closing notes skip App Security")
    require('href="day4-s1.html"' in runtime["actions"], "Admin metadata omits its next deck link")


def slides(session, count):
    path = f"decks/day4-s{session}.html"
    document = read(path)
    blocks = re.findall(r'<section class="slide\b.*?</section>', document, re.S)
    require([re.search(r'id="slide-(\d+)"', x).group(1) for x in blocks] ==
            list(map(str, range(1, count + 1))), f"S{session}: broken slide anchors")
    minutes = [int(re.search(r'data-minutes="(\d+)"', x).group(1)) for x in blocks]
    require(sum(minutes) == 120, f"S{session}: expected 120 minutes, got {sum(minutes)}")
    return path, blocks, minutes


def s1():
    path, blocks, minutes = slides(1, 15)
    require(minutes[13] == 40, "S1 practice time changed")
    link(path, "../handouts/day4-s1-worked-case.html#evidence", blocks[9])
    link(path, "../handouts/day4-s1-worked-case.html#record", blocks[13])
    link(path, "day4-s2.html", blocks[14])


def s2():
    path, blocks, _ = slides(2, 18)
    link(path, "../handouts/day4-s1-worked-case.html#record", blocks[9])
    link(path, "../handouts/day4-s2-run-sheet.html#launch", blocks[14])
    link(path, "../handouts/day4-s2-run-sheet.html#handoff", blocks[17])
    require(not re.search(r"lunch expense", "".join(blocks), re.I), "Old demo can leak into delivery")


def release_evidence():
    run_sheet = read("handouts/day4-s2-run-sheet.html")
    outcome = run_sheet.split('scope="row">Recorded outcomes', 1)[1].split("</tr>", 1)[0]
    require("Preflight pass: price-error message" in outcome
            and "Post-launch price-error check: not run" in outcome,
            "The handoff must not claim a hosted pass from preflight evidence")


def staged_fallback():
    _, blocks, _ = slides(2, 18)
    run_sheet = read("handouts/day4-s2-run-sheet.html")
    for n in (12, 13, 17):
        require("Without a live demo or recording" in blocks[n - 1],
                f"Slide {n} lacks an offline facilitator instruction")
    require("Demo B · Staged update" in run_sheet, "No staged update in the run sheet")


if __name__ == "__main__":
    checks = {"route": route, "closing_cues": closing_cues, "s1": s1, "s2": s2,
              "release_evidence": release_evidence, "staged_fallback": staged_fallback}
    failed = False
    for name in (sys.argv[1:] or checks):
        try:
            checks[name]()
        except (AssertionError, FileNotFoundError, ValueError) as error:
            print(f"FAIL {name}: {error}")
            failed = True
        else:
            print(f"PASS {name}")
    sys.exit(int(failed))
