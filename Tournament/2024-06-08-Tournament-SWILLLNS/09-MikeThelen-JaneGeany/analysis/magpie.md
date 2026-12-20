# Scrabble Game Analysis: Mike Thelen vs. Jane Geany

- **Final Score:** Mike Thelen 480 – Jane Geany 294
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 15 | 9 | 1.1% | 1/0/1 | 1.20 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `BIOORTY` | `8D BOOTY` (26, lv `IR`) | `8D BOOTY` (26, lv `IR`) | 0.0% | - | - |
| 2 | MikeThelen | Early (76) | `EIPRRRS` | `11D R(E)SPIRER*` (0) | `H8 (Y)IRR` (7, lv `EPRS`) | 16.1% | Large | - |
| 3 | MikeThelen | Early (68) | `EIOUVWX` | `10J WOVE` (33, lv `IUX`) | `10J WOE` (29, lv `IUVX`) | 0.6% | Small | - |
| 4 | MikeThelen | Early (57) | `EILORUX` | `14J XU` (54, lv `EILOR`) | `14J XU` (54, lv `EILOR`) | 0.0% | - | - |
| 5 | MikeThelen | Early (52) | `?EILMOR` | `15I gOMERIL` (94) | `15I gOMERIL` (94) | 0.0% | - | 18:30 |
| 6 | MikeThelen | Middle (41) | `AADDEST` | `14M ETA` (27, lv `ADDS`) | `14M ETA` (27, lv `ADDS`) | 0.0% | - | 15:34 |
| 7 | MikeThelen | Middle (35) | `AADDLST` | `9D A(D)D` (12, lv `ADLST`) | `7H ADD` (12, lv `ALST`) | 0.2% | None | 13:44 |
| 8 | MikeThelen | Middle (31) | `ADGLSTT` | `B12 (J)AG` (22, lv `DLSTT`) | `B12 (J)AG` (22, lv `DLSTT`) | 0.0% | - | 13:01 |
| 9 | MikeThelen | Middle (26) | `DILPSTT` | `O8 SPIT(Z)` (48, lv `DLT`) | `O8 SPIT(Z)` (48, lv `DLT`) | 0.0% | - | 12:40 |
| 10 | MikeThelen | Middle (22) | `AADFLNT` | `C12 (E)TA` (16, lv `ADFLN`) | `C12 (E)TA` (16, lv `ADFLN`) | 0.0% | - | 10:39 |
| 11 | MikeThelen | Middle (17) | `ADFFLNO` | `7H OFF` (18, lv `ADLN`) | `14F OD` (11, lv `AFFLN`) | 0.0% | - | 9:15 |
| 12 | MikeThelen | Middle (10) | `ADILNNO` | `5E INLAND` (21) | `L1 NONID(E)AL` (72) | 0.0% | - | 7:39 |
| 13 | MikeThelen | Endgame (0) | `IIOOSUY` | `14F OI` (9, lv `IOSUY`) | `N3 OI` (8, lv `IOSUY`) | +2 pts | None | 6:15 |
| 14 | MikeThelen | Endgame (0) | `IOSUY` | `3A YOU` (18, lv `IS`) | `4M (B)I` (4, lv `OSUY`) | +1 pts | None | 5:10 |
| 15 | MikeThelen | Endgame (0) | `IS` | `B7 SI` (10) | `N6 SI` (16) | +6 pts | None | 4:27 |

---

## High-Level Summary

MikeThelen defeated Jane Geany 480 to 294 in a 15-turn game on NWL23. Despite an overall clean game with nine optimal moves, a large error occurred early via an unchallenged phony. Managing tile distribution and capitalizing on high-scoring lines secured a wide spread.

## Key Mistake Patterns & Top Takeaways

1. Avoid playing high-risk phonies like RESPIRER on turn two, as getting caught carries a severe penalty to win equity.
2. Monitor tile tracking closely in the pre-endgame to spot high-scoring multi-word opportunities such as NONIDEAL.
3. Maintain balanced racks by shedding heavy consonant or vowel clusters efficiently when board openings permit.

## Clock & Time-Trouble Review

Clock management was steady throughout the match, finishing with over four minutes remaining and no instances of time trouble. No inaccuracies were recorded as a result of rushed decisions.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`BIOORTY` — Optimal):** Played `8D BOOTY` (26) vs. Optimal `8D BOOTY` (26). Played 8D BOOTY for 26 points, keeping IR to establish a standard opening vowel-consonant balance.
- **Turn 2 (`EIPRRRS` — Large (16.1%)):** Played `11D R(E)SPIRER*` (0) vs. Optimal `H8 (Y)IRR` (7). Played 11D RESPIRER* for 0 points, which MAGPIE evaluated as a risky unchallenged phony that stayed on the board and lost the turn.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>H8 (Y)IRR</code> (7) | Rack: <code>EIPRRRS</code></summary>

  ![Turn 2 Board: H8 (Y)IRR](../boards/turn-02-H8-YIRR.svg)

  </details>

- **Turn 3 (`EIOUVWX` — Small (0.6%, -1.4 eq)):** Played `10J WOVE` (33) vs. Optimal `10J WOE` (29). Played 10J WOVE for 33 points, a small mistake that slightly degraded the leave compared to playing WOE.
- **Turn 4 (`EILORUX` — Optimal):** Played `14J XU` (54) vs. Optimal `14J XU` (54). Played 14J XU for 54 points, an optimal move maximizing the X multiplier while retaining EILOR.
- **Turn 5 (`?EILMOR` — Optimal | Clock: 18:30):** Played `15I gOMERIL` (94) vs. Optimal `15I gOMERIL` (94). Played 15I GOMERIL for 94 points using the blank, executing the optimal bingo to empty the rack.
- **Turn 6 (`AADDEST` — Optimal | Clock: 15:34):** Played `14M ETA` (27) vs. Optimal `14M ETA` (27). Played 14M ETA for 27 points, keeping ADDS to control duplicate letter distribution.
- **Turn 7 (`AADDLST` — Suboptimal (0.2%, +1.0 eq) | Clock: 13:44):** Played `9D A(D)D` (12) vs. Optimal `7H ADD` (12). Played 9D ADD for 12 points, maintaining board presence while retaining flexible drawing options.
- **Turn 8 (`ADGLSTT` — Optimal | Clock: 13:01):** Played `B12 (J)AG` (22) vs. Optimal `B12 (J)AG` (22). Played B12 JAG for 22 points, effectively utilizing the J power-tile.
- **Turn 9 (`DILPSTT` — Optimal | Clock: 12:40):** Played `O8 SPIT(Z)` (48) vs. Optimal `O8 SPIT(Z)` (48). Played O8 SPITZ for 48 points, cleanly unloading the high-value Z and keeping DLT.
- **Turn 10 (`AADFLNT` — Optimal | Clock: 10:39):** Played `C12 (E)TA` (16) vs. Optimal `C12 (E)TA` (16). Played C12 ETA for 16 points, making a safe continuation with the ADFLNT rack.
- **Turn 11 (`ADFFLNO` — Optimal | Clock: 9:15):** Played `7H OFF` (18) vs. Optimal `14F OD` (11). Played 7H OFF for 18 points, thinning out heavy duplicate F tiles from the rack.
- **Turn 12 (`ADILNNO` — Optimal | Clock: 7:39):** Played `5E INLAND` (21) vs. Optimal `L1 NONID(E)AL` (72). Played 5E INLAND for 21 points, missing the optimal NONIDEAL bingo line but maintaining a strong position.
- **Turn 13 (`IIOOSUY` — Suboptimal (+2 pts, -2.0 eq) | Clock: 6:15):** Played `14F OI` (9) vs. Optimal `N3 OI` (8). Played 14F OI for 9 points, entering the endgame phase with balanced control.
- **Turn 14 (`IOSUY` — Suboptimal (+1 pts, -1.0 eq) | Clock: 5:10):** Played `3A YOU` (18) vs. Optimal `4M (B)I` (4). Played 3A YOU for 18 points, reducing the IOSUY rack down to IS for the close.
- **Turn 15 (`IS` — Suboptimal (+6 pts, -6.0 eq) | Clock: 4:27):** Played `B7 SI` (10) vs. Optimal `N6 SI` (16). Played B7 SI for 10 points, completing the final endgame out-play.
