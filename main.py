"""Houseplant's one-line complaint after a week without water.

Writes one short text message to /output/entry.txt. The joke is
measured neglect: even the plastic plant, which needs no water at
all, has started checking on the speaker. Deterministic, stdlib only.
"""
import os

LINE = (
    "Seven days without water, and even the plastic plant by the "
    "door has started checking on me."
)


def main():
    text = LINE + "\n"
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in LINE
    assert LINE == LINE.strip() and "  " not in LINE
    assert LINE.endswith("checking on me.")  # twist stays last
    for need in ("Seven days", "without water", "plastic plant"):
        assert need in LINE, need
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars")


if __name__ == "__main__":
    main()
