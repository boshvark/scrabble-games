# Scrabble Game Analysis: Mike Thelen vs. Jackson Smylie

- **Final Score:** Mike Thelen 363 – Jackson Smylie 414
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 6 | 3.8% | 3/2/2 | 3.60 | 1720 | 4 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ADORSXY` | `8G DOXY` (30, lv `ARS`) | `8G DOXY` (30, lv `ARS`) | 0.0% | - | 24:11 |
| 3 | MikeThelen | Early (79) | `AALRSUV` | `6E VA(T)U` (9, lv `ALRS`) | `I6 VA(X)` (14, lv `ALRSU`) | 4.1% | Medium | 21:45 |
| 5 | MikeThelen | Early (74) | `AJLLNRS` | `K9 RAJ` (33, lv `LLNS`) | `K9 RAJ` (33, lv `LLNS`) | 0.0% | - | - |
| 7 | MikeThelen | Early (71) | `ILLNORS` | `5H NILL` (10, lv `ORS`) | `11K (J)ILL` (11, lv `NORS`) | 0.0% | - | - |
| 9 | MikeThelen | Early (62) | `DGORSST` | `1L (W)ORD` (24, lv `GSST`) | `2G STODG(E)RS` (78) | 23.0% | Large | 15:34 |
| 11 | MikeThelen | Early (52) | `EGISSTT` | `8L TE(d)S` (12, lv `GIST`) | `O7 TIGS` (20, lv `EST`) | 7.4% | Large | 13:39 |
| 13 | MikeThelen | Middle (44) | `GIOSTTU` | `O11 T(R)OUT` (15, lv `GIS`) | `L10 GO(R)I` (27, lv `STTU`) | 4.1% | Medium | - |
| 15 | MikeThelen | Middle (33) | `ADGHIIS` | `O3 AHI` (26, lv `DGIS`) | `L10 GA(R)I` (27, lv `DHIS`) | 0.0% | - | - |
| 17 | MikeThelen | Middle (27) | `ADDGIRS` | `E3 GRA(V)ID` (22, lv `DS`) | `2E DISGRAD(E)` (65) | 2.9% | Small | 8:15 |
| 19 | MikeThelen | Middle (18) | `ADILNOS` | `1H LOAN(WORD)` (36, lv `DIS`) | `B1 NODALIS(E)` (72) | 2.0% | Small | 6:24 |
| 21 | MikeThelen | Middle (10) | `CDEILNS` | `C8 (U)NSLICED` (74) | `D7 D(E)CLINES` (75) | 1.4% | Small | 4:33 |
| 23 | MikeThelen | PEG (1) | `ACIOQRS` | `F2 QIS` (46, lv `ACOR`) | `F2 QIS` (46, lv `ACOR`) | 0.0% | - | - |
| 25 | MikeThelen | Endgame (0) | `ACNOR` | `F9 ACORN` (18) | `13F RACON` (18) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen lost to Jackson Smylie 363-414 in a CSW24 match, returning an estimated ELO of 1720 with a mistake index of 3.6. The performance featured two large positional errors and two medium inaccuracies that cost crucial win equity, failing to convert available high-scoring extensions and bingo opportunities. Time management remained steady throughout, avoiding terminal time trouble despite heavy think times on critical turns.

## Key Mistake Patterns & Top Takeaways

1. Prioritize board tracking and rack evaluation for hidden bingos, such as failing to spot STODGERS on turn 9 which cost over 49 equity points.
2. Maintain tactical alertness on open board lanes to contest high-scoring zones rather than dumping tiles for low scores.
3. Calculate endgame and pre-endgame variations thoroughly to avoid missing optimal out plays like NODALISE or DISGRADE.

## Clock & Time-Trouble Review

Clock management was controlled overall, ending with 4:33 remaining after turn 21 and no entries dropping into true time trouble (<= 3:00). Heavy time investments on turn 9 (371 seconds) and turn 17 (324 seconds) indicate deep calculation, though turn 9 still resulted in a large strategic miss.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ADORSXY` — Optimal | Clock: 24:11):** Played `8G DOXY` (30) vs. Optimal `8G DOXY` (30). Played 8G DOXY for 30 points, executing an optimal opening placement with a strong ARS leave.
- **Turn 3 (`AALRSUV` — Medium (4.1%, -9.5 eq) | Clock: 21:45):** Played `6E VA(T)U` (9) vs. Optimal `I6 VA(X)` (14). Played 6E VATU for 9 points, missing the cleaner I6 VA(X) option and sustaining a medium mistake with a win probability loss of 4.14%.
- **Turn 5 (`AJLLNRS` — Optimal):** Played `K9 RAJ` (33) vs. Optimal `K9 RAJ` (33). Played K9 RAJ for 33 points, matching the optimal line while retaining an uninspired LLNS leave.
- **Turn 7 (`ILLNORS` — Optimal):** Played `5H NILL` (10) vs. Optimal `11K (J)ILL` (11). Played 5H NILL for 10 points, closely matching the optimal 11K (J)ILL play with negligible equity loss.
- **Turn 9 (`DGORSST` — Large (23.0%, -49.2 eq) | Clock: 15:34):** Played `1L (W)ORD` (24) vs. Optimal `2G STODG(E)RS` (78). Played 1L WORD for 24 points, missing the optimal 2G STODGERS bingo which cost a massive 49.21 equity points and 23.04% win equity.
- **Turn 11 (`EGISSTT` — Large (7.4%, -17.4 eq) | Clock: 13:39):** Played `8L TE(d)S` (12) vs. Optimal `O7 TIGS` (20). Played 8L TE(d)S for 12 points, registering a large mistake by failing to contest the board properly compared to O7 TIGS.
- **Turn 13 (`GIOSTTU` — Medium (4.1%, -10.6 eq)):** Played `O11 T(R)OUT` (15) vs. Optimal `L10 GO(R)I` (27). Played O11 TROUT for 15 points, marking a medium mistake that missed the higher-scoring L10 GORI line.
- **Turn 15 (`ADGHIIS` — Optimal):** Played `O3 AHI` (26) vs. Optimal `L10 GA(R)I` (27). Played O3 AHI for 26 points, nearly matching the top candidate L10 GARI with minimal equity loss.
- **Turn 17 (`ADDGIRS` — Small (2.9%, -29.5 eq) | Clock: 8:15):** Played `E3 GRA(V)ID` (22) vs. Optimal `2E DISGRAD(E)` (65). Played E3 GRAVID for 22 points, committing a small mistake by missing the heavy scoring potential of 2E DISGRADE.
- **Turn 19 (`ADILNOS` — Small (2.0%, -25.6 eq) | Clock: 6:24):** Played `1H LOAN(WORD)` (36) vs. Optimal `B1 NODALIS(E)` (72). Played 1H LOANWORD for 36 points, a small inaccuracy that left superior bingo infrastructure like B1 NODALISE on the board.
- **Turn 21 (`CDEILNS` — Small (1.4%, -1.7 eq) | Clock: 4:33):** Played `C8 (U)NSLICED` (74) vs. Optimal `D7 D(E)CLINES` (75). Played C8 UNSLICED for 74 points, a strong high-scoring play ranking just behind D7 DECLINES.
- **Turn 23 (`ACIOQRS` — Optimal):** Played `F2 QIS` (46) vs. Optimal `F2 QIS` (46). Played F2 QIS for 46 points, executing the exact optimal tile dump and score combination to manage the Q.
- **Turn 25 (`ACNOR` — Optimal):** Played `F9 ACORN` (18) vs. Optimal `13F RACON` (18). Played F9 ACORN for 18 points to close out the game cleanly in the final endgame phase.
