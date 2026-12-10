# Scrabble Game Analysis: Mike Thelen vs. Jane Geany

- **Final Score:** Mike Thelen 480 – Jane Geany 294
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 15 | 10 | 0.0% | 4/0/1 | 1.80 | 1975 | 3 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `BIOORTY` | `8D BOOTY` (26, lv `IR`) | `8D BOOTY` (26, lv `IR`) | 0.0% | - | - |
| 3 | MikeThelen | Early (76) | `EIPRRRS` | `11D R(E)SPIRER` (70) | `11D R(E)SPIRER` (70) | 0.0% | - | - |
| 5 | MikeThelen | Early (68) | `EIOUVWX` | `10J WOVE` (33, lv `IUX`) | `10J WOE` (29, lv `IUVX`) | 0.0% | - | - |
| 7 | MikeThelen | Early (57) | `EILORUX` | `14J XU` (54, lv `EILOR`) | `14J XU` (54, lv `EILOR`) | 0.0% | - | - |
| 9 | MikeThelen | Early (52) | `?EILMOR` | `15I gOMERIL` (94) | `15I gOMERIL` (94) | 0.0% | - | 18:30 |
| 11 | MikeThelen | Middle (41) | `AADDEST` | `14M ETA` (27, lv `ADDS`) | `14M ETA` (27, lv `ADDS`) | 0.0% | - | 15:34 |
| 13 | MikeThelen | Middle (35) | `AADDLST` | `9D A(D)D` (12, lv `ADLST`) | `9D A(D)D` (12, lv `ADLST`) | 0.0% | - | 13:44 |
| 15 | MikeThelen | Middle (31) | `ADGLSTT` | `B12 (J)AG` (22, lv `DLSTT`) | `B12 (J)AG` (22, lv `DLSTT`) | 0.0% | - | 13:01 |
| 17 | MikeThelen | Middle (26) | `DILPSTT` | `O8 SPIT(Z)` (48, lv `DLT`) | `O8 SPIT(Z)` (48, lv `DLT`) | 0.0% | - | 12:40 |
| 19 | MikeThelen | Middle (22) | `AADFLNT` | `C12 (E)TA` (16, lv `ADFLN`) | `C12 (E)TA` (16, lv `ADFLN`) | 0.0% | - | 10:39 |
| 21 | MikeThelen | Middle (17) | `ADFFLNO` | `7H OFF` (18, lv `ADLN`) | `6B DO` (12, lv `AFFLN`) | -0.0% | Small | 9:15 |
| 23 | MikeThelen | Middle (10) | `ADILNNO` | `5E INLAND` (21, lv `O`) | `L1 NONID(E)AL` (72) | 0.0% | Large | 7:39 |
| 25 | MikeThelen | Endgame (0) | `IIOOSUY` | `14F OI` (9) | `N3 OI` (8) | +2 pts | Small | 6:15 |
| 27 | MikeThelen | Endgame (0) | `IOSUY` | `3A YOU` (18) | `4M (B)I` (4) | +1 pts | Small | 5:10 |
| 29 | MikeThelen | Endgame (0) | `IS` | `B7 SI` (10) | `N6 SI` (16) | +6 pts | Small | 4:27 |

---

## High-Level Summary

MikeThelen defeated JaneGeany 480 to 294 in a 15-turn game evaluated at an estimated 1975 ELO level. The player registered an engine mistake index of 1.8 across four small errors and one large error. The primary execution flaw was missing a major endgame-converting play, though overall board dominance ensured a comfortable victory.

## Key Mistake Patterns & Top Takeaways

1. Always scan the board thoroughly for high-scoring extensions or outplays in the pre-endgame phase; missing a 72-point play like NONIDEAL severely impacts spread preservation.
2. Prioritize consonant and vowel balance over marginal score gains when dumping duplicate low-value tiles, as seen in the turn 21 OFF vs. DO decision.
3. Maintain disciplined tile tracking through the late middle game to optimize endgame positioning and card-counting accuracy.

## Clock & Time-Trouble Review

Clock management was steady throughout the match, with over four minutes remaining by the endgame phase and zero occurrences of time trouble. No mistakes were directly attributable to rushed clock usage.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`BIOORTY` — Optimal):** Played `8D BOOTY` (26) vs. Optimal `8D BOOTY` (26). Played 8D BOOTY for 26 points leaving IR, matching the optimal line.
- **Turn 3 (`EIPRRRS` — Optimal):** Played `11D R(E)SPIRER` (70) vs. Optimal `11D R(E)SPIRER` (70). Executed the optimal bingo 11D RESPIRER for 70 points, emptying the rack cleanly.
- **Turn 5 (`EIOUVWX` — Optimal):** Played `10J WOVE` (33) vs. Optimal `10J WOE` (29). Played 10J WOVE for 33 points, a minor deviation yielding an equity loss of 1.11 compared to WOE.
- **Turn 7 (`EILORUX` — Optimal):** Played `14J XU` (54) vs. Optimal `14J XU` (54). Played 14J XU for 54 points with an optimal leave of EILOR.
- **Turn 9 (`?EILMOR` — Optimal | Clock: 18:30):** Played `15I gOMERIL` (94) vs. Optimal `15I gOMERIL` (94). Played the optimal bingo 15I GOMERIL for 94 points, maintaining a commanding win probability.
- **Turn 11 (`AADDEST` — Optimal | Clock: 15:34):** Played `14M ETA` (27) vs. Optimal `14M ETA` (27). Played 14M ETA for 27 points, retaining ADDS for defensive flexibility.
- **Turn 13 (`AADDLST` — Optimal | Clock: 13:44):** Played `9D A(D)D` (12) vs. Optimal `9D A(D)D` (12). Played 9D ADD for 12 points, holding ADLST in a blocked board state.
- **Turn 15 (`ADGLSTT` — Optimal | Clock: 13:01):** Played `B12 (J)AG` (22) vs. Optimal `B12 (J)AG` (22). Played B12 JAG for 22 points, executing the optimal line for the given rack.
- **Turn 17 (`DILPSTT` — Optimal | Clock: 12:40):** Played `O8 SPIT(Z)` (48) vs. Optimal `O8 SPIT(Z)` (48). Played O8 SPITZ for 48 points, maximizing both the score and leave DLT.
- **Turn 19 (`AADFLNT` — Optimal | Clock: 10:39):** Played `C12 (E)TA` (16) vs. Optimal `C12 (E)TA` (16). Played C12 ETA for 16 points, retaining ADFLN cleanly.
- **Turn 21 (`ADFFLNO` — Small (-0.0%, -3.8 eq) | Clock: 9:15):** Played `7H OFF` (18) vs. Optimal `6B DO` (12). Played 7H OFF for 18 points, committing a small mistake by chasing immediate points over the safer 6B DO leave of AFFLN.
- **Turn 23 (`ADILNNO` — Large (0.0%, -53.1 eq) | Clock: 7:39):** Played `5E INLAND` (21) vs. Optimal `L1 NONID(E)AL` (72). Played 5E INLAND for 21 points, committing a large mistake by missing the high-scoring L1 NONIDEAL line which cost 53 equity points.
- **Turn 25 (`IIOOSUY` — Small (+2 pts) | Clock: 6:15):** Played `14F OI` (9) vs. Optimal `N3 OI` (8). Played 14F OI for 9 points in the endgame, incurring a small spread loss of 2.
- **Turn 27 (`IOSUY` — Small (+1 pts) | Clock: 5:10):** Played `3A YOU` (18) vs. Optimal `4M (B)I` (4). Played 3A YOU for 18 points during the endgame phase, registering a small 1-point spread loss.
- **Turn 29 (`IS` — Small (+6 pts) | Clock: 4:27):** Played `B7 SI` (10) vs. Optimal `N6 SI` (16). Played B7 SI for 10 points on the final turn, dropping 6 points of spread compared to N6 SI.
