# Scrabble Game Analysis: Mike Thelen vs. Laurie Cohen

- **Final Score:** Mike Thelen 475 – Laurie Cohen 463
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 11 | 4 | 4.4% | 3/2/2 | 3.60 | 1720 | 2 |
| MAGPIE | MikeThelen | 11 | 3 | 8.7% | 2/1/5 | 5.90 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `ADEFILS` | `8D FIELD` (26, lv `AS`) | 🟡 Small: `8H IF` (10, 2.1%) | 🟡 Small: `(exch F)` (0, 2.4%) | 23:29 |
| 2 | Early (78) | `ABEHIRS` | `11E BEARISH` (104) | ✅ Optimal | ❌ Large: `C6 BEARISH` (74, 9.5%) | - |
| 3 | Early (68) | `HINOOVV` | `H5 VOI(D)` (8, lv `HNOV`) | 🟠 Medium: `H11 (R)HINO` (36, 4.9%) | 🟠 Medium: `H11 (R)HINO` (36, 4.4%) | 20:15 |
| 4 | Early (58) | `DEHNOUV` | `H11 (R)OVEN` (27, lv `DHU`) | 🟡 Small: `C9 HUN(D)O` (26, 2.0%) | 🟡 Small: `C10 VO(D)UN` (18, 2.5%) | 17:48 |
| 5 | Middle (47) | `AAHOQUU` | `10I QUA` (34, lv `AHOU`) | ❌ Large: `2F QUAHAU(G)` (42, 9.5%) | ❌ Large: `2F QUAHAU(G)` (42, 7.9%) | 14:02 |
| 6 | Middle (42) | `AHIINOU` | `C9 HOU(D)IN` (28, lv `AI`) | ✅ Optimal | ❌ Large: `C10 AU(D)IO` (12, 24.7%) | 11:11 |
| 7 | Middle (30) | `ABIPSTT` | `B4 BAPTIST` (78) | ✅ Optimal | ✅ Optimal | 9:59 |
| 8 | Middle (20) | `ACEGUXY` | `A7 AX` (56, lv `CEGUY`) | 🟠 Medium: `A7 EX` (56, 5.7%) | ❌ Large: `A7 EX` (56, 13.2%) | 9:06 |
| 9 | Middle (11) | `ACEEGUY` | `A1 YUGA` (32, lv `CEE`) | 🟡 Small: `A1 YUCA` (35, 1.7%) | ✅ Optimal | 6:34 |
| 10 | EarlyPE (5) | `CDEEJKP` | `2L (G)ECK` (22, lv `DEJP`) | ❌ Large: `3C PECK` (30, 22.4%) | ❌ Large: `3C PECK` (30, 31.2%) | 4:12 |
| 11 | PEG (1) | `DEEJPUZ` | `12L J(E)EZ` (60, lv `DEPU`) | ✅ Optimal | ✅ Optimal | 3:01 |

---

## High-Level Summary

Mike Thelen defeated Laurie Cohen 475-463 in a closely contested match. Both engines flagged multiple costly inaccuracies, with Macondo recording a 3.60 mistake index and MAGPIE registering a 5.90 mistake index across 11 turns. Key errors included sub-optimal power tile management, unpunished phony usages, and imprecise pre-endgame setups.

## Key Mistake Patterns & Top Takeaways

1. Manage power tiles and duplicate vowels tightly in the middle game; dumping high-value letters like Q or X for low scores or leaving heavy duplicate vowels severely damages equity.
2. Pay close attention to board geometry and opening access lanes instead of burying difficult tiles like V into cramped defensive spots without scoring compensation.
3. Maintain precise tile tracking and rack composition in the pre-endgame to avoid dumping high-value scoring consonants on low-yielding placements.

## Clock & Time-Trouble Review

Time management remained stable throughout the match, with clock remaining comfortably above the 3-minute time-trouble threshold on all recorded turns, concluding at 3:01 on turn 11. Consequently, no mistakes can be attributed to time pressure.

## Turn-by-Turn Coaching Notes

### Turn 1 (`ADEFILS` — Early, Bag: 86 | Clock: 23:29)

- **Played:** `8D FIELD` (26, lv `AS`) — Macondo: 🟡 Small (2.1%, -4.9 eq) | MAGPIE: 🟡 Small (2.4%, -4.1 eq)
- **Optimal (Macondo):** `8H IF` (10, lv `ADELS`)
- **Optimal (MAGPIE):** `(exch F)` (0, lv `ADEILS`)
- **Coaching:** Macondo prefers 8H IF leaving ADELS, while MAGPIE suggests exchanging F, but playing 8D FIELD is a small inaccuracy that retains a clean AS leave.

<details>
<summary>Boards on Turn 1 — Macondo: <code>8H IF</code> (10) | MAGPIE: <code>(exch F)</code> (0) | Rack: <code>ADEFILS</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

**Macondo Optimal:** `8H IF` (10)

![Turn 1 Board (Macondo): 8H IF](./boards/turn-01-8H-IF.svg)

**MAGPIE Optimal:** `(exch F)` (0)

![Turn 1 Board (MAGPIE): (exch F)](./boards/turn-01-exch-F.svg)

</details>

### Turn 2 (`ABEHIRS` — Early, Bag: 78)

- **Played:** `11E BEARISH` (104) — Macondo: ✅ Optimal | MAGPIE: ❌ Large (9.5%)
- **Optimal (Macondo):** `11E BEARISH` (104)
- **Optimal (MAGPIE):** `C6 BEARISH` (74)
- **Coaching:** Macondo rates 11E BEARISH as optimal at face value, whereas MAGPIE flags it with an asterisk as an unchallenged phony worth 0, causing a large valuation divergence.

<details>
<summary>Boards on Turn 2 — Macondo: <code>11E BEARISH</code> (104) | MAGPIE: <code>C6 BEARISH</code> (74) | Rack: <code>ABEHIRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `11E BEARISH` (104)

![Turn 2 Board (Macondo): 11E BEARISH](./boards/turn-02-11E-BEARISH.svg)

**MAGPIE Optimal:** `C6 BEARISH` (74)

![Turn 2 Board (MAGPIE): C6 BEARISH](./boards/turn-02-C6-BEARISH.svg)

</details>

### Turn 3 (`HINOOVV` — Early, Bag: 68 | Clock: 20:15)

- **Played:** `H5 VOI(D)` (8, lv `HNOV`) — Macondo: 🟠 Medium (4.9%, -19.2 eq) | MAGPIE: 🟠 Medium (4.4%)
- **Optimal:** `H11 (R)HINO` (36, lv `OVV`)
- **Coaching:** Both engines agree that playing H5 VOI(D) for 8 points is a medium mistake, missing the superior H11 (R)HINO which develops the board more effectively.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>H11 (R)HINO</code> (36) | Rack: <code>HINOOVV</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: H11 (R)HINO](./boards/turn-03-H11-RHINO.svg)

</details>

### Turn 4 (`DEHNOUV` — Early, Bag: 58 | Clock: 17:48)

- **Played:** `H11 (R)OVEN` (27, lv `DHU`) — Macondo: 🟡 Small (2.0%, -4.5 eq) | MAGPIE: 🟡 Small (2.5%)
- **Optimal (Macondo):** `C9 HUN(D)O` (26, lv `DEV`)
- **Optimal (MAGPIE):** `C10 VO(D)UN` (18, lv `DEH`)
- **Coaching:** Playing H11 (R)OVEN is a small inaccuracy according to both engines, though they disagree slightly on whether C9 HUN(D)O or C10 VO(D)UN is the exact optimal alternative.

<details>
<summary>Boards on Turn 4 — Macondo: <code>C9 HUN(D)O</code> (26) | MAGPIE: <code>C10 VO(D)UN</code> (18) | Rack: <code>DEHNOUV</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Macondo Optimal:** `C9 HUN(D)O` (26)

![Turn 4 Board (Macondo): C9 HUN(D)O](./boards/turn-04-C9-HUNDO.svg)

**MAGPIE Optimal:** `C10 VO(D)UN` (18)

![Turn 4 Board (MAGPIE): C10 VO(D)UN](./boards/turn-04-C10-VODUN.svg)

</details>

### Turn 5 (`AAHOQUU` — Middle, Bag: 47 | Clock: 14:02)

- **Played:** `10I QUA` (34, lv `AHOU`) — Macondo: ❌ Large (9.5%, -17.7 eq) | MAGPIE: ❌ Large (7.9%, -14.0 eq)
- **Optimal:** `2F QUAHAU(G)` (42, lv `O`)
- **Coaching:** Both engines agree that 10I QUA is a large mistake, missing the much stronger 2F QUAHAU(G) which capitalizes on the Q power tile.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>2F QUAHAU(G)</code> (42) | Rack: <code>AAHOQUU</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: 2F QUAHAU(G)](./boards/turn-05-2F-QUAHAUG.svg)

</details>

### Turn 6 (`AHIINOU` — Middle, Bag: 42 | Clock: 11:11)

- **Played:** `C9 HOU(D)IN` (28, lv `AI`) — Macondo: ✅ Optimal | MAGPIE: ❌ Large (24.7%)
- **Optimal (Macondo):** `C9 HOU(D)IN` (28, lv `AI`)
- **Optimal (MAGPIE):** `C10 AU(D)IO` (12, lv `HIN`)
- **Coaching:** Macondo scores C9 HOU(D)IN as optimal, whereas MAGPIE treats it as an unchallenged phony with a zero score, penalizing the move heavily.

<details>
<summary>Boards on Turn 6 — Macondo: <code>C9 HOU(D)IN</code> (28) | MAGPIE: <code>C10 AU(D)IO</code> (12) | Rack: <code>AHIINOU</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

**Macondo Optimal:** `C9 HOU(D)IN` (28)

![Turn 6 Board (Macondo): C9 HOU(D)IN](./boards/turn-06-C9-HOUDIN.svg)

**MAGPIE Optimal:** `C10 AU(D)IO` (12)

![Turn 6 Board (MAGPIE): C10 AU(D)IO](./boards/turn-06-C10-AUDIO.svg)

</details>

### Turn 7 (`ABIPSTT` — Middle, Bag: 30 | Clock: 9:59)

- **Played:** `B4 BAPTIST` (78) — ✅ Optimal
- **Optimal:** `B4 BAPTIST` (78)
- **Coaching:** Both engines agree that playing B4 BAPTIST is optimal, securing a high-scoring bingo that empties the rack cleanly.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>B4 BAPTIST</code> (78) | Rack: <code>ABIPSTT</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: B4 BAPTIST](./boards/turn-07-B4-BAPTIST.svg)

</details>

### Turn 8 (`ACEGUXY` — Middle, Bag: 20 | Clock: 9:06)

- **Played:** `A7 AX` (56, lv `CEGUY`) — Macondo: 🟠 Medium (5.7%, -7.1 eq) | MAGPIE: ❌ Large (13.2%)
- **Optimal:** `A7 EX` (56, lv `ACGUY`)
- **Coaching:** Both engines agree that playing A7 AX is a medium-to-large mistake, noting that A7 EX yields better tile distribution from the remaining letters.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>A7 EX</code> (56) | Rack: <code>ACEGUXY</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: A7 EX](./boards/turn-08-A7-EX.svg)

</details>

### Turn 9 (`ACEEGUY` — Middle, Bag: 11 | Clock: 6:34)

- **Played:** `A1 YUGA` (32, lv `CEE`) — Macondo: 🟡 Small (1.7%, +0.6 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `A1 YUCA` (35, lv `EEG`)
- **Optimal (MAGPIE):** `A1 YUGA` (32, lv `CEE`)
- **Coaching:** Macondo prefers A1 YUCA for slightly better equity, while MAGPIE rates the played A1 YUGA as optimal, making this a minor valuation difference.

<details>
<summary>Boards on Turn 9 — Macondo: <code>A1 YUCA</code> (35) | MAGPIE: <code>A1 YUGA</code> (32) | Rack: <code>ACEEGUY</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `A1 YUCA` (35)

![Turn 9 Board (Macondo): A1 YUCA](./boards/turn-09-A1-YUCA.svg)

**MAGPIE Optimal:** `A1 YUGA` (32)

![Turn 9 Board (MAGPIE): A1 YUGA](./boards/turn-09-A1-YUGA.svg)

</details>

### Turn 10 (`CDEEJKP` — EarlyPE, Bag: 5 | Clock: 4:12)

- **Played:** `2L (G)ECK` (22, lv `DEJP`) — Macondo: ❌ Large (22.4%, -23.2 eq) | MAGPIE: ❌ Large (31.2%)
- **Optimal:** `3C PECK` (30, lv `DEJ`)
- **Coaching:** Both engines agree that 2L (G)ECK is a large mistake, missing the more productive 3C PECK which retains a superior leave.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>3C PECK</code> (30) | Rack: <code>CDEEJKP</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: 3C PECK](./boards/turn-10-3C-PECK.svg)

</details>

### Turn 11 (`DEEJPUZ` — PEG, Bag: 1 | Clock: 3:01)

- **Played:** `12L J(E)EZ` (60, lv `DEPU`) — ✅ Optimal
- **Optimal:** `12L J(E)EZ` (60, lv `DEPU`)
- **Coaching:** Both engines agree that 12L J(E)EZ is optimal, cleanly using the high-value Z tile into the pre-endgame phase.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>12L J(E)EZ</code> (60) | Rack: <code>DEEJPUZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: 12L J(E)EZ](./boards/turn-11-12L-JEEZ.svg)

</details>
