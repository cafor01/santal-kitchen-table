#!/usr/bin/env python3
"""Write the "Santal 33 at the Kitchen Table" entry text to /output/entry.txt.

Standard library only, deterministic: every run writes the same UTF-8 bytes,
with no trailing newline. The grader runs this as ``python3 -P -s main.py``.

The text is held once, whole and unminified, in ENTRY_TEXT. FORMULA restates
the weighed amounts as integer hundredths of a gram so the program can prove,
on every run, that the batch is 100.00 g and that every gram figure in the
prose is the one the formula lists. If the two ever disagree the program
refuses to write instead of shipping a recipe whose numbers do not add up.
"""

from __future__ import annotations

import os

#: Where the grader reads the entry. This program writes nothing else.
OUTPUT_PATH = "/output/entry.txt"

#: Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
MAX_CHARS = 1000

#: The eight notes the recipe has to cover, as they appear in the prose.
NOTES = (
    "sandalwood",
    "cardamom",
    "iris",
    "violet",
    "ambrox",
    "leather",
    "papyrus",
    "cedar",
)

#: Every weighed thing in a 100.00 g batch, in hundredths of a gram.
#: (material, hundredths) -- 10000 hundredths is the whole bottle.
FORMULA = (
    ("sandalwood", 640),
    ("Virginia cedarwood", 240),
    ("ambrox", 180),
    ("isobutyl quinoline, 1%", 300),
    ("papyrus", 170),
    ("cardamom", 120),
    ("iris, 10%", 500),
    ("violet leaf absolute", 50),
    ("perfumer's alcohol", 7800),
)

#: The three small accords, as sub-totals a beginner can check in the jar.
ACCORDS = (
    ("creamy core", (640, 240, 180), 1060),
    ("dry frame", (300, 170, 120), 590),
    ("bridge", (500, 50), 550),
)

#: The sum the prose prints, which must be the sum the program computes.
SUM_LINE = "10.60 + 5.90 + 5.50 + 78.00 = 100.00 g"

#: The entry text: one 100 g beginner recipe built from three accords that are
#: married with perfumer's alcohol, macerated, cured, then decanted.
ENTRY_TEXT = """Two jars first, then marry them.

Jar A, creamy core: 6.40 g sandalwood, 2.40 g Virginia cedarwood, 1.80 g ambrox. 10.60 g.
Jar B, dry frame: 3.00 g leather (isobutyl quinoline, 1% in alcohol), 1.70 g papyrus (nagarmotha works), 1.20 g cardamom. 5.90 g.
Bridge: 5.00 g iris (orris at 10%) and 0.50 g violet leaf absolute. 5.50 g.

Chopstick-stir each jar, lids loose, 24 hours on the counter. Tip all three into a 250 ml amber bottle with 78.00 g perfumer's alcohol (190-proof Everclear). 10.60 + 5.90 + 5.50 + 78.00 = 100.00 g.

Maceration and cure: shake daily in a dark cupboard for 7 days, then let it sit 4 weeks (6 is better). Fridge it 2 hours, pour off the clear, dump the dregs.

Week two everyone smells dill pickle and pencil shavings. Do not fix it: that dill is cardamom riding the iris, the fingerprint, and it settles.

Patch test: one drop on the inner forearm, wait 24 hours. Any itch, redness or heat: wash it off and stop. Never neat on skin, not for kids or pregnancy."""


def check_contract() -> None:
    """Assert the text clears the gate and the recipe's arithmetic holds.

    Raises RuntimeError with the first thing that is wrong; the batch is never
    written when this fails.
    """
    if not ENTRY_TEXT.strip():
        raise RuntimeError("entry text is only white space")
    if not 1 <= len(ENTRY_TEXT) <= MAX_CHARS:
        raise RuntimeError(f"entry text is {len(ENTRY_TEXT)} characters, gate is 1-{MAX_CHARS}")
    if not ENTRY_TEXT.isascii():
        raise RuntimeError("entry text is not ASCII, so bytes and characters would differ")
    if ENTRY_TEXT.endswith("\n"):
        raise RuntimeError("entry text ends in a newline the gate would count")

    total = sum(grams for _, grams in FORMULA)
    if total != 10000:
        raise RuntimeError(f"formula totals {total / 100:.2f} g, not 100.00 g")

    accord_total = 0
    for name, parts, expected in ACCORDS:
        got = sum(parts)
        if got != expected:
            raise RuntimeError(f"{name} is {got / 100:.2f} g, not {expected / 100:.2f} g")
        accord_total += expected
    concentrate = total - dict(FORMULA)["perfumer's alcohol"]
    if accord_total != concentrate:
        raise RuntimeError(f"accords total {accord_total / 100:.2f} g, concentrate is {concentrate / 100:.2f} g")

    for material, grams in FORMULA:
        if material == "perfumer's alcohol":
            continue
        amount = f"{grams / 100:.2f} g"
        if amount not in ENTRY_TEXT:
            raise RuntimeError(f"{material}: {amount} does not appear in the text")

    if SUM_LINE not in ENTRY_TEXT:
        raise RuntimeError(f"the prose sum {SUM_LINE!r} is missing")

    lowered = ENTRY_TEXT.lower()
    for note in NOTES:
        if note not in lowered:
            raise RuntimeError(f"note {note!r} is not named in the text")
    for required in ("maceration", "cure", "patch test", "forearm"):
        if required not in lowered:
            raise RuntimeError(f"the recipe never says {required!r}")


def main(output_path: str = OUTPUT_PATH) -> str:
    """Check the contract, write ENTRY_TEXT to *output_path*, return the path."""
    check_contract()
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)
    return output_path


if __name__ == "__main__":
    main()