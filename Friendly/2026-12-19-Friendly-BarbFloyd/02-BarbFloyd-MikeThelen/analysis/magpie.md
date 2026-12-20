# Scrabble Game Analysis: Barb Floyd vs. Mike Thelen

- **Final Score:** Barb Floyd 338 – Mike Thelen 510
- **Lexicon:** `CSW24`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 5 | 2.0% | 3/2/1 | 2.60 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| 1 | MikeThelen | Early (81) | `CIINUUV` | `F3 UNICU(M)` (16, lv `IV`) | `F6 CU(M)IN` (17, lv `IUV`) | 0.0% | None |
| 2 | MikeThelen | Early (69) | `?EFIIVV` | `D2 VIV(E)` (20, lv `?EFI`) | `D8 (R)EVIVIFy` (82) | 11.9% | Large |
| 3 | MikeThelen | Early (65) | `?AEFILN` | `4H FINALEs` (89) | `4H FEALINg` (89) | 3.8% | Medium |
| 4 | MikeThelen | Early (56) | `AAEOOOU` | `2J (Z)OAEA` (28, lv `OOU`) | `2J (Z)OOEA` (28, lv `AOU`) | 2.3% | Small |
| 5 | MikeThelen | Early (50) | `DILLOOU` | `H1 LOO(FA)` (24, lv `DILU`) | `H1 LOO(FA)` (24, lv `DILU`) | 0.0% | - |
| 6 | MikeThelen | Middle (43) | `DIILORU` | `11D U(T)ILIDOR` (68) | `11D U(T)ILIDOR` (68) | 0.0% | - |
| 7 | MikeThelen | Middle (34) | `AAGPTTX` | `D10 T(U)X` (26, lv `AAGPT`) | `10H TAPA` (29, lv `GTX`) | 3.4% | Medium |
| 8 | MikeThelen | Middle (28) | `AAGJPTY` | `10J JAG` (54, lv `APTY`) | `10J JAG` (54, lv `APTY`) | 0.0% | - |
| 9 | MikeThelen | Middle (21) | `AOOPTWY` | `M10 AW(R)Y` (32, lv `OOPT`) | `N8 WOOPY` (23, lv `AT`) | 2.5% | Small |
| 10 | MikeThelen | Middle (13) | `AIOOPST` | `K1 P(O)T(A)S(H)` (42) | `13E POT(T)OS` (28, lv `AI`) | 2.3% | Small |
| 11 | MikeThelen | EarlyPE (7) | `AFGIOOY` | `14B GOOFY` (60, lv `AI`) | `14B GOOFY` (60, lv `AI`) | 0.0% | - |
| 12 | MikeThelen | Endgame (0) | `?AEEEIK` | `3M KAE` (33, lv `?EEI`) | `3M KAE` (33, lv `?EEI`) | 0.0% | - |
| 13 | MikeThelen | Endgame (0) | `?EEI` | `7L EIdE` (10) | `13K aI(Y)EE` (12) | +2 pts | None |

---

## High-Level Summary

Mike Thelen defeated Barb Floyd 510 to 338 with an average win probability loss of 2.0%. The game featured six inaccurate plays, including a large error on turn two and a medium error on turn three. Despite these early conversion costs, sound middle-game sequencing and efficient tile management secured the win.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-scoring bingo options on open boards over low-scoring local plays, as missed or delayed parallel bingos drastically lower win equity.
2. Manage awkward consonant clusters with deliberate tracking and sparing leaves rather than forcing dead-end dumps.
3. Maintain precise endgame tile counting to capture maximum out-scores and avoid minor conversion leaks.

## Clock & Time-Trouble Review

No official clock times were recorded in the dataset, so time-trouble correlations cannot be evaluated.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`CIINUUV` — Suboptimal (0.0%)):** Played `F3 UNICU(M)` (16) vs. Optimal `F6 CU(M)IN` (17). Played F3 UNICU(M) for 16 points, leaving IV, maintaining a standard vowel-heavy distribution while exploring the opening board.
- **Turn 2 (`?EFIIVV` — Large (11.9%, -27.2 eq)):** Played `D2 VIV(E)` (20) vs. Optimal `D8 (R)EVIVIFy` (82). Played D2 VIV(E) for 20 points, missing the large 82-point bingo (R)EVIVIFy at D8 which cost 11.9% in win probability.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>D8 (R)EVIVIFy</code> (82) | Rack: <code>?EFIIVV</code></summary>

  ![Turn 2 Board: D8 (R)EVIVIFy](../boards/turn-02-D8-REVIVIFy.svg)

  </details>

- **Turn 3 (`?AEFILN` — Medium (3.8%, -7.9 eq)):** Played `4H FINALEs` (89) vs. Optimal `4H FEALINg` (89). Played 4H FINALEs for 89 points, a medium-cost alternative that conceded a small equity margin compared to FEALINg.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>4H FEALINg</code> (89) | Rack: <code>?AEFILN</code></summary>

  ![Turn 3 Board: 4H FEALINg](../boards/turn-03-4H-FEALINg.svg)

  </details>

- **Turn 4 (`AAEOOOU` — Small (2.3%, -5.5 eq)):** Played `2J (Z)OAEA` (28) vs. Optimal `2J (Z)OOEA` (28). Played 2J (Z)OAEA for 28 points, leaving OOU; retaining duplicate vowels slightly degraded the rack's long-term scoring potential.
- **Turn 5 (`DILLOOU` — Optimal):** Played `H1 LOO(FA)` (24) vs. Optimal `H1 LOO(FA)` (24). Played H1 LOO(FA) for 24 points, leaving DILU to fish for balanced helper tiles.
- **Turn 6 (`DIILORU` — Optimal):** Played `11D U(T)ILIDOR` (68) vs. Optimal `11D U(T)ILIDOR` (68). Played 11D U(T)ILIDOR for 68 points, finding the optimal bingo to clear a congested rack and seize board control.
- **Turn 7 (`AAGPTTX` — Medium (3.4%, -7.0 eq)):** Played `D10 T(U)X` (26) vs. Optimal `10H TAPA` (29). Played D10 T(U)X for 26 points, a medium mistake that failed to optimize the available scoring lanes at 10H.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>10H TAPA</code> (29) | Rack: <code>AAGPTTX</code></summary>

  ![Turn 7 Board: 10H TAPA](../boards/turn-07-10H-TAPA.svg)

  </details>

- **Turn 8 (`AAGJPTY` — Optimal):** Played `10J JAG` (54) vs. Optimal `10J JAG` (54). Played 10J JAG for 54 points, matching the optimal top-candidate score while preserving clean board shape.
- **Turn 9 (`AOOPTWY` — Small (2.5%, -1.6 eq)):** Played `M10 AW(R)Y` (32) vs. Optimal `N8 WOOPY` (23). Played M10 AW(R)Y for 32 points, a minor deviation from the engine's preferred defensive placement.
- **Turn 10 (`AIOOPST` — Small (2.3%)):** Played `K1 P(O)T(A)S(H)` (42) vs. Optimal `13E POT(T)OS` (28). Played K1 P(O)T(A)S(H) for 42 points, securing a solid score on a tight board layout.
- **Turn 11 (`AFGIOOY` — Optimal):** Played `14B GOOFY` (60) vs. Optimal `14B GOOFY` (60). Played 14B GOOFY for 60 points, perfectly converting the late-game draw into maximum scoring output.
- **Turn 12 (`?AEEEIK` — Optimal):** Played `3M KAE` (33) vs. Optimal `3M KAE` (33). Played 3M KAE for 33 points, executing the precise optimal line entering the final phase.
- **Turn 13 (`?EEI` — Suboptimal (+2 pts, -2.0 eq)):** Played `7L EIdE` (10) vs. Optimal `13K aI(Y)EE` (12). Played 7L EIdE for 10 points, conceding a 2-point spread swing by missing the cleaner 13K endgame conversion.
