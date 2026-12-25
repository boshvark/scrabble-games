# Scrabble Game Analysis: Mike Thelen vs. Barb Floyd

- **Final Score:** Mike Thelen 346 – Barb Floyd 294
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v1.0.2-10-gdefa396b`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 15 | 4 | 2.9% | 6/2/3 | 5.20 | 1525 | 1 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| 1 | MikeThelen | Early (86) | `AIILLMR` | `8D MAILL` (20, lv `IR`) | `8D MAILL` (20, lv `IR`) | 0.0% | - |
| 2 | MikeThelen | Early (77) | `EEIORRT` | `10C TOR(T)IERE` (60) | `H8 (L)OITERER` (77) | 5.6% | Medium |
| 3 | MikeThelen | Early (68) | `AFKNOOS` | `11J FANK` (27, lv `OOS`) | `C10 (T)OOK` (21, lv `AFNS`) | 0.4% | Small |
| 4 | MikeThelen | Early (61) | `DOOOOSS` | `D4 SODO(M)` (16, lv `OOS`) | `12D (D)OODOO` (9, lv `SS`) | 2.6% | Small |
| 5 | MikeThelen | Early (55) | `HLNOOSU` | `E10 (R)HO` (25, lv `LNOSU`) | `M11 (KI)LO` (16, lv `HNOSU`) | 0.9% | Small |
| 6 | MikeThelen | Early (50) | `LNORSUV` | `B2 LUV` (22, lv `NORS`) | `13I VULNS` (47, lv `OR`) | 8.4% | Large |
| 7 | MikeThelen | Middle (44) | `EMNNORS` | `13J NEMN` (37, lv `ORS`) | `13I MONER` (43, lv `NS`) | 1.3% | Small |
| 8 | MikeThelen | Middle (35) | `AAOORST` | `G13 TAO` (11, lv `AORS`) | `14H (R)OO` (9, lv `AARST`) | 0.5% | Small |
| 9 | MikeThelen | Middle (30) | `AEEGORS` | `H2 AEROGE(L)` (9, lv `S`) | `14L EGO` (23, lv `AERS`) | 11.3% | Large |
| 10 | MikeThelen | Middle (20) | `EEHNORS` | `F2 ORE` (18, lv `EHNS`) | `14M EH` (18, lv `ENORS`) | 5.8% | Medium |
| 11 | MikeThelen | Middle (14) | `CDEHNNS` | `9J DENCH` (21, lv `NS`) | `9J DENCH` (21, lv `NS`) | 0.0% | - |
| 12 | MikeThelen | EarlyPE (7) | `?DEIJNS` | `L6 JIN(N)` (12, lv `?DES`) | `7L NID` (12, lv `?EJS`) | 0.5% | Small |
| 13 | MikeThelen | EarlyPE (2) | `??DEOSY` | `7C Y(O)` (9, lv `??DEOS`) | `7C Y(O)` (9, lv `??DEOS`) | 0.0% | - |
| 14 | MikeThelen | Endgame (0) | `??DEOQS` | `I5 DOES` (24) | `N2 SQuEg` (38) | +20 pts | Large |
| 15 | MikeThelen | Endgame (0) | `??Q` | `14M suQ` (27) | `14M suQ` (27) | 0.0% | - |

---

## High-Level Summary

MikeThelen defeated Barb Floyd 346-294 in a game featuring three large mistakes and two medium mistakes, yielding an estimated ELO of 1525 and a mistake index of 5.2. Accuracy suffered from sub-optimal tile management in the middle game, notably on turns 6, 9, and 10. Despite these inaccuracies, solid endgame tile tracking secured the win.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-scoring developmental plays with better leaves over low-scoring tempo moves, as seen on turn 6 when VULNS was bypassed for LUV.
2. Calculate endgame point differentials and boardouts precisely to avoid leaving heavy power tiles unplayed, such as failing to dump the Q efficiently in the endgame.
3. Monitor rack balance during the middle game to prevent awkward vowel-heavy or consonant-heavy draws from forcing defensive low-scoring drops.

## Clock & Time-Trouble Review

No clock times were recorded for this game, so time management efficiency and potential time-pressure errors cannot be evaluated.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AIILLMR` — Optimal):** Played `8D MAILL` (20) vs. Optimal `8D MAILL` (20). Played 8D MAILL for 20 points, leaving IR, matching the optimal top-engine play and establishing standard opening position.
- **Turn 2 (`EEIORRT` — Medium (5.6%, -15.6 eq)):** Played `10C TOR(T)IERE` (60) vs. Optimal `H8 (L)OITERER` (77). Played 10C TOR(T)IERE for 60 points, missing the optimal H8 (L)OITERER for 77 which cost a medium equity loss of 15.57.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>H8 (L)OITERER</code> (77) | Rack: <code>EEIORRT</code></summary>

  ![Turn 2 Board: H8 (L)OITERER](../boards/turn-02-H8-OITERER.svg)

  </details>

- **Turn 3 (`AFKNOOS` — Small (0.4%, -1.6 eq)):** Played `11J FANK` (27) vs. Optimal `C10 (T)OOK` (21). Played 11J FANK for 27 points, a small inaccuracy compared to C10 (T)OOK which maintained a better leave structure.
- **Turn 4 (`DOOOOSS` — Small (2.6%, -6.3 eq)):** Played `D4 SODO(M)` (16) vs. Optimal `12D (D)OODOO` (9). Played D4 SODO(M) for 16 points with a small equity loss, keeping heavy duplicates instead of exploring cleaner board configurations.
- **Turn 5 (`HLNOOSU` — Small (0.9%, -3.7 eq)):** Played `E10 (R)HO` (25) vs. Optimal `M11 (KI)LO` (16). Played E10 (R)HO for 25 points, yielding a small error as M11 (KI)LO was preferred by the engine for leave management.
- **Turn 6 (`LNORSUV` — Large (8.4%, -22.1 eq)):** Played `B2 LUV` (22) vs. Optimal `13I VULNS` (47). Played B2 LUV for 22 points, missing the large scoring play 13I VULNS for 47 and causing a major 22.06 equity drop.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>13I VULNS</code> (47) | Rack: <code>LNORSUV</code></summary>

  ![Turn 6 Board: 13I VULNS](../boards/turn-06-13I-VULNS.svg)

  </details>

- **Turn 7 (`EMNNORS` — Small (1.3%, -4.6 eq)):** Played `13J NEMN` (37) vs. Optimal `13I MONER` (43). Played 13J NEMN for 37 points, a small departure from the higher-scoring 13I MONER option.
- **Turn 8 (`AAOORST` — Small (0.5%, -1.7 eq)):** Played `G13 TAO` (11) vs. Optimal `14H (R)OO` (9). Played G13 TAO for 11 points, a minor sub-optimal choice compared to 14H (R)OO.
- **Turn 9 (`AEEGORS` — Large (11.3%, -28.4 eq)):** Played `H2 AEROGE(L)` (9) vs. Optimal `14L EGO` (23). Played H2 AEROGE(L) for 9 points, incurring a large mistake by ignoring 14L EGO which preserved better win equity.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>14L EGO</code> (23) | Rack: <code>AEEGORS</code></summary>

  ![Turn 9 Board: 14L EGO](../boards/turn-09-14L-EGO.svg)

  </details>

- **Turn 10 (`EEHNORS` — Medium (5.8%, -14.7 eq)):** Played `F2 ORE` (18) vs. Optimal `14M EH` (18). Played F2 ORE for 18 points, a medium mistake that missed 14M EH for equal points with a superior leave.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>14M EH</code> (18) | Rack: <code>EEHNORS</code></summary>

  ![Turn 10 Board: 14M EH](../boards/turn-10-14M-EH.svg)

  </details>

- **Turn 11 (`CDEHNNS` — Optimal):** Played `9J DENCH` (21) vs. Optimal `9J DENCH` (21). Played 9J DENCH for 21 points, matching the engine's optimal choice and correctly retaining the NS leave.
- **Turn 12 (`?DEIJNS` — Small (0.5%, +5.1 eq)):** Played `L6 JIN(N)` (12) vs. Optimal `7L NID` (12). Played L6 JIN(N) for 12 points, a minor divergence from 7L NID in the early pre-endgame phase.
- **Turn 13 (`??DEOSY` — Optimal):** Played `7C Y(O)` (9) vs. Optimal `7C Y(O)` (9). Played 7C Y(O) for 9 points, perfectly matching the optimal candidate and holding solid equity entering the endgame.
- **Turn 14 (`??DEOQS` — Large (+20 pts)):** Played `I5 DOES` (24) vs. Optimal `N2 SQuEg` (38). Played I5 DOES for 24 points, missing the optimal N2 SQuEg line which cost a 20-point spread loss in the endgame.

  <details>
  <summary>Board on Turn 14 — Optimal: <code>N2 SQuEg</code> (38) | Rack: <code>??DEOQS</code></summary>

  ![Turn 14 Board: N2 SQuEg](../boards/turn-14-N2-SQuEg.svg)

  </details>

- **Turn 15 (`??Q` — Optimal):** Played `14M suQ` (27) vs. Optimal `14M suQ` (27). Played 14M suQ for 27 points, matching the optimal endgame play to empty the remaining tiles.
