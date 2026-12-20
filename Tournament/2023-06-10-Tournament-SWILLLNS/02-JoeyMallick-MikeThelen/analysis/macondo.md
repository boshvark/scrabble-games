# Scrabble Game Analysis: Joey Mallick vs. Mike Thelen

- **Final Score:** Joey Mallick 419 – Mike Thelen 389
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 6 | 1.9% | 3/4/0 | 2.60 | 1850 | 2 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (82) | `NOOSTUU` | `E8 (B)OUT` (12, lv `NOSU`) | `E8 (B)OUT` (12, lv `NOSU`) | 0.0% | - | 23:28 |
| 2 | MikeThelen | Early (72) | `?HNNOSU` | `H1 NOSH` (47, lv `?NU`) | `12B NONSUcH` (83) | 1.1% | Small | 21:10 |
| 3 | MikeThelen | Early (64) | `?EFNQSU` | `2F QU(OD)` (34, lv `?EFNS`) | `J6 FE` (30, lv `?NQSU`) | 3.1% | Medium | 20:41 |
| 4 | MikeThelen | Early (60) | `?AEFNSS` | `N1 SuNSAFE` (97) | `N1 SuNSAFE` (97) | 0.0% | - | 19:44 |
| 5 | MikeThelen | Early (50) | `CEIILOS` | `O7 LEI` (11, lv `CIOS`) | `O7 LOCIE` (23, lv `IS`) | 4.1% | Medium | - |
| 6 | MikeThelen | Middle (40) | `CDEIOOS` | `H11 (D)IODE` (24, lv `COS`) | `5I (TA)O` (12, lv `CDEIOS`) | 3.7% | Medium | - |
| 7 | MikeThelen | Middle (32) | `CFORRST` | `I13 F(I)R` (21, lv `CORST`) | `15A CROFTS` (47, lv `R`) | 0.6% | Small | 10:29 |
| 8 | MikeThelen | Middle (26) | `CHJORST` | `14B JOT` (27, lv `CHRS`) | `K8 JOTS` (42, lv `CHR`) | 1.7% | Small | 8:45 |
| 9 | MikeThelen | Middle (19) | `CHILRST` | `K6 LICHTS` (48, lv `R`) | `K6 LICHTS` (48, lv `R`) | 0.0% | - | 8:11 |
| 10 | MikeThelen | Middle (10) | `AEEELRY` | `7E AYE` (22, lv `EELR`) | `7E AYE` (22, lv `EELR`) | 0.0% | - | 5:32 |
| 11 | MikeThelen | EarlyPE (3) | `BEEGLNR` | `9D B(O)NG` (21, lv `EELR`) | `G10 R(U)B` (9, lv `EEGLN`) | 6.4% | Medium | - |
| 12 | MikeThelen | Endgame (0) | `CEEEELR` | `M11 CREE(D)` (16) | `M11 CREE(D)` (16) | 0.0% | - | - |
| 13 | MikeThelen | Endgame (0) | `EEL` | `10A EEL` (7) | `10A EEL` (7) | 0.0% | - | - |

---

## High-Level Summary

Mike Thelen lost to Joey Mallick 419-389 in a 13-turn match. Engine metrics show an estimated ELO of 1850 with a mistake index of 2.6, characterized by four medium and three small inaccuracies. The loss stemmed from sub-optimal tile management in the middle game and failure to capitalize on higher-scoring board openings.

## Key Mistake Patterns & Top Takeaways

1. Prioritize deep rack analysis over quick scoring options to avoid missing high-scoring placements like NONSUcH on turn 2.
2. Manage power tiles and vowels precisely in the late-middle game; dumping heavy consonant leaves without tracking outs tanks win equity.
3. Maintain steady clock tempo during critical mid-game transitions to prevent cascading inaccuracies under time pressure.

## Clock & Time-Trouble Review

Clock usage was generally adequate throughout the game, with heavy time spent on turn 7 (555 seconds) leading into the late middle phase. No moves were recorded directly in severe time trouble under 3 minutes, meaning inaccuracies stemmed from evaluation errors rather than time scrambles.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`NOOSTUU` — Optimal | Clock: 23:28):** Played `E8 (B)OUT` (12) vs. Optimal `E8 (B)OUT` (12). Played E8 (B)OUT for 12 points, keeping NOSU, which matched the optimal engine choice.
- **Turn 2 (`?HNNOSU` — Small (1.1%, -2.1 eq) | Clock: 21:10):** Played `H1 NOSH` (47) vs. Optimal `12B NONSUcH` (83). Played H1 NOSH for 47 points leaving ?NU, missing the optimal 12B NONSUcH for 83 points that would have cleared the rack.
- **Turn 3 (`?EFNQSU` — Medium (3.1%, -6.0 eq) | Clock: 20:41):** Played `2F QU(OD)` (34) vs. Optimal `J6 FE` (30). Played 2F QU(OD) for 34 points, a medium mistake that sacrificed board positioning compared to J6 FE.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>J6 FE</code> (30) | Rack: <code>?EFNQSU</code></summary>

  ![Turn 3 Board: J6 FE](../boards/turn-03-J6-FE.svg)

  </details>

- **Turn 4 (`?AEFNSS` — Optimal | Clock: 19:44):** Played `N1 SuNSAFE` (97) vs. Optimal `N1 SuNSAFE` (97). Executed the optimal N1 SuNSAFE bingo for 97 points, emptying the rack cleanly.
- **Turn 5 (`CEIILOS` — Medium (4.1%, -7.8 eq)):** Played `O7 LEI` (11) vs. Optimal `O7 LOCIE` (23). Played O7 LEI for 11 points, incurring a medium mistake by missing the stronger LOCIE play.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>O7 LOCIE</code> (23) | Rack: <code>CEIILOS</code></summary>

  ![Turn 5 Board: O7 LOCIE](../boards/turn-05-O7-LOCIE.svg)

  </details>

- **Turn 6 (`CDEIOOS` — Medium (3.7%, -7.7 eq)):** Played `H11 (D)IODE` (24) vs. Optimal `5I (TA)O` (12). Played H11 (D)IODE for 24 points, a medium mistake resulting in an equity loss during the middle phase.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>5I (TA)O</code> (12) | Rack: <code>CDEIOOS</code></summary>

  ![Turn 6 Board: 5I (TA)O](../boards/turn-06-5I-TAO.svg)

  </details>

- **Turn 7 (`CFORRST` — Small (0.6%, -4.1 eq) | Clock: 10:29):** Played `I13 F(I)R` (21) vs. Optimal `15A CROFTS` (47). Played I13 F(I)R for 21 points after heavy clock consumption, missing the higher-scoring 15A CROFTS.
- **Turn 8 (`CHJORST` — Small (1.7%, -4.3 eq) | Clock: 8:45):** Played `14B JOT` (27) vs. Optimal `K8 JOTS` (42). Played 14B JOT for 27 points, a small inaccuracy compared to K8 JOTS.
- **Turn 9 (`CHILRST` — Optimal | Clock: 8:11):** Played `K6 LICHTS` (48) vs. Optimal `K6 LICHTS` (48). Played K6 LICHTS for 48 points, matching the optimal move and retaining the R.
- **Turn 10 (`AEEELRY` — Optimal | Clock: 5:32):** Played `7E AYE` (22) vs. Optimal `7E AYE` (22). Played 7E AYE for 22 points, executing the optimal line to manage the EEEELRY rack.
- **Turn 11 (`BEEGLNR` — Medium (6.4%, +7.3 eq)):** Played `9D B(O)NG` (21) vs. Optimal `G10 R(U)B` (9). Played 9D B(O)NG for 21 points, committing a medium mistake in the pre-endgame phase.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>G10 R(U)B</code> (9) | Rack: <code>BEEGLNR</code></summary>

  ![Turn 11 Board: G10 R(U)B](../boards/turn-11-G10-RUB.svg)

  </details>

- **Turn 12 (`CEEEELR` — Optimal):** Played `M11 CREE(D)` (16) vs. Optimal `M11 CREE(D)` (16). Played M11 CREE(D) for 16 points as the forced optimal endgame response.
- **Turn 13 (`EEL` — Optimal):** Played `10A EEL` (7) vs. Optimal `10A EEL` (7). Played 10A EEL for 7 points to close out the game optimally.
