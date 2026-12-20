# Scrabble Game Analysis: Florence Spanfelner vs. Mike Thelen

- **Final Score:** Florence Spanfelner 394 – Mike Thelen 460
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 5 | 3.8% | 3/0/4 | 4.60 | 1600 | 1 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (82) | `EHLOSTV` | `J6 VO(E)` (14, lv `EHLST`) | `7F VOLE` (19, lv `HST`) | 1.7% | Small | 23:28 |
| 2 | MikeThelen | Early (75) | `EHLOSTW` | `8A THOW` (56, lv `ELS`) | `8A THOW` (56, lv `ELS`) | 0.0% | - | 21:59 |
| 3 | MikeThelen | Early (64) | `ACEILSV` | `D1 CALVE(D)` (30, lv `IS`) | `D4 VI(D)` (14, lv `ACELS`) | 2.7% | Small | 18:45 |
| 4 | MikeThelen | Early (56) | `DEEISXY` | `1B EX(C)ISED` (51, lv `Y`) | `1B EX(C)IDES` (51, lv `Y`) | 0.0% | - | 17:50 |
| 5 | MikeThelen | Middle (47) | `ABEORSY` | `10G ROSEBAY` (69) | `10G ROSEBAY` (69) | 0.0% | - | - |
| 6 | MikeThelen | Middle (33) | `AAJORTU` | `B10 J(U)RAT` (56, lv `AOU`) | `B10 J(U)RAT` (56, lv `AOU`) | 0.0% | - | 13:44 |
| 7 | MikeThelen | Middle (26) | `AEFIMOU` | `4K MA(Z)E` (39, lv `FIOU`) | `11J MIAOU` (33, lv `EF`) | 7.8% | Large | - |
| 8 | MikeThelen | Middle (16) | `FIILORU` | `5B LI(E)F` (24, lv `IORU`) | `11J FILO` (34, lv `IRU`) | 9.8% | Large | 9:04 |
| 9 | MikeThelen | Middle (10) | `EGIORRU` | `11J ROGER` (30, lv `IU`) | `11J RIGOR` (30, lv `EU`) | 12.3% | Large | 7:38 |
| 10 | MikeThelen | EarlyPE (3) | `?AIIQUW` | `13A (KA)I(N)` (16, lv `?AIQUW`) | `9M WI(N)` (23, lv `?AIQU`) | 7.0% | Large | - |
| 11 | MikeThelen | PEG (1) | `?AIPQUW` | `12H QUA(Y)s` (61, lv `IPW`) | `12H QUA(Y)s` (61, lv `IPW`) | 0.0% | - | ⏱️ 1:22 |
| 12 | MikeThelen | Endgame (0) | `IPRW` | `8L WIP(E)` (13) | `9M PW(N)` (22) | +7 pts | Small | - |

---

## High-Level Summary

MikeThelen defeated FlorenceSpanfelner 460 to 394 in a 12-turn game, though engine metrics indicate substandard accuracy with a mistake index of 4.60 and four large mistakes. Despite finding a clean bingo with ROSEBAY and capitalizing on late opportunities, multiple sub-optimal tile evaluations eroded win equity throughout the middle game and pre-endgame. Time trouble on turn 11 also contributed to severe clock depletion before navigating the final endgame phase.

## Key Mistake Patterns & Top Takeaways

1. Prioritize cleaner vowel-consonant tracking and tile distribution when choosing leaves, as seen in Turn 7 where playing MAZE instead of MIAOU discarded critical endgame flexibility.
2. Maintain strict equity awareness regarding power tiles; playing ROGER instead of RIGOR on Turn 9 worsened the leave from EU to IU and squandered win probability.
3. Manage clock allocations more evenly across the middle game to avoid entering severe time trouble, which directly preceded structural inaccuracies in the pre-endgame.

## Clock & Time-Trouble Review

Clock usage was erratic, featuring heavy time investments on turns 6, 8, and 11, culminating in time trouble with only 1:22 remaining on turn 11. The 376 seconds spent on turn 11 reflect a major time-management bottleneck before executing the QUA(Y)S play.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EHLOSTV` — Small (1.7%, -3.9 eq) | Clock: 23:28):** Played `J6 VO(E)` (14) vs. Optimal `7F VOLE` (19). Played VO(E) for 14 points, yielding a small mistake compared to the optimal 7F VOLE which leaves a stronger HST structure.
- **Turn 2 (`EHLOSTW` — Optimal | Clock: 21:59):** Played `8A THOW` (56) vs. Optimal `8A THOW` (56). Executed the optimal 8A THOW for 56 points, retaining an efficient ELS leave with zero equity loss.
- **Turn 3 (`ACEILSV` — Small (2.7%, -5.7 eq) | Clock: 18:45):** Played `D1 CALVE(D)` (30) vs. Optimal `D4 VI(D)` (14). Played D1 CALVED for 30 points, accepting a small mistake by deviating from defensive lines like D4 VI(D).
- **Turn 4 (`DEEISXY` — Optimal | Clock: 17:50):** Played `1B EX(C)ISED` (51) vs. Optimal `1B EX(C)IDES` (51). Played 1B EXCISED for 51 points, matching near-optimal equity while shedding the awkward DEEISXY rack down to a singleton Y.
- **Turn 5 (`ABEORSY` — Optimal):** Played `10G ROSEBAY` (69) vs. Optimal `10G ROSEBAY` (69). Fired the sole bingo of the game with 10G ROSEBAY for 69 points, emptying the rack cleanly and maximizing win probability.
- **Turn 6 (`AAJORTU` — Optimal | Clock: 13:44):** Played `B10 J(U)RAT` (56) vs. Optimal `B10 J(U)RAT` (56). Played B10 JURAT for 56 points, correctly executing the top candidate to dump the awkward J tile while keeping AOU.
- **Turn 7 (`AEFIMOU` — Large (7.8%, -15.8 eq)):** Played `4K MA(Z)E` (39) vs. Optimal `11J MIAOU` (33). Committed a large mistake by playing 4K MAZE instead of 11J MIAOU, losing significant equity and failing to protect the EF leave.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>11J MIAOU</code> (33) | Rack: <code>AEFIMOU</code></summary>

  ![Turn 7 Board: 11J MIAOU](../boards/turn-07-11J-MIAOU.svg)

  </details>

- **Turn 8 (`FIILORU` — Large (9.8%, -14.7 eq) | Clock: 9:04):** Played `5B LI(E)F` (24) vs. Optimal `11J FILO` (34). Played 5B LIEF for 24 points, registering a large mistake by ignoring 11J FILO which offered superior scoring and a better IRU leave.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>11J FILO</code> (34) | Rack: <code>FIILORU</code></summary>

  ![Turn 8 Board: 11J FILO](../boards/turn-08-11J-FILO.svg)

  </details>

- **Turn 9 (`EGIORRU` — Large (12.3%, -14.0 eq) | Clock: 7:38):** Played `11J ROGER` (30) vs. Optimal `11J RIGOR` (30). Played 11J ROGER for 30 points, missing the optimal RIGOR which would have retained the superior EU leave instead of IU.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>11J RIGOR</code> (30) | Rack: <code>EGIORRU</code></summary>

  ![Turn 9 Board: 11J RIGOR](../boards/turn-09-11J-RIGOR.svg)

  </details>

- **Turn 10 (`?AIIQUW` — Large (7.0%, -29.2 eq)):** Played `13A (KA)I(N)` (16) vs. Optimal `9M WI(N)` (23). Committed a large mistake during the early pre-endgame by playing 13A KAIN for 16 points instead of 9M WIN for 23 points.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>9M WI(N)</code> (23) | Rack: <code>?AIIQUW</code></summary>

  ![Turn 10 Board: 9M WI(N)](../boards/turn-10-9M-WIN.svg)

  </details>

- **Turn 11 (`?AIPQUW` — Optimal | Clock: 1:22 (Time Trouble)):** Played `12H QUA(Y)s` (61) vs. Optimal `12H QUA(Y)s` (61). Executed the optimal 12H QUAYS under time trouble with 1:22 remaining, netting 61 points and maximizing spread in the late pre-endgame.
- **Turn 12 (`IPRW` — Small (+7 pts)):** Played `8L WIP(E)` (13) vs. Optimal `9M PW(N)` (22). Played 8L WIPED for 13 points in the endgame, yielding a small loss compared to the optimal 9M PW(N) line.
