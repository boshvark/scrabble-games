# Scrabble Game Analysis: Mike Thelen vs. Jackson Smylie

- **Final Score:** Mike Thelen 363 – Jackson Smylie 414
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 6 | 1.8% | 3/2/1 | 2.60 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ADORSXY` | `8G DOXY` (30, lv `ARS`) | `8G DOXY` (30, lv `ARS`) | 0.0% | - | 24:11 |
| 2 | MikeThelen | Early (79) | `AALRSUV` | `6E VA(T)U` (9, lv `ALRS`) | `I6 VA(X)` (14, lv `ALRSU`) | 1.1% | Small | 21:45 |
| 3 | MikeThelen | Early (74) | `AJLLNRS` | `K9 RAJ` (33, lv `LLNS`) | `K9 LARN` (21, lv `JLS`) | 0.5% | None | - |
| 4 | MikeThelen | Early (71) | `ILLNORS` | `5H NILL` (10, lv `ORS`) | `5H NILL` (10, lv `ORS`) | 0.0% | - | - |
| 5 | MikeThelen | Early (62) | `DGORSST` | `1L (W)ORD` (24) | `L10 GOD` (32, lv `RSST`) | 11.6% | Large | 15:34 |
| 6 | MikeThelen | Early (52) | `EGISSTT` | `8L TE(d)S` (12) | `O7 TEGS` (20, lv `IST`) | 4.2% | Medium | 13:39 |
| 7 | MikeThelen | Middle (44) | `GIOSTTU` | `O11 T(R)OUT` (15) | `O11 G(R)OUT` (18, lv `IST`) | 4.0% | Medium | - |
| 8 | MikeThelen | Middle (33) | `ADGHIIS` | `O3 AHI` (26, lv `DGIS`) | `O3 AHI` (26, lv `DGIS`) | 0.0% | - | - |
| 9 | MikeThelen | Middle (27) | `ADDGIRS` | `E3 GRA(V)ID` (22) | `13M AD(O)` (19, lv `DGIRS`) | 1.3% | Small | 8:15 |
| 10 | MikeThelen | Middle (18) | `ADILNOS` | `1H LOAN(WORD)` (36, lv `DIS`) | `1H LOAN(WORD)` (36, lv `DIS`) | 0.0% | - | 6:24 |
| 11 | MikeThelen | Middle (10) | `CDEILNS` | `C8 (U)NSLICED` (74) | `C7 N(U)CLIDES` (80) | 0.8% | Small | 4:33 |
| 12 | MikeThelen | PEG (1) | `ACIOQRS` | `F2 QIS` (46, lv `ACOR`) | `F2 QIS` (46, lv `ACOR`) | 0.0% | - | - |
| 13 | MikeThelen | Endgame (0) | `ACNOR` | `F9 ACORN` (18) | `F9 ACORN` (18) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen lost to Jackson Smylie by a final score of 414-363. The game featured multiple costly inaccuracies, including a large mistake on turn 5 and two medium errors on turns 6 and 7, resulting in a mistake index of 2.6. Despite solid finding of optimal plays in the opening and endgame phases, cumulative tactical lapses in the early and middle game contributed significantly to the deficit.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal board positioning over low-scoring development plays when premium scoring squares or superior leaves are available, as seen on turn 5.
2. Monitor tile tracking and endgame board geometry closely to avoid missing high-scoring lines like N(U)CLIDES on turn 11.
3. Manage clock reserves efficiently across the middle game to avoid rushing complex rack evaluations in critical board states.

## Clock & Time-Trouble Review

Clock management was generally steady, with time remaining above the three-minute threshold throughout the match. No explicit time-trouble mistakes occurred, though heavy time investments on turns 2 and 5 indicate occasional difficulty balancing complex board evaluations.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ADORSXY` — Optimal | Clock: 24:11):** Played `8G DOXY` (30) vs. Optimal `8G DOXY` (30). Played 8G DOXY for 30 points, leaving ARS, which matched the optimal engine choice for an even opening score and leave.
- **Turn 2 (`AALRSUV` — Small (1.1%, -3.5 eq) | Clock: 21:45):** Played `6E VA(T)U` (9) vs. Optimal `I6 VA(X)` (14). Played 6E VA(T)U for 9 points, representing a small mistake that conceded equity compared to I6 VA(X).
- **Turn 3 (`AJLLNRS` — Suboptimal (0.5%, -1.9 eq)):** Played `K9 RAJ` (33) vs. Optimal `K9 LARN` (21). Played K9 RAJ for 33 points, leaving LLNS, successfully capturing a higher score than the defensive LARN option.
- **Turn 4 (`ILLNORS` — Optimal):** Played `5H NILL` (10) vs. Optimal `5H NILL` (10). Played 5H NILL for 10 points, leaving ORS, executing the optimal continuation without losing win equity.
- **Turn 5 (`DGORSST` — Large (11.6%) | Clock: 15:34):** Played `1L (W)ORD` (24) vs. Optimal `L10 GOD` (32). Played 1L (W)ORD for 24 points, registering a large mistake by ignoring the superior L10 GOD line for 32 points.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>L10 GOD</code> (32) | Rack: <code>DGORSST</code></summary>

  ![Turn 5 Board: L10 GOD](../boards/turn-05-L10-GOD.svg)

  </details>

- **Turn 6 (`EGISSTT` — Medium (4.2%) | Clock: 13:39):** Played `8L TE(d)S` (12) vs. Optimal `O7 TEGS` (20). Played 8L TE(d)S for 12 points, a medium mistake that missed the stronger O7 TEGS alternative.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>O7 TEGS</code> (20) | Rack: <code>EGISSTT</code></summary>

  ![Turn 6 Board: O7 TEGS](../boards/turn-06-O7-TEGS.svg)

  </details>

- **Turn 7 (`GIOSTTU` — Medium (4.0%)):** Played `O11 T(R)OUT` (15) vs. Optimal `O11 G(R)OUT` (18). Played O11 T(R)OUT for 15 points, marking a medium mistake compared to the optimal G(R)OUT play.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>O11 G(R)OUT</code> (18) | Rack: <code>GIOSTTU</code></summary>

  ![Turn 7 Board: O11 G(R)OUT](../boards/turn-07-O11-GROUT.svg)

  </details>

- **Turn 8 (`ADGHIIS` — Optimal):** Played `O3 AHI` (26) vs. Optimal `O3 AHI` (26). Played O3 AHI for 26 points, matching the optimal board line while retaining a workable DGIS leave.
- **Turn 9 (`ADDGIRS` — Small (1.3%) | Clock: 8:15):** Played `E3 GRA(V)ID` (22) vs. Optimal `13M AD(O)` (19). Played E3 GRA(V)ID for 22 points, a small inaccuracy relative to the 13M AD(O) defensive candidate.
- **Turn 10 (`ADILNOS` — Optimal | Clock: 6:24):** Played `1H LOAN(WORD)` (36) vs. Optimal `1H LOAN(WORD)` (36). Played 1H LOAN(WORD) for 36 points, executing the top-ranked engine play to perfection.
- **Turn 11 (`CDEILNS` — Small (0.8%, -11.2 eq) | Clock: 4:33):** Played `C8 (U)NSLICED` (74) vs. Optimal `C7 N(U)CLIDES` (80). Played C8 (U)NSLICED for 74 points, a small mistake that left a higher-scoring line on the board with C7 N(U)CLIDES.
- **Turn 12 (`ACIOQRS` — Optimal):** Played `F2 QIS` (46) vs. Optimal `F2 QIS` (46). Played F2 QIS for 46 points, accurately converting the Q power tile into a top-scoring pre-endgame play.
- **Turn 13 (`ACNOR` — Optimal):** Played `F9 ACORN` (18) vs. Optimal `F9 ACORN` (18). Played F9 ACORN for 18 points, cleanly emptying the final rack to conclude the endgame phase.
