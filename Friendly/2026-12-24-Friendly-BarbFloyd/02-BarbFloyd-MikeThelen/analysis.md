# Scrabble Game Analysis: Barb Floyd vs. Mike Thelen

- **Final Score:** Barb Floyd 361 – Mike Thelen 495
- **Lexicon:** `CSW24`
- **Individual Engine Reports:** [Macondo (`v1.0.2-10-gdefa396b`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 8 | 1.0% | 4/1/0 | 1.30 | 2083 | 3 |
| MAGPIE | MikeThelen | 13 | 8 | 1.2% | 1/2/1 | 2.20 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | Early (83) | `AABEEIO` | `J5 OBIA` (25, lv `AEE`) | ✅ Optimal | ✅ Optimal |
| 2 | Early (75) | `ACEENRW` | `K5 WEN` (28, lv `ACER`) | ✅ Optimal | 🟡 Suboptimal: `K3 REWAN` (32, 0.5%) |
| 3 | Early (69) | `ACEIRRV` | `3I CRAVE` (33, lv `IR`) | ✅ Optimal | ✅ Optimal |
| 4 | Early (61) | `IINORSU` | `L10 NOIR` (16, lv `ISU`) | 🟡 Small: `N2 UNI` (17, 1.7%) | 🟡 Small: `N2 UNI` (17, 1.6%) |
| 5 | Early (55) | `DEEIPSU` | `F6 UP` (16, lv `DEEIS`) | 🟡 Small: `N2 PSEUD` (35, 1.2%) | 🟠 Medium: `N1 UPSIDE` (33, 3.0%) |
| 6 | Early (50) | `ADEEIRS` | `14F DEARIES` (69) | 🟠 Medium: `N3 READIES` (73, 5.5%) | ❌ Large: `N3 DEARIES` (72, 7.1%) |
| 7 | Middle (40) | `?ENNNTT` | `10E TENT` (12, lv `?NN`) | 🟡 Small: `N3 NETT` (17, 2.0%) | 🟠 Medium: `N1 TENT` (19, 3.0%) |
| 8 | Middle (33) | `?EMNNTU` | `A2 UNMEaNT` (95) | ✅ Optimal | ✅ Optimal |
| 9 | Middle (24) | `EGRSTUY` | `B2 GUY` (29, lv `ERST`) | ✅ Optimal | ✅ Optimal |
| 10 | Middle (16) | `AENORST` | `N2 TREASON` (79) | ✅ Optimal | ✅ Optimal (`D8 ROS(I)NATE`, 75) |
| 11 | EarlyPE (5) | `DFJLORW` | `8L FO(N)D` (36, lv `JLRW`) | 🟡 Small: `O7 WOF` (38, +1 pts) | ✅ Optimal (`C11 (P)ROW`, 18) |
| 12 | Endgame (0) | `IJLORRW` | `7M J(O)` (34, lv `ILORRW`) | ✅ Optimal | ✅ Optimal |
| 13 | Endgame (0) | `ILORRW` | `13E LOW(E)` (23, lv `IRR`) | ✅ Optimal | ✅ Optimal |

---

## High-Level Summary

Mike Thelen lost to Barb Floyd 361 to 495, recording a Macondo mistake index of 1.30 and a MAGPIE index of 2.20 with several medium and large errors flagged across the board. Despite executing high-scoring bingos like UNMEaNT and TREASON, suboptimal tile management and placement inaccuracies proved costly in key turns. Both engines highlight multiple execution flaws, confirming that strategic precision lapsed during critical middle-game phases.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal placement and bingo extensions, as seen on turn 6 where failing to secure the top-line placement cost critical equity.
2. Manage power tiles and low-scoring dumps carefully; dumping awkwardly in the middle game can concede board control and scoring lanes to the opponent.
3. Track tile distributions tightly during the pre-endgame and endgame phases to optimize out-play scoring and leave retention.

## Clock & Time-Trouble Review

No clock times were recorded in the dataset, so time management impact cannot be quantitatively assessed.

## Turn-by-Turn Coaching Notes

### Turn 1 (`AABEEIO` — Early, Bag: 83)

- **Played:** `J5 OBIA` (25, lv `AEE`) — ✅ Optimal
- **Optimal:** `J5 OBIA` (25, lv `AEE`)
- **Coaching:** Both engines agree that J5 OBIA is optimal, maintaining a balanced AEE leave after the opening play.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>J5 OBIA</code> (25) | Rack: <code>AABEEIO</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: J5 OBIA](./boards/turn-01-J5-OBIA.svg)

</details>

### Turn 2 (`ACEENRW` — Early, Bag: 75)

- **Played:** `K5 WEN` (28, lv `ACER`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.5%, -1.0 eq)
- **Optimal (Macondo):** `K5 WEN` (28, lv `ACER`)
- **Optimal (MAGPIE):** `K3 REWAN` (32, lv `CE`)
- **Coaching:** Macondo approves K5 WEN, while MAGPIE prefers K3 REWAN for a higher score and better CE leave, finding a slight equity loss in the played line.

<details>
<summary>Boards on Turn 2 — Macondo: <code>K5 WEN</code> (28) | MAGPIE: <code>K3 REWAN</code> (32) | Rack: <code>ACEENRW</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `K5 WEN` (28)

![Turn 2 Board (Macondo): K5 WEN](./boards/turn-02-K5-WEN.svg)

**MAGPIE Optimal:** `K3 REWAN` (32)

![Turn 2 Board (MAGPIE): K3 REWAN](./boards/turn-02-K3-REWAN.svg)

</details>

### Turn 3 (`ACEIRRV` — Early, Bag: 69)

- **Played:** `3I CRAVE` (33, lv `IR`) — ✅ Optimal
- **Optimal:** `3I CRAVE` (33, lv `IR`)
- **Coaching:** Both engines validate 3I CRAVE as optimal, effectively utilizing the rack while retaining an IR leave.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>3I CRAVE</code> (33) | Rack: <code>ACEIRRV</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: 3I CRAVE](./boards/turn-03-3I-CRAVE.svg)

</details>

### Turn 4 (`IINORSU` — Early, Bag: 61)

- **Played:** `L10 NOIR` (16, lv `ISU`) — Macondo: 🟡 Small (1.7%, -3.4 eq) | MAGPIE: 🟡 Small (1.6%, -2.6 eq)
- **Optimal:** `N2 UNI` (17, lv `IORS`)
- **Coaching:** Both engines flag L10 NOIR as a small mistake, preferring N2 UNI to preserve a better IORS leave and improve board positioning.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>N2 UNI</code> (17) | Rack: <code>IINORSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: N2 UNI](./boards/turn-04-N2-UNI.svg)

</details>

### Turn 5 (`DEEIPSU` — Early, Bag: 55)

- **Played:** `F6 UP` (16, lv `DEEIS`) — Macondo: 🟡 Small (1.2%, -2.1 eq) | MAGPIE: 🟠 Medium (3.0%, -6.2 eq)
- **Optimal (Macondo):** `N2 PSEUD` (35, lv `EI`)
- **Optimal (MAGPIE):** `N1 UPSIDE` (33, lv `E`)
- **Coaching:** Macondo rates F6 UP as a small inaccuracy, whereas MAGPIE flags it as a medium mistake, favoring N1 UPSIDE for a significantly higher score.

<details>
<summary>Boards on Turn 5 — Macondo: <code>N2 PSEUD</code> (35) | MAGPIE: <code>N1 UPSIDE</code> (33) | Rack: <code>DEEIPSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

**Macondo Optimal:** `N2 PSEUD` (35)

![Turn 5 Board (Macondo): N2 PSEUD](./boards/turn-05-N2-PSEUD.svg)

**MAGPIE Optimal:** `N1 UPSIDE` (33)

![Turn 5 Board (MAGPIE): N1 UPSIDE](./boards/turn-05-N1-UPSIDE.svg)

</details>

### Turn 6 (`ADEEIRS` — Early, Bag: 50)

- **Played:** `14F DEARIES` (69) — Macondo: 🟠 Medium (5.5%, -12.2 eq) | MAGPIE: ❌ Large (7.1%, -14.8 eq)
- **Optimal (Macondo):** `N3 READIES` (73)
- **Optimal (MAGPIE):** `N3 DEARIES` (72)
- **Coaching:** Both engines penalize 14F DEARIES as a costly error—Macondo calls it a medium mistake while MAGPIE rates it large—because N3 offers superior scoring and leave management.

<details>
<summary>Boards on Turn 6 — Macondo: <code>N3 READIES</code> (73) | MAGPIE: <code>N3 DEARIES</code> (72) | Rack: <code>ADEEIRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

**Macondo Optimal:** `N3 READIES` (73)

![Turn 6 Board (Macondo): N3 READIES](./boards/turn-06-N3-READIES.svg)

**MAGPIE Optimal:** `N3 DEARIES` (72)

![Turn 6 Board (MAGPIE): N3 DEARIES](./boards/turn-06-N3-DEARIES.svg)

</details>

### Turn 7 (`?ENNNTT` — Middle, Bag: 40)

- **Played:** `10E TENT` (12, lv `?NN`) — Macondo: 🟡 Small (2.0%, -3.3 eq) | MAGPIE: 🟠 Medium (3.0%, -7.0 eq)
- **Optimal (Macondo):** `N3 NETT` (17, lv `?NN`)
- **Optimal (MAGPIE):** `N1 TENT` (19, lv `?NN`)
- **Coaching:** Macondo tags 10E TENT as a small mistake and MAGPIE rates it medium, with both engines preferring N1 TENT for better placement and score.

<details>
<summary>Boards on Turn 7 — Macondo: <code>N3 NETT</code> (17) | MAGPIE: <code>N1 TENT</code> (19) | Rack: <code>?ENNNTT</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

**Macondo Optimal:** `N3 NETT` (17)

![Turn 7 Board (Macondo): N3 NETT](./boards/turn-07-N3-NETT.svg)

**MAGPIE Optimal:** `N1 TENT` (19)

![Turn 7 Board (MAGPIE): N1 TENT](./boards/turn-07-N1-TENT.svg)

</details>

### Turn 8 (`?EMNNTU` — Middle, Bag: 33)

- **Played:** `A2 UNMEaNT` (95) — ✅ Optimal
- **Optimal:** `A2 UNMEaNT` (95)
- **Coaching:** Both engines confirm A2 UNMEaNT is the optimal bingo, perfectly utilizing the blank and scoring heavily.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>A2 UNMEaNT</code> (95) | Rack: <code>?EMNNTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: A2 UNMEaNT](./boards/turn-08-A2-UNMEaNT.svg)

</details>

### Turn 9 (`EGRSTUY` — Middle, Bag: 24)

- **Played:** `B2 GUY` (29, lv `ERST`) — ✅ Optimal
- **Optimal:** `B2 GUY` (29, lv `ERST`)
- **Coaching:** Both engines rate B2 GUY as optimal, securing a solid score while keeping an ERST leave.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>B2 GUY</code> (29) | Rack: <code>EGRSTUY</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: B2 GUY](./boards/turn-09-B2-GUY.svg)

</details>

### Turn 10 (`AENORST` — Middle, Bag: 16)

- **Played:** `N2 TREASON` (79) — ✅ Optimal
- **Optimal (Macondo):** `N2 TREASON` (79)
- **Optimal (MAGPIE):** `D8 ROS(I)NATE` (75)
- **Coaching:** Macondo considers N2 TREASON optimal, while MAGPIE views D8 ROS(I)NATE as an alternative top-tier option with equal valuation.

<details>
<summary>Boards on Turn 10 — Macondo: <code>N2 TREASON</code> (79) | MAGPIE: <code>D8 ROS(I)NATE</code> (75) | Rack: <code>AENORST</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `N2 TREASON` (79)

![Turn 10 Board (Macondo): N2 TREASON](./boards/turn-10-N2-TREASON.svg)

**MAGPIE Optimal:** `D8 ROS(I)NATE` (75)

![Turn 10 Board (MAGPIE): D8 ROS(I)NATE](./boards/turn-10-D8-ROSINATE.svg)

</details>

### Turn 11 (`DFJLORW` — EarlyPE, Bag: 5)

- **Played:** `8L FO(N)D` (36, lv `JLRW`) — Macondo: 🟡 Small (+1 pts, -1.0 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `O7 WOF` (38, lv `DJLR`)
- **Optimal (MAGPIE):** `C11 (P)ROW` (18, lv `DFJL`)
- **Coaching:** Macondo flags 8L FO(N)D as a small inaccuracy compared to O7 WOF, whereas MAGPIE considers the played move optimal.

<details>
<summary>Boards on Turn 11 — Macondo: <code>O7 WOF</code> (38) | MAGPIE: <code>C11 (P)ROW</code> (18) | Rack: <code>DFJLORW</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `O7 WOF` (38)

![Turn 11 Board (Macondo): O7 WOF](./boards/turn-11-O7-WOF.svg)

**MAGPIE Optimal:** `C11 (P)ROW` (18)

![Turn 11 Board (MAGPIE): C11 (P)ROW](./boards/turn-11-C11-PROW.svg)

</details>

### Turn 12 (`IJLORRW` — Endgame, Bag: 0)

- **Played:** `7M J(O)` (34, lv `ILORRW`) — ✅ Optimal
- **Optimal:** `7M J(O)` (34, lv `ILORRW`)
- **Coaching:** Both engines agree that 7M J(O) is the optimal endgame play to bleed awkward tiles.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>7M J(O)</code> (34) | Rack: <code>IJLORRW</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: 7M J(O)](./boards/turn-12-7M-JO.svg)

</details>

### Turn 13 (`ILORRW` — Endgame, Bag: 0)

- **Played:** `13E LOW(E)` (23, lv `IRR`) — ✅ Optimal
- **Optimal:** `13E LOW(E)` (23, lv `IRR`)
- **Coaching:** Both engines concur that 13E LOW(E) is the correct endgame continuation to finish the rack.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>13E LOW(E)</code> (23) | Rack: <code>ILORRW</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: 13E LOW(E)](./boards/turn-13-13E-LOWE.svg)

</details>
