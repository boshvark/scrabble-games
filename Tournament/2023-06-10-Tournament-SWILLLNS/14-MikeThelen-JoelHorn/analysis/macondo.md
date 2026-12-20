# Scrabble Game Analysis: Mike Thelen vs. Joel Horn

- **Final Score:** Mike Thelen 284 – Joel Horn 386
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 16 | 1 | 10.4% | 6/3/6 | 8.70 | 1087 | 2 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ADEENTY` | `8D YENTA` (24, lv `DE`) | `8D YENTA` (24, lv `DE`) | 0.0% | - | - |
| 2 | MikeThelen | Early (77) | `DDEEEOT` | `E3 DEED` (23, lv `EOT`) | `E4 ODE` (20, lv `DEET`) | 2.3% | Small | 23:12 |
| 3 | MikeThelen | Early (69) | `EEOPRTV` | `10F VEE` (27, lv `OPRT`) | `F2 VOE` (22, lv `EPRT`) | 1.0% | Small | 19:55 |
| 4 | MikeThelen | Early (63) | `CKOPRTW` | `J8 P(A)W` (20, lv `CKORT`) | `C2 PROW` (29, lv `CKT`) | 5.8% | Medium | - |
| 5 | MikeThelen | Early (58) | `CDKMORT` | `H7 M(AXE)D` (15, lv `CKORT`) | `G1 ROM` (21, lv `CDKT`) | 1.4% | Small | 17:12 |
| 6 | MikeThelen | Early (53) | `CKORSTW` | `G1 WOK` (32, lv `CRST`) | `G1 TOWS` (33, lv `CKR`) | 2.7% | Small | 15:09 |
| 7 | MikeThelen | Middle (43) | `BCIORST` | `L4 BORIC` (45, lv `ST`) | `L2 STROBIC` (99) | 29.9% | Large | 13:06 |
| 8 | MikeThelen | Middle (34) | `AAHNSTT` | `F10 (V)AT` (6, lv `AHNST`) | `K3 NAH` (26, lv `ASTT`) | 13.9% | Large | - |
| 9 | MikeThelen | Middle (27) | `AAHNSST` | `E11 HA(T)` (24, lv `ANSST`) | `K3 NAH` (26, lv `ASST`) | 2.9% | Small | 8:36 |
| 10 | MikeThelen | Middle (22) | `ANRSSTU` | `(Pass)` (0, lv `ANRSSTU`) | `14F SANTURS` (71) | 21.7% | Large | - |
| 11 | MikeThelen | Middle (19) | `ANRSSTU` | `C11 ST(I)R` (4, lv `ANSU`) | `14I SU(N)TAN` (16, lv `RS`) | 14.0% | Large | 5:42 |
| 12 | MikeThelen | Middle (13) | `AEEHNSU` | `J1 (G)HEE` (32, lv `ANSU`) | `N10 HAUSEN` (47, lv `E`) | 4.7% | Medium | 5:01 |
| 13 | MikeThelen | EarlyPE (6) | `AENNOSU` | `5K N(O)` (4, lv `AENOSU`) | `N10 NOUS` (19, lv `AEN`) | 18.8% | Large | - |
| 14 | MikeThelen | EarlyPE (3) | `ADENOSU` | `14M OD` (8, lv `AENSU`) | `M2 DUO` (12, lv `AENS`) | 26.2% | Large | ⏱️ 1:46 |
| 15 | MikeThelen | Endgame (0) | `AEINSUU` | `B8 UNAI` (8) | `M1 SINE` (23) | +12 pts | Medium | ⏱️ 0:57 |
| 16 | MikeThelen | Endgame (0) | `ESU` | `O1 SUE(T)` (12) | `M1 SUE(R)` (19) | +7 pts | Small | - |

---

## High-Level Summary

MikeThelen lost to Joel Horn 284-386 in a game characterized by severe technical inaccuracies, including 3 medium and 6 large mistakes, yielding a mistake index of 8.7 and an estimated ELO of 1087. Play suffered from poor board management and missed opportunities to convert strong leaves into high-scoring bingo and scoring lines. Errors accumulated heavily in both the middle game and the pre-endgame phase.

## Key Mistake Patterns & Top Takeaways

1. Prioritize capitalizing on premium board positions and leaves rather than dumping power tiles or playing low-scoring defensive filler moves.
2. Avoid passing or dumping tiles for minimal scores when high-equity bingo layouts are available on the board.
3. Manage clock reserves more evenly throughout the middle game to prevent severe time trouble and compounding errors during the pre-endgame.

## Clock & Time-Trouble Review

Clock management deteriorated severely entering the pre-endgame and endgame phases. Time trouble (<= 3:00 left) directly contributed to sub-optimal tile management on turns 14 and 15 after heavy time expenditure earlier.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ADEENTY` — Optimal):** Played `8D YENTA` (24) vs. Optimal `8D YENTA` (24). Played 8D YENTA for 24 points, maintaining an acceptable DE leave while securing the opening play.
- **Turn 2 (`DDEEEOT` — Small (2.3%, -4.6 eq) | Clock: 23:12):** Played `E3 DEED` (23) vs. Optimal `E4 ODE` (20). Played E3 DEED for 23 points, taking a small mistake over the optimal E4 ODE by retaining a worse EOT leave.
- **Turn 3 (`EEOPRTV` — Small (1.0%, -1.7 eq) | Clock: 19:55):** Played `10F VEE` (27) vs. Optimal `F2 VOE` (22). Played 10F VEE for 27 points, incurring a small equity loss compared to F2 VOE which offered a superior rack leave.
- **Turn 4 (`CKOPRTW` — Medium (5.8%, -11.7 eq)):** Played `J8 P(A)W` (20) vs. Optimal `C2 PROW` (29). Played J8 P(A)W for 20 points, committing a medium mistake by missing C2 PROW which scored higher and preserved better balance.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>C2 PROW</code> (29) | Rack: <code>CKOPRTW</code></summary>

  ![Turn 4 Board: C2 PROW](../boards/turn-04-C2-PROW.svg)

  </details>

- **Turn 5 (`CDKMORT` — Small (1.4%, -2.8 eq) | Clock: 17:12):** Played `H7 M(AXE)D` (15) vs. Optimal `G1 ROM` (21). Played H7 M(AXE)D for 15 points, a small inaccuracy compared to G1 ROM which better balanced the remaining consonants.
- **Turn 6 (`CKORSTW` — Small (2.7%, -5.2 eq) | Clock: 15:09):** Played `G1 WOK` (32) vs. Optimal `G1 TOWS` (33). Played G1 WOK for 32 points, a small error that missed the slightly higher-scoring G1 TOWS.
- **Turn 7 (`BCIORST` — Large (29.9%, -52.2 eq) | Clock: 13:06):** Played `L4 BORIC` (45) vs. Optimal `L2 STROBIC` (99). Played L4 BORIC for 45 points, committing a large mistake by failing to play L2 STROBIC for 99 points and clearing the rack.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>L2 STROBIC</code> (99) | Rack: <code>BCIORST</code></summary>

  ![Turn 7 Board: L2 STROBIC](../boards/turn-07-L2-STROBIC.svg)

  </details>

- **Turn 8 (`AAHNSTT` — Large (13.9%, -24.4 eq)):** Played `F10 (V)AT` (6) vs. Optimal `K3 NAH` (26). Played F10 (V)AT for 6 points, a large error that squandered rack equity compared to K3 NAH.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>K3 NAH</code> (26) | Rack: <code>AAHNSTT</code></summary>

  ![Turn 8 Board: K3 NAH](../boards/turn-08-K3-NAH.svg)

  </details>

- **Turn 9 (`AAHNSST` — Small (2.9%, -5.5 eq) | Clock: 8:36):** Played `E11 HA(T)` (24) vs. Optimal `K3 NAH` (26). Played E11 HA(T) for 24 points, a small mistake when K3 NAH offered a slightly superior leave.
- **Turn 10 (`ANRSSTU` — Large (21.7%, -29.3 eq)):** Played `(Pass)` (0) vs. Optimal `14F SANTURS` (71). Passed with ANRSSTU, committing a large error instead of playing 14F SANTURS for 71 points and utilizing the available bingo.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>14F SANTURS</code> (71) | Rack: <code>ANRSSTU</code></summary>

  ![Turn 10 Board: 14F SANTURS](../boards/turn-10-14F-SANTURS.svg)

  </details>

- **Turn 11 (`ANRSSTU` — Large (14.0%, -30.4 eq) | Clock: 5:42):** Played `C11 ST(I)R` (4) vs. Optimal `14I SU(N)TAN` (16). Played C11 ST(I)R for 4 points, a large mistake that failed to contest or capitalize on open board scoring lanes like 14I SUNTAN.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>14I SU(N)TAN</code> (16) | Rack: <code>ANRSSTU</code></summary>

  ![Turn 11 Board: 14I SU(N)TAN](../boards/turn-11-14I-SUNTAN.svg)

  </details>

- **Turn 12 (`AEEHNSU` — Medium (4.7%, -25.3 eq) | Clock: 5:01):** Played `J1 (G)HEE` (32) vs. Optimal `N10 HAUSEN` (47). Played J1 (G)HEE for 32 points, a medium error that missed the higher-scoring N10 HAUSEN.

  <details>
  <summary>Board on Turn 12 — Optimal: <code>N10 HAUSEN</code> (47) | Rack: <code>AEEHNSU</code></summary>

  ![Turn 12 Board: N10 HAUSEN](../boards/turn-12-N10-HAUSEN.svg)

  </details>

- **Turn 13 (`AENNOSU` — Large (18.8%, -35.1 eq)):** Played `5K N(O)` (4) vs. Optimal `N10 NOUS` (19). Played 5K N(O) for 4 points, a large mistake abandoning optimal pre-endgame placement like N10 NOUS.

  <details>
  <summary>Board on Turn 13 — Optimal: <code>N10 NOUS</code> (19) | Rack: <code>AENNOSU</code></summary>

  ![Turn 13 Board: N10 NOUS](../boards/turn-13-N10-NOUS.svg)

  </details>

- **Turn 14 (`ADENOSU` — Large (26.2%, -54.0 eq) | Clock: 1:46 (Time Trouble)):** Played `14M OD` (8) vs. Optimal `M2 DUO` (12). Played 14M OD for 8 points under time trouble, a large error missing M2 DUO.

  <details>
  <summary>Board on Turn 14 — Optimal: <code>M2 DUO</code> (12) | Rack: <code>ADENOSU</code></summary>

  ![Turn 14 Board: M2 DUO](../boards/turn-14-M2-DUO.svg)

  </details>

- **Turn 15 (`AEINSUU` — Medium (+12 pts) | Clock: 0:57 (Time Trouble)):** Played `B8 UNAI` (8) vs. Optimal `M1 SINE` (23). Played B8 UNAI for 8 points in time trouble, conceding spread in the endgame by missing M1 SINE.

  <details>
  <summary>Board on Turn 15 — Optimal: <code>M1 SINE</code> (23) | Rack: <code>AEINSUU</code></summary>

  ![Turn 15 Board: M1 SINE](../boards/turn-15-M1-SINE.svg)

  </details>

- **Turn 16 (`ESU` — Small (+7 pts)):** Played `O1 SUE(T)` (12) vs. Optimal `M1 SUE(R)` (19). Played O1 SUE(T) for 12 points, a minor endgame inaccuracy compared to M1 SUER.
