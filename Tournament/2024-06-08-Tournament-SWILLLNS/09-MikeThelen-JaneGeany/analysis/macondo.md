# Scrabble Game Analysis: Mike Thelen vs. Jane Geany

- **Final Score:** Mike Thelen 480 – Jane Geany 294
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 15 | 10 | 0.0% | 4/0/1 | 1.80 | 1975 | 3 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `BIOORTY` | `8D BOOTY` (26, lv `IR`) | `8D BOOTY` (26, lv `IR`) | 0.0% | - | - |
| 2 | MikeThelen | Early (76) | `EIPRRRS` | `11D R(E)SPIRER` (70) | `11D R(E)SPIRER` (70) | 0.0% | - | - |
| 3 | MikeThelen | Early (68) | `EIOUVWX` | `10J WOVE` (33, lv `IUX`) | `10J WOE` (29, lv `IUVX`) | 0.0% | - | - |
| 4 | MikeThelen | Early (57) | `EILORUX` | `14J XU` (54, lv `EILOR`) | `14J XU` (54, lv `EILOR`) | 0.0% | - | - |
| 5 | MikeThelen | Early (52) | `?EILMOR` | `15I gOMERIL` (94) | `15I gOMERIL` (94) | 0.0% | - | 18:30 |
| 6 | MikeThelen | Middle (41) | `AADDEST` | `14M ETA` (27, lv `ADDS`) | `14M ETA` (27, lv `ADDS`) | 0.0% | - | 15:34 |
| 7 | MikeThelen | Middle (35) | `AADDLST` | `9D A(D)D` (12, lv `ADLST`) | `9D A(D)D` (12, lv `ADLST`) | 0.0% | - | 13:44 |
| 8 | MikeThelen | Middle (31) | `ADGLSTT` | `B12 (J)AG` (22, lv `DLSTT`) | `B12 (J)AG` (22, lv `DLSTT`) | 0.0% | - | 13:01 |
| 9 | MikeThelen | Middle (26) | `DILPSTT` | `O8 SPIT(Z)` (48, lv `DLT`) | `O8 SPIT(Z)` (48, lv `DLT`) | 0.0% | - | 12:40 |
| 10 | MikeThelen | Middle (22) | `AADFLNT` | `C12 (E)TA` (16, lv `ADFLN`) | `C12 (E)TA` (16, lv `ADFLN`) | 0.0% | - | 10:39 |
| 11 | MikeThelen | Middle (17) | `ADFFLNO` | `7H OFF` (18, lv `ADLN`) | `6B DO` (12, lv `AFFLN`) | -0.0% | Small | 9:15 |
| 12 | MikeThelen | Middle (10) | `ADILNNO` | `5E INLAND` (21, lv `O`) | `L1 NONID(E)AL` (72) | 0.0% | Large | 7:39 |
| 13 | MikeThelen | Endgame (0) | `IIOOSUY` | `14F OI` (9) | `N3 OI` (8) | +2 pts | Small | 6:15 |
| 14 | MikeThelen | Endgame (0) | `IOSUY` | `3A YOU` (18) | `4M (B)I` (4) | +1 pts | Small | 5:10 |
| 15 | MikeThelen | Endgame (0) | `IS` | `B7 SI` (10) | `N6 SI` (16) | +6 pts | Small | 4:27 |

---

## High-Level Summary

Mike Thelen defeated Jane Geany 480 to 294 across 15 turns. The engine evaluation identifies an estimated ELO of 1975 with a mistake index of 1.80, consisting of four small mistakes and one large mistake. Despite securing a decisive victory, the player missed critical opportunities in the mid-game and endgame phases.

## Key Mistake Patterns & Top Takeaways

1. Prioritize deep board vision in the late-middle game to avoid missing high-scoring bingos like NONIDEAL.
2. Manage duplicate consonant handling carefully, ensuring that auxiliary low-scoring plays don't sacrifice massive board equity.
3. Monitor endgame out rack permutations precisely to capture maximum points on final tile placements.

## Clock & Time-Trouble Review

Clock usage was steady throughout, with ample time maintained above the three-minute threshold on every turn. No mistakes can be attributed to time trouble, as decisions were paced reasonably across all phases.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`BIOORTY` — Optimal):** Played `8D BOOTY` (26) vs. Optimal `8D BOOTY` (26). Played 8D BOOTY for 26 points, leaving IR, which is an optimal start to balance vowels and establish early board position.
- **Turn 2 (`EIPRRRS` — Optimal):** Played `11D R(E)SPIRER` (70) vs. Optimal `11D R(E)SPIRER` (70). Played 11D R(E)SPIRER for 70 points with an empty leave, perfectly executing the bingo with no equity loss.
- **Turn 3 (`EIOUVWX` — Optimal):** Played `10J WOVE` (33) vs. Optimal `10J WOE` (29). Played 10J WOVE for 33 points, leaving IUX instead of the engine line WOE for 29, incurring a minor equity loss of 1.11.
- **Turn 4 (`EILORUX` — Optimal):** Played `14J XU` (54) vs. Optimal `14J XU` (54). Played 14J XU for 54 points, leaving EILOR, retaining optimal vowel-consonant equilibrium after dumping the X.
- **Turn 5 (`?EILMOR` — Optimal | Clock: 18:30):** Played `15I gOMERIL` (94) vs. Optimal `15I gOMERIL` (94). Played 15I gOMERIL for 94 points using the blank, securing an optimal top-engine play with an empty leave.
- **Turn 6 (`AADDEST` — Optimal | Clock: 15:34):** Played `14M ETA` (27) vs. Optimal `14M ETA` (27). Played 14M ETA for 27 points, leaving ADDS, properly keeping the duplicate D structure under control.
- **Turn 7 (`AADDLST` — Optimal | Clock: 13:44):** Played `9D A(D)D` (12) vs. Optimal `9D A(D)D` (12). Played 9D A(D)D for 12 points, leaving ADLST, maintaining optimal equity in a stagnant board position.
- **Turn 8 (`ADGLSTT` — Optimal | Clock: 13:01):** Played `B12 (J)AG` (22) vs. Optimal `B12 (J)AG` (22). Played B12 (J)AG for 22 points, leaving DLSTT, finding the precise top-engine continuation to leverage the J.
- **Turn 9 (`DILPSTT` — Optimal | Clock: 12:40):** Played `O8 SPIT(Z)` (48) vs. Optimal `O8 SPIT(Z)` (48). Played O8 SPIT(Z) for 48 points, leaving DLT, executing the optimal Z-play to maximize score and leave quality.
- **Turn 10 (`AADFLNT` — Optimal | Clock: 10:39):** Played `C12 (E)TA` (16) vs. Optimal `C12 (E)TA` (16). Played C12 (E)TA for 16 points, leaving ADFLN, accurately playing the top-rated candidate.
- **Turn 11 (`ADFFLNO` — Small (-0.0%, -3.8 eq) | Clock: 9:15):** Played `7H OFF` (18) vs. Optimal `6B DO` (12). Played 7H OFF for 18 points, leaving ADLN, resulting in a small mistake that lost 3.84 equity compared to 6B DO.
- **Turn 12 (`ADILNNO` — Large (0.0%, -53.1 eq) | Clock: 7:39):** Played `5E INLAND` (21) vs. Optimal `L1 NONID(E)AL` (72). Played 5E INLAND for 21 points, committing a large mistake by missing the bingo L1 NONID(E)AL for 72 points and forfeiting 53.14 equity.

  <details>
  <summary>Board on Turn 12 — Optimal: <code>L1 NONID(E)AL</code> (72) | Rack: <code>ADILNNO</code></summary>

  ![Turn 12 Board: L1 NONID(E)AL](../boards/turn-12-L1-NONIDEAL.svg)

  </details>

- **Turn 13 (`IIOOSUY` — Small (+2 pts) | Clock: 6:15):** Played `14F OI` (9) vs. Optimal `N3 OI` (8). Played 14F OI for 9 points in the endgame, registering a small mistake in tile placement precision.
- **Turn 14 (`IOSUY` — Small (+1 pts) | Clock: 5:10):** Played `3A YOU` (18) vs. Optimal `4M (B)I` (4). Played 3A YOU for 18 points, making a small endgame inaccuracy by failing to optimize out-rack values.
- **Turn 15 (`IS` — Small (+6 pts) | Clock: 4:27):** Played `B7 SI` (10) vs. Optimal `N6 SI` (16). Played B7 SI for 10 points on the final turn, executing a small inaccuracy by missing N6 SI for 16 points.
