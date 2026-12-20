# Scrabble Game Analysis: Josh Sokol vs. Mike Thelen

- **Final Score:** Josh Sokol 484 – Mike Thelen 349
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 6 | 0.8% | 3/1/0 | 1.10 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (83) | `ADEOTUW` | `7H (J)OW` (14) | `7H (J)AW` (14, lv `DEOTU`) | 3.6% | Medium | - |
| 2 | MikeThelen | Early (74) | `AEEIITU` | `1K (O)UTIE` (18, lv `AEI`) | `1K (O)UTIE` (18, lv `AEI`) | 0.0% | - | 23:12 |
| 3 | MikeThelen | Early (65) | `ADEEITY` | `L3 AYE` (26) | `5C DEY` (28, lv `AEIT`) | 2.9% | Small | - |
| 4 | MikeThelen | Early (60) | `BDEEIMT` | `M5 BEDTIME` (70) | `M5 BEDTIME` (70) | 0.0% | - | - |
| 5 | MikeThelen | Middle (46) | `EGLNORR` | `8M (T)OR` (9) | `11J ORL(E)` (8, lv `EGNR`) | 1.9% | Small | 16:39 |
| 6 | MikeThelen | Middle (37) | `EGLNRRS` | `4I GR(AY)` (8) | `4J R(AY)` (6, lv `EGLNRS`) | 0.2% | None | 15:06 |
| 7 | MikeThelen | Middle (29) | `EIKLNRS` | `13I SLINKER*` (0) | `G8 KERN(E)` (19, lv `ILS`) | 1.2% | Small | 14:00 |
| 8 | MikeThelen | Middle (19) | `EOOPRWY` | `13B YOW` (23, lv `EOPR`) | `13B YOW` (23, lv `EOPR`) | 0.0% | - | 11:38 |
| 9 | MikeThelen | Middle (15) | `DEFNOPR` | `14A ROPED` (36, lv `FN`) | `14A PERNOD` (44, lv `F`) | 0.0% | - | 5:49 |
| 10 | MikeThelen | EarlyPE (5) | `EFGNUUV` | `F9 EF` (27) | `10E (O)VEN` (28, lv `FGUU`) | 0.0% | - | 4:03 |
| 11 | MikeThelen | PEG (1) | `AGNTUUV` | `8A VAUN(T)` (27, lv `GTU`) | `I9 UT` (7, lv `AGNUV`) | 0.0% | - | - |
| 12 | MikeThelen | Endgame (0) | `GITU` | `L11 TU(N)G` (12, lv `I`) | `G8 GIT` (18, lv `U`) | +2 pts | None | ⏱️ 0:48 |

---

## High-Level Summary

MikeThelen lost to Josh Sokol 484-349 with an average win probability loss of 0.82% per turn and a mistake index of 1.1 across 12 turns. The performance included three small mistakes and one medium mistake, alongside a costly unchallenged phony on turn 7. Clock management deteriorated late, leading to time trouble and endgame valuation inaccuracies.

## Key Mistake Patterns & Top Takeaways

1. Avoid running excessive time on routine middle-game candidate searches, which triggered severe time trouble and endgame miscounts by turn 12.
2. Eliminate speculative low-probability anagrams like SLINKER* on turn 7; playing high-risk words into tight boards without solid validation destroys equity.
3. Prioritize optimal leaves and board control over defensive scoring scraps, as seen on turn 1 where alternative leaves like DEOTU offered better win probabilities.

## Clock & Time-Trouble Review

Clock usage was inefficient through the middle phase, notably burning 393 seconds on turn 5 and 349 seconds on turn 9. This heavy time expenditure resulted in legitimate time trouble by turn 12 (48 seconds remaining), contributing to suboptimal tile sequencing in the final phase.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ADEOTUW` — Medium (3.6%)):** Played `7H (J)OW` (14) vs. Optimal `7H (J)AW` (14). Played 7H (J)OW for 14 points leaving DEOTU, missing the top-scoring line 6H DOW that preserved a superior AETU balance.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>7H (J)AW</code> (14) | Rack: <code>ADEOTUW</code></summary>

  ![Turn 1 Board: 7H (J)AW](../boards/turn-01-7H-JAW.svg)

  </details>

- **Turn 2 (`AEEIITU` — Optimal | Clock: 23:12):** Played `1K (O)UTIE` (18) vs. Optimal `1K (O)UTIE` (18). Played 1K (O)UTIE for 18 points, an optimal continuation given the forced board constraints and weak exchange options.
- **Turn 3 (`ADEEITY` — Small (2.9%)):** Played `L3 AYE` (26) vs. Optimal `5C DEY` (28). Played L3 AYE for 26 points, a small inaccuracy compared to 5C DEY which maintained a cleaner AEIT leave.
- **Turn 4 (`BDEEIMT` — Optimal):** Played `M5 BEDTIME` (70) vs. Optimal `M5 BEDTIME` (70). Played M5 BEDTIME for 70 points, correctly cashing in the bingo to empty the rack.
- **Turn 5 (`EGLNORR` — Small (1.9%) | Clock: 16:39):** Played `8M (T)OR` (9) vs. Optimal `11J ORL(E)` (8). Played 8M (T)OR for 9 points after spending 393 seconds on the clock, yielding a small equity loss relative to 11J ORL(E).
- **Turn 6 (`EGLNRRS` — Suboptimal (0.2%) | Clock: 15:06):** Played `4I GR(AY)` (8) vs. Optimal `4J R(AY)` (6). Played 4I GR(AY) for 8 points, maintaining reasonable board control while retaining four consonants.
- **Turn 7 (`EIKLNRS` — Small (1.2%) | Clock: 14:00):** Played `13I SLINKER*` (0) vs. Optimal `G8 KERN(E)` (19). Played 13I SLINKER* for 0 points, a risky unchallenged phony that stayed on the board and cost significant win equity compared to G8 KERN(E).
- **Turn 8 (`EOOPRWY` — Optimal | Clock: 11:38):** Played `13B YOW` (23) vs. Optimal `13B YOW` (23). Played 13B YOW for 23 points, securing an optimal scoring fit while holding EOPR.
- **Turn 9 (`DEFNOPR` — Optimal | Clock: 5:49):** Played `14A ROPED` (36) vs. Optimal `14A PERNOD` (44). Played 14A ROPED for 36 points after spending 349 seconds, passing up the higher-scoring 14A PERNOD.
- **Turn 10 (`EFGNUUV` — Optimal | Clock: 4:03):** Played `F9 EF` (27) vs. Optimal `10E (O)VEN` (28). Played F9 EF for 27 points in the pre-endgame phase, an optimal placement for shedding awkward letter combinations.
- **Turn 11 (`AGNTUUV` — Optimal):** Played `8A VAUN(T)` (27) vs. Optimal `I9 UT` (7). Played 8A VAUN(T) for 27 points, keeping GTU into the final bag state.
- **Turn 12 (`GITU` — Suboptimal (+2 pts, -2.0 eq) | Clock: 0:48 (Time Trouble)):** Played `L11 TU(N)G` (12) vs. Optimal `G8 GIT` (18). Played L11 TU(N)G for 12 points under time trouble (48 seconds remaining), missing the tighter G8 GIT endgame conversion.
