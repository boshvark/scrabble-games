# Scrabble Game Analysis: Mike Stevens vs. Mike Thelen

- **Final Score:** Mike Stevens 355 – Mike Thelen 476
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 4 | 2.0% | 6/2/1 | 3.20 | 1762 | 3 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (83) | `?ADDGIW` | `7H WADDInG` (78) | `7H WADDInG` (78) | 0.0% | - | 24:06 |
| 2 | MikeThelen | Early (69) | `AAAEIRT` | `6I TIA(R)A` (26, lv `AER`) | `6F RIATA` (30, lv `AE`) | 0.7% | Small | 22:04 |
| 3 | MikeThelen | Early (61) | `AEPRRST` | `10B PRATERS` (75) | `O1 PRATERS` (93) | 11.6% | Large | - |
| 4 | MikeThelen | Middle (49) | `CEENOTV` | `5K C(E)TE` (26, lv `ENOV`) | `D7 OCT(A)VE` (28, lv `EN`) | 3.8% | Medium | - |
| 5 | MikeThelen | Middle (41) | `ENNOPTV` | `C9 P(R)OVEN` (28, lv `NT`) | `C9 P(R)OVEN` (28, lv `NT`) | 0.0% | - | 17:50 |
| 6 | MikeThelen | Middle (33) | `EMNSTYY` | `2J YE` (28, lv `MNSTY`) | `O7 STYMY` (52, lv `EN`) | 2.3% | Small | 16:40 |
| 7 | MikeThelen | Middle (28) | `AHMNSTY` | `1N HM` (39, lv `ANSTY`) | `O7 SHANTY` (61, lv `M`) | 1.1% | Small | - |
| 8 | MikeThelen | Middle (21) | `AGINSTY` | `14E STAYING` (72) | `O7 STYGIAN` (99) | 0.6% | Small | - |
| 9 | MikeThelen | Middle (12) | `EIINORS` | `15F IRES` (43, lv `INO`) | `O7 SENIOR` (34, lv `I`) | 0.0% | - | - |
| 10 | MikeThelen | EarlyPE (4) | `EINNOOU` | `8N ON` (9, lv `EINOU`) | `10J OU(T)` (14, lv `EINNO`) | +7 pts | Small | 7:51 |
| 11 | MikeThelen | Endgame (0) | `EIINOSU` | `12C (V)I(A)` (12) | `10J OU(T)` (14) | +10 pts | Medium | 4:09 |
| 12 | MikeThelen | Endgame (0) | `EINOSU` | `10K U(T)` (4) | `10J OU(T)` (14) | +4 pts | Small | - |
| 13 | MikeThelen | Endgame (0) | `EINOS` | `N10 EOSIN` (30) | `N10 EOSIN` (30) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Mike Stevens 476 to 355 in NWL23. The engine evaluation indicates a mixed technical performance with an estimated ELO of 1762, featuring one large mistake, two medium mistakes, and six small mistakes across 13 turns. Despite these inaccuracies, a large early-game margin allowed the player to secure the win comfortably.

## Key Mistake Patterns & Top Takeaways

1. Prioritize top-equity bingo placements over suboptimal spot evaluations, as missed high-scoring hooks significantly degrade win equity on turn 3.
2. Pay closer attention to board geometry and available triple-word lane counters to avoid leaving massive scoring differentials like the missed STYGIAN on turn 8.
3. Monitor clock management carefully; heavy time expenditure on turns 5 and 10 preceded subsequent accuracy drops.

## Clock & Time-Trouble Review

Clock management showed significant consumption on certain turns, such as 254 seconds spent on turn 5 and 529 seconds on turn 10, dropping the clock to 7:51. Time trouble was avoided as the clock remained above the 3:00 threshold throughout the recorded intervals.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`?ADDGIW` — Optimal | Clock: 24:06):** Played `7H WADDInG` (78) vs. Optimal `7H WADDInG` (78). Played 7H WADDInG for 78 points, securing an optimal opening play with the blank and maintaining a balanced leave.
- **Turn 2 (`AAAEIRT` — Small (0.7%, -1.4 eq) | Clock: 22:04):** Played `6I TIA(R)A` (26) vs. Optimal `6F RIATA` (30). Played 6I TIA(R)A for 26 points, a small inaccuracy compared to 6F RIATA for 30 points that preserves a superior AE leave.
- **Turn 3 (`AEPRRST` — Large (11.6%, -26.7 eq)):** Played `10B PRATERS` (75) vs. Optimal `O1 PRATERS` (93). Played 10B PRATERS for 75 points, a large mistake missing the optimal O1 PRATERS for 93 points which costs 26.71 in equity.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>O1 PRATERS</code> (93) | Rack: <code>AEPRRST</code></summary>

  ![Turn 3 Board: O1 PRATERS](../boards/turn-03-O1-PRATERS.svg)

  </details>

- **Turn 4 (`CEENOTV` — Medium (3.8%, -7.5 eq)):** Played `5K C(E)TE` (26) vs. Optimal `D7 OCT(A)VE` (28). Played 5K C(E)TE for 26 points, a medium mistake that drops 7.5 equity compared to D7 OCT(A)VE.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>D7 OCT(A)VE</code> (28) | Rack: <code>CEENOTV</code></summary>

  ![Turn 4 Board: D7 OCT(A)VE](../boards/turn-04-D7-OCTAVE.svg)

  </details>

- **Turn 5 (`ENNOPTV` — Optimal | Clock: 17:50):** Played `C9 P(R)OVEN` (28) vs. Optimal `C9 P(R)OVEN` (28). Played C9 P(R)OVEN for 28 points, matching the optimal move and holding an NT leave.
- **Turn 6 (`EMNSTYY` — Small (2.3%, -9.4 eq) | Clock: 16:40):** Played `2J YE` (28) vs. Optimal `O7 STYMY` (52). Played 2J YE for 28 points, a small error that misses the stronger O7 STYMY scoring 52.
- **Turn 7 (`AHMNSTY` — Small (1.1%, -3.1 eq)):** Played `1N HM` (39) vs. Optimal `O7 SHANTY` (61). Played 1N HM for 39 points, a small mistake missing O7 SHANTY for 61 points.
- **Turn 8 (`AGINSTY` — Small (0.6%, -36.1 eq)):** Played `14E STAYING` (72) vs. Optimal `O7 STYGIAN` (99). Played 14E STAYING for 72 points, a small error that leaves 27 points on the board compared to O7 STYGIAN.
- **Turn 9 (`EIINORS` — Optimal):** Played `15F IRES` (43) vs. Optimal `O7 SENIOR` (34). Played 15F IRES for 43 points, a sound move keeping a reasonable INO leave in the late-middle phase.
- **Turn 10 (`EINNOOU` — Small (+7 pts, -7.2 eq) | Clock: 7:51):** Played `8N ON` (9) vs. Optimal `10J OU(T)` (14). Played 8N ON for 9 points, a small inaccuracy in the pre-endgame phase while burning substantial clock time.
- **Turn 11 (`EIINOSU` — Medium (+10 pts) | Clock: 4:09):** Played `12C (V)I(A)` (12) vs. Optimal `10J OU(T)` (14). Played 12C (V)I(A) for 12 points during the endgame phase, registering a medium mistake in spread preservation.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>10J OU(T)</code> (14) | Rack: <code>EIINOSU</code></summary>

  ![Turn 11 Board: 10J OU(T)](../boards/turn-11-10J-OUT.svg)

  </details>

- **Turn 12 (`EINOSU` — Small (+4 pts)):** Played `10K U(T)` (4) vs. Optimal `10J OU(T)` (14). Played 10K U(T) for 4 points, a small endgame inaccuracy failing to execute the higher-scoring 10J line.
- **Turn 13 (`EINOS` — Optimal):** Played `N10 EOSIN` (30) vs. Optimal `N10 EOSIN` (30). Played N10 EOSIN for 30 points, executing the optimal final tile dump to close out the game.
