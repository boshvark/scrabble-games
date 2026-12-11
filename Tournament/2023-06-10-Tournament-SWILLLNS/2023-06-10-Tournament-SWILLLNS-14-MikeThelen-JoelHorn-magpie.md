# Scrabble Game Analysis: Mike Thelen vs. Joel Horn

- **Final Score:** Mike Thelen 284 – Joel Horn 386
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 16 | 3 | 7.9% | 3/3/6 | 8.10 | - | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ADEENTY` | `8D YENTA` (24, lv `DE`) | `8D YEANED` (28, lv `T`) | 0.4% | None | - |
| 2 | MikeThelen | Early (77) | `DDEEEOT` | `E3 DEED` (23, lv `EOT`) | `E4 ODE` (20, lv `DEET`) | 0.6% | Small | 23:12 |
| 3 | MikeThelen | Early (69) | `EEOPRTV` | `10F VEE` (27) | `7H VETO` (21, lv `EPR`) | 2.0% | Small | 19:55 |
| 4 | MikeThelen | Early (63) | `CKOPRTW` | `J8 P(A)W` (20) | `C3 POW` (27, lv `CKRT`) | 5.4% | Medium | - |
| 5 | MikeThelen | Early (58) | `CDKMORT` | `H7 M(AXE)D` (15, lv `CKORT`) | `H7 M(AXE)D` (15, lv `CKORT`) | 0.0% | - | 17:12 |
| 6 | MikeThelen | Early (53) | `CKORSTW` | `G1 WOK` (32, lv `CRST`) | `G1 TOWS` (33, lv `CKR`) | 2.2% | Small | 15:09 |
| 7 | MikeThelen | Middle (43) | `BCIORST` | `L4 BORIC` (45, lv `ST`) | `L2 STROBIC` (99) | 24.8% | Large | 13:06 |
| 8 | MikeThelen | Middle (34) | `AAHNSTT` | `F10 (V)AT` (6) | `K3 HAT` (20, lv `ANST`) | 13.6% | Large | - |
| 9 | MikeThelen | Middle (27) | `AAHNSST` | `E11 HA(T)` (24, lv `ANSST`) | `K4 AH` (24, lv `ANSST`) | 5.2% | Medium | 8:36 |
| 10 | MikeThelen | Middle (22) | `ANRSSTU` | `N2 SANTURS*` (0) | `14F SANTURS` (71) | 29.5% | Large | - |
| 10 | MikeThelen | Middle (19) | `ANRSSTU` | `C11 ST(I)R` (4) | `M1 SUN` (17, lv `ARST`) | 14.3% | Large | - |
| 11 | MikeThelen | Middle (13) | `AEEHNSU` | `J1 (G)HEE` (32) | `N10 HAUSEN` (47, lv `E`) | 7.5% | Large | - |
| 12 | MikeThelen | EarlyPE (6) | `AENNOSU` | `5K N(O)` (4) | `B7 SUNNA` (9, lv `EO`) | 15.3% | Large | - |
| 13 | MikeThelen | EarlyPE (3) | `ADENOSU` | `14M OD` (8) | `14M AD` (8, lv `ENOSU`) | 5.3% | Medium | - |
| 14 | MikeThelen | Endgame (0) | `AEINSUU` | `B8 UNAI` (8, lv `ESU`) | `M1 SINE` (23, lv `AUU`) | 0.0% | - | - |
| 15 | MikeThelen | Endgame (0) | `ESU` | `O1 SUE(T)` (12) | `M1 SUE(R)` (19) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen lost to Joel Horn 284-386 with heavy tactical and strategic leakage across 16 turns. The engine evaluation notes an 8.1 mistake index featuring 6 large errors and 3 medium mistakes, signaling a high rate of suboptimal exchanges, board geometry mismanagement, and missed scoring opportunities. Major execution flaws included failing to capitalize on high-scoring board openings and endgame trackouts.

## Key Mistake Patterns & Top Takeaways

1. Prioritize deep tactical board vision for high-scoring scoring opportunities, such as missing the 99-point STROBIC on turn 7 which heavily shifted equity.
2. Monitor tile distribution and tracking closely in the pre-endgame phase to avoid missing optimal out plays and leaving win-equity on the board.
3. Manage rack balance effectively when holding power tiles and duplicate vowels, ensuring plays preserve defensive structure without sacrificing scoring potential.

## Clock & Time-Trouble Review

Clock readings were recorded for several early and middle turns, showing moderate time expenditure without immediate time-pressure violations on those specific intervals. However, overall pace management degraded as complex mid-game board states unfolded.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ADEENTY` — None (0.4%, -1.1 eq)):** Played `8D YENTA` (24) vs. Optimal `8D YEANED` (28). Played 8D YENTA for 24 leaving DE, missing the slightly cleaner 8D YEANED leaving T.
- **Turn 2 (`DDEEEOT` — Small (0.6%, -2.2 eq) | Clock: 23:12):** Played `E3 DEED` (23) vs. Optimal `E4 ODE` (20). Played E3 DEED for 23 leaving EOT, registering a small mistake against the optimal E4 ODE.
- **Turn 3 (`EEOPRTV` — Small (2.0%) | Clock: 19:55):** Played `10F VEE` (27) vs. Optimal `7H VETO` (21). Played 10F VEE for 27, accepting a small equity loss compared to 7H VETO.
- **Turn 4 (`CKOPRTW` — Medium (5.4%)):** Played `J8 P(A)W` (20) vs. Optimal `C3 POW` (27). Played J8 PAW for 20, incurring a medium mistake by missing C3 POW for 27.
- **Turn 5 (`CDKMORT` — Optimal | Clock: 17:12):** Played `H7 M(AXE)D` (15) vs. Optimal `H7 M(AXE)D` (15). Played H7 MAXED for 15, matching the optimal line cleanly.
- **Turn 6 (`CKORSTW` — Small (2.2%, -4.2 eq) | Clock: 15:09):** Played `G1 WOK` (32) vs. Optimal `G1 TOWS` (33). Played G1 WOK for 32, a small inaccuracy compared to G1 TOWS for 33.
- **Turn 7 (`BCIORST` — Large (24.8%, -46.1 eq) | Clock: 13:06):** Played `L4 BORIC` (45) vs. Optimal `L2 STROBIC` (99). Played L4 BORIC for 45, committing a large mistake by missing the 99-point STROBIC.
- **Turn 8 (`AAHNSTT` — Large (13.6%)):** Played `F10 (V)AT` (6) vs. Optimal `K3 HAT` (20). Played F10 VAT for 6, a large error that squandered rack value compared to K3 HAT.
- **Turn 9 (`AAHNSST` — Medium (5.2%, -5.4 eq) | Clock: 8:36):** Played `E11 HA(T)` (24) vs. Optimal `K4 AH` (24). Played E11 HAT for 24, a medium mistake failing to maximize K4 AH.
- **Turn 10 (`ANRSSTU` — Large (29.5%)):** Played `N2 SANTURS*` (0) vs. Optimal `14F SANTURS` (71). Played N2 SANTURS for 0, a large zero-score error missing the 71-point 14F SANTURS bingo.
- **Turn 10 (`ANRSSTU` — Large (14.3%)):** Played `C11 ST(I)R` (4) vs. Optimal `M1 SUN` (17). Played C11 STIR for 4, compounding previous errors with a large mistake missing M1 SUN.
- **Turn 11 (`AEEHNSU` — Large (7.5%)):** Played `J1 (G)HEE` (32) vs. Optimal `N10 HAUSEN` (47). Played J1 GHEE for 32, a large mistake compared to N10 HAUSEN for 47.
- **Turn 12 (`AENNOSU` — Large (15.3%)):** Played `5K N(O)` (4) vs. Optimal `B7 SUNNA` (9). Played 5K NO for 4 in the pre-endgame, a large mistake missing B7 SUNNA.
- **Turn 13 (`ADENOSU` — Medium (5.3%)):** Played `14M OD` (8) vs. Optimal `14M AD` (8). Played 14M OD for 8, a medium mistake yielding ground to 12K ODA.
- **Turn 14 (`AEINSUU` — Optimal):** Played `B8 UNAI` (8) vs. Optimal `M1 SINE` (23). Played B8 UNAI for 8, executing an endgame play without equity loss against the designated PV.
- **Turn 15 (`ESU` — Optimal):** Played `O1 SUE(T)` (12) vs. Optimal `M1 SUE(R)` (19). Played O1 SUET for 12 to close out the game cleanly.
