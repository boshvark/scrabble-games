# Scrabble Game Analysis: Mike Baker vs. Mike Thelen

- **Final Score:** Mike Baker 291 – Mike Thelen 495
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 12 | 5 | 2.8% | 4/1/2 | 3.30 | 1750 | 3 |
| MAGPIE | MikeThelen | 12 | 3 | 3.7% | 5/1/2 | 3.50 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (80) | `?CDEEFM` | `I8 FEM` (17, lv `?CDE`) | ✅ Optimal (`5G F(R)EMD`, 22) | 🟡 Small: `5G F(R)EMD` (22, 0.9%) | 23:37 |
| 2 | Early (74) | `?CDEGOS` | `11D SOCaGED` (79) | ❌ Large: `11E CODGErS` (99, 10.0%) | ❌ Large: `11E CODGErS` (99, 21.1%) | 21:47 |
| 3 | Early (64) | `AAGRSTY` | `10I (M)AG` (13, lv `ARSTY`) | ❌ Large: `13B SAGY` (41, 8.8%) | ❌ Large: `13B SAGY` (41, 10.4%) | - |
| 4 | Early (58) | `AEORSTY` | `13B TYRO` (41, lv `AES`) | 🟡 Small: `13B OATY` (38, 3.0%) | 🟡 Small: `13B OATY` (38, 2.6%) | 16:58 |
| 5 | Early (50) | `AELORSU` | `H11 (G)ULAR` (21, lv `EOS`) | 🟠 Medium: `6J (J)OUAL` (14, 5.2%) | 🟠 Medium: `6J (J)OUAL` (14, 4.2%) | 14:23 |
| 6 | Middle (42) | `BDEEIOS` | `15H (R)EBODIES` (89) | ✅ Optimal | ✅ Optimal | 13:57 |
| 7 | Middle (31) | `EKORUWW` | `14N WO` (22, lv `EKRUW`) | ✅ Optimal (`L4 WOW`, 35) | 🟡 Small: `L4 WOW` (35, 0.7%) | - |
| 8 | Middle (25) | `?EKORUW` | `C3 WRE(C)K` (38, lv `?OU`) | 🟡 Small: `1L WOKE` (57, 1.5%) | 🟡 Small: `1L WOKE` (57, 2.4%) | 10:10 |
| 9 | Middle (17) | `?FOOPUU` | `1M OOF` (23, lv `?PUU`) | 🟡 Small: `(exch FOOUU)` (0, 0.3%) | 🟡 Suboptimal: `(exch FOOPUU)` (0, 0.1%) | 9:10 |
| 10 | Middle (11) | `?AAIPUU` | `M5 PIU` (13, lv `?AAU`) | 🟡 Small: `(exch AAIUU)` (0, 2.3%) | 🟡 Small: `(exch AAIUU)` (0, 2.4%) | - |
| 11 | EarlyPE (5) | `?AAHNTU` | `4F HA(B)U` (19, lv `?ANT`) | ✅ Optimal | ✅ Optimal (`B1 UTA`, 11) | 5:15 |
| 12 | Endgame (0) | `?AENSTZ` | `A1 ZANiEST` (106) | ✅ Optimal | ✅ Optimal | - |

---

## High-Level Summary

Mike Thelen secured a decisive 495 to 291 victory over Mike Baker despite encountering several costly strategic inaccuracies. Both engines evaluated Mike Thelen's play with a mistake index hovering around 3.3 to 3.5, driven by notable mid-game valuation errors and an unchallenged phony. While the final endgame bingo salvaged the scoreline, earlier rack management and defensive oversights kept the game closer than necessary.

## Key Mistake Patterns & Top Takeaways

1. Prioritize flexible leave composition and board shape over immediate rack dumping; missing optimal placements like 11E CODGErS cost heavy equity.
2. Monitor tile validity rigorously during tournament play, as leaving an unchallenged phony like 11D SOCaGED* on the board nullifies its scoring entirely under engine review.
3. Manage awkward multi-vowel or high-duplicate racks such as ?FOOPUU with timely exchanges rather than low-scoring dumps to preserve endgame win probability.

## Clock & Time-Trouble Review

Clock times show steady consumption throughout the middle game with no instances dropping below the three-minute mark into critical time trouble. Pacing remained consistent, meaning inaccuracies stemmed from evaluation complexity rather than clock pressure.

## Turn-by-Turn Coaching Notes

### Turn 1 (`?CDEEFM` — Early, Bag: 80 | Clock: 23:37)

- **Played:** `I8 FEM` (17, lv `?CDE`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (0.9%, -1.9 eq)
- **Optimal:** `5G F(R)EMD` (22, lv `?CE`)
- **Coaching:** Both engines agree that playing I8 FEM was a fine opening deployment, though 5G F(R)EMD offered slightly better balance on the leave.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>5G F(R)EMD</code> (22) | Rack: <code>?CDEEFM</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 5G F(R)EMD](./boards/turn-01-5G-FREMD.svg)

</details>

### Turn 2 (`?CDEGOS` — Early, Bag: 74 | Clock: 21:47)

- **Played:** `11D SOCaGED` (79) — Macondo: ❌ Large (10.0%, -21.4 eq) | MAGPIE: ❌ Large (21.1%)
- **Optimal:** `11E CODGErS` (99)
- **Coaching:** 11D SOCaGED was played as an unchallenged phony, scoring 0 points in MAGPIE while Macondo evaluated it at face value; the optimal line was 11E CODGErS for maximum scoring.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>11E CODGErS</code> (99) | Rack: <code>?CDEGOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: 11E CODGErS](./boards/turn-02-11E-CODGErS.svg)

</details>

### Turn 3 (`AAGRSTY` — Early, Bag: 64)

- **Played:** `10I (M)AG` (13, lv `ARSTY`) — Macondo: ❌ Large (8.8%, -18.3 eq) | MAGPIE: ❌ Large (10.4%)
- **Optimal:** `13B SAGY` (41, lv `ART`)
- **Coaching:** Both engines flag 10I (M)AG as a large error, missing the superior 13B SAGY which maintained a much stronger leave.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>13B SAGY</code> (41) | Rack: <code>AAGRSTY</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: 13B SAGY](./boards/turn-03-13B-SAGY.svg)

</details>

### Turn 4 (`AEORSTY` — Early, Bag: 58 | Clock: 16:58)

- **Played:** `13B TYRO` (41, lv `AES`) — Macondo: 🟡 Small (3.0%, -5.9 eq) | MAGPIE: 🟡 Small (2.6%, -5.6 eq)
- **Optimal:** `13B OATY` (38, lv `ERS`)
- **Coaching:** Playing 13B TYRO correctly utilized available board geometry, closely aligning with the engine preference for 13B OATY.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>13B OATY</code> (38) | Rack: <code>AEORSTY</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: 13B OATY](./boards/turn-04-13B-OATY.svg)

</details>

### Turn 5 (`AELORSU` — Early, Bag: 50 | Clock: 14:23)

- **Played:** `H11 (G)ULAR` (21, lv `EOS`) — Macondo: 🟠 Medium (5.2%, -9.5 eq) | MAGPIE: 🟠 Medium (4.2%, -7.4 eq)
- **Optimal:** `6J (J)OUAL` (14, lv `ERS`)
- **Coaching:** H11 (G)ULAR was marked as a medium error by both engines for suboptimal leave retention compared to 6J (J)OUAL.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>6J (J)OUAL</code> (14) | Rack: <code>AELORSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: 6J (J)OUAL](./boards/turn-05-6J-JOUAL.svg)

</details>

### Turn 6 (`BDEEIOS` — Middle, Bag: 42 | Clock: 13:57)

- **Played:** `15H (R)EBODIES` (89) — ✅ Optimal
- **Optimal:** `15H (R)EBODIES` (89)
- **Coaching:** 15H (R)EBODIES was recognized unanimously as the optimal bingo execution, clearing the rack cleanly.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>15H (R)EBODIES</code> (89) | Rack: <code>BDEEIOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: 15H (R)EBODIES](./boards/turn-06-15H-REBODIES.svg)

</details>

### Turn 7 (`EKORUWW` — Middle, Bag: 31)

- **Played:** `14N WO` (22, lv `EKRUW`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (0.7%, -8.1 eq)
- **Optimal:** `L4 WOW` (35, lv `EKRU`)
- **Coaching:** 14N WO played safely, though Macondo and MAGPIE both favored L4 WOW for greater scoring efficiency.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>L4 WOW</code> (35) | Rack: <code>EKORUWW</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: L4 WOW](./boards/turn-07-L4-WOW.svg)

</details>

### Turn 8 (`?EKORUW` — Middle, Bag: 25 | Clock: 10:10)

- **Played:** `C3 WRE(C)K` (38, lv `?OU`) — Macondo: 🟡 Small (1.5%, -27.9 eq) | MAGPIE: 🟡 Small (2.4%)
- **Optimal:** `1L WOKE` (57, lv `?RU`)
- **Coaching:** C3 WRE(C)K effectively utilized the blank, though 1L WOKE was preferred by engines for better board control and scoring.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>1L WOKE</code> (57) | Rack: <code>?EKORUW</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: 1L WOKE](./boards/turn-08-1L-WOKE.svg)

</details>

### Turn 9 (`?FOOPUU` — Middle, Bag: 17 | Clock: 9:10)

- **Played:** `1M OOF` (23, lv `?PUU`) — Macondo: 🟡 Small (0.3%, -0.6 eq) | MAGPIE: 🟡 Suboptimal (0.1%, -8.4 eq)
- **Optimal (Macondo):** `(exch FOOUU)` (0, lv `?P`)
- **Optimal (MAGPIE):** `(exch FOOPUU)` (0, lv `?`)
- **Coaching:** Macondo and MAGPIE diverge here, with Macondo preferring a minor adjustment over 1M OOF while MAGPIE penalizes the play more heavily in favor of an exchange.

<details>
<summary>Boards on Turn 9 — Macondo: <code>(exch FOOUU)</code> (0) | MAGPIE: <code>(exch FOOPUU)</code> (0) | Rack: <code>?FOOPUU</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `(exch FOOUU)` (0)

![Turn 9 Board (Macondo): (exch FOOUU)](./boards/turn-09-exch-FOOUU.svg)

**MAGPIE Optimal:** `(exch FOOPUU)` (0)

![Turn 9 Board (MAGPIE): (exch FOOPUU)](./boards/turn-09-exch-FOOPUU.svg)

</details>

### Turn 10 (`?AAIPUU` — Middle, Bag: 11)

- **Played:** `M5 PIU` (13, lv `?AAU`) — Macondo: 🟡 Small (2.3%, -16.8 eq) | MAGPIE: 🟡 Small (2.4%)
- **Optimal:** `(exch AAIUU)` (0, lv `?P`)
- **Coaching:** M5 PIU was played into a tight board state, but both engines preferred an exchange of the stagnant vowel cluster to improve equity.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>(exch AAIUU)</code> (0) | Rack: <code>?AAIPUU</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: (exch AAIUU)](./boards/turn-10-exch-AAIUU.svg)

</details>

### Turn 11 (`?AAHNTU` — EarlyPE, Bag: 5 | Clock: 5:15)

- **Played:** `4F HA(B)U` (19, lv `?ANT`) — ✅ Optimal
- **Optimal (Macondo):** `4F HA(B)U` (19, lv `?ANT`)
- **Optimal (MAGPIE):** `B1 UTA` (11, lv `?AHN`)
- **Coaching:** 4F HA(B)U was considered optimal by Macondo, while MAGPIE favored B1 UTA; both options navigated the pre-endgame phase safely.

<details>
<summary>Boards on Turn 11 — Macondo: <code>4F HA(B)U</code> (19) | MAGPIE: <code>B1 UTA</code> (11) | Rack: <code>?AAHNTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `4F HA(B)U` (19)

![Turn 11 Board (Macondo): 4F HA(B)U](./boards/turn-11-4F-HABU.svg)

**MAGPIE Optimal:** `B1 UTA` (11)

![Turn 11 Board (MAGPIE): B1 UTA](./boards/turn-11-B1-UTA.svg)

</details>

### Turn 12 (`?AENSTZ` — Endgame, Bag: 0)

- **Played:** `A1 ZANiEST` (106) — ✅ Optimal
- **Optimal:** `A1 ZANiEST` (106)
- **Coaching:** A1 ZANiEST was unanimously validated as the optimal endgame bingo, sealing the win with maximum value.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>A1 ZANiEST</code> (106) | Rack: <code>?AENSTZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: A1 ZANiEST](./boards/turn-12-A1-ZANiEST.svg)

</details>
