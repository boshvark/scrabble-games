# Scrabble Game Analysis: Mike Baker vs. Mike Thelen

- **Final Score:** Mike Baker 524 – Mike Thelen 325
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 3 | 3.2% | 6/1/2 | 3.70 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `BDIILST` | `8G DIB` (12, lv `ILST`) | `8G DIB` (12, lv `ILST`) | 0.0% | - | 24:11 |
| 2 | MikeThelen | Early (79) | `EEILNST` | `10D LENITES` (77) | `10H LISENTE` (77) | 0.2% | None | 23:09 |
| 3 | MikeThelen | Early (67) | `DEFILMO` | `pass` (0) | `12H MELOID` (35, lv `F`) | 18.8% | Large | 22:59 |
| 4 | MikeThelen | Early (62) | `DEFILMO` | `12C LIFE` (26, lv `DMO`) | `13K FIL` (19, lv `DEMO`) | 1.0% | Small | 21:43 |
| 5 | MikeThelen | Early (54) | `DEHMOOX` | `L4 OX` (33) | `L3 DOH` (25, lv `EMOX`) | 4.7% | Medium | 20:28 |
| 6 | MikeThelen | Middle (49) | `DEHMOTU` | `2M MOD` (28, lv `EHTU`) | `2L MHO` (48, lv `DETU`) | 10.1% | Large | 18:02 |
| 7 | MikeThelen | Middle (43) | `CEEGHTU` | `7C CHUTE` (18) | `C12 (L)UG` (8, lv `CEEHT`) | 2.4% | Small | 16:34 |
| 8 | MikeThelen | Middle (31) | `ACEGORU` | `15H ARGUE(R)` (24, lv `CO`) | `15H COUGA(R)` (30, lv `ER`) | 2.5% | Small | 14:30 |
| 9 | MikeThelen | Middle (19) | `CEILOQW` | `15A QI` (38, lv `CELOW`) | `15A LOWE` (37, lv `CIQ`) | 0.7% | Small | - |
| 10 | MikeThelen | Middle (17) | `?CELOUW` | `D3 WELC(H)` (26) | `D7 (H)UL(L)` (8, lv `?CEOW`) | 2.6% | Small | - |
| 11 | MikeThelen | Middle (10) | `?IIORUV` | `5B V(AL)OR` (16) | `M5 OUR` (14, lv `?IIV`) | 1.6% | Small | 7:22 |
| 12 | MikeThelen | EarlyPE (4) | `?IIIOTU` | `C11 I(LEA)` (4) | `M5 OUT` (14, lv `?III`) | 0.0% | - | 4:48 |
| 13 | MikeThelen | PEG (1) | `?IIOTUV` | `9M (M)I` (4, lv `?IOTUV`) | `9M (M)I` (4, lv `?IOTUV`) | 0.0% | - | ⏱️ 2:44 |
| 14 | MikeThelen | Endgame (0) | `?INOTUV` | `B1 lUV` (19, lv `INOT`) | `B1 VIN` (18, lv `?OTU`) | +1 pts | None | - |

---

## High-Level Summary

Mike Thelen lost to Mike Baker 524-325 in NWL23 play. The engine evaluation noted a mistake index of 3.7 with two large errors and one medium error, indicating multiple costly inaccuracies. Key tactical losses and sub-optimal scoring paths compounded the deficit throughout the match.

## Key Mistake Patterns & Top Takeaways

1. Avoid completely skipping turns with zero-score passes when playable scoring options exist on the board.
2. Manage clock usage more efficiently during the midgame to prevent heavy time expenditure before the pre-endgame phase.
3. Prioritize optimal tile retention and board control over defensive under-scoring when holding power tiles.

## Clock & Time-Trouble Review

The player burned significant time during the midgame, spending 428 seconds on turn 11 and dropping into time trouble (under 3:00 remaining) by turn 13. Time pressure contributed to rushed decisions in the late game phase.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`BDIILST` — Optimal | Clock: 24:11):** Played `8G DIB` (12) vs. Optimal `8G DIB` (12). Played 8G DIB for 12 points, maintaining an ILST leave with solid equity.
- **Turn 2 (`EEILNST` — Suboptimal (0.2%, -0.5 eq) | Clock: 23:09):** Played `10D LENITES` (77) vs. Optimal `10H LISENTE` (77). Played 10D LENITES for 77 points, matching the optimal score while clearing the rack.
- **Turn 3 (`DEFILMO` — Large (18.8%) | Clock: 22:59):** Played `pass` (0) vs. Optimal `12H MELOID` (35). Played pass for 0 points, committing a large mistake by failing to play 12H MELOID for 35 points.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>12H MELOID</code> (35) | Rack: <code>DEFILMO</code></summary>

  ![Turn 3 Board: 12H MELOID](../boards/turn-03-12H-MELOID.svg)

  </details>

- **Turn 4 (`DEFILMO` — Small (1.0%, -2.5 eq) | Clock: 21:43):** Played `12C LIFE` (26) vs. Optimal `13K FIL` (19). Played 12C LIFE for 26 points, a small inaccuracy compared to 13K FIL while retaining DMO.
- **Turn 5 (`DEHMOOX` — Medium (4.7%) | Clock: 20:28):** Played `L4 OX` (33) vs. Optimal `L3 DOH` (25). Played L4 OX for 33 points, a medium mistake that missed the higher-equity 3-point play L3 DOH.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>L3 DOH</code> (25) | Rack: <code>DEHMOOX</code></summary>

  ![Turn 5 Board: L3 DOH](../boards/turn-05-L3-DOH.svg)

  </details>

- **Turn 6 (`DEHMOTU` — Large (10.1%, -21.2 eq) | Clock: 18:02):** Played `2M MOD` (28) vs. Optimal `2L MHO` (48). Played 2M MOD for 28 points, a large mistake that sacrificed significant equity compared to 2L MHO for 48 points.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>2L MHO</code> (48) | Rack: <code>DEHMOTU</code></summary>

  ![Turn 6 Board: 2L MHO](../boards/turn-06-2L-MHO.svg)

  </details>

- **Turn 7 (`CEEGHTU` — Small (2.4%) | Clock: 16:34):** Played `7C CHUTE` (18) vs. Optimal `C12 (L)UG` (8). Played 7C CHUTE for 18 points, a small inaccuracy compared to C12 (L)UG.
- **Turn 8 (`ACEGORU` — Small (2.5%, -9.5 eq) | Clock: 14:30):** Played `15H ARGUE(R)` (24) vs. Optimal `15H COUGA(R)` (30). Played 15H ARGUE(R) for 24 points, a small mistake missing 15H COUGA(R) for 30 points.
- **Turn 9 (`CEILOQW` — Small (0.7%, +6.5 eq)):** Played `15A QI` (38) vs. Optimal `15A LOWE` (37). Played 15A QI for 38 points, a minor deviation from the top alternative 15A LOWE.
- **Turn 10 (`?CELOUW` — Small (2.6%)):** Played `D3 WELC(H)` (26) vs. Optimal `D7 (H)UL(L)` (8). Played D3 WELC(H) for 26 points, a small inaccuracy compared to D7 (H)UL(L).
- **Turn 11 (`?IIORUV` — Small (1.6%) | Clock: 7:22):** Played `5B V(AL)OR` (16) vs. Optimal `M5 OUR` (14). Played 5B V(AL)OR for 16 points after heavy clock consumption, conceding a small equity loss against M5 OUR.
- **Turn 12 (`?IIIOTU` — Optimal | Clock: 4:48):** Played `C11 I(LEA)` (4) vs. Optimal `M5 OUT` (14). Played C11 I(LEA) for 4 points, an accurate pre-endgame play matching top equity expectations.
- **Turn 13 (`?IIOTUV` — Optimal | Clock: 2:44 (Time Trouble)):** Played `9M (M)I` (4) vs. Optimal `9M (M)I` (4). Played 9M (M)I for 4 points under time trouble, executing the optimal endgame maneuver.
- **Turn 14 (`?INOTUV` — Suboptimal (+1 pts, -1.0 eq)):** Played `B1 lUV` (19) vs. Optimal `B1 VIN` (18). Played B1 lUV for 19 points in the final endgame sequence, securing an optimal score closeout.
