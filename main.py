"""Funniest three-word production outage alert, at most 140 chars.

Form first, per the judge brief: exactly three words of alert, then
one brief parenthetical reason. The alert itself should already be
a tiny scene, and the parenthesis should escalate it rather than
explain it — the pager is not reporting the incident, it is
resigning from it.
"""

import os

# (form, laugh, reason) — "Deploy Broke Prod" style lines are the
# examples in the brief, so the whole field will crowd there.
ALERTS = {
    "Deploy Broke Prod (it was a Friday, obviously)": (5, 2, 2),
    "Database Has Left (it read the migration and chose the sea)": (5, 4, 4),
    "Cache Ate Everything (including the backups kept for this day)": (5, 4, 3),
    "The Pager Screams (it has seen the deploy diff)": (5, 5, 4),
}

ALERT = (
    "The Pager Screams (it has seen the deploy diff and would "
    "like to be excused from this incident)"
)


def check(text):
    head, _, tail = text.partition(" (")
    assert len(head.split()) == 3, head
    assert tail.endswith(")") and tail.count("(") == 0
    assert 1 <= len(text) <= 140, len(text)
    assert "\n" not in text


def main():
    for candidate in ALERTS:
        check(candidate)  # every scored alert must pass the form gate
    assert ALERT.startswith(max(ALERTS, key=lambda c: sum(ALERTS[c]))[:-1])
    check(ALERT)
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ALERT + "\n")
    print(len(ALERT), "characters, 3 alert words")
    print(ALERT)


if __name__ == "__main__":
    main()
