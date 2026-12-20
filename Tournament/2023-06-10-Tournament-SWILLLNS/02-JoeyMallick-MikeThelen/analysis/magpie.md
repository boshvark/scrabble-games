# Scrabble Game Analysis: Joey Mallick vs. Mike Thelen

- **Final Score:** Joey Mallick 419 – Mike Thelen 389
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 4 | 4.1% | 3/3/3 | 5.10 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (82) | `NOOSTUU` | `E8 (B)OUT` (12, lv `NOSU`) | `E8 (B)OUT` (12, lv `NOSU`) | 0.0% | - | 23:28 |
| 2 | MikeThelen | Early (72) | `?HNNOSU` | `H1 NOSH` (47, lv `?NU`) | `12B NONSUcH` (83) | 1.9% | Small | 21:10 |
| 3 | MikeThelen | Early (64) | `?EFNQSU` | `2F QU(OD)` (34, lv `?EFNS`) | `J6 FE` (30, lv `?NQSU`) | 3.5% | Medium | 20:41 |
| 4 | MikeThelen | Early (60) | `?AEFNSS` | `N1 SuNSAFE*` (0) | `N2 FAStENS` (85) | 16.4% | Large | 19:44 |
| 5 | MikeThelen | Early (50) | `CEIILOS` | `O7 LEI` (11, lv `CIOS`) | `O7 LOCIE` (23, lv `IS`) | 3.3% | Medium | - |
| 6 | MikeThelen | Middle (40) | `CDEIOOS` | `H11 (D)IODE` (24, lv `COS`) | `3M O(N)` (12, lv `CDEIOS`) | 2.0% | Small | - |
| 7 | MikeThelen | Middle (32) | `CFORRST` | `I13 F(I)R` (21, lv `CORST`) | `15A CROFTS` (47, lv `R`) | 2.0% | Small | 10:29 |
| 8 | MikeThelen | Middle (26) | `CHJORST` | `14B JOT` (27, lv `CHRS`) | `K8 JOTS` (42, lv `CHR`) | 7.6% | Large | 8:45 |
| 9 | MikeThelen | Middle (19) | `CHILRST` | `K6 LICHTS` (48, lv `R`) | `K6 LICHTS` (48, lv `R`) | 0.0% | - | 8:11 |
| 10 | MikeThelen | Middle (10) | `AEEELRY` | `7E AYE` (22) | `10I YE(T)` (17, lv `AEELR`) | 5.2% | Medium | 5:32 |
| 11 | MikeThelen | EarlyPE (3) | `BEEGLNR` | `9D B(O)NG` (21) | `9C EB(O)N` (13, lv `EGLR`) | 11.8% | Large | - |
| 12 | MikeThelen | Endgame (0) | `CEEEELR` | `M11 CREE(D)` (16, lv `EEL`) | `M11 CREE(D)` (16, lv `EEL`) | 0.0% | - | - |
| 13 | MikeThelen | Endgame (0) | `EEL` | `10A EEL` (7) | `10A EEL` (7) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen lost to Joey Mallick 419-389 in NWL23, exhibiting a high error rate with a mistake index of 5.1 across 13 turns. The game featured 3 large and 3 medium inaccuracies, most notably an unchallenged phony that proved fatal to win equity. Despite accurate endgame execution, multiple squandered scoring opportunities and structural errors compounded the deficit.

## Key Mistake Patterns & Top Takeaways

1. Avoid high-risk, unverified phonies like SuNSAFE* on turn 4; sticking to verified extensions like FAStENS preserves win probability instead of forfeiting the turn entirely.
2. Prioritize heavy scoring opportunities with the blank and power tiles early, such as playing NONSUcH on turn 2 rather than settling for a modest leave.
3. Manage pre-endgame transitions more accurately, avoiding sub-optimal placements like B(O)NG on turn 11 that yield poor equity relative to available alternatives.

## Clock & Time-Trouble Review

Clock management was generally sound, with adequate time preserved through the middle game without entering time trouble. However, heavy time investments on turns like 7 (555 seconds) and 10 (159 seconds) indicate calculation bottlenecks that did not prevent subsequent inaccuracies.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`NOOSTUU` — Optimal | Clock: 23:28):** Played `E8 (B)OUT` (12) vs. Optimal `E8 (B)OUT` (12). Played E8 (B)OUT for 12 points, retaining NOSU, which matches the optimal continuation and maintains balanced vowel-consonant distribution.
- **Turn 2 (`?HNNOSU` — Small (1.9%, -3.8 eq) | Clock: 21:10):** Played `H1 NOSH` (47) vs. Optimal `12B NONSUcH` (83). Played H1 NOSH for 47 points instead of the much stronger NONSUcH for 83, missing a prime chance to utilize the blank for maximum value.
- **Turn 3 (`?EFNQSU` — Medium (3.5%, -7.3 eq) | Clock: 20:41):** Played `2F QU(OD)` (34) vs. Optimal `J6 FE` (30). Played 2F QU(OD) for 34 points, committing a medium mistake by failing to prioritize board control or cleaner leaves available with J6 FE.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>J6 FE</code> (30) | Rack: <code>?EFNQSU</code></summary>

  ![Turn 3 Board: J6 FE](../boards/turn-03-J6-FE.svg)

  </details>

- **Turn 4 (`?AEFNSS` — Large (16.4%) | Clock: 19:44):** Played `N1 SuNSAFE*` (0) vs. Optimal `N2 FAStENS` (85). Played N1 SuNSAFE* for 0 points, a risky unchallenged phony that stayed on the board and cost a large win probability drop compared to FAStENS.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>N2 FAStENS</code> (85) | Rack: <code>?AEFNSS</code></summary>

  ![Turn 4 Board: N2 FAStENS](../boards/turn-04-N2-FAStENS.svg)

  </details>

- **Turn 5 (`CEIILOS` — Medium (3.3%, -6.0 eq)):** Played `O7 LEI` (11) vs. Optimal `O7 LOCIE` (23). Played O7 LEI for 11 points, a medium mistake that sacrificed board position and scoring compared to LOCIE.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>O7 LOCIE</code> (23) | Rack: <code>CEIILOS</code></summary>

  ![Turn 5 Board: O7 LOCIE](../boards/turn-05-O7-LOCIE.svg)

  </details>

- **Turn 6 (`CDEIOOS` — Small (2.0%, -3.3 eq)):** Played `H11 (D)IODE` (24) vs. Optimal `3M O(N)` (12). Played H11 (D)IODE for 24 points, a small inaccuracy in a defensive board state where tighter vowel management was preferred.
- **Turn 7 (`CFORRST` — Small (2.0%, -8.4 eq) | Clock: 10:29):** Played `I13 F(I)R` (21) vs. Optimal `15A CROFTS` (47). Played I13 F(I)R for 21 points after heavy clock consumption, missing the higher-scoring CROFTS.
- **Turn 8 (`CHJORST` — Large (7.6%, -9.9 eq) | Clock: 8:45):** Played `14B JOT` (27) vs. Optimal `K8 JOTS` (42). Played 14B JOT for 27 points, a large mistake that left significant points on the board compared to JOTS or JOSH.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>K8 JOTS</code> (42) | Rack: <code>CHJORST</code></summary>

  ![Turn 8 Board: K8 JOTS](../boards/turn-08-K8-JOTS.svg)

  </details>

- **Turn 9 (`CHILRST` — Optimal | Clock: 8:11):** Played `K6 LICHTS` (48) vs. Optimal `K6 LICHTS` (48). Played K6 LICHTS for 48 points, perfectly capitalizing on the rack to execute the top engine play.
- **Turn 10 (`AEEELRY` — Medium (5.2%) | Clock: 5:32):** Played `7E AYE` (22) vs. Optimal `10I YE(T)` (17). Played 7E AYE for 22 points, a medium mistake that failed to optimize the available letter combinations.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>10I YE(T)</code> (17) | Rack: <code>AEEELRY</code></summary>

  ![Turn 10 Board: 10I YE(T)](../boards/turn-10-10I-YET.svg)

  </details>

- **Turn 11 (`BEEGLNR` — Large (11.8%)):** Played `9D B(O)NG` (21) vs. Optimal `9C EB(O)N` (13). Played 9D B(O)NG for 21 points in the pre-endgame, registering a large mistake that degraded equity relative to EB(O)N.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>9C EB(O)N</code> (13) | Rack: <code>BEEGLNR</code></summary>

  ![Turn 11 Board: 9C EB(O)N](../boards/turn-11-9C-EBON.svg)

  </details>

- **Turn 12 (`CEEEELR` — Optimal):** Played `M11 CREE(D)` (16) vs. Optimal `M11 CREE(D)` (16). Played M11 CREE(D) for 16 points, cleanly executing the optimal endgame line.
- **Turn 13 (`EEL` — Optimal):** Played `10A EEL` (7) vs. Optimal `10A EEL` (7). Played 10A EEL for 7 points, cleanly closing out the game on the final turn.
