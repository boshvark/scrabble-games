# Scrabble Game Analysis: Mariah Smith vs. Mike Thelen

- **Final Score:** Mariah Smith 480 – Mike Thelen 318
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 2 | 3.3% | 6/2/3 | 5.20 | 1525 | 3 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (82) | `IKORSTU` | `10H (Y)UK` (20, lv `IORST`) | `I2 TURKOIS` (70) | 19.2% | Large | 23:26 |
| 2 | MikeThelen | Early (74) | `AIIORST` | `8M AIR` (14, lv `IOST`) | `9J OI` (8, lv `AIRST`) | 3.9% | Medium | - |
| 3 | MikeThelen | Early (68) | `EILOSTU` | `I10 (U)LU` (3, lv `EIOST`) | `5K (Y)OU` (6, lv `EILST`) | 7.8% | Large | - |
| 4 | MikeThelen | Early (61) | `EEIORST` | `13D EROTISE` (64) | `13D EROTISE` (64) | 0.0% | - | - |
| 5 | MikeThelen | Early (50) | `AAAEEOR` | `12A AREAE` (18, lv `AO`) | `12A AREAE` (18, lv `AO`) | 0.0% | - | - |
| 6 | MikeThelen | Middle (40) | `AAEENOT` | `B6 AEON` (17, lv `AET`) | `M1 EATEN` (28, lv `AO`) | 3.4% | Medium | - |
| 7 | MikeThelen | Middle (33) | `AAEEIST` | `11K AE` (12, lv `AEIST`) | `B11 I(R)ATE` (15, lv `AES`) | 1.7% | Small | - |
| 8 | MikeThelen | Middle (29) | `AEISTTW` | `14E AW` (29, lv `EISTT`) | `O1 W(A)T` (29, lv `AEIST`) | 2.8% | Small | 9:24 |
| 9 | MikeThelen | Middle (20) | `BEILSTT` | `A8 (JINGAL)LS` (48, lv `BEITT`) | `3B S(U)BTITLE` (62) | 1.0% | Small | 8:09 |
| 10 | MikeThelen | Middle (14) | `BEGIRTT` | `(Pass)` (0, lv `BEGIRTT`) | `A1 BITTER` (29, lv `G`) | 0.3% | Large | - |
| 11 | MikeThelen | Middle (10) | `BEGIRTT` | `A1 BITTER` (29, lv `G`) | `2B B(O)G` (12, lv `EIRTT`) | 0.0% | Small | 7:16 |
| 12 | MikeThelen | PEG (1) | `CEGMNTX` | `6J X(U)` (50, lv `CEGMNT`) | `J5 EX(I)T` (60, lv `CGMN`) | 0.0% (+1) | Small | 5:34 |
| 13 | MikeThelen | Endgame (0) | `CCEGMNT` | `2A (I)C(O)NE` (14) | `15F TEC` (21) | +3 pts | Small | 3:01 |

---

## High-Level Summary

MikeThelen lost to Mariah Smith 480-318 with an estimated ELO of 1525 and a mistake index of 5.2. The performance featured three large errors and two medium errors, dragging down overall accuracy despite finding three bingos. Critical equity losses stemmed from poor rack management early on and an accidental pass in the mid-game.

## Key Mistake Patterns & Top Takeaways

1. Retain power tiles and heavy scoring potential rather than dumping them for low scores; playing UK for 20 instead of TURKOIS for 70 on turn one severely compromised win equity.
2. Avoid unnecessary passing in the mid-game; passing on turn 10 with BEGIRTT threw away 57 points of equity when A1 BITTER was fully available.
3. Calculate endgame and pre-endgame transitions accurately to maximize outplay scores, such as executing EX(I)T over X(U) to retain a stronger leave.

## Clock & Time-Trouble Review

Clock management showed heavy time consumption early, spending over 14 minutes on turn 8 alone. Although formal time trouble thresholds under three minutes were narrowly avoided until the final turn, the massive time expenditure on single turns contributed to unforced calculation errors.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`IKORSTU` — Large (19.2%, -43.7 eq) | Clock: 23:26):** Played `10H (Y)UK` (20) vs. Optimal `I2 TURKOIS` (70). Playing UK for 20 points discarded the chance to play TURKOIS for 70, resulting in a large equity loss and a 19.16% drop in win probability.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>I2 TURKOIS</code> (70) | Rack: <code>IKORSTU</code></summary>

  ![Turn 1 Board: I2 TURKOIS](../boards/turn-01-I2-TURKOIS.svg)

  </details>

- **Turn 2 (`AIIORST` — Medium (3.9%, -8.5 eq)):** Played `8M AIR` (14) vs. Optimal `9J OI` (8). The play AIR for 14 was a medium mistake, missing better board positioning with the available vowels.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>9J OI</code> (8) | Rack: <code>AIIORST</code></summary>

  ![Turn 2 Board: 9J OI](../boards/turn-02-9J-OI.svg)

  </details>

- **Turn 3 (`EILOSTU` — Large (7.8%, -17.1 eq)):** Played `I10 (U)LU` (3) vs. Optimal `5K (Y)OU` (6). Dumping ULU for 3 points missed the optimal line (Y)OU, dropping win probability by 7.84%.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>5K (Y)OU</code> (6) | Rack: <code>EILOSTU</code></summary>

  ![Turn 3 Board: 5K (Y)OU](../boards/turn-03-5K-YOU.svg)

  </details>

- **Turn 4 (`EEIORST` — Optimal):** Played `13D EROTISE` (64) vs. Optimal `13D EROTISE` (64). EROTISE for 64 points correctly capitalized on the available rack to execute a clean bingo with no equity loss.
- **Turn 5 (`AAAEEOR` — Optimal):** Played `12A AREAE` (18) vs. Optimal `12A AREAE` (18). AREAE for 18 points was an optimal dump of a cumbersome AAAEEOR rack given the restricted board state.
- **Turn 6 (`AAEENOT` — Medium (3.4%, -15.3 eq)):** Played `B6 AEON` (17) vs. Optimal `M1 EATEN` (28). AEON for 17 points was a medium inaccuracy, missing EATEN for 28 which maintained a superior leave.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>M1 EATEN</code> (28) | Rack: <code>AAEENOT</code></summary>

  ![Turn 6 Board: M1 EATEN](../boards/turn-06-M1-EATEN.svg)

  </details>

- **Turn 7 (`AAEEIST` — Small (1.7%, +4.4 eq)):** Played `11K AE` (12) vs. Optimal `B11 I(R)ATE` (15). AE for 12 points was a minor sub-optimal placement compared to I(R)ATE.
- **Turn 8 (`AEISTTW` — Small (2.8%, -7.0 eq) | Clock: 9:24):** Played `14E AW` (29) vs. Optimal `O1 W(A)T` (29). AW for 29 points closely mirrored the top engine candidates, incurring only a slight equity penalty.
- **Turn 9 (`BEILSTT` — Small (1.0%, -30.9 eq) | Clock: 8:09):** Played `A8 (JINGAL)LS` (48) vs. Optimal `3B S(U)BTITLE` (62). (JINGAL)LS for 48 points scored well, though S(U)BTITLE was the cleaner engine preference.
- **Turn 10 (`BEGIRTT` — Large (0.3%, -57.3 eq)):** Played `(Pass)` (0) vs. Optimal `A1 BITTER` (29). Passing with BEGIRTT was a large error costing 57 equity points when A1 BITTER was available for 29.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>A1 BITTER</code> (29) | Rack: <code>BEGIRTT</code></summary>

  ![Turn 10 Board: A1 BITTER](../boards/turn-10-A1-BITTER.svg)

  </details>

- **Turn 11 (`BEGIRTT` — Small (0.0%, -0.8 eq) | Clock: 7:16):** Played `A1 BITTER` (29) vs. Optimal `2B B(O)G` (12). Correcting the previous error by playing A1 BITTER for 29 points recovered tempo with minimal loss.
- **Turn 12 (`CEGMNTX` — Small (0.0% (+1), -0.6 eq) | Clock: 5:34):** Played `6J X(U)` (50) vs. Optimal `J5 EX(I)T` (60). Playing X(U) for 50 points was a small inaccuracy compared to EX(I)T for 60 points.
- **Turn 13 (`CCEGMNT` — Small (+3 pts) | Clock: 3:01):** Played `2A (I)C(O)NE` (14) vs. Optimal `15F TEC` (21). (I)C(O)NE for 14 points closed out the game sub-optimally compared to 15F TEC for 21.
