# Scrabble Game Analysis: Carla Cree vs. Mike Thelen

- **Final Score:** Carla Cree 424 – Mike Thelen 285
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 2 | 3.2% | 5/5/2 | 5.50 | 1487 | 1 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (79) | `AEIIIOT` | `J6 OI(D)IA` (10, lv `EIT`) | `J6 OI(D)IA` (10, lv `EIT`) | 0.0% | - | - |
| 2 | MikeThelen | Early (75) | `AEIIIOT` | `F7 I(N)IA` (6, lv `EIOT`) | `(exch IIIO)` (0, lv `AET`) | 0.5% | Small | 23:24 |
| 3 | MikeThelen | Early (68) | `?EIOPTU` | `L4 PITEOUs` (70) | `14H wIPEOUT` (84) | 6.3% | Medium | 21:38 |
| 4 | MikeThelen | Early (54) | `AACFNRY` | `M3 CANARY` (40, lv `F`) | `M3 CANARY` (40, lv `F`) | 0.0% | - | 19:13 |
| 5 | MikeThelen | Middle (43) | `FJLNPQS` | `(Pass)` (0, lv `FJLNPQS`) | `(exch FLNPQ)` (0, lv `JS`) | 12.8% | Large | - |
| 6 | MikeThelen | Middle (41) | `FJLNPQS` | `6L (TA)J` (26, lv `FLNPQS`) | `(exch FLNPQ)` (0, lv `JS`) | 2.8% | Small | 18:25 |
| 7 | MikeThelen | Middle (36) | `EFLNPQS` | `M11 P(E)LF` (18, lv `ENQS`) | `14J PELFS` (38, lv `NQ`) | 3.5% | Medium | 16:19 |
| 8 | MikeThelen | Middle (32) | `ENQSSTY` | `15M STY` (28, lv `ENQS`) | `14C STEY` (27, lv `NQS`) | 1.4% | Small | 14:35 |
| 9 | MikeThelen | Middle (25) | `EENOQSU` | `I2 QUEEN` (17, lv `OS`) | `O12 QUE(Y)` (26, lv `ENOS`) | 5.5% | Medium | 10:30 |
| 10 | MikeThelen | Middle (18) | `DDLLMOS` | `13B L(AN)D` (5, lv `DLMOS`) | `4H D(E)` (5, lv `DLLMOS`) | 4.8% | Medium | - |
| 11 | MikeThelen | Middle (10) | `DELMOSW` | `10F (A)W` (5, lv `DELMOS`) | `H3 MOW` (21, lv `DELS`) | 0.6% | Small | - |
| 12 | MikeThelen | EarlyPE (6) | `DEHLMOS` | `14A SOL` (23, lv `DEHM`) | `14A SOH` (32, lv `DELM`) | 0.4% | Medium | - |
| 13 | MikeThelen | Endgame (0) | `DEHIMRW` | `J1 HID` (28) | `J1 MID` (27) | +20 pts | Large | - |
| 14 | MikeThelen | Endgame (0) | `EMRW` | `O1 (T)ERM` (9) | `B9 WE` (16) | +7 pts | Small | - |

---

## High-Level Summary

MikeThelen lost decisively to Carla Cree 424-285 with an estimated Elo of 1487 and a high mistake index of 5.5. The session featured five medium mistakes and two large errors, highlighted by a disastrous missed bingo opportunity and an unforced pass on a clumsy power-tile rack. Overall accuracy suffered from recurring sub-optimal leaves and structural positional oversights.

## Key Mistake Patterns & Top Takeaways

1. Prioritize capitalizing on blank-holding bingo opportunities immediately rather than settling for inferior partial scores, as seen on turn 3.
2. Avoid dead-passing or holding unplayable heavy power-tile combinations when efficient exchanges are readily available.
3. Maintain rigorous tracking during pre-endgame and endgame transitions to optimize scoring exits and preserve final spread.

## Clock & Time-Trouble Review

Clock management was generally steady through the middle game, with no clock times recorded for the final turns. Time usage remained well above danger thresholds, indicating that errors stemmed from tactical calculation rather than acute time trouble.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AEIIIOT` — Optimal):** Played `J6 OI(D)IA` (10) vs. Optimal `J6 OI(D)IA` (10). Opening with J6 OI(D)IA for 10 points dumps excess vowels, leaving a reasonable EIT.
- **Turn 2 (`AEIIIOT` — Small (0.5%, -0.2 eq) | Clock: 23:24):** Played `F7 I(N)IA` (6) vs. Optimal `(exch IIIO)` (0). F7 I(N)IA yields a small inaccuracy over immediate vowel exchange options to fix the stagnant IIIO pile.
- **Turn 3 (`?EIOPTU` — Medium (6.3%, -12.5 eq) | Clock: 21:38):** Played `L4 PITEOUs` (70) vs. Optimal `14H wIPEOUT` (84). Playing L4 PITEOUs for 70 misses the optimal 14H WIPEOUT bingo for 84, resulting in a medium equity loss.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>14H wIPEOUT</code> (84) | Rack: <code>?EIOPTU</code></summary>

  ![Turn 3 Board: 14H wIPEOUT](../boards/turn-03-14H-wIPEOUT.svg)

  </details>

- **Turn 4 (`AACFNRY` — Optimal | Clock: 19:13):** Played `M3 CANARY` (40) vs. Optimal `M3 CANARY` (40). M3 CANARY securely scores 40 points while retaining an F for future scoring potential.
- **Turn 5 (`FJLNPQS` — Large (12.8%, -41.1 eq)):** Played `(Pass)` (0) vs. Optimal `(exch FLNPQ)` (0). Passing on a heavy FJLNPQS rack is a large mistake that surrenders massive equity compared to clearing dead weight via exchange.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>(exch FLNPQ)</code> (0) | Rack: <code>FJLNPQS</code></summary>

  ![Turn 5 Board: (exch FLNPQ)](../boards/turn-05-exch-FLNPQ.svg)

  </details>

- **Turn 6 (`FJLNPQS` — Small (2.8%, -5.7 eq) | Clock: 18:25):** Played `6L (TA)J` (26) vs. Optimal `(exch FLNPQ)` (0). Playing 6L (TA)J for 26 points scrapes points from a poor rack, though an earlier exchange remained preferable.
- **Turn 7 (`EFLNPQS` — Medium (3.5%, -9.7 eq) | Clock: 16:19):** Played `M11 P(E)LF` (18) vs. Optimal `14J PELFS` (38). M11 P(E)LF for 18 points is a medium mistake that misses the stronger 14J PELFS placement.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>14J PELFS</code> (38) | Rack: <code>EFLNPQS</code></summary>

  ![Turn 7 Board: 14J PELFS](../boards/turn-07-14J-PELFS.svg)

  </details>

- **Turn 8 (`ENQSSTY` — Small (1.4%, -5.9 eq) | Clock: 14:35):** Played `15M STY` (28) vs. Optimal `14C STEY` (27). 15M STY scores 28 points with a minor conversion loss compared to top candidate leaves.
- **Turn 9 (`EENOQSU` — Medium (5.5%, -9.3 eq) | Clock: 10:30):** Played `I2 QUEEN` (17) vs. Optimal `O12 QUE(Y)` (26). I2 QUEEN for 17 points wastes the letter Q value; O12 QUE(Y) or E4 QUESO were vastly superior.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>O12 QUE(Y)</code> (26) | Rack: <code>EENOQSU</code></summary>

  ![Turn 9 Board: O12 QUE(Y)](../boards/turn-09-O12-QUEY.svg)

  </details>

- **Turn 10 (`DDLLMOS` — Medium (4.8%, -18.1 eq)):** Played `13B L(AN)D` (5) vs. Optimal `4H D(E)` (5). 13B L(AN)D for 5 points is a medium-cost crawl that fails to address awkward duplication on the rack.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>4H D(E)</code> (5) | Rack: <code>DDLLMOS</code></summary>

  ![Turn 10 Board: 4H D(E)](../boards/turn-10-4H-DE.svg)

  </details>

- **Turn 11 (`DELMOSW` — Small (0.6%, -13.0 eq)):** Played `10F (A)W` (5) vs. Optimal `H3 MOW` (21). 10F (A)W scores a nominal 5 points, missing the active development offered by H3 MOW.
- **Turn 12 (`DEHLMOS` — Medium (0.4%, -8.1 eq)):** Played `14A SOL` (23) vs. Optimal `14A SOH` (32). 14A SOL plays for 23 points, missing the more aggressive SOH line which yields better structural equity.

  <details>
  <summary>Board on Turn 12 — Optimal: <code>14A SOH</code> (32) | Rack: <code>DEHLMOS</code></summary>

  ![Turn 12 Board: 14A SOH](../boards/turn-12-14A-SOH.svg)

  </details>

- **Turn 13 (`DEHIMRW` — Large (+20 pts)):** Played `J1 HID` (28) vs. Optimal `J1 MID` (27). J1 HID executes an endgame play for 28 points, though MID was technically preferred by the engine.

  <details>
  <summary>Board on Turn 13 — Optimal: <code>J1 MID</code> (27) | Rack: <code>DEHIMRW</code></summary>

  ![Turn 13 Board: J1 MID](../boards/turn-13-J1-MID.svg)

  </details>

- **Turn 14 (`EMRW` — Small (+7 pts)):** Played `O1 (T)ERM` (9) vs. Optimal `B9 WE` (16). O1 (T)ERM finishes out the board for 9 points in the closing endgame sequence.
