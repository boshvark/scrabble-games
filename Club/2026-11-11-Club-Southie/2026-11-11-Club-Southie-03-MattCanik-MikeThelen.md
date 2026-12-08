# Scrabble Game Analysis: Matt Canik vs. Mike Thelen

- **Final Score:** Matt Canik 408 – Mike Thelen 453
- **Lexicon:** `WOW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 7 | 3.2% | 3/1/2 | 3.10 | 1775 | 2 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (81) | `DEEFLNT` | `I5 FLEET` (22, lv `DN`) | `I3 LEFT` (19, lv `DEN`) | 0.9% | Small | - |
| 4 | MikeThelen | Early (69) | `ADNORSX` | `15H AX(E)D` (36, lv `NORS`) | `I11 DOX` (41, lv `ANRS`) | 2.8% | Small | - |
| 6 | MikeThelen | Early (63) | `?ELNORS` | `11E bORNE(O)LS` (78) | `11E bORNE(O)LS` (78) | 0.0% | - | 18:00 |
| 8 | MikeThelen | Early (52) | `AABEGOY` | `N10 BO(O)GEY` (36, lv `AA`) | `N10 BO(O)GEY` (36, lv `AA`) | 0.0% | - | 16:00 |
| 10 | MikeThelen | Middle (44) | `AAAEHSU` | `10E AHA` (30, lv `AESU`) | `10E AHA` (30, lv `AESU`) | 0.0% | - | 15:00 |
| 12 | MikeThelen | Middle (34) | `AEEPSUY` | `F13 AY` (28, lv `EEPSU`) | `F13 AY` (28, lv `EEPSU`) | 0.0% | - | - |
| 14 | MikeThelen | Middle (29) | `AEEIPSU` | `N4 EAU` (13, lv `EIPS`) | `J6 PI` (24, lv `AEESU`) | 1.8% | Small | 12:00 |
| 16 | MikeThelen | Middle (22) | `EIPRSTT` | `M2 TIP` (15, lv `ERST`) | `J3 PIT` (11, lv `ERST`) | 5.6% | Medium | 6:00 |
| 18 | MikeThelen | Middle (15) | `AEEKRST` | `G3 KA` (15, lv `EERST`) | `I13 KE(X)` (32, lv `AERST`) | 14.9% | Large | 4:20 |
| 20 | MikeThelen | Middle (11) | `EENRSTV` | `2A VENTERS` (81) | `2A VENTERS` (81) | 0.0% | - | 3:52 |
| 22 | MikeThelen | EarlyPE (3) | `CGILOST` | `F8 C(OHO)` (9, lv `GILOST`) | `6G G(AL)` (4, lv `CILOST`) | 9.5% | Large | ⏱️ 2:30 |
| 24 | MikeThelen | Endgame (0) | `GILOSTV` | `12A VLOGS` (36) | `12A VLOGS` (36) | 0.0% | - | - |
| 26 | MikeThelen | Endgame (0) | `IT` | `O1 IT` (42) | `O1 IT` (42) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Matt Canik 453-408 in a game featuring a mistake index of 3.1 and an estimated ELO of 1775. Accuracy was compromised by two large inaccuracies and one medium error during the midgame and transition phase. Despite these equity losses, strong board conversions and high-scoring plays like VENTERS maintained enough leverage to secure the win.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-equity tile placement and board geometry over minor point gains, as seen on turn 18 where failing to play KE(X) cost 14.95% in win probability.
2. Manage clock reserves more efficiently to prevent time-trouble inaccuracies; heavy time expenditure on turn 16 preceded a medium mistake.
3. Monitor endgame transitions closely to preserve winning percentages, avoiding suboptimal defensive or low-scoring dumps when board control is required.

## Clock & Time-Trouble Review

Clock management remained stable through the early and middle phases, with ample time remaining down to turn 16. However, heavy time expenditure on turn 16 (6:00 remaining) preceded entering time trouble by turn 22 (2:30 remaining), where a large mistake was committed under 3:00.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`DEEFLNT` — Small (0.9%, -1.7 eq)):** Played `I5 FLEET` (22) vs. Optimal `I3 LEFT` (19). Turn 2: Playing I5 FLEET for 22 points missed the superior I3 LEFT line, representing a small early-phase accuracy loss.
- **Turn 4 (`ADNORSX` — Small (2.8%, -5.9 eq)):** Played `15H AX(E)D` (36) vs. Optimal `I11 DOX` (41). Turn 4: Playing 15H AX(E)D for 36 points sacrificed equity compared to the optimal I11 DOX, resulting in a small mistake.
- **Turn 6 (`?ELNORS` — Optimal | Clock: 18:00):** Played `11E bORNE(O)LS` (78) vs. Optimal `11E bORNE(O)LS` (78). Turn 6: Executing the bingo 11E bORNE(O)LS for 78 points was optimal, maintaining full equity with 18:00 on the clock.
- **Turn 8 (`AABEGOY` — Optimal | Clock: 16:00):** Played `N10 BO(O)GEY` (36) vs. Optimal `N10 BO(O)GEY` (36). Turn 8: N10 BO(O)GEY for 36 points correctly matched the engine top line while retaining a double-A leave.
- **Turn 10 (`AAAEHSU` — Optimal | Clock: 15:00):** Played `10E AHA` (30) vs. Optimal `10E AHA` (30). Turn 10: 10E AHA for 30 points tied for the top equity play and preserved the AESU rack balance cleanly.
- **Turn 12 (`AEEPSUY` — Optimal):** Played `F13 AY` (28) vs. Optimal `F13 AY` (28). Turn 12: F13 AY for 28 points safely converted the scoring opportunity without dropping win equity.
- **Turn 14 (`AEEIPSU` — Small (1.8%, -3.4 eq) | Clock: 12:00):** Played `N4 EAU` (13) vs. Optimal `J6 PI` (24). Turn 14: Playing N4 EAU for 13 points was a small mistake, losing equity compared to J6 PI.
- **Turn 16 (`EIPRSTT` — Medium (5.6%, -9.1 eq) | Clock: 6:00):** Played `M2 TIP` (15) vs. Optimal `J3 PIT` (11). Turn 16: M2 TIP for 15 points after heavy clock consumption was a medium mistake, losing 5.57% win equity versus J3 PIT.
- **Turn 18 (`AEEKRST` — Large (14.9%, -17.8 eq) | Clock: 4:20):** Played `G3 KA` (15) vs. Optimal `I13 KE(X)` (32). Turn 18: G3 KA for 15 points was a large mistake, missing the optimal I13 KE(X) play worth 32 points and a major equity swing.
- **Turn 20 (`EENRSTV` — Optimal | Clock: 3:52):** Played `2A VENTERS` (81) vs. Optimal `2A VENTERS` (81). Turn 20: 2A VENTERS for 81 points correctly seized the high-scoring bingo conversion to stabilize the board.
- **Turn 22 (`CGILOST` — Large (9.5%, -12.8 eq) | Clock: 2:30 (Time Trouble)):** Played `F8 C(OHO)` (9) vs. Optimal `6G G(AL)` (4). Turn 22: F8 C(OHO) for 9 points under time trouble (2:30 left) was a large mistake, dropping 9.48% win equity compared to 6G G(AL).
- **Turn 24 (`GILOSTV` — Optimal):** Played `12A VLOGS` (36) vs. Optimal `12A VLOGS` (36). Turn 24: 12A VLOGS for 36 points cleanly executed the pre-endgame phase with an empty bag.
- **Turn 26 (`IT` — Optimal):** Played `O1 IT` (42) vs. Optimal `O1 IT` (42). Turn 26: O1 IT for 42 points closed out the endgame efficiently to secure the final spread.
