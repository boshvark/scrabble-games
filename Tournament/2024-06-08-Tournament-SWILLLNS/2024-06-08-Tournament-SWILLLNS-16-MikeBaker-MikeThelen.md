# Scrabble Game Analysis: Mike Baker vs. Mike Thelen

- **Final Score:** Mike Baker 524 – Mike Thelen 325
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 3 | 3.2% | 7/2/2 | 4.40 | 1624 | 1 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (86) | `BDIILST` | `8G DIB` (12, lv `ILST`) | `8G DIB` (12, lv `ILST`) | 0.0% | - | 24:11 |
| 4 | MikeThelen | Early (79) | `EEILNST` | `10D LENITES` (77) | `10H LISENTE` (77) | 1.0% | Small | 23:09 |
| 6 | MikeThelen | Early (67) | `DEFILMO` | `(Pass)` (0, lv `DEFILMO`) | `12H MELOID` (35, lv `F`) | 18.7% | Large | 22:59 |
| 8 | MikeThelen | Early (62) | `DEFILMO` | `12C LIFE` (26, lv `DMO`) | `12C LIFE` (26, lv `DMO`) | 0.0% | - | 21:43 |
| 10 | MikeThelen | Early (54) | `DEHMOOX` | `L4 OX` (33, lv `DEHMO`) | `L3 DOX` (37, lv `EHMO`) | 2.5% | Small | 20:28 |
| 12 | MikeThelen | Middle (49) | `DEHMOTU` | `2M MOD` (28, lv `EHTU`) | `2L MHO` (48, lv `DETU`) | 11.6% | Large | 18:02 |
| 14 | MikeThelen | Middle (43) | `CEEGHTU` | `7C CHUTE` (18, lv `EG`) | `C12 (L)UG` (8, lv `CEEHT`) | 2.6% | Small | 16:34 |
| 16 | MikeThelen | Middle (31) | `ACEGORU` | `15H ARGUE(R)` (24, lv `CO`) | `15H COUGA(R)` (30, lv `ER`) | 2.6% | Small | 14:30 |
| 18 | MikeThelen | Middle (19) | `CEILOQW` | `15A QI` (38, lv `CELOW`) | `15A QI` (38, lv `CELOW`) | 0.0% | - | - |
| 20 | MikeThelen | Middle (17) | `?CELOUW` | `D3 WELC(H)` (26, lv `?OU`) | `M5 OWL` (17, lv `?CEU`) | 0.9% | Small | - |
| 22 | MikeThelen | Middle (10) | `?IIORUV` | `5B V(AL)OR` (16, lv `?IIU`) | `M5 OUR` (14, lv `?IIV`) | 1.6% | Small | 7:22 |
| 24 | MikeThelen | EarlyPE (4) | `?IIIOTU` | `C11 I(LEA)` (4, lv `?IIOTU`) | `M5 OI` (12, lv `?IITU`) | 0.4% | Medium | 4:48 |
| 26 | MikeThelen | PEG (1) | `?IIOTUV` | `9M (M)I` (4, lv `?IOTUV`) | `N5 qIVIUT` (20, lv `O`) | 0.0% (+10) | Medium | ⏱️ 2:44 |
| 28 | MikeThelen | Endgame (0) | `?INOTUV` | `B1 lUV` (19) | `B3 Va(V)` (22) | +1 pts | Small | - |

---

## High-Level Summary

Mike Thelen lost to Mike Baker 524-325 over 14 tracked turns. Engine metrics indicate sub-optimal accuracy with two large mistakes and two medium mistakes, leading to an estimated Elo of 1624. Major equity losses stem from missing optimal board placements and passing on turn 6.

## Key Mistake Patterns & Top Takeaways

1. Avoid passing in the early phase with playable tiles; playing DEFILMO as MELOID was significantly superior to taking a zero.
2. Pay attention to positional scoring opportunities in the midgame, such as playing MHO over MOD to maximize score and board control.
3. Manage the clock effectively in the pre-endgame and endgame phases to avoid unforced errors under time pressure.

## Clock & Time-Trouble Review

Clock usage was generally steady through the early and middle phases, though heavy time was spent on turns like turn 12 (146 seconds) and turn 22 (428 seconds). Time trouble was reached by turn 26 with 2:44 remaining, resulting in a medium mistake on turn 26.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`BDIILST` — Optimal | Clock: 24:11):** Played `8G DIB` (12) vs. Optimal `8G DIB` (12). Played 8G DIB for 12 points, retaining ILST. This was an optimal opening placement.
- **Turn 4 (`EEILNST` — Small (1.0%, -2.0 eq) | Clock: 23:09):** Played `10D LENITES` (77) vs. Optimal `10H LISENTE` (77). Played 10D LENITES for 77 points, missing the slightly better leave of LISENTE at 10H for an equity loss of 1.98.
- **Turn 6 (`DEFILMO` — Large (18.7%, -39.8 eq) | Clock: 22:59):** Played `(Pass)` (0) vs. Optimal `12H MELOID` (35). Passed with DEFILMO, resulting in a large mistake and an equity loss of 39.85 compared to playing MELOID.
- **Turn 8 (`DEFILMO` — Optimal | Clock: 21:43):** Played `12C LIFE` (26) vs. Optimal `12C LIFE` (26). Played 12C LIFE for 26 points, retaining DMO. This was an optimal continuation.
- **Turn 10 (`DEHMOOX` — Small (2.5%, -4.4 eq) | Clock: 20:28):** Played `L4 OX` (33) vs. Optimal `L3 DOX` (37). Played L4 OX for 33 points, retaining DEHMO. L3 DOX was slightly better for 4 more points.
- **Turn 12 (`DEHMOTU` — Large (11.6%, -22.4 eq) | Clock: 18:02):** Played `2M MOD` (28) vs. Optimal `2L MHO` (48). Played 2M MOD for 28 points, representing a large mistake that lost 22.35 equity compared to 2L MHO.
- **Turn 14 (`CEEGHTU` — Small (2.6%, -4.2 eq) | Clock: 16:34):** Played `7C CHUTE` (18) vs. Optimal `C12 (L)UG` (8). Played 7C CHUTE for 18 points with CEEGHTU, committing a small mistake by missing C12 (L)UG.
- **Turn 16 (`ACEGORU` — Small (2.6%, -9.3 eq) | Clock: 14:30):** Played `15H ARGUE(R)` (24) vs. Optimal `15H COUGA(R)` (30). Played 15H ARGUE(R) for 24 points with ACEGORU, missing 15H COUGA(R) for a small equity loss.
- **Turn 18 (`CEILOQW` — Optimal):** Played `15A QI` (38) vs. Optimal `15A QI` (38). Played 15A QI for 38 points with CEILOQW, executing the optimal scoring line.
- **Turn 20 (`?CELOUW` — Small (0.9%, -7.8 eq)):** Played `D3 WELC(H)` (26) vs. Optimal `M5 OWL` (17). Played D3 WELC(H) for 26 points with ?CELOUW, missing M5 OWL for a small equity loss.
- **Turn 22 (`?IIORUV` — Small (1.6%, -9.1 eq) | Clock: 7:22):** Played `5B V(AL)OR` (16) vs. Optimal `M5 OUR` (14). Played 5B V(AL)OR for 16 points with ?IIORUV after spending 428 seconds, registering a small mistake.
- **Turn 24 (`?IIIOTU` — Medium (0.4%, -14.9 eq) | Clock: 4:48):** Played `C11 I(LEA)` (4) vs. Optimal `M5 OI` (12). Played C11 I(LEA) for 4 points with ?IIIOTU, incurring a medium mistake and losing 14.94 equity.
- **Turn 26 (`?IIOTUV` — Medium (0.0% (+10), -10.4 eq) | Clock: 2:44 (Time Trouble)):** Played `9M (M)I` (4) vs. Optimal `N5 qIVIUT` (20). Played 9M (M)I for 4 points with ?IIOTUV in time trouble (2:44 left), committing a medium mistake.
- **Turn 28 (`?INOTUV` — Small (+1 pts)):** Played `B1 lUV` (19) vs. Optimal `B3 Va(V)` (22). Played B1 lUV for 19 points in the endgame with ?INOTUV, recording a small mistake.
