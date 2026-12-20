# Scrabble Game Analysis: Joey Mallick vs. Mike Thelen

- **Final Score:** Joey Mallick 339 – Mike Thelen 548
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 12 | 6 | 0.1% | 5/1/0 | 1.50 | 2050 | 4 |
| MAGPIE | MikeThelen | 12 | 7 | 0.3% | 2/0/0 | 0.40 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (82) | `AEHIRSW` | `9G WEARISH` (83) | ✅ Optimal | ✅ Optimal | 23:45 |
| 2 | Early (70) | `ADEJLNR` | `5K J(A)R` (20, lv `ADELN`) | ✅ Optimal (`6J JA(K)ER`, 34) | 🟡 Small: `6J JA(K)ER` (34, 1.6%) | 21:09 |
| 3 | Early (64) | `?ADELNO` | `1H bONDA(B)LE` (149) | ✅ Optimal (`1H uNDOA(B)LE`, 149) | ✅ Optimal | 17:40 |
| 4 | Early (54) | `AGIIORT` | `2G GIRO` (14, lv `AIT`) | 🟡 Small: `J3 TRAGI` (21, 0.4%) | 🟡 Suboptimal: `J3 TRAGI` (21, 0.2%) | 14:32 |
| 5 | Middle (48) | `AAEGIMT` | `J5 AM` (21, lv `AEGIT`) | 🟡 Small: `J4 GAM` (23, 0.4%) | 🟡 Small: `J4 GAM` (23, 1.3%) | 12:29 |
| 6 | Middle (43) | `AEGISTY` | `4D GASEITY` (82) | ✅ Optimal | ✅ Optimal | 12:03 |
| 7 | Middle (30) | `?ACDEIU` | `A12 AIDE` (26, lv `?CU`) | 🟡 Small: `11A D(E)CIdUAE` (70, 0.0%) | 🟡 Suboptimal: `11A d(E)CIDUAE` (70, 0.0%) | 9:26 |
| 8 | Middle (21) | `?CEFIOU` | `O6 FE(U)` (6, lv `?CIOU`) | 🟠 Medium: `B3 (P)OUF` (17, 0.0%) | ✅ Optimal (`B3 (P)OUF`, 17) | 7:23 |
| 9 | Middle (15) | `?CIOOTU` | `2A COT` (20, lv `?IOU`) | ✅ Optimal | ✅ Optimal | - |
| 10 | Middle (9) | `?GIOTTU` | `J8 T(R)OUTInG` (60) | 🟡 Small: `2L T(O)OT` (16, -0.0%) | ✅ Optimal (`7C GOT`, 17) | - |
| 11 | Endgame (0) | `DINNOSZ` | `15G ZIN(G)` (42, lv `DNOS`) | 🟡 Small: `15E DOZIN(G)` (51, +1 pts) | 🟡 Suboptimal: `15E ZONIN(G)` (48, +1 pts) | ⏱️ 1:10 |
| 12 | Endgame (0) | `DNOS` | `O10 NODS` (24) | ✅ Optimal | ✅ Optimal | - |

---

## High-Level Summary

Mike Thelen lost this game 339 to 548 against Joey Mallick despite converting multiple high-scoring plays, including a 149-point bingo. Macondo flagged 5 small mistakes and 1 medium mistake with a mistake index of 1.50, while MAGPIE recorded 2 small inaccuracies and a lower mistake index of 0.40. Critical conversion errors in the midgame and endgame left available scores on the board and failed to maximize board geometry.

## Key Mistake Patterns & Top Takeaways

1. Prioritize available high-scoring bingo lines like 11A d(E)CIDUAE over defensive low-scoring dumps when holding a blank and flexible letters in the midgame.
2. Monitor rack leaves closely in the pre-endgame phase to avoid dumping power tiles inefficiently for minimal returns.
3. Manage the clock effectively during late-phase rack evaluations to prevent precision losses under time pressure.

## Clock & Time-Trouble Review

Clock tracking shows adequate management through the early and middle phases, with remaining time dropping to 1:10 on turn 11. No explicit time-trouble penalties were recorded by the engines, though late-turn sub-optimal placements coincided with compressed time.

## Turn-by-Turn Coaching Notes

### Turn 1 (`AEHIRSW` — Early, Bag: 82 | Clock: 23:45)

- **Played:** `9G WEARISH` (83) — ✅ Optimal
- **Optimal:** `9G WEARISH` (83)
- **Coaching:** Both engines agree that 9G WEARISH is the optimal opening play, securing a strong 83-point score.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>9G WEARISH</code> (83) | Rack: <code>AEHIRSW</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 9G WEARISH](./boards/turn-01-9G-WEARISH.svg)

</details>

### Turn 2 (`ADEJLNR` — Early, Bag: 70 | Clock: 21:09)

- **Played:** `5K J(A)R` (20, lv `ADELN`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.6%, -3.5 eq)
- **Optimal:** `6J JA(K)ER` (34, lv `DLN`)
- **Coaching:** MAGPIE flags 5K J(A)R as a small inaccuracy losing 1.6% win equity compared to 6J JA(K)ER.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>6J JA(K)ER</code> (34) | Rack: <code>ADEJLNR</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: 6J JA(K)ER](./boards/turn-02-6J-JAKER.svg)

</details>

### Turn 3 (`?ADELNO` — Early, Bag: 64 | Clock: 17:40)

- **Played:** `1H bONDA(B)LE` (149) — ✅ Optimal
- **Optimal (Macondo):** `1H uNDOA(B)LE` (149)
- **Optimal (MAGPIE):** `1H bONDA(B)LE` (149)
- **Coaching:** Macondo prefers uNDOA(B)LE while MAGPIE accepts bONDA(B)LE equally, resulting in an identical 149-point score.

<details>
<summary>Boards on Turn 3 — Macondo: <code>1H uNDOA(B)LE</code> (149) | MAGPIE: <code>1H bONDA(B)LE</code> (149) | Rack: <code>?ADELNO</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

**Macondo Optimal:** `1H uNDOA(B)LE` (149)

![Turn 3 Board (Macondo): 1H uNDOA(B)LE](./boards/turn-03-1H-uNDOABLE.svg)

**MAGPIE Optimal:** `1H bONDA(B)LE` (149)

![Turn 3 Board (MAGPIE): 1H bONDA(B)LE](./boards/turn-03-1H-bONDABLE.svg)

</details>

### Turn 4 (`AGIIORT` — Early, Bag: 54 | Clock: 14:32)

- **Played:** `2G GIRO` (14, lv `AIT`) — Macondo: 🟡 Small (0.4%, -2.6 eq) | MAGPIE: 🟡 Suboptimal (0.2%, +0.8 eq)
- **Optimal:** `J3 TRAGI` (21, lv `IO`)
- **Coaching:** Both engines identify J3 TRAGI as a slightly better alternative to 2G GIRO, preserving a superior leave.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>J3 TRAGI</code> (21) | Rack: <code>AGIIORT</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: J3 TRAGI](./boards/turn-04-J3-TRAGI.svg)

</details>

### Turn 5 (`AAEGIMT` — Middle, Bag: 48 | Clock: 12:29)

- **Played:** `J5 AM` (21, lv `AEGIT`) — Macondo: 🟡 Small (0.4%, -3.8 eq) | MAGPIE: 🟡 Small (1.3%)
- **Optimal:** `J4 GAM` (23, lv `AEIT`)
- **Coaching:** J5 AM is rated as a small mistake by both engines, which prefer J4 GAM for better scoring and leave equity.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>J4 GAM</code> (23) | Rack: <code>AAEGIMT</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: J4 GAM](./boards/turn-05-J4-GAM.svg)

</details>

### Turn 6 (`AEGISTY` — Middle, Bag: 43 | Clock: 12:03)

- **Played:** `4D GASEITY` (82) — ✅ Optimal
- **Optimal:** `4D GASEITY` (82)
- **Coaching:** 4D GASEITY is unanimously evaluated as the optimal play, maximizing score and clearing the rack.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>4D GASEITY</code> (82) | Rack: <code>AEGISTY</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: 4D GASEITY](./boards/turn-06-4D-GASEITY.svg)

</details>

### Turn 7 (`?ACDEIU` — Middle, Bag: 30 | Clock: 9:26)

- **Played:** `A12 AIDE` (26, lv `?CU`) — Macondo: 🟡 Small (0.0%, -10.6 eq) | MAGPIE: 🟡 Suboptimal (0.0%)
- **Optimal (Macondo):** `11A D(E)CIdUAE` (70)
- **Optimal (MAGPIE):** `11A d(E)CIDUAE` (70)
- **Coaching:** Macondo and MAGPIE agree that playing A12 AIDE misses the available bingo 11A d(E)CIDUAE, incurring a notable equity loss.

<details>
<summary>Boards on Turn 7 — Macondo: <code>11A D(E)CIdUAE</code> (70) | MAGPIE: <code>11A d(E)CIDUAE</code> (70) | Rack: <code>?ACDEIU</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

**Macondo Optimal:** `11A D(E)CIdUAE` (70)

![Turn 7 Board (Macondo): 11A D(E)CIdUAE](./boards/turn-07-11A-DECIdUAE.svg)

**MAGPIE Optimal:** `11A d(E)CIDUAE` (70)

![Turn 7 Board (MAGPIE): 11A d(E)CIDUAE](./boards/turn-07-11A-dECIDUAE.svg)

</details>

### Turn 8 (`?CEFIOU` — Middle, Bag: 21 | Clock: 7:23)

- **Played:** `O6 FE(U)` (6, lv `?CIOU`) — Macondo: 🟠 Medium (0.0%, -18.8 eq) | MAGPIE: ✅ Optimal
- **Optimal:** `B3 (P)OUF` (17, lv `?CEI`)
- **Coaching:** Macondo flags O6 FE(U) as a medium mistake losing 18.8 equity, whereas MAGPIE rates it as optimal compared to B3 (P)OUF.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>B3 (P)OUF</code> (17) | Rack: <code>?CEFIOU</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: B3 (P)OUF](./boards/turn-08-B3-POUF.svg)

</details>

### Turn 9 (`?CIOOTU` — Middle, Bag: 15)

- **Played:** `2A COT` (20, lv `?IOU`) — ✅ Optimal
- **Optimal:** `2A COT` (20, lv `?IOU`)
- **Coaching:** Both engines agree that 2A COT is the correct choice to modulate the rack leave in the late phase.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>2A COT</code> (20) | Rack: <code>?CIOOTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: 2A COT](./boards/turn-09-2A-COT.svg)

</details>

### Turn 10 (`?GIOTTU` — Middle, Bag: 9)

- **Played:** `J8 T(R)OUTInG` (60) — Macondo: 🟡 Small (-0.0%, -4.7 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `2L T(O)OT` (16, lv `?GIU`)
- **Optimal (MAGPIE):** `7C GOT` (17, lv `?ITU`)
- **Coaching:** MAGPIE rates J8 T(R)OUTInG as optimal, while Macondo marks it as a small equity loss compared to 2L T(O)OT.

<details>
<summary>Boards on Turn 10 — Macondo: <code>2L T(O)OT</code> (16) | MAGPIE: <code>7C GOT</code> (17) | Rack: <code>?GIOTTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `2L T(O)OT` (16)

![Turn 10 Board (Macondo): 2L T(O)OT](./boards/turn-10-2L-TOOT.svg)

**MAGPIE Optimal:** `7C GOT` (17)

![Turn 10 Board (MAGPIE): 7C GOT](./boards/turn-10-7C-GOT.svg)

</details>

### Turn 11 (`DINNOSZ` — Endgame, Bag: 0 | Clock: ⏱️ 1:10)

- **Played:** `15G ZIN(G)` (42, lv `DNOS`) — Macondo: 🟡 Small (+1 pts) | MAGPIE: 🟡 Suboptimal (+1 pts, -1.0 eq)
- **Optimal (Macondo):** `15E DOZIN(G)` (51)
- **Optimal (MAGPIE):** `15E ZONIN(G)` (48, lv `DS`)
- **Coaching:** In time trouble with 1:10 remaining, 15G ZIN(G) is marked as suboptimal by both engines, which prefer 15E DOZIN(G) or 15E ZONIN(G).

<details>
<summary>Boards on Turn 11 — Macondo: <code>15E DOZIN(G)</code> (51) | MAGPIE: <code>15E ZONIN(G)</code> (48) | Rack: <code>DINNOSZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `15E DOZIN(G)` (51)

![Turn 11 Board (Macondo): 15E DOZIN(G)](./boards/turn-11-15E-DOZING.svg)

**MAGPIE Optimal:** `15E ZONIN(G)` (48)

![Turn 11 Board (MAGPIE): 15E ZONIN(G)](./boards/turn-11-15E-ZONING.svg)

</details>

### Turn 12 (`DNOS` — Endgame, Bag: 0)

- **Played:** `O10 NODS` (24) — ✅ Optimal
- **Optimal:** `O10 NODS` (24)
- **Coaching:** Both engines confirm O10 NODS is the optimal endgame closure.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>O10 NODS</code> (24) | Rack: <code>DNOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: O10 NODS](./boards/turn-12-O10-NODS.svg)

</details>
