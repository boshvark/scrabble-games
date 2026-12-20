# Scrabble Game Analysis: Pamina Deutsch vs. Mike Thelen

- **Final Score:** Pamina Deutsch 316 – Mike Thelen 440
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 12 | 5 | 1.9% | 3/3/1 | 3.10 | 1775 | 4 |
| MAGPIE | MikeThelen | 12 | 3 | 1.8% | 6/2/0 | 2.20 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (81) | `AABEIOR` | `7B AEROBIA` (63) | 🟡 Small: `9B AEROBIA` (63, 0.4%) | 🟡 Small: `9B AEROBIA` (63, 0.9%) | 23:52 |
| 2 | Early (69) | `AEILOOS` | `L4 LOOI(E)` (10, lv `AES`) | ✅ Optimal | 🟡 Small: `M3 LOOIES` (21, 1.2%) | 21:53 |
| 3 | Early (62) | `AAEEOOS` | `J7 O(D)EA` (7, lv `AEOS`) | 🟡 Small: `(exch AEOO)` (0, 0.3%) | 🟡 Small: `(exch AAEO)` (0, 1.4%) | 21:06 |
| 4 | Early (56) | `ACEHORS` | `5D CHOREAS` (80) | 🟠 Medium: `A8 (T)HORACES` (92, 5.5%) | 🟠 Medium: `N1 CHOREAS` (88, 4.8%) | 20:28 |
| 5 | Middle (49) | `ACIRRUY` | `J2 CUR(S)` (12, lv `AIRY`) | ❌ Large: `H1 CURI(E)` (24, 7.3%) | 🟠 Medium: `H1 CURI(E)` (24, 6.3%) | 14:13 |
| 6 | Middle (39) | `AGILRUY` | `2L YAG` (20, lv `ILRU`) | 🟠 Medium: `H1 GUIL(E)` (21, 4.1%) | 🟡 Small: `M10 UGLY` (18, 3.0%) | 11:26 |
| 7 | Middle (33) | `GILRRUU` | `K10 GURU` (13, lv `ILR`) | 🟡 Small: `H1 GUIL(E)` (21, 1.4%) | 🟡 Small: `H1 GUIL(E)` (21, 2.7%) | 11:04 |
| 8 | Middle (29) | `EFILORV` | `12D FRIVOLE(R)` (80) | ✅ Optimal | ✅ Optimal | 10:50 |
| 9 | Middle (18) | `EGMNNRT` | `H1 TENG(E)` (24, lv `MNR`) | ✅ Optimal | 🟡 Small: `H1 MERG(E)` (30, 1.0%) | - |
| 10 | Middle (8) | `AEIMNNR` | `A8 (T)RAINMEN` (83) | ✅ Optimal | ✅ Optimal | - |
| 11 | Endgame (0) | `DHOQSTZ` | `10A (A)ZOTH` (37, lv `DQS`) | 🟠 Medium: `10A (A)ZO` (32, +15 pts) | 🟡 Suboptimal: `10A (A)ZO` (32, +13 pts) | 3:38 |
| 12 | Endgame (0) | `DQS` | `F1 Q(i)S` (11, lv `D`) | ✅ Optimal | ✅ Optimal | 3:25 |

---

## High-Level Summary

Mike Thelen lost this game 440 to 316 against Pamina Deutsch despite finding 3-5 optimal plays across 12 turns. Engine evaluations highlight multiple medium and large inaccuracies, yielding an estimated player ELO of 1775 according to Macondo. Suboptimal rack management and end-game tile retention mistakes heavily impacted overall win probability.

## Key Mistake Patterns & Top Takeaways

1. Avoid dumping heavy or unbalanced letters for low scores when better developmental or exchange options exist.
2. Prioritize cleaner endgame tile dumps to avoid leaving dead power tiles unplayed on the board.
3. Maintain steady clock awareness during mid-to-late phases to prevent compounding structural errors under time pressure.

## Clock & Time-Trouble Review

The player maintained adequate time through most of the early and middle phases, dropping below four minutes only in the endgame around turns 11 and 12 with 3:38 and 3:25 remaining. Time trouble did not directly trigger any major engine-flagged blunders here, as the endgame sequence was dictated by tile scarcity.

## Turn-by-Turn Coaching Notes

### Turn 1 (`AABEIOR` — Early, Bag: 81 | Clock: 23:52)

- **Played:** `7B AEROBIA` (63) — Macondo: 🟡 Small (0.4%, -0.9 eq) | MAGPIE: 🟡 Small (0.9%, -2.3 eq)
- **Optimal:** `9B AEROBIA` (63)
- **Coaching:** Both engines agree that 7B AEROBIA is a strong opening play with identical scoring, differing only slightly on equity preferences for 9B AEROBIA.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>9B AEROBIA</code> (63) | Rack: <code>AABEIOR</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 9B AEROBIA](./boards/turn-01-9B-AEROBIA.svg)

</details>

### Turn 2 (`AEILOOS` — Early, Bag: 69 | Clock: 21:53)

- **Played:** `L4 LOOI(E)` (10, lv `AES`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.2%, -3.8 eq)
- **Optimal (Macondo):** `L4 LOOI(E)` (10, lv `AES`)
- **Optimal (MAGPIE):** `M3 LOOIES` (21, lv `A`)
- **Coaching:** Macondo rates L4 LOOI(E) as optimal, whereas MAGPIE prefers M3 LOOIES for higher scoring while leaving just an A.

<details>
<summary>Boards on Turn 2 — Macondo: <code>L4 LOOI(E)</code> (10) | MAGPIE: <code>M3 LOOIES</code> (21) | Rack: <code>AEILOOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `L4 LOOI(E)` (10)

![Turn 2 Board (Macondo): L4 LOOI(E)](./boards/turn-02-L4-LOOIE.svg)

**MAGPIE Optimal:** `M3 LOOIES` (21)

![Turn 2 Board (MAGPIE): M3 LOOIES](./boards/turn-02-M3-LOOIES.svg)

</details>

### Turn 3 (`AAEEOOS` — Early, Bag: 62 | Clock: 21:06)

- **Played:** `J7 O(D)EA` (7, lv `AEOS`) — Macondo: 🟡 Small (0.3%, -0.0 eq) | MAGPIE: 🟡 Small (1.4%, -0.8 eq)
- **Optimal (Macondo):** `(exch AEOO)` (0, lv `AES`)
- **Optimal (MAGPIE):** `(exch AAEO)` (0, lv `EOS`)
- **Coaching:** Both engines evaluate J7 O(D)EA as a small inaccuracy, with Macondo preferring an exchange of AEOO and MAGPIE favoring AAEO.

<details>
<summary>Boards on Turn 3 — Macondo: <code>(exch AEOO)</code> (0) | MAGPIE: <code>(exch AAEO)</code> (0) | Rack: <code>AAEEOOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

**Macondo Optimal:** `(exch AEOO)` (0)

![Turn 3 Board (Macondo): (exch AEOO)](./boards/turn-03-exch-AEOO.svg)

**MAGPIE Optimal:** `(exch AAEO)` (0)

![Turn 3 Board (MAGPIE): (exch AAEO)](./boards/turn-03-exch-AAEO.svg)

</details>

### Turn 4 (`ACEHORS` — Early, Bag: 56 | Clock: 20:28)

- **Played:** `5D CHOREAS` (80) — Macondo: 🟠 Medium (5.5%, -12.3 eq) | MAGPIE: 🟠 Medium (4.8%, -11.4 eq)
- **Optimal (Macondo):** `A8 (T)HORACES` (92)
- **Optimal (MAGPIE):** `N1 CHOREAS` (88)
- **Coaching:** Playing 5D CHOREAS scores well but both engines flag it as a medium mistake compared to higher-equity bingo placements like A8 (T)HORACES or N1 CHOREAS.

<details>
<summary>Boards on Turn 4 — Macondo: <code>A8 (T)HORACES</code> (92) | MAGPIE: <code>N1 CHOREAS</code> (88) | Rack: <code>ACEHORS</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Macondo Optimal:** `A8 (T)HORACES` (92)

![Turn 4 Board (Macondo): A8 (T)HORACES](./boards/turn-04-A8-THORACES.svg)

**MAGPIE Optimal:** `N1 CHOREAS` (88)

![Turn 4 Board (MAGPIE): N1 CHOREAS](./boards/turn-04-N1-CHOREAS.svg)

</details>

### Turn 5 (`ACIRRUY` — Middle, Bag: 49 | Clock: 14:13)

- **Played:** `J2 CUR(S)` (12, lv `AIRY`) — Macondo: ❌ Large (7.3%, -16.3 eq) | MAGPIE: 🟠 Medium (6.3%)
- **Optimal:** `H1 CURI(E)` (24, lv `ARY`)
- **Coaching:** Both engines agree that J2 CUR(S) is a medium-to-large mistake, identifying H1 CURI(E) as the superior placement for better scoring and leave.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>H1 CURI(E)</code> (24) | Rack: <code>ACIRRUY</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: H1 CURI(E)](./boards/turn-05-H1-CURIE.svg)

</details>

### Turn 6 (`AGILRUY` — Middle, Bag: 39 | Clock: 11:26)

- **Played:** `2L YAG` (20, lv `ILRU`) — Macondo: 🟠 Medium (4.1%, -8.4 eq) | MAGPIE: 🟡 Small (3.0%)
- **Optimal (Macondo):** `H1 GUIL(E)` (21, lv `ARY`)
- **Optimal (MAGPIE):** `M10 UGLY` (18, lv `AIR`)
- **Coaching:** 2L YAG is marked as an inaccuracy, with Macondo preferring H1 GUIL(E) and MAGPIE suggesting M10 UGLY for better leave preservation.

<details>
<summary>Boards on Turn 6 — Macondo: <code>H1 GUIL(E)</code> (21) | MAGPIE: <code>M10 UGLY</code> (18) | Rack: <code>AGILRUY</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

**Macondo Optimal:** `H1 GUIL(E)` (21)

![Turn 6 Board (Macondo): H1 GUIL(E)](./boards/turn-06-H1-GUILE.svg)

**MAGPIE Optimal:** `M10 UGLY` (18)

![Turn 6 Board (MAGPIE): M10 UGLY](./boards/turn-06-M10-UGLY.svg)

</details>

### Turn 7 (`GILRRUU` — Middle, Bag: 33 | Clock: 11:04)

- **Played:** `K10 GURU` (13, lv `ILR`) — Macondo: 🟡 Small (1.4%, -3.6 eq) | MAGPIE: 🟡 Small (2.7%)
- **Optimal:** `H1 GUIL(E)` (21, lv `RRU`)
- **Coaching:** Both engines agree on K10 GURU as a small mistake, noting that H1 GUIL(E) offered stronger board interaction.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>H1 GUIL(E)</code> (21) | Rack: <code>GILRRUU</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: H1 GUIL(E)](./boards/turn-07-H1-GUILE.svg)

</details>

### Turn 8 (`EFILORV` — Middle, Bag: 29 | Clock: 10:50)

- **Played:** `12D FRIVOLE(R)` (80) — ✅ Optimal
- **Optimal:** `12D FRIVOLE(R)` (80)
- **Coaching:** Both engines rate 12D FRIVOLE(R) as optimal, capitalizing cleanly on the available rack for a high-scoring play.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>12D FRIVOLE(R)</code> (80) | Rack: <code>EFILORV</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: 12D FRIVOLE(R)](./boards/turn-08-12D-FRIVOLER.svg)

</details>

### Turn 9 (`EGMNNRT` — Middle, Bag: 18)

- **Played:** `H1 TENG(E)` (24, lv `MNR`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.0%, +2.5 eq)
- **Optimal (Macondo):** `H1 TENG(E)` (24, lv `MNR`)
- **Optimal (MAGPIE):** `H1 MERG(E)` (30, lv `NNT`)
- **Coaching:** H1 TENG(E) is evaluated as optimal by Macondo, while MAGPIE registers a small preference for H1 MERG(E).

<details>
<summary>Boards on Turn 9 — Macondo: <code>H1 TENG(E)</code> (24) | MAGPIE: <code>H1 MERG(E)</code> (30) | Rack: <code>EGMNNRT</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `H1 TENG(E)` (24)

![Turn 9 Board (Macondo): H1 TENG(E)](./boards/turn-09-H1-TENGE.svg)

**MAGPIE Optimal:** `H1 MERG(E)` (30)

![Turn 9 Board (MAGPIE): H1 MERG(E)](./boards/turn-09-H1-MERGE.svg)

</details>

### Turn 10 (`AEIMNNR` — Middle, Bag: 8)

- **Played:** `A8 (T)RAINMEN` (83) — ✅ Optimal
- **Optimal:** `A8 (T)RAINMEN` (83)
- **Coaching:** Both engines agree that A8 (T)RAINMEN is the optimal play, utilizing the board efficiently for a high score.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>A8 (T)RAINMEN</code> (83) | Rack: <code>AEIMNNR</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: A8 (T)RAINMEN](./boards/turn-10-A8-TRAINMEN.svg)

</details>

### Turn 11 (`DHOQSTZ` — Endgame, Bag: 0 | Clock: 3:38)

- **Played:** `10A (A)ZOTH` (37, lv `DQS`) — Macondo: 🟠 Medium (+15 pts) | MAGPIE: 🟡 Suboptimal (+13 pts, -13.0 eq)
- **Optimal:** `10A (A)ZO` (32, lv `DHQST`)
- **Coaching:** Both engines flag 10A (A)ZOTH as a medium-to-suboptimal endgame error, noting that dumping down to 10A (A)ZO avoids leaving dead scoring value.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>10A (A)ZO</code> (32) | Rack: <code>DHOQSTZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: 10A (A)ZO](./boards/turn-11-10A-AZO.svg)

</details>

### Turn 12 (`DQS` — Endgame, Bag: 0 | Clock: 3:25)

- **Played:** `F1 Q(i)S` (11, lv `D`) — ✅ Optimal
- **Optimal:** `F1 Q(i)S` (11, lv `D`)
- **Coaching:** Both engines agree that F1 Q(i)S is the optimal endgame closure for the remaining tiles.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>F1 Q(i)S</code> (11) | Rack: <code>DQS</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: F1 Q(i)S](./boards/turn-12-F1-QiS.svg)

</details>
