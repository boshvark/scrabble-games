# Scrabble Game Analysis: Mike Baron vs. Mike Thelen

- **Final Score:** Mike Baron 387 – Mike Thelen 345
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 4 | 4.6% | 3/3/3 | 5.10 | 1537 | 3 |
| MAGPIE | MikeThelen | 13 | 4 | 7.0% | 2/2/5 | 6.40 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (80) | `CEIIOTU` | `E5 IOT(A)` (8, lv `CEIU`) | ❌ Large: `D4 COUT(H)IE` (24, 9.6%) | ❌ Large: `D4 COUT(H)IE` (24, 9.7%) | - |
| 2 | Early (73) | `CEEINQU` | `D2 CINQ` (41, lv `EEU`) | ❌ Large: `10A QUE(R)CINE` (73, 19.9%) | ❌ Large: `10A QUE(R)CINE` (73, 20.6%) | 18:47 |
| 3 | Early (65) | `DDEENUU` | `2B UN(C)UED` (22, lv `DE`) | ✅ Optimal | ❌ Large: `2B DU(C)E` (14, 15.2%) | 16:50 |
| 4 | Early (54) | `ADEEIRW` | `K1 (A)REAWIDE` (74) | ✅ Optimal | ❌ Large: `11A WAI(T)ERED` (74, 22.3%) | 15:42 |
| 5 | Middle (43) | `ABFINOO` | `F6 FO(G)` (30, lv `ABINO`) | ✅ Optimal | ✅ Optimal | 14:44 |
| 6 | Middle (38) | `ABHINNO` | `7K (D)AH` (29, lv `BINNO`) | 🟠 Medium: `L4 HON` (29, 5.6%) | 🟠 Medium: `L4 HON` (29, 6.7%) | 14:19 |
| 7 | Middle (33) | `ABINNOS` | `4J N(A)B` (10, lv `AINOS`) | 🟠 Medium: `L4 BO` (21, 6.5%) | 🟠 Medium: `10N BA` (21, 5.1%) | - |
| 8 | Middle (24) | `AIMNOSV` | `H3 VIM` (13, lv `ANOS`) | 🟡 Small: `10J VIS` (25, 2.8%) | 🟡 Small: `10J VIS` (25, 2.0%) | - |
| 9 | Middle (19) | `AALNOSV` | `10B VA(R)` (14, lv `ALNOS`) | 🟡 Small: `14A OVALS` (23, 2.0%) | 🟡 Small: `14B AVOS` (21, 2.1%) | 6:44 |
| 10 | Middle (13) | `AGLNOSS` | `10N GO` (15, lv `ALNSS`) | ❌ Large: `14E SLOGANS` (69, 7.4%) | ❌ Large: `14E SLOGANS` (69, 7.6%) | 5:22 |
| 11 | EarlyPE (6) | `AAILNSS` | `1A A(J)I` (32, lv `ALNSS`) | 🟡 Small: `F10 ANSA` (26, 1.1%) | ✅ Optimal (`11H SALINAS`, 69) | 5:04 |
| 12 | EarlyPE (2) | `AILNRSS` | `11I SNAILS` (17, lv `R`) | 🟠 Medium: `10I SAIL` (31, +14 pts) | ✅ Optimal (`L6 S(AXE)S`, 14) | 3:10 |
| 13 | Endgame (0) | `EPR` | `F10 REP` (24) | ✅ Optimal | ✅ Optimal | - |

---

## High-Level Summary

Mike Thelen defeated Mike Baron 387-345 in a game marked by multiple costly inaccuracies across both engines. Macondo estimated an Elo performance of 1537 with a 5.10 mistake index, featuring several large and medium errors in rack management and board vision. Key turn errors included failing to capitalize on prime bingo opportunities and suboptimal leaves during the middle game.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-scoring positional developments and bingo lines over low-scoring dumps, such as missing the chance to play QUE(R)CINE or SLOGANS.
2. Manage tile tracking and endgame transitions carefully to avoid squandering equity on low-impact consonant placements like GO or VA(R).
3. Ensure vocabulary precision to prevent playing unchallenged phonies that engines score as zero equity losses.

## Clock & Time-Trouble Review

Clock management was generally steady with ample time remaining through the middle game, though time pressure began to approach the 3:00 threshold toward the late pre-endgame.

## Turn-by-Turn Coaching Notes

### Turn 1 (`CEIIOTU` — Early, Bag: 80)

- **Played:** `E5 IOT(A)` (8, lv `CEIU`) — Macondo: ❌ Large (9.6%, -25.0 eq) | MAGPIE: ❌ Large (9.7%)
- **Optimal:** `D4 COUT(H)IE` (24, lv `I`)
- **Coaching:** Both engines agree that playing E5 IOT(A) for 8 points is a large mistake, missing the superior D4 COUT(H)IE for 24 points which leaves a much more flexible I.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>D4 COUT(H)IE</code> (24) | Rack: <code>CEIIOTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: D4 COUT(H)IE](./boards/turn-01-D4-COUTHIE.svg)

</details>

### Turn 2 (`CEEINQU` — Early, Bag: 73 | Clock: 18:47)

- **Played:** `D2 CINQ` (41, lv `EEU`) — Macondo: ❌ Large (19.9%, -45.6 eq) | MAGPIE: ❌ Large (20.6%)
- **Optimal:** `10A QUE(R)CINE` (73)
- **Coaching:** Playing D2 CINQ for 41 points is marked as a large error by both engines, missing 10A QUE(R)CINE for 73 points and an empty leave.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>10A QUE(R)CINE</code> (73) | Rack: <code>CEEINQU</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: 10A QUE(R)CINE](./boards/turn-02-10A-QUERCINE.svg)

</details>

### Turn 3 (`DDEENUU` — Early, Bag: 65 | Clock: 16:50)

- **Played:** `2B UN(C)UED` (22, lv `DE`) — Macondo: ✅ Optimal | MAGPIE: ❌ Large (15.2%)
- **Optimal (Macondo):** `2B UN(C)UED` (22, lv `DE`)
- **Optimal (MAGPIE):** `2B DU(C)E` (14, lv `DENU`)
- **Coaching:** Macondo rates 2B UN(C)UED as optimal, whereas MAGPIE treats the move as an unchallenged phony yielding 0 points and flags a large loss compared to 2B DU(C)E.

<details>
<summary>Boards on Turn 3 — Macondo: <code>2B UN(C)UED</code> (22) | MAGPIE: <code>2B DU(C)E</code> (14) | Rack: <code>DDEENUU</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

**Macondo Optimal:** `2B UN(C)UED` (22)

![Turn 3 Board (Macondo): 2B UN(C)UED](./boards/turn-03-2B-UNCUED.svg)

**MAGPIE Optimal:** `2B DU(C)E` (14)

![Turn 3 Board (MAGPIE): 2B DU(C)E](./boards/turn-03-2B-DUCE.svg)

</details>

### Turn 4 (`ADEEIRW` — Early, Bag: 54 | Clock: 15:42)

- **Played:** `K1 (A)REAWIDE` (74) — Macondo: ✅ Optimal | MAGPIE: ❌ Large (22.3%)
- **Optimal (Macondo):** `K1 (A)REAWIDE` (74)
- **Optimal (MAGPIE):** `11A WAI(T)ERED` (74)
- **Coaching:** Macondo marks K1 (A)REAWIDE as optimal for 74 points, while MAGPIE treats it as an unchallenged phony worth 0 points and prefers 11A WAI(T)ERED.

<details>
<summary>Boards on Turn 4 — Macondo: <code>K1 (A)REAWIDE</code> (74) | MAGPIE: <code>11A WAI(T)ERED</code> (74) | Rack: <code>ADEEIRW</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Macondo Optimal:** `K1 (A)REAWIDE` (74)

![Turn 4 Board (Macondo): K1 (A)REAWIDE](./boards/turn-04-K1-AREAWIDE.svg)

**MAGPIE Optimal:** `11A WAI(T)ERED` (74)

![Turn 4 Board (MAGPIE): 11A WAI(T)ERED](./boards/turn-04-11A-WAITERED.svg)

</details>

### Turn 5 (`ABFINOO` — Middle, Bag: 43 | Clock: 14:44)

- **Played:** `F6 FO(G)` (30, lv `ABINO`) — ✅ Optimal
- **Optimal:** `F6 FO(G)` (30, lv `ABINO`)
- **Coaching:** Both engines agree that F6 FO(G) for 30 points is optimal, maintaining a balanced ABINO leave.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>F6 FO(G)</code> (30) | Rack: <code>ABFINOO</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: F6 FO(G)](./boards/turn-05-F6-FOG.svg)

</details>

### Turn 6 (`ABHINNO` — Middle, Bag: 38 | Clock: 14:19)

- **Played:** `7K (D)AH` (29, lv `BINNO`) — Macondo: 🟠 Medium (5.6%, -10.3 eq) | MAGPIE: 🟠 Medium (6.7%)
- **Optimal:** `L4 HON` (29, lv `ABIN`)
- **Coaching:** Both engines flag 7K (D)AH for 29 points as a medium mistake, preferring L4 HON to retain a cleaner ABIN leave.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>L4 HON</code> (29) | Rack: <code>ABHINNO</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: L4 HON](./boards/turn-06-L4-HON.svg)

</details>

### Turn 7 (`ABINNOS` — Middle, Bag: 33)

- **Played:** `4J N(A)B` (10, lv `AINOS`) — Macondo: 🟠 Medium (6.5%, -12.0 eq) | MAGPIE: 🟠 Medium (5.1%)
- **Optimal (Macondo):** `L4 BO` (21, lv `AINNS`)
- **Optimal (MAGPIE):** `10N BA` (21, lv `INNOS`)
- **Coaching:** Macondo and MAGPIE agree this is a medium mistake, though they diverge on alternatives; Macondo prefers L4 BO while MAGPIE suggests 10N BA.

<details>
<summary>Boards on Turn 7 — Macondo: <code>L4 BO</code> (21) | MAGPIE: <code>10N BA</code> (21) | Rack: <code>ABINNOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

**Macondo Optimal:** `L4 BO` (21)

![Turn 7 Board (Macondo): L4 BO](./boards/turn-07-L4-BO.svg)

**MAGPIE Optimal:** `10N BA` (21)

![Turn 7 Board (MAGPIE): 10N BA](./boards/turn-07-10N-BA.svg)

</details>

### Turn 8 (`AIMNOSV` — Middle, Bag: 24)

- **Played:** `H3 VIM` (13, lv `ANOS`) — Macondo: 🟡 Small (2.8%, -12.9 eq) | MAGPIE: 🟡 Small (2.0%)
- **Optimal:** `10J VIS` (25, lv `AMNO`)
- **Coaching:** Both engines evaluate H3 VIM for 13 points as a small inaccuracy, preferring 10J VIS for 25 points.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>10J VIS</code> (25) | Rack: <code>AIMNOSV</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: 10J VIS](./boards/turn-08-10J-VIS.svg)

</details>

### Turn 9 (`AALNOSV` — Middle, Bag: 19 | Clock: 6:44)

- **Played:** `10B VA(R)` (14, lv `ALNOS`) — Macondo: 🟡 Small (2.0%, -11.1 eq) | MAGPIE: 🟡 Small (2.1%)
- **Optimal (Macondo):** `14A OVALS` (23, lv `AN`)
- **Optimal (MAGPIE):** `14B AVOS` (21, lv `ALN`)
- **Coaching:** Both engines classify 10B VA(R) as a small mistake, with Macondo preferring 14A OVALS and MAGPIE favoring 14B AVOS.

<details>
<summary>Boards on Turn 9 — Macondo: <code>14A OVALS</code> (23) | MAGPIE: <code>14B AVOS</code> (21) | Rack: <code>AALNOSV</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `14A OVALS` (23)

![Turn 9 Board (Macondo): 14A OVALS](./boards/turn-09-14A-OVALS.svg)

**MAGPIE Optimal:** `14B AVOS` (21)

![Turn 9 Board (MAGPIE): 14B AVOS](./boards/turn-09-14B-AVOS.svg)

</details>

### Turn 10 (`AGLNOSS` — Middle, Bag: 13 | Clock: 5:22)

- **Played:** `10N GO` (15, lv `ALNSS`) — Macondo: ❌ Large (7.4%, -50.1 eq) | MAGPIE: ❌ Large (7.6%, -47.3 eq)
- **Optimal:** `14E SLOGANS` (69)
- **Coaching:** Both engines agree that playing 10N GO for 15 points is a large mistake, completely missing the 14E SLOGANS bingo for 69 points.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>14E SLOGANS</code> (69) | Rack: <code>AGLNOSS</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: 14E SLOGANS](./boards/turn-10-14E-SLOGANS.svg)

</details>

### Turn 11 (`AAILNSS` — EarlyPE, Bag: 6 | Clock: 5:04)

- **Played:** `1A A(J)I` (32, lv `ALNSS`) — Macondo: 🟡 Small (1.1%, -12.0 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `F10 ANSA` (26, lv `ILS`)
- **Optimal (MAGPIE):** `11H SALINAS` (69)
- **Coaching:** Macondo rates 1A A(J)I as a small inaccuracy preferring F10 ANSA, while MAGPIE rates it as optimal compared to 11H SALINAS.

<details>
<summary>Boards on Turn 11 — Macondo: <code>F10 ANSA</code> (26) | MAGPIE: <code>11H SALINAS</code> (69) | Rack: <code>AAILNSS</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `F10 ANSA` (26)

![Turn 11 Board (Macondo): F10 ANSA](./boards/turn-11-F10-ANSA.svg)

**MAGPIE Optimal:** `11H SALINAS` (69)

![Turn 11 Board (MAGPIE): 11H SALINAS](./boards/turn-11-11H-SALINAS.svg)

</details>

### Turn 12 (`AILNRSS` — EarlyPE, Bag: 2 | Clock: 3:10)

- **Played:** `11I SNAILS` (17, lv `R`) — Macondo: 🟠 Medium (+14 pts, -14.3 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `10I SAIL` (31, lv `NRS`)
- **Optimal (MAGPIE):** `L6 S(AXE)S` (14, lv `AILNR`)
- **Coaching:** Macondo evaluates 11I SNAILS as a medium mistake losing 14 points to 10I SAIL, whereas MAGPIE considers 11I SNAILS optimal over L6 S(AXE)S.

<details>
<summary>Boards on Turn 12 — Macondo: <code>10I SAIL</code> (31) | MAGPIE: <code>L6 S(AXE)S</code> (14) | Rack: <code>AILNRSS</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

**Macondo Optimal:** `10I SAIL` (31)

![Turn 12 Board (Macondo): 10I SAIL](./boards/turn-12-10I-SAIL.svg)

**MAGPIE Optimal:** `L6 S(AXE)S` (14)

![Turn 12 Board (MAGPIE): L6 S(AXE)S](./boards/turn-12-L6-SAXES.svg)

</details>

### Turn 13 (`EPR` — Endgame, Bag: 0)

- **Played:** `F10 REP` (24) — ✅ Optimal
- **Optimal:** `F10 REP` (24)
- **Coaching:** Both engines confirm F10 REP for 24 points is the optimal closing play to empty the rack.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>F10 REP</code> (24) | Rack: <code>EPR</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: F10 REP](./boards/turn-13-F10-REP.svg)

</details>
