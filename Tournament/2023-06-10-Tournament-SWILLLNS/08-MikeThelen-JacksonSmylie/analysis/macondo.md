# Scrabble Game Analysis: Mike Thelen vs. Jackson Smylie

- **Final Score:** Mike Thelen 363 – Jackson Smylie 414
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 7 | 1.9% | 4/1/1 | 2.30 | 1900 | 1 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ADORSXY` | `8G DOXY` (30, lv `ARS`) | `8G DOXY` (30, lv `ARS`) | 0.0% | - | 24:11 |
| 2 | MikeThelen | Early (79) | `AALRSUV` | `6E VA(T)U` (9, lv `ALRS`) | `I6 VA(X)` (14, lv `ALRSU`) | 2.7% | Small | 21:45 |
| 3 | MikeThelen | Early (74) | `AJLLNRS` | `K9 RAJ` (33, lv `LLNS`) | `K9 RAJ` (33, lv `LLNS`) | 0.0% | - | - |
| 4 | MikeThelen | Early (71) | `ILLNORS` | `5H NILL` (10, lv `ORS`) | `11K (J)ILL` (11, lv `NORS`) | 0.3% | Small | - |
| 5 | MikeThelen | Early (62) | `DGORSST` | `1L (W)ORD` (24, lv `GSST`) | `L10 GOD` (32, lv `RSST`) | 11.2% | Large | 15:34 |
| 6 | MikeThelen | Early (52) | `EGISSTT` | `8L TE(d)S` (12, lv `GIST`) | `O7 TEGS` (20, lv `IST`) | 5.2% | Medium | 13:39 |
| 7 | MikeThelen | Middle (44) | `GIOSTTU` | `O11 T(R)OUT` (15, lv `GIS`) | `O11 G(R)OUT` (18, lv `IST`) | 2.8% | Small | - |
| 8 | MikeThelen | Middle (33) | `ADGHIIS` | `O3 AHI` (26, lv `DGIS`) | `O3 AHI` (26, lv `DGIS`) | 0.0% | - | - |
| 9 | MikeThelen | Middle (27) | `ADDGIRS` | `E3 GRA(V)ID` (22, lv `DS`) | `13M AD(O)` (19, lv `DGIRS`) | 1.1% | Small | 8:15 |
| 10 | MikeThelen | Middle (18) | `ADILNOS` | `1H LOAN(WORD)` (36, lv `DIS`) | `1H LOAN(WORD)` (36, lv `DIS`) | 0.0% | - | 6:24 |
| 11 | MikeThelen | Middle (10) | `CDEILNS` | `C8 (U)NSLICED` (74) | `C7 N(U)CLIDES` (80) | 0.0% | - | 4:33 |
| 12 | MikeThelen | PEG (1) | `ACIOQRS` | `F2 QIS` (46, lv `ACOR`) | `F2 QIS` (46, lv `ACOR`) | 0.0% | - | - |
| 13 | MikeThelen | Endgame (0) | `ACNOR` | `F9 ACORN` (18) | `F9 ACORN` (18) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen lost to Jackson Smylie 363-414 in a game featuring an estimated ELO of 1900 and a mistake index of 2.30. Accuracy suffered due to multiple medium and large execution errors in the early and middle phases despite finding 7 optimal moves. Costly tactical inaccuracies on turns 5 and 6 significantly damaged win equity.

## Key Mistake Patterns & Top Takeaways

1. Prioritize board control and efficient scoring over low-scoring vowel dumps, as demonstrated by the large mistake on turn 5 when ignoring the 32-point L10 GOD.
2. Manage time allocations more evenly across early-phase complex racks to avoid compounding errors in subsequent turns.
3. Maintain precise leave evaluation during late pre-endgame transitions to protect win equity and tile distribution.

## Clock & Time-Trouble Review

Clock management was generally steady with ample time preserved throughout the middle game, and no moves were made under formal time trouble (<= 3:00). However, heavy time investment on turn 5 (371 seconds) preceded a large engine error.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ADORSXY` — Optimal | Clock: 24:11):** Played `8G DOXY` (30) vs. Optimal `8G DOXY` (30). Played 8G DOXY for 30 points, executing the top engine candidate while retaining a balanced ARS leave.
- **Turn 2 (`AALRSUV` — Small (2.7%, -6.6 eq) | Clock: 21:45):** Played `6E VA(T)U` (9) vs. Optimal `I6 VA(X)` (14). Played 6E VA(T)U for 9 points, a small mistake that lost 2.68% win probability compared to the optimal I6 VA(X).
- **Turn 3 (`AJLLNRS` — Optimal):** Played `K9 RAJ` (33) vs. Optimal `K9 RAJ` (33). Played K9 RAJ for 33 points, matching the optimal line and managing the heavy J-rack effectively.
- **Turn 4 (`ILLNORS` — Small (0.3%, -1.0 eq)):** Played `5H NILL` (10) vs. Optimal `11K (J)ILL` (11). Played 5H NILL for 10 points, a small mistake yielding 0.3% win probability loss against 11K (J)ILL.
- **Turn 5 (`DGORSST` — Large (11.2%, -24.2 eq) | Clock: 15:34):** Played `1L (W)ORD` (24) vs. Optimal `L10 GOD` (32). Played 1L (W)ORD for 24 points, committing a large mistake that cost 11.22% win equity by missing L10 GOD.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>L10 GOD</code> (32) | Rack: <code>DGORSST</code></summary>

  ![Turn 5 Board: L10 GOD](../boards/turn-05-L10-GOD.svg)

  </details>

- **Turn 6 (`EGISSTT` — Medium (5.2%, -12.0 eq) | Clock: 13:39):** Played `8L TE(d)S` (12) vs. Optimal `O7 TEGS` (20). Played 8L TE(d)S for 12 points, a medium mistake losing 5.21% win equity compared to O7 TEGS.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>O7 TEGS</code> (20) | Rack: <code>EGISSTT</code></summary>

  ![Turn 6 Board: O7 TEGS](../boards/turn-06-O7-TEGS.svg)

  </details>

- **Turn 7 (`GIOSTTU` — Small (2.8%, -7.0 eq)):** Played `O11 T(R)OUT` (15) vs. Optimal `O11 G(R)OUT` (18). Played O11 T(R)OUT for 15 points, a small mistake losing 2.78% win probability versus O11 G(R)OUT.
- **Turn 8 (`ADGHIIS` — Optimal):** Played `O3 AHI` (26) vs. Optimal `O3 AHI` (26). Played O3 AHI for 26 points, matching the optimal candidate and securing a steady board continuation.
- **Turn 9 (`ADDGIRS` — Small (1.1%, -3.3 eq) | Clock: 8:15):** Played `E3 GRA(V)ID` (22) vs. Optimal `13M AD(O)` (19). Played E3 GRA(V)ID for 22 points, a small mistake losing 1.13% win equity compared to 13M AD(O).
- **Turn 10 (`ADILNOS` — Optimal | Clock: 6:24):** Played `1H LOAN(WORD)` (36) vs. Optimal `1H LOAN(WORD)` (36). Played 1H LOAN(WORD) for 36 points, executing the top-rated engine play to maximize scoring output.
- **Turn 11 (`CDEILNS` — Optimal | Clock: 4:33):** Played `C8 (U)NSLICED` (74) vs. Optimal `C7 N(U)CLIDES` (80). Played C8 (U)NSLICED for 74 points, an engine-approved bingo that nearly equaled the optimal C7 N(U)CLIDES.
- **Turn 12 (`ACIOQRS` — Optimal):** Played `F2 QIS` (46) vs. Optimal `F2 QIS` (46). Played F2 QIS for 46 points, correctly utilizing the Q-tile with the optimal pegging move.
- **Turn 13 (`ACNOR` — Optimal):** Played `F9 ACORN` (18) vs. Optimal `F9 ACORN` (18). Played F9 ACORN for 18 points, executing the only available endgame play to close the board.
