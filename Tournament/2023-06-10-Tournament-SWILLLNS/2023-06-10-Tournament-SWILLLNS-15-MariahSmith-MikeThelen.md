# Scrabble Game Analysis: Mariah Smith vs. Mike Thelen

- **Final Score:** Mariah Smith 480 – Mike Thelen 318
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 2 | 5.9% | 6/1/4 | 5.70 | 1462 | 5 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (82) | `IKORSTU` | `10H (Y)UK` (20, lv `IORST`) | `I2 TURKOIS` (70) | 19.6% | Large | 23:26 |
| 4 | MikeThelen | Early (74) | `AIIORST` | `8M AIR` (14, lv `IOST`) | `9A TARSIOI(D)` (61) | 11.5% | Large | - |
| 6 | MikeThelen | Early (68) | `EILOSTU` | `I10 (U)LU` (3, lv `EIOST`) | `K10 OU` (15, lv `EILST`) | 10.0% | Large | - |
| 8 | MikeThelen | Early (61) | `EEIORST` | `13D EROTISE` (64) | `13D EROTISE` (64) | 0.0% | - | - |
| 10 | MikeThelen | Early (50) | `AAAEEOR` | `12A AREAE` (18, lv `AO`) | `12A AREAE` (18, lv `AO`) | 0.0% | - | - |
| 12 | MikeThelen | Middle (40) | `AAEENOT` | `B6 AEON` (17, lv `AET`) | `M1 OATEN` (28, lv `AE`) | 4.2% | Medium | - |
| 14 | MikeThelen | Middle (33) | `AAEEIST` | `11K AE` (12, lv `AEIST`) | `B11 I(R)ATE` (15, lv `AES`) | 1.8% | Small | - |
| 16 | MikeThelen | Middle (29) | `AEISTTW` | `14E AW` (29, lv `EISTT`) | `C3 TWAITES` (93) | 21.1% | Large | 9:24 |
| 18 | MikeThelen | Middle (20) | `BEILSTT` | `A8 (JINGAL)LS` (48, lv `BEITT`) | `3B S(U)BTITLE` (62) | 1.1% | Small | 8:09 |
| 20 | MikeThelen | Middle (14) | `BEGIRTT` | `(Pass)` (0, lv `BEGIRTT`) | `J6 G(I)B` (21, lv `EIRTT`) | 1.0% | Small | - |
| 22 | MikeThelen | Middle (10) | `BEGIRTT` | `A1 BITTER` (29, lv `G`) | `J6 G(I)B` (21, lv `EIRTT`) | 0.0% | Small | 7:16 |
| 24 | MikeThelen | PEG (1) | `CEGMNTX` | `6J X(U)` (50, lv `CEGMNT`) | `J5 EX(I)T` (60, lv `CGMN`) | 0.0% (+4) | Small | 5:34 |
| 26 | MikeThelen | Endgame (0) | `CCEGMNT` | `2A (I)C(O)NE` (14) | `N7 (GI)GMEN` (16) | +2 pts | Small | 3:01 |

---

## High-Level Summary

MikeThelen lost to Mariah Smith 480-318 with an estimated ELO of 1462 and a mistake index of 5.70. The performance featured multiple large execution errors, including missing key high-scoring plays and bingos early in the game. Sub-optimal board management and defensive plays compounded the deficit, resulting in a severe spread loss.

## Key Mistake Patterns & Top Takeaways

1. Prioritize candidate moves that leverage power tiles and open scoring lanes; missing high-value plays like TURKOIS on turn 2 immediately cedes equity.
2. Avoid dumping heavy vowels or low-scoring consonant blocks into empty lanes when superior multi-tile developments or bingos are available.
3. Manage the pre-endgame and endgame phases by tracking remaining tiles closely rather than making soft dumps that surrender board tempo.

## Clock & Time-Trouble Review

Clock management remained stable with no moves executed in time trouble (<= 3:00 remaining), though significant time was consumed on turn 16 prior to a large mistake.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`IKORSTU` — Large (19.6%, -45.1 eq) | Clock: 23:26):** Played `10H (Y)UK` (20) vs. Optimal `I2 TURKOIS` (70). Playing (Y)UK for 20 points missed the optimal bingo TURKOIS for 70, resulting in a large equity and win probability loss.
- **Turn 4 (`AIIORST` — Large (11.5%, -26.2 eq)):** Played `8M AIR` (14) vs. Optimal `9A TARSIOI(D)` (61). Dropping AIR for 14 points squandered the AAIORST rack, missing TARSIOI(D) for 61 points.
- **Turn 6 (`EILOSTU` — Large (10.0%, -21.5 eq)):** Played `I10 (U)LU` (3) vs. Optimal `K10 OU` (15). Playing (U)LU for 3 points was an inefficient dump that sacrificed board position compared to playing OU.
- **Turn 8 (`EEIORST` — Optimal):** Played `13D EROTISE` (64) vs. Optimal `13D EROTISE` (64). Executing EROTISE for 64 points correctly capitalized on the EEIORST rack for optimal output.
- **Turn 10 (`AAAEEOR` — Optimal):** Played `12A AREAE` (18) vs. Optimal `12A AREAE` (18). Retaining the AAAEEOR rack with AREAE for 18 points matched the engine evaluation under difficult rack constraints.
- **Turn 12 (`AAEENOT` — Medium (4.2%, -16.1 eq)):** Played `B6 AEON` (17) vs. Optimal `M1 OATEN` (28). Playing AEON for 17 points was a medium mistake that missed the higher-scoring OATEN.
- **Turn 14 (`AAEEIST` — Small (1.8%, --4.2 eq)):** Played `11K AE` (12) vs. Optimal `B11 I(R)ATE` (15). Playing AE for 12 points was a small inaccuracy compared to setting up I(R)ATE.
- **Turn 16 (`AEISTTW` — Large (21.1%, -55.7 eq) | Clock: 9:24):** Played `14E AW` (29) vs. Optimal `C3 TWAITES` (93). Playing AW for 29 points after heavy clock consumption missed the massive TWAITES bingo for 93 points.
- **Turn 18 (`BEILSTT` — Small (1.1%, -26.5 eq) | Clock: 8:09):** Played `A8 (JINGAL)LS` (48) vs. Optimal `3B S(U)BTITLE` (62). Extending (JINGAL)LS for 48 points was a reasonable alternative, though S(U)BTITLE offered higher equity.
- **Turn 20 (`BEGIRTT` — Small (1.0%, -58.7 eq)):** Played `(Pass)` (0) vs. Optimal `J6 G(I)B` (21). Passing on this turn was a minor inaccuracy given that G(I)B remained available for positive score and tempo.
- **Turn 22 (`BEGIRTT` — Small (0.0%, -12.7 eq) | Clock: 7:16):** Played `A1 BITTER` (29) vs. Optimal `J6 G(I)B` (21). Playing BITTER for 29 points recovered from the previous pass while maintaining a workable endgame structure.
- **Turn 24 (`CEGMNTX` — Small (0.0% (+4), -3.5 eq) | Clock: 5:34):** Played `6J X(U)` (50) vs. Optimal `J5 EX(I)T` (60). Dropping X(U) for 50 points in the pre-endgame traded a small amount of spread compared to EX(I)T.
- **Turn 26 (`CCEGMNT` — Small (+2 pts) | Clock: 3:01):** Played `2A (I)C(O)NE` (14) vs. Optimal `N7 (GI)GMEN` (16). Closing out the endgame with (I)C(O)NE for 14 points was a minor deviation from (GI)GMEN in the final phase.
