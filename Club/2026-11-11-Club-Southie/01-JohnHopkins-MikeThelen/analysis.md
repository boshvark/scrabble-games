# Scrabble Game Analysis: John Hopkins vs. Mike Thelen

- **Final Score:** John Hopkins 393 – Mike Thelen 386
- **Lexicon:** `WOW24`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 12 | 4 | 4.7% | 3/2/3 | 4.60 | 1600 | 2 |
| MAGPIE | MikeThelen | 12 | 3 | 6.2% | 3/2/4 | 5.60 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (81) | `ACEEMNT` | `E5 CEM(E)NTA` (44, lv `E`) | ❌ Large: `7A CEMENTA` (77, 11.2%) | ❌ Large: `7A CEMENTA` (77, 10.2%) | 23:00 |
| 2 | Early (71) | `EIIJOPT` | `D6 (D)O(W)IE` (17, lv `IJPT`) | 🟠 Medium: `I7 JOE` (29, 4.5%) | 🟠 Medium: `I7 JOE` (29, 5.6%) | 20:00 |
| 3 | Early (65) | `BIJNPST` | `C10 BINT` (21, lv `JPS`) | 🟡 Small: `I3 JIBS` (30, 1.9%) | 🟡 Small: `I3 JIBS` (30, 1.1%) | 20:00 |
| 4 | Early (54) | `AIJPRSV` | `1G JA(W)` (39, lv `IPRSV`) | ✅ Optimal | ✅ Optimal | 18:00 |
| 5 | Middle (46) | `AIIPRSV` | `12A VI(N)A` (22, lv `IPRS`) | ✅ Optimal | 🟡 Small: `3E VIA` (12, 1.5%) | 16:00 |
| 6 | Middle (40) | `?GIPRRS` | `K1 PRI(G)GeRS` (72) | ✅ Optimal | ❌ Large: `7B PR(OM)` (9, 18.1%) | 15:00 |
| 7 | Middle (30) | `DEEEFIQ` | `3D FEE` (12, lv `DEIQ`) | 🟡 Small: `2K (R)EFED` (18, 0.4%) | 🟡 Small: `2K (R)EFED` (18, 2.2%) | - |
| 8 | Middle (23) | `ADEIOQX` | `K10 AX` (47, lv `DEIOQ`) | 🟠 Medium: `K10 AXED` (53, 4.9%) | 🟠 Medium: `1K (P)OXED` (48, 6.6%) | 11:00 |
| 9 | Middle (17) | `DEIMOQT` | `A1 TEM(P)O` (27, lv `DIQ`) | 🟡 Small: `A4 (P)ODITE` (27, 0.8%) | ✅ Optimal | 9:00 |
| 10 | Middle (9) | `DINOOQU` | `11B Q(I)` (22, lv `DINOOU`) | ❌ Large: `(exch OOQU)` (0, 9.2%) | ❌ Large: `(exch OOQU)` (0, 16.9%) | 6:00 |
| 11 | EarlyPE (5) | `DHINOOU` | `B1 OHI(A)` (30, lv `DNOU`) | ❌ Large: `N1 (V)ODOU` (18, 18.7%) | ❌ Large: `N1 (V)ODOU` (18, 11.8%) | 3:53 |
| 12 | Endgame (0) | `DEENOSU` | `O4 DONEES` (35, lv `U`) | ✅ Optimal | ✅ Optimal | ⏱️ 0:30 |

---

## High-Level Summary

John Hopkins defeated Mike Thelen 393-386 in a closely contested match. Both engines highlight multiple high-severity inaccuracies from Thelen, yielding a Macondo mistake index of 4.60 and MAGPIE index of 5.60. Costly errors included missing a high-scoring opening bingo and mismanaging power tiles in the pre-endgame.

## Key Mistake Patterns & Top Takeaways

1. Always prioritize available opening bingos on board control, as missing 7A CEMENTA on turn 1 cost over 20 equity points.
2. Manage awkward unplayable vowels and unpartnered Q tiles by dumping or exchanging proactively before entering the endgame, rather than dumping tiles sub-optimally like 11B Q(I).
3. Monitor clock allocation during the pre-endgame phase to prevent compounding strategic errors under time pressure.

## Clock & Time-Trouble Review

The player maintained comfortable time margins through the early and middle game above 6 minutes remaining. However, time trouble set in late, dropping to 3:53 on turn 11 and culminating in severe time pressure of 0:30 remaining by the final endgame turn.

## Turn-by-Turn Coaching Notes

### Turn 1 (`ACEEMNT` — Early, Bag: 81 | Clock: 23:00)

- **Played:** `E5 CEM(E)NTA` (44, lv `E`) — Macondo: ❌ Large (11.2%, -23.7 eq) | MAGPIE: ❌ Large (10.2%, -24.8 eq)
- **Optimal:** `7A CEMENTA` (77)
- **Coaching:** Both engines agree that playing E5 CEM(E)NTA missed the optimal 7A CEMENTA, resulting in a large loss of over 10% win equity by failing to capture the opening scoring lane.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>7A CEMENTA</code> (77) | Rack: <code>ACEEMNT</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 7A CEMENTA](./boards/turn-01-7A-CEMENTA.svg)

</details>

### Turn 2 (`EIIJOPT` — Early, Bag: 71 | Clock: 20:00)

- **Played:** `D6 (D)O(W)IE` (17, lv `IJPT`) — Macondo: 🟠 Medium (4.5%, -9.6 eq) | MAGPIE: 🟠 Medium (5.6%)
- **Optimal:** `I7 JOE` (29, lv `IIPT`)
- **Coaching:** Both engines flag D6 (D)O(W)IE as a medium mistake, preferring I7 JOE to retain a better vowel-consonant balance.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>I7 JOE</code> (29) | Rack: <code>EIIJOPT</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: I7 JOE](./boards/turn-02-I7-JOE.svg)

</details>

### Turn 3 (`BIJNPST` — Early, Bag: 65 | Clock: 20:00)

- **Played:** `C10 BINT` (21, lv `JPS`) — Macondo: 🟡 Small (1.9%, -3.8 eq) | MAGPIE: 🟡 Small (1.1%, -1.6 eq)
- **Optimal:** `I3 JIBS` (30, lv `NPT`)
- **Coaching:** Both engines classify C10 BINT as a small error, noting that I3 JIBS was marginally superior for score and leave.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>I3 JIBS</code> (30) | Rack: <code>BIJNPST</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: I3 JIBS](./boards/turn-03-I3-JIBS.svg)

</details>

### Turn 4 (`AIJPRSV` — Early, Bag: 54 | Clock: 18:00)

- **Played:** `1G JA(W)` (39, lv `IPRSV`) — ✅ Optimal
- **Optimal:** `1G JA(W)` (39, lv `IPRSV`)
- **Coaching:** Both engines confirm 1G JA(W) is fully optimal for this rack.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>1G JA(W)</code> (39) | Rack: <code>AIJPRSV</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: 1G JA(W)](./boards/turn-04-1G-JAW.svg)

</details>

### Turn 5 (`AIIPRSV` — Middle, Bag: 46 | Clock: 16:00)

- **Played:** `12A VI(N)A` (22, lv `IPRS`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.5%, -3.6 eq)
- **Optimal (Macondo):** `12A VI(N)A` (22, lv `IPRS`)
- **Optimal (MAGPIE):** `3E VIA` (12, lv `IPRS`)
- **Coaching:** Macondo rates 12A VI(N)A as optimal, while MAGPIE prefers 3E VIA as a small loss, though both lines retain acceptable leaves.

<details>
<summary>Boards on Turn 5 — Macondo: <code>12A VI(N)A</code> (22) | MAGPIE: <code>3E VIA</code> (12) | Rack: <code>AIIPRSV</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

**Macondo Optimal:** `12A VI(N)A` (22)

![Turn 5 Board (Macondo): 12A VI(N)A](./boards/turn-05-12A-VINA.svg)

**MAGPIE Optimal:** `3E VIA` (12)

![Turn 5 Board (MAGPIE): 3E VIA](./boards/turn-05-3E-VIA.svg)

</details>

### Turn 6 (`?GIPRRS` — Middle, Bag: 40 | Clock: 15:00)

- **Played:** `K1 PRI(G)GeRS` (72) — Macondo: ✅ Optimal | MAGPIE: ❌ Large (18.1%)
- **Optimal (Macondo):** `K1 PRI(G)GeRS` (72)
- **Optimal (MAGPIE):** `7B PR(OM)` (9, lv `?GIRS`)
- **Coaching:** Macondo rates K1 PRI(G)GeRS as optimal for 72 points, whereas MAGPIE flags it with an asterisk indicating an unchallenged phony worth 0 points, which incurs a large engine penalty.

<details>
<summary>Boards on Turn 6 — Macondo: <code>K1 PRI(G)GeRS</code> (72) | MAGPIE: <code>7B PR(OM)</code> (9) | Rack: <code>?GIPRRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

**Macondo Optimal:** `K1 PRI(G)GeRS` (72)

![Turn 6 Board (Macondo): K1 PRI(G)GeRS](./boards/turn-06-K1-PRIGGeRS.svg)

**MAGPIE Optimal:** `7B PR(OM)` (9)

![Turn 6 Board (MAGPIE): 7B PR(OM)](./boards/turn-06-7B-PROM.svg)

</details>

### Turn 7 (`DEEEFIQ` — Middle, Bag: 30)

- **Played:** `3D FEE` (12, lv `DEIQ`) — Macondo: 🟡 Small (0.4%, -0.4 eq) | MAGPIE: 🟡 Small (2.2%, -2.4 eq)
- **Optimal:** `2K (R)EFED` (18, lv `EIQ`)
- **Coaching:** Both engines agree that 3D FEE is a minor inaccuracy compared to 2K (R)EFED.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>2K (R)EFED</code> (18) | Rack: <code>DEEEFIQ</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: 2K (R)EFED](./boards/turn-07-2K-REFED.svg)

</details>

### Turn 8 (`ADEIOQX` — Middle, Bag: 23 | Clock: 11:00)

- **Played:** `K10 AX` (47, lv `DEIOQ`) — Macondo: 🟠 Medium (4.9%, -8.0 eq) | MAGPIE: 🟠 Medium (6.6%, -16.8 eq)
- **Optimal (Macondo):** `K10 AXED` (53, lv `IOQ`)
- **Optimal (MAGPIE):** `1K (P)OXED` (48, lv `AIQ`)
- **Coaching:** Both engines flag K10 AX as a medium mistake, preferring an extension like K10 AXED or 1K (P)OXED to leverage the X tile more effectively.

<details>
<summary>Boards on Turn 8 — Macondo: <code>K10 AXED</code> (53) | MAGPIE: <code>1K (P)OXED</code> (48) | Rack: <code>ADEIOQX</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

**Macondo Optimal:** `K10 AXED` (53)

![Turn 8 Board (Macondo): K10 AXED](./boards/turn-08-K10-AXED.svg)

**MAGPIE Optimal:** `1K (P)OXED` (48)

![Turn 8 Board (MAGPIE): 1K (P)OXED](./boards/turn-08-1K-POXED.svg)

</details>

### Turn 9 (`DEIMOQT` — Middle, Bag: 17 | Clock: 9:00)

- **Played:** `A1 TEM(P)O` (27, lv `DIQ`) — Macondo: 🟡 Small (0.8%, -1.2 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `A4 (P)ODITE` (27, lv `MQ`)
- **Optimal (MAGPIE):** `A1 TEM(P)O` (27, lv `DIQ`)
- **Coaching:** Macondo evaluates A1 TEM(P)O as a small error versus A4 (P)ODITE, while MAGPIE rates it as optimal.

<details>
<summary>Boards on Turn 9 — Macondo: <code>A4 (P)ODITE</code> (27) | MAGPIE: <code>A1 TEM(P)O</code> (27) | Rack: <code>DEIMOQT</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `A4 (P)ODITE` (27)

![Turn 9 Board (Macondo): A4 (P)ODITE](./boards/turn-09-A4-PODITE.svg)

**MAGPIE Optimal:** `A1 TEM(P)O` (27)

![Turn 9 Board (MAGPIE): A1 TEM(P)O](./boards/turn-09-A1-TEMPO.svg)

</details>

### Turn 10 (`DINOOQU` — Middle, Bag: 9 | Clock: 6:00)

- **Played:** `11B Q(I)` (22, lv `DINOOU`) — Macondo: ❌ Large (9.2%, -13.5 eq) | MAGPIE: ❌ Large (16.9%)
- **Optimal:** `(exch OOQU)` (0, lv `DIN`)
- **Coaching:** Both engines strongly agree that playing 11B Q(I) is a large mistake, as exchanging OOQU was required to discard unplayable duplicates.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>(exch OOQU)</code> (0) | Rack: <code>DINOOQU</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: (exch OOQU)](./boards/turn-10-exch-OOQU.svg)

</details>

### Turn 11 (`DHINOOU` — EarlyPE, Bag: 5 | Clock: 3:53)

- **Played:** `B1 OHI(A)` (30, lv `DNOU`) — Macondo: ❌ Large (18.7%, -11.6 eq) | MAGPIE: ❌ Large (11.8%, -9.1 eq)
- **Optimal:** `N1 (V)ODOU` (18, lv `HIN`)
- **Coaching:** Both engines identify B1 OHI(A) as a large mistake, preferring N1 (V)ODOU to manage the pre-endgame tile distribution better.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>N1 (V)ODOU</code> (18) | Rack: <code>DHINOOU</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: N1 (V)ODOU](./boards/turn-11-N1-VODOU.svg)

</details>

### Turn 12 (`DEENOSU` — Endgame, Bag: 0 | Clock: ⏱️ 0:30)

- **Played:** `O4 DONEES` (35, lv `U`) — ✅ Optimal
- **Optimal:** `O4 DONEES` (35, lv `U`)
- **Coaching:** Both engines agree that O4 DONEES is the optimal endgame play.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>O4 DONEES</code> (35) | Rack: <code>DEENOSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: O4 DONEES](./boards/turn-12-O4-DONEES.svg)

</details>
