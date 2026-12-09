# Scrabble Game Analysis: Mike Thelen vs. Joel Horn

- **Final Score:** Mike Thelen 284 – Joel Horn 386
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 16 | 1 | 10.4% | 6/3/6 | 8.70 | 1087 | 2 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ADEENTY` | `8D YENTA` (24, lv `DE`) | `8D YENTA` (24, lv `DE`) | 0.0% | - | - |
| 3 | MikeThelen | Early (77) | `DDEEEOT` | `E3 DEED` (23, lv `EOT`) | `E4 ODE` (20, lv `DEET`) | 2.3% | Small | 23:12 |
| 5 | MikeThelen | Early (69) | `EEOPRTV` | `10F VEE` (27, lv `OPRT`) | `F2 VOE` (22, lv `EPRT`) | 1.0% | Small | 19:55 |
| 7 | MikeThelen | Early (63) | `CKOPRTW` | `J8 P(A)W` (20, lv `CKORT`) | `C2 PROW` (29, lv `CKT`) | 5.8% | Medium | - |
| 9 | MikeThelen | Early (58) | `CDKMORT` | `H7 M(AXE)D` (15, lv `CKORT`) | `G1 ROM` (21, lv `CDKT`) | 1.4% | Small | 17:12 |
| 11 | MikeThelen | Early (53) | `CKORSTW` | `G1 WOK` (32, lv `CRST`) | `G1 TOWS` (33, lv `CKR`) | 2.7% | Small | 15:09 |
| 13 | MikeThelen | Middle (43) | `BCIORST` | `L4 BORIC` (45, lv `ST`) | `L2 STROBIC` (99) | 29.9% | Large | 13:06 |
| 15 | MikeThelen | Middle (34) | `AAHNSTT` | `F10 (V)AT` (6, lv `AHNST`) | `K3 NAH` (26, lv `ASTT`) | 13.9% | Large | - |
| 17 | MikeThelen | Middle (27) | `AAHNSST` | `E11 HA(T)` (24, lv `ANSST`) | `K3 NAH` (26, lv `ASST`) | 2.9% | Small | 8:36 |
| 19 | MikeThelen | Middle (22) | `ANRSSTU` | `(Pass)` (0, lv `ANRSSTU`) | `14F SANTURS` (71) | 21.7% | Large | - |
| 22 | MikeThelen | Middle (19) | `ANRSSTU` | `C11 ST(I)R` (4, lv `ANSU`) | `14I SU(N)TAN` (16, lv `RS`) | 14.0% | Large | 5:42 |
| 24 | MikeThelen | Middle (13) | `AEEHNSU` | `J1 (G)HEE` (32, lv `ANSU`) | `N10 HAUSEN` (47, lv `E`) | 4.7% | Medium | 5:01 |
| 26 | MikeThelen | EarlyPE (6) | `AENNOSU` | `5K N(O)` (4, lv `AENOSU`) | `N10 NOUS` (19, lv `AEN`) | 18.8% | Large | - |
| 28 | MikeThelen | EarlyPE (3) | `ADENOSU` | `14M OD` (8, lv `AENSU`) | `M2 DUO` (12, lv `AENS`) | 26.2% | Large | ⏱️ 1:46 |
| 30 | MikeThelen | Endgame (0) | `AEINSUU` | `B8 UNAI` (8) | `M1 SINE` (23) | +12 pts | Medium | ⏱️ 0:57 |
| 32 | MikeThelen | Endgame (0) | `ESU` | `O1 SUE(T)` (12) | `M1 SUE(R)` (19) | +7 pts | Small | - |

---

## High-Level Summary

MikeThelen lost to Joel Horn 384-386 in a 16-turn match featuring severe tactical inaccuracies and a mistake index of 8.7, corresponding to an estimated ELO of 1087. The player missed two available bingos and accumulated six large mistakes, failing to capitalize on board geometry and missing optimal pre-endgame conversions. Time trouble heavily degraded play quality down the stretch, culminating in sub-optimal endgame sequencing.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-scoring board openings and bingo extensions over conservative low-scoring placements, as missed opportunities like STROBIC cost massive equity.
2. Avoid passing or playing overly defensive single-tile or minimal hook plays in the pre-endgame phase when structural board control and spread preservation are required.
3. Manage the clock more efficiently during the midgame to prevent entering severe time trouble (under 3:00) where complex rack tracking and arithmetic errors compound.

## Clock & Time-Trouble Review

Clock management deteriorated significantly in the second half of the game. Time trouble (<= 3:00 left) directly contributed to severe inaccuracies on turns 28 and 30, where rushing under pressure led to suboptimal endgame routing.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ADEENTY` — Optimal):** Played `8D YENTA` (24) vs. Optimal `8D YENTA` (24). Played YENTA for 24 leaving DE, an optimal opening move with solid vowel-consonant balance.
- **Turn 3 (`DDEEEOT` — Small (2.3%, -4.6 eq) | Clock: 23:12):** Played `E3 DEED` (23) vs. Optimal `E4 ODE` (20). Played E3 DEED for 23 leaving EOT, incurring a small mistake by discarding better tile positioning options.
- **Turn 5 (`EEOPRTV` — Small (1.0%, -1.7 eq) | Clock: 19:55):** Played `10F VEE` (27) vs. Optimal `F2 VOE` (22). Played 10F VEE for 27 leaving OPRT, taking a small equity loss compared to F2 VOE.
- **Turn 7 (`CKOPRTW` — Medium (5.8%, -11.7 eq)):** Played `J8 P(A)W` (20) vs. Optimal `C2 PROW` (29). Played J8 PAW for 20, a medium mistake that missed the stronger C2 PROW line for 29 points.
- **Turn 9 (`CDKMORT` — Small (1.4%, -2.8 eq) | Clock: 17:12):** Played `H7 M(AXE)D` (15) vs. Optimal `G1 ROM` (21). Played H7 MAXED for 15, a small mistake that conceded unnecessary board control.
- **Turn 11 (`CKORSTW` — Small (2.7%, -5.2 eq) | Clock: 15:09):** Played `G1 WOK` (32) vs. Optimal `G1 TOWS` (33). Played G1 WOK for 32, a small inaccuracy compared to G1 TOWS.
- **Turn 13 (`BCIORST` — Large (29.9%, -52.2 eq) | Clock: 13:06):** Played `L4 BORIC` (45) vs. Optimal `L2 STROBIC` (99). Played L4 BORIC for 45, a large mistake that missed the bingo STROBIC at L2 for 99 points.
- **Turn 15 (`AAHNSTT` — Large (13.9%, -24.4 eq)):** Played `F10 (V)AT` (6) vs. Optimal `K3 NAH` (26). Played F10 VAT for 6, a large mistake abandoning normal scoring avenues for a negligible return.
- **Turn 17 (`AAHNSST` — Small (2.9%, -5.5 eq) | Clock: 8:36):** Played `E11 HA(T)` (24) vs. Optimal `K3 NAH` (26). Played E11 HAT for 24, a small mistake failing to execute the preferred K3 NAH placement.
- **Turn 19 (`ANRSSTU` — Large (21.7%, -29.3 eq)):** Played `(Pass)` (0) vs. Optimal `14F SANTURS` (71). Passed with ANRSSTU, a large mistake that completely missed the 71-point bingo SANTURS.
- **Turn 22 (`ANRSSTU` — Large (14.0%, -30.4 eq) | Clock: 5:42):** Played `C11 ST(I)R` (4) vs. Optimal `14I SU(N)TAN` (16). Played C11 STR for 4, a large mistake that wasted structural equity when and 16-point plays were available.
- **Turn 24 (`AEEHNSU` — Medium (4.7%, -25.3 eq) | Clock: 5:01):** Played `J1 (G)HEE` (32) vs. Optimal `N10 HAUSEN` (47). Played J1 GHEE for 32, a medium mistake that missed the N10 HAUSEN conversion.
- **Turn 26 (`AENNOSU` — Large (18.8%, -35.1 eq)):** Played `5K N(O)` (4) vs. Optimal `N10 NOUS` (19). Played 5K NO for 4, a large mistake yielding minimal value from a flexible AENNOSU rack.
- **Turn 28 (`ADENOSU` — Large (26.2%, -54.0 eq) | Clock: 1:46 (Time Trouble)):** Played `14M OD` (8) vs. Optimal `M2 DUO` (12). Played 14M OD for 8 under time trouble, a large mistake missing the higher-equity M2 DUO.
- **Turn 30 (`AEINSUU` — Medium (+12 pts) | Clock: 0:57 (Time Trouble)):** Played `B8 UNAI` (8) vs. Optimal `M1 SINE` (23). Played B8 UNAI for 8 in time trouble, a medium endgame inaccuracy losing 12 points of spread.
- **Turn 32 (`ESU` — Small (+7 pts)):** Played `O1 SUE(T)` (12) vs. Optimal `M1 SUE(R)` (19). Played O1 SUET for 12, a small endgame inaccuracy yielding 7 fewer points than the M1 SUER optimal.
