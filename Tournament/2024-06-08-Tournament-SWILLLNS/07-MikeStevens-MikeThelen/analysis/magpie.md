# Scrabble Game Analysis: Mike Stevens vs. Mike Thelen

- **Final Score:** Mike Stevens 355 – Mike Thelen 476
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 5 | 1.6% | 3/2/1 | 2.60 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (83) | `?ADDGIW` | `7H WADDInG` (78) | `7H WADDInG` (78) | 0.0% | - | 24:06 |
| 2 | MikeThelen | Early (69) | `AAAEIRT` | `6I TIA(R)A` (26, lv `AER`) | `6F RIATA` (30, lv `AE`) | 1.4% | Small | 22:04 |
| 3 | MikeThelen | Early (61) | `AEPRRST` | `10B PRATERS` (75) | `O1 PRATERS` (93) | 9.7% | Large | - |
| 4 | MikeThelen | Middle (49) | `CEENOTV` | `5K C(E)TE` (26) | `D7 OCT(A)VE` (28, lv `EN`) | 4.4% | Medium | - |
| 5 | MikeThelen | Middle (41) | `ENNOPTV` | `C9 P(R)OVEN` (28, lv `NT`) | `C9 P(R)OVEN` (28, lv `NT`) | 0.0% | - | 17:50 |
| 6 | MikeThelen | Middle (33) | `EMNSTYY` | `2J YE` (28, lv `MNSTY`) | `O7 STYMY` (52, lv `EN`) | 3.8% | Medium | 16:40 |
| 7 | MikeThelen | Middle (28) | `AHMNSTY` | `1N HM` (39, lv `ANSTY`) | `O7 SHANTY` (61, lv `M`) | 0.8% | Small | - |
| 8 | MikeThelen | Middle (21) | `AGINSTY` | `14E STAYING` (72) | `O7 STYGIAN` (99) | 0.6% | Small | - |
| 9 | MikeThelen | Middle (12) | `EIINORS` | `15F IRES` (43, lv `INO`) | `15F IRES` (43, lv `INO`) | 0.0% | - | - |
| 10 | MikeThelen | EarlyPE (4) | `EINNOOU` | `8N ON` (9, lv `EINOU`) | `15K ONION` (21, lv `EU`) | 0.0% | - | 7:51 |
| 11 | MikeThelen | Endgame (0) | `EIINOSU` | `12C (V)I(A)` (12, lv `EINOSU`) | `10J OU(T)` (14, lv `EIINS`) | +10 pts | None | 4:09 |
| 12 | MikeThelen | Endgame (0) | `EINOSU` | `10K U(T)` (4, lv `EINOS`) | `10J OU(T)` (14, lv `EINS`) | +4 pts | None | - |
| 13 | MikeThelen | Endgame (0) | `EINOS` | `N10 EOSIN` (30) | `N10 EOSIN` (30) | 0.0% | - | - |

---

## High-Level Summary

Mike Thelen defeated Mike Stevens 476-355 in a game featuring a mistake index of 2.6. Despite securing the win, the player committed three small, two medium, and one large mistake, indicating several costly tactical inaccuracies. Managing the board geometry and punishing optimal lines more strictly would have reduced unforced equity losses.

## Key Mistake Patterns & Top Takeaways

1. Prioritize top-scoring board placements when bingo opportunities are available, as missing high-value spots like O1 PRATERS on turn 3 significantly lowers win equity.
2. Evaluate defensive and offensive trade-offs carefully in the middle game to avoid missing superior scoring lines such as STYMY on turn 6.
3. Maintain strict adherence to endgame point-maximization sequences to prevent leakage of fractional spread in closed board states.

## Clock & Time-Trouble Review

The player utilized clock time heavily on turns 5 and 10, burning 254 and 529 seconds respectively. Despite heavy time expenditure, all moves remained above the threshold of active time trouble (<= 3:00 remaining).

## Turn-by-Turn Coaching Notes

- **Turn 1 (`?ADDGIW` — Optimal | Clock: 24:06):** Played `7H WADDInG` (78) vs. Optimal `7H WADDInG` (78). Played WADDING for 78 points on 7H, securing an optimal opening play with a balanced blank and strong board retention.
- **Turn 2 (`AAAEIRT` — Small (1.4%, -3.3 eq) | Clock: 22:04):** Played `6I TIA(R)A` (26) vs. Optimal `6F RIATA` (30). Played TIARA on 6I for 26 points, missing the slightly superior 6F RIATA which yielded better leave equity.
- **Turn 3 (`AEPRRST` — Large (9.7%, -23.0 eq)):** Played `10B PRATERS` (75) vs. Optimal `O1 PRATERS` (93). Played PRATERS on 10B for 75 points, incurring a large mistake by missing the O1 bingo for 93 points and higher equity.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>O1 PRATERS</code> (93) | Rack: <code>AEPRRST</code></summary>

  ![Turn 3 Board: O1 PRATERS](../boards/turn-03-O1-PRATERS.svg)

  </details>

- **Turn 4 (`CEENOTV` — Medium (4.4%)):** Played `5K C(E)TE` (26) vs. Optimal `D7 OCT(A)VE` (28). Played CETE on 5K for 26 points, representing a medium mistake compared to the optimal OCTAVE placement at D7.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>D7 OCT(A)VE</code> (28) | Rack: <code>CEENOTV</code></summary>

  ![Turn 4 Board: D7 OCT(A)VE](../boards/turn-04-D7-OCTAVE.svg)

  </details>

- **Turn 5 (`ENNOPTV` — Optimal | Clock: 17:50):** Played `C9 P(R)OVEN` (28) vs. Optimal `C9 P(R)OVEN` (28). Played PROVEN on C9 for 28 points after spending heavy time, executing the optimal line with a stable NT leave.
- **Turn 6 (`EMNSTYY` — Medium (3.8%, -10.6 eq) | Clock: 16:40):** Played `2J YE` (28) vs. Optimal `O7 STYMY` (52). Played YE on 2J for 28 points, missing the higher-scoring STYMY at O7 which represented a medium mistake in equity.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>O7 STYMY</code> (52) | Rack: <code>EMNSTYY</code></summary>

  ![Turn 6 Board: O7 STYMY](../boards/turn-06-O7-STYMY.svg)

  </details>

- **Turn 7 (`AHMNSTY` — Small (0.8%, -5.2 eq)):** Played `1N HM` (39) vs. Optimal `O7 SHANTY` (61). Played HM on 1N for 39 points, a small inaccuracy compared to the aggressive O7 SHANTY option.
- **Turn 8 (`AGINSTY` — Small (0.6%, -34.8 eq)):** Played `14E STAYING` (72) vs. Optimal `O7 STYGIAN` (99). Played STAYING on 14E for 72 points, leaving substantial points on the board by missing STYGIAN at O7.
- **Turn 9 (`EIINORS` — Optimal):** Played `15F IRES` (43) vs. Optimal `15F IRES` (43). Played IRES on 15F for 43 points, executing the optimal move to cycle tiles cleanly into the late game.
- **Turn 10 (`EINNOOU` — Optimal | Clock: 7:51):** Played `8N ON` (9) vs. Optimal `15K ONION` (21). Played ON on 8N for 9 points after a lengthy tank, entering the endgame phase with bag closure imminent.
- **Turn 11 (`EIINOSU` — Suboptimal (+10 pts, -10.0 eq) | Clock: 4:09):** Played `12C (V)I(A)` (12) vs. Optimal `10J OU(T)` (14). Played VIA on 12C for 12 points in the empty bag phase, preserving endgame distribution adequately.
- **Turn 12 (`EINOSU` — Suboptimal (+4 pts, -4.0 eq)):** Played `10K U(T)` (4) vs. Optimal `10J OU(T)` (14). Played UT on 10K for 4 points, securing a standard endgame continuation without altering win percentage.
- **Turn 13 (`EINOS` — Optimal):** Played `N10 EOSIN` (30) vs. Optimal `N10 EOSIN` (30). Played EOSIN on N10 for 30 points, cleanly closing out the final rack in the endgame.
