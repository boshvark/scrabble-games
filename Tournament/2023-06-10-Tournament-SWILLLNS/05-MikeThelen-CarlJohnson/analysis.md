# Scrabble Game Analysis: Mike Thelen vs. Carl Johnson

- **Final Score:** Mike Thelen 364 – Carl Johnson 431
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 14 | 6 | 3.9% | 2/3/3 | 4.90 | 1562 | 1 |
| MAGPIE | MikeThelen | 14 | 5 | 4.3% | 1/2/4 | 5.20 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `CDEERVZ` | `8G ZED` (26, lv `CERV`) | ✅ Optimal | 🟡 Suboptimal: `8G REZ` (24, 0.4%) | 24:02 |
| 2 | Early (79) | `ACEIRRV` | `9F VAR` (21, lv `CEIR`) | 🟡 Small: `9D VICAR` (25, 0.6%) | 🟡 Small: `G7 C(Z)AR` (19, 0.7%) | 22:47 |
| 3 | Early (69) | `BCEIORX` | `G8 (ZA)X` (19, lv `BCEIOR`) | 🟠 Medium: `J4 BOX(HAUL)` (35, 6.2%) | ❌ Large: `J4 BOX(HAUL)` (35, 8.0%) | - |
| 4 | Early (63) | `BCEIOPR` | `4L PROB` (32, lv `CEI`) | ✅ Optimal | ✅ Optimal | 15:15 |
| 5 | Early (56) | `CEEIINR` | `F9 (V)EIN` (20, lv `CEIR`) | 🟠 Medium: `5E REC(L)INE` (36, 5.0%) | 🟠 Medium: `5E REC(L)INE` (36, 6.0%) | 13:05 |
| 6 | Middle (48) | `CEEIIRS` | `12B EIRE(N)ICS` (76) | ✅ Optimal | ✅ Optimal | 12:06 |
| 7 | Middle (37) | `BEEKRSS` | `(Pass)` (0, lv `BEEKRSS`) | ❌ Large: `E10 SK(E)E` (38, 18.9%) | ❌ Large: `E10 SK(E)E` (38, 18.4%) | 10:25 |
| 8 | Middle (34) | `BEEKRSS` | `E10 SK(E)E` (38, lv `BERS`) | ✅ Optimal | ✅ Optimal | - |
| 9 | Middle (24) | `BDEEORS` | `L8 BORED` (37, lv `ES`) | ✅ Optimal | ✅ Optimal | 7:19 |
| 10 | Middle (16) | `DEFISUY` | `15K (D)EIFY` (39, lv `DSU`) | ✅ Optimal | ❌ Large: `14J F(E)UED` (34, 9.5%) | - |
| 11 | Middle (9) | `AADEOSU` | `J13 AD` (16, lv `AEOSU`) | 🟠 Medium: `14C SODA` (25, 4.4%) | 🟠 Medium: `14E SUA(V)E` (19, 5.3%) | 4:10 |
| 12 | EarlyPE (4) | `AEOORSU` | `7H (F)O(H)` (14, lv `AEORSU`) | 🟡 Small: `9B O(C)A` (5, 2.7%) | ✅ Optimal | ⏱️ 2:25 |
| 13 | PEG (1) | `AEIORSU` | `1A ARIOSE` (26, lv `U`) | ❌ Large: `9B O(C)A` (5, 12.5%) | ❌ Large: `9B O(C)A` (5, 12.5%) | ⏱️ 1:34 |
| 14 | Endgame (0) | `UY` | `(Pass)` (0, lv `UY`) | ❌ Large: `D12 (R)YU` (12, +37 pts) | 🟡 Suboptimal: `D12 (R)YU` (12, +37 pts) | - |

---

## High-Level Summary

Mike Thelen lost to Carl Johnson 364-431 in a 14-turn game featuring multiple costly inaccuracies. Across both engines, the player accumulated several medium and large mistakes, resulting in a suboptimal mistake index of 4.90 to 5.20 and an estimated Elo performance of 1562. Key turning points included failing to capitalize on higher-scoring board placements, a wasted turn passing with BEEKRSS, and endgame tracking errors.

## Key Mistake Patterns & Top Takeaways

1. Manage high-equity tiles and awkward racks by prioritizing scoring lines like 5E REC(L)INE over defensive or passive leaves.
2. Avoid passing in the middle game with heavy scoring potential on the board, as demonstrated by the costly pass on turn 7.
3. Pay strict attention to endgame tile tracking and outplay opportunities to prevent leaving high-value points on the board during the final turns.

## Clock & Time-Trouble Review

The player managed clock time adequately through the early and middle phases, dropping into time trouble (under 3:00) by turn 12. Errors on turns 12 through 14 coincided with operating under severe time pressure.

## Turn-by-Turn Coaching Notes

### Turn 1 (`CDEERVZ` — Early, Bag: 86 | Clock: 24:02)

- **Played:** `8G ZED` (26, lv `CERV`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.4%, -0.8 eq)
- **Optimal (Macondo):** `8G ZED` (26, lv `CERV`)
- **Optimal (MAGPIE):** `8G REZ` (24, lv `CDEV`)
- **Coaching:** Macondo rates 8G ZED optimal, while MAGPIE slightly prefers 8G REZ for a marginally better leave, though both view the choice as negligible.

<details>
<summary>Boards on Turn 1 — Macondo: <code>8G ZED</code> (26) | MAGPIE: <code>8G REZ</code> (24) | Rack: <code>CDEERVZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

**Macondo Optimal:** `8G ZED` (26)

![Turn 1 Board (Macondo): 8G ZED](./boards/turn-01-8G-ZED.svg)

**MAGPIE Optimal:** `8G REZ` (24)

![Turn 1 Board (MAGPIE): 8G REZ](./boards/turn-01-8G-REZ.svg)

</details>

### Turn 2 (`ACEIRRV` — Early, Bag: 79 | Clock: 22:47)

- **Played:** `9F VAR` (21, lv `CEIR`) — Macondo: 🟡 Small (0.6%, -1.2 eq) | MAGPIE: 🟡 Small (0.7%, -1.2 eq)
- **Optimal (Macondo):** `9D VICAR` (25, lv `ER`)
- **Optimal (MAGPIE):** `G7 C(Z)AR` (19, lv `EIRV`)
- **Coaching:** Both engines flag 9F VAR as a small inaccuracy, preferring 9D VICAR or G7 C(Z)AR for better scoring and board posture.

<details>
<summary>Boards on Turn 2 — Macondo: <code>9D VICAR</code> (25) | MAGPIE: <code>G7 C(Z)AR</code> (19) | Rack: <code>ACEIRRV</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `9D VICAR` (25)

![Turn 2 Board (Macondo): 9D VICAR](./boards/turn-02-9D-VICAR.svg)

**MAGPIE Optimal:** `G7 C(Z)AR` (19)

![Turn 2 Board (MAGPIE): G7 C(Z)AR](./boards/turn-02-G7-CZAR.svg)

</details>

### Turn 3 (`BCEIORX` — Early, Bag: 69)

- **Played:** `G8 (ZA)X` (19, lv `BCEIOR`) — Macondo: 🟠 Medium (6.2%, -16.7 eq) | MAGPIE: ❌ Large (8.0%)
- **Optimal:** `J4 BOX(HAUL)` (35, lv `CEIR`)
- **Coaching:** Both engines agree that playing G8 (ZA)X is a large mistake, missing the chance to play J4 BOX(HAUL) for significantly more points.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>J4 BOX(HAUL)</code> (35) | Rack: <code>BCEIORX</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: J4 BOX(HAUL)](./boards/turn-03-J4-BOXHAUL.svg)

</details>

### Turn 4 (`BCEIOPR` — Early, Bag: 63 | Clock: 15:15)

- **Played:** `4L PROB` (32, lv `CEI`) — ✅ Optimal
- **Optimal:** `4L PROB` (32, lv `CEI`)
- **Coaching:** Both engines score 4L PROB as an optimal play, securing solid points while retaining a clean CEI leave.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>4L PROB</code> (32) | Rack: <code>BCEIOPR</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: 4L PROB](./boards/turn-04-4L-PROB.svg)

</details>

### Turn 5 (`CEEIINR` — Early, Bag: 56 | Clock: 13:05)

- **Played:** `F9 (V)EIN` (20, lv `CEIR`) — Macondo: 🟠 Medium (5.0%, -13.7 eq) | MAGPIE: 🟠 Medium (6.0%, -13.8 eq)
- **Optimal:** `5E REC(L)INE` (36, lv `I`)
- **Coaching:** Both engines identify F9 (V)EIN as a medium mistake, missing 5E REC(L)INE for a higher score and a superior leave.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>5E REC(L)INE</code> (36) | Rack: <code>CEEIINR</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: 5E REC(L)INE](./boards/turn-05-5E-RECLINE.svg)

</details>

### Turn 6 (`CEEIIRS` — Middle, Bag: 48 | Clock: 12:06)

- **Played:** `12B EIRE(N)ICS` (76) — ✅ Optimal
- **Optimal:** `12B EIRE(N)ICS` (76)
- **Coaching:** Both engines confirm 12B EIRE(N)ICS is the optimal bingo, clearing the rack entirely for 76 points.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>12B EIRE(N)ICS</code> (76) | Rack: <code>CEEIIRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: 12B EIRE(N)ICS](./boards/turn-06-12B-EIRENICS.svg)

</details>

### Turn 7 (`BEEKRSS` — Middle, Bag: 37 | Clock: 10:25)

- **Played:** `(Pass)` (0, lv `BEEKRSS`) — Macondo: ❌ Large (18.9%, -32.8 eq) | MAGPIE: ❌ Large (18.4%)
- **Optimal:** `E10 SK(E)E` (38, lv `BERS`)
- **Coaching:** Both engines penalize the pass with BEEKRSS heavily, marking it as a large mistake when E10 SK(E)E was available for 38 points.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>E10 SK(E)E</code> (38) | Rack: <code>BEEKRSS</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: E10 SK(E)E](./boards/turn-07-E10-SKEE.svg)

</details>

### Turn 8 (`BEEKRSS` — Middle, Bag: 34)

- **Played:** `E10 SK(E)E` (38, lv `BERS`) — ✅ Optimal
- **Optimal:** `E10 SK(E)E` (38, lv `BERS`)
- **Coaching:** Both engines validate the follow-up correction E10 SK(E)E as optimal to salvage score and mobility from the previous turn's error.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>E10 SK(E)E</code> (38) | Rack: <code>BEEKRSS</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: E10 SK(E)E](./boards/turn-08-E10-SKEE.svg)

</details>

### Turn 9 (`BDEEORS` — Middle, Bag: 24 | Clock: 7:19)

- **Played:** `L8 BORED` (37, lv `ES`) — ✅ Optimal
- **Optimal:** `L8 BORED` (37, lv `ES`)
- **Coaching:** Both engines rate L8 BORED as the optimal play, maintaining a clean ES leave.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>L8 BORED</code> (37) | Rack: <code>BDEEORS</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: L8 BORED](./boards/turn-09-L8-BORED.svg)

</details>

### Turn 10 (`DEFISUY` — Middle, Bag: 16)

- **Played:** `15K (D)EIFY` (39, lv `DSU`) — Macondo: ✅ Optimal | MAGPIE: ❌ Large (9.5%)
- **Optimal (Macondo):** `15K (D)EIFY` (39, lv `DSU`)
- **Optimal (MAGPIE):** `14J F(E)UED` (34, lv `ISY`)
- **Coaching:** Macondo views 15K (D)EIFY as optimal, whereas MAGPIE flags it as a large mistake, preferring 14J F(E)UED.

<details>
<summary>Boards on Turn 10 — Macondo: <code>15K (D)EIFY</code> (39) | MAGPIE: <code>14J F(E)UED</code> (34) | Rack: <code>DEFISUY</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `15K (D)EIFY` (39)

![Turn 10 Board (Macondo): 15K (D)EIFY](./boards/turn-10-15K-DEIFY.svg)

**MAGPIE Optimal:** `14J F(E)UED` (34)

![Turn 10 Board (MAGPIE): 14J F(E)UED](./boards/turn-10-14J-FEUED.svg)

</details>

### Turn 11 (`AADEOSU` — Middle, Bag: 9 | Clock: 4:10)

- **Played:** `J13 AD` (16, lv `AEOSU`) — Macondo: 🟠 Medium (4.4%, -16.8 eq) | MAGPIE: 🟠 Medium (5.3%)
- **Optimal (Macondo):** `14C SODA` (25, lv `AEU`)
- **Optimal (MAGPIE):** `14E SUA(V)E` (19, lv `ADO`)
- **Coaching:** Both engines mark J13 AD as a medium mistake, with Macondo preferring 14C SODA and MAGPIE preferring 14E SUA(V)E.

<details>
<summary>Boards on Turn 11 — Macondo: <code>14C SODA</code> (25) | MAGPIE: <code>14E SUA(V)E</code> (19) | Rack: <code>AADEOSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `14C SODA` (25)

![Turn 11 Board (Macondo): 14C SODA](./boards/turn-11-14C-SODA.svg)

**MAGPIE Optimal:** `14E SUA(V)E` (19)

![Turn 11 Board (MAGPIE): 14E SUA(V)E](./boards/turn-11-14E-SUAVE.svg)

</details>

### Turn 12 (`AEOORSU` — EarlyPE, Bag: 4 | Clock: ⏱️ 2:25)

- **Played:** `7H (F)O(H)` (14, lv `AEORSU`) — Macondo: 🟡 Small (2.7%, +20.3 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `9B O(C)A` (5, lv `EORSU`)
- **Optimal (MAGPIE):** `7H (F)O(H)` (14, lv `AEORSU`)
- **Coaching:** Under time pressure (2:25 remaining), MAGPIE rates 7H (F)O(H) optimal, while Macondo assesses it as a small inaccuracy compared to 9B O(C)A.

<details>
<summary>Boards on Turn 12 — Macondo: <code>9B O(C)A</code> (5) | MAGPIE: <code>7H (F)O(H)</code> (14) | Rack: <code>AEOORSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

**Macondo Optimal:** `9B O(C)A` (5)

![Turn 12 Board (Macondo): 9B O(C)A](./boards/turn-12-9B-OCA.svg)

**MAGPIE Optimal:** `7H (F)O(H)` (14)

![Turn 12 Board (MAGPIE): 7H (F)O(H)](./boards/turn-12-7H-FOH.svg)

</details>

### Turn 13 (`AEIORSU` — PEG, Bag: 1 | Clock: ⏱️ 1:34)

- **Played:** `1A ARIOSE` (26, lv `U`) — Macondo: ❌ Large (12.5%) | MAGPIE: ❌ Large (12.5%, +28.2 eq)
- **Optimal:** `9B O(C)A` (5, lv `EIRSU`)
- **Coaching:** Operating in time trouble (1:34 remaining), both engines agree that 1A ARIOSE is a large mistake, missing the defensive blocking play 9B O(C)A.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>9B O(C)A</code> (5) | Rack: <code>AEIORSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: 9B O(C)A](./boards/turn-13-9B-OCA.svg)

</details>

### Turn 14 (`UY` — Endgame, Bag: 0)

- **Played:** `(Pass)` (0, lv `UY`) — Macondo: ❌ Large (+37 pts) | MAGPIE: 🟡 Suboptimal (+37 pts, -37.0 eq)
- **Optimal:** `D12 (R)YU` (12)
- **Coaching:** Both engines penalize the final pass with UY as a large error, missing D12 (R)YU for 12 points to clear the rack.

<details>
<summary>Board on Turn 14 — Optimal (Macondo & MAGPIE): <code>D12 (R)YU</code> (12) | Rack: <code>UY</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

![Turn 14 Board: D12 (R)YU](./boards/turn-14-D12-RYU.svg)

</details>
