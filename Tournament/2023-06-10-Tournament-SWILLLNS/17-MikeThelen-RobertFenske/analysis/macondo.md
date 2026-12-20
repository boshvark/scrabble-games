# Scrabble Game Analysis: Mike Thelen vs. Robert Fenske

- **Final Score:** Mike Thelen 448 – Robert Fenske 364
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 4 | 0.7% | 8/0/1 | 2.60 | 1850 | 3 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `EEORSTT` | `8G ROSETTE` (66) | `8D TETROSE` (66) | 0.4% | Small | 24:01 |
| 2 | MikeThelen | Early (79) | `?ILOOTW` | `M3 WOOLI(E)sT` (72) | `M3 WOOLI(E)sT` (72) | 0.0% | - | 22:50 |
| 3 | MikeThelen | Early (68) | `BILMNRR` | `5I LIMB(O)` (18, lv `NRR`) | `4L N(O)RM` (18, lv `BILR`) | 0.7% | Small | - |
| 4 | MikeThelen | Early (60) | `AHNRRRY` | `H7 (LO)RRY` (8, lv `AHNR`) | `N9 HARRY` (21, lv `NR`) | 1.8% | Small | 18:52 |
| 5 | MikeThelen | Early (50) | `ACFHINR` | `A5 FRANC(S)` (33, lv `HI`) | `A10 (S)HARIF` (39, lv `CN`) | 1.6% | Small | - |
| 6 | MikeThelen | Middle (42) | `AEHINOQ` | `O1 QI` (36, lv `AEHNO`) | `O1 HONE` (38, lv `AIQ`) | 1.5% | Small | 15:05 |
| 7 | MikeThelen | Middle (36) | `?AAEHNO` | `A12 (J)ANE` (33, lv `?AHO`) | `4C cHOANAE` (72) | 0.0% | - | 13:04 |
| 8 | MikeThelen | Middle (29) | `?AHHNOO` | `4J OH` (14, lv `?AHNO`) | `D14 OH` (20, lv `?AHNO`) | 0.5% | Small | 10:30 |
| 9 | MikeThelen | Middle (24) | `?AEHNOY` | `N10 HONEY` (52, lv `?A`) | `N10 HONEY` (52, lv `?A`) | 0.0% | - | 8:53 |
| 10 | MikeThelen | Middle (12) | `?ABEFGN` | `D14 EF` (20, lv `?ABGN`) | `K10 BANG` (29, lv `?EF`) | 0.5% | Small | 6:23 |
| 11 | MikeThelen | EarlyPE (6) | `?ABGKNU` | `O8 BUsK` (39, lv `AGN`) | `K10 BANG` (29, lv `?KU`) | 0.1% | Small | 3:15 |
| 12 | MikeThelen | Endgame (0) | `AGGINWZ` | `3A W(I)Z` (30) | `5A (FA)ZING` (38) | +26 pts | Large | ⏱️ 1:13 |
| 13 | MikeThelen | Endgame (0) | `AGGIN` | `4B (V)ANG` (27) | `4B (V)ANG` (27) | 0.0% | - | ⏱️ 0:23 |

---

## High-Level Summary

MikeThelen defeated Robert Fenske 448-364 in a game featuring eight small mistakes and one large endgame error, resulting in a mistake index of 2.6 and an estimated Elo of 1850. Despite numerous minor inaccuracies across the board, the substantial early-game scoring established a commanding lead that held up through the final turns. Time trouble late in the match contributed to a significant spread loss during the endgame phase.

## Key Mistake Patterns & Top Takeaways

1. Prioritize cleaner rack leaves over immediate scoring when alternative options maintain better vowel-consonant balance, avoiding the recurring small equity leaks seen in turns 3, 4, and 5.
2. Manage the clock more efficiently through the mid-game to prevent severe time pressure on the final plays, which directly caused a 26-point spread swing on turn 12.
3. Execute precise endgame math by verifying all available lines such as 5A (FA)ZING rather than relying on sub-optimal defensive or low-scoring placements when holding power tiles.

## Clock & Time-Trouble Review

Clock management was steady initially, but significant time consumption on turns 4, 6, and 11 drained the clock down to 1:13 by turn 12. This triggered time trouble (<= 3:00 remaining) and directly contributed to a large endgame calculation error under pressure.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EEORSTT` — Small (0.4%, -0.9 eq) | Clock: 24:01):** Played `8G ROSETTE` (66) vs. Optimal `8D TETROSE` (66). Playing 8G ROSETTE yielded 66 points, but horizontal alternatives like TETROSE offered slightly better board positioning and leave options.
- **Turn 2 (`?ILOOTW` — Optimal | Clock: 22:50):** Played `M3 WOOLI(E)sT` (72) vs. Optimal `M3 WOOLI(E)sT` (72). M3 WOOLI(E)ST correctly maximized scoring with the blank while dumping heavy vowels to secure an optimal win probability.
- **Turn 3 (`BILMNRR` — Small (0.7%, -5.5 eq)):** Played `5I LIMB(O)` (18) vs. Optimal `4L N(O)RM` (18). Dropping 5I LIMB(O) left an awkward NRR combination; 4L N(O)RM was superior for maintaining balanced leave equity.
- **Turn 4 (`AHNRRRY` — Small (1.8%, -8.8 eq) | Clock: 18:52):** Played `H7 (LO)RRY` (8) vs. Optimal `N9 HARRY` (21). H7 (LO)RRY dumped too much power on a low-scoring 8-point play when N9 HARRY preserved a much stronger N-R configuration.
- **Turn 5 (`ACFHINR` — Small (1.6%, -5.9 eq)):** Played `A5 FRANC(S)` (33) vs. Optimal `A10 (S)HARIF` (39). A5 FRANC(S) scored 33 but conceded minor equity compared to A10 (S)HARIF, which utilized better board geometry.
- **Turn 6 (`AEHINOQ` — Small (1.5%, -5.7 eq) | Clock: 15:05):** Played `O1 QI` (36) vs. Optimal `O1 HONE` (38). O1 QI secured a standard 36-point play, though O1 HONE offered marginally better structural control.
- **Turn 7 (`?AAEHNO` — Optimal | Clock: 13:04):** Played `A12 (J)ANE` (33) vs. Optimal `4C cHOANAE` (72). A12 (J)ANE played safely for 33 points, passing up a deeper cHOANAE setup while retaining solid blank equity.
- **Turn 8 (`?AHHNOO` — Small (0.5%, -6.7 eq) | Clock: 10:30):** Played `4J OH` (14) vs. Optimal `D14 OH` (20). 4J OH kept the board tight for 14 points, but D14 OH yielded a slightly higher equity return with the blank.
- **Turn 9 (`?AEHNOY` — Optimal | Clock: 8:53):** Played `N10 HONEY` (52) vs. Optimal `N10 HONEY` (52). N10 HONEY correctly capitalized on the layout for 52 points while efficiently shedding the high-value Y tile.
- **Turn 10 (`?ABEFGN` — Small (0.5%, -7.0 eq) | Clock: 6:23):** Played `D14 EF` (20) vs. Optimal `K10 BANG` (29). D14 EF secured 20 points in the pre-endgame phase, though K10 BANG maintained superior scoring and board presence.
- **Turn 11 (`?ABGKNU` — Small (0.1%, -0.8 eq) | Clock: 3:15):** Played `O8 BUsK` (39) vs. Optimal `K10 BANG` (29). O8 BUsK utilized the blank effectively for 39 points as the bag emptied into the pre-endgame transition.
- **Turn 12 (`AGGINWZ` — Large (+26 pts) | Clock: 1:13 (Time Trouble)):** Played `3A W(I)Z` (30) vs. Optimal `5A (FA)ZING` (38). Under time trouble with 1:13 remaining, playing 3A W(I)Z cost a massive 26-point spread loss compared to the optimal 5A (FA)ZING.

  <details>
  <summary>Board on Turn 12 — Optimal: <code>5A (FA)ZING</code> (38) | Rack: <code>AGGINWZ</code></summary>

  ![Turn 12 Board: 5A (FA)ZING](../boards/turn-12-5A-FAZING.svg)

  </details>

- **Turn 13 (`AGGIN` — Optimal | Clock: 0:23 (Time Trouble)):** Played `4B (V)ANG` (27) vs. Optimal `4B (V)ANG` (27). 4B (V)ANG cleanly closed out the remaining tiles for 27 points to secure the final board position.
