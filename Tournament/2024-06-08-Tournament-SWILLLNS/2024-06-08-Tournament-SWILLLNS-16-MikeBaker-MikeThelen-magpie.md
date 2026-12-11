# Scrabble Game Analysis: Mike Baker vs. Mike Thelen

- **Final Score:** Mike Baker 524 – Mike Thelen 325
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 5 | 3.4% | 4/2/2 | 3.80 | - | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `BDIILST` | `8G DIB` (12, lv `ILST`) | `8G DIB` (12, lv `ILST`) | 0.0% | - | 24:11 |
| 2 | MikeThelen | Early (79) | `EEILNST` | `10D LENITES` (77) | `10H LISENTE` (77) | 1.9% | Small | 23:09 |
| 3 | MikeThelen | Early (67) | `DEFILMO` | `pass` (0) | `12H MELOID` (35, lv `F`) | 18.2% | Large | 22:59 |
| 4 | MikeThelen | Early (62) | `DEFILMO` | `12C LIFE` (26, lv `DMO`) | `12D IF` (19, lv `DELMO`) | 0.5% | None | 21:43 |
| 5 | MikeThelen | Early (54) | `DEHMOOX` | `L4 OX` (33, lv `DEHMO`) | `L3 DOX` (37, lv `EHMO`) | 4.6% | Medium | 20:28 |
| 6 | MikeThelen | Middle (49) | `DEHMOTU` | `2M MOD` (28, lv `EHTU`) | `2L MHO` (48, lv `DETU`) | 11.9% | Large | 18:02 |
| 7 | MikeThelen | Middle (43) | `CEEGHTU` | `7C CHUTE` (18) | `C12 (L)UG` (8, lv `CEEHT`) | 3.7% | Medium | 16:34 |
| 8 | MikeThelen | Middle (31) | `ACEGORU` | `15H ARGUE(R)` (24, lv `CO`) | `15H COUGA(R)` (30, lv `ER`) | 2.9% | Small | 14:30 |
| 9 | MikeThelen | Middle (19) | `CEILOQW` | `15A QI` (38, lv `CELOW`) | `15A QI` (38, lv `CELOW`) | 0.0% | - | - |
| 10 | MikeThelen | Middle (17) | `?CELOUW` | `D3 WELC(H)` (26) | `14L W(E)EL` (19, lv `?COU`) | 2.0% | Small | - |
| 11 | MikeThelen | Middle (10) | `?IIORUV` | `5B V(AL)OR` (16) | `(exch IIRUV)` (0, lv `?O`) | 1.7% | Small | 7:22 |
| 12 | MikeThelen | EarlyPE (4) | `?IIIOTU` | `C11 I(LEA)` (4) | `11A TUI` (7, lv `?IIO`) | 0.0% | - | 4:48 |
| 13 | MikeThelen | PEG (1) | `?IIOTUV` | `9M (M)I` (4, lv `?IOTUV`) | `9M (M)I` (4, lv `?IOTUV`) | 0.0% | - | ⏱️ 2:44 |
| 14 | MikeThelen | Endgame (0) | `?INOTUV` | `B1 lUV` (19, lv `INOT`) | `B1 VIN` (18, lv `?OTU`) | 0.0% | - | - |

---

## High-Level Summary

Mike Thelen lost 524 to 325 across 14 turns. The engine evaluation indicates a mistake index of 3.8, featuring four small mistakes, two medium mistakes, and two large mistakes. Crucial errors, including a missed tile opportunity and a catastrophic pass, heavily damaged win equity early and prevented any competitive recovery.

## Key Mistake Patterns & Top Takeaways

1. Never pass with playable tiles in the rack unless facing an unplayable puzzle or a forced endgame denial; passing on turn 3 cost nearly 19 percentage points in win equity.
2. Prioritize board control and tempo over minimal point gains, as seen on turn 6 where playing 2M MOD missed the stronger 2L MHO setup.
3. Manage clock reserves more efficiently to avoid compounding complex endgame evaluations under time pressure.

## Clock & Time-Trouble Review

Clock management deteriorated significantly as the game progressed, culminating in time trouble on turn 13 with only 2 minutes and 44 seconds remaining. Heavy time expenditure earlier in the middle game reduced the player's ability to carefully calculate precise pre-endgame leaves.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`BDIILST` — Optimal | Clock: 24:11):** Played `8G DIB` (12) vs. Optimal `8G DIB` (12). Played 8G DIB for 12 points, retaining ILST. This is a standard opening placement keeping a balanced 2-vowel, 2-consonant leave.
- **Turn 2 (`EEILNST` — Small (1.9%, -4.8 eq) | Clock: 23:09):** Played `10D LENITES` (77) vs. Optimal `10H LISENTE` (77). Played 10D LENITES for 77 points. While it scores well, 10H LISENTE was slightly preferred to manage positional layout more effectively.
- **Turn 3 (`DEFILMO` — Large (18.2%) | Clock: 22:59):** Played `pass` (0) vs. Optimal `12H MELOID` (35). Played pass for 0 points with DEFILMO in the rack. This large mistake sacrificed 18.25% in win equity when 12H MELOID was fully available.
- **Turn 4 (`DEFILMO` — None (0.5%, -1.5 eq) | Clock: 21:43):** Played `12C LIFE` (26) vs. Optimal `12D IF` (19). Played 12C LIFE for 26 points, leaving DMO. This recovered reasonably well from the previous turn's zero.
- **Turn 5 (`DEHMOOX` — Medium (4.6%, -10.6 eq) | Clock: 20:28):** Played `L4 OX` (33) vs. Optimal `L3 DOX` (37). Played L4 OX for 33 points. The engine favored L3 DOX for 37 points to secure a superior board position and leave EHMO.
- **Turn 6 (`DEHMOTU` — Large (11.9%, -24.1 eq) | Clock: 18:02):** Played `2M MOD` (28) vs. Optimal `2L MHO` (48). Played 2M MOD for 28 points, leaving EHOTU. This large mistake missed 2L MHO for 48 points, surrendering valuable scoring and board access.
- **Turn 7 (`CEEGHTU` — Medium (3.7%) | Clock: 16:34):** Played `7C CHUTE` (18) vs. Optimal `C12 (L)UG` (8). Played 7C CHUTE for 18 points with CEEGHTU. This medium mistake failed to capitalize on defensive placement options like C12 (L)UG.
- **Turn 8 (`ACEGORU` — Small (2.9%, -7.6 eq) | Clock: 14:30):** Played `15H ARGUE(R)` (24) vs. Optimal `15H COUGA(R)` (30). Played 15H ARGUE(R) for 24 points, leaving CO. The alternative 15H COUGA(R) left ER and offered better defensive equity.
- **Turn 9 (`CEILOQW` — Optimal):** Played `15A QI` (38) vs. Optimal `15A QI` (38). Played 15A QI for 38 points with CEILOQW. This was the optimal way to shed the Q while maintaining a workable CELOW leave.
- **Turn 10 (`?CELOUW` — Small (2.0%)):** Played `D3 WELC(H)` (26) vs. Optimal `14L W(E)EL` (19). Played D3 WELC(H) for 26 points with ?CELOUW. Dumping the blank here was acceptable, though 14L W(E)EL preserved slightly better defensive structure.
- **Turn 11 (`?IIORUV` — Small (1.7%) | Clock: 7:22):** Played `5B V(AL)OR` (16) vs. Optimal `(exch IIRUV)` (0). Played 5B V(AL)OR for 16 points with ?IIORUV. Exchanging heavy vowels via (exch IIRUV) was the engine's preferred method to salvage the rack.
- **Turn 12 (`?IIIOTU` — Optimal | Clock: 4:48):** Played `C11 I(LEA)` (4) vs. Optimal `11A TUI` (7). Played C11 I(LEA) for 4 points with ?IIIOTU. This cautious play managed the board state during the early pre-endgame transition.
- **Turn 13 (`?IIOTUV` — Optimal | Clock: 2:44 (Time Trouble)):** Played `9M (M)I` (4) vs. Optimal `9M (M)I` (4). Played 9M (M)I for 4 points under time trouble with ?IIOTUV. This forced alignment simply maintained board presence while burning minimal clock.
- **Turn 14 (`?INOTUV` — Optimal):** Played `B1 lUV` (19) vs. Optimal `B1 VIN` (18). Played B1 lUV for 19 points with ?INOTUV to close the game. B1 VIN was technically superior by 1 point, but the spread impact was minimal.
