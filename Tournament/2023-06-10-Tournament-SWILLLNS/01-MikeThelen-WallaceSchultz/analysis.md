# Scrabble Game Analysis: Mike Thelen vs. Wallace Schultz

- **Final Score:** Mike Thelen 469 – Wallace Schultz 440
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 7 | 4.6% | 1/1/4 | 4.70 | 1587 | 6 |
| MAGPIE | MikeThelen | 13 | 6 | 4.1% | 1/2/3 | 4.20 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `EIJRTYY` | `(exch JYY)` (0, lv `EIRT`) | 🟡 Small: `8E EYRY` (20, 1.1%) | 🟡 Small: `8E EYRY` (20, 1.4%) | - |
| 2 | Early (80) | `EGIIRST` | `6E GRI(M)IEST` (65) | ✅ Optimal | ✅ Optimal | 21:22 |
| 3 | Early (66) | `?DKNOOO` | `(Pass)` (0, lv `?DKNOOO`) | ❌ Large: `8H (L)OOKDOwN` (92, 20.2%) | ❌ Large: `1F bOONDO(C)K` (92, 13.6%) | 20:04 |
| 4 | Early (61) | `?DKNOOO` | `1L (C)OOK` (30, lv `?DNO`) | ❌ Large: `1F bOONDO(C)K` (92, 13.8%) | ✅ Optimal | - |
| 5 | Early (51) | `?DDNORT` | `2F DOwNTR(O)D` (68, lv `AESS`) | ✅ Optimal | ✅ Optimal | 15:00 |
| 6 | Middle (40) | `AAAESSW` | `F9 AWA` (33, lv `AESS`) | ✅ Optimal | ✅ Optimal | 13:59 |
| 7 | Middle (35) | `ADEIOSS` | `1A ADIOSES` (82, lv `AENS`) | ✅ Optimal | 🟠 Medium: `B6 JE(H)U` (30, 6.2%) | - |
| 8 | Middle (26) | `AEEJNSU` | `G11 JEU` (21, lv `AENS`) | 🟠 Medium: `B6 JE(H)U` (30, 4.8%) | ✅ Optimal | - |
| 9 | Middle (19) | `AAEILNS` | `A8 (C)ANALISE` (83, lv `AIIN`) | ✅ Optimal | ❌ Large: `8J B(R)AIN` (8, 8.3%) | 7:32 |
| 10 | Middle (10) | `ABEIINY` | `M11 BEY` (31, lv `AIIN`) | ❌ Large: `8J B(R)AINY` (36, 10.6%) | 🟠 Medium: `8J F(R)IG` (9, 3.6%) | 4:55 |
| 11 | EarlyPE (3) | `AFGHIIN` | `I8 IF` (20, lv `AGHIN`) | ✅ Optimal (`13C FA(Y)`, 18) | 🟡 Suboptimal: `8K (R)IVEN` (27, +28 pts) | ⏱️ 1:16 |
| 12 | Endgame (0) | `AEGHINV` | `3A HAV(E)N` (22) | ❌ Large: `8K (R)IVEN` (27, +28 pts) | ✅ Optimal | ⏱️ 0:14 |
| 13 | Endgame (0) | `EGI` | `N9 GIE` (10) | ✅ Optimal | - | - |

---

## High-Level Summary

Mike Thelen defeated Wallace Schultz 469-440 in a match featuring varying engine assessments, with Macondo estimating a 4.70 mistake index (1587 ELO) and MAGPIE estimating a 4.20 mistake index. The game included several high-severity errors on both sides, notably clumsy tile management early on and sub-optimal endgame sequencing. Despite these inaccuracies, the player secured the victory by capitalizing on mid-game board openings and maintaining adequate scoring momentum.

## Key Mistake Patterns & Top Takeaways

1. Avoid passing or dumping power tiles inefficiently when heavy scoring options like hooks or parallel setups are available on the board.
2. Prioritize cleaner vowel-consonant balance and rack maintenance during the midgame to avoid getting stuck with awkward letters like J, Y, and V in tight spaces.
3. Manage time reserves more effectively in the pre-endgame to prevent severe unforced errors under time pressure (<= 3:00 remaining).

## Clock & Time-Trouble Review

The player ran into severe time trouble late in the game, dropping to 1:16 on turn 11 and 0:14 on turn 12. This extreme time pressure contributed directly to inaccuracies and sub-optimal tile placements in the pre-endgame phase.

## Turn-by-Turn Coaching Notes

### Turn 1 (`EIJRTYY` — Early, Bag: 86)

- **Played:** `(exch JYY)` (0, lv `EIRT`) — Macondo: 🟡 Small (1.1%, -2.7 eq) | MAGPIE: 🟡 Small (1.4%, -3.5 eq)
- **Optimal:** `8E EYRY` (20, lv `IJT`)
- **Coaching:** Both engines agree that exchanging JYY to keep EIRT is a small-loss alternative compared to playing EYRY for 20 points.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>8E EYRY</code> (20) | Rack: <code>EIJRTYY</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 8E EYRY](./boards/turn-01-8E-EYRY.svg)

</details>

### Turn 2 (`EGIIRST` — Early, Bag: 80 | Clock: 21:22)

- **Played:** `6E GRI(M)IEST` (65) — ✅ Optimal
- **Optimal:** `6E GRI(M)IEST` (65)
- **Coaching:** Played 6E GRI(M)IEST for an optimal 65 points, fully utilizing the rack's blank and matching engine evaluations.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>6E GRI(M)IEST</code> (65) | Rack: <code>EGIIRST</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: 6E GRI(M)IEST](./boards/turn-02-6E-GRIMIEST.svg)

</details>

### Turn 3 (`?DKNOOO` — Early, Bag: 66 | Clock: 20:04)

- **Played:** `(Pass)` (0, lv `?DKNOOO`) — Macondo: ❌ Large (20.2%, -41.4 eq) | MAGPIE: ❌ Large (13.6%, -26.9 eq)
- **Optimal (Macondo):** `8H (L)OOKDOwN` (92)
- **Optimal (MAGPIE):** `1F bOONDO(C)K` (92)
- **Coaching:** Passing with ?DKNOOO is evaluated as a large-loss mistake by Macondo, which preferred 8H (L)OOKDOwN, while MAGPIE flagged a large loss compared to 1F bOONDO(C)K.

<details>
<summary>Boards on Turn 3 — Macondo: <code>8H (L)OOKDOwN</code> (92) | MAGPIE: <code>1F bOONDO(C)K</code> (92) | Rack: <code>?DKNOOO</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

**Macondo Optimal:** `8H (L)OOKDOwN` (92)

![Turn 3 Board (Macondo): 8H (L)OOKDOwN](./boards/turn-03-8H-LOOKDOwN.svg)

**MAGPIE Optimal:** `1F bOONDO(C)K` (92)

![Turn 3 Board (MAGPIE): 1F bOONDO(C)K](./boards/turn-03-1F-bOONDOCK.svg)

</details>

### Turn 4 (`?DKNOOO` — Early, Bag: 61)

- **Played:** `1L (C)OOK` (30, lv `?DNO`) — Macondo: ❌ Large (13.8%, -28.4 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `1F bOONDO(C)K` (92)
- **Optimal (MAGPIE):** `2F DOwNTR(O)D` (68)
- **Coaching:** Played 1L (C)OOK for 30 points, missing the heavier optimal options identified by both Macondo and MAGPIE.

<details>
<summary>Boards on Turn 4 — Macondo: <code>1F bOONDO(C)K</code> (92) | MAGPIE: <code>2F DOwNTR(O)D</code> (68) | Rack: <code>?DKNOOO</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Macondo Optimal:** `1F bOONDO(C)K` (92)

![Turn 4 Board (Macondo): 1F bOONDO(C)K](./boards/turn-04-1F-bOONDOCK.svg)

**MAGPIE Optimal:** `2F DOwNTR(O)D` (68)

![Turn 4 Board (MAGPIE): 2F DOwNTR(O)D](./boards/turn-04-2F-DOwNTROD.svg)

</details>

### Turn 5 (`?DDNORT` — Early, Bag: 51 | Clock: 15:00)

- **Played:** `2F DOwNTR(O)D` (68, lv `AESS`) — ✅ Optimal
- **Optimal (Macondo):** `2F DOwNTR(O)D` (68)
- **Optimal (MAGPIE):** `F9 AWA` (33, lv `AESS`)
- **Coaching:** Played 2F DOwNTR(O)D for an optimal 68 points, agreeing with Macondo while MAGPIE evaluated alternative opening lines.

<details>
<summary>Boards on Turn 5 — Macondo: <code>2F DOwNTR(O)D</code> (68) | MAGPIE: <code>F9 AWA</code> (33) | Rack: <code>?DDNORT</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

**Macondo Optimal:** `2F DOwNTR(O)D` (68)

![Turn 5 Board (Macondo): 2F DOwNTR(O)D](./boards/turn-05-2F-DOwNTROD.svg)

**MAGPIE Optimal:** `F9 AWA` (33)

![Turn 5 Board (MAGPIE): F9 AWA](./boards/turn-05-F9-AWA.svg)

</details>

### Turn 6 (`AAAESSW` — Middle, Bag: 40 | Clock: 13:59)

- **Played:** `F9 AWA` (33, lv `AESS`) — ✅ Optimal
- **Optimal (Macondo):** `F9 AWA` (33, lv `AESS`)
- **Optimal (MAGPIE):** `1A ADIOSES` (82)
- **Coaching:** Played F9 AWA for 33 points, matching Macondo's optimal line while MAGPIE preferred 1A ADIOSES.

<details>
<summary>Boards on Turn 6 — Macondo: <code>F9 AWA</code> (33) | MAGPIE: <code>1A ADIOSES</code> (82) | Rack: <code>AAAESSW</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

**Macondo Optimal:** `F9 AWA` (33)

![Turn 6 Board (Macondo): F9 AWA](./boards/turn-06-F9-AWA.svg)

**MAGPIE Optimal:** `1A ADIOSES` (82)

![Turn 6 Board (MAGPIE): 1A ADIOSES](./boards/turn-06-1A-ADIOSES.svg)

</details>

### Turn 7 (`ADEIOSS` — Middle, Bag: 35)

- **Played:** `1A ADIOSES` (82, lv `AENS`) — Macondo: ✅ Optimal | MAGPIE: 🟠 Medium (6.2%, -9.0 eq)
- **Optimal (Macondo):** `1A ADIOSES` (82)
- **Optimal (MAGPIE):** `B6 JE(H)U` (30, lv `AENS`)
- **Coaching:** Played 1A ADIOSES for an optimal 82 points, which Macondo rated as best while MAGPIE preferred alternative scoring lines.

<details>
<summary>Boards on Turn 7 — Macondo: <code>1A ADIOSES</code> (82) | MAGPIE: <code>B6 JE(H)U</code> (30) | Rack: <code>ADEIOSS</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

**Macondo Optimal:** `1A ADIOSES` (82)

![Turn 7 Board (Macondo): 1A ADIOSES](./boards/turn-07-1A-ADIOSES.svg)

**MAGPIE Optimal:** `B6 JE(H)U` (30)

![Turn 7 Board (MAGPIE): B6 JE(H)U](./boards/turn-07-B6-JEHU.svg)

</details>

### Turn 8 (`AEEJNSU` — Middle, Bag: 26)

- **Played:** `G11 JEU` (21, lv `AENS`) — Macondo: 🟠 Medium (4.8%, -6.1 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `B6 JE(H)U` (30, lv `AENS`)
- **Optimal (MAGPIE):** `A8 (C)ANALISE` (83)
- **Coaching:** Played G11 JEU for 21 points, flagged by Macondo as a medium mistake compared to B6 JE(H)U, while MAGPIE preferred A8 (C)ANALISE.

<details>
<summary>Boards on Turn 8 — Macondo: <code>B6 JE(H)U</code> (30) | MAGPIE: <code>A8 (C)ANALISE</code> (83) | Rack: <code>AEEJNSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

**Macondo Optimal:** `B6 JE(H)U` (30)

![Turn 8 Board (Macondo): B6 JE(H)U](./boards/turn-08-B6-JEHU.svg)

**MAGPIE Optimal:** `A8 (C)ANALISE` (83)

![Turn 8 Board (MAGPIE): A8 (C)ANALISE](./boards/turn-08-A8-CANALISE.svg)

</details>

### Turn 9 (`AAEILNS` — Middle, Bag: 19 | Clock: 7:32)

- **Played:** `A8 (C)ANALISE` (83, lv `AIIN`) — Macondo: ✅ Optimal | MAGPIE: ❌ Large (8.3%, -4.0 eq)
- **Optimal (Macondo):** `A8 (C)ANALISE` (83)
- **Optimal (MAGPIE):** `8J B(R)AIN` (8, lv `EIY`)
- **Coaching:** Played A8 (C)ANALISE for an optimal 83 points, keeping AIIN on the rack and aligning with Macondo's evaluation.

<details>
<summary>Boards on Turn 9 — Macondo: <code>A8 (C)ANALISE</code> (83) | MAGPIE: <code>8J B(R)AIN</code> (8) | Rack: <code>AAEILNS</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `A8 (C)ANALISE` (83)

![Turn 9 Board (Macondo): A8 (C)ANALISE](./boards/turn-09-A8-CANALISE.svg)

**MAGPIE Optimal:** `8J B(R)AIN` (8)

![Turn 9 Board (MAGPIE): 8J B(R)AIN](./boards/turn-09-8J-BRAIN.svg)

</details>

### Turn 10 (`ABEIINY` — Middle, Bag: 10 | Clock: 4:55)

- **Played:** `M11 BEY` (31, lv `AIIN`) — Macondo: ❌ Large (10.6%, -6.9 eq) | MAGPIE: 🟠 Medium (3.6%, +4.0 eq)
- **Optimal (Macondo):** `8J B(R)AINY` (36, lv `EI`)
- **Optimal (MAGPIE):** `8J F(R)IG` (9, lv `AHIN`)
- **Coaching:** Played M11 BEY for 31 points, which Macondo penalized as a large mistake compared to 8J B(R)AINY and MAGPIE evaluated as sub-optimal.

<details>
<summary>Boards on Turn 10 — Macondo: <code>8J B(R)AINY</code> (36) | MAGPIE: <code>8J F(R)IG</code> (9) | Rack: <code>ABEIINY</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `8J B(R)AINY` (36)

![Turn 10 Board (Macondo): 8J B(R)AINY](./boards/turn-10-8J-BRAINY.svg)

**MAGPIE Optimal:** `8J F(R)IG` (9)

![Turn 10 Board (MAGPIE): 8J F(R)IG](./boards/turn-10-8J-FRIG.svg)

</details>

### Turn 11 (`AFGHIIN` — EarlyPE, Bag: 3 | Clock: ⏱️ 1:16)

- **Played:** `I8 IF` (20, lv `AGHIN`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (+28 pts, -28.0 eq)
- **Optimal (Macondo):** `13C FA(Y)` (18, lv `GHIIN`)
- **Optimal (MAGPIE):** `8K (R)IVEN` (27, lv `AGH`)
- **Coaching:** Played I8 IF under time pressure (1:16 left), matching Macondo's optimal score while MAGPIE preferred 3A HAV(E)N or 8K (R)IVEN.

<details>
<summary>Boards on Turn 11 — Macondo: <code>13C FA(Y)</code> (18) | MAGPIE: <code>8K (R)IVEN</code> (27) | Rack: <code>AFGHIIN</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `13C FA(Y)` (18)

![Turn 11 Board (Macondo): 13C FA(Y)](./boards/turn-11-13C-FAY.svg)

**MAGPIE Optimal:** `8K (R)IVEN` (27)

![Turn 11 Board (MAGPIE): 8K (R)IVEN](./boards/turn-11-8K-RIVEN.svg)

</details>

### Turn 12 (`AEGHINV` — Endgame, Bag: 0 | Clock: ⏱️ 0:14)

- **Played:** `3A HAV(E)N` (22) — Macondo: ❌ Large (+28 pts) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `8K (R)IVEN` (27)
- **Optimal (MAGPIE):** `N9 GIE` (10)
- **Coaching:** Played 3A HAV(E)N for 22 points in severe time trouble (0:14 left), which Macondo marked as a large loss compared to 8K (R)IVEN.

<details>
<summary>Boards on Turn 12 — Macondo: <code>8K (R)IVEN</code> (27) | MAGPIE: <code>N9 GIE</code> (10) | Rack: <code>AEGHINV</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

**Macondo Optimal:** `8K (R)IVEN` (27)

![Turn 12 Board (Macondo): 8K (R)IVEN](./boards/turn-12-8K-RIVEN.svg)

**MAGPIE Optimal:** `N9 GIE` (10)

![Turn 12 Board (MAGPIE): N9 GIE](./boards/turn-12-N9-GIE.svg)

</details>

### Turn 13 (`EGI` — Endgame, Bag: 0)

- **Played:** `N9 GIE` (10) — ✅ Optimal
- **Optimal:** `N9 GIE` (10)
- **Coaching:** Played N9 GIE for 10 points to close out the game perfectly, matching the optimal endgame line.

<details>
<summary>Board on Turn 13 — Optimal (Macondo): <code>N9 GIE</code> (10) | Rack: <code>EGI</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: N9 GIE](./boards/turn-13-N9-GIE.svg)

</details>
