# Scrabble Game Analysis: Mike Thelen vs. Jay Levin

- **Final Score:** Mike Thelen 387 – Jay Levin 409
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 16 | 5 | 2.9% | 5/5/1 | 4.50 | 1612 | 1 |
| MAGPIE | MikeThelen | 16 | 3 | 3.1% | 5/3/2 | 4.50 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `EIINOTU` | `8F ETUI` (8, lv `INO`) | 🟡 Small: `(exch IOU)` (0, 2.7%) | 🟠 Medium: `(exch IOU)` (0, 3.0%) | 24:15 |
| 2 | Early (76) | `ADIMNOY` | `H1 MONY` (52, lv `ADI`) | ✅ Optimal | 🟡 Small: `H1 DYNAMO` (52, 0.6%) | - |
| 3 | Early (70) | `ADIIKRV` | `7I KIR` (23, lv `ADIV`) | 🟠 Medium: `7I KIVA` (27, 3.8%) | 🟠 Medium: `7I KIVA` (27, 3.5%) | - |
| 4 | Early (64) | `AADIRVV` | `9I DIVA` (20, lv `ARV`) | 🟡 Small: `K2 RAVI(ER)` (18, 2.4%) | 🟡 Small: `K2 VARI(ER)` (18, 2.2%) | - |
| 5 | Early (56) | `AAIRRSV` | `K3 RAV(ER)` (16, lv `AIRS`) | 🟡 Small: `10L VAR` (17, 0.9%) | 🟡 Small: `10L VAR` (17, 1.4%) | 12:59 |
| 6 | Early (51) | `AAFIRSW` | `K9 (V)AW` (18, lv `AFIRS`) | ✅ Optimal | 🟡 Small: `10C WAIFS` (29, 0.7%) | 11:09 |
| 7 | Middle (46) | `AAEFIRS` | `J9 (I)F` (26) | 🟠 Medium: `4K (A)FAR` (26, 6.5%) | ❌ Large: `4K (A)FAR` (26, 7.8%) | - |
| 8 | Middle (38) | `AAEIRSS` | `H12 (H)AES` (21, lv `AIRS`) | ✅ Optimal | ✅ Optimal | - |
| 9 | Middle (31) | `AINPRSZ` | `N7 P(H)IZ` (38, lv `ANRS`) | 🟠 Medium: `O12 SPAZ` (59, 4.7%) | 🟠 Medium: `O12 SPAZ` (59, 5.8%) | 6:31 |
| 10 | Middle (24) | `AEINRSU` | `15A ANURESI(S)` (77) | ✅ Optimal | ✅ Optimal | 6:00 |
| 11 | Middle (15) | `EEENPTU` | `M11 T(E)PEE` (14, lv `ENU`) | 🟠 Medium: `L1 P(LI)E` (22, 4.3%) | 🟡 Small: `L1 P(LI)E` (22, 1.5%) | 4:48 |
| 12 | EarlyPE (6) | `ENOOOQU` | `D11 QUE(ER)` (28, lv `NOOO`) | ❌ Large: `4K (A)N` (10, 9.8%) | ❌ Large: `4J N(A)E` (14, 22.7%) | - |
| 13 | Endgame (0) | `LNOOOST` | `4J L(A)T` (14, lv `OS`) | ✅ Optimal | 🟡 Suboptimal: `F10 OS` (20, +7 pts) | ⏱️ 1:31 |
| 14 | Endgame (0) | `NOOOS` | `O5 NOO(N)` (8, lv `S`) | 🟡 Small: `F10 OS` (20, +7 pts) | 🟡 Suboptimal: `O1 OS` (14, +12 pts) | - |
| 15 | Endgame (0) | `OS` | `1G O(MA)` (5) | 🟠 Medium: `O1 OS` (14, +12 pts) | 🟡 Suboptimal: `10J (FA)S` (12, +1 pts) | ⏱️ 0:10 |
| 16 | Endgame (0) | `S` | `11D (Qi)S` (11) | 🟡 Small: `10J (FA)S` (12, +1 pts) | - | ⏱️ 0:10 |

---

## High-Level Summary

Mike Thelen lost a 387-409 game to Jay Levin, hampered by a high mistake count and several costly inaccuracies across both engines' evaluations. Macondo recorded an average win loss of 2.9% with a 4.50 mistake index and 5 small, 5 medium, and 1 large mistake, while MAGPIE flagged 5 small, 3 medium, and 2 large mistakes. The defeat was sealed by suboptimal endgame execution and missed opportunities to control the board earlier in the match.

## Key Mistake Patterns & Top Takeaways

1. Manage power tiles and low-scoring dumps more carefully; playing awkward combinations like QUE(ER) with redundant letters leaves severe scoring deficits.
2. Prioritize optimal tile retention over minor scoring gains in the early and middle game to avoid leaving weak racks such as ADIV or redundant vowels.
3. Preserve time in the middle game to calculate precise endgame point-outs, as severe time trouble led to sub-optimal tracking and point losses on the final turns.

## Clock & Time-Trouble Review

The player entered serious time trouble late in the game, dropping to 1:31 by turn 13 and down to 10 seconds on turns 15 and 16. Several endgame inaccuracies directly stem from rushing under time pressure with under two minutes remaining.

## Turn-by-Turn Coaching Notes

### Turn 1 (`EIINOTU` — Early, Bag: 86 | Clock: 24:15)

- **Played:** `8F ETUI` (8, lv `INO`) — Macondo: 🟡 Small (2.7%, -5.9 eq) | MAGPIE: 🟠 Medium (3.0%)
- **Optimal:** `(exch IOU)` (0, lv `EINT`)
- **Coaching:** Both engines agree that exchanging IOU is superior to dumping 8F ETUI for 8 points, which leaves a weak INO rack.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>(exch IOU)</code> (0) | Rack: <code>EIINOTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: (exch IOU)](./boards/turn-01-exch-IOU.svg)

</details>

### Turn 2 (`ADIMNOY` — Early, Bag: 76)

- **Played:** `H1 MONY` (52, lv `ADI`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (0.6%, -2.0 eq)
- **Optimal (Macondo):** `H1 MONY` (52, lv `ADI`)
- **Optimal (MAGPIE):** `H1 DYNAMO` (52, lv `I`)
- **Coaching:** Macondo rates H1 MONY as optimal for 52 points, while MAGPIE prefers H1 DYNAMO for the same score with a marginally better leave.

<details>
<summary>Boards on Turn 2 — Macondo: <code>H1 MONY</code> (52) | MAGPIE: <code>H1 DYNAMO</code> (52) | Rack: <code>ADIMNOY</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `H1 MONY` (52)

![Turn 2 Board (Macondo): H1 MONY](./boards/turn-02-H1-MONY.svg)

**MAGPIE Optimal:** `H1 DYNAMO` (52)

![Turn 2 Board (MAGPIE): H1 DYNAMO](./boards/turn-02-H1-DYNAMO.svg)

</details>

### Turn 3 (`ADIIKRV` — Early, Bag: 70)

- **Played:** `7I KIR` (23, lv `ADIV`) — Macondo: 🟠 Medium (3.8%, -8.4 eq) | MAGPIE: 🟠 Medium (3.5%)
- **Optimal:** `7I KIVA` (27, lv `DIR`)
- **Coaching:** Both engines penalize 7I KIR as a medium mistake, noting that 7I KIVA yields higher score and better leave equity.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>7I KIVA</code> (27) | Rack: <code>ADIIKRV</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: 7I KIVA](./boards/turn-03-7I-KIVA.svg)

</details>

### Turn 4 (`AADIRVV` — Early, Bag: 64)

- **Played:** `9I DIVA` (20, lv `ARV`) — Macondo: 🟡 Small (2.4%, -5.5 eq) | MAGPIE: 🟡 Small (2.2%, -4.8 eq)
- **Optimal (Macondo):** `K2 RAVI(ER)` (18, lv `ADV`)
- **Optimal (MAGPIE):** `K2 VARI(ER)` (18, lv `ADV`)
- **Coaching:** Macondo and MAGPIE prefer hooking through K2 with RAVI(ER) or VARI(ER) over playing 9I DIVA, though both rank it as a small inaccuracy.

<details>
<summary>Boards on Turn 4 — Macondo: <code>K2 RAVI(ER)</code> (18) | MAGPIE: <code>K2 VARI(ER)</code> (18) | Rack: <code>AADIRVV</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Macondo Optimal:** `K2 RAVI(ER)` (18)

![Turn 4 Board (Macondo): K2 RAVI(ER)](./boards/turn-04-K2-RAVIER.svg)

**MAGPIE Optimal:** `K2 VARI(ER)` (18)

![Turn 4 Board (MAGPIE): K2 VARI(ER)](./boards/turn-04-K2-VARIER.svg)

</details>

### Turn 5 (`AAIRRSV` — Early, Bag: 56 | Clock: 12:59)

- **Played:** `K3 RAV(ER)` (16, lv `AIRS`) — Macondo: 🟡 Small (0.9%, -2.3 eq) | MAGPIE: 🟡 Small (1.4%, -3.2 eq)
- **Optimal:** `10L VAR` (17, lv `AIRS`)
- **Coaching:** Both engines favor 10L VAR over K3 RAV(ER) by a narrow equity margin.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>10L VAR</code> (17) | Rack: <code>AAIRRSV</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: 10L VAR](./boards/turn-05-10L-VAR.svg)

</details>

### Turn 6 (`AAFIRSW` — Early, Bag: 51 | Clock: 11:09)

- **Played:** `K9 (V)AW` (18, lv `AFIRS`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (0.7%, -1.5 eq)
- **Optimal (Macondo):** `K9 (V)AW` (18, lv `AFIRS`)
- **Optimal (MAGPIE):** `10C WAIFS` (29, lv `AR`)
- **Coaching:** Macondo rates K9 (V)AW as optimal, whereas MAGPIE prefers 10C WAIFS for a higher score.

<details>
<summary>Boards on Turn 6 — Macondo: <code>K9 (V)AW</code> (18) | MAGPIE: <code>10C WAIFS</code> (29) | Rack: <code>AAFIRSW</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

**Macondo Optimal:** `K9 (V)AW` (18)

![Turn 6 Board (Macondo): K9 (V)AW](./boards/turn-06-K9-VAW.svg)

**MAGPIE Optimal:** `10C WAIFS` (29)

![Turn 6 Board (MAGPIE): 10C WAIFS](./boards/turn-06-10C-WAIFS.svg)

</details>

### Turn 7 (`AAEFIRS` — Middle, Bag: 46)

- **Played:** `J9 (I)F` (26) — Macondo: 🟠 Medium (6.5%) | MAGPIE: ❌ Large (7.8%)
- **Optimal:** `4K (A)FAR` (26, lv `AEIS`)
- **Coaching:** Both engines flag J9 (I)F as a costly error, noting 4K (A)FAR preserves a much stronger AEIS leave.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>4K (A)FAR</code> (26) | Rack: <code>AAEFIRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: 4K (A)FAR](./boards/turn-07-4K-AFAR.svg)

</details>

### Turn 8 (`AAEIRSS` — Middle, Bag: 38)

- **Played:** `H12 (H)AES` (21, lv `AIRS`) — ✅ Optimal
- **Optimal:** `H12 (H)AES` (21, lv `AIRS`)
- **Coaching:** Both engines validate H12 (H)AES as an optimal placement maintaining a clean AIRS leave.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>H12 (H)AES</code> (21) | Rack: <code>AAEIRSS</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: H12 (H)AES](./boards/turn-08-H12-HAES.svg)

</details>

### Turn 9 (`AINPRSZ` — Middle, Bag: 31 | Clock: 6:31)

- **Played:** `N7 P(H)IZ` (38, lv `ANRS`) — Macondo: 🟠 Medium (4.7%, -8.9 eq) | MAGPIE: 🟠 Medium (5.8%, -10.1 eq)
- **Optimal:** `O12 SPAZ` (59, lv `INR`)
- **Coaching:** Both engines classify N7 P(H)IZ as a medium mistake, preferring O12 SPAZ for significantly more points and a better leave.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>O12 SPAZ</code> (59) | Rack: <code>AINPRSZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: O12 SPAZ](./boards/turn-09-O12-SPAZ.svg)

</details>

### Turn 10 (`AEINRSU` — Middle, Bag: 24 | Clock: 6:00)

- **Played:** `15A ANURESI(S)` (77) — ✅ Optimal
- **Optimal:** `15A ANURESI(S)` (77)
- **Coaching:** Both engines mark the bingo 15A ANURESI(S) as optimal, emptying the rack cleanly for 77 points.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>15A ANURESI(S)</code> (77) | Rack: <code>AEINRSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: 15A ANURESI(S)](./boards/turn-10-15A-ANURESIS.svg)

</details>

### Turn 11 (`EEENPTU` — Middle, Bag: 15 | Clock: 4:48)

- **Played:** `M11 T(E)PEE` (14, lv `ENU`) — Macondo: 🟠 Medium (4.3%, -6.2 eq) | MAGPIE: 🟡 Small (1.5%, -10.9 eq)
- **Optimal:** `L1 P(LI)E` (22, lv `EENTU`)
- **Coaching:** Both engines agree that L1 P(LI)E is superior in equity and score compared to M11 T(E)PEE.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>L1 P(LI)E</code> (22) | Rack: <code>EEENPTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: L1 P(LI)E](./boards/turn-11-L1-PLIE.svg)

</details>

### Turn 12 (`ENOOOQU` — EarlyPE, Bag: 6)

- **Played:** `D11 QUE(ER)` (28, lv `NOOO`) — Macondo: ❌ Large (9.8%, -8.5 eq) | MAGPIE: ❌ Large (22.7%)
- **Optimal (Macondo):** `4K (A)N` (10, lv `EOOOQU`)
- **Optimal (MAGPIE):** `4J N(A)E` (14, lv `OOOQU`)
- **Coaching:** Both engines penalize D11 QUE(ER) as a large mistake for committing the Q awkwardly into a closed board instead of finding safer defensive alternatives.

<details>
<summary>Boards on Turn 12 — Macondo: <code>4K (A)N</code> (10) | MAGPIE: <code>4J N(A)E</code> (14) | Rack: <code>ENOOOQU</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

**Macondo Optimal:** `4K (A)N` (10)

![Turn 12 Board (Macondo): 4K (A)N](./boards/turn-12-4K-AN.svg)

**MAGPIE Optimal:** `4J N(A)E` (14)

![Turn 12 Board (MAGPIE): 4J N(A)E](./boards/turn-12-4J-NAE.svg)

</details>

### Turn 13 (`LNOOOST` — Endgame, Bag: 0 | Clock: ⏱️ 1:31)

- **Played:** `4J L(A)T` (14, lv `OS`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (+7 pts, -7.0 eq)
- **Optimal (Macondo):** `4J L(A)T` (14)
- **Optimal (MAGPIE):** `F10 OS` (20, lv `NOO`)
- **Coaching:** Macondo ranks 4J L(A)T as optimal, while MAGPIE favors F10 OS in this endgame phase.

<details>
<summary>Boards on Turn 13 — Macondo: <code>4J L(A)T</code> (14) | MAGPIE: <code>F10 OS</code> (20) | Rack: <code>LNOOOST</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

**Macondo Optimal:** `4J L(A)T` (14)

![Turn 13 Board (Macondo): 4J L(A)T](./boards/turn-13-4J-LAT.svg)

**MAGPIE Optimal:** `F10 OS` (20)

![Turn 13 Board (MAGPIE): F10 OS](./boards/turn-13-F10-OS.svg)

</details>

### Turn 14 (`NOOOS` — Endgame, Bag: 0)

- **Played:** `O5 NOO(N)` (8, lv `S`) — Macondo: 🟡 Small (+7 pts) | MAGPIE: 🟡 Suboptimal (+12 pts, -12.0 eq)
- **Optimal (Macondo):** `F10 OS` (20)
- **Optimal (MAGPIE):** `O1 OS` (14)
- **Coaching:** Macondo evaluates O5 NOO(N) as a small error compared to F10 OS, while MAGPIE prefers 1G O(MA).

<details>
<summary>Boards on Turn 14 — Macondo: <code>F10 OS</code> (20) | MAGPIE: <code>O1 OS</code> (14) | Rack: <code>NOOOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

**Macondo Optimal:** `F10 OS` (20)

![Turn 14 Board (Macondo): F10 OS](./boards/turn-14-F10-OS.svg)

**MAGPIE Optimal:** `O1 OS` (14)

![Turn 14 Board (MAGPIE): O1 OS](./boards/turn-14-O1-OS.svg)

</details>

### Turn 15 (`OS` — Endgame, Bag: 0 | Clock: ⏱️ 0:10)

- **Played:** `1G O(MA)` (5) — Macondo: 🟠 Medium (+12 pts) | MAGPIE: 🟡 Suboptimal (+1 pts, -1.0 eq)
- **Optimal (Macondo):** `O1 OS` (14)
- **Optimal (MAGPIE):** `10J (FA)S` (12)
- **Coaching:** Macondo highlights 1G O(MA) as suboptimal compared to O1 OS, while MAGPIE suggests 10J (FA)S.

<details>
<summary>Boards on Turn 15 — Macondo: <code>O1 OS</code> (14) | MAGPIE: <code>10J (FA)S</code> (12) | Rack: <code>OS</code></summary>

[Shareable position (no moves shown)](./boards/turn-15-position.svg)

**Macondo Optimal:** `O1 OS` (14)

![Turn 15 Board (Macondo): O1 OS](./boards/turn-15-O1-OS.svg)

**MAGPIE Optimal:** `10J (FA)S` (12)

![Turn 15 Board (MAGPIE): 10J (FA)S](./boards/turn-15-10J-FAS.svg)

</details>

### Turn 16 (`S` — Endgame, Bag: 0 | Clock: ⏱️ 0:10)

- **Played:** `11D (Qi)S` (11) — 🟡 Small (+1 pts)
- **Optimal:** `10J (FA)S` (12)
- **Coaching:** Macondo lists 11D (Qi)S as slightly sub-optimal compared to 10J (FA)S in the closing seconds.

<details>
<summary>Board on Turn 16 — Optimal (Macondo): <code>10J (FA)S</code> (12) | Rack: <code>S</code></summary>

[Shareable position (no moves shown)](./boards/turn-16-position.svg)

![Turn 16 Board: 10J (FA)S](./boards/turn-16-10J-FAS.svg)

</details>
