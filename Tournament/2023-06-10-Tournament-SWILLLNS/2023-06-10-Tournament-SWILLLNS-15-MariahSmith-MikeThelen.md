# Scrabble Game Analysis: Mariah Smith vs. Mike Thelen

- **Final Score:** Mariah Smith 480 – Mike Thelen 318
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 2 | 3.3% | 6/2/3 | 5.20 | 1525 | 3 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (82) | `IKORSTU` | `10H (Y)UK` (20, lv `IORST`) | `I2 TURKOIS` (70) | 19.2% | Large | 23:26 |
| 4 | MikeThelen | Early (74) | `AIIORST` | `8M AIR` (14, lv `IOST`) | `9J OI` (8, lv `AIRST`) | 3.9% | Medium | - |
| 6 | MikeThelen | Early (68) | `EILOSTU` | `I10 (U)LU` (3, lv `EIOST`) | `5K (Y)OU` (6, lv `EILST`) | 7.8% | Large | - |
| 8 | MikeThelen | Early (61) | `EEIORST` | `13D EROTISE` (64) | `13D EROTISE` (64) | 0.0% | - | - |
| 10 | MikeThelen | Early (50) | `AAAEEOR` | `12A AREAE` (18, lv `AO`) | `12A AREAE` (18, lv `AO`) | 0.0% | - | - |
| 12 | MikeThelen | Middle (40) | `AAEENOT` | `B6 AEON` (17, lv `AET`) | `M1 EATEN` (28, lv `AO`) | 3.4% | Medium | - |
| 14 | MikeThelen | Middle (33) | `AAEEIST` | `11K AE` (12, lv `AEIST`) | `B11 I(R)ATE` (15, lv `AES`) | 1.7% | Small | - |
| 16 | MikeThelen | Middle (29) | `AEISTTW` | `14E AW` (29, lv `EISTT`) | `O1 W(A)T` (29, lv `AEIST`) | 2.8% | Small | 9:24 |
| 18 | MikeThelen | Middle (20) | `BEILSTT` | `A8 (JINGAL)LS` (48, lv `BEITT`) | `3B S(U)BTITLE` (62) | 1.0% | Small | 8:09 |
| 20 | MikeThelen | Middle (14) | `BEGIRTT` | `(Pass)` (0, lv `BEGIRTT`) | `A1 BITTER` (29, lv `G`) | 0.3% | Large | - |
| 22 | MikeThelen | Middle (10) | `BEGIRTT` | `A1 BITTER` (29, lv `G`) | `2B B(O)G` (12, lv `EIRTT`) | 0.0% | Small | 7:16 |
| 24 | MikeThelen | PEG (1) | `CEGMNTX` | `6J X(U)` (50, lv `CEGMNT`) | `J5 EX(I)T` (60, lv `CGMN`) | 0.0% (+1) | Small | 5:34 |
| 26 | MikeThelen | Endgame (0) | `CCEGMNT` | `2A (I)C(O)NE` (14) | `15F TEC` (21) | +3 pts | Small | 3:01 |

---

## High-Level Summary

Mike Thelen lost to Mariah Smith 480-318, finishing with a mistake index of 5.2 and an estimated ELO of 1525. The performance featured three large errors and two medium errors, significantly degrading equity and win probability across the match. Suboptimal tile management, particularly failing to capitalize on bingo opportunities and inaccurate pre-endgame transitions, contributed to the heavy spread loss.

## Key Mistake Patterns & Top Takeaways

1. Avoid dumping high-value power tiles for low scores when superior scoring and rack-clearing lines like TURKOIS are available.
2. Maintain tile equilibrium in the pre-endgame to prevent missing high-scoring extensions and forcing unforced passes.
3. Manage clock allocation more evenly across the middle game to avoid heavy time expenditure that can precipitate critical errors.

## Clock & Time-Trouble Review

Clock management was uneven, highlighted by heavy time expenditure of 842 seconds on turn 16 leading up to time pressure by turn 26. Although direct time-trouble flags did not trigger until the final stages, the lack of time buffer likely contributed to inaccuracies in complex positions.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`IKORSTU` — Large (19.2%, -43.7 eq) | Clock: 23:26):** Played `10H (Y)UK` (20) vs. Optimal `I2 TURKOIS` (70). Played (Y)UK for 20 points instead of the high-scoring bingo TURKOIS, severely sacrificing win equity and board dominance early.
- **Turn 4 (`AIIORST` — Medium (3.9%, -8.5 eq)):** Played `8M AIR` (14) vs. Optimal `9J OI` (8). Retained AIRST while playing AIR for 14 points, yielding a medium mistake by undervaluing board position for a minimal score.
- **Turn 6 (`EILOSTU` — Large (7.8%, -17.1 eq)):** Played `I10 (U)LU` (3) vs. Optimal `5K (Y)OU` (6). Dumped ULU for 3 points, missing the optimal counter-play (Y)OU and incurring a large equity loss through poor rack management.
- **Turn 8 (`EEIORST` — Optimal):** Played `13D EROTISE` (64) vs. Optimal `13D EROTISE` (64). Executed the optimal bingo EROTISE for 64 points, efficiently clearing the rack with zero equity loss.
- **Turn 10 (`AAAEEOR` — Optimal):** Played `12A AREAE` (18) vs. Optimal `12A AREAE` (18). Played AREAE for 18 points, matching the engine top choice to navigate a heavily vowel-heavy rack.
- **Turn 12 (`AAEENOT` — Medium (3.4%, -15.3 eq)):** Played `B6 AEON` (17) vs. Optimal `M1 EATEN` (28). Played AEON for 17 points, registering a medium mistake by missing EATEN which offered superior scoring and a better leave.
- **Turn 14 (`AAEEIST` — Small (1.7%, --4.4 eq)):** Played `11K AE` (12) vs. Optimal `B11 I(R)ATE` (15). Played AE for 12 points, a small inaccuracy compared to the optimal I(R)ATE line.
- **Turn 16 (`AEISTTW` — Small (2.8%, -7.0 eq) | Clock: 9:24):** Played `14E AW` (29) vs. Optimal `O1 W(A)T` (29). Played AW for 29 points after heavy clock consumption, registering a small mistake while slightly trailing the top candidate W(A)T.
- **Turn 18 (`BEILSTT` — Small (1.0%, -30.9 eq) | Clock: 8:09):** Played `A8 (JINGAL)LS` (48) vs. Optimal `3B S(U)BTITLE` (62). Played (JINGAL)LS for 48 points, a small accuracy loss compared to S(U)BTITLE which maximized scoring and leave.
- **Turn 20 (`BEGIRTT` — Large (0.3%, -57.3 eq)):** Played `(Pass)` (0) vs. Optimal `A1 BITTER` (29). Passed on a critical late-game turn, resulting in a large equity and spread loss when BITTER was available.
- **Turn 22 (`BEGIRTT` — Small (0.0%, -0.8 eq) | Clock: 7:16):** Played `A1 BITTER` (29) vs. Optimal `2B B(O)G` (12). Recovered by playing BITTER for 29 points, a minor deviation from B(O)G with negligible impact.
- **Turn 24 (`CEGMNTX` — Small (0.0% (+1), -0.6 eq) | Clock: 5:34):** Played `6J X(U)` (50) vs. Optimal `J5 EX(I)T` (60). Played X(U) for 50 points in the pre-endgame, a small accuracy drop compared to EX(I)T.
- **Turn 26 (`CCEGMNT` — Small (+3 pts) | Clock: 3:01):** Played `2A (I)C(O)NE` (14) vs. Optimal `15F TEC` (21). Played (I)C(O)NE for 14 points in the endgame, a small sub-optimal local sequence compared to TEC.
