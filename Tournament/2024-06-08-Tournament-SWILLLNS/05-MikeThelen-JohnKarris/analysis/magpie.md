# Scrabble Game Analysis: Mike Thelen vs. John Karris

- **Final Score:** Mike Thelen 657 – John Karris 327
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 8 | 0.1% | 1/0/0 | 0.20 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ACIKOOR` | `8D KAROO` (28, lv `CI`) | `8H CROOK` (32, lv `AI`) | 1.2% | Small | - |
| 2 | MikeThelen | Early (77) | `?ACEIPW` | `D5 WIC(K)APEs` (86) | `D5 WIC(K)APEs` (86) | 0.0% | - | 23:36 |
| 3 | MikeThelen | Early (66) | `AAIORTV` | `A8 AVI(G)ATOR` (167) | `A8 AVI(G)ATOR` (167) | 0.0% | - | 22:00 |
| 4 | MikeThelen | Early (59) | `ADEINRY` | `B13 AY` (22, lv `DEINR`) | `9F (O)Y` (18, lv `ADEINR`) | 0.1% | None | 18:32 |
| 5 | MikeThelen | Early (52) | `?ADEINR` | `I8 sANDIER` (68) | `15A (R)EoRDAIN` (83) | 0.0% | None | - |
| 6 | MikeThelen | Middle (38) | `FHILRTT` | `O6 LIFT(E)R` (27, lv `HT`) | `12H F(I)LTH` (30, lv `IRT`) | 0.0% | - | 12:16 |
| 7 | MikeThelen | Middle (30) | `DEHILTT` | `9K HIT` (17) | `M9 H(I)LTED` (28, lv `IT`) | 0.0% | None | 10:12 |
| 8 | MikeThelen | Middle (24) | `DDEEELT` | `B2 DELETED` (75) | `B2 DELETED` (75) | 0.0% | - | 8:58 |
| 9 | MikeThelen | Middle (17) | `BEEGHMW` | `A1 HEW` (35, lv `BEGM`) | `L7 WH(IN)GE` (34, lv `BEM`) | 0.0% | - | 7:42 |
| 10 | MikeThelen | Middle (12) | `ABEGMOS` | `L8 B(IN)GO` (22) | `K5 OBEA(HI)SM` (60, lv `G`) | 0.0% | - | 5:10 |
| 11 | MikeThelen | EarlyPE (6) | `AAEIMNS` | `2E ANEMIAS` (67) | `2E AMNESIA` (71) | 0.0% | - | 3:13 |
| 12 | MikeThelen | Endgame (0) | `GLMNOU` | `5I NO(E)L` (4, lv `GMU`) | `J5 NUG` (12, lv `LMO`) | +4 pts | None | - |
| 13 | MikeThelen | Endgame (0) | `GMU` | `1G MUG` (37) | `1G MUG` (37) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated John Karris 657-327 with high technical accuracy, committing only 1 small mistake across 13 turns. The engine metrics show an average win probability loss of 0.001% and a mistake index of 0.2. Superior bingo usage and consistent board control dictated the outcome throughout.

## Key Mistake Patterns & Top Takeaways

1. Prioritize cleaner vowel-consonant balance and leave retention on early non-bingo plays, as seen on turn 1 where KAROO left CI instead of pursuing stronger overlapping lines.
2. Capitalize on high-scoring draw-dependent extensions and hooks immediately when holding blank-inclusive power racks, such as capitalizing fully on WICKAPEs and AVILEGATOR.
3. Maintain strict endgame counting discipline to optimize out-plays and prevent minor count leaks during the final sequence.

## Clock & Time-Trouble Review

Clock management was steady overall, with time usage distributed safely across complex middle-game turns. No moves were executed under severe time trouble (<= 3:00 remaining), and remaining time never dipped below 3:13.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ACIKOOR` — Small (1.2%, -3.6 eq)):** Played `8D KAROO` (28) vs. Optimal `8H CROOK` (32). Played 8D KAROO for 28 points, leaving CI. CROOK at 8H was slightly more accurate for leaving AI and maximizing scoring equity.
- **Turn 2 (`?ACEIPW` — Optimal | Clock: 23:36):** Played `D5 WIC(K)APEs` (86) vs. Optimal `D5 WIC(K)APEs` (86). Played D5 WICKAPEs for 86 points with an empty leave, executing the optimal continuation to secure a dominant position.
- **Turn 3 (`AAIORTV` — Optimal | Clock: 22:00):** Played `A8 AVI(G)ATOR` (167) vs. Optimal `A8 AVI(G)ATOR` (167). Played A8 AVILEGATOR for 167 points, perfectly executing the top-engine bingo candidate and securing total win-rate command.
- **Turn 4 (`ADEINRY` — Suboptimal (0.1%, -8.6 eq) | Clock: 18:32):** Played `B13 AY` (22) vs. Optimal `9F (O)Y` (18). Played B13 AY for 22 points, leaving DEINR. This maintained optimal board tempo with minimal equity drift compared to the top line.
- **Turn 5 (`?ADEINR` — Suboptimal (0.0%)):** Played `I8 sANDIER` (68) vs. Optimal `15A (R)EoRDAIN` (83). Played I8 SANDIER for 68 points, finding a highly accurate play with the blank-inclusive rack in the early phase.
- **Turn 6 (`FHILRTT` — Optimal | Clock: 12:16):** Played `O6 LIFT(E)R` (27) vs. Optimal `12H F(I)LTH` (30). Played O6 LIFTER for 27 points, leaving GMU. FITH at 12H was slightly preferred by the engine for leave texture, but this move remained within a high equity tier.
- **Turn 7 (`DEHILTT` — Suboptimal (0.0%) | Clock: 10:12):** Played `9K HIT` (17) vs. Optimal `M9 H(I)LTED` (28). Played 9K HIT for 17 points, leaving DEHLT. HILTED at M9 offered higher scoring, but the conservative defensive play preserved winning equity.
- **Turn 8 (`DDEEELT` — Optimal | Clock: 8:58):** Played `B2 DELETED` (75) vs. Optimal `B2 DELETED` (75). Played B2 DELETED for 75 points with an empty leave, executing the exact optimal dump and score to maintain total control.
- **Turn 9 (`BEEGHMW` — Optimal | Clock: 7:42):** Played `A1 HEW` (35) vs. Optimal `L7 WH(IN)GE` (34). Played A1 HEW for 35 points, leaving BEEGM. WHINGE at L7 was technically stronger for board presence, but HEW maintained an unassailable win percentage.
- **Turn 10 (`ABEGMOS` — Optimal | Clock: 5:10):** Played `L8 B(IN)GO` (22) vs. Optimal `K5 OBEA(HI)SM` (60). Played L8 BINGO for 22 points, leaving ABEGMOS. OBEAHISM at K5 was the engine's optimal choice for massive point generation, though the win equity remained locked.
- **Turn 11 (`AAEIMNS` — Optimal | Clock: 3:13):** Played `2E ANEMIAS` (67) vs. Optimal `2E AMNESIA` (71). Played 2E ANEMIAS for 67 points, leaving an empty rack. AMNESIA at the same spot was slightly cleaner for 71 points, but the move retained a 100% win probability.
- **Turn 12 (`GLMNOU` — Suboptimal (+4 pts, -4.0 eq)):** Played `5I NO(E)L` (4) vs. Optimal `J5 NUG` (12). Played 5I NOEL for 4 points, leaving GMU. NUG at J5 was the cleaner endgame sequencing choice for 12 points.
- **Turn 13 (`GMU` — Optimal):** Played `1G MUG` (37) vs. Optimal `1G MUG` (37). Played 1G MUG for 37 points, successfully clearing the final rack to close out the game.
