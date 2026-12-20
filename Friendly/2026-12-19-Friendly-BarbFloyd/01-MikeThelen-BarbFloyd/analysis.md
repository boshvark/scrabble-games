# Scrabble Game Analysis: Mike Thelen vs. Barb Floyd

- **Final Score:** Mike Thelen 501 – Barb Floyd 296
- **Lexicon:** `CSW24`
- **Individual Engine Reports:** [Macondo (`v1.0.2-10-gdefa396b`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 15 | 5 | 2.1% | 5/3/2 | 4.50 | 1612 | 2 |
| MAGPIE | MikeThelen | 15 | 7 | 1.5% | 2/2/1 | 2.40 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | Early (86) | `ABKLOOQ` | `8G KOB` (18, lv `ALOQ`) | ❌ Large: `8H BLOOK` (32, 7.4%) | 🟠 Medium: `8H BLOOK` (32, 6.8%) |
| 2 | Early (79) | `ADGLOOQ` | `7F LOGO(E)D` (25, lv `AQ`) | ✅ Optimal | ✅ Optimal |
| 3 | Early (71) | `AINQTUZ` | `L1 QUINA` (52, lv `TZ`) | 🟠 Medium: `4H QUAINT` (58, 6.3%) | ❌ Large: `4H QUAINT` (58, 7.1%) |
| 4 | Early (63) | `DFIJSTZ` | `3K J(I)Z` (38, lv `DFIST`) | ✅ Optimal | ✅ Optimal |
| 5 | Early (59) | `DFISTUV` | `N4 DIV` (25, lv `FSTU`) | 🟠 Medium: `9H VI(N)T` (29, 4.7%) | 🟡 Small: `9H VI(N)T` (29, 1.1%) |
| 6 | Early (52) | `AFPSSTU` | `8A STUPA` (33, lv `FS`) | 🟠 Medium: `10D FAPS` (36, 5.9%) | 🟠 Medium: `10D FAPS` (36, 6.5%) |
| 7 | Middle (45) | `?EFNRRS` | `B2 REFRoN(T)S` (70) | ✅ Optimal | ✅ Optimal |
| 8 | Middle (34) | `EGILNRV` | `E2 V(Y)ING` (24, lv `ELR`) | 🟡 Small: `E1 VL(Y)` (9, 0.3%) | 🟡 Small: `E1 VL(Y)` (9, 1.3%) |
| 9 | Middle (28) | `?AEELRR` | `2N RE` (10, lv `?AELR`) | ✅ Optimal | ✅ Optimal |
| 10 | Middle (25) | `?AEILRS` | `11A AIRLESs` (78) | 🟡 Small: `A8 (S)ALtIERS` (80, 0.1%) | 🟡 Suboptimal: `A8 (S)ALlIERS` (80, 0.1%) |
| 11 | Middle (14) | `EFIRTUX` | `D11 (L)UREX` (40, lv `FIT`) | 🟡 Small: `N4 (DIV)I` (8, -0.0%) | ✅ Optimal (`N4 (DIV)I`, 8) |
| 12 | Middle (8) | `AFHIIIT` | `B13 FA` (23, lv `HIIIT`) | 🟡 Small: `B13 HI` (23, 0.0%) | ✅ Optimal (`B13 HI`, 23) |
| 13 | Endgame (0) | `CEHIIIT` | `H13 (W)IT` (18, lv `CEHII`) | ❌ Large: `15C (EX)CITE` (45, +20 pts) | 🟡 Suboptimal: `15C (EX)CITE` (45, +20 pts) |
| 14 | Endgame (0) | `CEHII` | `11I ICE` (25, lv `HI`) | 🟡 Small: `13L HIC` (21, +2 pts) | 🟡 Suboptimal: `13L HIC` (21, +2 pts) |
| 15 | Endgame (0) | `HI` | `14N HI` (20) | ✅ Optimal | ✅ Optimal |

---

## High-Level Summary

Mike Thelen defeated Barb Floyd 501 to 296 in a 15-turn game. Both engines flagged multiple medium and large inaccuracies across the match, resulting in a Macondo mistake index of 4.50 and an estimated ELO of 1612. Key errors centered on early power-tile handling, suboptimal rack balancing, and late-game tracking oversights.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal power-tile development over weak scoring plays; playing 8G KOB instead of 8H BLOOK left an awkward AQ leave and surrendered significant board equity.
2. Manage pre-endgame and endgame transitions precisely by calculating tile values and out-plays, such as executing 15C (EX)CITE instead of 13I/H13 dumps.
3. Maintain clean vowel-consonant balance and avoid hoarding high-value stagnant leaves when open board lanes permit efficient scoring.

## Clock & Time-Trouble Review

No clock times were recorded in the game data, so time management cannot be evaluated.

## Turn-by-Turn Coaching Notes

### Turn 1 (`ABKLOOQ` — Early, Bag: 86)

- **Played:** `8G KOB` (18, lv `ALOQ`) — Macondo: ❌ Large (7.4%, -17.7 eq) | MAGPIE: 🟠 Medium (6.8%)
- **Optimal:** `8H BLOOK` (32, lv `AQ`)
- **Coaching:** Playing 8G KOB leaves ALOQ, whereas 8H BLOOK forms a superior hook and leaves AQ, registering a large Macondo and medium MAGPIE error.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>8H BLOOK</code> (32) | Rack: <code>ABKLOOQ</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 8H BLOOK](./boards/turn-01-8H-BLOOK.svg)

</details>

### Turn 2 (`ADGLOOQ` — Early, Bag: 79)

- **Played:** `7F LOGO(E)D` (25, lv `AQ`) — ✅ Optimal
- **Optimal:** `7F LOGO(E)D` (25, lv `AQ`)
- **Coaching:** Both engines agree that 7F LOGO(E)D is optimal, maintaining the necessary AQ leave.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>7F LOGO(E)D</code> (25) | Rack: <code>ADGLOOQ</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: 7F LOGO(E)D](./boards/turn-02-7F-LOGOED.svg)

</details>

### Turn 3 (`AINQTUZ` — Early, Bag: 71)

- **Played:** `L1 QUINA` (52, lv `TZ`) — Macondo: 🟠 Medium (6.3%, -14.1 eq) | MAGPIE: ❌ Large (7.1%, -16.8 eq)
- **Optimal:** `4H QUAINT` (58, lv `Z`)
- **Coaching:** L1 QUINA scores 52, but 4H QUAINT yields a better leave and higher equity, flagged as a medium-to-large inaccuracy by both engines.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>4H QUAINT</code> (58) | Rack: <code>AINQTUZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: 4H QUAINT](./boards/turn-03-4H-QUAINT.svg)

</details>

### Turn 4 (`DFIJSTZ` — Early, Bag: 63)

- **Played:** `3K J(I)Z` (38, lv `DFIST`) — ✅ Optimal
- **Optimal:** `3K J(I)Z` (38, lv `DFIST`)
- **Coaching:** Both engines validate 3K J(I)Z as an optimal use of the Z tile, retaining a workable DFIST leave.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>3K J(I)Z</code> (38) | Rack: <code>DFIJSTZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: 3K J(I)Z](./boards/turn-04-3K-JIZ.svg)

</details>

### Turn 5 (`DFISTUV` — Early, Bag: 59)

- **Played:** `N4 DIV` (25, lv `FSTU`) — Macondo: 🟠 Medium (4.7%, -10.9 eq) | MAGPIE: 🟡 Small (1.1%, -3.7 eq)
- **Optimal:** `9H VI(N)T` (29, lv `DFSU`)
- **Coaching:** N4 DIV is a minor inaccuracy compared to 9H VI(N)T, which offers better positioning and leave equity.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>9H VI(N)T</code> (29) | Rack: <code>DFISTUV</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: 9H VI(N)T](./boards/turn-05-9H-VINT.svg)

</details>

### Turn 6 (`AFPSSTU` — Early, Bag: 52)

- **Played:** `8A STUPA` (33, lv `FS`) — Macondo: 🟠 Medium (5.9%, -11.7 eq) | MAGPIE: 🟠 Medium (6.5%, -13.3 eq)
- **Optimal:** `10D FAPS` (36, lv `STU`)
- **Coaching:** 8A STUPA scores 33 with an FS leave, while Macondo and MAGPIE prefer 10D FAPS for a superior STU leave.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>10D FAPS</code> (36) | Rack: <code>AFPSSTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: 10D FAPS](./boards/turn-06-10D-FAPS.svg)

</details>

### Turn 7 (`?EFNRRS` — Middle, Bag: 45)

- **Played:** `B2 REFRoN(T)S` (70) — ✅ Optimal
- **Optimal:** `B2 REFRoN(T)S` (70)
- **Coaching:** B2 REFRoN(T)S is an optimal bingo using the blank, emptying the rack cleanly.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>B2 REFRoN(T)S</code> (70) | Rack: <code>?EFNRRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: B2 REFRoN(T)S](./boards/turn-07-B2-REFRoNTS.svg)

</details>

### Turn 8 (`EGILNRV` — Middle, Bag: 34)

- **Played:** `E2 V(Y)ING` (24, lv `ELR`) — Macondo: 🟡 Small (0.3%, -5.5 eq) | MAGPIE: 🟡 Small (1.3%, -7.6 eq)
- **Optimal:** `E1 VL(Y)` (9, lv `EGINR`)
- **Coaching:** E2 V(Y)ING is a small inaccuracy compared to the defensive or developmental alternatives on the board.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>E1 VL(Y)</code> (9) | Rack: <code>EGILNRV</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: E1 VL(Y)](./boards/turn-08-E1-VLY.svg)

</details>

### Turn 9 (`?AEELRR` — Middle, Bag: 28)

- **Played:** `2N RE` (10, lv `?AELR`) — ✅ Optimal
- **Optimal:** `2N RE` (10, lv `?AELR`)
- **Coaching:** 2N RE is an optimal conservative play that preserves the blank and high-value letter combination.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>2N RE</code> (10) | Rack: <code>?AEELRR</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: 2N RE](./boards/turn-09-2N-RE.svg)

</details>

### Turn 10 (`?AEILRS` — Middle, Bag: 25)

- **Played:** `11A AIRLESs` (78) — Macondo: 🟡 Small (0.1%, -4.4 eq) | MAGPIE: 🟡 Suboptimal (0.1%, -5.6 eq)
- **Optimal (Macondo):** `A8 (S)ALtIERS` (80)
- **Optimal (MAGPIE):** `A8 (S)ALlIERS` (80)
- **Coaching:** 11A AIRLESs scores heavily, though A8 (S)ALlIERS/(S)ALtIERS is marginally preferred by engine evaluation.

<details>
<summary>Boards on Turn 10 — Macondo: <code>A8 (S)ALtIERS</code> (80) | MAGPIE: <code>A8 (S)ALlIERS</code> (80) | Rack: <code>?AEILRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `A8 (S)ALtIERS` (80)

![Turn 10 Board (Macondo): A8 (S)ALtIERS](./boards/turn-10-A8-SALtIERS.svg)

**MAGPIE Optimal:** `A8 (S)ALlIERS` (80)

![Turn 10 Board (MAGPIE): A8 (S)ALlIERS](./boards/turn-10-A8-SALlIERS.svg)

</details>

### Turn 11 (`EFIRTUX` — Middle, Bag: 14)

- **Played:** `D11 (L)UREX` (40, lv `FIT`) — Macondo: 🟡 Small (-0.0%, -14.0 eq) | MAGPIE: ✅ Optimal
- **Optimal:** `N4 (DIV)I` (8, lv `EFRTUX`)
- **Coaching:** D11 (L)UREX is rated optimal by MAGPIE and a minimal deviation by Macondo, efficiently clearing heavy tiles.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>N4 (DIV)I</code> (8) | Rack: <code>EFIRTUX</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: N4 (DIV)I](./boards/turn-11-N4-DIVI.svg)

</details>

### Turn 12 (`AFHIIIT` — Middle, Bag: 8)

- **Played:** `B13 FA` (23, lv `HIIIT`) — Macondo: 🟡 Small (0.0%, -12.2 eq) | MAGPIE: ✅ Optimal
- **Optimal:** `B13 HI` (23, lv `AFIIT`)
- **Coaching:** B13 FA is considered identical or close to the optimal B13 HI line by both engines.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>B13 HI</code> (23) | Rack: <code>AFHIIIT</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: B13 HI](./boards/turn-12-B13-HI.svg)

</details>

### Turn 13 (`CEHIIIT` — Endgame, Bag: 0)

- **Played:** `H13 (W)IT` (18, lv `CEHII`) — Macondo: ❌ Large (+20 pts) | MAGPIE: 🟡 Suboptimal (+20 pts, -20.0 eq)
- **Optimal:** `15C (EX)CITE` (45, lv `HII`)
- **Coaching:** H13 (W)IT misses the much stronger endgame conversion 15C (EX)CITE, costing significant points.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>15C (EX)CITE</code> (45) | Rack: <code>CEHIIIT</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: 15C (EX)CITE](./boards/turn-13-15C-EXCITE.svg)

</details>

### Turn 14 (`CEHII` — Endgame, Bag: 0)

- **Played:** `11I ICE` (25, lv `HI`) — Macondo: 🟡 Small (+2 pts) | MAGPIE: 🟡 Suboptimal (+2 pts, -2.0 eq)
- **Optimal:** `13L HIC` (21, lv `EI`)
- **Coaching:** 11I ICE plays out a safe score, though 13L HIC was slightly preferred for endgame structure.

<details>
<summary>Board on Turn 14 — Optimal (Macondo & MAGPIE): <code>13L HIC</code> (21) | Rack: <code>CEHII</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

![Turn 14 Board: 13L HIC](./boards/turn-14-13L-HIC.svg)

</details>

### Turn 15 (`HI` — Endgame, Bag: 0)

- **Played:** `14N HI` (20) — ✅ Optimal
- **Optimal:** `14N HI` (20)
- **Coaching:** 14N HI cleanly empties the remaining tiles to close out the game optimally.

<details>
<summary>Board on Turn 15 — Optimal (Macondo & MAGPIE): <code>14N HI</code> (20) | Rack: <code>HI</code></summary>

[Shareable position (no moves shown)](./boards/turn-15-position.svg)

![Turn 15 Board: 14N HI](./boards/turn-15-14N-HI.svg)

</details>
