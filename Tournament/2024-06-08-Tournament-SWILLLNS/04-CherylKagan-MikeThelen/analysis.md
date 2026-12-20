# Scrabble Game Analysis: Cheryl Kagan vs. Mike Thelen

- **Final Score:** Cheryl Kagan 393 – Mike Thelen 401
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 14 | 4 | 5.3% | 3/1/6 | 7.10 | 1287 | 3 |
| MAGPIE | MikeThelen | 14 | 3 | 3.9% | 3/2/3 | 4.60 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (81) | `?ADORWX` | `10H (T)AX` (26, lv `?DORW`) | 🟡 Small: `I12 OX` (22, 0.4%) | 🟡 Small: `I12 AX` (22, 2.9%) | 23:13 |
| 2 | Early (73) | `?DEHORW` | `K2 HEaDWOR(D)` (80) | ✅ Optimal | ✅ Optimal | 21:04 |
| 3 | Early (60) | `GINSSUV` | `8K (R)UNGS` (21, lv `ISV`) | ❌ Large: `L1 VINS` (31, 7.7%) | ❌ Large: `4J V(a)U` (10, 8.8%) | 16:50 |
| 4 | Early (53) | `ABIJSTU` | `D10 (F)UJI` (28, lv `ABST`) | ❌ Large: `2J B(H)AJI` (46, 10.4%) | ❌ Large: `2J B(H)AJI` (46, 7.2%) | - |
| 5 | Middle (47) | `ABEOSTU` | `5F BOUTA(D)ES` (61) | ✅ Optimal | ✅ Optimal | 14:09 |
| 6 | Middle (40) | `CEFLNOO` | `4J F(a)NO` (23, lv `CELO`) | ✅ Optimal | 🟡 Small: `B6 FO(O)` (21, 1.3%) | 12:05 |
| 7 | Middle (33) | `CEEILNO` | `2J C(H)IEL` (32, lv `ENO`) | ❌ Large: `O1 CINEOLE(S)` (83, 23.8%) | ❌ Large: `O1 CINEOLE(S)` (83, 22.0%) | 10:15 |
| 8 | Middle (25) | `AAENNNO` | `1M NAN` (13, lv `AENO`) | 🟠 Medium: `4A ANNONA` (18, 6.2%) | 🟠 Medium: `13A EON(I)AN` (12, 5.9%) | 8:50 |
| 9 | Middle (20) | `AAAEENO` | `9A ANA` (16, lv `AEEO`) | 🟡 Small: `4C ANOA` (12, 0.7%) | 🟠 Medium: `4C ANOA` (12, 4.6%) | 7:41 |
| 10 | Middle (14) | `AEEELOU` | `14G OLEA` (23, lv `EEU`) | ❌ Large: `12J (C)OULEE` (18, 14.7%) | 🟡 Small: `12J (C)OULEE` (18, 1.3%) | 6:31 |
| 11 | EarlyPE (6) | `EELRSUY` | `6F YE` (30, lv `ELRSU`) | ✅ Optimal | 🟡 Suboptimal: `15J SURELY` (46, 0.4%) | 5:45 |
| 12 | PEG (1) | `ELLRSTU` | `14B L(I)S` (25, lv `ELRTU`) | ❌ Large: `15J SUTLER` (37, 0.0% (+16)) | ✅ Optimal (`15J SUTLER`, 37) | ⏱️ 2:19 |
| 13 | Endgame (0) | `ELRTTU` | `12D (J)UTT(Y)` (15, lv `ELR`) | ❌ Large: `3C TUTEL(A)R` (18, +28 pts) | 🟡 Suboptimal: `3C TUTEL(A)R` (18, +28 pts) | - |
| 14 | Endgame (0) | `ELR` | `3F RE(A)L` (6) | 🟡 Small: `A8 (HA)LER` (9, +3 pts) | 🟡 Suboptimal: `A8 (HA)LER` (9, +3 pts) | - |

---

## High-Level Summary

Mike Thelen lost a close game 393-401 to Cheryl Kagan despite drawing multiple power tiles and generating several available bingo opportunities. Both engines registered multiple medium and large mistakes, culminating in an estimated ELO of 1287 per Macondo and significant equity losses in the midgame and pre-endgame phases. Costly inaccuracies in tile tracking, rack management, and endgame precision ultimately cost the player the match.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-scoring bingo and setup opportunities over defensive low-scoring dumps, as missed openings like CINEOLES on turn 7 drastically swing win probability.
2. Manage rack balance and consonant clusters carefully in the early and middle game to avoid getting stuck with redundant or blocked vowels.
3. Calculate endgames and pre-endgame transitions meticulously to preserve out-turn values and avoid leaving major points on the board.

## Clock & Time-Trouble Review

The player managed the clock reasonably well through most of the match, dropping into time trouble (under 3:00) by turn 12 with 2:19 remaining. This late time pressure coincided with critical pre-endgame tracking errors.

## Turn-by-Turn Coaching Notes

### Turn 1 (`?ADORWX` — Early, Bag: 81 | Clock: 23:13)

- **Played:** `10H (T)AX` (26, lv `?DORW`) — Macondo: 🟡 Small (0.4%, -1.3 eq) | MAGPIE: 🟡 Small (2.9%, -7.6 eq)
- **Optimal (Macondo):** `I12 OX` (22, lv `?ADRW`)
- **Optimal (MAGPIE):** `I12 AX` (22, lv `?DORW`)
- **Coaching:** Macondo and MAGPIE split on opening placement for ?ADORWX, preferring I12 over 10H (T)AX for minor equity and leave optimization.

<details>
<summary>Boards on Turn 1 — Macondo: <code>I12 OX</code> (22) | MAGPIE: <code>I12 AX</code> (22) | Rack: <code>?ADORWX</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

**Macondo Optimal:** `I12 OX` (22)

![Turn 1 Board (Macondo): I12 OX](./boards/turn-01-I12-OX.svg)

**MAGPIE Optimal:** `I12 AX` (22)

![Turn 1 Board (MAGPIE): I12 AX](./boards/turn-01-I12-AX.svg)

</details>

### Turn 2 (`?DEHORW` — Early, Bag: 73 | Clock: 21:04)

- **Played:** `K2 HEaDWOR(D)` (80) — ✅ Optimal
- **Optimal:** `K2 HEaDWOR(D)` (80)
- **Coaching:** Both engines agree that playing HEaDWOR(D) for 80 points is the absolute optimal use of ?DEHORW.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>K2 HEaDWOR(D)</code> (80) | Rack: <code>?DEHORW</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: K2 HEaDWOR(D)](./boards/turn-02-K2-HEaDWORD.svg)

</details>

### Turn 3 (`GINSSUV` — Early, Bag: 60 | Clock: 16:50)

- **Played:** `8K (R)UNGS` (21, lv `ISV`) — Macondo: ❌ Large (7.7%, -14.8 eq) | MAGPIE: ❌ Large (8.8%)
- **Optimal (Macondo):** `L1 VINS` (31, lv `GSU`)
- **Optimal (MAGPIE):** `4J V(a)U` (10, lv `GINSS`)
- **Coaching:** Both engines flag 8K (R)UNGS as a large mistake, with Macondo preferring L1 VINS and MAGPIE suggesting 4J V(a)U for better leaves and board control.

<details>
<summary>Boards on Turn 3 — Macondo: <code>L1 VINS</code> (31) | MAGPIE: <code>4J V(a)U</code> (10) | Rack: <code>GINSSUV</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

**Macondo Optimal:** `L1 VINS` (31)

![Turn 3 Board (Macondo): L1 VINS](./boards/turn-03-L1-VINS.svg)

**MAGPIE Optimal:** `4J V(a)U` (10)

![Turn 3 Board (MAGPIE): 4J V(a)U](./boards/turn-03-4J-VaU.svg)

</details>

### Turn 4 (`ABIJSTU` — Early, Bag: 53)

- **Played:** `D10 (F)UJI` (28, lv `ABST`) — Macondo: ❌ Large (10.4%, -21.3 eq) | MAGPIE: ❌ Large (7.2%)
- **Optimal:** `2J B(H)AJI` (46, lv `STU`)
- **Coaching:** Both engines agree that D10 (F)UJI is a large error, preferring 2J B(H)AJI for a higher score and superior leave.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>2J B(H)AJI</code> (46) | Rack: <code>ABIJSTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: 2J B(H)AJI](./boards/turn-04-2J-BHAJI.svg)

</details>

### Turn 5 (`ABEOSTU` — Middle, Bag: 47 | Clock: 14:09)

- **Played:** `5F BOUTA(D)ES` (61) — ✅ Optimal
- **Optimal:** `5F BOUTA(D)ES` (61)
- **Coaching:** Both engines validate 5F BOUTA(D)ES as the optimal bingo play.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>5F BOUTA(D)ES</code> (61) | Rack: <code>ABEOSTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: 5F BOUTA(D)ES](./boards/turn-05-5F-BOUTADES.svg)

</details>

### Turn 6 (`CEFLNOO` — Middle, Bag: 40 | Clock: 12:05)

- **Played:** `4J F(a)NO` (23, lv `CELO`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.3%, -0.9 eq)
- **Optimal (Macondo):** `4J F(a)NO` (23, lv `CELO`)
- **Optimal (MAGPIE):** `B6 FO(O)` (21, lv `CELNO`)
- **Coaching:** Macondo rates 4J F(a)NO as optimal, while MAGPIE slightly prefers B6 FO(O) for a marginally different leave structure.

<details>
<summary>Boards on Turn 6 — Macondo: <code>4J F(a)NO</code> (23) | MAGPIE: <code>B6 FO(O)</code> (21) | Rack: <code>CEFLNOO</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

**Macondo Optimal:** `4J F(a)NO` (23)

![Turn 6 Board (Macondo): 4J F(a)NO](./boards/turn-06-4J-FaNO.svg)

**MAGPIE Optimal:** `B6 FO(O)` (21)

![Turn 6 Board (MAGPIE): B6 FO(O)](./boards/turn-06-B6-FOO.svg)

</details>

### Turn 7 (`CEEILNO` — Middle, Bag: 33 | Clock: 10:15)

- **Played:** `2J C(H)IEL` (32, lv `ENO`) — Macondo: ❌ Large (23.8%, -59.8 eq) | MAGPIE: ❌ Large (22.0%, -55.7 eq)
- **Optimal:** `O1 CINEOLE(S)` (83)
- **Coaching:** Both engines penalize 2J C(H)IEL heavily as a large mistake, missing the massive O1 CINEOLE(S) bingo.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>O1 CINEOLE(S)</code> (83) | Rack: <code>CEEILNO</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: O1 CINEOLE(S)](./boards/turn-07-O1-CINEOLES.svg)

</details>

### Turn 8 (`AAENNNO` — Middle, Bag: 25 | Clock: 8:50)

- **Played:** `1M NAN` (13, lv `AENO`) — Macondo: 🟠 Medium (6.2%, -9.5 eq) | MAGPIE: 🟠 Medium (5.9%)
- **Optimal (Macondo):** `4A ANNONA` (18, lv `E`)
- **Optimal (MAGPIE):** `13A EON(I)AN` (12, lv `AN`)
- **Coaching:** Both engines classify 1M NAN as a medium mistake for failing to utilize the AAAENNNO rack more aggressively.

<details>
<summary>Boards on Turn 8 — Macondo: <code>4A ANNONA</code> (18) | MAGPIE: <code>13A EON(I)AN</code> (12) | Rack: <code>AAENNNO</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

**Macondo Optimal:** `4A ANNONA` (18)

![Turn 8 Board (Macondo): 4A ANNONA](./boards/turn-08-4A-ANNONA.svg)

**MAGPIE Optimal:** `13A EON(I)AN` (12)

![Turn 8 Board (MAGPIE): 13A EON(I)AN](./boards/turn-08-13A-EONIAN.svg)

</details>

### Turn 9 (`AAAEENO` — Middle, Bag: 20 | Clock: 7:41)

- **Played:** `9A ANA` (16, lv `AEEO`) — Macondo: 🟡 Small (0.7%, -3.0 eq) | MAGPIE: 🟠 Medium (4.6%)
- **Optimal:** `4C ANOA` (12, lv `AEE`)
- **Coaching:** Both engines evaluate 9A ANA, with Macondo grading it as a small inaccuracy and MAGPIE noting a medium loss compared to 4C ANOA.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>4C ANOA</code> (12) | Rack: <code>AAAEENO</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: 4C ANOA](./boards/turn-09-4C-ANOA.svg)

</details>

### Turn 10 (`AEEELOU` — Middle, Bag: 14 | Clock: 6:31)

- **Played:** `14G OLEA` (23, lv `EEU`) — Macondo: ❌ Large (14.7%, -23.3 eq) | MAGPIE: 🟡 Small (1.3%, -11.7 eq)
- **Optimal:** `12J (C)OULEE` (18, lv `AE`)
- **Coaching:** Both engines agree that 14G OLEA misses the superior 12J (C)OULEE setup, constituting a notable error.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>12J (C)OULEE</code> (18) | Rack: <code>AEEELOU</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: 12J (C)OULEE](./boards/turn-10-12J-COULEE.svg)

</details>

### Turn 11 (`EELRSUY` — EarlyPE, Bag: 6 | Clock: 5:45)

- **Played:** `6F YE` (30, lv `ELRSU`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.4%, +1.8 eq)
- **Optimal (Macondo):** `6F YE` (30, lv `ELRSU`)
- **Optimal (MAGPIE):** `15J SURELY` (46, lv `E`)
- **Coaching:** Macondo rates 6F YE as optimal, whereas MAGPIE views 15J SURELY as slightly superior for score and leave execution.

<details>
<summary>Boards on Turn 11 — Macondo: <code>6F YE</code> (30) | MAGPIE: <code>15J SURELY</code> (46) | Rack: <code>EELRSUY</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `6F YE` (30)

![Turn 11 Board (Macondo): 6F YE](./boards/turn-11-6F-YE.svg)

**MAGPIE Optimal:** `15J SURELY` (46)

![Turn 11 Board (MAGPIE): 15J SURELY](./boards/turn-11-15J-SURELY.svg)

</details>

### Turn 12 (`ELLRSTU` — PEG, Bag: 1 | Clock: ⏱️ 2:19)

- **Played:** `14B L(I)S` (25, lv `ELRTU`) — Macondo: ❌ Large (0.0% (+16), -15.9 eq) | MAGPIE: ✅ Optimal
- **Optimal:** `15J SUTLER` (37, lv `L`)
- **Coaching:** Made under time trouble with 2:19 remaining, 14B L(I)S misses the optimal 15J SUTLER conversion according to both engines.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>15J SUTLER</code> (37) | Rack: <code>ELLRSTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: 15J SUTLER](./boards/turn-12-15J-SUTLER.svg)

</details>

### Turn 13 (`ELRTTU` — Endgame, Bag: 0)

- **Played:** `12D (J)UTT(Y)` (15, lv `ELR`) — Macondo: ❌ Large (+28 pts) | MAGPIE: 🟡 Suboptimal (+28 pts, -28.0 eq)
- **Optimal:** `3C TUTEL(A)R` (18)
- **Coaching:** Both engines note that 12D (J)UTT(Y) leaves significant points on the table compared to 3C TUTEL(A)R in the endgame.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>3C TUTEL(A)R</code> (18) | Rack: <code>ELRTTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: 3C TUTEL(A)R](./boards/turn-13-3C-TUTELAR.svg)

</details>

### Turn 14 (`ELR` — Endgame, Bag: 0)

- **Played:** `3F RE(A)L` (6) — Macondo: 🟡 Small (+3 pts) | MAGPIE: 🟡 Suboptimal (+3 pts, -3.0 eq)
- **Optimal:** `A8 (HA)LER` (9)
- **Coaching:** Both engines confirm that closing out with 3F RE(A)L leaves minor points behind compared to A8 (HA)LER.

<details>
<summary>Board on Turn 14 — Optimal (Macondo & MAGPIE): <code>A8 (HA)LER</code> (9) | Rack: <code>ELR</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

![Turn 14 Board: A8 (HA)LER](./boards/turn-14-A8-HALER.svg)

</details>
