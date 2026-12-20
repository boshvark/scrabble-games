# Scrabble Game Analysis: Mike Thelen vs. Joel Horn

- **Final Score:** Mike Thelen 284 – Joel Horn 386
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 16 | 2 | 7.3% | 1/4/5 | 7.20 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ADEENTY` | `8D YENTA` (24, lv `DE`) | `8D YEANED` (28, lv `T`) | 0.0% | - | - |
| 2 | MikeThelen | Early (77) | `DDEEEOT` | `E3 DEED` (23, lv `EOT`) | `E3 DEED` (23, lv `EOT`) | 0.0% | - | 23:12 |
| 3 | MikeThelen | Early (69) | `EEOPRTV` | `10F VEE` (27, lv `OPRT`) | `7H VOE` (20, lv `EPRT`) | 0.5% | None | 19:55 |
| 4 | MikeThelen | Early (63) | `CKOPRTW` | `J8 P(A)W` (20) | `C3 WORT` (26, lv `CKP`) | 6.1% | Medium | - |
| 5 | MikeThelen | Early (58) | `CDKMORT` | `H7 M(AXE)D` (15, lv `CKORT`) | `G1 ROM` (21, lv `CDKT`) | 0.3% | None | 17:12 |
| 6 | MikeThelen | Early (53) | `CKORSTW` | `G1 WOK` (32, lv `CRST`) | `G1 TOWS` (33, lv `CKR`) | 3.6% | Medium | 15:09 |
| 7 | MikeThelen | Middle (43) | `BCIORST` | `L4 BORIC` (45, lv `ST`) | `L2 STROBIC` (99) | 24.0% | Large | 13:06 |
| 8 | MikeThelen | Middle (34) | `AAHNSTT` | `F10 (V)AT` (6) | `K3 NAH` (26, lv `ASTT`) | 15.1% | Large | - |
| 9 | MikeThelen | Middle (27) | `AAHNSST` | `E11 HA(T)` (24, lv `ANSST`) | `K4 AH` (24, lv `ANSST`) | 1.4% | Small | 8:36 |
| 10 | MikeThelen | Middle (22) | `ANRSSTU` | `N2 SANTURS*` (0) | `14F SANTURS` (71) | 24.7% | Large | - |
| 10 | MikeThelen | Middle (19) | `ANRSSTU` | `C11 ST(I)R` (4) | `14I SU(N)TAN` (16, lv `RS`) | 14.6% | Large | - |
| 11 | MikeThelen | Middle (13) | `AEEHNSU` | `J1 (G)HEE` (32) | `N10 HAUSEN` (47, lv `E`) | 6.5% | Medium | - |
| 12 | MikeThelen | EarlyPE (6) | `AENNOSU` | `5K N(O)` (4) | `B7 USNEA` (9, lv `NO`) | 16.7% | Large | - |
| 13 | MikeThelen | EarlyPE (3) | `ADENOSU` | `14M OD` (8) | `10L O(U)D` (8, lv `AENSU`) | 3.5% | Medium | - |
| 14 | MikeThelen | Endgame (0) | `AEINSUU` | `B8 UNAI` (8, lv `ESU`) | `M1 SINE` (23, lv `AUU`) | +12 pts | None | - |
| 15 | MikeThelen | Endgame (0) | `ESU` | `O1 SUE(T)` (12) | `M1 SUE(R)` (19) | +7 pts | None | - |

---

## High-Level Summary

MikeThelen lost to Joel Horn 284-386 with a heavy mistake index of 7.2 across 16 turns, featuring five large and four medium errors. The game turned decisively on missed high-scoring opportunities, a risky unchallenged phony on turn 10, and poor endgame transition management. Accuracy was severely compromised by multiple negative equity plays and board control lapses.

## Key Mistake Patterns & Top Takeaways

1. Prioritize deep tactical board vision for maximum-scoring plays, such as missing the 99-point STROBIC on turn 7 which cost nearly 24% win equity.
2. Avoid speculative high-risk phonies like SANTURS* on turn 10; keeping valid bingo combinations intact in the bag preserves win probability rather than throwing zero points.
3. Manage pre-endgame tile tracking and outplay counts closely to avoid sub-optimal dumps and low-scoring consonant/vowel placements.

## Clock & Time-Trouble Review

Clock usage was generally steady throughout the early and middle phases, with the player burning up significant time on complex middle-game spots (such as 270 seconds on turn 9). No explicit time-trouble thresholds (<= 3:00) were breached during recorded turns, indicating that errors stemmed from evaluation depth rather than severe time pressure.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ADEENTY` — Optimal):** Played `8D YENTA` (24) vs. Optimal `8D YEANED` (28). Turn 1: YENTA played for 24 leaves DE, holding a minor equity edge over YEANED while maintaining reasonable vowel-consonant balance.
- **Turn 2 (`DDEEEOT` — Optimal | Clock: 23:12):** Played `E3 DEED` (23) vs. Optimal `E3 DEED` (23). Turn 2: DEED played for 23 is standard, keeping EOT to retain flexible scoring options on the board.
- **Turn 3 (`EEOPRTV` — Suboptimal (0.5%, -1.2 eq) | Clock: 19:55):** Played `10F VEE` (27) vs. Optimal `7H VOE` (20). Turn 3: VEE played for 27 yields OPRT, taking a slight equity loss compared to defensive VOE lines while developing the lower board.
- **Turn 4 (`CKOPRTW` — Medium (6.1%)):** Played `J8 P(A)W` (20) vs. Optimal `C3 WORT` (26). Turn 4: PAW played for 20 is a medium mistake, missing superior structural development like WORT at C3.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>C3 WORT</code> (26) | Rack: <code>CKOPRTW</code></summary>

  ![Turn 4 Board: C3 WORT](../boards/turn-04-C3-WORT.svg)

  </details>

- **Turn 5 (`CDKMORT` — Suboptimal (0.3%, -0.9 eq) | Clock: 17:12):** Played `H7 M(AXE)D` (15) vs. Optimal `G1 ROM` (21). Turn 5: MAXED played for 15 retains CKORT, operating as an acceptable consolidation move after a clunky rack draw.
- **Turn 6 (`CKORSTW` — Medium (3.6%, -7.3 eq) | Clock: 15:09):** Played `G1 WOK` (32) vs. Optimal `G1 TOWS` (33). Turn 6: WOK played for 32 is a medium mistake, as TOWS at G1 offered stronger board control and a better leave of CKR.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>G1 TOWS</code> (33) | Rack: <code>CKORSTW</code></summary>

  ![Turn 6 Board: G1 TOWS](../boards/turn-06-G1-TOWS.svg)

  </details>

- **Turn 7 (`BCIORST` — Large (24.0%, -45.9 eq) | Clock: 13:06):** Played `L4 BORIC` (45) vs. Optimal `L2 STROBIC` (99). Turn 7: BORIC played for 45 represents a large error, missing the devastating 99-point STROBIC play at L2.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>L2 STROBIC</code> (99) | Rack: <code>BCIORST</code></summary>

  ![Turn 7 Board: L2 STROBIC](../boards/turn-07-L2-STROBIC.svg)

  </details>

- **Turn 8 (`AAHNSTT` — Large (15.1%)):** Played `F10 (V)AT` (6) vs. Optimal `K3 NAH` (26). Turn 8: VAT played for 6 is a large mistake, throwing away heavy equity compared to NAH at K3.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>K3 NAH</code> (26) | Rack: <code>AAHNSTT</code></summary>

  ![Turn 8 Board: K3 NAH](../boards/turn-08-K3-NAH.svg)

  </details>

- **Turn 9 (`AAHNSST` — Small (1.4%) | Clock: 8:36):** Played `E11 HA(T)` (24) vs. Optimal `K4 AH` (24). Turn 9: HAT played for 24 is a small mistake, matching closely with the top candidate AH while holding ANSST.
- **Turn 10 (`ANRSSTU` — Large (24.7%)):** Played `N2 SANTURS*` (0) vs. Optimal `14F SANTURS` (71). Turn 10: SANTURS* played for 0 is a risky unchallenged phony that stayed on the board, missing the 71-point valid bingo SANTURS.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>14I SU(N)TAN</code> (16) | Rack: <code>ANRSSTU</code></summary>

  ![Turn 10 Board: 14I SU(N)TAN](../boards/turn-10-14I-SUNTAN.svg)

  </details>

- **Turn 10 (`ANRSSTU` — Large (14.6%)):** Played `C11 ST(I)R` (4) vs. Optimal `14I SU(N)TAN` (16). Turn 10: STIR played for 4 is a large mistake resulting from the prior board disruption, failing to secure optimal board position.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>14I SU(N)TAN</code> (16) | Rack: <code>ANRSSTU</code></summary>

  ![Turn 10 Board: 14I SU(N)TAN](../boards/turn-10-14I-SUNTAN.svg)

  </details>

- **Turn 11 (`AEEHNSU` — Medium (6.5%)):** Played `J1 (G)HEE` (32) vs. Optimal `N10 HAUSEN` (47). Turn 11: GHEE played for 32 is a medium mistake, forgoing the stronger HAUSEN at N10 which scored 47 and kept better control.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>N10 HAUSEN</code> (47) | Rack: <code>AEEHNSU</code></summary>

  ![Turn 11 Board: N10 HAUSEN](../boards/turn-11-N10-HAUSEN.svg)

  </details>

- **Turn 12 (`AENNOSU` — Large (16.7%)):** Played `5K N(O)` (4) vs. Optimal `B7 USNEA` (9). Turn 12: NO played for 4 is a large mistake in the pre-endgame, missing USNEA at B7.

  <details>
  <summary>Board on Turn 12 — Optimal: <code>B7 USNEA</code> (9) | Rack: <code>AENNOSU</code></summary>

  ![Turn 12 Board: B7 USNEA](../boards/turn-12-B7-USNEA.svg)

  </details>

- **Turn 13 (`ADENOSU` — Medium (3.5%)):** Played `14M OD` (8) vs. Optimal `10L O(U)D` (8). Turn 13: OD played for 8 is a medium mistake in the late pre-endgame, failing to optimize through OUD at 10L.

  <details>
  <summary>Board on Turn 13 — Optimal: <code>10L O(U)D</code> (8) | Rack: <code>ADENOSU</code></summary>

  ![Turn 13 Board: 10L O(U)D](../boards/turn-13-10L-OUD.svg)

  </details>

- **Turn 14 (`AEINSUU` — Suboptimal (+12 pts, -12.0 eq)):** Played `B8 UNAI` (8) vs. Optimal `M1 SINE` (23). Turn 14: UNAI played for 8 is standard for closing out the endgame transition under strict bag depletion.
- **Turn 15 (`ESU` — Suboptimal (+7 pts, -7.0 eq)):** Played `O1 SUE(T)` (12) vs. Optimal `M1 SUE(R)` (19). Turn 15: SUET played for 12 closes the game out cleanly, matching the forced endgame board layout.
