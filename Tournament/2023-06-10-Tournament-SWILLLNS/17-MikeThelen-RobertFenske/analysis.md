# Scrabble Game Analysis: Mike Thelen vs. Robert Fenske

- **Final Score:** Mike Thelen 448 – Robert Fenske 364
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 4 | 0.7% | 8/0/1 | 2.60 | 1850 | 3 |
| MAGPIE | MikeThelen | 13 | 4 | 0.8% | 7/0/0 | 1.40 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `EEORSTT` | `8G ROSETTE` (66) | 🟡 Small: `8D TETROSE` (66, 0.4%) | ✅ Optimal | 24:01 |
| 2 | Early (79) | `?ILOOTW` | `M3 WOOLI(E)sT` (72) | ✅ Optimal | ✅ Optimal | 22:50 |
| 3 | Early (68) | `BILMNRR` | `5I LIMB(O)` (18, lv `NRR`) | 🟡 Small: `4L N(O)RM` (18, 0.7%) | 🟡 Small: `4L N(O)RM` (18, 1.2%) | - |
| 4 | Early (60) | `AHNRRRY` | `H7 (LO)RRY` (8, lv `AHNR`) | 🟡 Small: `N9 HARRY` (21, 1.8%) | 🟡 Small: `N9 HARRY` (21, 1.7%) | 18:52 |
| 5 | Early (50) | `ACFHINR` | `A5 FRANC(S)` (33, lv `HI`) | 🟡 Small: `A10 (S)HARIF` (39, 1.6%) | 🟡 Small: `A10 (S)HARIF` (39, 2.5%) | - |
| 6 | Middle (42) | `AEHINOQ` | `O1 QI` (36, lv `AEHNO`) | 🟡 Small: `O1 HONE` (38, 1.5%) | 🟡 Small: `O1 HONE` (38, 1.7%) | 15:05 |
| 7 | Middle (36) | `?AAEHNO` | `A12 (J)ANE` (33, lv `?AHO`) | ✅ Optimal (`4C cHOANAE`, 72) | 🟡 Small: `4C cHOANAE` (72, 0.9%) | 13:04 |
| 8 | Middle (29) | `?AHHNOO` | `4J OH` (14, lv `?AHNO`) | 🟡 Small: `D14 OH` (20, 0.5%) | 🟡 Small: `D14 OH` (20, 1.1%) | 10:30 |
| 9 | Middle (24) | `?AEHNOY` | `N10 HONEY` (52, lv `?A`) | ✅ Optimal | ✅ Optimal | 8:53 |
| 10 | Middle (12) | `?ABEFGN` | `D14 EF` (20, lv `?ABGN`) | 🟡 Small: `K10 BANG` (29, 0.5%) | 🟡 Small: `K10 BANG` (29, 0.8%) | 6:23 |
| 11 | EarlyPE (6) | `?ABGKNU` | `O8 BUsK` (39, lv `AGN`) | 🟡 Small: `K10 BANG` (29, 0.1%) | 🟡 Suboptimal: `K10 BANG` (29, 0.4%) | 3:15 |
| 12 | Endgame (0) | `AGGINWZ` | `3A W(I)Z` (30, lv `AGGIN`) | ❌ Large: `5A (FA)ZING` (38, +26 pts) | 🟡 Suboptimal: `5A (FA)ZING` (38, +26 pts) | ⏱️ 1:13 |
| 13 | Endgame (0) | `AGGIN` | `4B (V)ANG` (27, lv `GI`) | ✅ Optimal | ✅ Optimal | ⏱️ 0:23 |

---

## High-Level Summary

Mike Thelen defeated Robert Fenske 448-364 in a game featuring several sub-optimal plays and a large endgame error. Both engines flagged multiple small inaccuracies, resulting in a Macondo mistake index of 2.60 and an estimated Elo of 1850. The final margin was preserved through solid mid-game conversion despite tactical misses in the pre-endgame and endgame phases.

## Key Mistake Patterns & Top Takeaways

1. Prioritize board geometry and high-scoring bingo lines over defensive or restricted dumps, such as missing cHOANAE on turn 7.
2. Manage time effectively entering the endgame to avoid large point losses under pressure, as seen on turn 12.
3. Balance rack leaves carefully to retain flexibility, avoiding restrictive consonant clusters like NRR or AGGIN when better alternatives exist.

## Clock & Time-Trouble Review

Clock management deteriorated late in the game, dropping into severe time trouble with 1:13 remaining on turn 12 and 0:23 on turn 13. The large mistake on turn 12 directly coincided with this time pressure.

## Turn-by-Turn Coaching Notes

### Turn 1 (`EEORSTT` — Early, Bag: 86 | Clock: 24:01)

- **Played:** `8G ROSETTE` (66) — Macondo: 🟡 Small (0.4%, -0.9 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `8D TETROSE` (66)
- **Optimal (MAGPIE):** `8G ROSETTE` (66)
- **Coaching:** Macondo slightly prefers 8D TETROSE for equity, but 8G ROSETTE shares the same score and adequate leave handling.

<details>
<summary>Boards on Turn 1 — Macondo: <code>8D TETROSE</code> (66) | MAGPIE: <code>8G ROSETTE</code> (66) | Rack: <code>EEORSTT</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

**Macondo Optimal:** `8D TETROSE` (66)

![Turn 1 Board (Macondo): 8D TETROSE](./boards/turn-01-8D-TETROSE.svg)

**MAGPIE Optimal:** `8G ROSETTE` (66)

![Turn 1 Board (MAGPIE): 8G ROSETTE](./boards/turn-01-8G-ROSETTE.svg)

</details>

### Turn 2 (`?ILOOTW` — Early, Bag: 79 | Clock: 22:50)

- **Played:** `M3 WOOLI(E)sT` (72) — ✅ Optimal
- **Optimal:** `M3 WOOLI(E)sT` (72)
- **Coaching:** Both engines agree that M3 WOOLI(E)sT is the optimal use of the blank tile for maximum scoring.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>M3 WOOLI(E)sT</code> (72) | Rack: <code>?ILOOTW</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: M3 WOOLI(E)sT](./boards/turn-02-M3-WOOLIEsT.svg)

</details>

### Turn 3 (`BILMNRR` — Early, Bag: 68)

- **Played:** `5I LIMB(O)` (18, lv `NRR`) — Macondo: 🟡 Small (0.7%, -5.5 eq) | MAGPIE: 🟡 Small (1.2%)
- **Optimal:** `4L N(O)RM` (18, lv `BILR`)
- **Coaching:** 5I LIMB(O) maintains a small loss compared to 4L N(O)RM while dumping heavy consonants from the NRR leave.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>4L N(O)RM</code> (18) | Rack: <code>BILMNRR</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: 4L N(O)RM](./boards/turn-03-4L-NORM.svg)

</details>

### Turn 4 (`AHNRRRY` — Early, Bag: 60 | Clock: 18:52)

- **Played:** `H7 (LO)RRY` (8, lv `AHNR`) — Macondo: 🟡 Small (1.8%, -8.8 eq) | MAGPIE: 🟡 Small (1.7%, -8.1 eq)
- **Optimal:** `N9 HARRY` (21, lv `NR`)
- **Coaching:** H7 (LO)RRY scores minimally, but N9 HARRY was available to secure higher points and a cleaner leave.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>N9 HARRY</code> (21) | Rack: <code>AHNRRRY</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: N9 HARRY](./boards/turn-04-N9-HARRY.svg)

</details>

### Turn 5 (`ACFHINR` — Early, Bag: 50)

- **Played:** `A5 FRANC(S)` (33, lv `HI`) — Macondo: 🟡 Small (1.6%, -5.9 eq) | MAGPIE: 🟡 Small (2.5%, -9.4 eq)
- **Optimal:** `A10 (S)HARIF` (39, lv `CN`)
- **Coaching:** A5 FRANC(S) is a functional scoring play, though A10 (S)HARIF offered more equity and points.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>A10 (S)HARIF</code> (39) | Rack: <code>ACFHINR</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: A10 (S)HARIF](./boards/turn-05-A10-SHARIF.svg)

</details>

### Turn 6 (`AEHINOQ` — Middle, Bag: 42 | Clock: 15:05)

- **Played:** `O1 QI` (36, lv `AEHNO`) — Macondo: 🟡 Small (1.5%, -5.7 eq) | MAGPIE: 🟡 Small (1.7%, -2.7 eq)
- **Optimal:** `O1 HONE` (38, lv `AIQ`)
- **Coaching:** O1 QI correctly deploys the Q into a scoring slot, matching engine preferences closely against O1 HONE.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>O1 HONE</code> (38) | Rack: <code>AEHINOQ</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: O1 HONE](./boards/turn-06-O1-HONE.svg)

</details>

### Turn 7 (`?AAEHNO` — Middle, Bag: 36 | Clock: 13:04)

- **Played:** `A12 (J)ANE` (33, lv `?AHO`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (0.9%, -3.0 eq)
- **Optimal:** `4C cHOANAE` (72)
- **Coaching:** A12 (J)ANE misses the available 72-point bingo 4C cHOANAE, representing a missed opportunity for a massive swing.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>4C cHOANAE</code> (72) | Rack: <code>?AAEHNO</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: 4C cHOANAE](./boards/turn-07-4C-cHOANAE.svg)

</details>

### Turn 8 (`?AHHNOO` — Middle, Bag: 29 | Clock: 10:30)

- **Played:** `4J OH` (14, lv `?AHNO`) — Macondo: 🟡 Small (0.5%, -6.7 eq) | MAGPIE: 🟡 Small (1.1%, -11.8 eq)
- **Optimal:** `D14 OH` (20, lv `?AHNO`)
- **Coaching:** 4J OH is a minor conservative play compared to D14 OH, incurring a small equity loss.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>D14 OH</code> (20) | Rack: <code>?AHHNOO</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: D14 OH](./boards/turn-08-D14-OH.svg)

</details>

### Turn 9 (`?AEHNOY` — Middle, Bag: 24 | Clock: 8:53)

- **Played:** `N10 HONEY` (52, lv `?A`) — ✅ Optimal
- **Optimal:** `N10 HONEY` (52, lv `?A`)
- **Coaching:** N10 HONEY is recognized by both engines as the optimal scoring and leave-management play.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>N10 HONEY</code> (52) | Rack: <code>?AEHNOY</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: N10 HONEY](./boards/turn-09-N10-HONEY.svg)

</details>

### Turn 10 (`?ABEFGN` — Middle, Bag: 12 | Clock: 6:23)

- **Played:** `D14 EF` (20, lv `?ABGN`) — Macondo: 🟡 Small (0.5%, -7.0 eq) | MAGPIE: 🟡 Small (0.8%)
- **Optimal:** `K10 BANG` (29, lv `?EF`)
- **Coaching:** D14 EF secures a modest score while holding the blank, though K10 BANG was marginally preferred.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>K10 BANG</code> (29) | Rack: <code>?ABEFGN</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: K10 BANG](./boards/turn-10-K10-BANG.svg)

</details>

### Turn 11 (`?ABGKNU` — EarlyPE, Bag: 6 | Clock: 3:15)

- **Played:** `O8 BUsK` (39, lv `AGN`) — Macondo: 🟡 Small (0.1%, -0.8 eq) | MAGPIE: 🟡 Suboptimal (0.4%, -2.2 eq)
- **Optimal:** `K10 BANG` (29, lv `?KU`)
- **Coaching:** O8 BUsK transitions effectively into the pre-endgame phase, with MAGPIE noting a minor sub-optimal rating versus K10 BANG.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>K10 BANG</code> (29) | Rack: <code>?ABGKNU</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: K10 BANG](./boards/turn-11-K10-BANG.svg)

</details>

### Turn 12 (`AGGINWZ` — Endgame, Bag: 0 | Clock: ⏱️ 1:13)

- **Played:** `3A W(I)Z` (30, lv `AGGIN`) — Macondo: ❌ Large (+26 pts) | MAGPIE: 🟡 Suboptimal (+26 pts, -26.0 eq)
- **Optimal:** `5A (FA)ZING` (38, lv `AGW`)
- **Coaching:** Played under time pressure, 3A W(I)Z misses 5A (FA)ZING, resulting in a large 26-point swing loss in the endgame.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>5A (FA)ZING</code> (38) | Rack: <code>AGGINWZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: 5A (FA)ZING](./boards/turn-12-5A-FAZING.svg)

</details>

### Turn 13 (`AGGIN` — Endgame, Bag: 0 | Clock: ⏱️ 0:23)

- **Played:** `4B (V)ANG` (27, lv `GI`) — ✅ Optimal
- **Optimal:** `4B (V)ANG` (27, lv `GI`)
- **Coaching:** 4B (V)ANG is recognized by both engines as the optimal concluding play to empty the rack.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>4B (V)ANG</code> (27) | Rack: <code>AGGIN</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: 4B (V)ANG](./boards/turn-13-4B-VANG.svg)

</details>
