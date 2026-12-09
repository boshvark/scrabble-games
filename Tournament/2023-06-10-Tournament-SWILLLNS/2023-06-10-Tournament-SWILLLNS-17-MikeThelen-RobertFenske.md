# Scrabble Game Analysis: Mike Thelen vs. Robert Fenske

- **Final Score:** Mike Thelen 448 – Robert Fenske 364
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 4 | 1.4% | 7/2/0 | 2.40 | 1883 | 3 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `EEORSTT` | `8G ROSETTE` (66) | `8D TETROSE` (66) | 0.0% | - | 24:01 |
| 3 | MikeThelen | Early (79) | `?ILOOTW` | `M3 WOOLI(E)sT` (72) | `M3 WOOLI(E)sT` (72) | 0.0% | - | 22:50 |
| 5 | MikeThelen | Early (68) | `BILMNRR` | `5I LIMB(O)` (18, lv `NRR`) | `4L B(O)RM` (22, lv `ILNR`) | 0.8% | Small | - |
| 7 | MikeThelen | Early (60) | `AHNRRRY` | `H7 (LO)RRY` (8, lv `AHNR`) | `N9 HARRY` (21, lv `NR`) | 2.5% | Small | 18:52 |
| 9 | MikeThelen | Early (50) | `ACFHINR` | `A5 FRANC(S)` (33, lv `HI`) | `A4 FARCIN(S)` (48, lv `H`) | 5.8% | Medium | - |
| 11 | MikeThelen | Middle (42) | `AEHINOQ` | `O1 QI` (36, lv `AEHNO`) | `O1 QIN` (45, lv `AEHO`) | 2.6% | Small | 15:05 |
| 13 | MikeThelen | Middle (36) | `?AAEHNO` | `A12 (J)ANE` (33, lv `?AHO`) | `A12 (J)ANE` (33, lv `?AHO`) | 0.0% | - | 13:04 |
| 15 | MikeThelen | Middle (29) | `?AHHNOO` | `4J OH` (14, lv `?AHNO`) | `4K HO(OD)` (31, lv `?AHNO`) | 1.1% | Small | 10:30 |
| 17 | MikeThelen | Middle (24) | `?AEHNOY` | `N10 HONEY` (52, lv `?A`) | `N9 HAEmONY` (87) | 0.2% | Small | 8:53 |
| 19 | MikeThelen | Middle (12) | `?ABEFGN` | `D14 EF` (20, lv `?ABGN`) | `O7 GANEF` (39, lv `?B`) | 2.6% | Small | 6:23 |
| 21 | MikeThelen | EarlyPE (6) | `?ABGKNU` | `O8 BUsK` (39, lv `AGN`) | `K10 BANK` (35, lv `?GU`) | 0.0% | Small | 3:15 |
| 23 | MikeThelen | Endgame (0) | `AGGINWZ` | `3A W(I)Z` (30) | `5A (FA)ZING` (38) | +15 pts | Medium | ⏱️ 1:13 |
| 25 | MikeThelen | Endgame (0) | `AGGIN` | `4B (V)ANG` (27) | `4B (V)ANG` (27) | 0.0% | - | ⏱️ 0:23 |

---

## High-Level Summary

MikeThelen defeated Robert Fenske 448-364 in a CSW24 match. The engine evaluation noted an estimated ELO of 1883 with a mistake index of 2.4, featuring seven small mistakes and two medium mistakes across 13 turns. Overall accuracy was solid, though several sub-optimal rack management and endgame transitions cost valuable spread.

## Key Mistake Patterns & Top Takeaways

1. Prioritize cleaner rack leaves over immediate high-scoring plays when holding power tiles or uneven vowel/consonant distributions.
2. Pay close attention to board geometry and opening access lanes to prevent handing opponents easy high-scoring counter-play.
3. Manage clock reserves more evenly in the middle game to avoid rushing crucial pre-endgame and endgame decisions.

## Clock & Time-Trouble Review

Clock management showed steady consumption in the early and middle phases, but heavy time usage led to time trouble in the late endgame where remaining time dropped below 3:00. This late clock pressure contributed to inaccuracies during the final turn exchanges.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EEORSTT` — Optimal | Clock: 24:01):** Played `8G ROSETTE` (66) vs. Optimal `8D TETROSE` (66). Played 8G ROSETTE for 66 points, matching the top score of TETROSE while maintaining an even board presence.
- **Turn 3 (`?ILOOTW` — Optimal | Clock: 22:50):** Played `M3 WOOLI(E)sT` (72) vs. Optimal `M3 WOOLI(E)sT` (72). Executed the optimal M3 WOOLI(E)ST for 72 points, leveraging the blank effectively to secure strong equity.
- **Turn 5 (`BILMNRR` — Small (0.8%, -6.4 eq)):** Played `5I LIMB(O)` (18) vs. Optimal `4L B(O)RM` (22). Played 5I LIMB(O) for 18 points, a small mistake that missed the superior 4L B(O)RM to retain better structural balance.
- **Turn 7 (`AHNRRRY` — Small (2.5%, -12.4 eq) | Clock: 18:52):** Played `H7 (LO)RRY` (8) vs. Optimal `N9 HARRY` (21). Dropped H7 (LO)RRY for 8 points, a small mistake missing N9 HARRY which yielded a better score and leave.
- **Turn 9 (`ACFHINR` — Medium (5.8%, -16.2 eq)):** Played `A5 FRANC(S)` (33) vs. Optimal `A4 FARCIN(S)` (48). Played A5 FRANC(S) for 33 points, registering a medium mistake by missing the stronger A4 FARCIN(S).
- **Turn 11 (`AEHINOQ` — Small (2.6%, -9.5 eq) | Clock: 15:05):** Played `O1 QI` (36) vs. Optimal `O1 QIN` (45). Played O1 QI for 36 points, a small inaccuracy compared to O1 QIN which would have returned a better leave.
- **Turn 13 (`?AAEHNO` — Optimal | Clock: 13:04):** Played `A12 (J)ANE` (33) vs. Optimal `A12 (J)ANE` (33). Played A12 (J)ANE for 33 points, finding the optimal move to utilize the J tile efficiently.
- **Turn 15 (`?AHHNOO` — Small (1.1%, -17.0 eq) | Clock: 10:30):** Played `4J OH` (14) vs. Optimal `4K HO(OD)` (31). Played 4J OH for 14 points, a small mistake that left better scoring options like 4K HO(OD) on the board.
- **Turn 17 (`?AEHNOY` — Small (0.2%, -8.9 eq) | Clock: 8:53):** Played `N10 HONEY` (52) vs. Optimal `N9 HAEmONY` (87). Played N10 HONEY for 52 points, a small mistake relative to N9 HAEmONY which captured significantly more points.
- **Turn 19 (`?ABEFGN` — Small (2.6%, -15.0 eq) | Clock: 6:23):** Played `D14 EF` (20) vs. Optimal `O7 GANEF` (39). Played D14 EF for 20 points, a small mistake that missed the higher-scoring O7 GANEF.
- **Turn 21 (`?ABGKNU` — Small (0.0%, -5.0 eq) | Clock: 3:15):** Played `O8 BUsK` (39) vs. Optimal `K10 BANK` (35). Played O8 BUsK for 39 points under declining clock time, a minor sub-optimal choice compared to K10 BANK.
- **Turn 23 (`AGGINWZ` — Medium (+15 pts) | Clock: 1:13 (Time Trouble)):** Played `3A W(I)Z` (30) vs. Optimal `5A (FA)ZING` (38). Played 3A W(I)Z for 30 points in time trouble, committing a medium mistake that missed the optimal 5A (FA)ZING line.
- **Turn 25 (`AGGIN` — Optimal | Clock: 0:23 (Time Trouble)):** Played `4B (V)ANG` (27) vs. Optimal `4B (V)ANG` (27). Played 4B (V)ANG for 27 points, executing the optimal endgame play under strict time pressure.
