# Scrabble Game Analysis: John Karris vs. Mike Thelen

- **Final Score:** John Karris 333 – Mike Thelen 364
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 3 | 7.3% | 3/3/4 | 6.10 | 1412 | 3 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (81) | `?ABDRRX` | `F6 DR(I)B` (11, lv `?ARX`) | `F7 B(I)RD` (11, lv `?ARX`) | 0.3% | Small | 23:31 |
| 4 | MikeThelen | Early (72) | `?AHIRSX` | `D4 HA` (24, lv `?IRSX`) | `4D H(O)X` (26, lv `?AIRS`) | 4.9% | Medium | 20:32 |
| 6 | MikeThelen | Early (64) | `?AIRSXY` | `G3 XI` (36, lv `?ARSY`) | `G3 XI` (36, lv `?ARSY`) | 0.0% | - | 19:28 |
| 8 | MikeThelen | Early (58) | `?AARSVY` | `A1 A(J)AR` (36, lv `?SVY`) | `A1 A(J)AR` (36, lv `?SVY`) | 0.0% | - | - |
| 10 | MikeThelen | Early (52) | `?GHRSVY` | `1C SH` (28, lv `?GRVY`) | `B1 R(A)V` (14, lv `?GHSY`) | 1.2% | Small | 14:31 |
| 12 | MikeThelen | Middle (46) | `?CGNRVY` | `12D (E)NVY` (10, lv `?CGR`) | `12C V(E)RGeNCY` (67) | 16.9% | Large | - |
| 14 | MikeThelen | Middle (43) | `?CCGORZ` | `10B CZ(A)R` (21, lv `?CGO`) | `6H (E)CCO` (14, lv `?GRZ`) | 1.5% | Small | - |
| 16 | MikeThelen | Middle (37) | `?CGIMOQ` | `B10 (C)OMIC` (22, lv `?GQ`) | `11G OGMIC` (25, lv `?Q`) | 15.2% | Large | 9:43 |
| 18 | MikeThelen | Middle (30) | `?EGLOQS` | `13A Q(I)` (11, lv `?EGLOS`) | `15A SEGOL` (33, lv `?Q`) | 4.4% | Medium | 8:34 |
| 20 | MikeThelen | Middle (24) | `?EGGLOS` | `11G bOGGLES` (70) | `15D ShOGGLE` (83) | 7.5% | Large | - |
| 22 | MikeThelen | Middle (11) | `ADEOPRU` | `14I POURED` (26, lv `A`) | `K8 POU(L)ARDE` (61) | 28.4% | Large | 4:02 |
| 24 | MikeThelen | Endgame (0) | `ADGISUW` | `N4 DAW` (33) | `A13 (QI)S` (36) | +15 pts | Medium | - |
| 26 | MikeThelen | Endgame (0) | `GISU` | `A13 (QI)S` (36) | `A13 (QI)S` (36) | 0.0% | - | ⏱️ 1:56 |

---

## High-Level Summary

MikeThelen defeated John Karris 364 to 333, but the engine analysis reveals a heavy concentration of inaccuracies with four large mistakes, three medium mistakes, and an estimated ELO of 1412. Despite holding a winning final margin, the player routinely missed high-scoring optimal lines and capitalization opportunities throughout the middle game and pre-endgame. Precision in board geometry and endgame tile tracking requires immediate attention to avoid severe equity losses in future matches.

## Key Mistake Patterns & Top Takeaways

1. Prioritize deep board visualization for high-scoring extensions; missing plays like VERGENCY and POU(L)ARDE surrendered massive equity swings.
2. Manage pre-endgame transition phases carefully by evaluating full-rack dumps and bingo potential rather than settling for low-scoring defensive drops.
3. Monitor clock usage more efficiently during complex middle-game positions to prevent late-game rush decisions and maintain move accuracy.

## Clock & Time-Trouble Review

Clock management showed steady depletion over the course of the match, culminating in time trouble (under 3 minutes remaining) by turn 26. While the earlier turns avoided strict time trouble thresholds, heavy time expenditure on complex turns like turn 10 and 22 contributed to subsequent conversion errors.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`?ABDRRX` — Small (0.3%, -0.7 eq) | Clock: 23:31):** Played `F6 DR(I)B` (11) vs. Optimal `F7 B(I)RD` (11). Played F6 DR(I)B for 11 points, a small inaccuracy compared to F7 B(I)RD which preserves a better leave for the upcoming board state.
- **Turn 4 (`?AHIRSX` — Medium (4.9%, -10.3 eq) | Clock: 20:32):** Played `D4 HA` (24) vs. Optimal `4D H(O)X` (26). Played D4 HA for 24 points after spending nearly three minutes, missing the higher-scoring and structurally superior 4D H(O)X.
- **Turn 6 (`?AIRSXY` — Optimal | Clock: 19:28):** Played `G3 XI` (36) vs. Optimal `G3 XI` (36). Executed the optimal play G3 XI for 36 points, maintaining strong board control and an active scoring trajectory.
- **Turn 8 (`?AARSVY` — Optimal):** Played `A1 A(J)AR` (36) vs. Optimal `A1 A(J)AR` (36). Played A1 A(J)AR for 36 points, matching the engine's top evaluation while keeping a balanced leave.
- **Turn 10 (`?GHRSVY` — Small (1.2%, -2.1 eq) | Clock: 14:31):** Played `1C SH` (28) vs. Optimal `B1 R(A)V` (14). Played 1C SH for 28 points after spending nearly five minutes, a minor inaccuracy that yielded slight equity compared to B1 R(A)V.
- **Turn 12 (`?CGNRVY` — Large (16.9%, -31.0 eq)):** Played `12D (E)NVY` (10) vs. Optimal `12C V(E)RGeNCY` (67). Played 12D (E)NVY for 10 points, a large mistake that missed the much more productive V(E)RGeNCY bingo for 67 points.
- **Turn 14 (`?CCGORZ` — Small (1.5%, -3.4 eq)):** Played `10B CZ(A)R` (21) vs. Optimal `6H (E)CCO` (14). Played 10B CZ(A)R for 21 points, representing a minor drop in equity compared to quieter positional alternatives like (E)CCO.
- **Turn 16 (`?CGIMOQ` — Large (15.2%, -25.5 eq) | Clock: 9:43):** Played `B10 (C)OMIC` (22) vs. Optimal `11G OGMIC` (25). Played B10 (C)OMIC for 22 points, a large error that missed 11G OGMIC while burning significant clock time.
- **Turn 18 (`?EGLOQS` — Medium (4.4%, -6.0 eq) | Clock: 8:34):** Played `13A Q(I)` (11) vs. Optimal `15A SEGOL` (33). Played 13A Q(I) for 11 points, a medium mistake that failed to capitalize on the higher equity and scoring of 15A SEGOL.
- **Turn 20 (`?EGGLOS` — Large (7.5%, -12.8 eq)):** Played `11G bOGGLES` (70) vs. Optimal `15D ShOGGLE` (83). Played 11G bOGGLES for 70 points, a large error that missed the top-scoring 15D ShOGGLE for 83 points.
- **Turn 22 (`ADEOPRU` — Large (28.4%, -43.6 eq) | Clock: 4:02):** Played `14I POURED` (26) vs. Optimal `K8 POU(L)ARDE` (61). Played 14I POURED for 26 points, a severe large mistake in the pre-endgame that completely overlooked POU(L)ARDE for 61 points.
- **Turn 24 (`ADGISUW` — Medium (+15 pts)):** Played `N4 DAW` (33) vs. Optimal `A13 (QI)S` (36). Played N4 DAW for 33 points in the endgame, resulting in a medium spread loss by failing to prioritize tighter defensive or scoring sequences.
- **Turn 26 (`GISU` — Optimal | Clock: 1:56 (Time Trouble)):** Played `A13 (QI)S` (36) vs. Optimal `A13 (QI)S` (36). Executed the optimal endgame play A13 (QI)S for 36 points while operating under time trouble with under two minutes remaining.
