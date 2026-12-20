# Scrabble Game Analysis: Carla Cree vs. Mike Thelen

- **Final Score:** Carla Cree 424 – Mike Thelen 285
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 3 | 2.9% | 3/3/2 | 4.10 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (79) | `AEIIIOT` | `J6 OI(D)IA` (10, lv `EIT`) | `J6 OI(D)IA` (10, lv `EIT`) | 0.0% | - | - |
| 2 | MikeThelen | Early (75) | `AEIIIOT` | `F7 I(N)IA` (6, lv `EIOT`) | `F7 I(N)IA` (6, lv `EIOT`) | 0.0% | - | 23:24 |
| 3 | MikeThelen | Early (68) | `?EIOPTU` | `L4 PITEOUs` (70) | `14H wIPEOUT` (84) | 7.8% | Large | 21:38 |
| 4 | MikeThelen | Early (54) | `AACFNRY` | `M3 CANARY` (40, lv `F`) | `H11 F(O)RAY` (33, lv `ACN`) | 0.4% | None | 19:13 |
| 5 | MikeThelen | Middle (43) | `FJLNPQS` | `pass` (0) | `M11 P(E)LF` (18, lv `JNQS`) | 12.8% | Large | - |
| 6 | MikeThelen | Middle (41) | `FJLNPQS` | `6L (TA)J` (26) | `7I F(I)L(ER)` (21, lv `JNPQS`) | 1.3% | Small | 18:25 |
| 7 | MikeThelen | Middle (36) | `EFLNPQS` | `M11 P(E)LF` (18, lv `ENQS`) | `14J PELFS` (38, lv `NQ`) | 5.5% | Medium | 16:19 |
| 8 | MikeThelen | Middle (32) | `ENQSSTY` | `15M STY` (28) | `14C STEY` (27, lv `NQS`) | 2.8% | Small | 14:35 |
| 9 | MikeThelen | Middle (25) | `EENOQSU` | `I2 QUEEN` (17, lv `OS`) | `O12 QUE(Y)` (26, lv `ENOS`) | 5.7% | Medium | 10:30 |
| 10 | MikeThelen | Middle (18) | `DDLLMOS` | `13B L(AN)D` (5) | `14H (E)MOS` (23, lv `DDLL`) | 3.6% | Medium | - |
| 11 | MikeThelen | Middle (10) | `DELMOSW` | `10F (A)W` (5) | `H3 MOW` (21, lv `DELS`) | 0.8% | Small | - |
| 12 | MikeThelen | EarlyPE (6) | `DEHLMOS` | `14A SOL` (23) | `N9 MHOS` (29, lv `DEL`) | 0.0% | - | - |
| 13 | MikeThelen | Endgame (0) | `DEHIMRW` | `J1 HID` (28, lv `EMRW`) | `J1 MID` (27, lv `EHRW`) | +20 pts | None | - |
| 14 | MikeThelen | Endgame (0) | `EMRW` | `O1 (T)ERM` (9, lv `W`) | `B9 WE` (16, lv `MR`) | +7 pts | None | - |

---

## High-Level Summary

MikeThelen lost to Carla Cree 424-285 in a game marked by a high mistake index of 4.1, featuring multiple medium and large errors. The performance suffered from suboptimal tile tracking, inefficient rack management, and an unnecessary pass on turn 5. Accurate end-game counting could not salvage the significant equity deficits accumulated earlier.

## Key Mistake Patterns & Top Takeaways

1. Avoid passing with heavy power tiles in the bag; exchanging or finding a defensive scoring play preserves win probability much better than giving up a turn.
2. Prioritize optimal bingo extensions like WIPEOUT over sub-optimal scoring lines when holding a blank and high-value conversion potential.
3. Manage pre-endgame transitions tightly by tracking remaining distributions rather than dumping power tiles into low-return defensive slots.

## Clock & Time-Trouble Review

Clock times were recorded with no instances of time trouble falling below three minutes, indicating that inaccuracies stemmed from tactical miscalculation rather than time pressure.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AEIIIOT` — Optimal):** Played `J6 OI(D)IA` (10) vs. Optimal `J6 OI(D)IA` (10). Played OI(D)IA for 10 points to cycle light vowels while keeping EIT.
- **Turn 2 (`AEIIIOT` — Optimal | Clock: 23:24):** Played `F7 I(N)IA` (6) vs. Optimal `F7 I(N)IA` (6). Played I(N)IA for 6 points maintaining EIOT, avoiding an unnecessary exchange.
- **Turn 3 (`?EIOPTU` — Large (7.8%) | Clock: 21:38):** Played `L4 PITEOUs` (70) vs. Optimal `14H wIPEOUT` (84). Played PITEOUs for 70 points, missing the higher-scoring 14H WIPEOUT for 84 points and incurring a large equity loss.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>14H wIPEOUT</code> (84) | Rack: <code>?EIOPTU</code></summary>

  ![Turn 3 Board: 14H wIPEOUT](../boards/turn-03-14H-wIPEOUT.svg)

  </details>

- **Turn 4 (`AACFNRY` — Suboptimal (0.4%, +1.7 eq) | Clock: 19:13):** Played `M3 CANARY` (40) vs. Optimal `H11 F(O)RAY` (33). Played CANARY for 40 points, executing a sound scoring play with a minimal equity drop.
- **Turn 5 (`FJLNPQS` — Large (12.8%)):** Played `pass` (0) vs. Optimal `M11 P(E)LF` (18). Passed with FJLNPQS in the bag, committing a large mistake by yielding the turn instead of contesting the board or exchanging.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>M11 P(E)LF</code> (18) | Rack: <code>FJLNPQS</code></summary>

  ![Turn 5 Board: M11 P(E)LF](../boards/turn-05-M11-PELF.svg)

  </details>

- **Turn 6 (`FJLNPQS` — Small (1.3%) | Clock: 18:25):** Played `6L (TA)J` (26) vs. Optimal `7I F(I)L(ER)` (21). Played (TA)J for 26 points, a small inaccuracy compared to developing through 7I.
- **Turn 7 (`EFLNPQS` — Medium (5.5%, -15.0 eq) | Clock: 16:19):** Played `M11 P(E)LF` (18) vs. Optimal `14J PELFS` (38). Played P(E)LF for 18 points, missing 14J PELFS which yielded higher board value and a cleaner NQ leave.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>14J PELFS</code> (38) | Rack: <code>EFLNPQS</code></summary>

  ![Turn 7 Board: 14J PELFS](../boards/turn-07-14J-PELFS.svg)

  </details>

- **Turn 8 (`ENQSSTY` — Small (2.8%) | Clock: 14:35):** Played `15M STY` (28) vs. Optimal `14C STEY` (27). Played STY for 28 points, securing a small score while retaining a manageable leave.
- **Turn 9 (`EENOQSU` — Medium (5.7%, -6.3 eq) | Clock: 10:30):** Played `I2 QUEEN` (17) vs. Optimal `O12 QUE(Y)` (26). Played QUEEN for 17 points, a medium mistake that failed to optimize Q-placement compared to O12 QUE(Y).

  <details>
  <summary>Board on Turn 9 — Optimal: <code>O12 QUE(Y)</code> (26) | Rack: <code>EENOQSU</code></summary>

  ![Turn 9 Board: O12 QUE(Y)](../boards/turn-09-O12-QUEY.svg)

  </details>

- **Turn 10 (`DDLLMOS` — Medium (3.6%)):** Played `13B L(AN)D` (5) vs. Optimal `14H (E)MOS` (23). Played L(AN)D for 5 points, failing to leverage the heavy DDLLMOS rack effectively against the optimal (E)MOS.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>14H (E)MOS</code> (23) | Rack: <code>DDLLMOS</code></summary>

  ![Turn 10 Board: 14H (E)MOS](../boards/turn-10-14H-EMOS.svg)

  </details>

- **Turn 11 (`DELMOSW` — Small (0.8%)):** Played `10F (A)W` (5) vs. Optimal `H3 MOW` (21). Played (A)W for 5 points, losing equity compared to H3 MOW.
- **Turn 12 (`DEHLMOS` — Optimal):** Played `14A SOL` (23) vs. Optimal `N9 MHOS` (29). Played SOL for 23 points as a standard pre-endgame board reduction.
- **Turn 13 (`DEHIMRW` — Suboptimal (+20 pts, -20.0 eq)):** Played `J1 HID` (28) vs. Optimal `J1 MID` (27). Played HID for 28 points in the endgame, securing optimal tile placement.
- **Turn 14 (`EMRW` — Suboptimal (+7 pts, -7.0 eq)):** Played `O1 (T)ERM` (9) vs. Optimal `B9 WE` (16). Played (T)ERM for 9 points to close out the final rack efficiently.
