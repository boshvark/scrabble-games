# Scrabble Game Analysis: Mike Thelen vs. Jackson Smylie

- **Final Score:** Mike Thelen 363 – Jackson Smylie 414
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 5 | 1.8% | 2/2/1 | 2.40 | - | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ADORSXY` | `8G DOXY` (30, lv `ARS`) | `8H OXY` (26, lv `ADRS`) | 0.1% | None | 24:11 |
| 2 | MikeThelen | Early (79) | `AALRSUV` | `6E VA(T)U` (9, lv `ALRS`) | `I6 VA(X)` (14, lv `ALRSU`) | 3.1% | Medium | 21:45 |
| 3 | MikeThelen | Early (74) | `AJLLNRS` | `K9 RAJ` (33, lv `LLNS`) | `K9 RAJ` (33, lv `LLNS`) | 0.0% | - | - |
| 4 | MikeThelen | Early (71) | `ILLNORS` | `5H NILL` (10, lv `ORS`) | `5H NILL` (10, lv `ORS`) | 0.0% | - | - |
| 5 | MikeThelen | Early (62) | `DGORSST` | `1L (W)ORD` (24) | `L10 GOD` (32, lv `RSST`) | 11.9% | Large | 15:34 |
| 6 | MikeThelen | Early (52) | `EGISSTT` | `8L TE(d)S` (12) | `8L GI(d)S` (18, lv `ESTT`) | 5.7% | Medium | 13:39 |
| 7 | MikeThelen | Middle (44) | `GIOSTTU` | `O11 T(R)OUT` (15, lv `GIS`) | `O11 G(R)OUT` (18, lv `IST`) | 1.1% | Small | - |
| 8 | MikeThelen | Middle (33) | `ADGHIIS` | `O3 AHI` (26, lv `DGIS`) | `14H AHIS` (27, lv `DGI`) | 0.2% | None | - |
| 9 | MikeThelen | Middle (27) | `ADDGIRS` | `E3 GRA(V)ID` (22) | `13M AD(O)` (19, lv `DGIRS`) | 1.2% | Small | 8:15 |
| 10 | MikeThelen | Middle (18) | `ADILNOS` | `1H LOAN(WORD)` (36, lv `DIS`) | `1H LOAN(WORD)` (36, lv `DIS`) | 0.0% | - | 6:24 |
| 11 | MikeThelen | Middle (10) | `CDEILNS` | `C8 (U)NSLICED` (74) | `C7 N(U)CLIDES` (80) | 0.4% | None | 4:33 |
| 12 | MikeThelen | PEG (1) | `ACIOQRS` | `F2 QIS` (46, lv `ACOR`) | `F2 QIS` (46, lv `ACOR`) | 0.0% | - | - |
| 13 | MikeThelen | Endgame (0) | `ACNOR` | `F9 ACORN` (18) | `F9 ACORN` (18) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen lost to Jackson Smylie 363-414 in a 13-turn game governed by several costly execution errors. The player recorded a mistake index of 2.4, featuring one large and two medium errors that severely eroded win equity. While endgame tile management and closing sequences were handled cleanly, multiple suboptimal board openings and defensive plays compromised overall accuracy.

## Key Mistake Patterns & Top Takeaways

1. Prioritize flexible leave structures over low-scoring positional plays, as seen on turn 2 where anchoring an awkward tile set degraded equity.
2. Evaluate defensive drops against high-scoring developmental options carefully, avoiding unnecessary passive play when stronger board control is available.
3. Maintain strict adherence to optimal lines in the early and middle game to prevent cumulative win-probability decay before the endgame.

## Clock & Time-Trouble Review

Clock management remained stable throughout the match, with remaining time consistently above the three-minute threshold. No critical mistakes were directly traceable to acute time trouble, though heavy time investments on specific middle-game turns preceded inaccuracies.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ADORSXY` — None (0.1%, -0.8 eq) | Clock: 24:11):** Played `8G DOXY` (30) vs. Optimal `8H OXY` (26). Played 8G DOXY for 30 points, leaving ARS; this matched engine equity closely compared to alternative OXY placements.
- **Turn 2 (`AALRSUV` — Medium (3.1%, -7.7 eq) | Clock: 21:45):** Played `6E VA(T)U` (9) vs. Optimal `I6 VA(X)` (14). Played 6E VATU for 9 points, yielding a medium mistake by failing to maximize board access and tile coordination relative to I6 VAX.
- **Turn 3 (`AJLLNRS` — Optimal):** Played `K9 RAJ` (33) vs. Optimal `K9 RAJ` (33). Executed the optimal 9-letter-hook line with K9 RAJ for 33 points, retaining LLNS without dropping equity.
- **Turn 4 (`ILLNORS` — Optimal):** Played `5H NILL` (10) vs. Optimal `5H NILL` (10). Played 5H NILL for 10 points, a standard blocking and shedding maneuver that preserved the required ORS leave.
- **Turn 5 (`DGORSST` — Large (11.9%) | Clock: 15:34):** Played `1L (W)ORD` (24) vs. Optimal `L10 GOD` (32). Played 1L WORD for 24 points, registering a large mistake by omitting the higher-scoring L10 GOD line which maintained superior win equity.
- **Turn 6 (`EGISSTT` — Medium (5.7%) | Clock: 13:39):** Played `8L TE(d)S` (12) vs. Optimal `8L GI(d)S` (18). Played 8L TEDS for 12 points, incurring a medium mistake by missing the cleaner 8L GIDS alternative.
- **Turn 7 (`GIOSTTU` — Small (1.1%, -4.0 eq)):** Played `O11 T(R)OUT` (15) vs. Optimal `O11 G(R)OUT` (18). Played O11 TROUT for 15 points, a small inaccuracy compared to the optimal GPOUT line.
- **Turn 8 (`ADGHIIS` — None (0.2%, --3.4 eq)):** Played `O3 AHI` (26) vs. Optimal `14H AHIS` (27). Played O3 AHI for 26 points, executing a sound board-management choice with minimal equity loss.
- **Turn 9 (`ADDGIRS` — Small (1.2%) | Clock: 8:15):** Played `E3 GRA(V)ID` (22) vs. Optimal `13M AD(O)` (19). Played E3 GRAVID for 22 points, a minor deviation that surrendered a fraction of equity compared to 13M ADO.
- **Turn 10 (`ADILNOS` — Optimal | Clock: 6:24):** Played `1H LOAN(WORD)` (36) vs. Optimal `1H LOAN(WORD)` (36). Executed the top-engine conversion 1H LOANWORD for 36 points, locking in an optimal score and leave.
- **Turn 11 (`CDEILNS` — None (0.4%, -8.9 eq) | Clock: 4:33):** Played `C8 (U)NSLICED` (74) vs. Optimal `C7 N(U)CLIDES` (80). Played C8 UNSLICED for 74 points, closely trailing the optimal C7 NUCLIDES bingo line.
- **Turn 12 (`ACIOQRS` — Optimal):** Played `F2 QIS` (46) vs. Optimal `F2 QIS` (46). Played F2 QIS for 46 points, executing the sole engine-approved move to dump the Q efficiently.
- **Turn 13 (`ACNOR` — Optimal):** Played `F9 ACORN` (18) vs. Optimal `F9 ACORN` (18). Played F9 ACORN for 18 points, closing out the game cleanly with the final tile out.
