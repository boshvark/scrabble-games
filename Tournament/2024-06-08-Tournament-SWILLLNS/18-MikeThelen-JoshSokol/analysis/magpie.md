# Scrabble Game Analysis: Mike Thelen vs. Josh Sokol

- **Final Score:** Mike Thelen 333 – Josh Sokol 432
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 3 | 6.5% | 1/3/6 | 7.70 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `AIINRTT` | `8G TI` (4) | `(exch IT)` (0, lv `AINRT`) | 6.8% | Medium | 24:15 |
| 2 | MikeThelen | Early (81) | `ACGINRT` | `9E CRATING` (69) | `9E CRATING` (69) | 0.0% | - | 23:42 |
| 3 | MikeThelen | Early (67) | `AAENORR` | `8K ARENA` (21) | `D12 OAR` (16, lv `AENR`) | 3.6% | Medium | 22:06 |
| 4 | MikeThelen | Early (59) | `DLNORTZ` | `13C D(WE)LT` (20, lv `NORZ`) | `C12 DOLT` (28, lv `NRZ`) | 9.9% | Large | 20:29 |
| 5 | MikeThelen | Early (53) | `DENORVZ` | `8A DOZE(N)` (48, lv `NRV`) | `N4 EVZO(NE)` (38, lv `DNR`) | 3.1% | Medium | 19:26 |
| 6 | MikeThelen | Middle (45) | `AMNORTV` | `K7 V(AG)RANT` (22) | `12A VRO(OM)` (18, lv `AMNT`) | 10.2% | Large | - |
| 7 | MikeThelen | Middle (38) | `AEEIMOS` | `7M MOS` (32) | `C8 (Z)OEA` (19, lv `EIMS`) | 9.0% | Large | 15:21 |
| 8 | MikeThelen | Middle (30) | `AEEIIOU` | `(exch EIIOU)` (0, lv `AE`) | `(exch AEEIIOU)` (0) | 1.2% | Small | 13:26 |
| 9 | MikeThelen | Middle (26) | `?AELOPY` | `D4 PYA` (18) | `12H OPE(N)LY` (39, lv `?A`) | 12.4% | Large | 11:33 |
| 10 | MikeThelen | Middle (18) | `?EFJLOU` | `C2 JEU` (24, lv `?FLO`) | `C2 JEU` (24, lv `?FLO`) | 0.0% | - | 9:15 |
| 11 | MikeThelen | Middle (8) | `?FLOORW` | `1G OF` (32, lv `?LORW`) | `J13 (N)OW` (8, lv `?FLOR`) | 18.6% | Large | - |
| 12 | MikeThelen | EarlyPE (3) | `?ELORUW` | `M13 (E)W` (5) | `L11 WE(A)L` (23, lv `?ORU`) | 15.6% | Large | 3:02 |
| 13 | MikeThelen | Endgame (0) | `?ELORUU` | `M1 U(T)E` (14, lv `?LORU`) | `14G EUROs` (25, lv `LU`) | +12 pts | None | - |
| 14 | MikeThelen | Endgame (0) | `?LORU` | `5I LOU(V)Re` (16) | `5I LOU(V)Re` (16) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen lost to Josh Sokol 333-432 in a game characterized by severe technical inaccuracies, resulting in a high mistake index of 7.7 and six large errors. The player struggled with rack management and board geometry throughout the middle game and pre-endgame phases, accumulating significant equity losses. Clock management was also an issue, with excessive time burned leading to severe time pressure late in the match.

## Key Mistake Patterns & Top Takeaways

1. Prioritize flexible leaves and board position over minimal scoring gains, as seen on turn 4 when playing D(WE)LT instead of DOLT.
2. Maintain strict tile tracking and endgame counting accuracy during the pre-endgame to avoid compounding win probability losses in closing sequences.
3. Monitor clock allocation more evenly across the middle game to prevent severe time trouble in the late phases of the match.

## Clock & Time-Trouble Review

Clock usage was inefficient, with heavy time expenditure early on culminating in severe time trouble by turn 12 with only 3:02 remaining. Several critical pre-endgame decisions were made under extreme time pressure, exacerbating the error rate.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AIINRTT` — Medium (6.8%) | Clock: 24:15):** Played `8G TI` (4) vs. Optimal `(exch IT)` (0). Playing TI for 4 points is a medium mistake; exchanging IT preserves a much better AINRT leave for the opening board.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>(exch IT)</code> (0) | Rack: <code>AIINRTT</code></summary>

  ![Turn 1 Board: (exch IT)](../boards/turn-01-exch-IT.svg)

  </details>

- **Turn 2 (`ACGINRT` — Optimal | Clock: 23:42):** Played `9E CRATING` (69) vs. Optimal `9E CRATING` (69). CRATING is an optimal opening of the rack, securing maximum points and clearing the tiles cleanly.
- **Turn 3 (`AAENORR` — Medium (3.6%) | Clock: 22:06):** Played `8K ARENA` (21) vs. Optimal `D12 OAR` (16). ARENA scores 21, but OAR is a better positional alternative that avoids weakening the rack structure.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>D12 OAR</code> (16) | Rack: <code>AAENORR</code></summary>

  ![Turn 3 Board: D12 OAR](../boards/turn-03-D12-OAR.svg)

  </details>

- **Turn 4 (`DLNORTZ` — Large (9.9%, -21.0 eq) | Clock: 20:29):** Played `13C D(WE)LT` (20) vs. Optimal `C12 DOLT` (28). D(WE)LT sacrifices too much equity; DOLT was the superior choice to keep a cleaner NRZ leave.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>C12 DOLT</code> (28) | Rack: <code>DLNORTZ</code></summary>

  ![Turn 4 Board: C12 DOLT](../boards/turn-04-C12-DOLT.svg)

  </details>

- **Turn 5 (`DENORVZ` — Medium (3.1%, -6.6 eq) | Clock: 19:26):** Played `8A DOZE(N)` (48) vs. Optimal `N4 EVZO(NE)` (38). DOZE(N) scores 48, but EVZONE offered better overall board control despite a lower immediate return.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>N4 EVZO(NE)</code> (38) | Rack: <code>DENORVZ</code></summary>

  ![Turn 5 Board: N4 EVZO(NE)](../boards/turn-05-N4-EVZONE.svg)

  </details>

- **Turn 6 (`AMNORTV` — Large (10.2%)):** Played `K7 V(AG)RANT` (22) vs. Optimal `12A VRO(OM)` (18). V(AG)RANT dumps high-value tiles inefficiently compared to VROOM lines that protect structural balance.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>12A VRO(OM)</code> (18) | Rack: <code>AMNORTV</code></summary>

  ![Turn 6 Board: 12A VRO(OM)](../boards/turn-06-12A-VROOM.svg)

  </details>

- **Turn 7 (`AEEIMOS` — Large (9.0%) | Clock: 15:21):** Played `7M MOS` (32) vs. Optimal `C8 (Z)OEA` (19). MOS scores 32 after heavy clock expenditure, missing more defensive or balanced alternatives like ZOEA.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>C8 (Z)OEA</code> (19) | Rack: <code>AEEIMOS</code></summary>

  ![Turn 7 Board: C8 (Z)OEA](../boards/turn-07-C8-ZOEA.svg)

  </details>

- **Turn 8 (`AEEIIOU` — Small (1.2%, -1.2 eq) | Clock: 13:26):** Played `(exch EIIOU)` (0) vs. Optimal `(exch AEEIIOU)` (0). Exchanging EIIOU is a small mistake as it leaves AE; full vowel dumping was slightly preferred.
- **Turn 9 (`?AELOPY` — Large (12.4%) | Clock: 11:33):** Played `D4 PYA` (18) vs. Optimal `12H OPE(N)LY` (39). PYA is a large mistake that squanders the blank; OPENLY capitalized on the board much more effectively.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>12H OPE(N)LY</code> (39) | Rack: <code>?AELOPY</code></summary>

  ![Turn 9 Board: 12H OPE(N)LY](../boards/turn-09-12H-OPENLY.svg)

  </details>

- **Turn 10 (`?EFJLOU` — Optimal | Clock: 9:15):** Played `C2 JEU` (24) vs. Optimal `C2 JEU` (24). JEU is an optimal execution, placing the power tile safely while maintaining a playable leave.
- **Turn 11 (`?FLOORW` — Large (18.6%, -12.6 eq)):** Played `1G OF` (32) vs. Optimal `J13 (N)OW` (8). OF scores 32, but NOW defends and coordinates far better against impending endgame closures.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>J13 (N)OW</code> (8) | Rack: <code>?FLOORW</code></summary>

  ![Turn 11 Board: J13 (N)OW](../boards/turn-11-J13-NOW.svg)

  </details>

- **Turn 12 (`?ELORUW` — Large (15.6%) | Clock: 3:02):** Played `M13 (E)W` (5) vs. Optimal `L11 WE(A)L` (23). Played under time pressure with 3:02 left, EW is a large mistake that misses the stronger WEAL play.

  <details>
  <summary>Board on Turn 12 — Optimal: <code>L11 WE(A)L</code> (23) | Rack: <code>?ELORUW</code></summary>

  ![Turn 12 Board: L11 WE(A)L](../boards/turn-12-L11-WEAL.svg)

  </details>

- **Turn 13 (`?ELORUU` — Suboptimal (+12 pts, -12.0 eq)):** Played `M1 U(T)E` (14) vs. Optimal `14G EUROs` (25). U(T)E is played correctly in the endgame phase as part of the forced board layout.
- **Turn 14 (`?LORU` — Optimal):** Played `5I LOU(V)Re` (16) vs. Optimal `5I LOU(V)Re` (16). LOU(V)Re successfully empties the rack to conclude the game cleanly.
