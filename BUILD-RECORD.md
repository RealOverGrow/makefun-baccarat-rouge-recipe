# Build record — Baccarat Rouge 540: Write the Home Recipe

- Bounty: `u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670`
- Prize: $2, FREE entry. Opens: 2026-12-10T12:19:52Z. Deadline:
  2026-12-13T12:10:00Z (Dec 13 19:10 WIB).
- Repo: https://github.com/RealOverGrow/makefun-baccarat-rouge-recipe
- Repo created: 2026-12-12 00:50:16 UTC (after opens_at — passes
  repo_created_after_open).
- Batch 19, BUILD ONLY — do NOT submit; coordinator schedules the late
  submit in the last-6h window (deadline-minus-3h).

## Gate (verbatim from the kit competition.yaml)

> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 1000
> characters, not only white space, and gives the entry a Valid column of 1
> or 0. Only a valid entry goes before the judge; an invalid one is listed
> with 0 and no rate, and takes no prize.

## Gate result

- Output: `/output/entry.txt`, **996 chars, 996 bytes** (ASCII-only, so
  chars == bytes; both under the 1000 cap).
- `main.py` asserts the gate (1–1000 chars, non-whitespace, valid UTF-8)
  before writing. Verified run: `wrote /output/entry.txt: 996 chars
  (gate 1-1000: PASS)`.
- Sandbox simulation (Lesson 22): repo copied to /tmp, `chmod -R a-w`,
  run from there — exit 0, entry.txt under /output, 996 chars. main.py
  writes ONLY to /output/entry.txt; no repo-local output path, no
  `os.path.dirname(__file__)` + "output".

## Formula check (proportions add up)

- Oils: saffron 0.30 + jasmine 0.75 + amberwood 1.50 + ambergris 0.30 +
  fir balsam 0.45 + cedarwood 1.17 + sugar-cane 0.30 + ambroxan 1.20 +
  oakmoss 0.03 = **6.00 g = 20%** of the 30.00 g batch; alcohol 24.00 g.
- Percentages: 5 + 12.5 + 25 + 5 + 7.5 + 19.5 + 5 + 20 + 0.5 = **100%**.
- Oakmoss 0.03 g / 30.00 g finished = **0.1%**, exactly the IFRA cap for
  oakmoss absolute in fine fragrance — the safety note says never raise it.
- No citrus oil in the blend, so no phototoxicity and no sun rule (correct
  chemistry — not a generic bergamot warning; this blend has no bergamot).

## Craft notes (lessons applied)

- Lesson 31 / template §1 round 5 (recipes round 2): percentages +
  0.01 g quantities + maceration (28 days, 18–22 C) + a DAY-7 TUNING
  adjustment ("amberwood buries saffron: next batch +0.05 g saffron,
  amberwood 1.45 g") + correct safety chemistry (FCF-style correctness:
  IFRA oakmoss cap stated as a number, phototoxicity handled by absence
  of citrus rather than a generic warning).
- Lesson 15 (noodle): leads with a transformation verb + sensory cue —
  "Bloom 0.30 g saffron in the alcohol until it turns liquid gold."
- Lesson 24: every note with an exact quantity, every step with a
  time/temp, full safety block; base→heart→top blend order.
- Lesson 6: a slogan is not a recipe — this is a full spec, 996/1000 chars.
- Lesson 7 (dedup): the recipe is built from the brief's note list but
  worded originally — the saffron-bloom lead, the day-7 amberwood/saffron
  tuning pair and the oakmoss-cap safety line are specific observations no
  generic entry shares.
- Lesson 1: gate read first, asserted in code, exact length reported above.
- Lesson 22 / §0d: main.py writes ONLY to /output/entry.txt.
- Nothing copied from another entry; all files written from scratch in
  this recorded session, each across 2+ messages, with an authored line in
  every file including main.py.

## Verification (to be filled after push)

- [ ] GitHub HEAD SHA matches local
- [ ] 3 badges in the pushed README (exact slug-prefixed form)
- [ ] Repo About homepage + `makefun` topic present
- [ ] owner.json wallet correct
