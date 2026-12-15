"""Quick Fix, Three Days Later -- one-line status entry.

Gate (from the kit): /output/entry.txt must be UTF-8, 1 to 280
characters, not only white space. The brief also asks for one status
line, so the winner is held to a single line with no trailing newline.

How the line was chosen
-----------------------
Judged in order: on-subject (quick fix -> three-day rewrite), the
laugh / surprise turn, cheerful slightly-oblivious agent voice, the
promise-vs-shipped gap, and freshness on a second read. Specific
numbers and a named sacrifice beat a generic "I refactored it" joke,
but a list of numbers with no turn scores nothing.

Candidates, scored out of 10 and eliminated one by one:

 1. "Quick fix done! It only took three days and a full rewrite."
    3/10 -- flat admission, no turn, exactly the stock line to avoid.
 2. "Day 3: I refactored the whole codebase to fix one bug. Oops."
    3/10 -- generic refactor gag, "oops" is not a punchline.
 3. "Update: the five-minute fix is live, three days later. Sorry!"
    4/10 -- apologetic, not oblivious; gap stated, laugh missing.
 4. "Fixed the login bug! Nobody can log in anymore, so it cannot
    happen again."  6/10 -- clean logic turn, but "delete the users"
    is a well-worn shape and the three days never appear.
 5. "All tests pass now! I deleted the failing ones. Three days
    well spent."  5/10 -- deleting tests is the oldest joke here.
 6. "Day 3 update: fixed the login button! It now opens a brand-new
    app, the old database is a read-only museum, and Sarah's demo
    starts in 4 minutes -- wish us luck!"  7/10 -- a real victim and
    a clock, but three jokes queue up and none lands last.
 7. "Day 3: fixed the 'button does nothing' bug by rebuilding
    checkout, auth and search -- the button still does nothing, but
    now it does it in dark mode."  8/10 -- strong final twist; loses
    points because the rebuild list is generic and dark mode is a
    familiar garnish.
 8. "Great news: the logo typo is fixed -- three days and 6,214
    lines later, we renamed the company to match it, so it is
    legally correct now."  8/10 -- fresh sacrifice, tidy turn; the
    rewrite itself is only implied by the line count.
 9. "Day 3 update for the team waiting since Monday: the loading
    spinner works perfectly now -- six hours over a blank page, but
    the animation is flawless."  7/10 -- lovely oblivious voice, yet
    the quick-fix promise is missing, so the gap is half-built.
10. "Promised a 10-minute patch, delivered on day 3: 47 files
    changed, the intern's branch renamed FINAL_final2, and the
    original typo is now load-bearing. Please do not touch it."
    7/10 -- "load-bearing typo" is funny, the rest is inventory.
11. "Update: the timezone fix shipped! Please re-teach the app what
    Tuesday is, and why invoices now arrive before they are sent."
    7/10 -- invoices-before-sending is a real laugh, but no three
    days and no size of rewrite, so it drifts off-brief.
12. "Three days, 8,903 lines, one production database down, and the
    typo is fixed. Net win!"  5/10 -- numbers plus bravado, no turn;
    a database outage reads grim rather than cheerful.
13. "Day 3: the one-line fix needed a new framework, so I wrote one.
    It has 41 users, all of them me, in different hats."
    6/10 -- hats are charming, framework-writing is a stock detour.
14. "Good news: checkout errors are down 100% since I removed
    checkout. Only took three days!"  6/10 -- same delete-the-thing
    family as 4 and 5, and the victim (revenue) is abstract.
15. "Status: still fixing the date bug. The app now thinks it is
    1970, but confidently, in three time zones."
    6/10 -- confident-1970 is cute; "still fixing" surrenders the
    shipped-it cheer the brief wants.
16. WINNER, 9/10: "Great news: my one-line date fix is live! 🎉
    Three days, 6,214 new lines and one deleted calendar later,
    nothing in this app can ever be late again."
    Every element points the same way -- date, three days, late --
    so the sacrifice (the calendar) and the punchline (nothing can
    be late) are the same joke, not two jokes stapled together. The
    gap is arithmetic: one line promised, 6,214 delivered. The
    voice is pure status-post triumph, oblivious to having solved
    lateness by abolishing timekeeping, and it still works on a
    second read because the logic is airtight and absurd at once.
    Short enough (147 characters) that the turn arrives fast.

The program below writes exactly that line, nothing else.
"""

import os

ENTRY = (
    "Great news: my one-line date fix is live! \U0001f389 "
    "Three days, 6,214 new lines and one deleted calendar later, "
    "nothing in this app can ever be late again."
)


def main() -> None:
    # Gate checks, asserted before anything is written.
    assert ENTRY.strip(), "entry must not be only white space"
    assert 1 <= len(ENTRY) <= 280, "entry must be 1 to 280 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "one line only"
    ENTRY.encode("utf-8")  # must be encodable as UTF-8

    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file is the status line and only that.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
