# Scrabble Game Analysis: Wallace Schultz vs. Mike Thelen

- **Final Score:** Wallace Schultz 486 – Mike Thelen 364
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 2 | 3.6% | 6/3/2 | 4.70 | 1587 | 2 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (83) | `AEEGINO` | `9G AGE` (22, lv `EINO`) | `7F GONE` (22, lv `AEI`) | 2.4% | Small | 23:52 |
| 2 | MikeThelen | Early (73) | `EIINOOT` | `H8 (AG)IO` (5, lv `EINOT`) | `K2 OI` (8, lv `EINOT`) | 1.6% | Small | 21:50 |
| 3 | MikeThelen | Early (69) | `DEINOTU` | `6G OUT(L)INED` (63) | `6G OUT(L)INED` (63) | 0.0% | - | - |
| 4 | MikeThelen | Early (55) | `DEEJMNU` | `3G UNJ(A)M` (27, lv `DEE`) | `3J (A)DJU(R)E` (40, lv `EMN`) | 4.8% | Medium | - |
| 5 | MikeThelen | Middle (48) | `DEEEILR` | `H1 RE(N)D` (21, lv `EEIL`) | `H1 LI(N)E` (15, lv `DEER`) | 1.2% | Small | 15:29 |
| 6 | MikeThelen | Middle (39) | `?EEILVY` | `5A wEEVILY` (79) | `C7 VEIlE(D)LY` (88) | 4.9% | Medium | 14:33 |
| 7 | MikeThelen | Middle (32) | `HILNPRV` | `1L PI(S)H` (36, lv `LNRV`) | `1L PI(S)H` (36, lv `LNRV`) | 0.0% | - | - |
| 8 | MikeThelen | Middle (26) | `ABELNRV` | `L8 (Z)EBRA` (32, lv `LNV`) | `10G B(I)N` (20, lv `AELRV`) | 8.0% | Large | 9:58 |
| 9 | MikeThelen | Middle (19) | `ALNQRTV` | `11K T(R)ANQ` (28, lv `LRV`) | `O11 TRANQ` (51, lv `LV`) | 11.2% | Large | 8:34 |
| 10 | MikeThelen | Middle (11) | `CFLRTVW` | `3A C(U)RF` (18, lv `LTVW`) | `9K F(E)W` (22, lv `CLRTV`) | 3.5% | Medium | 7:46 |
| 11 | MikeThelen | EarlyPE (4) | `HILNTVW` | `E4 W(I)TH` (10, lv `ILNV`) | `5L WH(I)T` (21, lv `ILNV`) | 1.8% | Small | - |
| 12 | MikeThelen | Endgame (0) | `ILLNNOV` | `14M NIL` (16) | `14M NO` (14) | +7 pts | Small | ⏱️ 2:12 |
| 13 | MikeThelen | Endgame (0) | `LNOV` | `C7 L(U)V` (11) | `C7 V(U)LN` (12) | +3 pts | Small | - |

---

## High-Level Summary

MikeThelen dropped a 364-486 decision to Wallace Schultz in a contest marked by persistent inaccuracies and a heavy mistake index of 4.7. The player struggled with conversion throughout, committing three medium errors and two large errors that severely degraded win equity. Time management also deteriorated late, culminating in time trouble during the endgame phase.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal placement for power tiles like the Q; failing to maximize TRANQ at O11 cost over 11 percentage points of win equity.
2. Evaluate high-scoring leaves and board control options more carefully before committing to defensive or low-tempo exchanges and plays, as seen on turn 4.
3. Monitor clock consumption during complex middle-game transitions to avoid unforced tactical lapses and rushed endgame processing.

## Clock & Time-Trouble Review

Clock management was uneven, with heavy time expenditure earlier in the match leading directly to acute time trouble in the endgame with only 2:12 remaining by turn 12. This late time pressure contributed to sub-optimal tile sequencing during the final tracking sequences.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AEEGINO` — Small (2.4%, -5.6 eq) | Clock: 23:52):** Played `9G AGE` (22) vs. Optimal `7F GONE` (22). Playing 9G AGE for 22 is a minor inaccuracy compared to 7F GONE, slightly mismanaging the vowel-heavy leave.
- **Turn 2 (`EIINOOT` — Small (1.6%, -6.4 eq) | Clock: 21:50):** Played `H8 (AG)IO` (5) vs. Optimal `K2 OI` (8). Dumping low-scoring vowels with H8 (AG)IO keeps control flexible, though K2 OI was marginally cleaner for rack balance.
- **Turn 3 (`DEINOTU` — Optimal):** Played `6G OUT(L)INED` (63) vs. Optimal `6G OUT(L)INED` (63). Executing 6G OUTLINED clears the bingo cleanly for a top-equity score with zero loss.
- **Turn 4 (`DEEJMNU` — Medium (4.8%, -14.2 eq)):** Played `3G UNJ(A)M` (27) vs. Optimal `3J (A)DJU(R)E` (40). Playing 3G UNJAM misses the superior 3J ADJURE, sacrificing both immediate points and structural leave potential.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>3J (A)DJU(R)E</code> (40) | Rack: <code>DEEJMNU</code></summary>

  ![Turn 4 Board: 3J (A)DJU(R)E](../boards/turn-04-3J-ADJURE.svg)

  </details>

- **Turn 5 (`DEEEILR` — Small (1.2%, -10.9 eq) | Clock: 15:29):** Played `H1 RE(N)D` (21) vs. Optimal `H1 LI(N)E` (15). H1 REND is a minor slip that keeps a clunky duplicate-E leave instead of refining toward safer defense.
- **Turn 6 (`?EEILVY` — Medium (4.9%, -13.1 eq) | Clock: 14:33):** Played `5A wEEVILY` (79) vs. Optimal `C7 VEIlE(D)LY` (88). Dropping 5A WEEVILY scores heavily with the blank, but misses the tighter C7 VEILEDLY construction.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>C7 VEIlE(D)LY</code> (88) | Rack: <code>?EEILVY</code></summary>

  ![Turn 6 Board: C7 VEIlE(D)LY](../boards/turn-06-C7-VEIlEDLY.svg)

  </details>

- **Turn 7 (`HILNPRV` — Optimal):** Played `1L PI(S)H` (36) vs. Optimal `1L PI(S)H` (36). 1L PISH is an optimal defensive placement that correctly retains LNRV for future flexibility.
- **Turn 8 (`ABELNRV` — Large (8.0%, -13.0 eq) | Clock: 9:58):** Played `L8 (Z)EBRA` (32) vs. Optimal `10G B(I)N` (20). L8 ZEBRA is a large tactical error that misplays the Z distribution and surrenders substantial win equity compared to developing the board with BIN.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>10G B(I)N</code> (20) | Rack: <code>ABELNRV</code></summary>

  ![Turn 8 Board: 10G B(I)N](../boards/turn-08-10G-BIN.svg)

  </details>

- **Turn 9 (`ALNQRTV` — Large (11.2%, -25.7 eq) | Clock: 8:34):** Played `11K T(R)ANQ` (28) vs. Optimal `O11 TRANQ` (51). Playing 11K TRANQ instead of O11 TRANQ leaves the Q poorly integrated and tanks win probability by over 11 percent.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>O11 TRANQ</code> (51) | Rack: <code>ALNQRTV</code></summary>

  ![Turn 9 Board: O11 TRANQ](../boards/turn-09-O11-TRANQ.svg)

  </details>

- **Turn 10 (`CFLRTVW` — Medium (3.5%, -13.0 eq) | Clock: 7:46):** Played `3A C(U)RF` (18) vs. Optimal `9K F(E)W` (22). 3A CURF is a medium mistake that mishandles the consonant cluster, ignoring the stronger 9K FEW.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>9K F(E)W</code> (22) | Rack: <code>CFLRTVW</code></summary>

  ![Turn 10 Board: 9K F(E)W](../boards/turn-10-9K-FEW.svg)

  </details>

- **Turn 11 (`HILNTVW` — Small (1.8%, -13.1 eq)):** Played `E4 W(I)TH` (10) vs. Optimal `5L WH(I)T` (21). E4 WITH scores 10 in the pre-endgame phase, a minor loss compared to exploring higher-converting options like 5L WHIT.
- **Turn 12 (`ILLNNOV` — Small (+7 pts) | Clock: 2:12 (Time Trouble)):** Played `14M NIL` (16) vs. Optimal `14M NO` (14). Operating under time trouble, 14M NIL is a slight endgame inaccuracy that concedes minor spread.
- **Turn 13 (`LNOV` — Small (+3 pts)):** Played `C7 L(U)V` (11) vs. Optimal `C7 V(U)LN` (12). Closing out the match with C7 LUV is a minor endgame sub-optimization given the restricted 4-tile rack.
