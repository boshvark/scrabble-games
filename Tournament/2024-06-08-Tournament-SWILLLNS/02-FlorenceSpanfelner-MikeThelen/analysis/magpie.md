# Scrabble Game Analysis: Florence Spanfelner vs. Mike Thelen

- **Final Score:** Florence Spanfelner 394 – Mike Thelen 460
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 4 | 6.7% | 1/1/5 | 5.70 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (82) | `EHLOSTV` | `J6 VO(E)` (14, lv `EHLST`) | `J6 VO(E)` (14, lv `EHLST`) | 0.0% | - | 23:28 |
| 2 | MikeThelen | Early (75) | `EHLOSTW` | `8A THOW*` (0) | `8A THEW` (56, lv `LOS`) | 23.3% | Large | 21:59 |
| 3 | MikeThelen | Early (64) | `ACEILSV` | `D1 CALVE(D)` (30) | `10G CLAVI` (25, lv `ES`) | 4.5% | Medium | 18:45 |
| 4 | MikeThelen | Early (56) | `DEEISXY` | `1B EX(C)ISED` (51, lv `Y`) | `1B EX(C)IDES` (51, lv `Y`) | 0.6% | Small | 17:50 |
| 5 | MikeThelen | Middle (47) | `ABEORSY` | `10G ROSEBAY` (69) | `10G ROSEBAY` (69) | 0.0% | - | - |
| 6 | MikeThelen | Middle (33) | `AAJORTU` | `B10 J(U)RAT` (56, lv `AOU`) | `B10 J(U)RAT` (56, lv `AOU`) | 0.0% | - | 13:44 |
| 7 | MikeThelen | Middle (26) | `AEFIMOU` | `4K MA(Z)E` (39) | `11J MIAOU` (33, lv `EF`) | 11.5% | Large | - |
| 8 | MikeThelen | Middle (16) | `FIILORU` | `5B LI(E)F` (24) | `11J FILO` (34, lv `IRU`) | 12.8% | Large | 9:04 |
| 9 | MikeThelen | Middle (10) | `EGIORRU` | `11J ROGER` (30, lv `IU`) | `11J RIGOR` (30, lv `EU`) | 18.7% | Large | 7:38 |
| 10 | MikeThelen | EarlyPE (3) | `?AIIQUW` | `13A (KA)I(N)` (16) | `9M WI(N)` (23, lv `?AIQU`) | 9.4% | Large | - |
| 11 | MikeThelen | PEG (1) | `?AIPQUW` | `12H QUA(Y)s` (61, lv `IPW`) | `12H QUA(Y)s` (61, lv `IPW`) | 0.0% | - | ⏱️ 1:22 |
| 12 | MikeThelen | Endgame (0) | `IPRW` | `8L WIP(E)` (13, lv `R`) | `9M PW(N)` (22, lv `IR`) | +7 pts | None | - |

---

## High-Level Summary

MikeThelen defeated Florence Spanfelner 460 to 394 in a game featuring a high mistake index of 5.7 and five large engine-flagged errors. Despite securing the win, the player accumulated significant equity losses through risky vocabulary choices and suboptimal tracking in the mid-to-late phases. Accurate closing execution in the pre-endgame and endgame ultimately preserved the winning margin.

## Key Mistake Patterns & Top Takeaways

1. Avoid playing unverified or risky phonies like THOW on turn 2, which resulted in a catastrophic zero-score loss when evaluated as an unchallenged play.
2. Prioritize cleaner vowel-consonant tracking and leave management in the midgame instead of dropping win equity with sub-optimal leaves like ROGER over RIGOR.
3. Manage clock reserves more efficiently to prevent severe time pressure, which forced a heavy time sink on turn 11 even though the optimal QUA(Y)S was found.

## Clock & Time-Trouble Review

Clock management deteriorated severely in the second half of the game, culminating in over six minutes spent on turn 11 and entering time trouble with 1:22 remaining. While the critical pre-endgame play was successfully calculated under pressure, earlier turns absorbed excessive clock time without yielding optimal equity.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EHLOSTV` — Optimal | Clock: 23:28):** Played `J6 VO(E)` (14) vs. Optimal `J6 VO(E)` (14). VO(E) was played correctly as an optimal opening move, maintaining a balanced leave of EHLST.
- **Turn 2 (`EHLOSTW` — Large (23.3%) | Clock: 21:59):** Played `8A THOW*` (0) vs. Optimal `8A THEW` (56). THOW* was played as a risky unchallenged phony, resulting in 0 points and a massive large mistake compared to THEW.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>8A THEW</code> (56) | Rack: <code>EHLOSTW</code></summary>

  ![Turn 2 Board: 8A THEW](../boards/turn-02-8A-THEW.svg)

  </details>

- **Turn 3 (`ACEILSV` — Medium (4.5%) | Clock: 18:45):** Played `D1 CALVE(D)` (30) vs. Optimal `10G CLAVI` (25). CALVE(D) secured 30 points, but 10G CLAVI was preferred by the engine for a better leave and equity.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>10G CLAVI</code> (25) | Rack: <code>ACEILSV</code></summary>

  ![Turn 3 Board: 10G CLAVI](../boards/turn-03-10G-CLAVI.svg)

  </details>

- **Turn 4 (`DEEISXY` — Small (0.6%, -1.2 eq) | Clock: 17:50):** Played `1B EX(C)ISED` (51) vs. Optimal `1B EX(C)IDES` (51). EX(C)ISED was a small inaccuracy compared to EX(C)IDES, yielding a slightly inferior leave with the Y.
- **Turn 5 (`ABEORSY` — Optimal):** Played `10G ROSEBAY` (69) vs. Optimal `10G ROSEBAY` (69). ROSEBAY was played as an optimal bingo, clearing the rack entirely and maximizing win probability.
- **Turn 6 (`AAJORTU` — Optimal | Clock: 13:44):** Played `B10 J(U)RAT` (56) vs. Optimal `B10 J(U)RAT` (56). J(U)RAT was played as the optimal high-scoring move to integrate the J while retaining a workable leave.
- **Turn 7 (`AEFIMOU` — Large (11.5%)):** Played `4K MA(Z)E` (39) vs. Optimal `11J MIAOU` (33). MA(Z)E was a large mistake, sacrificing win equity compared to 11J MIAOU.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>11J MIAOU</code> (33) | Rack: <code>AEFIMOU</code></summary>

  ![Turn 7 Board: 11J MIAOU](../boards/turn-07-11J-MIAOU.svg)

  </details>

- **Turn 8 (`FIILORU` — Large (12.8%) | Clock: 9:04):** Played `5B LI(E)F` (24) vs. Optimal `11J FILO` (34). LI(E)F was a large error that significantly dropped win probability compared to the superior 11J FILO.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>11J FILO</code> (34) | Rack: <code>FIILORU</code></summary>

  ![Turn 8 Board: 11J FILO](../boards/turn-08-11J-FILO.svg)

  </details>

- **Turn 9 (`EGIORRU` — Large (18.7%, -12.8 eq) | Clock: 7:38):** Played `11J ROGER` (30) vs. Optimal `11J RIGOR` (30). ROGER was a large mistake, missing the superior RIGOR leave which preserved better board equity.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>11J RIGOR</code> (30) | Rack: <code>EGIORRU</code></summary>

  ![Turn 9 Board: 11J RIGOR](../boards/turn-09-11J-RIGOR.svg)

  </details>

- **Turn 10 (`?AIIQUW` — Large (9.4%)):** Played `13A (KA)I(N)` (16) vs. Optimal `9M WI(N)` (23). (KA)I(N) was a large error in the pre-endgame phase, failing to maximize score and control via 9M WI(N).

  <details>
  <summary>Board on Turn 10 — Optimal: <code>9M WI(N)</code> (23) | Rack: <code>?AIIQUW</code></summary>

  ![Turn 10 Board: 9M WI(N)](../boards/turn-10-9M-WIN.svg)

  </details>

- **Turn 11 (`?AIPQUW` — Optimal | Clock: 1:22 (Time Trouble)):** Played `12H QUA(Y)s` (61) vs. Optimal `12H QUA(Y)s` (61). QUA(Y)S was played under time trouble as an optimal, game-securing use of the Q and blank.
- **Turn 12 (`IPRW` — Suboptimal (+7 pts, -7.0 eq)):** Played `8L WIP(E)` (13) vs. Optimal `9M PW(N)` (22). WIP(E) closed the game out cleanly in the endgame, though 9M PW(N) was marginally superior in raw equity.
