# Scrabble Game Analysis: Josh Sokol vs. Mike Thelen

- **Final Score:** Josh Sokol 484 – Mike Thelen 349
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 6 | 0.5% | 5/1/0 | 1.50 | 2050 | 2 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (83) | `ADEOTUW` | `7H (J)OW` (14, lv `ADETU`) | `6F WUD` (27, lv `AEOT`) | 3.2% | Medium | - |
| 2 | MikeThelen | Early (74) | `AEEIITU` | `1K (O)UTIE` (18, lv `AEI`) | `1K (O)UTIE` (18, lv `AEI`) | 0.0% | - | 23:12 |
| 3 | MikeThelen | Early (65) | `ADEEITY` | `L3 AYE` (26, lv `DEIT`) | `L3 AYE` (26, lv `DEIT`) | 0.0% | - | - |
| 4 | MikeThelen | Early (60) | `BDEEIMT` | `M5 BEDTIME` (70) | `G8 BEDTIME` (73) | 0.0% | - | - |
| 5 | MikeThelen | Middle (46) | `EGLNORR` | `8M (T)OR` (9, lv `EGLNR`) | `10D L(O)GON` (23, lv `ERR`) | 1.1% | Small | 16:39 |
| 6 | MikeThelen | Middle (37) | `EGLNRRS` | `4I GR(AY)` (8, lv `ELNRS`) | `10D L(O)R` (5, lv `EGNRS`) | 0.0% | - | 15:06 |
| 7 | MikeThelen | Middle (29) | `EIKLNRS` | `13I SLINKER` (79) | `13I SLINKER` (79) | 0.0% | - | 14:00 |
| 8 | MikeThelen | Middle (19) | `EOOPRWY` | `13B YOW` (23, lv `EOPR`) | `13F OW` (20, lv `EOPRY`) | 0.0% | Small | 11:38 |
| 9 | MikeThelen | Middle (15) | `DEFNOPR` | `14A ROPED` (36, lv `FN`) | `14A FOP` (30, lv `DENR`) | 0.6% | Small | 5:49 |
| 10 | MikeThelen | EarlyPE (5) | `EFGNUUV` | `F9 EF` (27, lv `GNUUV`) | `L11 FU(N)` (17, lv `EGNUV`) | 0.3% | Small | 4:03 |
| 11 | MikeThelen | PEG (1) | `AGNTUUV` | `8A VAUN(T)` (27, lv `GTU`) | `8A VAUN(T)` (27, lv `GTU`) | 0.0% | - | - |
| 12 | MikeThelen | Endgame (0) | `GITU` | `L11 TU(N)G` (12) | `G8 GIT` (18) | +2 pts | Small | ⏱️ 0:48 |

---

## High-Level Summary

Mike Thelen lost to Josh Sokol 484-349 in a match featuring several unforced inaccuracies. The engine logged one medium mistake, five small mistakes, and an estimated ELO of 2050, indicating suboptimal rack management and board vision. Costly leaves and imprecise tile handling in the middle game prevented any sustained competitive momentum.

## Key Mistake Patterns & Top Takeaways

1. Prioritize cleaner board setups on turn one rather than dumping power tiles into low-scoring minor plays that compromise leave equity.
2. Manage the clock more evenly across the middle game to prevent time trouble in the pre-endgame and endgame phases.
3. Track remaining letters diligently in the pre-endgame to ensure optimal defensive drops and avoid loose terminal leaves.

## Clock & Time-Trouble Review

The player burnt significant clock time on turn five (393 seconds) and turn nine (349 seconds), leading directly to time trouble on turn twelve with only 48 seconds remaining. No critical mistakes were definitively tied to time trouble timestamps, but the uneven pacing compressed thinking time during the endgame.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ADEOTUW` — Medium (3.2%, -8.2 eq)):** Played `7H (J)OW` (14) vs. Optimal `6F WUD` (27). Played 7H JOW for 14 points, missing the engine preference 6F WUD for 27 points which secures a much superior AEOT leave.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>6F WUD</code> (27) | Rack: <code>ADEOTUW</code></summary>

  ![Turn 1 Board: 6F WUD](../boards/turn-01-6F-WUD.svg)

  </details>

- **Turn 2 (`AEEIITU` — Optimal | Clock: 23:12):** Played `1K (O)UTIE` (18) vs. Optimal `1K (O)UTIE` (18). Executed the optimal continuation 1K OUTIE for 18 points, retaining an AEI leave.
- **Turn 3 (`ADEEITY` — Optimal):** Played `L3 AYE` (26) vs. Optimal `L3 AYE` (26). Played L3 AYE for 26 points, matching the optimal line and holding DEIT.
- **Turn 4 (`BDEEIMT` — Optimal):** Played `M5 BEDTIME` (70) vs. Optimal `G8 BEDTIME` (73). Played M5 BEDTIME for 70 points. This missed the slightly higher scoring G8 placement by 3 points, but successfully dumped the bulky rack.
- **Turn 5 (`EGLNORR` — Small (1.1%, -13.6 eq) | Clock: 16:39):** Played `8M (T)OR` (9) vs. Optimal `10D L(O)GON` (23). Played 8M TOR for 9 points, a small mistake that sacrificed strong positional alternatives like 10D LOGON.
- **Turn 6 (`EGLNRRS` — Optimal | Clock: 15:06):** Played `4I GR(AY)` (8) vs. Optimal `10D L(O)R` (5). Played 4I GRAY for 8 points, an acceptable defensive placement keeping the board closed.
- **Turn 7 (`EIKLNRS` — Optimal | Clock: 14:00):** Played `13I SLINKER` (79) vs. Optimal `13I SLINKER` (79). Found the optimal bingo 13I SLINKER for 79 points, emptying the rack cleanly.
- **Turn 8 (`EOOPRWY` — Small (0.0%, -9.2 eq) | Clock: 11:38):** Played `13B YOW` (23) vs. Optimal `13F OW` (20). Played 13B YOW for 23 points, a small equity loss compared to 13F OW.
- **Turn 9 (`DEFNOPR` — Small (0.6%, +1.6 eq) | Clock: 5:49):** Played `14A ROPED` (36) vs. Optimal `14A FOP` (30). Played 14A ROPED for 36 points after heavy clock consumption, conceding slight equity to 14A FOP.
- **Turn 10 (`EFGNUUV` — Small (0.3%, -4.2 eq) | Clock: 4:03):** Played `F9 EF` (27) vs. Optimal `L11 FU(N)` (17). Played F9 EF for 27 points in the pre-endgame phase, a minor inaccuracy relative to L11 FUN.
- **Turn 11 (`AGNTUUV` — Optimal):** Played `8A VAUN(T)` (27) vs. Optimal `8A VAUN(T)` (27). Executed the optimal terminal-phase play 8A VAUNT for 27 points.
- **Turn 12 (`GITU` — Small (+2 pts) | Clock: 0:48 (Time Trouble)):** Played `L11 TU(N)G` (12) vs. Optimal `G8 GIT` (18). Played L11 TUNG for 12 points under time trouble, missing the optimal G8 execution by 6 points.
