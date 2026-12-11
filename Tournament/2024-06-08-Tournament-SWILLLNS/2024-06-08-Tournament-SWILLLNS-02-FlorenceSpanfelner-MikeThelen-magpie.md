# Scrabble Game Analysis: Florence Spanfelner vs. Mike Thelen

- **Final Score:** Florence Spanfelner 394 – Mike Thelen 460
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 4 | 5.4% | 2/2/4 | 5.40 | - | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (82) | `EHLOSTV` | `J6 VO(E)` (14, lv `EHLST`) | `7F VOLE` (19, lv `HST`) | 3.2% | Medium | 23:28 |
| 2 | MikeThelen | Early (75) | `EHLOSTW` | `8A THOW*` (0) | `8A THEW` (56, lv `LOS`) | 23.3% | Large | 21:59 |
| 3 | MikeThelen | Early (64) | `ACEILSV` | `D1 CALVE(D)` (30) | `D4 VI(D)` (14, lv `ACELS`) | 2.0% | Small | 18:45 |
| 4 | MikeThelen | Early (56) | `DEEISXY` | `1B EX(C)ISED` (51, lv `Y`) | `1B EX(C)IDES` (51, lv `Y`) | 0.7% | Small | 17:50 |
| 5 | MikeThelen | Middle (47) | `ABEORSY` | `10G ROSEBAY` (69) | `10G ROSEBAY` (69) | 0.0% | - | - |
| 6 | MikeThelen | Middle (33) | `AAJORTU` | `B10 J(U)RAT` (56, lv `AOU`) | `B10 J(U)RAT` (56, lv `AOU`) | 0.0% | - | 13:44 |
| 7 | MikeThelen | Middle (26) | `AEFIMOU` | `4K MA(Z)E` (39) | `11J MIAOU` (33, lv `EF`) | 8.4% | Large | - |
| 8 | MikeThelen | Middle (16) | `FIILORU` | `5B LI(E)F` (24) | `11J FIL` (27, lv `IORU`) | 4.3% | Medium | 9:04 |
| 9 | MikeThelen | Middle (10) | `EGIORRU` | `11J ROGER` (30, lv `IU`) | `11J RIGOR` (30, lv `EU`) | 13.7% | Large | 7:38 |
| 10 | MikeThelen | EarlyPE (3) | `?AIIQUW` | `13A (KA)I(N)` (16) | `9M WI(N)` (23, lv `?AIQU`) | 9.1% | Large | - |
| 11 | MikeThelen | PEG (1) | `?AIPQUW` | `12H QUA(Y)s` (61, lv `IPW`) | `12H QUA(Y)s` (61, lv `IPW`) | 0.0% | - | ⏱️ 1:22 |
| 12 | MikeThelen | Endgame (0) | `IPRW` | `8L WIP(E)` (13, lv `R`) | `9M PW(N)` (22, lv `IR`) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Florence Spanfelner 460 to 394 in a game featuring multiple severe execution errors. Engine metrics indicate a mistake index of 5.4, driven by four large and two medium inaccuracies. Despite winning the match, the high frequency of sub-optimal tactical decisions highlights significant areas for technical cleanup.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal leave selection and board geometry on opening plays, as zero-scoring phoney attempts or passive positioning forfeit massive early equity.
2. Verify pre-endgame vowel-consonant tracking carefully when holding power tiles like the Q, ensuring correct placement choices that preserve win equity rather than dumping awkwardly.
3. Manage clock reserves more efficiently through the midgame to avoid severe time pressure in the pre-endgame transition.

## Clock & Time-Trouble Review

Clock management was uneven, with heavy time consumption midgame leading into acute time trouble by turn 11. The player spent 376 seconds on turn 11, dropping below the 3:00 threshold into time trouble (1:22 remaining).

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EHLOSTV` — Medium (3.2%, -7.3 eq) | Clock: 23:28):** Played `J6 VO(E)` (14) vs. Optimal `7F VOLE` (19). Played VO(E) for 14 points, missing the higher-scoring 7F VOLE which maintained a cleaner HST leave.
- **Turn 2 (`EHLOSTW` — Large (23.3%) | Clock: 21:59):** Played `8A THOW*` (0) vs. Optimal `8A THEW` (56). Attempted THOW for 0 points, committing a large tactical error when 8A THEW was available for 56 points and a superior LOS leave.
- **Turn 3 (`ACEILSV` — Small (2.0%) | Clock: 18:45):** Played `D1 CALVE(D)` (30) vs. Optimal `D4 VI(D)` (14). Played D1 CALVED for 30 points, a small inaccuracy compared to D4 VID that retained better defensive board posture.
- **Turn 4 (`DEEISXY` — Small (0.7%, -1.3 eq) | Clock: 17:50):** Played `1B EX(C)ISED` (51) vs. Optimal `1B EX(C)IDES` (51). Played 1B EXCISED for 51 points, closely matching the top candidate 1B EXCIDES which left the exact same Y tile.
- **Turn 5 (`ABEORSY` — Optimal):** Played `10G ROSEBAY` (69) vs. Optimal `10G ROSEBAY` (69). Played 10G ROSEBAY for 69 points, cleanly utilizing the rack for an optimal bingo and full board clearance.
- **Turn 6 (`AAJORTU` — Optimal | Clock: 13:44):** Played `B10 J(U)RAT` (56) vs. Optimal `B10 J(U)RAT` (56). Played B10 JURAT for 56 points, executing the optimal option to dump the awkward J while maintaining a workable AOU leave.
- **Turn 7 (`AEFIMOU` — Large (8.4%)):** Played `4K MA(Z)E` (39) vs. Optimal `11J MIAOU` (33). Played 4K MAZE for 39 points, incurring a large equity loss by missing 11J MIAOU which better preserved scoring potential.
- **Turn 8 (`FIILORU` — Medium (4.3%) | Clock: 9:04):** Played `5B LI(E)F` (24) vs. Optimal `11J FIL` (27). Played 5B LIEF for 24 points, a medium mistake that missed the more precise 11J FIL to retain better board connectivity.
- **Turn 9 (`EGIORRU` — Large (13.7%, -12.7 eq) | Clock: 7:38):** Played `11J ROGER` (30) vs. Optimal `11J RIGOR` (30). Played 11J ROGER for 30 points, failing to play the optimal RIGOR which maintained a superior EU leave over IU.
- **Turn 10 (`?AIIQUW` — Large (9.1%)):** Played `13A (KA)I(N)` (16) vs. Optimal `9M WI(N)` (23). Played 13A KAIN for 16 points with the Q still unplayed, heavily tanking win equity compared to 9M WIN.
- **Turn 11 (`?AIPQUW` — Optimal | Clock: 1:22 (Time Trouble)):** Played `12H QUA(Y)s` (61) vs. Optimal `12H QUA(Y)s` (61). Executed the optimal pre-endgame bingo 12H QUAYS for 61 points while operating in time trouble with 1:22 remaining.
- **Turn 12 (`IPRW` — Optimal):** Played `8L WIP(E)` (13) vs. Optimal `9M PW(N)` (22). Closed out the endgame with 8L WIPE for 13 points, securing the win despite missing the slightly more efficient 9M PWN.
