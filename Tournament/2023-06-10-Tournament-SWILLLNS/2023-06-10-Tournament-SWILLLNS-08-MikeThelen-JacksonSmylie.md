# Scrabble Game Analysis: Mike Thelen vs. Jackson Smylie

- **Final Score:** Mike Thelen 363 – Jackson Smylie 414
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 7 | 1.9% | 4/1/1 | 2.30 | 1900 | 1 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ADORSXY` | `8G DOXY` (30, lv `ARS`) | `8G DOXY` (30, lv `ARS`) | 0.0% | - | 24:11 |
| 3 | MikeThelen | Early (79) | `AALRSUV` | `6E VA(T)U` (9, lv `ALRS`) | `I6 VA(X)` (14, lv `ALRSU`) | 2.7% | Small | 21:45 |
| 5 | MikeThelen | Early (74) | `AJLLNRS` | `K9 RAJ` (33, lv `LLNS`) | `K9 RAJ` (33, lv `LLNS`) | 0.0% | - | - |
| 7 | MikeThelen | Early (71) | `ILLNORS` | `5H NILL` (10, lv `ORS`) | `11K (J)ILL` (11, lv `NORS`) | 0.3% | Small | - |
| 9 | MikeThelen | Early (62) | `DGORSST` | `1L (W)ORD` (24, lv `GSST`) | `L10 GOD` (32, lv `RSST`) | 11.2% | Large | 15:34 |
| 11 | MikeThelen | Early (52) | `EGISSTT` | `8L TE(d)S` (12, lv `GIST`) | `O7 TEGS` (20, lv `IST`) | 5.2% | Medium | 13:39 |
| 13 | MikeThelen | Middle (44) | `GIOSTTU` | `O11 T(R)OUT` (15, lv `GIS`) | `O11 G(R)OUT` (18, lv `IST`) | 2.8% | Small | - |
| 15 | MikeThelen | Middle (33) | `ADGHIIS` | `O3 AHI` (26, lv `DGIS`) | `O3 AHI` (26, lv `DGIS`) | 0.0% | - | - |
| 17 | MikeThelen | Middle (27) | `ADDGIRS` | `E3 GRA(V)ID` (22, lv `DS`) | `13M AD(O)` (19, lv `DGIRS`) | 1.1% | Small | 8:15 |
| 19 | MikeThelen | Middle (18) | `ADILNOS` | `1H LOAN(WORD)` (36, lv `DIS`) | `1H LOAN(WORD)` (36, lv `DIS`) | 0.0% | - | 6:24 |
| 21 | MikeThelen | Middle (10) | `CDEILNS` | `C8 (U)NSLICED` (74) | `C7 N(U)CLIDES` (80) | 0.0% | - | 4:33 |
| 23 | MikeThelen | PEG (1) | `ACIOQRS` | `F2 QIS` (46, lv `ACOR`) | `F2 QIS` (46, lv `ACOR`) | 0.0% | - | - |
| 25 | MikeThelen | Endgame (0) | `ACNOR` | `F9 ACORN` (18) | `F9 ACORN` (18) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen finished with 363 points against Jackson Smylie's 414 across 13 recorded turns. The engine evaluation indicates an estimated ELO of 1900 with a mistake index of 2.3, driven by one large and one medium inaccuracy. Costly sub-optimal placements in the early and middle phases prevented closing the equity gap.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal board positioning on low-scoring racks rather than forcing low-value plays that miss defensive geometry or optimal scoring lines.
2. Monitor tile tracking and anagram potential carefully to avoid missing higher-scoring alternatives like plural extensions or deep-board extensions.
3. Manage clock reserves to prevent rushed tactical calculations during complex mid-game board configurations.

## Clock & Time-Trouble Review

Clock management was generally steady, though substantial time was burned on Turn 9 prior to a large mistake. No moves occurred under acute time trouble (<= 3:00 remaining).

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ADORSXY` — Optimal | Clock: 24:11):** Played `8G DOXY` (30) vs. Optimal `8G DOXY` (30). Played 8G DOXY for 30 points, leaving ARS. This was optimal, maintaining solid equity and a balanced leave.
- **Turn 3 (`AALRSUV` — Small (2.7%, -6.6 eq) | Clock: 21:45):** Played `6E VA(T)U` (9) vs. Optimal `I6 VA(X)` (14). Played 6E VA(T)U for 9 points, leaving ALRS, which registered as a small mistake. The engine preferred I6 VA(X) for 14 points.
- **Turn 5 (`AJLLNRS` — Optimal):** Played `K9 RAJ` (33) vs. Optimal `K9 RAJ` (33). Played K9 RAJ for 33 points, leaving LLNS. This matched the engine's optimal choice.
- **Turn 7 (`ILLNORS` — Small (0.3%, -1.0 eq)):** Played `5H NILL` (10) vs. Optimal `11K (J)ILL` (11). Played 5H NILL for 10 points, leaving ORS. This was a small mistake compared to 11K (J)ILL.
- **Turn 9 (`DGORSST` — Large (11.2%, -24.2 eq) | Clock: 15:34):** Played `1L (W)ORD` (24) vs. Optimal `L10 GOD` (32). Played 1L (W)ORD for 24 points, incurring a large mistake. L10 GOD was the engine-preferred line for 32 points.
- **Turn 11 (`EGISSTT` — Medium (5.2%, -12.0 eq) | Clock: 13:39):** Played `8L TE(d)S` (12) vs. Optimal `O7 TEGS` (20). Played 8L TE(d)S for 12 points, categorized as a medium mistake. O7 TEGS offered better scoring and structure.
- **Turn 13 (`GIOSTTU` — Small (2.8%, -7.0 eq)):** Played `O11 T(R)OUT` (15) vs. Optimal `O11 G(R)OUT` (18). Played O11 T(R)OUT for 15 points, registering a small mistake. O11 G(R)OUT was the optimal play for 18 points.
- **Turn 15 (`ADGHIIS` — Optimal):** Played `O3 AHI` (26) vs. Optimal `O3 AHI` (26). Played O3 AHI for 26 points, leaving DGIS. This was the optimal move.
- **Turn 17 (`ADDGIRS` — Small (1.1%, -3.3 eq) | Clock: 8:15):** Played `E3 GRA(V)ID` (22) vs. Optimal `13M AD(O)` (19). Played E3 GRA(V)ID for 22 points, a small mistake. The engine preferred 13M AD(O).
- **Turn 19 (`ADILNOS` — Optimal | Clock: 6:24):** Played `1H LOAN(WORD)` (36) vs. Optimal `1H LOAN(WORD)` (36). Played 1H LOAN(WORD) for 36 points, leaving DIS. This was the optimal play.
- **Turn 21 (`CDEILNS` — Optimal | Clock: 4:33):** Played `C8 (U)NSLICED` (74) vs. Optimal `C7 N(U)CLIDES` (80). Played C8 (U)NSLICED for 74 points with an empty leave, matching a strong top-line candidate closely trailing C7 N(U)CLIDES.
- **Turn 23 (`ACIOQRS` — Optimal):** Played `F2 QIS` (46) vs. Optimal `F2 QIS` (46). Played F2 QIS for 46 points, leaving ACOR. This was the optimal use of the Q tile.
- **Turn 25 (`ACNOR` — Optimal):** Played `F9 ACORN` (18) vs. Optimal `F9 ACORN` (18). Played F9 ACORN for 18 points to empty the rack in the endgame phase.
