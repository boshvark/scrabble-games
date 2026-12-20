# Scrabble Game Analysis: Mike Thelen vs. Laurie Cohen

- **Final Score:** Mike Thelen 475 – Laurie Cohen 463
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 11 | 3 | 8.7% | 2/1/5 | 5.90 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ADEFILS` | `8D FIELD` (26, lv `AS`) | `(exch F)` (0, lv `ADEILS`) | 2.4% | Small | 23:29 |
| 2 | MikeThelen | Early (78) | `ABEHIRS` | `11E BEARISH*` (0) | `C6 BEARISH` (74) | 9.5% | Large | - |
| 3 | MikeThelen | Early (68) | `HINOOVV` | `H5 VOI(D)` (8) | `H11 (R)HINO` (36, lv `OVV`) | 4.4% | Medium | 20:15 |
| 4 | MikeThelen | Early (58) | `DEHNOUV` | `H11 (R)OVEN` (27) | `C10 VO(D)UN` (18, lv `DEH`) | 2.5% | Small | 17:48 |
| 5 | MikeThelen | Middle (47) | `AAHOQUU` | `10I QUA` (34, lv `AHOU`) | `2F QUAHAU(G)` (42, lv `O`) | 7.9% | Large | 14:02 |
| 6 | MikeThelen | Middle (42) | `AHIINOU` | `C9 HOU(D)IN*` (0) | `C10 AU(D)IO` (12, lv `HIN`) | 24.7% | Large | 11:11 |
| 7 | MikeThelen | Middle (30) | `ABIPSTT` | `B4 BAPTIST` (78) | `B4 BAPTIST` (78) | 0.0% | - | 9:59 |
| 8 | MikeThelen | Middle (20) | `ACEGUXY` | `A7 AX` (56) | `A7 EX` (56, lv `ACGUY`) | 13.2% | Large | 9:06 |
| 9 | MikeThelen | Middle (11) | `ACEEGUY` | `A1 YUGA` (32, lv `CEE`) | `A1 YUGA` (32, lv `CEE`) | 0.0% | - | 6:34 |
| 10 | MikeThelen | EarlyPE (5) | `CDEEJKP` | `2L (G)ECK` (22) | `3C PECK` (30, lv `DEJ`) | 31.2% | Large | 4:12 |
| 11 | MikeThelen | PEG (1) | `DEEJPUZ` | `12L J(E)EZ` (60, lv `DEPU`) | `12L J(E)EZ` (60, lv `DEPU`) | 0.0% | - | 3:01 |

---

## High-Level Summary

MikeThelen defeated Laurie Cohen 475-463 in an 11-turn game characterized by multiple severe inaccuracies and a mistake index of 5.9. Despite securing the win, the player recorded five large mistakes and two medium errors, largely driven by high-risk plays including unchallenged phonies. Accurate endgames and high-scoring board openings prevented these miscues from costing the match.

## Key Mistake Patterns & Top Takeaways

1. Eliminate risky speculative plays like BEARISH* and HOUDIN* that fail engine verification; clean lexicon reliance prevents devastating lost turns.
2. Prioritize optimal Q placements such as QUAHAU(G) over isolated 3-letter drops to maximize tile flow and offensive output.
3. Preserve tactical flexibility in the pre-endgame phase by converting high-value point plays like PECK instead of suboptimal defensive placements.

## Clock & Time-Trouble Review

Clock usage was steady throughout, with remaining time dropping from 23:29 to 3:01 without crossing into severe time trouble under 3 minutes. The player maintained adequate pacing, spending between one and three minutes on complex middle-game turns.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ADEFILS` — Small (2.4%, -4.1 eq) | Clock: 23:29):** Played `8D FIELD` (26) vs. Optimal `(exch F)` (0). Played FIELD for 26, missing an exchange of the F to improve the ADEVILS leave.
- **Turn 2 (`ABEHIRS` — Large (9.5%)):** Played `11E BEARISH*` (0) vs. Optimal `C6 BEARISH` (74). Played the unchallenged phony BEARISH*, losing the turn entirely and dropping 9.5% in win equity compared to C6 BEARISH.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>C6 BEARISH</code> (74) | Rack: <code>ABEHIRS</code></summary>

  ![Turn 2 Board: C6 BEARISH](../boards/turn-02-C6-BEARISH.svg)

  </details>

- **Turn 3 (`HINOOVV` — Medium (4.4%) | Clock: 20:15):** Played `H5 VOI(D)` (8) vs. Optimal `H11 (R)HINO` (36). Played VOI(D) for 8 points off HINOOVV, missing the structural R-hook continuation at H11 for 36 points.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>H11 (R)HINO</code> (36) | Rack: <code>HINOOVV</code></summary>

  ![Turn 3 Board: H11 (R)HINO](../boards/turn-03-H11-RHINO.svg)

  </details>

- **Turn 4 (`DEHNOUV` — Small (2.5%) | Clock: 17:48):** Played `H11 (R)OVEN` (27) vs. Optimal `C10 VO(D)UN` (18). Played (R)OVEN for 27 to manage the DEHNOUV rack, a small inaccuracy compared to C10 VO(D)UN.
- **Turn 5 (`AAHOQUU` — Large (7.9%, -14.0 eq) | Clock: 14:02):** Played `10I QUA` (34) vs. Optimal `2F QUAHAU(G)` (42). Played QUA for 34 from AAHOQUU, missing the full anagram extension QUAHAU(G) for 42 points.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>2F QUAHAU(G)</code> (42) | Rack: <code>AAHOQUU</code></summary>

  ![Turn 5 Board: 2F QUAHAU(G)](../boards/turn-05-2F-QUAHAUG.svg)

  </details>

- **Turn 6 (`AHIINOU` — Large (24.7%) | Clock: 11:11):** Played `C9 HOU(D)IN*` (0) vs. Optimal `C10 AU(D)IO` (12). Played the unchallenged phony HOUDIN* for 0 points, sacrificing significant win equity instead of routing a safe play through C10.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>C10 AU(D)IO</code> (12) | Rack: <code>AHIINOU</code></summary>

  ![Turn 6 Board: C10 AU(D)IO](../boards/turn-06-C10-AUDIO.svg)

  </details>

- **Turn 7 (`ABIPSTT` — Optimal | Clock: 9:59):** Played `B4 BAPTIST` (78) vs. Optimal `B4 BAPTIST` (78). Played BAPTIST for 78 points, matching the optimal top-engine candidate and leveling the board state.
- **Turn 8 (`ACEGUXY` — Large (13.2%) | Clock: 9:06):** Played `A7 AX` (56) vs. Optimal `A7 EX` (56). Played AX for 56 points, missing the slightly superior EX option which maintained a stronger leave.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>A7 EX</code> (56) | Rack: <code>ACEGUXY</code></summary>

  ![Turn 8 Board: A7 EX](../boards/turn-08-A7-EX.svg)

  </details>

- **Turn 9 (`ACEEGUY` — Optimal | Clock: 6:34):** Played `A1 YUGA` (32) vs. Optimal `A1 YUGA` (32). Played YUGA for 32 points, executing the exact top engine choice to hold CEE.
- **Turn 10 (`CDEEJKP` — Large (31.2%) | Clock: 4:12):** Played `2L (G)ECK` (22) vs. Optimal `3C PECK` (30). Played (G)ECK for 22 points, missing the superior 3C PECK option for 30 points and better leave management.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>3C PECK</code> (30) | Rack: <code>CDEEJKP</code></summary>

  ![Turn 10 Board: 3C PECK](../boards/turn-10-3C-PECK.svg)

  </details>

- **Turn 11 (`DEEJPUZ` — Optimal | Clock: 3:01):** Played `12L J(E)EZ` (60) vs. Optimal `12L J(E)EZ` (60). Played J(E)EZ for 60 points in the endgame, converting the optimal high-scoring move.
