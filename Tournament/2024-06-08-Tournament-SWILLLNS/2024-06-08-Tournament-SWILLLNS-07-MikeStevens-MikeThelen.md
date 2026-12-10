# Scrabble Game Analysis: Mike Stevens vs. Mike Thelen

- **Final Score:** Mike Stevens 355 – Mike Thelen 476
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 4 | 2.0% | 6/2/1 | 3.20 | 1762 | 3 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (83) | `?ADDGIW` | `7H WADDInG` (78) | `7H WADDInG` (78) | 0.0% | - | 24:06 |
| 4 | MikeThelen | Early (69) | `AAAEIRT` | `6I TIA(R)A` (26, lv `AER`) | `6F RIATA` (30, lv `AE`) | 0.7% | Small | 22:04 |
| 6 | MikeThelen | Early (61) | `AEPRRST` | `10B PRATERS` (75) | `O1 PRATERS` (93) | 11.6% | Large | - |
| 8 | MikeThelen | Middle (49) | `CEENOTV` | `5K C(E)TE` (26, lv `ENOV`) | `D7 OCT(A)VE` (28, lv `EN`) | 3.8% | Medium | - |
| 10 | MikeThelen | Middle (41) | `ENNOPTV` | `C9 P(R)OVEN` (28, lv `NT`) | `C9 P(R)OVEN` (28, lv `NT`) | 0.0% | - | 17:50 |
| 12 | MikeThelen | Middle (33) | `EMNSTYY` | `2J YE` (28, lv `MNSTY`) | `O7 STYMY` (52, lv `EN`) | 2.3% | Small | 16:40 |
| 14 | MikeThelen | Middle (28) | `AHMNSTY` | `1N HM` (39, lv `ANSTY`) | `O7 SHANTY` (61, lv `M`) | 1.1% | Small | - |
| 16 | MikeThelen | Middle (21) | `AGINSTY` | `14E STAYING` (72) | `O7 STYGIAN` (99) | 0.6% | Small | - |
| 18 | MikeThelen | Middle (12) | `EIINORS` | `15F IRES` (43, lv `INO`) | `O7 SENIOR` (34, lv `I`) | 0.0% | - | - |
| 20 | MikeThelen | EarlyPE (4) | `EINNOOU` | `8N ON` (9, lv `EINOU`) | `10J OU(T)` (14, lv `EINNO`) | +7 pts | Small | 7:51 |
| 22 | MikeThelen | Endgame (0) | `EIINOSU` | `12C (V)I(A)` (12) | `10J OU(T)` (14) | +10 pts | Medium | 4:09 |
| 24 | MikeThelen | Endgame (0) | `EINOSU` | `10K U(T)` (4) | `10J OU(T)` (14) | +4 pts | Small | - |
| 26 | MikeThelen | Endgame (0) | `EINOS` | `N10 EOSIN` (30) | `N10 EOSIN` (30) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Mike Stevens 476-355 over 13 tracked turns. The player recorded an estimated ELO of 1762 with a mistake index of 3.20, featuring one large mistake, two medium mistakes, and six small mistakes. Despite claiming the win, the high frequency of inaccurate plays highlights room for precision improvement.

## Key Mistake Patterns & Top Takeaways

1. Prioritize top-scoring board placements over sub-optimal local lines when premium lanes like O1 are available for multi-tile extensions.
2. Calculate endgame point differentials and out-plays rigorously to avoid leaking spread on terminal dump turns.
3. Monitor clock consumption during complex middle-game spots to prevent rushed sub-optimal placements late in the match.

## Clock & Time-Trouble Review

Clock times were recorded throughout the match, dropping to 4:09 by turn 22 without hitting critical time trouble (under 3:00). Heavy clock expenditure occurred around turn 20, where 529 seconds were spent before playing ON.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`?ADDGIW` — Optimal | Clock: 24:06):** Played `7H WADDInG` (78) vs. Optimal `7H WADDInG` (78). Played 7H WADDING for 78 points with an empty leave, securing the highest-equity opening line available.
- **Turn 4 (`AAAEIRT` — Small (0.7%, -1.4 eq) | Clock: 22:04):** Played `6I TIA(R)A` (26) vs. Optimal `6F RIATA` (30). Played 6I TIARA for 26 points, losing 1.39 equity compared to the optimal 6F RIATA scoring 30 with a cleaner AER leave.
- **Turn 6 (`AEPRRST` — Large (11.6%, -26.7 eq)):** Played `10B PRATERS` (75) vs. Optimal `O1 PRATERS` (93). Played 10B PRATERS for 75 points, committing a large mistake by missing the O1 PRATERS line for 93 points and an empty leave.
- **Turn 8 (`CEENOTV` — Medium (3.8%, -7.5 eq)):** Played `5K C(E)TE` (26) vs. Optimal `D7 OCT(A)VE` (28). Played 5K CETE for 26 points, a medium mistake that missed D7 OCTAVE for 28 points and a superior EN leave.
- **Turn 10 (`ENNOPTV` — Optimal | Clock: 17:50):** Played `C9 P(R)OVEN` (28) vs. Optimal `C9 P(R)OVEN` (28). Played C9 PROVEN for 28 points with an NT leave, executing the optimal engine-approved line.
- **Turn 12 (`EMNSTYY` — Small (2.3%, -9.4 eq) | Clock: 16:40):** Played `2J YE` (28) vs. Optimal `O7 STYMY` (52). Played 2J YE for 28 points, a small inaccuracy compared to O7 STYMY for 52 points.
- **Turn 14 (`AHMNSTY` — Small (1.1%, -3.1 eq)):** Played `1N HM` (39) vs. Optimal `O7 SHANTY` (61). Played 1N HM for 39 points, missing the higher-scoring O7 SHANTY for 61 points.
- **Turn 16 (`AGINSTY` — Small (0.6%, -36.1 eq)):** Played `14E STAYING` (72) vs. Optimal `O7 STYGIAN` (99). Played 14E STAYING for 72 points, leaving 27 points on the board compared to O7 STYGIAN or STAYING for 99.
- **Turn 18 (`EIINORS` — Optimal):** Played `15F IRES` (43) vs. Optimal `O7 SENIOR` (34). Played 15F IRES for 43 points, maintaining strong win equity in the pre-endgame phase.
- **Turn 20 (`EINNOOU` — Small (+7 pts, -7.2 eq) | Clock: 7:51):** Played `8N ON` (9) vs. Optimal `10J OU(T)` (14). Played 8N ON for 9 points after burning 529 seconds, missing 10J OUT for 14 points.
- **Turn 22 (`EIINOSU` — Medium (+10 pts) | Clock: 4:09):** Played `12C (V)I(A)` (12) vs. Optimal `10J OU(T)` (14). Played 12C VIA for 12 points in the endgame, registering a medium mistake in spread preservation.
- **Turn 24 (`EINOSU` — Small (+4 pts)):** Played `10K U(T)` (4) vs. Optimal `10J OU(T)` (14). Played 10K UT for 4 points, a small error relative to 10J OUT for 14 points.
- **Turn 26 (`EINOS` — Optimal):** Played `N10 EOSIN` (30) vs. Optimal `N10 EOSIN` (30). Played N10 EOSIN for 30 points, executing the optimal final board clearance.
