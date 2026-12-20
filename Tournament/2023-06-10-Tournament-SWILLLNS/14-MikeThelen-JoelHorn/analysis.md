# Scrabble Game Analysis: Mike Thelen vs. Joel Horn

- **Final Score:** Mike Thelen 284 – Joel Horn 386
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 16 | 1 | 10.4% | 6/3/6 | 8.70 | 1087 | 2 |
| MAGPIE | MikeThelen | 16 | 2 | 7.3% | 1/4/5 | 7.20 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `ADEENTY` | `8D YENTA` (24, lv `DE`) | ✅ Optimal | ✅ Optimal (`8D YEANED`, 28) | - |
| 2 | Early (77) | `DDEEEOT` | `E3 DEED` (23, lv `EOT`) | 🟡 Small: `E4 ODE` (20, 2.3%) | ✅ Optimal | 23:12 |
| 3 | Early (69) | `EEOPRTV` | `10F VEE` (27, lv `OPRT`) | 🟡 Small: `F2 VOE` (22, 1.0%) | 🟡 Suboptimal: `7H VOE` (20, 0.5%) | 19:55 |
| 4 | Early (63) | `CKOPRTW` | `J8 P(A)W` (20, lv `CKORT`) | 🟠 Medium: `C2 PROW` (29, 5.8%) | 🟠 Medium: `C3 WORT` (26, 6.1%) | - |
| 5 | Early (58) | `CDKMORT` | `H7 M(AXE)D` (15, lv `CKORT`) | 🟡 Small: `G1 ROM` (21, 1.4%) | 🟡 Suboptimal: `G1 ROM` (21, 0.3%) | 17:12 |
| 6 | Early (53) | `CKORSTW` | `G1 WOK` (32, lv `CRST`) | 🟡 Small: `G1 TOWS` (33, 2.7%) | 🟠 Medium: `G1 TOWS` (33, 3.6%) | 15:09 |
| 7 | Middle (43) | `BCIORST` | `L4 BORIC` (45, lv `ST`) | ❌ Large: `L2 STROBIC` (99, 29.9%) | ❌ Large: `L2 STROBIC` (99, 24.0%) | 13:06 |
| 8 | Middle (34) | `AAHNSTT` | `F10 (V)AT` (6, lv `AHNST`) | ❌ Large: `K3 NAH` (26, 13.9%) | ❌ Large: `K3 NAH` (26, 15.1%) | - |
| 9 | Middle (27) | `AAHNSST` | `E11 HA(T)` (24, lv `ANSST`) | 🟡 Small: `K3 NAH` (26, 2.9%) | 🟡 Small: `K4 AH` (24, 1.4%) | 8:36 |
| 10 | Middle (22) | `ANRSSTU` | `(Pass)` (0, lv `ANRSSTU`) | ❌ Large: `14F SANTURS` (71, 21.7%) | ❌ Large: `14I SU(N)TAN` (16, 14.6%) | - |
| 11 | Middle (19) | `ANRSSTU` | `C11 ST(I)R` (4, lv `ANSU`) | ❌ Large: `14I SU(N)TAN` (16, 14.0%) | 🟠 Medium: `N10 HAUSEN` (47, 6.5%) | 5:42 |
| 12 | Middle (13) | `AEEHNSU` | `J1 (G)HEE` (32, lv `ANSU`) | 🟠 Medium: `N10 HAUSEN` (47, 4.7%) | ❌ Large: `B7 USNEA` (9, 16.7%) | 5:01 |
| 13 | EarlyPE (6) | `AENNOSU` | `5K N(O)` (4, lv `AENOSU`) | ❌ Large: `N10 NOUS` (19, 18.8%) | 🟠 Medium: `10L O(U)D` (8, 3.5%) | - |
| 14 | EarlyPE (3) | `ADENOSU` | `14M OD` (8, lv `AENSU`) | ❌ Large: `M2 DUO` (12, 26.2%) | 🟡 Suboptimal: `M1 SINE` (23, +12 pts) | ⏱️ 1:46 |
| 15 | Endgame (0) | `AEINSUU` | `B8 UNAI` (8) | 🟠 Medium: `M1 SINE` (23, +12 pts) | 🟡 Suboptimal: `M1 SUE(R)` (19, +7 pts) | ⏱️ 0:57 |
| 16 | Endgame (0) | `ESU` | `O1 SUE(T)` (12) | 🟡 Small: `M1 SUE(R)` (19, +7 pts) | - | - |

---

## High-Level Summary

Mike Thelen lost to Joel Horn 284-386 in a game characterized by numerous heavy inaccuracies and severe endgame inefficiency. Macondo flagged 6 large mistakes with an 8.70 mistake index, while MAGPIE recorded 5 large errors, reflecting a significant disparity in board vision and tactical execution. The match turned decisively when the player missed a massive conversion on turn 7 and subsequently failed to capitalize on pre-endgame board control.

## Key Mistake Patterns & Top Takeaways

1. Prioritize deep tactical searches over defensive low-scoring plays when major scoring avenues like L2 STROBIC are available on the board.
2. Manage the clock effectively to avoid scrambling in the pre-endgame, where passing and dumping individual tiles severely damages win equity.
3. Monitor rack balance and eliminate structural flaws early to maintain bingo connectivity instead of accumulating dead vowels and duplicates.

## Clock & Time-Trouble Review

Clock management deteriorated severely in the latter half of the game, dropping into time trouble below three minutes by turn 14. This time pressure directly contributed to sub-optimal tile dumps and imprecise endgame valuations.

## Turn-by-Turn Coaching Notes

### Turn 1 (`ADEENTY` — Early, Bag: 86)

- **Played:** `8D YENTA` (24, lv `DE`) — ✅ Optimal
- **Optimal (Macondo):** `8D YENTA` (24, lv `DE`)
- **Optimal (MAGPIE):** `8D YEANED` (28, lv `T`)
- **Coaching:** Played 8D YENTA for 24 points leaving DE, which Macondo ranks as optimal while MAGPIE prefers 8D YEANED for 28 points.

<details>
<summary>Boards on Turn 1 — Macondo: <code>8D YENTA</code> (24) | MAGPIE: <code>8D YEANED</code> (28) | Rack: <code>ADEENTY</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

**Macondo Optimal:** `8D YENTA` (24)

![Turn 1 Board (Macondo): 8D YENTA](./boards/turn-01-8D-YENTA.svg)

**MAGPIE Optimal:** `8D YEANED` (28)

![Turn 1 Board (MAGPIE): 8D YEANED](./boards/turn-01-8D-YEANED.svg)

</details>

### Turn 2 (`DDEEEOT` — Early, Bag: 77 | Clock: 23:12)

- **Played:** `E3 DEED` (23, lv `EOT`) — Macondo: 🟡 Small (2.3%, -4.6 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `E4 ODE` (20, lv `DEET`)
- **Optimal (MAGPIE):** `E3 DEED` (23, lv `EOT`)
- **Coaching:** Played E3 DEED for 23 points leaving EOT with 23:12 remaining; MAGPIE considers this optimal while Macondo flags it as a small mistake losing 2.3% win equity.

<details>
<summary>Boards on Turn 2 — Macondo: <code>E4 ODE</code> (20) | MAGPIE: <code>E3 DEED</code> (23) | Rack: <code>DDEEEOT</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `E4 ODE` (20)

![Turn 2 Board (Macondo): E4 ODE](./boards/turn-02-E4-ODE.svg)

**MAGPIE Optimal:** `E3 DEED` (23)

![Turn 2 Board (MAGPIE): E3 DEED](./boards/turn-02-E3-DEED.svg)

</details>

### Turn 3 (`EEOPRTV` — Early, Bag: 69 | Clock: 19:55)

- **Played:** `10F VEE` (27, lv `OPRT`) — Macondo: 🟡 Small (1.0%, -1.7 eq) | MAGPIE: 🟡 Suboptimal (0.5%, -1.2 eq)
- **Optimal (Macondo):** `F2 VOE` (22, lv `EPRT`)
- **Optimal (MAGPIE):** `7H VOE` (20, lv `EPRT`)
- **Coaching:** Played 10F VEE for 27 points leaving OPRT with 19:55 remaining, representing a minor sub-optimal deviation from VOE placements.

<details>
<summary>Boards on Turn 3 — Macondo: <code>F2 VOE</code> (22) | MAGPIE: <code>7H VOE</code> (20) | Rack: <code>EEOPRTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

**Macondo Optimal:** `F2 VOE` (22)

![Turn 3 Board (Macondo): F2 VOE](./boards/turn-03-F2-VOE.svg)

**MAGPIE Optimal:** `7H VOE` (20)

![Turn 3 Board (MAGPIE): 7H VOE](./boards/turn-03-7H-VOE.svg)

</details>

### Turn 4 (`CKOPRTW` — Early, Bag: 63)

- **Played:** `J8 P(A)W` (20, lv `CKORT`) — Macondo: 🟠 Medium (5.8%, -11.7 eq) | MAGPIE: 🟠 Medium (6.1%)
- **Optimal (Macondo):** `C2 PROW` (29, lv `CKT`)
- **Optimal (MAGPIE):** `C3 WORT` (26, lv `CKP`)
- **Coaching:** Played J8 P(A)W for 20 points leaving CKORT with 5.8% to 6.1% equity loss across engines, missing superior C2 or C3 scoring lines.

<details>
<summary>Boards on Turn 4 — Macondo: <code>C2 PROW</code> (29) | MAGPIE: <code>C3 WORT</code> (26) | Rack: <code>CKOPRTW</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Macondo Optimal:** `C2 PROW` (29)

![Turn 4 Board (Macondo): C2 PROW](./boards/turn-04-C2-PROW.svg)

**MAGPIE Optimal:** `C3 WORT` (26)

![Turn 4 Board (MAGPIE): C3 WORT](./boards/turn-04-C3-WORT.svg)

</details>

### Turn 5 (`CDKMORT` — Early, Bag: 58 | Clock: 17:12)

- **Played:** `H7 M(AXE)D` (15, lv `CKORT`) — Macondo: 🟡 Small (1.4%, -2.8 eq) | MAGPIE: 🟡 Suboptimal (0.3%, -0.9 eq)
- **Optimal:** `G1 ROM` (21, lv `CDKT`)
- **Coaching:** Played H7 M(AXE)D for 15 points leaving CKORT with 17:12 remaining, agreeing with the engine preference for G1 ROM.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>G1 ROM</code> (21) | Rack: <code>CDKMORT</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: G1 ROM](./boards/turn-05-G1-ROM.svg)

</details>

### Turn 6 (`CKORSTW` — Early, Bag: 53 | Clock: 15:09)

- **Played:** `G1 WOK` (32, lv `CRST`) — Macondo: 🟡 Small (2.7%, -5.2 eq) | MAGPIE: 🟠 Medium (3.6%, -7.3 eq)
- **Optimal:** `G1 TOWS` (33, lv `CKR`)
- **Coaching:** Played G1 WOK for 32 points leaving CRST with 15:09 remaining, missing the slightly higher-scoring G1 TOWS.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>G1 TOWS</code> (33) | Rack: <code>CKORSTW</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: G1 TOWS](./boards/turn-06-G1-TOWS.svg)

</details>

### Turn 7 (`BCIORST` — Middle, Bag: 43 | Clock: 13:06)

- **Played:** `L4 BORIC` (45, lv `ST`) — Macondo: ❌ Large (29.9%, -52.2 eq) | MAGPIE: ❌ Large (24.0%, -45.9 eq)
- **Optimal:** `L2 STROBIC` (99)
- **Coaching:** Played L4 BORIC for 45 points leaving ST with 13:06 remaining, marking a massive 24.0% to 29.9% large mistake by missing the 99-point L2 STROBIC.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>L2 STROBIC</code> (99) | Rack: <code>BCIORST</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: L2 STROBIC](./boards/turn-07-L2-STROBIC.svg)

</details>

### Turn 8 (`AAHNSTT` — Middle, Bag: 34)

- **Played:** `F10 (V)AT` (6, lv `AHNST`) — Macondo: ❌ Large (13.9%, -24.4 eq) | MAGPIE: ❌ Large (15.1%)
- **Optimal:** `K3 NAH` (26, lv `ASTT`)
- **Coaching:** Played F10 (V)AT for 6 points leaving AHNST, incurring a severe 13.9% to 15.1% large equity loss by failing to find K3 NAH.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>K3 NAH</code> (26) | Rack: <code>AAHNSTT</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: K3 NAH](./boards/turn-08-K3-NAH.svg)

</details>

### Turn 9 (`AAHNSST` — Middle, Bag: 27 | Clock: 8:36)

- **Played:** `E11 HA(T)` (24, lv `ANSST`) — Macondo: 🟡 Small (2.9%, -5.5 eq) | MAGPIE: 🟡 Small (1.4%)
- **Optimal (Macondo):** `K3 NAH` (26, lv `ASST`)
- **Optimal (MAGPIE):** `K4 AH` (24, lv `ANSST`)
- **Coaching:** Played E11 HA(T) for 24 points leaving ANSST with 8:36 remaining, representing a small loss compared to K3 NAH or K4 AH.

<details>
<summary>Boards on Turn 9 — Macondo: <code>K3 NAH</code> (26) | MAGPIE: <code>K4 AH</code> (24) | Rack: <code>AAHNSST</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `K3 NAH` (26)

![Turn 9 Board (Macondo): K3 NAH](./boards/turn-09-K3-NAH.svg)

**MAGPIE Optimal:** `K4 AH` (24)

![Turn 9 Board (MAGPIE): K4 AH](./boards/turn-09-K4-AH.svg)

</details>

### Turn 10 (`ANRSSTU` — Middle, Bag: 22)

- **Played:** `(Pass)` (0, lv `ANRSSTU`) — Macondo: ❌ Large (21.7%, -29.3 eq) | MAGPIE: ❌ Large (14.6%)
- **Optimal (Macondo):** `14F SANTURS` (71)
- **Optimal (MAGPIE):** `14I SU(N)TAN` (16, lv `RS`)
- **Coaching:** Played (Pass) for 0 points leaving ANRSSTU, a large mistake missing high-scoring bingos like 14F SANTURS or C11 ST(I)R.

<details>
<summary>Boards on Turn 10 — Macondo: <code>14F SANTURS</code> (71) | MAGPIE: <code>14I SU(N)TAN</code> (16) | Rack: <code>ANRSSTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `14F SANTURS` (71)

![Turn 10 Board (Macondo): 14F SANTURS](./boards/turn-10-14F-SANTURS.svg)

**MAGPIE Optimal:** `14I SU(N)TAN` (16)

![Turn 10 Board (MAGPIE): 14I SU(N)TAN](./boards/turn-10-14I-SUNTAN.svg)

</details>

### Turn 11 (`ANRSSTU` — Middle, Bag: 19 | Clock: 5:42)

- **Played:** `C11 ST(I)R` (4, lv `ANSU`) — Macondo: ❌ Large (14.0%, -30.4 eq) | MAGPIE: 🟠 Medium (6.5%)
- **Optimal (Macondo):** `14I SU(N)TAN` (16, lv `RS`)
- **Optimal (MAGPIE):** `N10 HAUSEN` (47, lv `E`)
- **Coaching:** Played C11 ST(I)R for 4 points leaving ANSU with 5:42 remaining, compounding previous errors with a large equity loss.

<details>
<summary>Boards on Turn 11 — Macondo: <code>14I SU(N)TAN</code> (16) | MAGPIE: <code>N10 HAUSEN</code> (47) | Rack: <code>ANRSSTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `14I SU(N)TAN` (16)

![Turn 11 Board (Macondo): 14I SU(N)TAN](./boards/turn-11-14I-SUNTAN.svg)

**MAGPIE Optimal:** `N10 HAUSEN` (47)

![Turn 11 Board (MAGPIE): N10 HAUSEN](./boards/turn-11-N10-HAUSEN.svg)

</details>

### Turn 12 (`AEEHNSU` — Middle, Bag: 13 | Clock: 5:01)

- **Played:** `J1 (G)HEE` (32, lv `ANSU`) — Macondo: 🟠 Medium (4.7%, -25.3 eq) | MAGPIE: ❌ Large (16.7%)
- **Optimal (Macondo):** `N10 HAUSEN` (47, lv `E`)
- **Optimal (MAGPIE):** `B7 USNEA` (9, lv `NO`)
- **Coaching:** Played J1 (G)HEE for 32 points leaving ANSU with 5:01 remaining, missing the stronger N10 HAUSEN.

<details>
<summary>Boards on Turn 12 — Macondo: <code>N10 HAUSEN</code> (47) | MAGPIE: <code>B7 USNEA</code> (9) | Rack: <code>AEEHNSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

**Macondo Optimal:** `N10 HAUSEN` (47)

![Turn 12 Board (Macondo): N10 HAUSEN](./boards/turn-12-N10-HAUSEN.svg)

**MAGPIE Optimal:** `B7 USNEA` (9)

![Turn 12 Board (MAGPIE): B7 USNEA](./boards/turn-12-B7-USNEA.svg)

</details>

### Turn 13 (`AENNOSU` — EarlyPE, Bag: 6)

- **Played:** `5K N(O)` (4, lv `AENOSU`) — Macondo: ❌ Large (18.8%, -35.1 eq) | MAGPIE: 🟠 Medium (3.5%)
- **Optimal (Macondo):** `N10 NOUS` (19, lv `AEN`)
- **Optimal (MAGPIE):** `10L O(U)D` (8, lv `AENSU`)
- **Coaching:** Played 5K N(O) for 4 points leaving AENOSU in the early pre-endgame, resulting in a large mistake loss.

<details>
<summary>Boards on Turn 13 — Macondo: <code>N10 NOUS</code> (19) | MAGPIE: <code>10L O(U)D</code> (8) | Rack: <code>AENNOSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

**Macondo Optimal:** `N10 NOUS` (19)

![Turn 13 Board (Macondo): N10 NOUS](./boards/turn-13-N10-NOUS.svg)

**MAGPIE Optimal:** `10L O(U)D` (8)

![Turn 13 Board (MAGPIE): 10L O(U)D](./boards/turn-13-10L-OUD.svg)

</details>

### Turn 14 (`ADENOSU` — EarlyPE, Bag: 3 | Clock: ⏱️ 1:46)

- **Played:** `14M OD` (8, lv `AENSU`) — Macondo: ❌ Large (26.2%, -54.0 eq) | MAGPIE: 🟡 Suboptimal (+12 pts, -12.0 eq)
- **Optimal (Macondo):** `M2 DUO` (12, lv `AENS`)
- **Optimal (MAGPIE):** `M1 SINE` (23, lv `AUU`)
- **Coaching:** Played 14M OD for 8 points leaving AENSU with ⏱️ 1:46 remaining, entering time trouble and missing optimal pre-endgame conversions.

<details>
<summary>Boards on Turn 14 — Macondo: <code>M2 DUO</code> (12) | MAGPIE: <code>M1 SINE</code> (23) | Rack: <code>ADENOSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

**Macondo Optimal:** `M2 DUO` (12)

![Turn 14 Board (Macondo): M2 DUO](./boards/turn-14-M2-DUO.svg)

**MAGPIE Optimal:** `M1 SINE` (23)

![Turn 14 Board (MAGPIE): M1 SINE](./boards/turn-14-M1-SINE.svg)

</details>

### Turn 15 (`AEINSUU` — Endgame, Bag: 0 | Clock: ⏱️ 0:57)

- **Played:** `B8 UNAI` (8) — Macondo: 🟠 Medium (+12 pts) | MAGPIE: 🟡 Suboptimal (+7 pts, -7.0 eq)
- **Optimal (Macondo):** `M1 SINE` (23)
- **Optimal (MAGPIE):** `M1 SUE(R)` (19)
- **Coaching:** Played B8 UNAI for 8 points leaving empty rack with ⏱️ 0:57 remaining under severe time pressure, missing M1 SINE.

<details>
<summary>Boards on Turn 15 — Macondo: <code>M1 SINE</code> (23) | MAGPIE: <code>M1 SUE(R)</code> (19) | Rack: <code>AEINSUU</code></summary>

[Shareable position (no moves shown)](./boards/turn-15-position.svg)

**Macondo Optimal:** `M1 SINE` (23)

![Turn 15 Board (Macondo): M1 SINE](./boards/turn-15-M1-SINE.svg)

**MAGPIE Optimal:** `M1 SUE(R)` (19)

![Turn 15 Board (MAGPIE): M1 SUE(R)](./boards/turn-15-M1-SUER.svg)

</details>

### Turn 16 (`ESU` — Endgame, Bag: 0)

- **Played:** `O1 SUE(T)` (12) — 🟡 Small (+7 pts)
- **Optimal:** `M1 SUE(R)` (19)
- **Coaching:** Played O1 SUE(T) for 12 points leaving empty rack as a small endgame adjustment.

<details>
<summary>Board on Turn 16 — Optimal (Macondo): <code>M1 SUE(R)</code> (19) | Rack: <code>ESU</code></summary>

[Shareable position (no moves shown)](./boards/turn-16-position.svg)

![Turn 16 Board: M1 SUE(R)](./boards/turn-16-M1-SUER.svg)

</details>
