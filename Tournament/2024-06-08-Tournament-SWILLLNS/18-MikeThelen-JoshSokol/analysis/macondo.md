# Scrabble Game Analysis: Mike Thelen vs. Josh Sokol

- **Final Score:** Mike Thelen 333 – Josh Sokol 432
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 5 | 5.7% | 1/5/3 | 5.70 | 1462 | 1 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `AIINRTT` | `8G TI` (4, lv `AINRT`) | `8G TI` (4, lv `AINRT`) | 0.0% | - | 24:15 |
| 2 | MikeThelen | Early (81) | `ACGINRT` | `9E CRATING` (69) | `9E CRATING` (69) | 0.0% | - | 23:42 |
| 3 | MikeThelen | Early (67) | `AAENORR` | `8K ARENA` (21, lv `OR`) | `D11 OAR` (17, lv `AENR`) | 3.7% | Medium | 22:06 |
| 4 | MikeThelen | Early (59) | `DLNORTZ` | `13C D(WE)LT` (20, lv `NORZ`) | `C12 DOLT` (28, lv `NRZ`) | 5.9% | Medium | 20:29 |
| 5 | MikeThelen | Early (53) | `DENORVZ` | `8A DOZE(N)` (48, lv `NRV`) | `N4 EVZO(NE)` (38, lv `DNR`) | 0.0% | - | 19:26 |
| 6 | MikeThelen | Middle (45) | `AMNORTV` | `K7 V(AG)RANT` (22, lv `MO`) | `K4 MART(AG)ON` (44, lv `V`) | 8.6% | Large | - |
| 7 | MikeThelen | Middle (38) | `AEEIMOS` | `7M MOS` (32, lv `AEEI`) | `C8 (Z)OEA` (19, lv `EIMS`) | 3.9% | Medium | 15:21 |
| 8 | MikeThelen | Middle (30) | `AEEIIOU` | `(exch EIIOU)` (0, lv `AE`) | `13I OU(T)IE` (12, lv `AEI`) | 2.0% | Small | 13:26 |
| 9 | MikeThelen | Middle (26) | `?AELOPY` | `D4 PYA` (18, lv `?ELO`) | `12H OPE(N)LY` (39, lv `?A`) | 18.5% | Large | 11:33 |
| 10 | MikeThelen | Middle (18) | `?EFJLOU` | `C2 JEU` (24, lv `?FLO`) | `C2 JEU` (24, lv `?FLO`) | 0.0% | - | 9:15 |
| 11 | MikeThelen | Middle (8) | `?FLOORW` | `1G OF` (32, lv `?LORW`) | `J13 (N)OW` (8, lv `?FLOR`) | 6.6% | Medium | - |
| 12 | MikeThelen | EarlyPE (3) | `?ELORUW` | `M13 (E)W` (5, lv `?ELORU`) | `L13 (A)WL` (7, lv `?EORU`) | 18.6% | Large | 3:02 |
| 13 | MikeThelen | Endgame (0) | `?ELORUU` | `M1 U(T)E` (14) | `14G EUROs` (25) | +12 pts | Medium | - |
| 14 | MikeThelen | Endgame (0) | `?LORU` | `5I LOU(V)Re` (16) | `5I LOU(V)eR` (16) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen lost to Josh Sokol 333-432 in NWL23 with an estimated ELO of 1462. The engine analysis indicates sub-optimal accuracy, featuring three large mistakes and five medium mistakes that significantly degraded win equity. Board management and tile tracking errors in the midgame and pre-endgame phases proved decisive.

## Key Mistake Patterns & Top Takeaways

1. Prioritize flexible leave retention over immediate scoring when playing low-impact tiles in the early phase, as seen on turn 4.
2. Maintain strict tile tracking and board geometry awareness during the pre-endgame to avoid missing high-equity defensive or offensive placements like open-lane blockades.
3. Manage clock reserves more evenly to prevent downstream execution errors under late-game pressure.

## Clock & Time-Trouble Review

Clock usage was generally adequate through the early and middle phases, though a heavy expenditure of 373 seconds on turn 12 precipitated tight time management entering the endgame.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AIINRTT` — Optimal | Clock: 24:15):** Played `8G TI` (4) vs. Optimal `8G TI` (4). Played 8G TI for 4 points, retaining AINRT, which correctly preserves a strong five-letter balanced leave.
- **Turn 2 (`ACGINRT` — Optimal | Clock: 23:42):** Played `9E CRATING` (69) vs. Optimal `9E CRATING` (69). Played 9E CRATING for 69 points with an empty leave, executing the optimal scoring and rack-clearing option.
- **Turn 3 (`AAENORR` — Medium (3.7%, -7.5 eq) | Clock: 22:06):** Played `8K ARENA` (21) vs. Optimal `D11 OAR` (17). Played 8K ARENA for 21 points, yielding a medium equity loss compared to D11 OAR by failing to optimize leave retention.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>D11 OAR</code> (17) | Rack: <code>AAENORR</code></summary>

  ![Turn 3 Board: D11 OAR](../boards/turn-03-D11-OAR.svg)

  </details>

- **Turn 4 (`DLNORTZ` — Medium (5.9%, -10.9 eq) | Clock: 20:29):** Played `13C D(WE)LT` (20) vs. Optimal `C12 DOLT` (28). Played 13C DWELT for 20 points, missing the superior C12 DOLT which yields better scoring and a superior remaining letter distribution.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>C12 DOLT</code> (28) | Rack: <code>DLNORTZ</code></summary>

  ![Turn 4 Board: C12 DOLT](../boards/turn-04-C12-DOLT.svg)

  </details>

- **Turn 5 (`DENORVZ` — Optimal | Clock: 19:26):** Played `8A DOZE(N)` (48) vs. Optimal `N4 EVZO(NE)` (38). Played 8A DOZEN for 48 points, effectively balancing high-scoring output with standard vowel-consonant tracking.
- **Turn 6 (`AMNORTV` — Large (8.6%, -17.1 eq)):** Played `K7 V(AG)RANT` (22) vs. Optimal `K4 MART(AG)ON` (44). Played K7 VAGRANT for 22 points, a large mistake that sacrificed significant equity compared to K4 MARTAGON.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>K4 MART(AG)ON</code> (44) | Rack: <code>AMNORTV</code></summary>

  ![Turn 6 Board: K4 MART(AG)ON](../boards/turn-06-K4-MARTAGON.svg)

  </details>

- **Turn 7 (`AEEIMOS` — Medium (3.9%, -7.8 eq) | Clock: 15:21):** Played `7M MOS` (32) vs. Optimal `C8 (Z)OEA` (19). Played 7M MOS for 32 points, registering a medium mistake by missing defensive and scoring opportunities like C8 ZOEA.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>C8 (Z)OEA</code> (19) | Rack: <code>AEEIMOS</code></summary>

  ![Turn 7 Board: C8 (Z)OEA](../boards/turn-07-C8-ZOEA.svg)

  </details>

- **Turn 8 (`AEEIIOU` — Small (2.0%, -7.8 eq) | Clock: 13:26):** Played `(exch EIIOU)` (0) vs. Optimal `13I OU(T)IE` (12). Exchanged EIIOU for 0 points, a small mistake where retaining a partial vowel cluster slightly worsened win probability.
- **Turn 9 (`?AELOPY` — Large (18.5%, -22.4 eq) | Clock: 11:33):** Played `D4 PYA` (18) vs. Optimal `12H OPE(N)LY` (39). Played D4 PYA for 18 points, a large error that missed 12H OPENLY and severely dropped win equity.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>12H OPE(N)LY</code> (39) | Rack: <code>?AELOPY</code></summary>

  ![Turn 9 Board: 12H OPE(N)LY](../boards/turn-09-12H-OPENLY.svg)

  </details>

- **Turn 10 (`?EFJLOU` — Optimal | Clock: 9:15):** Played `C2 JEU` (24) vs. Optimal `C2 JEU` (24). Played C2 JEU for 24 points, matching the optimal move to leverage the blank and power tiles effectively.
- **Turn 11 (`?FLOORW` — Medium (6.6%, +5.1 eq)):** Played `1G OF` (32) vs. Optimal `J13 (N)OW` (8). Played 1G OF for 32 points, committing a medium mistake that disrupted endgame flexibility compared to J13 NOW.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>J13 (N)OW</code> (8) | Rack: <code>?FLOORW</code></summary>

  ![Turn 11 Board: J13 (N)OW](../boards/turn-11-J13-NOW.svg)

  </details>

- **Turn 12 (`?ELORUW` — Large (18.6%, -0.8 eq) | Clock: 3:02):** Played `M13 (E)W` (5) vs. Optimal `L13 (A)WL` (7). Played M13 EW for 5 points, a large pre-endgame inaccuracy that bypassed L13 AWL and damaged win equity.

  <details>
  <summary>Board on Turn 12 — Optimal: <code>L13 (A)WL</code> (7) | Rack: <code>?ELORUW</code></summary>

  ![Turn 12 Board: L13 (A)WL](../boards/turn-12-L13-AWL.svg)

  </details>

- **Turn 13 (`?ELORUU` — Medium (+12 pts)):** Played `M1 U(T)E` (14) vs. Optimal `14G EUROs` (25). Played M1 UTE for 14 points in the endgame, incurring a medium spread loss by missing 14G EUROs.

  <details>
  <summary>Board on Turn 13 — Optimal: <code>14G EUROs</code> (25) | Rack: <code>?ELORUU</code></summary>

  ![Turn 13 Board: 14G EUROs](../boards/turn-13-14G-EUROs.svg)

  </details>

- **Turn 14 (`?LORU` — Optimal):** Played `5I LOU(V)Re` (16) vs. Optimal `5I LOU(V)eR` (16). Played 5I LOUVRe for 16 points, executing the precise endgame tile placement to close out the board.
