# Scrabble Game Analysis: John Karris vs. Mike Thelen

- **Final Score:** John Karris 333 – Mike Thelen 364
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 4 | 3.9% | 4/4/1 | 3.80 | - | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (81) | `?ABDRRX` | `F6 DR(I)B` (11, lv `?ARX`) | `F6 BR(I)ARD` (17, lv `?X`) | 1.3% | Small | 23:31 |
| 2 | MikeThelen | Early (72) | `?AHIRSX` | `D4 HA` (24) | `4D H(O)AX` (28, lv `?IRS`) | 4.0% | Medium | 20:32 |
| 3 | MikeThelen | Early (64) | `?AIRSXY` | `G3 XI` (36, lv `?ARSY`) | `G3 XI` (36, lv `?ARSY`) | 0.0% | - | 19:28 |
| 4 | MikeThelen | Early (58) | `?AARSVY` | `A1 A(J)AR` (36, lv `?SVY`) | `A1 A(J)iVA` (54, lv `RSY`) | 0.0% | - | - |
| 5 | MikeThelen | Early (52) | `?GHRSVY` | `1C SH` (28, lv `?GRVY`) | `B1 Y(A)H` (20, lv `?GRSV`) | 1.0% | Small | 14:31 |
| 6 | MikeThelen | Middle (46) | `?CGNRVY` | `12D (E)NVY` (10) | `10C V(A)C` (8, lv `?GNRY`) | 3.4% | Medium | - |
| 7 | MikeThelen | Middle (43) | `?CCGORZ` | `10B CZ(A)R` (21, lv `?CGO`) | `10B ZO(A)` (32, lv `?CCGR`) | 2.3% | Small | - |
| 8 | MikeThelen | Middle (37) | `?CGIMOQ` | `B10 (C)OMIC` (22, lv `?GQ`) | `4J MOG` (21, lv `?CIQ`) | 5.0% | Medium | 9:43 |
| 9 | MikeThelen | Middle (30) | `?EGLOQS` | `13A Q(I)` (11, lv `?EGLOS`) | `13A Q(I)S` (24, lv `?EGLO`) | 2.6% | Small | 8:34 |
| 10 | MikeThelen | Middle (24) | `?EGGLOS` | `11G bOGGLES` (70) | `I8 SLOGGEd` (70) | 5.5% | Medium | - |
| 11 | MikeThelen | Middle (11) | `ADEOPRU` | `14I POURED` (26, lv `A`) | `K8 POU(L)ARDE` (61) | 25.9% | Large | 4:02 |
| 12 | MikeThelen | Endgame (0) | `ADGISUW` | `N4 DAW` (33, lv `GISU`) | `15M WAG` (29, lv `DISU`) | 0.0% | - | - |
| 13 | MikeThelen | Endgame (0) | `GISU` | `A13 (QI)S` (36, lv `GIU`) | `A13 (QI)S` (36, lv `GIU`) | 0.0% | - | ⏱️ 1:56 |

---

## High-Level Summary

Mike Thelen defeated John Karris 364-333 in a game characterized by 4 medium mistakes, 1 large mistake, and an average win probability loss of 3.92%. Despite securing the win, the execution featured multiple strategic inaccuracies in tile management and board utilization. A severe error on turn 11 missed a heavy scoring opportunity, illustrating persistent calculation lapses in complex midgame phases.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal bingo layouts and placement options over sub-optimal scoring lines when holding clean distribution or blank-containing racks.
2. Manage time allocation more evenly across midgame turns to prevent severe calculation errors during critical board transitions.
3. Maintain rigorous tracking of residual bag tiles to ensure precise rack management and endgame out calculations.

## Clock & Time-Trouble Review

Clock usage showed heavy consumption in the midgame, including 297 seconds on turn 5 and 288 seconds on turn 8. This time burn contributed to time trouble by turn 13, where 116 seconds remained on the clock.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`?ABDRRX` — Small (1.3%, -3.0 eq) | Clock: 23:31):** Played `F6 DR(I)B` (11) vs. Optimal `F6 BR(I)ARD` (17). Played F6 DR(I)B for 11 points instead of F6 BR(I)ARD for 17, missing better board extension and tile development.
- **Turn 2 (`?AHIRSX` — Medium (4.0%) | Clock: 20:32):** Played `D4 HA` (24) vs. Optimal `4D H(O)AX` (28). Played D4 HA for 24 points, missing the superior 4D H(O)AX which maintained better board structure and leave quality.
- **Turn 3 (`?AIRSXY` — Optimal | Clock: 19:28):** Played `G3 XI` (36) vs. Optimal `G3 XI` (36). Played G3 XI for 36 points, executing the optimal line to leverage the blank and preserve a functional scoring leave.
- **Turn 4 (`?AARSVY` — Optimal):** Played `A1 A(J)AR` (36) vs. Optimal `A1 A(J)iVA` (54). Played A1 A(J)AR for 36 points, opting for safety over the higher-scoring A1 A(J)iVA line.
- **Turn 5 (`?GHRSVY` — Small (1.0%, -2.3 eq) | Clock: 14:31):** Played `1C SH` (28) vs. Optimal `B1 Y(A)H` (20). Played 1C SH for 28 points after spending nearly five minutes on the clock, missing more flexible defensive placements.
- **Turn 6 (`?CGNRVY` — Medium (3.4%)):** Played `12D (E)NVY` (10) vs. Optimal `10C V(A)C` (8). Played 12D (E)NVY for 10 points, failing to find the tighter 10C V(A)C play which mitigated vowel-consonant imbalance.
- **Turn 7 (`?CCGORZ` — Small (2.3%, -2.1 eq)):** Played `10B CZ(A)R` (21) vs. Optimal `10B ZO(A)` (32). Played 10B CZ(A)R for 21 points instead of 10B ZO(A) for 32, leaving heavy duplicate C tiles unaddressed.
- **Turn 8 (`?CGIMOQ` — Medium (5.0%, -11.1 eq) | Clock: 9:43):** Played `B10 (C)OMIC` (22) vs. Optimal `4J MOG` (21). Played B10 (C)OMIC for 22 points after another heavy time expenditure, missing the defensive 4J MOG option.
- **Turn 9 (`?EGLOQS` — Small (2.6%, -8.8 eq) | Clock: 8:34):** Played `13A Q(I)` (11) vs. Optimal `13A Q(I)S` (24). Played 13A Q(I) for 11 points, failing to extend with 13A Q(I)S to secure optimal board position and score.
- **Turn 10 (`?EGGLOS` — Medium (5.5%)):** Played `11G bOGGLES` (70) vs. Optimal `I8 SLOGGEd` (70). Played 11G bOGGLES for 70 points, missing the cleaner hook configuration offered by I8 SLOGGEd.
- **Turn 11 (`ADEOPRU` — Large (25.9%, -36.7 eq) | Clock: 4:02):** Played `14I POURED` (26) vs. Optimal `K8 POU(L)ARDE` (61). Played 14I POURED for 26 points, committing a large mistake by completely missing K8 POU(L)ARDE for 61 points.
- **Turn 12 (`ADGISUW` — Optimal):** Played `N4 DAW` (33) vs. Optimal `15M WAG` (29). Played N4 DAW for 33 points in the endgame, securing a safe score while transitioning cleanly into the final draw.
- **Turn 13 (`GISU` — Optimal | Clock: 1:56 (Time Trouble)):** Played `A13 (QI)S` (36) vs. Optimal `A13 (QI)S` (36). Played A13 (QI)S for 36 points under time trouble, executing the forced optimal endgame maneuver.
