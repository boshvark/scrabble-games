# Scrabble Game Analysis: Mariah Smith vs. Mike Thelen

- **Final Score:** Mariah Smith 480 – Mike Thelen 318
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 3 | 4.3% | 4/2/3 | 4.80 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (82) | `IKORSTU` | `10H (Y)UK` (20, lv `IORST`) | `I2 TURKOIS` (70) | 13.1% | Large | 23:26 |
| 2 | MikeThelen | Early (74) | `AIIORST` | `8M AIR` (14) | `11J AI` (10, lv `IORST`) | 3.1% | Medium | - |
| 3 | MikeThelen | Early (68) | `EILOSTU` | `I10 (U)LU` (3) | `5K (Y)OU` (6, lv `EILST`) | 8.7% | Large | - |
| 4 | MikeThelen | Early (61) | `EEIORST` | `13D EROTISE*` (0) | `11I (L)IE` (12, lv `EORST`) | 19.2% | Large | - |
| 5 | MikeThelen | Early (50) | `AAAEEOR` | `12A AREAE` (18, lv `AO`) | `12A AREAE` (18, lv `AO`) | 0.0% | - | - |
| 6 | MikeThelen | Middle (40) | `AAEENOT` | `B6 AEON` (17, lv `AET`) | `M1 EATEN` (28, lv `AO`) | 3.6% | Medium | - |
| 7 | MikeThelen | Middle (33) | `AAEEIST` | `11K AE` (12, lv `AEIST`) | `O1 EAT` (20, lv `AEIS`) | 0.7% | Small | - |
| 8 | MikeThelen | Middle (29) | `AEISTTW` | `14E AW` (29, lv `EISTT`) | `O1 W(A)T` (29, lv `AEIST`) | 2.6% | Small | 9:24 |
| 9 | MikeThelen | Middle (20) | `BEILSTT` | `A8 (JINGAL)LS` (48) | `3B S(U)BTITLE` (62) | 2.4% | Small | 8:09 |
| 10 | MikeThelen | Middle (14) | `BEGIRTT` | `pass` (0) | `L10 B(ES)TIR` (9, lv `EGT`) | 2.2% | Small | - |
| 11 | MikeThelen | Middle (10) | `BEGIRTT` | `A1 BITTER` (29, lv `G`) | `2B G(O)B` (12, lv `EIRTT`) | 0.0% | - | 7:16 |
| 12 | MikeThelen | PEG (1) | `CEGMNTX` | `6J X(U)` (50, lv `CEGMNT`) | `6J X(U)` (50, lv `CEGMNT`) | 0.0% | - | 5:34 |
| 13 | MikeThelen | Endgame (0) | `CCEGMNT` | `2A (I)C(O)NE*` (0, lv `CCEGMNT`) | `15F TEC` (21, lv `CGMN`) | +31 pts | None | 3:01 |

---

## High-Level Summary

MikeThelen lost to Mariah Smith with a final score of 318 to 480. The game featured multiple costly inaccuracies, including three large mistakes and a mistake index of 4.8. Key turning points included failing to capitalize on early bingo opportunities and playing an unchallenged phony EROTISE* on turn 4.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-scoring board openings like TURKOIS on turn 1 over defensive low-scoring plays to maintain win equity.
2. Eliminate high-risk, unverified spelling attempts in the early and middle game, as playing EROTISE* resulted in a severe 19.23% win probability loss.
3. Manage pre-endgame tracking and tile retention carefully to avoid dead-end racks and forced passes.

## Clock & Time-Trouble Review

Clock times were recorded throughout the match, showing steady clock usage without falling into critical time trouble (under 3:00 remaining). The player spent a heavy 842 seconds on turn 8, but mistakes were driven by positional evaluation rather than time pressure.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`IKORSTU` — Large (13.1%, -32.2 eq) | Clock: 23:26):** Played `10H (Y)UK` (20) vs. Optimal `I2 TURKOIS` (70). Playing 10H (Y)UK for 20 points misses the far superior I2 TURKOIS for 70 points, sacrificing massive early equity.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>I2 TURKOIS</code> (70) | Rack: <code>IKORSTU</code></summary>

  ![Turn 1 Board: I2 TURKOIS](../boards/turn-01-I2-TURKOIS.svg)

  </details>

- **Turn 2 (`AIIORST` — Medium (3.1%)):** Played `8M AIR` (14) vs. Optimal `11J AI` (10). 8M AIR scores 14 and retains IORST, which is a subpar continuation compared to more flexible board developments.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>11J AI</code> (10) | Rack: <code>AIIORST</code></summary>

  ![Turn 2 Board: 11J AI](../boards/turn-02-11J-AI.svg)

  </details>

- **Turn 3 (`EILOSTU` — Large (8.7%)):** Played `I10 (U)LU` (3) vs. Optimal `5K (Y)OU` (6). I10 (U)LU scores just 3 points, severely lagging behind optimal development options like 5K (Y)OU.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>5K (Y)OU</code> (6) | Rack: <code>EILOSTU</code></summary>

  ![Turn 3 Board: 5K (Y)OU](../boards/turn-03-5K-YOU.svg)

  </details>

- **Turn 4 (`EEIORST` — Large (19.2%)):** Played `13D EROTISE*` (0) vs. Optimal `11I (L)IE` (12). Playing EROTISE* results in a risky unchallenged phony that loses the turn entirely, costing 19.23% in win probability.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>11I (L)IE</code> (12) | Rack: <code>EEIORST</code></summary>

  ![Turn 4 Board: 11I (L)IE](../boards/turn-04-11I-LIE.svg)

  </details>

- **Turn 5 (`AAAEEOR` — Optimal):** Played `12A AREAE` (18) vs. Optimal `12A AREAE` (18). 12A AREAE is played accurately for 18 points, maintaining the best available line with an AO leave.
- **Turn 6 (`AAEENOT` — Medium (3.6%, -11.8 eq)):** Played `B6 AEON` (17) vs. Optimal `M1 EATEN` (28). B6 AEON scores 17 points, missing the stronger M1 EATEN for 28 points and better board positioning.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>M1 EATEN</code> (28) | Rack: <code>AAEENOT</code></summary>

  ![Turn 6 Board: M1 EATEN](../boards/turn-06-M1-EATEN.svg)

  </details>

- **Turn 7 (`AAEEIST` — Small (0.7%, -4.3 eq)):** Played `11K AE` (12) vs. Optimal `O1 EAT` (20). 11K AE scores 12 points as a minor inaccuracy compared to O1 EAT.
- **Turn 8 (`AEISTTW` — Small (2.6%, -4.7 eq) | Clock: 9:24):** Played `14E AW` (29) vs. Optimal `O1 W(A)T` (29). 14E AW scores 29 points after heavy clock consumption, though O1 W(A)T was slightly preferred.
- **Turn 9 (`BEILSTT` — Small (2.4%) | Clock: 8:09):** Played `A8 (JINGAL)LS` (48) vs. Optimal `3B S(U)BTITLE` (62). A8 (JINGAL)LS scores 48 points, trailing the optimal 3B S(U)BTITLE for 62 points in a crucial middle-game scoring opportunity.
- **Turn 10 (`BEGIRTT` — Small (2.2%)):** Played `pass` (0) vs. Optimal `L10 B(ES)TIR` (9). Passing on turn 10 surrenders the turn entirely when L10 B(ES)TIR was available to score 9 points.
- **Turn 11 (`BEGIRTT` — Optimal | Clock: 7:16):** Played `A1 BITTER` (29) vs. Optimal `2B G(O)B` (12). A1 BITTER is played accurately for 29 points, capturing the optimal line and leaving a single G tile.
- **Turn 12 (`CEGMNTX` — Optimal | Clock: 5:34):** Played `6J X(U)` (50) vs. Optimal `6J X(U)` (50). 6J X(U) is played optimally for 50 points, utilizing the X effectively in the pre-endgame phase.
- **Turn 13 (`CCEGMNT` — Suboptimal (+31 pts, -31.0 eq) | Clock: 3:01):** Played `2A (I)C(O)NE*` (0) vs. Optimal `15F TEC` (21). Playing the risky ICONE* phony in the endgame leaves it unchallenged on the board for zero points, finalizing the loss.
