# Scrabble Game Analysis: Mike Thelen vs. Joel Horn

- **Final Score:** Mike Thelen 284 – Joel Horn 386
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 16 | 1 | 10.4% | 4/1/10 | 11.30 | 762 | 2 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ADEENTY` | `8D YENTA` (24, lv `DE`) | `8D YENTA` (24, lv `DE`) | 0.0% | - | - |
| 3 | MikeThelen | Early (77) | `DDEEEOT` | `E3 DEED` (23, lv `EOT`) | `E4 ODE` (20, lv `DEET`) | 0.6% | Small | 23:12 |
| 5 | MikeThelen | Early (69) | `EEOPRTV` | `10F VEE` (27, lv `OPRT`) | `F2 VOE` (22, lv `EPRT`) | 1.3% | Small | 19:55 |
| 7 | MikeThelen | Early (63) | `CKOPRTW` | `J8 P(A)W` (20, lv `CKORT`) | `C3 COWP` (39, lv `KRT`) | 9.2% | Large | - |
| 9 | MikeThelen | Early (58) | `CDKMORT` | `H7 M(AXE)D` (15, lv `CKORT`) | `G3 MORT` (25, lv `CDK`) | 4.8% | Medium | 17:12 |
| 11 | MikeThelen | Early (53) | `CKORSTW` | `G1 WOK` (32, lv `CRST`) | `G3 KOW` (35, lv `CRST`) | 7.1% | Large | 15:09 |
| 13 | MikeThelen | Middle (43) | `BCIORST` | `L4 BORIC` (45, lv `ST`) | `L2 STROBIC` (99) | 21.3% | Large | 13:06 |
| 15 | MikeThelen | Middle (34) | `AAHNSTT` | `F10 (V)AT` (6, lv `AHNST`) | `K3 HAT` (20, lv `ANST`) | 14.6% | Large | - |
| 17 | MikeThelen | Middle (27) | `AAHNSST` | `E11 HA(T)` (24, lv `ANSST`) | `M7 NAH` (32, lv `ASST`) | 2.9% | Small | 8:36 |
| 19 | MikeThelen | Middle (22) | `ANRSSTU` | `(Pass)` (0, lv `ANRSSTU`) | `14F SANTURS` (71) | 31.2% | Large | - |
| 22 | MikeThelen | Middle (19) | `ANRSSTU` | `C11 ST(I)R` (4, lv `ANSU`) | `14I SA(N)TUR` (16, lv `NS`) | 13.8% | Large | 5:42 |
| 24 | MikeThelen | Middle (13) | `AEEHNSU` | `J1 (G)HEE` (32, lv `ANSU`) | `N10 HAUNS` (45, lv `EE`) | 7.4% | Large | 5:01 |
| 26 | MikeThelen | EarlyPE (6) | `AENNOSU` | `5K N(O)` (4, lv `AENOSU`) | `N10 NOUS` (19, lv `AEN`) | 20.1% | Large | - |
| 28 | MikeThelen | EarlyPE (3) | `ADENOSU` | `14M OD` (8, lv `AENSU`) | `8J (PICE)NE` (30, lv `ADOSU`) | 10.7% | Large | ⏱️ 1:46 |
| 30 | MikeThelen | Endgame (0) | `AEINSUU` | `B8 UNAI` (8) | `8J (PICE)NE` (30) | +18 pts | Large | ⏱️ 0:57 |
| 32 | MikeThelen | Endgame (0) | `ESU` | `O1 SUE(T)` (12) | `M1 SUE(R)` (19) | +7 pts | Small | - |

---

## High-Level Summary

MikeThelen lost 284-386 to Joel Horn in a CSW24 match characterized by severe tactical inaccuracy. With 10 large mistakes, 1 optimal move, and an estimated ELO of 762, the player suffered from continuous sub-optimal tile choices and missed heavy scoring windows. Major turning points included failing to capitalize on open board geometry in the middle game and missing major bingo extensions.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-equity board openings and power tile usage; missed opportunities like COWP on turn 7 and STROBIC on turn 13 severely depressed win equity.
2. Avoid passive plays or passing when holding clean bingo anagrams, such as passing with ANRSSTU on turn 19 when SANTURS was available.
3. Manage the clock more effectively in the late game to prevent compounding unforced errors during time trouble phases.

## Clock & Time-Trouble Review

Clock tracking shows significant time consumption in the early and middle phases, leading directly into severe time trouble (under 3:00) by turn 28. Sub-optimal endgame plays on turns 28 and 30 coincided with this acute time pressure.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ADEENTY` — Optimal):** Played `8D YENTA` (24) vs. Optimal `8D YENTA` (24). Played 8D YENTA for 24 points, establishing a standard balanced early leave of DE.
- **Turn 3 (`DDEEEOT` — Small (0.6%, -1.5 eq) | Clock: 23:12):** Played `E3 DEED` (23) vs. Optimal `E4 ODE` (20). Played E3 DEED for 23 points, committing a small mistake by retaining EOT instead of the slightly more flexible DEET leave.
- **Turn 5 (`EEOPRTV` — Small (1.3%, -2.7 eq) | Clock: 19:55):** Played `10F VEE` (27) vs. Optimal `F2 VOE` (22). Played 10F VEE for 27 points, a small inaccuracy compared to VOE which left a more versatile OPRT combination.
- **Turn 7 (`CKOPRTW` — Large (9.2%, -19.1 eq)):** Played `J8 P(A)W` (20) vs. Optimal `C3 COWP` (39). Played J8 PAW for 20 points, missing the much stronger C3 COWP for 39 points which maintained superior board control and scoring.
- **Turn 9 (`CDKMORT` — Medium (4.8%, -9.6 eq) | Clock: 17:12):** Played `H7 M(AXE)D` (15) vs. Optimal `G3 MORT` (25). Played H7 MAXED for 15 points, registering a medium mistake by failing to contest or maximize open lines with G3 MORT.
- **Turn 11 (`CKORSTW` — Large (7.1%, -13.7 eq) | Clock: 15:09):** Played `G1 WOK` (32) vs. Optimal `G3 KOW` (35). Played G1 WOK for 32 points, a large mistake leaving behind superior equities compared to playing G3 KOW for 35 points.
- **Turn 13 (`BCIORST` — Large (21.3%, -39.2 eq) | Clock: 13:06):** Played `L4 BORIC` (45) vs. Optimal `L2 STROBIC` (99). Played L4 BORIC for 45 points, missing a massive 99-point STROBIC bingo that completely altered the win probability.
- **Turn 15 (`AAHNSTT` — Large (14.6%, -25.9 eq)):** Played `F10 (V)AT` (6) vs. Optimal `K3 HAT` (20). Played F10 VAT for 6 points, a large error that wasted the AAHNSTT rack instead of contesting with HAT or NAT.
- **Turn 17 (`AAHNSST` — Small (2.9%, -5.6 eq) | Clock: 8:36):** Played `E11 HA(T)` (24) vs. Optimal `M7 NAH` (32). Played E11 HAT for 24 points, a small inaccuracy that lagged behind the optimal M7 NAH line.
- **Turn 19 (`ANRSSTU` — Large (31.2%, -52.2 eq)):** Played `(Pass)` (0) vs. Optimal `14F SANTURS` (71). Passed on ANRSSTU, incurring a massive penalty by missing the 71-point SANTURS bingo on the board.
- **Turn 22 (`ANRSSTU` — Large (13.8%, -34.4 eq) | Clock: 5:42):** Played `C11 ST(I)R` (4) vs. Optimal `14I SA(N)TUR` (16). Played C11 STIR for 4 points, a large error failing to utilize the remaining tiles efficiently relative to SA(N)TUR.
- **Turn 24 (`AEEHNSU` — Large (7.4%, -25.6 eq) | Clock: 5:01):** Played `J1 (G)HEE` (32) vs. Optimal `N10 HAUNS` (45). Played J1 GHEE for 32 points, missing the higher-scoring N10 HAUNS line for 45 points.
- **Turn 26 (`AENNOSU` — Large (20.1%, -38.9 eq)):** Played `5K N(O)` (4) vs. Optimal `N10 NOUS` (19). Played 5K NO for 4 points, a large mistake that failed to contest proper endgame territory like N10 NOUS.
- **Turn 28 (`ADENOSU` — Large (10.7%, -29.1 eq) | Clock: 1:46 (Time Trouble)):** Played `14M OD` (8) vs. Optimal `8J (PICE)NE` (30). Played 14M OD for 8 points under time trouble (1:46 left), missing out on defensive PICENSE placement.
- **Turn 30 (`AEINSUU` — Large (+18 pts) | Clock: 0:57 (Time Trouble)):** Played `B8 UNAI` (8) vs. Optimal `8J (PICE)NE` (30). Played B8 UNAI for 8 points during time trouble (0:57 left), conceding substantial spread in the endgame.
- **Turn 32 (`ESU` — Small (+7 pts)):** Played `O1 SUE(T)` (12) vs. Optimal `M1 SUE(R)` (19). Played O1 SUET for 12 points, a minor endgame inaccuracy yielding slightly less than the optimal M1 SUER line.
