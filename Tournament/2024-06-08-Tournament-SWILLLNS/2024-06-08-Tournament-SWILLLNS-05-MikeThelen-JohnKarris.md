# Scrabble Game Analysis: Mike Thelen vs. John Karris

- **Final Score:** Mike Thelen 657 – John Karris 327
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 5 | 0.0% | 6/2/0 | 2.20 | 1912 | 5 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ACIKOOR` | `8D KAROO` (28, lv `CI`) | `8D KAROO` (28, lv `CI`) | 0.0% | - | - |
| 3 | MikeThelen | Early (77) | `?ACEIPW` | `D5 WIC(K)APEs` (86) | `D5 WIC(K)APEs` (86) | 0.0% | - | 23:36 |
| 5 | MikeThelen | Early (66) | `AAIORTV` | `A8 AVI(G)ATOR` (167) | `A8 AVI(G)ATOR` (167) | 0.0% | - | 22:00 |
| 7 | MikeThelen | Early (59) | `ADEINRY` | `B13 AY` (22, lv `DEINR`) | `9F (O)Y` (18, lv `ADEINR`) | 0.1% | Small | 18:32 |
| 9 | MikeThelen | Early (52) | `?ADEINR` | `I8 sANDIER` (68) | `15A (R)EoRDAIN` (83) | 0.0% | Medium | - |
| 11 | MikeThelen | Middle (38) | `FHILRTT` | `O6 LIFT(E)R` (27, lv `HT`) | `O8 TH(E)FT` (36, lv `ILR`) | 0.0% | Small | 12:16 |
| 13 | MikeThelen | Middle (30) | `DEHILTT` | `9K HIT` (17, lv `DELT`) | `M9 H(I)LTED` (28, lv `IT`) | 0.0% | Small | 10:12 |
| 15 | MikeThelen | Middle (24) | `DDEEELT` | `B2 DELETED` (75) | `B2 DELETED` (75) | 0.0% | - | 8:58 |
| 17 | MikeThelen | Middle (17) | `BEEGHMW` | `A1 HEW` (35, lv `BEGM`) | `L7 WH(IN)GE` (34, lv `BEM`) | 0.0% | Small | 7:42 |
| 19 | MikeThelen | Middle (12) | `ABEGMOS` | `L8 B(IN)GO` (22, lv `AEMS`) | `K5 OBEA(HI)SM` (60, lv `G`) | 0.0% | Medium | 5:10 |
| 21 | MikeThelen | EarlyPE (6) | `AAEIMNS` | `2E ANEMIAS` (67) | `2E AMNESIA` (71) | +3 pts | Small | 3:13 |
| 23 | MikeThelen | Endgame (0) | `GLMNOU` | `5I NO(E)L` (4) | `J5 NUG` (12) | +4 pts | Small | - |
| 25 | MikeThelen | Endgame (0) | `GMU` | `1G MUG` (37) | `1G MUG` (37) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen secured a decisive 657-327 victory against John Karris in a NWL23 match. The engine analysis recorded an estimated ELO of 1912 with an accuracy profile featuring two medium and six small mistakes across 13 turns. Despite the lopsided final score, several sub-optimal rack managements and scoring omissions occurred during the middle game phase.

## Key Mistake Patterns & Top Takeaways

1. Prioritize deep board searches for high-scoring anagrams and positional hooks, such as spotting 15A REORDAIN over I8 SANDIER on turn 9.
2. Maintain strict endgame tile tracking and count values to maximize out-play potential, ensuring optimal endgame lineouts like J5 NUG over 5I NOEL on turn 23.
3. Evaluate scoring versus leave retention carefully on low-point consonant dumps to prevent unnecessary equity loss in closed board states.

## Clock & Time-Trouble Review

Clock management remained steady throughout the match, with remaining time dropping from 23:36 on turn 3 down to 3:13 by turn 21. No moves were executed under strict time trouble (<= 3:00 remaining), though several turns consumed substantial clock time without avoiding minor inaccuracies.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ACIKOOR` — Optimal):** Played `8D KAROO` (28) vs. Optimal `8D KAROO` (28). Played 8D KAROO for 28 points, leaving CI. This solid opening balances the vowel-consonant structure reasonably well while contesting central board space.
- **Turn 3 (`?ACEIPW` — Optimal | Clock: 23:36):** Played `D5 WIC(K)APEs` (86) vs. Optimal `D5 WIC(K)APEs` (86). Played D5 WICKAPEs for 86 points with an empty leave. This blank placement capitalizes on the available scoring opportunity cleanly.
- **Turn 5 (`AAIORTV` — Optimal | Clock: 22:00):** Played `A8 AVI(G)ATOR` (167) vs. Optimal `A8 AVI(G)ATOR` (167). Played A8 AVIHATOR for 167 points, clearing the rack entirely. This massive conversion maximizes both score and board dominance.
- **Turn 7 (`ADEINRY` — Small (0.1%, -6.6 eq) | Clock: 18:32):** Played `B13 AY` (22) vs. Optimal `9F (O)Y` (18). Played B13 AY for 22 points, leaving DEINR, which registers as a small mistake. The engine preferred 9F OY for 18 points to preserve better flexibility.
- **Turn 9 (`?ADEINR` — Medium (0.0%, -18.3 eq)):** Played `I8 sANDIER` (68) vs. Optimal `15A (R)EoRDAIN` (83). Played I8 SANDIER for 68 points, classified as a medium mistake. Missing 15A REORDAIN for 83 points left significant equity on the board.
- **Turn 11 (`FHILRTT` — Small (0.0%, -8.1 eq) | Clock: 12:16):** Played `O6 LIFT(E)R` (27) vs. Optimal `O8 TH(E)FT` (36). Played O6 LIFTER for 27 points, leaving nothing, marked as a small mistake. The superior line was O8 THEFT for 36 points.
- **Turn 13 (`DEHILTT` — Small (0.0%, -11.5 eq) | Clock: 10:12):** Played `9K HIT` (17) vs. Optimal `M9 H(I)LTED` (28). Played 9K HIT for 17 points, leaving DEHLTT, noted as a small mistake. M9 HILTED for 28 points offered a stronger point-and-leave combination.
- **Turn 15 (`DDEEELT` — Optimal | Clock: 8:58):** Played `B2 DELETED` (75) vs. Optimal `B2 DELETED` (75). Played B2 DELETED for 75 points, emptying the rack. This optimal play converts the triple-E and double-D holding efficiently.
- **Turn 17 (`BEEGHMW` — Small (0.0%, -7.9 eq) | Clock: 7:42):** Played `A1 HEW` (35) vs. Optimal `L7 WH(IN)GE` (34). Played A1 HEW for 35 points, leaving BEGM, rated a small mistake. L7 WHINGE for 34 points maintained superior tactical flexibility.
- **Turn 19 (`ABEGMOS` — Medium (0.0%, -18.8 eq) | Clock: 5:10):** Played `L8 B(IN)GO` (22) vs. Optimal `K5 OBEA(HI)SM` (60). Played L8 BINGO for 22 points, leaving AEMS, which counts as a medium mistake. K5 OBEAHISM for 60 points was the clear tactical maximization.
- **Turn 21 (`AAEIMNS` — Small (+3 pts, -2.6 eq) | Clock: 3:13):** Played `2E ANEMIAS` (67) vs. Optimal `2E AMNESIA` (71). Played 2E ANEMIAS for 67 points with an empty leave, a small mistake compared to the optimal 2E AMNESIA for 71 points.
- **Turn 23 (`GLMNOU` — Small (+4 pts)):** Played `5I NO(E)L` (4) vs. Optimal `J5 NUG` (12). Played 5I NOEL for 4 points, leaving GLMU, rated a small mistake. J5 NUG for 12 points was the correct endgame conversion.
- **Turn 25 (`GMU` — Optimal):** Played `1G MUG` (37) vs. Optimal `1G MUG` (37). Played 1G MUG for 37 points, successfully closing out the game. This optimal endgame play secured the final points cleanly.
