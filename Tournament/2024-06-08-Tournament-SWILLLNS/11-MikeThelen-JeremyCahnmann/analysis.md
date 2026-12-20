# Scrabble Game Analysis: Mike Thelen vs. Jeremy Cahnmann

- **Final Score:** Mike Thelen 473 – Jeremy Cahnmann 353
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 12 | 9 | 0.4% | 3/0/0 | 0.60 | 2183 | 3 |
| MAGPIE | MikeThelen | 12 | 5 | 0.7% | 6/0/0 | 1.20 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `AAGIOST` | `8D TAIGA` (14, lv `OS`) | 🟡 Small: `8H AGIO` (10, 1.7%) | 🟡 Small: `8H AGIO` (10, 2.9%) | 24:13 |
| 2 | Early (76) | `ADGNORS` | `10G DRAGONS` (68) | ✅ Optimal | 🟡 Small: `I2 DRAGONS` (68, 1.1%) | 23:15 |
| 3 | Early (65) | `?AIJRUV` | `E5 JUR(AT)` (24, lv `?AIV`) | 🟡 Small: `12B J(E)U` (20, 1.4%) | 🟡 Small: `12B J(E)U` (20, 2.0%) | - |
| 4 | Early (55) | `?AINOVY` | `M3 sYNOVIA(S)` (86) | ✅ Optimal | ✅ Optimal | - |
| 5 | Middle (45) | `BNOPRWZ` | `10B Z(I)P` (39, lv `BNORW`) | 🟡 Small: `B10 BOW` (35, 1.2%) | 🟡 Small: `6D W(U)Z` (35, 0.5%) | - |
| 6 | Middle (43) | `BBMNORW` | `12C (E)MBROWN` (36, lv `B`) | ✅ Optimal (`D12 WOMB`, 40) | 🟡 Small: `D12 WOMB` (40, 1.1%) | - |
| 7 | Middle (35) | `?ABDIMY` | `H12 (W)ADY` (33, lv `?BIM`) | ✅ Optimal | 🟡 Small: `J4 AMID` (31, 0.9%) | 12:57 |
| 8 | Middle (30) | `?ABEIIM` | `O5 IMI(T)ABlE` (62) | ✅ Optimal | ✅ Optimal | - |
| 9 | Middle (16) | `AEEINRR` | `13H (A)ERIER` (17, lv `AN`) | ✅ Optimal | 🟡 Suboptimal: `14E REE(D)` (16, 0.3%) | 9:14 |
| 10 | Middle (8) | `AEFHNQU` | `H2 QUEAN` (27, lv `FH`) | ✅ Optimal | ✅ Optimal | - |
| 11 | Endgame (0) | `ACEEFHL` | `D1 CHELA` (39, lv `EF`) | ✅ Optimal | ✅ Optimal | 4:33 |
| 12 | Endgame (0) | `EF` | `12L FE` (22) | ✅ Optimal | ✅ Optimal | - |

---

## High-Level Summary

Mike Thelen defeated Jeremy Cahnmann 473-353 in a game featuring high overall accuracy across 12 turns. Macondo assessed the performance with an est. ELO of 2183, 3 small mistakes, and a mistake index of 0.60, while MAGPIE flagged 6 small mistakes and a mistake index of 1.20. Despite a few minor strategic divergences between the engines regarding rack leaves and placement equities, the player successfully navigated the board to secure a comfortable win.

## Key Mistake Patterns & Top Takeaways

1. When managing power tiles and awkward letter combinations in the midgame, balancing immediate scoring with rack leave preservation dictates whether to dump duplicates or retain flexibility.
2. Engine discrepancies on optimal plays highlight the tension between maximizing raw board equity and maintaining tight leave control, particularly with heavy consonant clusters or duplicate letters.
3. Precise pre-endgame tracking and tile counting allow for clean out plays and efficient dead-tile shedding as the bag empties.

## Clock & Time-Trouble Review

The player maintained healthy clock reserves throughout the match, recording 24:13 on turn 1, 12:57 on turn 7, and 4:33 by turn 11. No moves were made under time trouble (<= 3:00 left), and time management did not contribute to any inaccuracies.

## Turn-by-Turn Coaching Notes

### Turn 1 (`AAGIOST` — Early, Bag: 86 | Clock: 24:13)

- **Played:** `8D TAIGA` (14, lv `OS`) — Macondo: 🟡 Small (1.7%, -4.3 eq) | MAGPIE: 🟡 Small (2.9%)
- **Optimal:** `8H AGIO` (10, lv `AST`)
- **Coaching:** Both engines agree that 8H AGIO was optimal to retain an AST leave, but playing 8D TAIGA was only a small inaccuracy yielding an OS leave.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>8H AGIO</code> (10) | Rack: <code>AAGIOST</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 8H AGIO](./boards/turn-01-8H-AGIO.svg)

</details>

### Turn 2 (`ADGNORS` — Early, Bag: 76 | Clock: 23:15)

- **Played:** `10G DRAGONS` (68) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.1%, -2.7 eq)
- **Optimal (Macondo):** `10G DRAGONS` (68)
- **Optimal (MAGPIE):** `I2 DRAGONS` (68)
- **Coaching:** Macondo rates 10G DRAGONS as optimal with 0.0% loss, while MAGPIE prefers I2 DRAGONS by a small 1.1% margin.

<details>
<summary>Boards on Turn 2 — Macondo: <code>10G DRAGONS</code> (68) | MAGPIE: <code>I2 DRAGONS</code> (68) | Rack: <code>ADGNORS</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `10G DRAGONS` (68)

![Turn 2 Board (Macondo): 10G DRAGONS](./boards/turn-02-10G-DRAGONS.svg)

**MAGPIE Optimal:** `I2 DRAGONS` (68)

![Turn 2 Board (MAGPIE): I2 DRAGONS](./boards/turn-02-I2-DRAGONS.svg)

</details>

### Turn 3 (`?AIJRUV` — Early, Bag: 65)

- **Played:** `E5 JUR(AT)` (24, lv `?AIV`) — Macondo: 🟡 Small (1.4%, -5.1 eq) | MAGPIE: 🟡 Small (2.0%, -5.0 eq)
- **Optimal:** `12B J(E)U` (20, lv `?AIRV`)
- **Coaching:** Both engines agree that E5 JUR(AT) is a small inaccuracy compared to 12B J(E)U, which leaves a superior ?AIRV.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>12B J(E)U</code> (20) | Rack: <code>?AIJRUV</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: 12B J(E)U](./boards/turn-03-12B-JEU.svg)

</details>

### Turn 4 (`?AINOVY` — Early, Bag: 55)

- **Played:** `M3 sYNOVIA(S)` (86) — ✅ Optimal
- **Optimal:** `M3 sYNOVIA(S)` (86)
- **Coaching:** Both engines agree on the optimal use of the blank to play M3 sYNOVIA(S) for 86 points.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>M3 sYNOVIA(S)</code> (86) | Rack: <code>?AINOVY</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: M3 sYNOVIA(S)](./boards/turn-04-M3-sYNOVIAS.svg)

</details>

### Turn 5 (`BNOPRWZ` — Middle, Bag: 45)

- **Played:** `10B Z(I)P` (39, lv `BNORW`) — Macondo: 🟡 Small (1.2%, -1.2 eq) | MAGPIE: 🟡 Small (0.5%, -0.1 eq)
- **Optimal (Macondo):** `B10 BOW` (35, lv `NPRZ`)
- **Optimal (MAGPIE):** `6D W(U)Z` (35, lv `BNOPR`)
- **Coaching:** Macondo prefers B10 BOW while MAGPIE favors 6D W(U)Z over the played 10B Z(I)P, though all options represent minor differences in equity.

<details>
<summary>Boards on Turn 5 — Macondo: <code>B10 BOW</code> (35) | MAGPIE: <code>6D W(U)Z</code> (35) | Rack: <code>BNOPRWZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

**Macondo Optimal:** `B10 BOW` (35)

![Turn 5 Board (Macondo): B10 BOW](./boards/turn-05-B10-BOW.svg)

**MAGPIE Optimal:** `6D W(U)Z` (35)

![Turn 5 Board (MAGPIE): 6D W(U)Z](./boards/turn-05-6D-WUZ.svg)

</details>

### Turn 6 (`BBMNORW` — Middle, Bag: 43)

- **Played:** `12C (E)MBROWN` (36, lv `B`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.1%, -2.0 eq)
- **Optimal:** `D12 WOMB` (40, lv `BNR`)
- **Coaching:** Macondo flags 12C (E)MBROWN as optimal, whereas MAGPIE rates D12 WOMB slightly higher for leave equity while keeping the loss minimal.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>D12 WOMB</code> (40) | Rack: <code>BBMNORW</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: D12 WOMB](./boards/turn-06-D12-WOMB.svg)

</details>

### Turn 7 (`?ABDIMY` — Middle, Bag: 35 | Clock: 12:57)

- **Played:** `H12 (W)ADY` (33, lv `?BIM`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (0.9%, +2.3 eq)
- **Optimal (Macondo):** `H12 (W)ADY` (33, lv `?BIM`)
- **Optimal (MAGPIE):** `J4 AMID` (31, lv `?BY`)
- **Coaching:** Macondo values H12 (W)ADY as optimal with 0.0% loss, while MAGPIE marginally prefers J4 AMID for a slightly different leave.

<details>
<summary>Boards on Turn 7 — Macondo: <code>H12 (W)ADY</code> (33) | MAGPIE: <code>J4 AMID</code> (31) | Rack: <code>?ABDIMY</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

**Macondo Optimal:** `H12 (W)ADY` (33)

![Turn 7 Board (Macondo): H12 (W)ADY](./boards/turn-07-H12-WADY.svg)

**MAGPIE Optimal:** `J4 AMID` (31)

![Turn 7 Board (MAGPIE): J4 AMID](./boards/turn-07-J4-AMID.svg)

</details>

### Turn 8 (`?ABEIIM` — Middle, Bag: 30)

- **Played:** `O5 IMI(T)ABlE` (62) — ✅ Optimal
- **Optimal:** `O5 IMI(T)ABlE` (62)
- **Coaching:** Both engines agree that O5 IMI(T)ABlE is the optimal play for 62 points and clearing the rack.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>O5 IMI(T)ABlE</code> (62) | Rack: <code>?ABEIIM</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: O5 IMI(T)ABlE](./boards/turn-08-O5-IMITABlE.svg)

</details>

### Turn 9 (`AEEINRR` — Middle, Bag: 16 | Clock: 9:14)

- **Played:** `13H (A)ERIER` (17, lv `AN`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.3%, -2.0 eq)
- **Optimal (Macondo):** `13H (A)ERIER` (17, lv `AN`)
- **Optimal (MAGPIE):** `14E REE(D)` (16, lv `AINR`)
- **Coaching:** Macondo rates 13H (A)ERIER as optimal with 0.0% loss, while MAGPIE views 14E REE(D) as a slightly better equity choice.

<details>
<summary>Boards on Turn 9 — Macondo: <code>13H (A)ERIER</code> (17) | MAGPIE: <code>14E REE(D)</code> (16) | Rack: <code>AEEINRR</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `13H (A)ERIER` (17)

![Turn 9 Board (Macondo): 13H (A)ERIER](./boards/turn-09-13H-AERIER.svg)

**MAGPIE Optimal:** `14E REE(D)` (16)

![Turn 9 Board (MAGPIE): 14E REE(D)](./boards/turn-09-14E-REED.svg)

</details>

### Turn 10 (`AEFHNQU` — Middle, Bag: 8)

- **Played:** `H2 QUEAN` (27, lv `FH`) — ✅ Optimal
- **Optimal:** `H2 QUEAN` (27, lv `FH`)
- **Coaching:** Both engines agree that H2 QUEAN is optimal, securing a safe dump for the Q while retaining FH.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>H2 QUEAN</code> (27) | Rack: <code>AEFHNQU</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: H2 QUEAN](./boards/turn-10-H2-QUEAN.svg)

</details>

### Turn 11 (`ACEEFHL` — Endgame, Bag: 0 | Clock: 4:33)

- **Played:** `D1 CHELA` (39, lv `EF`) — ✅ Optimal
- **Optimal:** `D1 CHELA` (39, lv `EF`)
- **Coaching:** Both engines agree that D1 CHELA is the optimal endgame play for 39 points.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>D1 CHELA</code> (39) | Rack: <code>ACEEFHL</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: D1 CHELA](./boards/turn-11-D1-CHELA.svg)

</details>

### Turn 12 (`EF` — Endgame, Bag: 0)

- **Played:** `12L FE` (22) — ✅ Optimal
- **Optimal:** `12L FE` (22)
- **Coaching:** Both engines agree that 12L FE is the optimal out play to close the game.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>12L FE</code> (22) | Rack: <code>EF</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: 12L FE](./boards/turn-12-12L-FE.svg)

</details>
