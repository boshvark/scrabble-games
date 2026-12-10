# Scrabble Game Analysis: Florence Spanfelner vs. Mike Thelen

- **Final Score:** Florence Spanfelner 394 – Mike Thelen 460
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 5 | 3.8% | 3/0/4 | 4.60 | 1600 | 1 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (82) | `EHLOSTV` | `J6 VO(E)` (14, lv `EHLST`) | `7F VOLE` (19, lv `HST`) | 1.7% | Small | 23:28 |
| 4 | MikeThelen | Early (75) | `EHLOSTW` | `8A THOW` (56, lv `ELS`) | `8A THOW` (56, lv `ELS`) | 0.0% | - | 21:59 |
| 6 | MikeThelen | Early (64) | `ACEILSV` | `D1 CALVE(D)` (30, lv `IS`) | `D4 VI(D)` (14, lv `ACELS`) | 2.7% | Small | 18:45 |
| 8 | MikeThelen | Early (56) | `DEEISXY` | `1B EX(C)ISED` (51, lv `Y`) | `1B EX(C)IDES` (51, lv `Y`) | 0.0% | - | 17:50 |
| 10 | MikeThelen | Middle (47) | `ABEORSY` | `10G ROSEBAY` (69) | `10G ROSEBAY` (69) | 0.0% | - | - |
| 12 | MikeThelen | Middle (33) | `AAJORTU` | `B10 J(U)RAT` (56, lv `AOU`) | `B10 J(U)RAT` (56, lv `AOU`) | 0.0% | - | 13:44 |
| 14 | MikeThelen | Middle (26) | `AEFIMOU` | `4K MA(Z)E` (39, lv `FIOU`) | `11J MIAOU` (33, lv `EF`) | 7.8% | Large | - |
| 16 | MikeThelen | Middle (16) | `FIILORU` | `5B LI(E)F` (24, lv `IORU`) | `11J FILO` (34, lv `IRU`) | 9.8% | Large | 9:04 |
| 18 | MikeThelen | Middle (10) | `EGIORRU` | `11J ROGER` (30, lv `IU`) | `11J RIGOR` (30, lv `EU`) | 12.3% | Large | 7:38 |
| 20 | MikeThelen | EarlyPE (3) | `?AIIQUW` | `13A (KA)I(N)` (16, lv `?AIQUW`) | `9M WI(N)` (23, lv `?AIQU`) | 7.0% | Large | - |
| 22 | MikeThelen | PEG (1) | `?AIPQUW` | `12H QUA(Y)s` (61, lv `IPW`) | `12H QUA(Y)s` (61, lv `IPW`) | 0.0% | - | ⏱️ 1:22 |
| 24 | MikeThelen | Endgame (0) | `IPRW` | `8L WIP(E)` (13) | `9M PW(N)` (22) | +7 pts | Small | - |

---

## High-Level Summary

MikeThelen defeated Florence Spanfelner 460-394 in 12 turns, registering an estimated 1600 ELO with a mistake index of 4.60. The gameplay featured four large errors and three small mistakes, reflecting significant conversion friction despite the victory. Key inaccuracies included sub-optimal leave handling in the middle game and defensive oversights near the pre-endgame transition.

## Key Mistake Patterns & Top Takeaways

1. Prioritize leave balance over immediate scoring when drawing power tiles like the Q, ensuring proper tracking of building letters like U and W to avoid awkward endgames.
2. Monitor rack compositions tightly in the late-middle game to avoid sacrificing equity through weak leaves like IU instead of EU.
3. Manage clock allocation effectively to avoid entering the pre-endgame phase under severe time pressure, which directly contributes to costly execution errors.

## Clock & Time-Trouble Review

Clock management deteriorated severely into the later turns, culminating in true time trouble with only 1:22 remaining on turn 22 after heavy time expenditure earlier. While turn 22 was played correctly under pressure, earlier errors stemmed from heavy clock burn.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`EHLOSTV` — Small (1.7%, -3.9 eq) | Clock: 23:28):** Played `J6 VO(E)` (14) vs. Optimal `7F VOLE` (19). Played J6 VO(E) for 14 points, yielding a small mistake. The engine preferred 7F VOLE for 19 points, preserving a stronger HST leave.
- **Turn 4 (`EHLOSTW` — Optimal | Clock: 21:59):** Played `8A THOW` (56) vs. Optimal `8A THOW` (56). Played 8A THOW for 56 points, matching the optimal move and retaining a clean ELS leave.
- **Turn 6 (`ACEILSV` — Small (2.7%, -5.7 eq) | Clock: 18:45):** Played `D1 CALVE(D)` (30) vs. Optimal `D4 VI(D)` (14). Played D1 CALVE(D) for 30 points, incurring a small mistake. D4 VI(D) was preferred to maintain better board control and leave flexibility.
- **Turn 8 (`DEEISXY` — Optimal | Clock: 17:50):** Played `1B EX(C)ISED` (51) vs. Optimal `1B EX(C)IDES` (51). Played 1B EX(C)ISED for 51 points, tying the optimal equity with a correct alternate spelling option and leaving a single Y.
- **Turn 10 (`ABEORSY` — Optimal):** Played `10G ROSEBAY` (69) vs. Optimal `10G ROSEBAY` (69). Played 10G ROSEBAY for 69 points, matching the optimal bingo and clearing the rack entirely.
- **Turn 12 (`AAJORTU` — Optimal | Clock: 13:44):** Played `B10 J(U)RAT` (56) vs. Optimal `B10 J(U)RAT` (56). Played B10 J(U)RAT for 56 points, successfully securing the top candidate and retaining an AOU leave.
- **Turn 14 (`AEFIMOU` — Large (7.8%, -15.8 eq)):** Played `4K MA(Z)E` (39) vs. Optimal `11J MIAOU` (33). Played 4K MA(Z)E for 39 points, registering a large mistake. 11J MIAOU was optimal to capitalize on board scoring while holding a tight EF leave.
- **Turn 16 (`FIILORU` — Large (9.8%, -14.7 eq) | Clock: 9:04):** Played `5B LI(E)F` (24) vs. Optimal `11J FILO` (34). Played 5B LI(E)F for 24 points, representing a large mistake. 11J FILO scored higher at 34 points and kept a superior IRU leave.
- **Turn 18 (`EGIORRU` — Large (12.3%, -14.0 eq) | Clock: 7:38):** Played `11J ROGER` (30) vs. Optimal `11J RIGOR` (30). Played 11J ROGER for 30 points, committing a large mistake by keeping the IU leave instead of playing 11J RIGOR to retain EU.
- **Turn 20 (`?AIIQUW` — Large (7.0%, -29.2 eq)):** Played `13A (KA)I(N)` (16) vs. Optimal `9M WI(N)` (23). Played 13A (KA)I(N) for 16 points, resulting in a large mistake. 9M WI(N) was required to properly leverage the question mark and power tiles.
- **Turn 22 (`?AIPQUW` — Optimal | Clock: 1:22 (Time Trouble)):** Played `12H QUA(Y)s` (61) vs. Optimal `12H QUA(Y)s` (61). Played 12H QUA(Y)S for 61 points under time trouble, executing the optimal pre-endgame move to secure maximum spread.
- **Turn 24 (`IPRW` — Small (+7 pts)):** Played `8L WIP(E)` (13) vs. Optimal `9M PW(N)` (22). Played 8L WIP(E) for 13 points, constituting a small endgame mistake. 9M PW(N) was superior to maximize scoring efficiency.
