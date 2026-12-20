# Scrabble Game Analysis: Mike Thelen vs. Laraine Chapman

- **Final Score:** Mike Thelen 318 – Laraine Chapman 345
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 15 | 5 | 6.8% | 4/2/4 | 5.80 | 1450 | 2 |
| MAGPIE | MikeThelen | 15 | 4 | 6.1% | 2/2/4 | 5.40 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `EINNNOU` | `8H UNION` (12, lv `EN`) | ✅ Optimal | ✅ Optimal | 24:30 |
| 2 | Early (76) | `AEEEENX` | `4J (D)EX` (22, lv `AEEEN`) | 🟠 Medium: `9I E(R)NE` (12, 3.5%) | 🟠 Medium: `L7 A(N)NEXE` (26, 4.1%) | 21:56 |
| 3 | Early (72) | `AEEEEGN` | `7F GANE(V)` (25, lv `EEE`) | ✅ Optimal | 🟡 Suboptimal: `10D AGEE` (15, 0.2%) | 21:21 |
| 4 | Early (65) | `AAEEEIL` | `(exch EEAAI)` (0) | 🟡 Small: `10E ALEE` (15, 1.6%) | 🟡 Small: `10E ALEE` (15, 2.2%) | - |
| 5 | Early (63) | `AAEELRS` | `9J (R)EAL` (9, lv `AERS`) | 🟠 Medium: `10F AE` (13, 4.3%) | 🟡 Small: `10F AE` (13, 2.1%) | - |
| 6 | Early (53) | `AEGHRST` | `10C GATHERS` (78) | ✅ Optimal | ✅ Optimal | 14:48 |
| 7 | Middle (42) | `EMNOOSV` | `1L MO(P)E` (33, lv `NOSV`) | 🟡 Small: `12D V(R)OOM` (26, 2.0%) | 🟡 Suboptimal: `12D V(R)OOM` (26, 0.1%) | 12:19 |
| 8 | Middle (35) | `KLNOOSV` | `O5 NOOK` (30, lv `LSV`) | ❌ Large: `H1 VOLKS` (58, 11.3%) | ❌ Large: `H1 VOLKS` (58, 13.8%) | - |
| 9 | Middle (26) | `DLNOSUV` | `C12 (W)UD` (14, lv `LNOSV`) | ❌ Large: `C2 VOUD(O)N` (22, 13.4%) | ❌ Large: `C3 VOD(O)UN` (22, 16.6%) | 7:48 |
| 10 | Middle (20) | `ELNOSTV` | `E4 V(ET)` (6, lv `ELNOST`) | ❌ Large: `N9 SOLVENT` (79, 38.2%) | ❌ Large: `N9 SOLVENT` (79, 33.6%) | - |
| 11 | Middle (14) | `AEILNOS` | `M9 (L)O(Y)AL` (16, lv `EINS`) | 🟡 Small: `7A LION` (17, 2.0%) | 🟠 Medium: `M9 (L)A(Y)IN` (16, 5.9%) | - |
| 12 | EarlyPE (7) | `AEEINPS` | `C1 NIP` (29, lv `AEES`) | ✅ Optimal | ✅ Optimal | 3:02 |
| 13 | PEG (1) | `ACEEIRS` | `(Pass)` (0, lv `ACEEIRS`) | ❌ Large: `H1 RICES` (31, 12.5%) | ✅ Optimal | ⏱️ 1:03 |
| 14 | Endgame (0) | `ACEEIRS` | `7B SEA` (29) | ✅ Optimal | 🟡 Suboptimal: `N12 RICE` (16, +3 pts) | - |
| 15 | Endgame (0) | `CEIR` | `14E (I)CIER` (13) | 🟡 Small: `N12 RICE` (16, +3 pts) | - | - |

---

## High-Level Summary

Mike Thelen lost a 318-345 match against Laraine Chapman in NWL23. Both engines flagged multiple medium and large mistakes, resulting in a suboptimal mistake index of 5.80 (Macondo) and 5.40 (MAGPIE) alongside an estimated ELO of 1450. Major turning points included failing to capitalize on power tiles and missing heavy scoring opportunities in the middle game.

## Key Mistake Patterns & Top Takeaways

1. Prioritize capitalizing on high-scoring power tile placements, such as missing VOLKS on turn 8 and SOLVENT on turn 10, to avoid compounding equity losses.
2. Manage the clock effectively in the pre-endgame and endgame phases to prevent severe time-trouble inaccuracies like passing instead of playing out tiles.
3. Maintain balanced tile racks and leverage optimal rack leaves rather than dumping heavy consonant clusters or dumping high-equity vowels unnecessarily.

## Clock & Time-Trouble Review

The player dropped into time trouble late in the game, falling to 1:03 remaining by turn 13 and recording multiple costly errors in the pre-endgame and endgame under strict time constraints.

## Turn-by-Turn Coaching Notes

### Turn 1 (`EINNNOU` — Early, Bag: 86 | Clock: 24:30)

- **Played:** `8H UNION` (12, lv `EN`) — ✅ Optimal
- **Optimal:** `8H UNION` (12, lv `EN`)
- **Coaching:** Played 8H UNION for 12 points, keeping EN. Both engines agree this is the optimal opening play.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>8H UNION</code> (12) | Rack: <code>EINNNOU</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 8H UNION](./boards/turn-01-8H-UNION.svg)

</details>

### Turn 2 (`AEEEENX` — Early, Bag: 76 | Clock: 21:56)

- **Played:** `4J (D)EX` (22, lv `AEEEN`) — Macondo: 🟠 Medium (3.5%, -8.1 eq) | MAGPIE: 🟠 Medium (4.1%)
- **Optimal (Macondo):** `9I E(R)NE` (12, lv `AEEX`)
- **Optimal (MAGPIE):** `L7 A(N)NEXE` (26, lv `EE`)
- **Coaching:** Played 4J (D)EX for 22 points, keeping AEEEN. Macondo preferred 9I E(R)NE for -8.1 equity, while MAGPIE favored L7 A(N)NEXE.

<details>
<summary>Boards on Turn 2 — Macondo: <code>9I E(R)NE</code> (12) | MAGPIE: <code>L7 A(N)NEXE</code> (26) | Rack: <code>AEEEENX</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `9I E(R)NE` (12)

![Turn 2 Board (Macondo): 9I E(R)NE](./boards/turn-02-9I-ERNE.svg)

**MAGPIE Optimal:** `L7 A(N)NEXE` (26)

![Turn 2 Board (MAGPIE): L7 A(N)NEXE](./boards/turn-02-L7-ANNEXE.svg)

</details>

### Turn 3 (`AEEEEGN` — Early, Bag: 72 | Clock: 21:21)

- **Played:** `7F GANE(V)` (25, lv `EEE`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.2%, -0.7 eq)
- **Optimal (Macondo):** `7F GANE(V)` (25, lv `EEE`)
- **Optimal (MAGPIE):** `10D AGEE` (15, lv `EEN`)
- **Coaching:** Played 7F GANE(V) for 25 points, leaving EEE. Macondo rated it optimal, while MAGPIE flagged a minor suboptimal preference for 10D AGEE.

<details>
<summary>Boards on Turn 3 — Macondo: <code>7F GANE(V)</code> (25) | MAGPIE: <code>10D AGEE</code> (15) | Rack: <code>AEEEEGN</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

**Macondo Optimal:** `7F GANE(V)` (25)

![Turn 3 Board (Macondo): 7F GANE(V)](./boards/turn-03-7F-GANEV.svg)

**MAGPIE Optimal:** `10D AGEE` (15)

![Turn 3 Board (MAGPIE): 10D AGEE](./boards/turn-03-10D-AGEE.svg)

</details>

### Turn 4 (`AAEEEIL` — Early, Bag: 65)

- **Played:** `(exch EEAAI)` (0) — Macondo: 🟡 Small (1.6%) | MAGPIE: 🟡 Small (2.2%)
- **Optimal:** `10E ALEE` (15, lv `AEI`)
- **Coaching:** (exch EEAAI) scored 0 points. Both engines agreed on this small-loss exchange to clear heavy vowel duplication.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>10E ALEE</code> (15) | Rack: <code>AAEEEIL</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: 10E ALEE](./boards/turn-04-10E-ALEE.svg)

</details>

### Turn 5 (`AAEELRS` — Early, Bag: 63)

- **Played:** `9J (R)EAL` (9, lv `AERS`) — Macondo: 🟠 Medium (4.3%, -9.0 eq) | MAGPIE: 🟡 Small (2.1%, -3.5 eq)
- **Optimal:** `10F AE` (13, lv `AELRS`)
- **Coaching:** Played 9J (R)EAL for 9 points, leaving AERS. Macondo graded it as a medium mistake for losing 9.0 equity compared to 10F AE, while MAGPIE rated it a small mistake.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>10F AE</code> (13) | Rack: <code>AAEELRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: 10F AE](./boards/turn-05-10F-AE.svg)

</details>

### Turn 6 (`AEGHRST` — Early, Bag: 53 | Clock: 14:48)

- **Played:** `10C GATHERS` (78) — ✅ Optimal
- **Optimal:** `10C GATHERS` (78)
- **Coaching:** Played 10C GATHERS for 78 points with an empty leave. Both engines agree this is the optimal scoring play.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>10C GATHERS</code> (78) | Rack: <code>AEGHRST</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: 10C GATHERS](./boards/turn-06-10C-GATHERS.svg)

</details>

### Turn 7 (`EMNOOSV` — Middle, Bag: 42 | Clock: 12:19)

- **Played:** `1L MO(P)E` (33, lv `NOSV`) — Macondo: 🟡 Small (2.0%, -2.6 eq) | MAGPIE: 🟡 Suboptimal (0.1%, +0.7 eq)
- **Optimal:** `12D V(R)OOM` (26, lv `ENS`)
- **Coaching:** Played 1L MO(P)E for 33 points, leaving NOSV. Both engines concurred on this turn, though MAGPIE gave a slight +0.7 equity edge to 12D V(R)OOM.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>12D V(R)OOM</code> (26) | Rack: <code>EMNOOSV</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: 12D V(R)OOM](./boards/turn-07-12D-VROOM.svg)

</details>

### Turn 8 (`KLNOOSV` — Middle, Bag: 35)

- **Played:** `O5 NOOK` (30, lv `LSV`) — Macondo: ❌ Large (11.3%, -20.9 eq) | MAGPIE: ❌ Large (13.8%)
- **Optimal:** `H1 VOLKS` (58, lv `NO`)
- **Coaching:** Played O5 NOOK for 30 points, leaving LSV. Both engines flagged this as a large mistake, missing H1 VOLKS for 58 points.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>H1 VOLKS</code> (58) | Rack: <code>KLNOOSV</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: H1 VOLKS](./boards/turn-08-H1-VOLKS.svg)

</details>

### Turn 9 (`DLNOSUV` — Middle, Bag: 26 | Clock: 7:48)

- **Played:** `C12 (W)UD` (14, lv `LNOSV`) — Macondo: ❌ Large (13.4%, -19.1 eq) | MAGPIE: ❌ Large (16.6%)
- **Optimal (Macondo):** `C2 VOUD(O)N` (22, lv `LS`)
- **Optimal (MAGPIE):** `C3 VOD(O)UN` (22, lv `LS`)
- **Coaching:** Played C12 (W)UD for 14 points, leaving LNOSV. Both engines recorded this as a large mistake; Macondo preferred C2 VOUD(O)N while MAGPIE preferred C3 VOD(O)UN.

<details>
<summary>Boards on Turn 9 — Macondo: <code>C2 VOUD(O)N</code> (22) | MAGPIE: <code>C3 VOD(O)UN</code> (22) | Rack: <code>DLNOSUV</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `C2 VOUD(O)N` (22)

![Turn 9 Board (Macondo): C2 VOUD(O)N](./boards/turn-09-C2-VOUDON.svg)

**MAGPIE Optimal:** `C3 VOD(O)UN` (22)

![Turn 9 Board (MAGPIE): C3 VOD(O)UN](./boards/turn-09-C3-VODOUN.svg)

</details>

### Turn 10 (`ELNOSTV` — Middle, Bag: 20)

- **Played:** `E4 V(ET)` (6, lv `ELNOST`) — Macondo: ❌ Large (38.2%, -57.5 eq) | MAGPIE: ❌ Large (33.6%)
- **Optimal:** `N9 SOLVENT` (79)
- **Coaching:** Played E4 V(ET) for 6 points, leaving ELNOST. Both engines marked this as a severe large mistake, missing N9 SOLVENT for 79 points.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>N9 SOLVENT</code> (79) | Rack: <code>ELNOSTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: N9 SOLVENT](./boards/turn-10-N9-SOLVENT.svg)

</details>

### Turn 11 (`AEILNOS` — Middle, Bag: 14)

- **Played:** `M9 (L)O(Y)AL` (16, lv `EINS`) — Macondo: 🟡 Small (2.0%, -5.5 eq) | MAGPIE: 🟠 Medium (5.9%)
- **Optimal (Macondo):** `7A LION` (17, lv `AES`)
- **Optimal (MAGPIE):** `M9 (L)A(Y)IN` (16, lv `ELOS`)
- **Coaching:** Played M9 (L)O(Y)AL for 16 points, leaving EINS. Macondo assessed a small loss, while MAGPIE flagged a medium mistake and preferred M9 (L)A(Y)IN.

<details>
<summary>Boards on Turn 11 — Macondo: <code>7A LION</code> (17) | MAGPIE: <code>M9 (L)A(Y)IN</code> (16) | Rack: <code>AEILNOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `7A LION` (17)

![Turn 11 Board (Macondo): 7A LION](./boards/turn-11-7A-LION.svg)

**MAGPIE Optimal:** `M9 (L)A(Y)IN` (16)

![Turn 11 Board (MAGPIE): M9 (L)A(Y)IN](./boards/turn-11-M9-LAYIN.svg)

</details>

### Turn 12 (`AEEINPS` — EarlyPE, Bag: 7 | Clock: 3:02)

- **Played:** `C1 NIP` (29, lv `AEES`) — ✅ Optimal
- **Optimal:** `C1 NIP` (29, lv `AEES`)
- **Coaching:** Played C1 NIP for 29 points, leaving AEES. Both engines agreed this optimal move was correct.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>C1 NIP</code> (29) | Rack: <code>AEEINPS</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: C1 NIP](./boards/turn-12-C1-NIP.svg)

</details>

### Turn 13 (`ACEEIRS` — PEG, Bag: 1 | Clock: ⏱️ 1:03)

- **Played:** `(Pass)` (0, lv `ACEEIRS`) — Macondo: ❌ Large (12.5%) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `H1 RICES` (31, lv `AE`)
- **Optimal (MAGPIE):** `7B SEA` (29, lv `CEIR`)
- **Coaching:** Played (Pass) for 0 points with 1:03 remaining on the clock. Macondo penalized this as a large mistake for passing in time trouble instead of playing H1 RICES, while MAGPIE evaluated a subsequent line.

<details>
<summary>Boards on Turn 13 — Macondo: <code>H1 RICES</code> (31) | MAGPIE: <code>7B SEA</code> (29) | Rack: <code>ACEEIRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

**Macondo Optimal:** `H1 RICES` (31)

![Turn 13 Board (Macondo): H1 RICES](./boards/turn-13-H1-RICES.svg)

**MAGPIE Optimal:** `7B SEA` (29)

![Turn 13 Board (MAGPIE): 7B SEA](./boards/turn-13-7B-SEA.svg)

</details>

### Turn 14 (`ACEEIRS` — Endgame, Bag: 0)

- **Played:** `7B SEA` (29) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (+3 pts, -3.0 eq)
- **Optimal (Macondo):** `7B SEA` (29)
- **Optimal (MAGPIE):** `N12 RICE` (16)
- **Coaching:** Played 7B SEA for 29 points with an empty leave. Macondo rated it optimal, whereas MAGPIE evaluated suboptimal alternative lines.

<details>
<summary>Boards on Turn 14 — Macondo: <code>7B SEA</code> (29) | MAGPIE: <code>N12 RICE</code> (16) | Rack: <code>ACEEIRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

**Macondo Optimal:** `7B SEA` (29)

![Turn 14 Board (Macondo): 7B SEA](./boards/turn-14-7B-SEA.svg)

**MAGPIE Optimal:** `N12 RICE` (16)

![Turn 14 Board (MAGPIE): N12 RICE](./boards/turn-14-N12-RICE.svg)

</details>

### Turn 15 (`CEIR` — Endgame, Bag: 0)

- **Played:** `14E (I)CIER` (13) — 🟡 Small (+3 pts)
- **Optimal:** `N12 RICE` (16)
- **Coaching:** Played 14E (I)CIER for 13 points. Macondo evaluated this endgame play as a small loss compared to N12 RICE.

<details>
<summary>Board on Turn 15 — Optimal (Macondo): <code>N12 RICE</code> (16) | Rack: <code>CEIR</code></summary>

[Shareable position (no moves shown)](./boards/turn-15-position.svg)

![Turn 15 Board: N12 RICE](./boards/turn-15-N12-RICE.svg)

</details>
