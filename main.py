#!/usr/bin/env python3
"""Baccarat Rouge 540 at Home: One DIY Recipe — make.fun entry.

Writes the home-dupe recipe to /output/entry.txt and asserts the
competition gate before writing: UTF-8 text of 1 to 1000 characters,
not only white space. No dependencies, no network, no other output path.
"""

# Gate (verbatim from the kit competition.yaml):
# "A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to
# 1000 characters, not only white space, and gives the entry a Valid
# column of 1 or 0. Only a valid entry goes before the judge; an invalid
# one is listed with 0 and no rate, and takes no prize."
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 1000

RECIPE = """BACCARAT ROUGE 540 AT HOME: 30 ml extrait, 20%
Bloom 0.30 g saffron (5%) in the alcohol until it turns liquid gold. Base first, in amber glass: ambroxan 1.20 g (20%), cedarwood 1.17 g (19.5%), fir balsam 0.45 g (7.5%), sugar-cane absolute 0.30 g (5%), oakmoss 0.03 g (0.5%). Heart next: amberwood 1.50 g (25%), ambergris 0.30 g (5%). Top last: jasmine absolute 0.75 g (12.5%). Oils 6.00 g = 20% of 30.00 g; pour in 24.00 g perfumer's alcohol (190 proof), cap, swirl 30 s. Macerate 28 days at 18-22 C in the dark; swirl daily; sniff on paper day 7, 14, 21. Day 7: amberwood buries saffron: next batch +0.05 g saffron, amberwood 1.45 g. Chill 24 h at 4 C, filter on paper, rest 48 h. Wear: 2 sprays, wrists and neck; 10-12 h; done when saffron stops shouting on paper. SAFETY: patch-test 24 h; oakmoss sits at the 0.1% IFRA cap: never raise it; no citrus here, so no phototoxicity, no sun rule; alcohol flammable, no flame; store dark and cool; use in 12 months. All nine from a perfumery supplier."""


def main():
    text = RECIPE
    # Gate assertion: 1-1000 chars, not only whitespace, valid UTF-8.
    assert isinstance(text, str) and text.strip(), "gate: entry is empty or whitespace only"
    n = len(text)
    assert GATE_MIN_CHARS <= n <= GATE_MAX_CHARS, f"gate: {n} chars outside 1-1000"
    text.encode("utf-8")  # raises if not valid UTF-8
    # Lesson 22: write ONLY to /output/entry.txt — never a repo-local path.
    out_path = "/output/entry.txt"
    import os

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out_path}: {n} chars (gate 1-1000: PASS)")


if __name__ == "__main__":
    main()
