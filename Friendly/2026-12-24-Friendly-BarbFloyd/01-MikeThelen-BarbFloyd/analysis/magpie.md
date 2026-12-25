# Scrabble Game Analysis: Mike Thelen vs. Barb Floyd

- **Final Score:** Mike Thelen 346 – Barb Floyd 294
- **Lexicon:** `CSW24`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 15 | 5 | 3.0% | 2/2/3 | 4.40 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| 1 | MikeThelen | Early (86) | `AIILLMR` | `8D MAILL` (20, lv `IR`) | `8D MAILL` (20, lv `IR`) | 0.0% | - |
| 2 | MikeThelen | Early (77) | `EEIORRT` | `10C TOR(T)IERE` (60) | `H8 (L)OITERER` (77) | 5.1% | Medium |
| 3 | MikeThelen | Early (68) | `AFKNOOS` | `11J FANK` (27, lv `OOS`) | `C10 (T)OOK` (21, lv `AFNS`) | 1.2% | Small |
| 4 | MikeThelen | Early (61) | `DOOOOSS` | `D4 SODO(M)` (16, lv `OOS`) | `12D (D)OODOO` (9, lv `SS`) | 2.4% | Small |
| 5 | MikeThelen | Early (55) | `HLNOOSU` | `E10 (R)HO` (25, lv `LNOSU`) | `M11 (KI)LO` (16, lv `HNOSU`) | 0.3% | None |
| 6 | MikeThelen | Early (50) | `LNORSUV` | `B2 LUV` (22, lv `NORS`) | `13I VULNS` (47, lv `OR`) | 10.5% | Large |
| 7 | MikeThelen | Middle (44) | `EMNNORS` | `13J NEMN` (37, lv `ORS`) | `13J NEMN` (37, lv `ORS`) | 0.0% | - |
| 8 | MikeThelen | Middle (35) | `AAOORST` | `G13 TAO` (11, lv `AORS`) | `G13 TAO` (11, lv `AORS`) | 0.0% | - |
| 9 | MikeThelen | Middle (30) | `AEEGORS` | `H2 AEROGE(L)` (9) | `14L EGO` (23, lv `AERS`) | 12.4% | Large |
| 10 | MikeThelen | Middle (20) | `EEHNORS` | `F2 ORE` (18) | `I1 HONER` (24, lv `ES`) | 8.2% | Large |
| 11 | MikeThelen | Middle (14) | `CDEHNNS` | `9J DENCH` (21, lv `NS`) | `7H (E)ND` (5, lv `CEHNS`) | 0.3% | None |
| 12 | MikeThelen | EarlyPE (7) | `?DEIJNS` | `L6 JIN(N)` (12) | `7K JeED` (19, lv `INS`) | 3.8% | Medium |
| 13 | MikeThelen | EarlyPE (2) | `??DEOSY` | `7C Y(O)` (9, lv `??DEOS`) | `I5 YO` (14, lv `??DES`) | 0.0% | - |
| 14 | MikeThelen | Endgame (0) | `??DEOQS` | `I5 DOES` (24, lv `??Q`) | `N2 SQuEg` (38, lv `DO`) | +20 pts | None |
| 15 | MikeThelen | Endgame (0) | `??Q` | `14M suQ` (27) | `14M suQ` (27) | 0.0% | - |

---

## High-Level Summary

MikeThelen defeated Barb Floyd 346-294 in a game featuring three large mistakes and an overall error profile reflected in a 4.4 mistake index. Inaccuracies in tile management and board control created avoidable volatility, though the endgame conversion preserved the victory. Maintaining stricter adherence to optimal leaves and board geometry will limit equity loss in future matches.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-scoring bingo lines and powerful leaves over minor positional plays, such as missing the optimal play on turn 6.
2. Manage power tiles and low-equity racks carefully in the pre-endgame phase to avoid dead-ending options.
3. Track distribution counts closely during the middle game to maximize endgame outplays and secure high-value dumps.

## Clock & Time-Trouble Review

No clock times were recorded in the game data, so time management and clock-pressure correlation cannot be evaluated.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AIILLMR` — Optimal):** Played `8D MAILL` (20) vs. Optimal `8D MAILL` (20). Turn 1: Played 8D MAILL for 20 points leaving IR, establishing an equal position with a standard opening exchange and leave.
- **Turn 2 (`EEIORRT` — Medium (5.1%, -14.1 eq)):** Played `10C TOR(T)IERE` (60) vs. Optimal `H8 (L)OITERER` (77). Turn 2: Played 10C TOR(T)IERE for 60 points, missing the optimal H8 (L)OITERER for 77 points which cost 14.15 equity points.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>H8 (L)OITERER</code> (77) | Rack: <code>EEIORRT</code></summary>

  ![Turn 2 Board: H8 (L)OITERER](../boards/turn-02-H8-LOITERER.svg)

  </details>

- **Turn 3 (`AFKNOOS` — Small (1.2%, -4.0 eq)):** Played `11J FANK` (27) vs. Optimal `C10 (T)OOK` (21). Turn 3: Played 11J FANK for 27 points, a small inaccuracy compared to the top candidate C10 (T)OOK.
- **Turn 4 (`DOOOOSS` — Small (2.4%, -6.7 eq)):** Played `D4 SODO(M)` (16) vs. Optimal `12D (D)OODOO` (9). Turn 4: Played D4 SODO(M) for 16 points, incurring a small loss while managing a redundant DOOOOSS rack.
- **Turn 5 (`HLNOOSU` — Suboptimal (0.3%, -1.2 eq)):** Played `E10 (R)HO` (25) vs. Optimal `M11 (KI)LO` (16). Turn 5: Played E10 (R)HO for 25 points, maintaining an efficient position with the HLNOOSU rack.
- **Turn 6 (`LNORSUV` — Large (10.5%, -30.6 eq)):** Played `B2 LUV` (22) vs. Optimal `13I VULNS` (47). Turn 6: Played B2 LUV for 22 points, missing the large 13I VULNS scoring 47 points and losing 30.59 equity.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>13I VULNS</code> (47) | Rack: <code>LNORSUV</code></summary>

  ![Turn 6 Board: 13I VULNS](../boards/turn-06-13I-VULNS.svg)

  </details>

- **Turn 7 (`EMNNORS` — Optimal):** Played `13J NEMN` (37) vs. Optimal `13J NEMN` (37). Turn 7: Played 13J NEMN for 37 points, matching the engine-optimal line for this rack.
- **Turn 8 (`AAOORST` — Optimal):** Played `G13 TAO` (11) vs. Optimal `G13 TAO` (11). Turn 8: Played G13 TAO for 11 points, executing the optimal low-scoring management of an awkward AAOORST rack.
- **Turn 9 (`AEEGORS` — Large (12.4%)):** Played `H2 AEROGE(L)` (9) vs. Optimal `14L EGO` (23). Turn 9: Played H2 AEROGE(L) for 9 points, incurring a large mistake by missing the 14L EGO option.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>14L EGO</code> (23) | Rack: <code>AEEGORS</code></summary>

  ![Turn 9 Board: 14L EGO](../boards/turn-09-14L-EGO.svg)

  </details>

- **Turn 10 (`EEHNORS` — Large (8.2%)):** Played `F2 ORE` (18) vs. Optimal `I1 HONER` (24). Turn 10: Played F2 ORE for 18 points, a large error that missed I1 HONER for 24 points and better leave value.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>I1 HONER</code> (24) | Rack: <code>EEHNORS</code></summary>

  ![Turn 10 Board: I1 HONER](../boards/turn-10-I1-HONER.svg)

  </details>

- **Turn 11 (`CDEHNNS` — Suboptimal (0.3%, -9.0 eq)):** Played `9J DENCH` (21) vs. Optimal `7H (E)ND` (5). Turn 11: Played 9J DENCH for 21 points, securing a minor gain while keeping the board locked.
- **Turn 12 (`?DEIJNS` — Medium (3.8%)):** Played `L6 JIN(N)` (12) vs. Optimal `7K JeED` (19). Turn 12: Played L6 JIN(N) for 12 points, a medium mistake that missed the cleaner 7K JeED alternative.

  <details>
  <summary>Board on Turn 12 — Optimal: <code>7K JeED</code> (19) | Rack: <code>?DEIJNS</code></summary>

  ![Turn 12 Board: 7K JeED](../boards/turn-12-7K-JeED.svg)

  </details>

- **Turn 13 (`??DEOSY` — Optimal):** Played `7C Y(O)` (9) vs. Optimal `I5 YO` (14). Turn 13: Played 7C Y(O) for 9 points, a reasonable setup into the final transition.
- **Turn 14 (`??DEOQS` — Suboptimal (+20 pts, -20.0 eq)):** Played `I5 DOES` (24) vs. Optimal `N2 SQuEg` (38). Turn 14: Played I5 DOES for 24 points, entering the final sequence with the Q still on the rack.
- **Turn 15 (`??Q` — Optimal):** Played `14M suQ` (27) vs. Optimal `14M suQ` (27). Turn 15: Played 14M suQ for 27 points, matching the optimal final play to empty the rack and close out the win.
