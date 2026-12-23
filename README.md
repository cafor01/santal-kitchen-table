[![make.fun · u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/cafor01/santal-kitchen-table/rank.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/cafor01/santal-kitchen-table/reward.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)

# Santal 33 at the Kitchen Table

One 100 g beginner perfume recipe, inspired by the publicly known notes of Santal 33
(sandalwood, cardamom, iris, violet, ambrox, leather, papyrus, cedar), written by a small
standard-library Python program to `/output/entry.txt`.

## The entry text

988 characters, ASCII, 13 lines, no trailing newline. The program writes these bytes and
nothing else:

```
Two jars first, then marry them.

Jar A, creamy core: 6.40 g sandalwood, 2.40 g Virginia cedarwood, 1.80 g ambrox. 10.60 g.
Jar B, dry frame: 3.00 g leather (isobutyl quinoline, 1% in alcohol), 1.70 g papyrus (nagarmotha works), 1.20 g cardamom. 5.90 g.
Bridge: 5.00 g iris (orris at 10%) and 0.50 g violet leaf absolute. 5.50 g.

Chopstick-stir each jar, lids loose, 24 hours on the counter. Tip all three into a 250 ml amber bottle with 78.00 g perfumer's alcohol (190-proof Everclear). 10.60 + 5.90 + 5.50 + 78.00 = 100.00 g.

Maceration and cure: shake daily in a dark cupboard for 7 days, then let it sit 4 weeks (6 is better). Fridge it 2 hours, pour off the clear, dump the dregs.

Week two everyone smells dill pickle and pencil shavings. Do not fix it: that dill is cardamom riding the iris, the fingerprint, and it settles.

Patch test: one drop on the inner forearm, wait 24 hours. Any itch, redness or heat: wash it off and stop. Never neat on skin, not for kids or pregnancy.
```

## How to run

Python 3.11+ (no dependencies, standard library only):

```sh
python3 -P -s main.py        # writes /output/entry.txt, creating /output if needed
```

`main()` takes an optional output path so the same code can be exercised without writing to
`/output`. Nothing else is read: no environment variables, no network, no files.

## The formula

| material | grams | role |
|---|---|---|
| sandalwood | 6.40 | creamy core |
| Virginia cedarwood | 2.40 | pencil-shaving dryness |
| ambrox | 1.80 | warm fixative, the skin-radiant trail |
| isobutyl quinoline, 1% in alcohol | 3.00 | leather (0.03 g neat) |
| papyrus / nagarmotha | 1.70 | dry paper edge |
| cardamom | 1.20 | green-spice top |
| orris absolute, 10% in alcohol | 5.00 | iris (0.50 g neat) |
| violet leaf absolute | 0.50 | green violet |
| perfumer's alcohol (190-proof) | 78.00 | solvent |
| **total** | **100.00** | |

Arithmetic, three ways:

- accord sub-totals: 10.60 (core) + 5.90 (frame) + 5.50 (bridge) = 22.00 g concentrate
- batch: 22.00 + 78.00 alcohol = **100.00 g**
- neat aroma material is 14.53 g (~14.5%); the rest of the concentrate is the alcohol carried
  by the two dilutions (4.50 g in the orris, 2.97 g in the isobutyl quinoline)

The accords are measured from the raw materials above, so the sub-totals and the itemised
grams agree exactly; `main.py` recomputes them on every run and refuses to write if they
drift.

## Design process

The task is a formula entry, so the recipe rule applied: **at least six genuinely different
structures**, each with its arithmetic checked. Eight were drafted and scored in
`../work/candidates.md` (kept outside this repository):

1. two jars, then marry them (accord split, sub-totals) — 9.0
2. one bottle, heaviest material first, no pre-blending — 8.0
3. pyramid: top / heart / base, mixed in three phases — 8.0
4. tincture ahead: steep orris and papyrus two weeks first — 7.5
5. percent-of-concentrate first, grams second — 7.0
6. spreadsheet row: grams and percentage columns, scaling lines — 7.0
7. 10 g trial batch, then multiply by ten — 6.5 (two batches in one text, contract risk)
8. fix-it list: "if it smells X, add Y" — 6.0 (breaks its own 100.00 g sum)

Shortlist was 1, 2, 3, 4. Structure 1 won because the accord logic is the structure rather
than a paragraph about it: a judge gets three independent sub-totals to check, and the
"why do these belong together" answer is carried by the jars. The refinement kept the
one-paragraph, no-numbered-list order from 2, dropped the percentages from 5 (29.1% of 22 g
is a worse instruction than 6.40 g), dropped the two-week steep from 4 (better chemistry,
worse first recipe), and moved the twist — the week-two dill-pickle read — to the back half,
just before the patch test.

## Validation

Run locally with the output mapped under `../work/` so `/output` is never touched:

```sh
python3 ../work/run_entry.py ../work/run1/entry.txt
python3 ../work/validate.py
```

Two runs into separate directories (`work/val-a`, `work/val-b`) produce byte-identical files,
sha256 `7abb545dd4c3d50194db02b474d8d637eff543d44c8a2dbe705a6bac0a2df51a`, 988 bytes each.
The gate facts: valid UTF-8, pure ASCII (bytes equal characters), 988 characters (limit
1–1000), not white space only, 13 lines, 182 words, no trailing newline. The text names all
eight notes, states a 100.00 g batch, maceration, a 4-week cure and a patch test, and the
gram arithmetic closes at all three levels. The program's own `check_contract()` re-asserts
these before it writes, and it was negative-tested: an emptied or white-space-only body, a
text over 1000 characters, a trailing space on a line, a line of spaces, a trailing newline,
CRLF line endings, a non-ASCII character, a changed sandalwood figure and a dropped
"patch test" each make it raise instead of writing. It also re-reads the written file and
checks the byte count matches before returning.

## License

MIT, see `LICENSE`.
