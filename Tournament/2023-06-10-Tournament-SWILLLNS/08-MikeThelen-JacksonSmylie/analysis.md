# Scrabble Game Analysis: Mike Thelen vs. Jackson Smylie

- **Final Score:** Mike Thelen 363 – Jackson Smylie 414
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 7 | 1.9% | 4/1/1 | 2.30 | 1900 | 1 |
| MAGPIE | MikeThelen | 13 | 6 | 1.8% | 3/2/1 | 2.60 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `ADORSXY` | `8G DOXY` (30, lv `ARS`) | ✅ Optimal | ✅ Optimal | 24:11 |
| 2 | Early (79) | `AALRSUV` | `6E VA(T)U` (9, lv `ALRS`) | 🟡 Small: `I6 VA(X)` (14, 2.7%) | 🟡 Small: `I6 VA(X)` (14, 1.1%) | 21:45 |
| 3 | Early (74) | `AJLLNRS` | `K9 RAJ` (33, lv `LLNS`) | ✅ Optimal | 🟡 Suboptimal: `K9 LARN` (21, 0.5%) | - |
| 4 | Early (71) | `ILLNORS` | `5H NILL` (10, lv `ORS`) | 🟡 Small: `11K (J)ILL` (11, 0.3%) | ✅ Optimal | - |
| 5 | Early (62) | `DGORSST` | `1L (W)ORD` (24, lv `GSST`) | ❌ Large: `L10 GOD` (32, 11.2%) | ❌ Large: `L10 GOD` (32, 11.6%) | 15:34 |
| 6 | Early (52) | `EGISSTT` | `8L TE(d)S` (12, lv `GIST`) | 🟠 Medium: `O7 TEGS` (20, 5.2%) | 🟠 Medium: `O7 TEGS` (20, 4.2%) | 13:39 |
| 7 | Middle (44) | `GIOSTTU` | `O11 T(R)OUT` (15, lv `GIS`) | 🟡 Small: `O11 G(R)OUT` (18, 2.8%) | 🟠 Medium: `O11 G(R)OUT` (18, 4.0%) | - |
| 8 | Middle (33) | `ADGHIIS` | `O3 AHI` (26, lv `DGIS`) | ✅ Optimal | ✅ Optimal | - |
| 9 | Middle (27) | `ADDGIRS` | `E3 GRA(V)ID` (22, lv `DS`) | 🟡 Small: `13M AD(O)` (19, 1.1%) | 🟡 Small: `13M AD(O)` (19, 1.3%) | 8:15 |
| 10 | Middle (18) | `ADILNOS` | `1H LOAN(WORD)` (36, lv `DIS`) | ✅ Optimal | ✅ Optimal | 6:24 |
| 11 | Middle (10) | `CDEILNS` | `C8 (U)NSLICED` (74) | ✅ Optimal (`C7 N(U)CLIDES`, 80) | 🟡 Small: `C7 N(U)CLIDES` (80, 0.8%) | 4:33 |
| 12 | PEG (1) | `ACIOQRS` | `F2 QIS` (46, lv `ACOR`) | ✅ Optimal | ✅ Optimal | - |
| 13 | Endgame (0) | `ACNOR` | `F9 ACORN` (18) | ✅ Optimal | ✅ Optimal | - |

---

## High-Level Summary

Mike Thelen lost to Jackson Smylie 363-414 in a 13-turn game governed by multiple inaccurate tile managements. Both engines flagged multiple medium and large errors, resulting in a mistake index of 2.30 to 2.60 and an average win probability loss near 1.8-1.9%. Costly mid-game plays and sub-optimal leaves compromised overall equity despite clean execution in the endgame.

## Key Mistake Patterns & Top Takeaways

1. Prioritize cleaner vowel-consonant balance over low-scoring conservative dumps, as seen in Turn 5 where playing 1L (W)ORD retained a heavy GSST leave instead of maximizing scoring and flexibility.
2. Monitor tile distribution and board access carefully in the pre-endgame to avoid yielding high-equity counterplay, such as missing superior scoring paths on Turn 11 with C8 (U)NSLICED.
3. Manage the clock efficiently during complex middle-game transitions to prevent cascading inaccuracies under time pressure.

## Clock & Time-Trouble Review

The player managed time adequately through the early and middle phases, maintaining over four minutes until dropping below the critical threshold on turn 11 (4:33 remaining). No explicit time-trouble mistakes under three minutes were recorded, though decision density increased as the clock wound down.

## Turn-by-Turn Coaching Notes

### Turn 1 (`ADORSXY` — Early, Bag: 86 | Clock: 24:11)

- **Played:** `8G DOXY` (30, lv `ARS`) — ✅ Optimal
- **Optimal:** `8G DOXY` (30, lv `ARS`)
- **Coaching:** Both engines agree that 8G DOXY is the optimal play, maintaining an efficient ARS leave.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>8G DOXY</code> (30) | Rack: <code>ADORSXY</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 8G DOXY](./boards/turn-01-8G-DOXY.svg)

</details>

### Turn 2 (`AALRSUV` — Early, Bag: 79 | Clock: 21:45)

- **Played:** `6E VA(T)U` (9, lv `ALRS`) — Macondo: 🟡 Small (2.7%, -6.6 eq) | MAGPIE: 🟡 Small (1.1%, -3.5 eq)
- **Optimal:** `I6 VA(X)` (14, lv `ALRSU`)
- **Coaching:** Both engines identify 6E VA(T)U as a small error, preferring I6 VA(X) for better board position and leave equity.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>I6 VA(X)</code> (14) | Rack: <code>AALRSUV</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: I6 VA(X)](./boards/turn-02-I6-VAX.svg)

</details>

### Turn 3 (`AJLLNRS` — Early, Bag: 74)

- **Played:** `K9 RAJ` (33, lv `LLNS`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.5%, -1.9 eq)
- **Optimal (Macondo):** `K9 RAJ` (33, lv `LLNS`)
- **Optimal (MAGPIE):** `K9 LARN` (21, lv `JLS`)
- **Coaching:** Macondo rates K9 RAJ as optimal, while MAGPIE slightly prefers K9 LARN by 0.5% due to the resulting tile distribution.

<details>
<summary>Boards on Turn 3 — Macondo: <code>K9 RAJ</code> (33) | MAGPIE: <code>K9 LARN</code> (21) | Rack: <code>AJLLNRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

**Macondo Optimal:** `K9 RAJ` (33)

![Turn 3 Board (Macondo): K9 RAJ](./boards/turn-03-K9-RAJ.svg)

**MAGPIE Optimal:** `K9 LARN` (21)

![Turn 3 Board (MAGPIE): K9 LARN](./boards/turn-03-K9-LARN.svg)

</details>

### Turn 4 (`ILLNORS` — Early, Bag: 71)

- **Played:** `5H NILL` (10, lv `ORS`) — Macondo: 🟡 Small (0.3%, -1.0 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `11K (J)ILL` (11, lv `NORS`)
- **Optimal (MAGPIE):** `5H NILL` (10, lv `ORS`)
- **Coaching:** Macondo flags 5H NILL as a small inaccuracy, preferring 11K (J)ILL, while MAGPIE rates the played move as optimal.

<details>
<summary>Boards on Turn 4 — Macondo: <code>11K (J)ILL</code> (11) | MAGPIE: <code>5H NILL</code> (10) | Rack: <code>ILLNORS</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Macondo Optimal:** `11K (J)ILL` (11)

![Turn 4 Board (Macondo): 11K (J)ILL](./boards/turn-04-11K-JILL.svg)

**MAGPIE Optimal:** `5H NILL` (10)

![Turn 4 Board (MAGPIE): 5H NILL](./boards/turn-04-5H-NILL.svg)

</details>

### Turn 5 (`DGORSST` — Early, Bag: 62 | Clock: 15:34)

- **Played:** `1L (W)ORD` (24, lv `GSST`) — Macondo: ❌ Large (11.2%, -24.2 eq) | MAGPIE: ❌ Large (11.6%)
- **Optimal:** `L10 GOD` (32, lv `RSST`)
- **Coaching:** Both engines agree that 1L (W)ORD is a large mistake, losing over 11% win equity compared to L10 GOD.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>L10 GOD</code> (32) | Rack: <code>DGORSST</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: L10 GOD](./boards/turn-05-L10-GOD.svg)

</details>

### Turn 6 (`EGISSTT` — Early, Bag: 52 | Clock: 13:39)

- **Played:** `8L TE(d)S` (12, lv `GIST`) — Macondo: 🟠 Medium (5.2%, -12.0 eq) | MAGPIE: 🟠 Medium (4.2%)
- **Optimal:** `O7 TEGS` (20, lv `IST`)
- **Coaching:** Both engines flag 8L TE(d)S as a medium error, favoring O7 TEGS to improve leave structure.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>O7 TEGS</code> (20) | Rack: <code>EGISSTT</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: O7 TEGS](./boards/turn-06-O7-TEGS.svg)

</details>

### Turn 7 (`GIOSTTU` — Middle, Bag: 44)

- **Played:** `O11 T(R)OUT` (15, lv `GIS`) — Macondo: 🟡 Small (2.8%, -7.0 eq) | MAGPIE: 🟠 Medium (4.0%)
- **Optimal:** `O11 G(R)OUT` (18, lv `IST`)
- **Coaching:** Both engines agree that O11 T(R)OUT is suboptimal, with Macondo calling it a small error and MAGPIE a medium error compared to O11 G(R)OUT.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>O11 G(R)OUT</code> (18) | Rack: <code>GIOSTTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: O11 G(R)OUT](./boards/turn-07-O11-GROUT.svg)

</details>

### Turn 8 (`ADGHIIS` — Middle, Bag: 33)

- **Played:** `O3 AHI` (26, lv `DGIS`) — ✅ Optimal
- **Optimal:** `O3 AHI` (26, lv `DGIS`)
- **Coaching:** Both engines agree that O3 AHI is the optimal scoring and leave-management play.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>O3 AHI</code> (26) | Rack: <code>ADGHIIS</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: O3 AHI](./boards/turn-08-O3-AHI.svg)

</details>

### Turn 9 (`ADDGIRS` — Middle, Bag: 27 | Clock: 8:15)

- **Played:** `E3 GRA(V)ID` (22, lv `DS`) — Macondo: 🟡 Small (1.1%, -3.3 eq) | MAGPIE: 🟡 Small (1.3%)
- **Optimal:** `13M AD(O)` (19, lv `DGIRS`)
- **Coaching:** Both engines evaluate E3 GRA(V)ID as a small mistake, preferring 13M AD(O) for better rack preservation.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>13M AD(O)</code> (19) | Rack: <code>ADDGIRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: 13M AD(O)](./boards/turn-09-13M-ADO.svg)

</details>

### Turn 10 (`ADILNOS` — Middle, Bag: 18 | Clock: 6:24)

- **Played:** `1H LOAN(WORD)` (36, lv `DIS`) — ✅ Optimal
- **Optimal:** `1H LOAN(WORD)` (36, lv `DIS`)
- **Coaching:** Both engines mark 1H LOAN(WORD) as optimal, capitalizing on the available board geometry for 36 points.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>1H LOAN(WORD)</code> (36) | Rack: <code>ADILNOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: 1H LOAN(WORD)](./boards/turn-10-1H-LOANWORD.svg)

</details>

### Turn 11 (`CDEILNS` — Middle, Bag: 10 | Clock: 4:33)

- **Played:** `C8 (U)NSLICED` (74) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (0.8%, -11.2 eq)
- **Optimal:** `C7 N(U)CLIDES` (80)
- **Coaching:** Macondo rates C8 (U)NSLICED as optimal, while MAGPIE records a minor 0.8% loss favoring C7 N(U)CLIDES for higher scoring.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>C7 N(U)CLIDES</code> (80) | Rack: <code>CDEILNS</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: C7 N(U)CLIDES](./boards/turn-11-C7-NUCLIDES.svg)

</details>

### Turn 12 (`ACIOQRS` — PEG, Bag: 1)

- **Played:** `F2 QIS` (46, lv `ACOR`) — ✅ Optimal
- **Optimal:** `F2 QIS` (46, lv `ACOR`)
- **Coaching:** Both engines agree that F2 QIS is the optimal pre-endgame play to dump the Q effectively.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>F2 QIS</code> (46) | Rack: <code>ACIOQRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: F2 QIS](./boards/turn-12-F2-QIS.svg)

</details>

### Turn 13 (`ACNOR` — Endgame, Bag: 0)

- **Played:** `F9 ACORN` (18) — ✅ Optimal
- **Optimal:** `F9 ACORN` (18)
- **Coaching:** Both engines confirm F9 ACORN is the optimal closure for the final turn.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>F9 ACORN</code> (18) | Rack: <code>ACNOR</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: F9 ACORN](./boards/turn-13-F9-ACORN.svg)

</details>
