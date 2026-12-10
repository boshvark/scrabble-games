# Scrabble Game Analysis: Mike Thelen vs. Josh Sokol

- **Final Score:** Mike Thelen 333 – Josh Sokol 432
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 5 | 5.7% | 1/5/3 | 5.70 | 1462 | 1 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `AIINRTT` | `8G TI` (4, lv `AINRT`) | `8G TI` (4, lv `AINRT`) | 0.0% | - | 24:15 |
| 3 | MikeThelen | Early (81) | `ACGINRT` | `9E CRATING` (69) | `9E CRATING` (69) | 0.0% | - | 23:42 |
| 5 | MikeThelen | Early (67) | `AAENORR` | `8K ARENA` (21, lv `OR`) | `D11 OAR` (17, lv `AENR`) | 3.7% | Medium | 22:06 |
| 7 | MikeThelen | Early (59) | `DLNORTZ` | `13C D(WE)LT` (20, lv `NORZ`) | `C12 DOLT` (28, lv `NRZ`) | 5.9% | Medium | 20:29 |
| 9 | MikeThelen | Early (53) | `DENORVZ` | `8A DOZE(N)` (48, lv `NRV`) | `N4 EVZO(NE)` (38, lv `DNR`) | 0.0% | - | 19:26 |
| 11 | MikeThelen | Middle (45) | `AMNORTV` | `K7 V(AG)RANT` (22, lv `MO`) | `K4 MART(AG)ON` (44, lv `V`) | 8.6% | Large | - |
| 13 | MikeThelen | Middle (38) | `AEEIMOS` | `7M MOS` (32, lv `AEEI`) | `C8 (Z)OEA` (19, lv `EIMS`) | 3.9% | Medium | 15:21 |
| 15 | MikeThelen | Middle (30) | `AEEIIOU` | `(exch EIIOU)` (0, lv `AE`) | `13I OU(T)IE` (12, lv `AEI`) | 2.0% | Small | 13:26 |
| 17 | MikeThelen | Middle (26) | `?AELOPY` | `D4 PYA` (18, lv `?ELO`) | `12H OPE(N)LY` (39, lv `?A`) | 18.5% | Large | 11:33 |
| 19 | MikeThelen | Middle (18) | `?EFJLOU` | `C2 JEU` (24, lv `?FLO`) | `C2 JEU` (24, lv `?FLO`) | 0.0% | - | 9:15 |
| 21 | MikeThelen | Middle (8) | `?FLOORW` | `1G OF` (32, lv `?LORW`) | `J13 (N)OW` (8, lv `?FLOR`) | 6.6% | Medium | - |
| 23 | MikeThelen | EarlyPE (3) | `?ELORUW` | `M13 (E)W` (5, lv `?ELORU`) | `L13 (A)WL` (7, lv `?EORU`) | 18.6% | Large | 3:02 |
| 25 | MikeThelen | Endgame (0) | `?ELORUU` | `M1 U(T)E` (14) | `14G EUROs` (25) | +12 pts | Medium | - |
| 27 | MikeThelen | Endgame (0) | `?LORU` | `5I LOU(V)Re` (16) | `5I LOU(V)eR` (16) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen lost to Josh Sokol 333-432 in a game characterized by frequent tactical errors. Engine metrics indicate an estimated ELO of 1462 with a high mistake index of 5.7, featuring three large mistakes and five medium mistakes. These persistent inaccuracies throughout the middle and late game compromised win equity and led to a deficit.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal leave retention over short-term scoring when board openings permit better tile management, as seen on turn 7 with D(WE)LT.
2. Calculate complex endgame scoring variations thoroughly to avoid leaving critical points on the board, particularly on turns 23 and 25.
3. Manage time allocation effectively during prolonged middle-game calculations to prevent rushed or suboptimal choices in the subsequent phase.

## Clock & Time-Trouble Review

Clock management was generally steady through the early and middle phases, with adequate time reserves retained past the midpoint. No moves crossed into strict time trouble below three minutes remaining, meaning mistakes stemmed from evaluation errors rather than time pressure.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AIINRTT` — Optimal | Clock: 24:15):** Played `8G TI` (4) vs. Optimal `8G TI` (4). Played 8G TI for 4 points from AIINRTT, keeping AINRT with an even vowel-consonant split.
- **Turn 3 (`ACGINRT` — Optimal | Clock: 23:42):** Played `9E CRATING` (69) vs. Optimal `9E CRATING` (69). Played 9E CRATING for 69 points, utilizing ACGINRT to clear the rack entirely for maximum immediate value.
- **Turn 5 (`AAENORR` — Medium (3.7%, -7.5 eq) | Clock: 22:06):** Played `8K ARENA` (21) vs. Optimal `D11 OAR` (17). Played 8K ARENA for 21 points from AAENORR, missing the superior D11 OAR which preserved a cleaner AENR leave.
- **Turn 7 (`DLNORTZ` — Medium (5.9%, -10.9 eq) | Clock: 20:29):** Played `13C D(WE)LT` (20) vs. Optimal `C12 DOLT` (28). Played 13C D(WE)LT for 20 points from DLNORTZ, failing to find C12 DOLT which scored higher and left a better NRZ.
- **Turn 9 (`DENORVZ` — Optimal | Clock: 19:26):** Played `8A DOZE(N)` (48) vs. Optimal `N4 EVZO(NE)` (38). Played 8A DOZE(N) for 48 points from DENORVZ, securing a strong score while maintaining an acceptable NRV leave.
- **Turn 11 (`AMNORTV` — Large (8.6%, -17.1 eq)):** Played `K7 V(AG)RANT` (22) vs. Optimal `K4 MART(AG)ON` (44). Played K7 V(AG)RANT for 22 points from AMNORTV, incurring a large equity loss by missing K4 MART(AG)ON for 44 points.
- **Turn 13 (`AEEIMOS` — Medium (3.9%, -7.8 eq) | Clock: 15:21):** Played `7M MOS` (32) vs. Optimal `C8 (Z)OEA` (19). Played 7M MOS for 32 points from AEEIMOS, taking a medium equity loss compared to positional plays like C8 (Z)OEA.
- **Turn 15 (`AEEIIOU` — Small (2.0%, -7.8 eq) | Clock: 13:26):** Played `(exch EIIOU)` (0) vs. Optimal `13I OU(T)IE` (12). Exchanged five vowels (EIIOU) from AEEIIOU, accepting a small loss as the board and rack offered no high-scoring lexical connections.
- **Turn 17 (`?AELOPY` — Large (18.5%, -22.4 eq) | Clock: 11:33):** Played `D4 PYA` (18) vs. Optimal `12H OPE(N)LY` (39). Played D4 PYA for 18 points from ?AELOPY, missing the optimal 12H OPE(N)LY which scored 39 and preserved the blank.
- **Turn 19 (`?EFJLOU` — Optimal | Clock: 9:15):** Played `C2 JEU` (24) vs. Optimal `C2 JEU` (24). Played C2 JEU for 24 points from ?EFJLOU, correctly executing the top engine choice and retaining the ?FLO leave.
- **Turn 21 (`?FLOORW` — Medium (6.6%, --5.1 eq)):** Played `1G OF` (32) vs. Optimal `J13 (N)OW` (8). Played 1G OF for 32 points from ?FLOORW, taking a medium mistake by ignoring J13 (N)OW for better defensive board control.
- **Turn 23 (`?ELORUW` — Large (18.6%, -0.8 eq) | Clock: 3:02):** Played `M13 (E)W` (5) vs. Optimal `L13 (A)WL` (7). Played M13 (E)W for 5 points from ?ELORUW, making a large error by failing to play L13 (A)WL for better spread preservation.
- **Turn 25 (`?ELORUU` — Medium (+12 pts)):** Played `M1 U(T)E` (14) vs. Optimal `14G EUROs` (25). Played M1 U(T)E for 14 points from ?ELORUU in the endgame, losing 12 spread by missing 14G EUROs.
- **Turn 27 (`?LORU` — Optimal):** Played `5I LOU(V)Re` (16) vs. Optimal `5I LOU(V)eR` (16). Played 5I LOU(V)Re for 16 points from ?LORU, matching the optimal line to close out the game cleanly.
