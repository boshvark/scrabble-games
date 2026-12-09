# Scrabble Game Analysis: Frances Shaw vs. Mike Thelen

- **Final Score:** Frances Shaw 328 – Mike Thelen 482
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 15 | 4 | 3.3% | 3/5/3 | 6.10 | 1412 | 3 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (83) | `?BCEIOR` | `9I aEROBIC` (66) | `J2 BRIOChE` (85) | 9.3% | Large | - |
| 4 | MikeThelen | Early (74) | `AGISTTU` | `G8 (J)UG` (12, lv `AISTT`) | `7I AGUTI` (13, lv `ST`) | 3.5% | Medium | 18:50 |
| 6 | MikeThelen | Early (70) | `AEISTTW` | `K7 WA(R)TIEST` (72) | `11E TWAITES` (102) | 9.4% | Large | - |
| 8 | MikeThelen | Early (56) | `AADEFIN` | `12D FAD` (31, lv `AEIN`) | `12D FAD` (31, lv `AEIN`) | 0.0% | - | 14:49 |
| 10 | MikeThelen | Early (51) | `AAEINST` | `6E TAENIAS` (73) | `13G ENTA(S)IAS` (85) | 6.4% | Medium | 13:20 |
| 12 | MikeThelen | Middle (42) | `DIQTVYZ` | `5D TIZ` (39, lv `DQVY`) | `5D VIZY` (58, lv `DQT`) | 6.6% | Medium | 11:09 |
| 14 | MikeThelen | Middle (36) | `DEHNQVY` | `I5 Q(I)` (11, lv `DEHNVY`) | `N12 VEND` (20, lv `HQY`) | 3.6% | Medium | - |
| 16 | MikeThelen | Middle (32) | `ADEHNVY` | `2A YEH` (35, lv `ADNV`) | `13E NAV` (19, lv `DEHY`) | 4.2% | Medium | 7:58 |
| 18 | MikeThelen | Middle (28) | `ADLNORV` | `1A (O)RAD` (22, lv `LNOV`) | `H11 (E)LVAN` (27, lv `DOR`) | 0.6% | Small | 6:01 |
| 20 | MikeThelen | Middle (23) | `?GLNOTV` | `N6 GO` (11, lv `?LNTV`) | `10D NOG(G)` (30, lv `?LTV`) | 1.7% | Small | 5:02 |
| 22 | MikeThelen | Middle (18) | `?HLNTUV` | `13C NTH` (26, lv `?LUV`) | `13C NTH` (26, lv `?LUV`) | 0.0% | - | 4:43 |
| 24 | MikeThelen | Middle (11) | `?LNUUVV` | `(exch LVVUU)` (0) | `3F VULVa` (16, lv `NU`) | 0.4% | Small | 3:45 |
| 26 | MikeThelen | Middle (10) | `?AEILNO` | `10C ALON(G)` (32, lv `?EI`) | `H11 (E)LAIN` (18, lv `?EO`) | 0.0% | - | ⏱️ 2:06 |
| 28 | MikeThelen | EarlyPE (2) | `?AEISVV` | `1I SAVVIE(R)` (17, lv `?`) | `C13 (N)A` (2, lv `?EISVV`) | +52 pts | Large | - |
| 30 | MikeThelen | Endgame (0) | `?GT` | `7D ToG` (22) | `7D TeG` (22) | 0.0% | - | - |

---

## High-Level Summary

Mike Thelen defeated Frances Shaw 482-328 over 15 turns. Engine metrics indicate subpar accuracy with an estimated ELO of 1412, featuring 3 small, 5 medium, and 3 large mistakes (mistake index 6.1). Costly inaccuracies throughout the game stemmed from suboptimal rack leaves, missed high-scoring line opportunities, and flawed endgame tempo management.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-scoring power-tile placements and board geometry, such as capturing 100+ point triple-lane options like TWAITES on turn 6 rather than settling for inferior scoring lines.
2. Manage awkward consonant clusters and duplicate power tiles (such as V and U) through balanced exchanges or high-equity hook plays rather than dumping tiles for minimal value.
3. Monitor clock pressure entering the final stages to avoid severe equity and spread bleeding on routine plays, ensuring precise endgame tile tracking.

## Clock & Time-Trouble Review

Clock management deteriorated late in the game, culminating in time trouble (under 3 minutes remaining) by turn 26. This induced rushed play and significant equity loss in the pre-endgame phase.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`?BCEIOR` — Large (9.3%, -22.2 eq)):** Played `9I aEROBIC` (66) vs. Optimal `J2 BRIOChE` (85). Turn 2: Playing 9I AEROBIC for 66 conceded 22.2 equity to BRIOCHE at J2; missing the top line compromised early board control and maximum scoring.
- **Turn 4 (`AGISTTU` — Medium (3.5%, -7.1 eq) | Clock: 18:50):** Played `G8 (J)UG` (12) vs. Optimal `7I AGUTI` (13). Turn 4: G8 (J)UG scored 12 while leaving AGISTTU poorly balanced compared to the cleaner AGUTI play at 7I.
- **Turn 6 (`AEISTTW` — Large (9.4%, -27.3 eq)):** Played `K7 WA(R)TIEST` (72) vs. Optimal `11E TWAITES` (102). Turn 6: K7 WARTIEST for 72 missed a massive 102-point optimal play with TWAITES at 11E, severely underperforming on score and board leverage.
- **Turn 8 (`AADEFIN` — Optimal | Clock: 14:49):** Played `12D FAD` (31) vs. Optimal `12D FAD` (31). Turn 8: 12D FAD for 31 correctly maintained the AEIN leave to fish for a bingo without burning optimal equity.
- **Turn 10 (`AAEINST` — Medium (6.4%, -16.9 eq) | Clock: 13:20):** Played `6E TAENIAS` (73) vs. Optimal `13G ENTA(S)IAS` (85). Turn 10: 6E TAENIAS for 73 left points on the board compared to 13G ENTASIAS, missing a stronger scoring and structural opportunity.
- **Turn 12 (`DIQTVYZ` — Medium (6.6%, -26.9 eq) | Clock: 11:09):** Played `5D TIZ` (39) vs. Optimal `5D VIZY` (58). Turn 12: 5D TIZ for 39 misplayed the Q/V/Y heavy rack, missing VIZY at 5D which capitalized far better on board squares and equity.
- **Turn 14 (`DEHNQVY` — Medium (3.6%, -10.1 eq)):** Played `I5 Q(I)` (11) vs. Optimal `N12 VEND` (20). Turn 14: I5 Q(I) for 11 dumped the Q inefficiently; dropping VEND at N12 or playing NY at 3C preserved much better board utility.
- **Turn 16 (`ADEHNVY` — Medium (4.2%, -6.5 eq) | Clock: 7:58):** Played `2A YEH` (35) vs. Optimal `13E NAV` (19). Turn 16: 2A YEH for 35 secured decent scoring, but missed the optimal defensive and positional continuation of NAV at 13E.
- **Turn 18 (`ADLNORV` — Small (0.6%, -6.5 eq) | Clock: 6:01):** Played `1A (O)RAD` (22) vs. Optimal `H11 (E)LVAN` (27). Turn 18: 1A ORAD for 22 was a minor inaccuracy compared to ELVAN at H11, slightly degrading the outgoing leave.
- **Turn 20 (`?GLNOTV` — Small (1.7%, -19.9 eq) | Clock: 5:02):** Played `N6 GO` (11) vs. Optimal `10D NOG(G)` (30). Turn 20: N6 GO for 11 was an overly passive scoring choice that missed NOGG at 10D, failing to maximize both board presence and equity.
- **Turn 22 (`?HLNTUV` — Optimal | Clock: 4:43):** Played `13C NTH` (26) vs. Optimal `13C NTH` (26). Turn 22: 13C NTH for 26 correctly played out the blank and consonants without unnecessary exchange waste.
- **Turn 24 (`?LNUUVV` — Small (0.4%) | Clock: 3:45):** Played `(exch LVVUU)` (0) vs. Optimal `3F VULVa` (16). Turn 24: Exchanging LVVUU was a slight loss in equity compared to playing VULVA at 3F for 16 points and opening scoring avenues.
- **Turn 26 (`?AEILNO` — Optimal | Clock: 2:06 (Time Trouble)):** Played `10C ALON(G)` (32) vs. Optimal `H11 (E)LAIN` (18). Turn 26: 10C ALONG for 32 under time trouble (2:06 left) matched the top candidate equity profile well enough while maintaining board control.
- **Turn 28 (`?AEISVV` — Large (+52 pts, -52.1 eq)):** Played `1I SAVVIE(R)` (17) vs. Optimal `C13 (N)A` (2). Turn 28: Playing 1I SAVVIER for 17 in the pre-endgame was a massive 52-point equity blunder that destroyed spread preservation; playing a light dump like NA at C13 was required.
- **Turn 30 (`?GT` — Optimal):** Played `7D ToG` (22) vs. Optimal `7D TeG` (22). Turn 30: 7D ToG for 22 cleanly executed the final bag-empty endgame sequence.
