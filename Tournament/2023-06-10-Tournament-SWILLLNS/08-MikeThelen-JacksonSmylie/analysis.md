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

### Turn 2 (`AALRSUV` — Early, Bag: 79 | Clock: 21:45)

- **Played:** `6E VA(T)U` (9, lv `ALRS`) — Macondo: 🟡 Small (2.7%, -6.6 eq) | MAGPIE: 🟡 Small (1.1%, -3.5 eq)
- **Optimal:** `I6 VA(X)` (14, lv `ALRSU`)
- **Coaching:** Both engines identify 6E VA(T)U as a small error, preferring I6 VA(X) for better board position and leave equity.

### Turn 3 (`AJLLNRS` — Early, Bag: 74)

- **Played:** `K9 RAJ` (33, lv `LLNS`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.5%, -1.9 eq)
- **Optimal (Macondo):** `K9 RAJ` (33, lv `LLNS`)
- **Optimal (MAGPIE):** `K9 LARN` (21, lv `JLS`)
- **Coaching:** Macondo rates K9 RAJ as optimal, while MAGPIE slightly prefers K9 LARN by 0.5% due to the resulting tile distribution.

### Turn 4 (`ILLNORS` — Early, Bag: 71)

- **Played:** `5H NILL` (10, lv `ORS`) — Macondo: 🟡 Small (0.3%, -1.0 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `11K (J)ILL` (11, lv `NORS`)
- **Optimal (MAGPIE):** `5H NILL` (10, lv `ORS`)
- **Coaching:** Macondo flags 5H NILL as a small inaccuracy, preferring 11K (J)ILL, while MAGPIE rates the played move as optimal.

### Turn 5 (`DGORSST` — Early, Bag: 62 | Clock: 15:34)

- **Played:** `1L (W)ORD` (24, lv `GSST`) — Macondo: ❌ Large (11.2%, -24.2 eq) | MAGPIE: ❌ Large (11.6%)
- **Optimal:** `L10 GOD` (32, lv `RSST`)
- **Coaching:** Both engines agree that 1L (W)ORD is a large mistake, losing over 11% win equity compared to L10 GOD.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>L10 GOD</code> (32) | Rack: <code>DGORSST</code></summary>

![Turn 5 Board: L10 GOD](./boards/turn-05-L10-GOD.svg)

</details>

### Turn 6 (`EGISSTT` — Early, Bag: 52 | Clock: 13:39)

- **Played:** `8L TE(d)S` (12, lv `GIST`) — Macondo: 🟠 Medium (5.2%, -12.0 eq) | MAGPIE: 🟠 Medium (4.2%)
- **Optimal:** `O7 TEGS` (20, lv `IST`)
- **Coaching:** Both engines flag 8L TE(d)S as a medium error, favoring O7 TEGS to improve leave structure.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>O7 TEGS</code> (20) | Rack: <code>EGISSTT</code></summary>

![Turn 6 Board: O7 TEGS](./boards/turn-06-O7-TEGS.svg)

</details>

### Turn 7 (`GIOSTTU` — Middle, Bag: 44)

- **Played:** `O11 T(R)OUT` (15, lv `GIS`) — Macondo: 🟡 Small (2.8%, -7.0 eq) | MAGPIE: 🟠 Medium (4.0%)
- **Optimal:** `O11 G(R)OUT` (18, lv `IST`)
- **Coaching:** Both engines agree that O11 T(R)OUT is suboptimal, with Macondo calling it a small error and MAGPIE a medium error compared to O11 G(R)OUT.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>O11 G(R)OUT</code> (18) | Rack: <code>GIOSTTU</code></summary>

![Turn 7 Board: O11 G(R)OUT](./boards/turn-07-O11-GROUT.svg)

</details>

### Turn 8 (`ADGHIIS` — Middle, Bag: 33)

- **Played:** `O3 AHI` (26, lv `DGIS`) — ✅ Optimal
- **Optimal:** `O3 AHI` (26, lv `DGIS`)
- **Coaching:** Both engines agree that O3 AHI is the optimal scoring and leave-management play.

### Turn 9 (`ADDGIRS` — Middle, Bag: 27 | Clock: 8:15)

- **Played:** `E3 GRA(V)ID` (22, lv `DS`) — Macondo: 🟡 Small (1.1%, -3.3 eq) | MAGPIE: 🟡 Small (1.3%)
- **Optimal:** `13M AD(O)` (19, lv `DGIRS`)
- **Coaching:** Both engines evaluate E3 GRA(V)ID as a small mistake, preferring 13M AD(O) for better rack preservation.

### Turn 10 (`ADILNOS` — Middle, Bag: 18 | Clock: 6:24)

- **Played:** `1H LOAN(WORD)` (36, lv `DIS`) — ✅ Optimal
- **Optimal:** `1H LOAN(WORD)` (36, lv `DIS`)
- **Coaching:** Both engines mark 1H LOAN(WORD) as optimal, capitalizing on the available board geometry for 36 points.

### Turn 11 (`CDEILNS` — Middle, Bag: 10 | Clock: 4:33)

- **Played:** `C8 (U)NSLICED` (74) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (0.8%, -11.2 eq)
- **Optimal:** `C7 N(U)CLIDES` (80)
- **Coaching:** Macondo rates C8 (U)NSLICED as optimal, while MAGPIE records a minor 0.8% loss favoring C7 N(U)CLIDES for higher scoring.

### Turn 12 (`ACIOQRS` — PEG, Bag: 1)

- **Played:** `F2 QIS` (46, lv `ACOR`) — ✅ Optimal
- **Optimal:** `F2 QIS` (46, lv `ACOR`)
- **Coaching:** Both engines agree that F2 QIS is the optimal pre-endgame play to dump the Q effectively.

### Turn 13 (`ACNOR` — Endgame, Bag: 0)

- **Played:** `F9 ACORN` (18) — ✅ Optimal
- **Optimal:** `F9 ACORN` (18)
- **Coaching:** Both engines confirm F9 ACORN is the optimal closure for the final turn.
