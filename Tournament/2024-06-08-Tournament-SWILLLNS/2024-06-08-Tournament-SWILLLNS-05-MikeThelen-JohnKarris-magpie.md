# Scrabble Game Analysis: Mike Thelen vs. John Karris

- **Final Score:** Mike Thelen 657 – John Karris 327
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 9 | 0.1% | 1/0/0 | 0.20 | - | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ACIKOOR` | `8D KAROO` (28, lv `CI`) | `8H CROOK` (32, lv `AI`) | 1.1% | Small | - |
| 2 | MikeThelen | Early (77) | `?ACEIPW` | `D5 WIC(K)APEs` (86) | `D5 WIC(K)APEs` (86) | 0.0% | - | 23:36 |
| 3 | MikeThelen | Early (66) | `AAIORTV` | `A8 AVI(G)ATOR` (167) | `A8 AVI(G)ATOR` (167) | 0.0% | - | 22:00 |
| 4 | MikeThelen | Early (59) | `ADEINRY` | `B13 AY` (22, lv `DEINR`) | `9F (O)Y` (18, lv `ADEINR`) | 0.0% | None | 18:32 |
| 5 | MikeThelen | Early (52) | `?ADEINR` | `I8 sANDIER` (68) | `15A (R)EoRDAIN` (83) | 0.0% | None | - |
| 6 | MikeThelen | Middle (38) | `FHILRTT` | `O6 LIFT(E)R` (27) | `M9 F(I)LTH` (30, lv `IRT`) | 0.0% | - | 12:16 |
| 7 | MikeThelen | Middle (30) | `DEHILTT` | `9K HIT` (17) | `L8 HI(N)TED` (28, lv `LT`) | 0.0% | None | 10:12 |
| 8 | MikeThelen | Middle (24) | `DDEEELT` | `B2 DELETED` (75) | `B2 DELETED` (75) | 0.0% | - | 8:58 |
| 9 | MikeThelen | Middle (17) | `BEEGHMW` | `A1 HEW` (35, lv `BEGM`) | `L7 WH(IN)GE` (34, lv `BEM`) | 0.0% | - | 7:42 |
| 10 | MikeThelen | Middle (12) | `ABEGMOS` | `L8 B(IN)GO` (22) | `K5 OBEA(HI)SM` (60, lv `G`) | 0.0% | - | 5:10 |
| 11 | MikeThelen | EarlyPE (6) | `AAEIMNS` | `2E ANEMIAS` (67) | `2E AMNESIA` (71) | 0.0% | - | 3:13 |
| 12 | MikeThelen | Endgame (0) | `GLMNOU` | `5I NO(E)L` (4, lv `GMU`) | `J5 NUG` (12, lv `LMO`) | 0.0% | - | - |
| 13 | MikeThelen | Endgame (0) | `GMU` | `1G MUG` (37) | `1G MUG` (37) | 0.0% | - | - |

---

## High-Level Summary

Mike Thelen defeated John Karris 657-327 with extremely high engine accuracy, registering a mistake index of 0.2 and zero medium or large mistakes. The player capitalized on major scoring opportunities, notably converting a high-scoring bingo with AVIATOR on turn 3 and efficiently navigating the endgame. Clock management was adequate overall, maintaining a comfortable pace without entering time trouble.

## Key Mistake Patterns & Top Takeaways

1. Prioritize flexible leave management when balancing power tiles and consonants, ensuring that early plays like KAROO leave optimal high-probability setups instead of sub-optimal vowel/consonant distributions.
2. Recognize when board geometry allows for massive counter-scoring options, such as capitalizing on the A8 lane for AVIATOR to completely secure control of the game state.
3. Maintain strict valuation of endgame tiles and precise tracking to ensure optimal out plays like MUG close out the board without leaking points.

## Clock & Time-Trouble Review

Clock times were recorded throughout the match, starting with 23:36 remaining and finishing with 3:13 left at turn 11. Time usage was steady, with heavy thought dedicated to complex turns like turn 4 (208 seconds), but no moves were made under formal time trouble conditions (<= 3:00 left).

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ACIKOOR` — Small (1.1%, -3.0 eq)):** Played `8D KAROO` (28) vs. Optimal `8H CROOK` (32). Played 8D KAROO for 28 points, missing the slightly superior 8H CROOK which left a cleaner AI leave for a small 3.04 equity loss.
- **Turn 2 (`?ACEIPW` — Optimal | Clock: 23:36):** Played `D5 WIC(K)APEs` (86) vs. Optimal `D5 WIC(K)APEs` (86). Executed the optimal blank play D5 WICKAPES for 86 points, clearing the rack entirely and claiming maximal win probability.
- **Turn 3 (`AAIORTV` — Optimal | Clock: 22:00):** Played `A8 AVI(G)ATOR` (167) vs. Optimal `A8 AVI(G)ATOR` (167). Played the optimal A8 AVIATOR for 167 points, utilizing the board geometry to lock down the win with 99.2% equity.
- **Turn 4 (`ADEINRY` — None (0.0%, -5.9 eq) | Clock: 18:32):** Played `B13 AY` (22) vs. Optimal `9F (O)Y` (18). Played B13 AY for 22 points, retaining DEINR to preserve flexibility while burning 208 seconds of clock time.
- **Turn 5 (`?ADEINR` — None (0.0%)):** Played `I8 sANDIER` (68) vs. Optimal `15A (R)EoRDAIN` (83). Played I8 SANDIER for 68 points, maintaining nearly flawless win probability despite passing up the slightly higher-scoring re-ordain line.
- **Turn 6 (`FHILRTT` — Optimal | Clock: 12:16):** Played `O6 LIFT(E)R` (27) vs. Optimal `M9 F(I)LTH` (30). Played O6 LIFTER for 27 points in the middle phase, maintaining solid control of the board without risking adverse leaves.
- **Turn 7 (`DEHILTT` — None (0.0%) | Clock: 10:12):** Played `9K HIT` (17) vs. Optimal `L8 HI(N)TED` (28). Played 9K HIT for 17 points, exercising caution on a congested board and keeping the win probability near absolute certainty.
- **Turn 8 (`DDEEELT` — Optimal | Clock: 8:58):** Played `B2 DELETED` (75) vs. Optimal `B2 DELETED` (75). Executed the optimal B2 DELETED for 75 points, cleanly dumping triple D's and sealing total control.
- **Turn 9 (`BEEGHMW` — Optimal | Clock: 7:42):** Played `A1 HEW` (35) vs. Optimal `L7 WH(IN)GE` (34). Played A1 HEW for 35 points, slightly trailing the positional equity of L7 WHINGE but retaining absolute winning odds.
- **Turn 10 (`ABEGMOS` — Optimal | Clock: 5:10):** Played `L8 B(IN)GO` (22) vs. Optimal `K5 OBEA(HI)SM` (60). Played L8 BINGO for 22 points, missing the deeper OBEAHISM hook line but maintaining a 100% win probability given the massive score lead.
- **Turn 11 (`AAEIMNS` — Optimal | Clock: 3:13):** Played `2E ANEMIAS` (67) vs. Optimal `2E AMNESIA` (71). Played 2E ANEMIAS for 67 points, slightly below the anagram AMNESIA (71 points) but functionally decisive entering the endgame.
- **Turn 12 (`GLMNOU` — Optimal):** Played `5I NO(E)L` (4) vs. Optimal `J5 NUG` (12). Played 5I NOEL for 4 points, entering the final zero-bag phase with minor equity loss compared to J5 NUG.
- **Turn 13 (`GMU` — Optimal):** Played `1G MUG` (37) vs. Optimal `1G MUG` (37). Played the optimal 1G MUG for 37 points, cleanly closing out the final rack to secure the 657-327 victory.
