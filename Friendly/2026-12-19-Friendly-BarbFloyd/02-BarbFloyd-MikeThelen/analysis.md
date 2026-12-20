# Scrabble Game Analysis: Barb Floyd vs. Mike Thelen

- **Final Score:** Barb Floyd 338 – Mike Thelen 510
- **Lexicon:** `CSW24`
- **Individual Engine Reports:** [Macondo (`v1.0.2-10-gdefa396b`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 4 | 2.6% | 6/2/1 | 3.20 | 1762 | 3 |
| MAGPIE | MikeThelen | 13 | 5 | 2.0% | 3/2/1 | 2.60 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | Early (81) | `CIINUUV` | `F3 UNICU(M)` (16, lv `IV`) | 🟡 Small: `F6 CU(M)IN` (17, 0.3%) | 🟡 Suboptimal: `F6 CU(M)IN` (17, 0.0%) |
| 2 | Early (69) | `?EFIIVV` | `D2 VIV(E)` (20, lv `?EFI`) | ❌ Large: `D8 (R)EVIVIFy` (82, 14.3%) | ❌ Large: `D8 (R)EVIVIFy` (82, 11.9%) |
| 3 | Early (65) | `?AEFILN` | `4H FINALEs` (89) | 🟡 Small: `4H FEALINg` (89, 2.3%) | 🟠 Medium: `4H FEALINg` (89, 3.8%) |
| 4 | Early (56) | `AAEOOOU` | `2J (Z)OAEA` (28, lv `OOU`) | 🟠 Medium: `2J (Z)OOEA` (28, 4.1%) | 🟡 Small: `2J (Z)OOEA` (28, 2.3%) |
| 5 | Early (50) | `DILLOOU` | `H1 LOO(FA)` (24, lv `DILU`) | ✅ Optimal | ✅ Optimal |
| 6 | Middle (43) | `DIILORU` | `11D U(T)ILIDOR` (68) | ✅ Optimal | ✅ Optimal |
| 7 | Middle (34) | `AAGPTTX` | `D10 T(U)X` (26, lv `AAGPT`) | 🟠 Medium: `10H GAP` (28, 3.9%) | 🟠 Medium: `10H TAPA` (29, 3.4%) |
| 8 | Middle (28) | `AAGJPTY` | `10J JAG` (54, lv `APTY`) | 🟡 Small: `10J JAGA` (55, 1.0%) | ✅ Optimal |
| 9 | Middle (21) | `AOOPTWY` | `M10 AW(R)Y` (32, lv `OOPT`) | 🟡 Small: `N12 YOOP` (26, 0.8%) | 🟡 Small: `N8 WOOPY` (23, 2.5%) |
| 10 | Middle (13) | `AIOOPST` | `K1 P(O)T(A)S(H)` (42, lv `AIOO`) | 🟡 Small: `C12 OOP` (19, 1.7%) | 🟡 Small: `13E POT(T)OS` (28, 2.3%) |
| 11 | EarlyPE (7) | `AFGIOOY` | `14B GOOFY` (60, lv `AI`) | ✅ Optimal | ✅ Optimal |
| 12 | Endgame (0) | `?AEEEIK` | `3M KAE` (33, lv `?EEI`) | ✅ Optimal | ✅ Optimal |
| 13 | Endgame (0) | `?EEI` | `7L EIdE` (10) | 🟡 Small: `13K aI(Y)EE` (12, +2 pts) | 🟡 Suboptimal: `13K aI(Y)EE` (12, +2 pts) |

---

## High-Level Summary

Mike Thelen lost the game 510 to 338 against Barb Floyd, hampered by multiple medium and large engine-flagged mistakes across 13 turns. Macondo estimated an ELO of 1762 with an average win loss of 2.6%, while MAGPIE recorded an average win loss of 2.0%. The game swung heavily on early missed scoring opportunities and structural rack management errors.

## Key Mistake Patterns & Top Takeaways

1. Failing to convert high-scoring bingo options, such as missing (R)EVIVIFy on turn 2, severely degrades win equity and surrenders board momentum.
2. Careless vowel management and duplicate vowel retention on dense racks lead to stagnant scoring and medium-severity losses.
3. In endgame transitions, precise tile tracking and point-maximizing plays are required to avoid leaking incremental points.

## Clock & Time-Trouble Review

No clock times were recorded in the game data, so time trouble analysis is unavailable.

## Turn-by-Turn Coaching Notes

### Turn 1 (`CIINUUV` — Early, Bag: 81)

- **Played:** `F3 UNICU(M)` (16, lv `IV`) — Macondo: 🟡 Small (0.3%, -0.7 eq) | MAGPIE: 🟡 Suboptimal (0.0%)
- **Optimal:** `F6 CU(M)IN` (17, lv `IUV`)
- **Coaching:** Both engines agree that F3 UNICU(M) for 16 points is nearly optimal, conceding a negligible loss compared to F6 CU(M)IN while retaining the I and V.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>F6 CU(M)IN</code> (17) | Rack: <code>CIINUUV</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: F6 CU(M)IN](./boards/turn-01-F6-CUMIN.svg)

</details>

### Turn 2 (`?EFIIVV` — Early, Bag: 69)

- **Played:** `D2 VIV(E)` (20, lv `?EFI`) — Macondo: ❌ Large (14.3%, -32.1 eq) | MAGPIE: ❌ Large (11.9%, -27.2 eq)
- **Optimal:** `D8 (R)EVIVIFy` (82)
- **Coaching:** Both engines penalize D2 VIV(E) heavily as a large mistake for 20 points, missing the massive 82-point bingo option D8 (R)EVIVIFy.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>D8 (R)EVIVIFy</code> (82) | Rack: <code>?EFIIVV</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: D8 (R)EVIVIFy](./boards/turn-02-D8-REVIVIFy.svg)

</details>

### Turn 3 (`?AEFILN` — Early, Bag: 65)

- **Played:** `4H FINALEs` (89) — Macondo: 🟡 Small (2.3%, -4.2 eq) | MAGPIE: 🟠 Medium (3.8%, -7.9 eq)
- **Optimal:** `4H FEALINg` (89)
- **Coaching:** 4H FINALEs for 89 points is nearly identical to the engine top line 4H FEALINg, with Macondo grading it a small loss and MAGPIE a medium loss.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>4H FEALINg</code> (89) | Rack: <code>?AEFILN</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: 4H FEALINg](./boards/turn-03-4H-FEALINg.svg)

</details>

### Turn 4 (`AAEOOOU` — Early, Bag: 56)

- **Played:** `2J (Z)OAEA` (28, lv `OOU`) — Macondo: 🟠 Medium (4.1%, -8.8 eq) | MAGPIE: 🟡 Small (2.3%, -5.5 eq)
- **Optimal:** `2J (Z)OOEA` (28, lv `AOU`)
- **Coaching:** 2J (Z)OAEA for 28 points is a slight sub-optimal choice relative to 2J (Z)OOEA, resulting in minor vowel concentration on the rack.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>2J (Z)OOEA</code> (28) | Rack: <code>AAEOOOU</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: 2J (Z)OOEA](./boards/turn-04-2J-ZOOEA.svg)

</details>

### Turn 5 (`DILLOOU` — Early, Bag: 50)

- **Played:** `H1 LOO(FA)` (24, lv `DILU`) — ✅ Optimal
- **Optimal:** `H1 LOO(FA)` (24, lv `DILU`)
- **Coaching:** Both engines rate H1 LOO(FA) for 24 points as fully optimal, preserving a flexible DILU leave.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>H1 LOO(FA)</code> (24) | Rack: <code>DILLOOU</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: H1 LOO(FA)](./boards/turn-05-H1-LOOFA.svg)

</details>

### Turn 6 (`DIILORU` — Middle, Bag: 43)

- **Played:** `11D U(T)ILIDOR` (68) — ✅ Optimal
- **Optimal:** `11D U(T)ILIDOR` (68)
- **Coaching:** 11D U(T)ILIDOR for 68 points is unanimously recognized by both engines as the optimal bingo execution.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>11D U(T)ILIDOR</code> (68) | Rack: <code>DIILORU</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: 11D U(T)ILIDOR](./boards/turn-06-11D-UTILIDOR.svg)

</details>

### Turn 7 (`AAGPTTX` — Middle, Bag: 34)

- **Played:** `D10 T(U)X` (26, lv `AAGPT`) — Macondo: 🟠 Medium (3.9%, -7.6 eq) | MAGPIE: 🟠 Medium (3.4%, -7.0 eq)
- **Optimal (Macondo):** `10H GAP` (28, lv `ATTX`)
- **Optimal (MAGPIE):** `10H TAPA` (29, lv `GTX`)
- **Coaching:** D10 T(U)X for 26 points is flagged as a medium mistake by both engines, though they diverge on the exact alternative between 10H GAP and 10H TAPA.

<details>
<summary>Boards on Turn 7 — Macondo: <code>10H GAP</code> (28) | MAGPIE: <code>10H TAPA</code> (29) | Rack: <code>AAGPTTX</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

**Macondo Optimal:** `10H GAP` (28)

![Turn 7 Board (Macondo): 10H GAP](./boards/turn-07-10H-GAP.svg)

**MAGPIE Optimal:** `10H TAPA` (29)

![Turn 7 Board (MAGPIE): 10H TAPA](./boards/turn-07-10H-TAPA.svg)

</details>

### Turn 8 (`AAGJPTY` — Middle, Bag: 28)

- **Played:** `10J JAG` (54, lv `APTY`) — Macondo: 🟡 Small (1.0%, -1.4 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `10J JAGA` (55, lv `PTY`)
- **Optimal (MAGPIE):** `10J JAG` (54, lv `APTY`)
- **Coaching:** 10J JAG for 54 points is viewed as optimal by MAGPIE while Macondo prefers the slight extension 10J JAGA for one more point.

<details>
<summary>Boards on Turn 8 — Macondo: <code>10J JAGA</code> (55) | MAGPIE: <code>10J JAG</code> (54) | Rack: <code>AAGJPTY</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

**Macondo Optimal:** `10J JAGA` (55)

![Turn 8 Board (Macondo): 10J JAGA](./boards/turn-08-10J-JAGA.svg)

**MAGPIE Optimal:** `10J JAG` (54)

![Turn 8 Board (MAGPIE): 10J JAG](./boards/turn-08-10J-JAG.svg)

</details>

### Turn 9 (`AOOPTWY` — Middle, Bag: 21)

- **Played:** `M10 AW(R)Y` (32, lv `OOPT`) — Macondo: 🟡 Small (0.8%, -0.2 eq) | MAGPIE: 🟡 Small (2.5%, -1.6 eq)
- **Optimal (Macondo):** `N12 YOOP` (26, lv `ATW`)
- **Optimal (MAGPIE):** `N8 WOOPY` (23, lv `AT`)
- **Coaching:** M10 AW(R)Y for 32 points is considered a small loss by both engines, which prefer alternate placements like N12 YOOP or N8 WOOPY for defensive control.

<details>
<summary>Boards on Turn 9 — Macondo: <code>N12 YOOP</code> (26) | MAGPIE: <code>N8 WOOPY</code> (23) | Rack: <code>AOOPTWY</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `N12 YOOP` (26)

![Turn 9 Board (Macondo): N12 YOOP](./boards/turn-09-N12-YOOP.svg)

**MAGPIE Optimal:** `N8 WOOPY` (23)

![Turn 9 Board (MAGPIE): N8 WOOPY](./boards/turn-09-N8-WOOPY.svg)

</details>

### Turn 10 (`AIOOPST` — Middle, Bag: 13)

- **Played:** `K1 P(O)T(A)S(H)` (42, lv `AIOO`) — Macondo: 🟡 Small (1.7%, -22.5 eq) | MAGPIE: 🟡 Small (2.3%)
- **Optimal (Macondo):** `C12 OOP` (19, lv `AIST`)
- **Optimal (MAGPIE):** `13E POT(T)OS` (28, lv `AI`)
- **Coaching:** K1 P(O)T(A)S(H) for 42 points is flagged as a small equity loss by both engines in favor of recycling vowels with lower-scoring setups.

<details>
<summary>Boards on Turn 10 — Macondo: <code>C12 OOP</code> (19) | MAGPIE: <code>13E POT(T)OS</code> (28) | Rack: <code>AIOOPST</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `C12 OOP` (19)

![Turn 10 Board (Macondo): C12 OOP](./boards/turn-10-C12-OOP.svg)

**MAGPIE Optimal:** `13E POT(T)OS` (28)

![Turn 10 Board (MAGPIE): 13E POT(T)OS](./boards/turn-10-13E-POTTOS.svg)

</details>

### Turn 11 (`AFGIOOY` — EarlyPE, Bag: 7)

- **Played:** `14B GOOFY` (60, lv `AI`) — ✅ Optimal
- **Optimal:** `14B GOOFY` (60, lv `AI`)
- **Coaching:** Both engines agree that 14B GOOFY for 60 points is the optimal scoring play to close out the pre-endgame.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>14B GOOFY</code> (60) | Rack: <code>AFGIOOY</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: 14B GOOFY](./boards/turn-11-14B-GOOFY.svg)

</details>

### Turn 12 (`?AEEEIK` — Endgame, Bag: 0)

- **Played:** `3M KAE` (33, lv `?EEI`) — ✅ Optimal
- **Optimal:** `3M KAE` (33, lv `?EEI`)
- **Coaching:** 3M KAE for 33 points is universally rated as the optimal endgame continuation for the given rack.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>3M KAE</code> (33) | Rack: <code>?AEEEIK</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: 3M KAE](./boards/turn-12-3M-KAE.svg)

</details>

### Turn 13 (`?EEI` — Endgame, Bag: 0)

- **Played:** `7L EIdE` (10) — Macondo: 🟡 Small (+2 pts) | MAGPIE: 🟡 Suboptimal (+2 pts, -2.0 eq)
- **Optimal:** `13K aI(Y)EE` (12)
- **Coaching:** 7L EIdE for 10 points is a minor sub-optimal endgame play, missing 13K aI(Y)EE by two points.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>13K aI(Y)EE</code> (12) | Rack: <code>?EEI</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: 13K aI(Y)EE](./boards/turn-13-13K-aIYEE.svg)

</details>
