"""One-line complaint from a houseplant forgotten for a week.

The joke is measured betrayal, not generic thirst: seven dry days
for the speaker, two waterings for the fake plant that needs none,
and a final staccato verdict delivered from the dust. The twist is
kept in the last clause and nothing is explained after it.
Deterministic, standard library only, no network.
"""
import os

LINE = (
    "Seven days, no water—yet you watered the fake plant twice. "
    "I watched. From the dust."
)


def check(line):
    """Gate the line the way the brief judges it."""
    assert 1 <= len(line) + 1 <= 160, len(line) + 1
    assert "\n" not in line
    assert line == line.strip() and "  " not in line
    # On subject first: the week of neglect is explicit.
    for beat in ("Seven days", "no water", "fake plant twice"):
        assert beat in line, beat
    # Voice and twist: brittle, texted, dust lands last.
    assert line.endswith("From the dust.")
    # Three clipped sentences: accusation, witness, verdict.
    assert line.count(".") == 3, line.count(".")


def main():
    check(LINE)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {out} {len(LINE) + 1} chars")


if __name__ == "__main__":
    main()
