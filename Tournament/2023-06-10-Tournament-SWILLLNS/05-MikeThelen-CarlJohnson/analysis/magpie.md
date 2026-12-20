# Scrabble Game Analysis: Mike Thelen vs. Carl Johnson

- **Final Score:** Mike Thelen 364 – Carl Johnson 431
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 5 | 4.3% | 1/2/4 | 5.20 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `CDEERVZ` | `8G ZED` (26, lv `CERV`) | `8G REZ` (24, lv `CDEV`) | 0.4% | None | 24:02 |
| 2 | MikeThelen | Early (79) | `ACEIRRV` | `9F VAR` (21, lv `CEIR`) | `G7 C(Z)AR` (19, lv `EIRV`) | 0.7% | Small | 22:47 |
| 3 | MikeThelen | Early (69) | `BCEIORX` | `G8 (ZA)X` (19) | `J4 BOX(HAUL)` (35, lv `CEIR`) | 8.0% | Large | - |
| 4 | MikeThelen | Early (63) | `BCEIOPR` | `4L PROB` (32, lv `CEI`) | `4L PROB` (32, lv `CEI`) | 0.0% | - | 15:15 |
| 5 | MikeThelen | Early (56) | `CEEIINR` | `F9 (V)EIN` (20, lv `CEIR`) | `5E REC(L)INE` (36, lv `I`) | 6.0% | Medium | 13:05 |
| 6 | MikeThelen | Middle (48) | `CEEIIRS` | `12B EIRE(N)ICS` (76) | `12B EIRE(N)ICS` (76) | 0.0% | - | 12:06 |
| 7 | MikeThelen | Middle (37) | `BEEKRSS` | `pass` (0) | `E10 SK(E)E` (38, lv `BERS`) | 18.4% | Large | 10:25 |
| 8 | MikeThelen | Middle (34) | `BEEKRSS` | `E10 SK(E)E` (38, lv `BERS`) | `E10 SK(E)E` (38, lv `BERS`) | 0.0% | - | - |
| 9 | MikeThelen | Middle (24) | `BDEEORS` | `L8 BORED` (37, lv `ES`) | `L8 BORED` (37, lv `ES`) | 0.0% | - | 7:19 |
| 10 | MikeThelen | Middle (16) | `DEFISUY` | `15K (D)EIFY` (39) | `14J F(E)UED` (34, lv `ISY`) | 9.5% | Large | - |
| 11 | MikeThelen | Middle (9) | `AADEOSU` | `J13 AD` (16) | `14E SUA(V)E` (19, lv `ADO`) | 5.3% | Medium | 4:10 |
| 12 | MikeThelen | EarlyPE (4) | `AEOORSU` | `7H (F)O(H)` (14, lv `AEORSU`) | `7H (F)O(H)` (14, lv `AEORSU`) | 0.0% | - | ⏱️ 2:25 |
| 13 | MikeThelen | PEG (1) | `AEIORSU` | `1A ARIOSE` (26, lv `U`) | `9B O(C)A` (5, lv `EIRSU`) | 12.5% | Large | ⏱️ 1:34 |
| 14 | MikeThelen | Endgame (0) | `UY` | `pass` (0, lv `UY`) | `D12 (R)YU` (12) | +37 pts | None | - |

---

## High-Level Summary

MikeThelen lost to Carl Johnson 364-431 in an NWL23 match featuring multiple costly strategic inaccuracies. The engine evaluation reflects a low accuracy profile with four large mistakes and a mistake index of 5.2. Critical errors included missing optimal board management in the middle game, passing on turn seven, and dumping tiles inefficiently in the pre-endgame.

## Key Mistake Patterns & Top Takeaways

1. Avoid unnecessary passing when holding playable tiles; passing on turn 7 severely damaged win equity compared to developing the rack with SKEE.
2. Prioritize tactical board development and scoring lines over passive dumping, particularly in the pre-endgame where tracking opponent distribution and board control dictates win probability.
3. Manage clock usage more efficiently in the middle game to avoid entering time trouble with complex tracking decisions remaining in the pre-endgame.

## Clock & Time-Trouble Review

MikeThelen entered time trouble around turn 12, dropping below the three-minute mark with 2:25 remaining. Time pressure contributed to subsequent endgame tracking inaccuracies and suboptimal tile dumps.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`CDEERVZ` — Suboptimal (0.4%, -0.8 eq) | Clock: 24:02):** Played `8G ZED` (26) vs. Optimal `8G REZ` (24). Played 8G ZED for 26 points, leaving CERV. This was a reasonable opening power-tile deployment that kept solid vowel-consonant balance.
- **Turn 2 (`ACEIRRV` — Small (0.7%, -1.2 eq) | Clock: 22:47):** Played `9F VAR` (21) vs. Optimal `G7 C(Z)AR` (19). Played 9F VAR for 21 points, leaving EIRV. A small inaccuracy that missed tighter defensive placements, though the leave remains workable.
- **Turn 3 (`BCEIORX` — Large (8.0%)):** Played `G8 (ZA)X` (19) vs. Optimal `J4 BOX(HAUL)` (35). Played G8 (ZA)X for 19 points, missing the heavier scoring potential and board control of J4 BOX(HAUL) for 35. This large mistake sacrificed significant equity.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>J4 BOX(HAUL)</code> (35) | Rack: <code>BCEIORX</code></summary>

  ![Turn 3 Board: J4 BOX(HAUL)](../boards/turn-03-J4-BOXHAUL.svg)

  </details>

- **Turn 4 (`BCEIOPR` — Optimal | Clock: 15:15):** Played `4L PROB` (32) vs. Optimal `4L PROB` (32). Played 4L PROB for 32 points, leaving CEI. An optimal placement that effectively balanced the rack while maintaining board tempo.
- **Turn 5 (`CEEIINR` — Medium (6.0%, -13.8 eq) | Clock: 13:05):** Played `F9 (V)EIN` (20) vs. Optimal `5E REC(L)INE` (36). Played F9 (V)EIN for 20 points, leaving CIINR. A medium mistake that missed the superior 5E REC(L)INE, failing to maximize scoring and leave quality.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>5E REC(L)INE</code> (36) | Rack: <code>CEEIINR</code></summary>

  ![Turn 5 Board: 5E REC(L)INE](../boards/turn-05-5E-RECLINE.svg)

  </details>

- **Turn 6 (`CEEIIRS` — Optimal | Clock: 12:06):** Played `12B EIRE(N)ICS` (76) vs. Optimal `12B EIRE(N)ICS` (76). Played 12B EIRE(N)ICS for 76 points with an empty leave. A fully optimal bingo execution that capitalized on available board geometry.
- **Turn 7 (`BEEKRSS` — Large (18.4%) | Clock: 10:25):** Played `pass` (0) vs. Optimal `E10 SK(E)E` (38). Played a pass for 0 points with BEEKRSS. This large mistake surrendered a turn instead of playing E10 SKEE for 38 points, drastically tanking win probability.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>E10 SK(E)E</code> (38) | Rack: <code>BEEKRSS</code></summary>

  ![Turn 7 Board: E10 SK(E)E](../boards/turn-07-E10-SKEE.svg)

  </details>

- **Turn 8 (`BEEKRSS` — Optimal):** Played `E10 SK(E)E` (38) vs. Optimal `E10 SK(E)E` (38). Played E10 SKEE for 38 points, leaving BERS. Recovering from the prior pass, this matched the engine top line to clear awkward duplicates.
- **Turn 9 (`BDEEORS` — Optimal | Clock: 7:19):** Played `L8 BORED` (37) vs. Optimal `L8 BORED` (37). Played L8 BORED for 37 points, leaving ES. An optimal middle-game play that maintained a clean two-letter leave.
- **Turn 10 (`DEFISUY` — Large (9.5%)):** Played `15K (D)EIFY` (39) vs. Optimal `14J F(E)UED` (34). Played 15K (D)EIFY for 39 points, leaving ESU. A large mistake that bypassed 14J F(E)UED, missing better board interaction and leave structuring.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>14J F(E)UED</code> (34) | Rack: <code>DEFISUY</code></summary>

  ![Turn 10 Board: 14J F(E)UED](../boards/turn-10-14J-FEUED.svg)

  </details>

- **Turn 11 (`AADEOSU` — Medium (5.3%) | Clock: 4:10):** Played `J13 AD` (16) vs. Optimal `14E SUA(V)E` (19). Played J13 AD for 16 points, leaving ADEOSU. A medium error that missed 14E SUAVE, failing to utilize the board efficiently in the late middle game.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>14E SUA(V)E</code> (19) | Rack: <code>AADEOSU</code></summary>

  ![Turn 11 Board: 14E SUA(V)E](../boards/turn-11-14E-SUAVE.svg)

  </details>

- **Turn 12 (`AEOORSU` — Optimal | Clock: 2:25 (Time Trouble)):** Played `7H (F)O(H)` (14) vs. Optimal `7H (F)O(H)` (14). Played 7H (F)O(H) for 14 points, leaving AEORSU under time trouble. This was an optimal low-risk maneuver given the restricted pre-endgame board.
- **Turn 13 (`AEIORSU` — Large (12.5%, +28.2 eq) | Clock: 1:34 (Time Trouble)):** Played `1A ARIOSE` (26) vs. Optimal `9B O(C)A` (5). Played 1A ARIOSE for 26 points, leaving U. A large mistake that failed to account for endgame dynamics, dropping win equity to zero compared to defensive options.

  <details>
  <summary>Board on Turn 13 — Optimal: <code>9B O(C)A</code> (5) | Rack: <code>AEIORSU</code></summary>

  ![Turn 13 Board: 9B O(C)A](../boards/turn-13-9B-OCA.svg)

  </details>

- **Turn 14 (`UY` — Suboptimal (+37 pts, -37.0 eq)):** Played `pass` (0) vs. Optimal `D12 (R)YU` (12). Passed with UY in the final endgame phase. While the game was mathematically lost, playing D12 RYU was the optimal scoring line.
