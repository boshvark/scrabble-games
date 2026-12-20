# Scrabble Game Analysis: Robert Fenske vs. Mike Thelen

- **Final Score:** Robert Fenske 349 – Mike Thelen 529
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 9 | 1.0% | 3/0/1 | 1.60 | 2025 | 3 |
| MAGPIE | MikeThelen | 13 | 4 | 1.3% | 7/1/0 | 1.90 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (82) | `AEIPRSU` | `7C SPIRU(L)AE` (63) | ❌ Large: `4C UPRAISE` (78, 7.2%) | 🟠 Medium: `4C UPRAISE` (78, 5.8%) | - |
| 2 | Early (72) | `DJOORTU` | `C3 JUDO(S)` (26, lv `ORT`) | ✅ Optimal (`5K DOJO`, 32) | 🟡 Small: `5D JORU(M)` (28, 1.4%) | 21:47 |
| 3 | Early (65) | `AENORTV` | `L4 OV(E)RNEAT` (74) | ✅ Optimal | 🟡 Small: `L5 R(E)NOVATE` (74, 0.9%) | 20:38 |
| 4 | Early (56) | `AFFMOSY` | `K10 YAFF` (35, lv `MOS`) | ✅ Optimal (`K8 OFFA`, 36) | 🟡 Small: `M10 YAFF` (33, 0.8%) | 19:01 |
| 5 | Middle (49) | `DMOORSS` | `B4 DOM` (32, lv `ORSS`) | ✅ Optimal | ✅ Optimal | - |
| 6 | Middle (41) | `ORSSSTT` | `J9 ORT` (16, lv `SSST`) | 🟡 Small: `10B TROTS` (16, 2.0%) | 🟡 Small: `10A SORTS` (19, 2.4%) | 14:10 |
| 7 | Middle (38) | `CLRSSST` | `N6 CR(A)SS` (15, lv `LST`) | 🟡 Small: `N6 CL(A)STS` (16, 0.6%) | 🟡 Small: `N6 CL(A)STS` (16, 0.7%) | - |
| 8 | Middle (27) | `BELLSTW` | `A12 BETS` (37, lv `LLW`) | 🟡 Small: `12A W(i)LLET` (24, 2.3%) | 🟡 Small: `12A B(i)LLET` (20, 2.8%) | 9:04 |
| 9 | Middle (20) | `ACLLNVW` | `1L WALL` (38, lv `CNV`) | ✅ Optimal | 🟡 Small: `1L CALL` (32, 1.1%) | - |
| 10 | Middle (16) | `ACKNQTV` | `9E Q(A)T` (13, lv `ACKNV`) | ✅ Optimal (`2D NAV`, 20) | 🟡 Suboptimal: `(exch CKNQTV)` (0, 0.5%) | - |
| 11 | EarlyPE (7) | `ACKNPTV` | `1F PAK` (50, lv `CNTV`) | ✅ Optimal | ✅ Optimal | - |
| 12 | EarlyPE (2) | `CENORTV` | `15I CONVERT` (108) | ✅ Optimal | ✅ Optimal | - |
| 13 | Endgame (0) | `DU` | `M13 DU(E)` (8) | ✅ Optimal | ✅ Optimal | - |

---

## High-Level Summary

Mike Thelen lost to Robert Fenske 349-529. The game featured multiple medium and small inaccuracies across 13 turns, resulting in a Macondo mistake index of 1.60 and an estimated Elo of 2025. Costly early errors and suboptimal rack management prevented any effective comeback despite strong late-game conversions.

## Key Mistake Patterns & Top Takeaways

1. Prioritize cleaner opening bingo lines like UPRAISE over overlapping plays such as 7C SPIRU(L)AE when holding balanced, high-equity tiles.
2. Manage awkward consonant and power-tile combinations (such as ACKNQTV) by evaluating exchanges rather than forcing low-scoring dumps like 9E Q(A)T.
3. Maintain tight control over vowel-consonant distribution during the middle game to avoid dead leaves like SSST and awkward terminal dumps.

## Clock & Time-Trouble Review

Clock usage was steady through the early and middle stages, with remaining time dropping from 21:47 down to 9:04 by turn 8. No critical blunders were directly attributed to severe time trouble under three minutes.

## Turn-by-Turn Coaching Notes

### Turn 1 (`AEIPRSU` — Early, Bag: 82)

- **Played:** `7C SPIRU(L)AE` (63) — Macondo: ❌ Large (7.2%, -18.6 eq) | MAGPIE: 🟠 Medium (5.8%, -15.4 eq)
- **Optimal:** `4C UPRAISE` (78)
- **Coaching:** Both engines prefer 4C UPRAISE for 78 points over 7C SPIRU(L)AE, making the played move a large-to-medium error that surrenders significant board equity.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>4C UPRAISE</code> (78) | Rack: <code>AEIPRSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 4C UPRAISE](./boards/turn-01-4C-UPRAISE.svg)

</details>

### Turn 2 (`DJOORTU` — Early, Bag: 72 | Clock: 21:47)

- **Played:** `C3 JUDO(S)` (26, lv `ORT`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.4%, -3.7 eq)
- **Optimal (Macondo):** `5K DOJO` (32, lv `RTU`)
- **Optimal (MAGPIE):** `5D JORU(M)` (28, lv `DOT`)
- **Coaching:** Macondo rates C3 JUDO(S) as optimal, whereas MAGPIE slightly prefers 5D JORU(M) for better leave flexibility.

<details>
<summary>Boards on Turn 2 — Macondo: <code>5K DOJO</code> (32) | MAGPIE: <code>5D JORU(M)</code> (28) | Rack: <code>DJOORTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `5K DOJO` (32)

![Turn 2 Board (Macondo): 5K DOJO](./boards/turn-02-5K-DOJO.svg)

**MAGPIE Optimal:** `5D JORU(M)` (28)

![Turn 2 Board (MAGPIE): 5D JORU(M)](./boards/turn-02-5D-JORUM.svg)

</details>

### Turn 3 (`AENORTV` — Early, Bag: 65 | Clock: 20:38)

- **Played:** `L4 OV(E)RNEAT` (74) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (0.9%, -2.6 eq)
- **Optimal (Macondo):** `L4 OV(E)RNEAT` (74)
- **Optimal (MAGPIE):** `L5 R(E)NOVATE` (74)
- **Coaching:** Macondo views L4 OV(E)RNEAT as optimal, while MAGPIE marginally prefers L5 R(E)NOVATE for a minor equity gain.

<details>
<summary>Boards on Turn 3 — Macondo: <code>L4 OV(E)RNEAT</code> (74) | MAGPIE: <code>L5 R(E)NOVATE</code> (74) | Rack: <code>AENORTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

**Macondo Optimal:** `L4 OV(E)RNEAT` (74)

![Turn 3 Board (Macondo): L4 OV(E)RNEAT](./boards/turn-03-L4-OVERNEAT.svg)

**MAGPIE Optimal:** `L5 R(E)NOVATE` (74)

![Turn 3 Board (MAGPIE): L5 R(E)NOVATE](./boards/turn-03-L5-RENOVATE.svg)

</details>

### Turn 4 (`AFFMOSY` — Early, Bag: 56 | Clock: 19:01)

- **Played:** `K10 YAFF` (35, lv `MOS`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (0.8%, -0.9 eq)
- **Optimal (Macondo):** `K8 OFFA` (36, lv `MSY`)
- **Optimal (MAGPIE):** `M10 YAFF` (33, lv `MOS`)
- **Coaching:** Macondo marks K10 YAFF as optimal, while MAGPIE prefers M10 YAFF for a tiny fractional adjustment.

<details>
<summary>Boards on Turn 4 — Macondo: <code>K8 OFFA</code> (36) | MAGPIE: <code>M10 YAFF</code> (33) | Rack: <code>AFFMOSY</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Macondo Optimal:** `K8 OFFA` (36)

![Turn 4 Board (Macondo): K8 OFFA](./boards/turn-04-K8-OFFA.svg)

**MAGPIE Optimal:** `M10 YAFF` (33)

![Turn 4 Board (MAGPIE): M10 YAFF](./boards/turn-04-M10-YAFF.svg)

</details>

### Turn 5 (`DMOORSS` — Middle, Bag: 49)

- **Played:** `B4 DOM` (32, lv `ORSS`) — ✅ Optimal
- **Optimal:** `B4 DOM` (32, lv `ORSS`)
- **Coaching:** Both engines agree that B4 DOM is the optimal choice, retaining the ORSS leave.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>B4 DOM</code> (32) | Rack: <code>DMOORSS</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: B4 DOM](./boards/turn-05-B4-DOM.svg)

</details>

### Turn 6 (`ORSSSTT` — Middle, Bag: 41 | Clock: 14:10)

- **Played:** `J9 ORT` (16, lv `SSST`) — Macondo: 🟡 Small (2.0%, -10.5 eq) | MAGPIE: 🟡 Small (2.4%)
- **Optimal (Macondo):** `10B TROTS` (16, lv `SS`)
- **Optimal (MAGPIE):** `10A SORTS` (19, lv `ST`)
- **Coaching:** Macondo prefers 10B TROTS and MAGPIE prefers 10A SORTS, both engines penalizing J9 ORT as a small error.

<details>
<summary>Boards on Turn 6 — Macondo: <code>10B TROTS</code> (16) | MAGPIE: <code>10A SORTS</code> (19) | Rack: <code>ORSSSTT</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

**Macondo Optimal:** `10B TROTS` (16)

![Turn 6 Board (Macondo): 10B TROTS](./boards/turn-06-10B-TROTS.svg)

**MAGPIE Optimal:** `10A SORTS` (19)

![Turn 6 Board (MAGPIE): 10A SORTS](./boards/turn-06-10A-SORTS.svg)

</details>

### Turn 7 (`CLRSSST` — Middle, Bag: 38)

- **Played:** `N6 CR(A)SS` (15, lv `LST`) — Macondo: 🟡 Small (0.6%, -4.8 eq) | MAGPIE: 🟡 Small (0.7%)
- **Optimal:** `N6 CL(A)STS` (16, lv `RS`)
- **Coaching:** Both engines agree that N6 CR(A)SS is a small inaccuracy compared to the slight upgrade of N6 CL(A)STS.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>N6 CL(A)STS</code> (16) | Rack: <code>CLRSSST</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: N6 CL(A)STS](./boards/turn-07-N6-CLASTS.svg)

</details>

### Turn 8 (`BELLSTW` — Middle, Bag: 27 | Clock: 9:04)

- **Played:** `A12 BETS` (37, lv `LLW`) — Macondo: 🟡 Small (2.3%, -7.9 eq) | MAGPIE: 🟡 Small (2.8%)
- **Optimal (Macondo):** `12A W(i)LLET` (24, lv `BS`)
- **Optimal (MAGPIE):** `12A B(i)LLET` (20, lv `SW`)
- **Coaching:** Macondo leans toward 12A W(i)LLET and MAGPIE toward 12A B(i)LLET, marking A12 BETS as a small inaccuracy.

<details>
<summary>Boards on Turn 8 — Macondo: <code>12A W(i)LLET</code> (24) | MAGPIE: <code>12A B(i)LLET</code> (20) | Rack: <code>BELLSTW</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

**Macondo Optimal:** `12A W(i)LLET` (24)

![Turn 8 Board (Macondo): 12A W(i)LLET](./boards/turn-08-12A-WiLLET.svg)

**MAGPIE Optimal:** `12A B(i)LLET` (20)

![Turn 8 Board (MAGPIE): 12A B(i)LLET](./boards/turn-08-12A-BiLLET.svg)

</details>

### Turn 9 (`ACLLNVW` — Middle, Bag: 20)

- **Played:** `1L WALL` (38, lv `CNV`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.1%, +7.1 eq)
- **Optimal (Macondo):** `1L WALL` (38, lv `CNV`)
- **Optimal (MAGPIE):** `1L CALL` (32, lv `NVW`)
- **Coaching:** Macondo rates 1L WALL as optimal, whereas MAGPIE prefers 1L CALL for a minor equity adjustment.

<details>
<summary>Boards on Turn 9 — Macondo: <code>1L WALL</code> (38) | MAGPIE: <code>1L CALL</code> (32) | Rack: <code>ACLLNVW</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `1L WALL` (38)

![Turn 9 Board (Macondo): 1L WALL](./boards/turn-09-1L-WALL.svg)

**MAGPIE Optimal:** `1L CALL` (32)

![Turn 9 Board (MAGPIE): 1L CALL](./boards/turn-09-1L-CALL.svg)

</details>

### Turn 10 (`ACKNQTV` — Middle, Bag: 16)

- **Played:** `9E Q(A)T` (13, lv `ACKNV`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.5%)
- **Optimal (Macondo):** `2D NAV` (20, lv `CKQT`)
- **Optimal (MAGPIE):** `(exch CKNQTV)` (0, lv `A`)
- **Coaching:** Macondo considers 9E Q(A)T optimal, while MAGPIE penalizes it as suboptimal and favors an exchange of CKNQTV.

<details>
<summary>Boards on Turn 10 — Macondo: <code>2D NAV</code> (20) | MAGPIE: <code>(exch CKNQTV)</code> (0) | Rack: <code>ACKNQTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `2D NAV` (20)

![Turn 10 Board (Macondo): 2D NAV](./boards/turn-10-2D-NAV.svg)

**MAGPIE Optimal:** `(exch CKNQTV)` (0)

![Turn 10 Board (MAGPIE): (exch CKNQTV)](./boards/turn-10-exch-CKNQTV.svg)

</details>

### Turn 11 (`ACKNPTV` — EarlyPE, Bag: 7)

- **Played:** `1F PAK` (50, lv `CNTV`) — ✅ Optimal
- **Optimal:** `1F PAK` (50, lv `CNTV`)
- **Coaching:** Both engines agree that 1F PAK is the optimal play for 50 points.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>1F PAK</code> (50) | Rack: <code>ACKNPTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: 1F PAK](./boards/turn-11-1F-PAK.svg)

</details>

### Turn 12 (`CENORTV` — EarlyPE, Bag: 2)

- **Played:** `15I CONVERT` (108) — ✅ Optimal
- **Optimal:** `15I CONVERT` (108)
- **Coaching:** Both engines agree that 15I CONVERT is the optimal bingo for 108 points.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>15I CONVERT</code> (108) | Rack: <code>CENORTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: 15I CONVERT](./boards/turn-12-15I-CONVERT.svg)

</details>

### Turn 13 (`DU` — Endgame, Bag: 0)

- **Played:** `M13 DU(E)` (8) — ✅ Optimal
- **Optimal:** `M13 DU(E)` (8)
- **Coaching:** Both engines agree that M13 DU(E) is the optimal and forced endgame out play.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>M13 DU(E)</code> (8) | Rack: <code>DU</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: M13 DU(E)](./boards/turn-13-M13-DUE.svg)

</details>
