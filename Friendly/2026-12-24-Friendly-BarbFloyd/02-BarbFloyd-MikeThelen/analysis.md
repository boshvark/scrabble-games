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

Mike Thelen defeated Barb Floyd 495-361 in a 13-turn game, capitalizing on key bingo turns with A2 UNMEaNT and N2 TREASON to establish a commanding lead. Both engines assessed solid overall execution (Macondo mistake index 1.30, MAGPIE 2.20), though MAGPIE flagged a large placement error on turn 6. The main inaccuracies stemmed from under-scoring setups in the early-to-midgame and exposing unnecessary triple-word counterplay during a bingo play.

## Key Mistake Patterns & Top Takeaways

1. Do not sacrifice excessive immediate score to hold premium leaves when strong scoring alternatives like N2 PSEUD exist.
2. Evaluate defensive lane openings carefully when bingoing; playing 14F DEARIES exposed an H15 triple-word lane whereas N3 READIES contained opponent counterplay.
3. Avoid giving up free equity on setup plays like 10E TENT when identical leaves can be played at higher-scoring coordinates like N3 NETT.

## Clock & Time-Trouble Review

No clock remaining data was recorded for this match. Strategic errors across all phases occurred under normal playing conditions without evidenced time trouble.

## Turn-by-Turn Coaching Notes

### Turn 1 (`AABEEIO` — Early, Bag: 83)

- **Played:** `J5 OBIA` (25, lv `AEE`) — ✅ Optimal
- **Optimal:** `J5 OBIA` (25, lv `AEE`)
- **Coaching:** J5 OBIA is the optimal opening play, scoring immediate points while keeping a flexible AEE leave.

<details>
<summary>Board on Turn 1 — Optimal (Played): <code>J5 OBIA</code> (25) | Rack: <code>AABEEIO</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: J5 OBIA](./boards/turn-01-J5-OBIA.svg)

</details>

### Turn 2 (`ACEENRW` — Early, Bag: 75)

- **Played:** `K5 WEN` (28, lv `ACER`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.5%, -1.0 eq)
- **Optimal (Macondo):** `K5 WEN` (28, lv `ACER`)
- **Optimal (MAGPIE):** `K3 REWAN` (32, lv `CE`)
- **Coaching:** While MAGPIE favored K3 REWAN for immediate points, Macondo supported K5 WEN because holding the ACER leave substantially elevated next-turn bingo probability and overall equity.

| 2-Ply Sim Metric | Played: `K5 WEN` (`ACER`) | MAGPIE Opt: `K3 REWAN` (`CE`) | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 28 | 32 | -4 |
| **Static Leave Value** | +10.3 | +2.8 | +7.5 |
| **Opp Next Turn (Bingo %)** | 33.3 (7.9%) | 36.9 (13.9%) | +3.6 pts (-6.1% bingo) |
| **Your Next Turn (Bingo %)** | 43.9 (26.1%) | 37.9 (15.8%) | +5.9 pts (+10.3% bingo) |
| **2-Ply Win % / Equity** | 42.7% / +37.7 | 40.5% / +33.1 | +2.2% / +4.6 |

<details>
<summary>Boards on Turn 2 — Played (Suboptimal): <code>K5 WEN</code> (28) | MAGPIE Optimal: <code>K3 REWAN</code> (32) | Rack: <code>ACEENRW</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Played (Suboptimal):** `K5 WEN` (28)

![Turn 2 Board (Played (Suboptimal)): K5 WEN](./boards/turn-02-played-K5-WEN.svg)

**MAGPIE Optimal:** `K3 REWAN` (32)

![Turn 2 Board (MAGPIE Optimal): K3 REWAN](./boards/turn-02-K3-REWAN.svg)

</details>

### Turn 3 (`ACEIRRV` — Early, Bag: 69)

- **Played:** `3I CRAVE` (33, lv `IR`) — ✅ Optimal
- **Optimal:** `3I CRAVE` (33, lv `IR`)
- **Coaching:** 3I CRAVE efficiently balances the rack by dumping tile clutter while securing solid early points.

<details>
<summary>Board on Turn 3 — Optimal (Played): <code>3I CRAVE</code> (33) | Rack: <code>ACEIRRV</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: 3I CRAVE](./boards/turn-03-3I-CRAVE.svg)

</details>

### Turn 4 (`IINORSU` — Early, Bag: 61)

- **Played:** `L10 NOIR` (16, lv `ISU`) — Macondo: 🟡 Small (1.7%, -3.4 eq) | MAGPIE: 🟡 Small (1.6%, -2.6 eq)
- **Optimal:** `N2 UNI` (17, lv `IORS`)
- **Coaching:** Played L10 NOIR for modest points, but N2 UNI was superior by keeping IORS, which significantly boosted next-turn bingo odds.

| 2-Ply Sim Metric | Played: `L10 NOIR` (`ISU`) | Optimal: `N2 UNI` (`IORS`) | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 16 | 17 | -1 |
| **Static Leave Value** | +3.7 | +12.5 | -8.7 |
| **Opp Next Turn (Bingo %)** | 38.1 (16.2%) | 43.3 (21.5%) | +5.3 pts (-5.3% bingo) |
| **Your Next Turn (Bingo %)** | 43.8 (21.2%) | 51.6 (41.4%) | -7.7 pts (-20.2% bingo) |
| **2-Ply Win % / Equity** | 49.8% / +23.3 | 52.6% / +28.5 | -2.8% / -5.2 |

<details>
<summary>Boards on Turn 4 — Played (Small): <code>L10 NOIR</code> (16) | Optimal (Macondo & MAGPIE): <code>N2 UNI</code> (17) | Rack: <code>IINORSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Played (Small):** `L10 NOIR` (16)

![Turn 4 Board (Played (Small)): L10 NOIR](./boards/turn-04-played-L10-NOIR.svg)

**Optimal (Macondo & MAGPIE):** `N2 UNI` (17)

![Turn 4 Board (Optimal (Macondo & MAGPIE)): N2 UNI](./boards/turn-04-N2-UNI.svg)

</details>

### Turn 5 (`DEEIPSU` — Early, Bag: 55)

- **Played:** `F6 UP` (16, lv `DEEIS`) — Macondo: 🟡 Small (1.2%, -2.1 eq) | MAGPIE: 🟠 Medium (3.0%, -6.2 eq)
- **Optimal (Macondo):** `N2 PSEUD` (35, lv `EI`)
- **Optimal (MAGPIE):** `N1 UPSIDE` (33, lv `E`)
- **Coaching:** Playing F6 UP conceded substantial immediate score to preserve DEEIS; finding N2 PSEUD or N1 UPSIDE would have banked key points without giving up board position.

| 2-Ply Sim Metric | Played: `F6 UP` (`DEEIS`) | Macondo Opt: `N2 PSEUD` (`EI`) | MAGPIE Opt: `N1 UPSIDE` (`E`) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 16 | 35 | 33 |
| **Static Leave Value** | +15.7 | +0.5 | +1.8 |
| **Opp Next Turn (Bingo %)** | 39.9 (17.0%) | 40.8 (17.0%) | 45.4 (17.5%) |
| **Your Next Turn (Bingo %)** | 53.7 (40.6%) | 37.3 (17.5%) | 43.4 (19.6%) |
| **2-Ply Win % / Equity** | 58.8% / +32.4 | 58.8% / +32.2 | 58.5% / +31.5 |

<details>
<summary>Boards on Turn 5 — Played (Medium): <code>F6 UP</code> (16) | Macondo Optimal: <code>N2 PSEUD</code> (35) | MAGPIE Optimal: <code>N1 UPSIDE</code> (33) | Rack: <code>DEEIPSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

**Played (Medium):** `F6 UP` (16)

![Turn 5 Board (Played (Medium)): F6 UP](./boards/turn-05-played-F6-UP.svg)

**Macondo Optimal:** `N2 PSEUD` (35)

![Turn 5 Board (Macondo Optimal): N2 PSEUD](./boards/turn-05-N2-PSEUD.svg)

**MAGPIE Optimal:** `N1 UPSIDE` (33)

![Turn 5 Board (MAGPIE Optimal): N1 UPSIDE](./boards/turn-05-N1-UPSIDE.svg)

</details>

### Turn 6 (`ADEEIRS` — Early, Bag: 50)

- **Played:** `14F DEARIES` (69) — Macondo: 🟠 Medium (5.5%, -12.2 eq) | MAGPIE: ❌ Large (7.1%, -14.8 eq)
- **Optimal (Macondo):** `N3 READIES` (73)
- **Optimal (MAGPIE):** `N3 DEARIES` (72)
- **Coaching:** Playing 14F DEARIES gave up 3 to 4 points relative to N3 READIES and unnecessarily opened the H15 triple-word lane, increasing opponent scoring counterplay.

| 2-Ply Sim Metric | Played: `14F DEARIES` | Macondo Opt: `N3 READIES` | MAGPIE Opt: `N3 DEARIES` |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 69 | 73 | 72 |
| **Static Leave Value** | +0.0 | +0.0 | +0.0 |
| **Opp Next Turn (Bingo %)** | 55.2 (20.5%) | 49.5 (17.6%) | 47.9 (17.5%) |
| **Your Next Turn (Bingo %)** | 46.3 (19.2%) | 42.7 (16.3%) | 41.8 (16.3%) |
| **2-Ply Win % / Equity** | 70.9% / +61.2 | 73.9% / +67.2 | 73.7% / +66.9 |

<details>
<summary>Boards on Turn 6 — Played (Large): <code>14F DEARIES</code> (69) | Macondo Optimal: <code>N3 READIES</code> (73) | MAGPIE Optimal: <code>N3 DEARIES</code> (72) | Rack: <code>ADEEIRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

**Played (Large):** `14F DEARIES` (69)

![Turn 6 Board (Played (Large)): 14F DEARIES](./boards/turn-06-played-14F-DEARIES.svg)

**Macondo Optimal:** `N3 READIES` (73)

![Turn 6 Board (Macondo Optimal): N3 READIES](./boards/turn-06-N3-READIES.svg)

**MAGPIE Optimal:** `N3 DEARIES` (72)

![Turn 6 Board (MAGPIE Optimal): N3 DEARIES](./boards/turn-06-N3-DEARIES.svg)

</details>

### Turn 7 (`?ENNNTT` — Middle, Bag: 40)

- **Played:** `10E TENT` (12, lv `?NN`) — Macondo: 🟡 Small (2.0%, -3.3 eq) | MAGPIE: 🟠 Medium (3.0%, -7.0 eq)
- **Optimal (Macondo):** `N3 NETT` (17, lv `?NN`)
- **Optimal (MAGPIE):** `N1 TENT` (19, lv `?NN`)
- **Coaching:** Playing 10E TENT gave away immediate points compared to N3 NETT or N1 TENT while retaining the exact same ?NN blank leave.

| 2-Ply Sim Metric | Played: `10E TENT` (`?NN`) | Macondo Opt: `N3 NETT` (`?NN`) | MAGPIE Opt: `N1 TENT` (`?NN`) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 12 | 17 | 19 |
| **Static Leave Value** | +21.3 | +21.3 | +21.3 |
| **Opp Next Turn (Bingo %)** | 39.0 (11.2%) | 39.2 (10.4%) | 43.1 (11.3%) |
| **Your Next Turn (Bingo %)** | 56.5 (50.0%) | 48.8 (42.9%) | 52.1 (43.6%) |
| **2-Ply Win % / Equity** | 61.1% / +38.8 | 61.1% / +38.8 | 61.2% / +39.4 |

<details>
<summary>Boards on Turn 7 — Played (Medium): <code>10E TENT</code> (12) | Macondo Optimal: <code>N3 NETT</code> (17) | MAGPIE Optimal: <code>N1 TENT</code> (19) | Rack: <code>?ENNNTT</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

**Played (Medium):** `10E TENT` (12)

![Turn 7 Board (Played (Medium)): 10E TENT](./boards/turn-07-played-10E-TENT.svg)

**Macondo Optimal:** `N3 NETT` (17)

![Turn 7 Board (Macondo Optimal): N3 NETT](./boards/turn-07-N3-NETT.svg)

**MAGPIE Optimal:** `N1 TENT` (19)

![Turn 7 Board (MAGPIE Optimal): N1 TENT](./boards/turn-07-N1-TENT.svg)

</details>

### Turn 8 (`?EMNNTU` — Middle, Bag: 33)

- **Played:** `A2 UNMEaNT` (95) — ✅ Optimal
- **Optimal:** `A2 UNMEaNT` (95)
- **Coaching:** A2 UNMEaNT is the optimal blank bingo, taking full advantage of the open board.

<details>
<summary>Board on Turn 8 — Optimal (Played): <code>A2 UNMEaNT</code> (95) | Rack: <code>?EMNNTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: A2 UNMEaNT](./boards/turn-08-A2-UNMEaNT.svg)

</details>

### Turn 9 (`EGRSTUY` — Middle, Bag: 24)

- **Played:** `B2 GUY` (29, lv `ERST`) — ✅ Optimal
- **Optimal:** `B2 GUY` (29, lv `ERST`)
- **Coaching:** B2 GUY cleanly disposes of tile friction while retaining a strong ERST leave.

<details>
<summary>Board on Turn 9 — Optimal (Played): <code>B2 GUY</code> (29) | Rack: <code>EGRSTUY</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: B2 GUY](./boards/turn-09-B2-GUY.svg)

</details>

### Turn 10 (`AENORST` — Middle, Bag: 16)

- **Played:** `N2 TREASON` (79) — ✅ Optimal
- **Optimal (Macondo):** `N2 TREASON` (79)
- **Optimal (MAGPIE):** `D8 ROS(I)NATE` (75)
- **Coaching:** N2 TREASON is an optimal bingo that pushes the advantage past 60 points.

<details>
<summary>Boards on Turn 10 — Played (Optimal): <code>N2 TREASON</code> (79) | MAGPIE Optimal: <code>D8 ROS(I)NATE</code> (75) | Rack: <code>AENORST</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Played (Optimal):** `N2 TREASON` (79)

![Turn 10 Board (Played (Optimal)): N2 TREASON](./boards/turn-10-played-N2-TREASON.svg)

**MAGPIE Optimal:** `D8 ROS(I)NATE` (75)

![Turn 10 Board (MAGPIE Optimal): D8 ROS(I)NATE](./boards/turn-10-D8-ROSINATE.svg)

</details>

### Turn 11 (`DFJLORW` — EarlyPE, Bag: 5)

- **Played:** `8L FO(N)D` (36, lv `JLRW`) — Macondo: 🟡 Small (+1 pts, -1.0 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `O7 WOF` (38, lv `DJLR`)
- **Optimal (MAGPIE):** `C11 (P)ROW` (18, lv `DFJL`)
- **Coaching:** With a large score advantage, 8L FO(N)D locks down the win despite minor engine divergence between maximum defense via C11 (P)ROW and direct scoring via O7 WOF.

| 2-Ply Sim Metric | Played: `8L FO(N)D` (`JLRW`) | Macondo Opt: `O7 WOF` (`DJLR`) | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 36 | 38 | -2 |
| **Static Leave Value** | -9.4 | -8.7 | -0.8 |
| **Opp Next Turn (Bingo %)** | 31.4 (12.0%) | 31.5 (12.0%) | +0.0 pts (+0.0% bingo) |
| **Your Next Turn (Bingo %)** | 37.5 (0.0%) | 35.2 (0.2%) | +2.3 pts (-0.2% bingo) |
| **2-Ply Win % / Equity** | 99.7% / +19.4 | 99.6% / +21.0 | +0.0% / -1.6 |

<details>
<summary>Boards on Turn 11 — Played (Small): <code>8L FO(N)D</code> (36) | Macondo Optimal: <code>O7 WOF</code> (38) | MAGPIE Optimal: <code>C11 (P)ROW</code> (18) | Rack: <code>DFJLORW</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Played (Small):** `8L FO(N)D` (36)

![Turn 11 Board (Played (Small)): 8L FO(N)D](./boards/turn-11-played-8L-FOND.svg)

**Macondo Optimal:** `O7 WOF` (38)

![Turn 11 Board (Macondo Optimal): O7 WOF](./boards/turn-11-O7-WOF.svg)

**MAGPIE Optimal:** `C11 (P)ROW` (18)

![Turn 11 Board (MAGPIE Optimal): C11 (P)ROW](./boards/turn-11-C11-PROW.svg)

</details>

### Turn 12 (`IJLORRW` — Endgame, Bag: 0)

- **Played:** `7M J(O)` (34, lv `ILORRW`) — ✅ Optimal
- **Optimal:** `7M J(O)` (34, lv `ILORRW`)
- **Coaching:** 7M J(O) efficiently unloads the heavy J tile in the endgame transition.

<details>
<summary>Board on Turn 12 — Optimal (Played): <code>7M J(O)</code> (34) | Rack: <code>IJLORRW</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: 7M J(O)](./boards/turn-12-7M-JO.svg)

</details>

### Turn 13 (`ILORRW` — Endgame, Bag: 0)

- **Played:** `13E LOW(E)` (23, lv `IRR`) — ✅ Optimal
- **Optimal:** `13E LOW(E)` (23, lv `IRR`)
- **Coaching:** 13E LOW(E) cleanly closes out the board to wrap up the victory.

<details>
<summary>Board on Turn 13 — Optimal (Played): <code>13E LOW(E)</code> (23) | Rack: <code>ILORRW</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: 13E LOW(E)](./boards/turn-13-13E-LOWE.svg)

</details>
