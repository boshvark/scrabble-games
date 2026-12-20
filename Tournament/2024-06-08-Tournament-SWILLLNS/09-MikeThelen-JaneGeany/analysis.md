# Scrabble Game Analysis: Mike Thelen vs. Jane Geany

- **Final Score:** Mike Thelen 480 – Jane Geany 294
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 15 | 10 | 0.0% | 4/0/1 | 1.80 | 1975 | 3 |
| MAGPIE | MikeThelen | 15 | 9 | 1.1% | 1/0/1 | 1.20 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `BIOORTY` | `8D BOOTY` (26, lv `IR`) | ✅ Optimal | ✅ Optimal | - |
| 2 | Early (76) | `EIPRRRS` | `11D R(E)SPIRER` (70) | ✅ Optimal | ❌ Large: `H8 (Y)IRR` (7, 16.1%) | - |
| 3 | Early (68) | `EIOUVWX` | `10J WOVE` (33, lv `IUX`) | ✅ Optimal (`10J WOE`, 29) | 🟡 Small: `10J WOE` (29, 0.6%) | - |
| 4 | Early (57) | `EILORUX` | `14J XU` (54, lv `EILOR`) | ✅ Optimal | ✅ Optimal | - |
| 5 | Early (52) | `?EILMOR` | `15I gOMERIL` (94) | ✅ Optimal | ✅ Optimal | 18:30 |
| 6 | Middle (41) | `AADDEST` | `14M ETA` (27, lv `ADDS`) | ✅ Optimal | ✅ Optimal | 15:34 |
| 7 | Middle (35) | `AADDLST` | `9D A(D)D` (12, lv `ADLST`) | ✅ Optimal | 🟡 Suboptimal: `7H ADD` (12, 0.2%) | 13:44 |
| 8 | Middle (31) | `ADGLSTT` | `B12 (J)AG` (22, lv `DLSTT`) | ✅ Optimal | ✅ Optimal | 13:01 |
| 9 | Middle (26) | `DILPSTT` | `O8 SPIT(Z)` (48, lv `DLT`) | ✅ Optimal | ✅ Optimal | 12:40 |
| 10 | Middle (22) | `AADFLNT` | `C12 (E)TA` (16, lv `ADFLN`) | ✅ Optimal | ✅ Optimal | 10:39 |
| 11 | Middle (17) | `ADFFLNO` | `7H OFF` (18, lv `ADLN`) | 🟡 Small: `6B DO` (12, -0.0%) | ✅ Optimal (`14F OD`, 11) | 9:15 |
| 12 | Middle (10) | `ADILNNO` | `5E INLAND` (21, lv `O`) | ❌ Large: `L1 NONID(E)AL` (72, 0.0%) | ✅ Optimal (`L1 NONID(E)AL`, 72) | 7:39 |
| 13 | Endgame (0) | `IIOOSUY` | `14F OI` (9, lv `IOSUY`) | 🟡 Small: `N3 OI` (8, +2 pts) | 🟡 Suboptimal: `N3 OI` (8, +2 pts) | 6:15 |
| 14 | Endgame (0) | `IOSUY` | `3A YOU` (18, lv `IS`) | 🟡 Small: `4M (B)I` (4, +1 pts) | 🟡 Suboptimal: `4M (B)I` (4, +1 pts) | 5:10 |
| 15 | Endgame (0) | `IS` | `B7 SI` (10) | 🟡 Small: `N6 SI` (16, +6 pts) | 🟡 Suboptimal: `N6 SI` (16, +6 pts) | 4:27 |

---

## High-Level Summary

Mike Thelen defeated Jane Geany 480 to 294 in a one-sided match. Macondo evaluated the game with a 1.80 mistake index and 4 small/1 large errors, while MAGPIE recorded a 1.20 mistake index with 1 large/1 small error and an average win probability loss of 1.1%. The primary errors stemmed from an unchallenged phony on turn 2 and failing to convert a major pre-endgame bingo opportunity on turn 12.

## Key Mistake Patterns & Top Takeaways

1. Verify bingo validity thoroughly in high-scoring spots to avoid relying on unchallenged phonies that engines heavily penalize.
2. Prioritize deep endgame and pre-endgame board searches for high-scoring anagrams like NONID(E)AL rather than settling for defensive dumps.
3. Manage rack balance and duplicate consonant shedding carefully during the midgame to maintain scoring fluidity.

## Clock & Time-Trouble Review

Clock times were recorded throughout the match, dropping from 18:30 down to 4:27 remaining. No mistakes were made under acute time trouble, as remaining time stayed well above the 3:00 threshold on all turns.

## Turn-by-Turn Coaching Notes

### Turn 1 (`BIOORTY` — Early, Bag: 86)

- **Played:** `8D BOOTY` (26, lv `IR`) — ✅ Optimal
- **Optimal:** `8D BOOTY` (26, lv `IR`)
- **Coaching:** Both engines validate 8D BOOTY as the correct opening play, retaining an efficient IR leave.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>8D BOOTY</code> (26) | Rack: <code>BIOORTY</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 8D BOOTY](./boards/turn-01-8D-BOOTY.svg)

</details>

### Turn 2 (`EIPRRRS` — Early, Bag: 76)

- **Played:** `11D R(E)SPIRER` (70) — Macondo: ✅ Optimal | MAGPIE: ❌ Large (16.1%)
- **Optimal (Macondo):** `11D R(E)SPIRER` (70)
- **Optimal (MAGPIE):** `H8 (Y)IRR` (7, lv `EPRS`)
- **Coaching:** Macondo rates 11D R(E)SPIRER as optimal at face value, while MAGPIE flags it as an unchallenged phony ending with an asterisk, scoring it 0 and assessing a large penalty.

<details>
<summary>Boards on Turn 2 — Macondo: <code>11D R(E)SPIRER</code> (70) | MAGPIE: <code>H8 (Y)IRR</code> (7) | Rack: <code>EIPRRRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `11D R(E)SPIRER` (70)

![Turn 2 Board (Macondo): 11D R(E)SPIRER](./boards/turn-02-11D-RESPIRER.svg)

**MAGPIE Optimal:** `H8 (Y)IRR` (7)

![Turn 2 Board (MAGPIE): H8 (Y)IRR](./boards/turn-02-H8-YIRR.svg)

</details>

### Turn 3 (`EIOUVWX` — Early, Bag: 68)

- **Played:** `10J WOVE` (33, lv `IUX`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (0.6%, -1.4 eq)
- **Optimal:** `10J WOE` (29, lv `IUVX`)
- **Coaching:** Both engines agree that 10J WOVE is functionally correct, with MAGPIE registering a negligible small equity loss compared to WOE.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>10J WOE</code> (29) | Rack: <code>EIOUVWX</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: 10J WOE](./boards/turn-03-10J-WOE.svg)

</details>

### Turn 4 (`EILORUX` — Early, Bag: 57)

- **Played:** `14J XU` (54, lv `EILOR`) — ✅ Optimal
- **Optimal:** `14J XU` (54, lv `EILOR`)
- **Coaching:** Both engines agree on playing 14J XU to dump the X while preserving a strong EILOR leave.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>14J XU</code> (54) | Rack: <code>EILORUX</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: 14J XU](./boards/turn-04-14J-XU.svg)

</details>

### Turn 5 (`?EILMOR` — Early, Bag: 52 | Clock: 18:30)

- **Played:** `15I gOMERIL` (94) — ✅ Optimal
- **Optimal:** `15I gOMERIL` (94)
- **Coaching:** Both engines agree that 15I gOMERIL is the optimal use of the blank for maximum scoring.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>15I gOMERIL</code> (94) | Rack: <code>?EILMOR</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: 15I gOMERIL](./boards/turn-05-15I-gOMERIL.svg)

</details>

### Turn 6 (`AADDEST` — Middle, Bag: 41 | Clock: 15:34)

- **Played:** `14M ETA` (27, lv `ADDS`) — ✅ Optimal
- **Optimal:** `14M ETA` (27, lv `ADDS`)
- **Coaching:** Both engines validate 14M ETA as an optimal safe scoring play, holding ADDS.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>14M ETA</code> (27) | Rack: <code>AADDEST</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: 14M ETA](./boards/turn-06-14M-ETA.svg)

</details>

### Turn 7 (`AADDLST` — Middle, Bag: 35 | Clock: 13:44)

- **Played:** `9D A(D)D` (12, lv `ADLST`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.2%, +1.0 eq)
- **Optimal (Macondo):** `9D A(D)D` (12, lv `ADLST`)
- **Optimal (MAGPIE):** `7H ADD` (12, lv `ALST`)
- **Coaching:** Macondo considers 9D A(D)D optimal, while MAGPIE slightly prefers 7H ADD for a minimal 0.2% difference.

<details>
<summary>Boards on Turn 7 — Macondo: <code>9D A(D)D</code> (12) | MAGPIE: <code>7H ADD</code> (12) | Rack: <code>AADDLST</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

**Macondo Optimal:** `9D A(D)D` (12)

![Turn 7 Board (Macondo): 9D A(D)D](./boards/turn-07-9D-ADD.svg)

**MAGPIE Optimal:** `7H ADD` (12)

![Turn 7 Board (MAGPIE): 7H ADD](./boards/turn-07-7H-ADD.svg)

</details>

### Turn 8 (`ADGLSTT` — Middle, Bag: 31 | Clock: 13:01)

- **Played:** `B12 (J)AG` (22, lv `DLSTT`) — ✅ Optimal
- **Optimal:** `B12 (J)AG` (22, lv `DLSTT`)
- **Coaching:** Both engines agree on playing B12 (J)AG to leverage the J tile.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>B12 (J)AG</code> (22) | Rack: <code>ADGLSTT</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: B12 (J)AG](./boards/turn-08-B12-JAG.svg)

</details>

### Turn 9 (`DILPSTT` — Middle, Bag: 26 | Clock: 12:40)

- **Played:** `O8 SPIT(Z)` (48, lv `DLT`) — ✅ Optimal
- **Optimal:** `O8 SPIT(Z)` (48, lv `DLT`)
- **Coaching:** Both engines agree that O8 SPIT(Z) is the optimal high-scoring Z play.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>O8 SPIT(Z)</code> (48) | Rack: <code>DILPSTT</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: O8 SPIT(Z)](./boards/turn-09-O8-SPITZ.svg)

</details>

### Turn 10 (`AADFLNT` — Middle, Bag: 22 | Clock: 10:39)

- **Played:** `C12 (E)TA` (16, lv `ADFLN`) — ✅ Optimal
- **Optimal:** `C12 (E)TA` (16, lv `ADFLN`)
- **Coaching:** Both engines agree on playing C12 (E)TA to maintain board connectivity with a manageable leave.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>C12 (E)TA</code> (16) | Rack: <code>AADFLNT</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: C12 (E)TA](./boards/turn-10-C12-ETA.svg)

</details>

### Turn 11 (`ADFFLNO` — Middle, Bag: 17 | Clock: 9:15)

- **Played:** `7H OFF` (18, lv `ADLN`) — Macondo: 🟡 Small (-0.0%, -3.8 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `6B DO` (12, lv `AFFLN`)
- **Optimal (MAGPIE):** `14F OD` (11, lv `AFFLN`)
- **Coaching:** Macondo assesses a small equity loss for 7H OFF compared to 6B DO, while MAGPIE rates 7H OFF as optimal.

<details>
<summary>Boards on Turn 11 — Macondo: <code>6B DO</code> (12) | MAGPIE: <code>14F OD</code> (11) | Rack: <code>ADFFLNO</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `6B DO` (12)

![Turn 11 Board (Macondo): 6B DO](./boards/turn-11-6B-DO.svg)

**MAGPIE Optimal:** `14F OD` (11)

![Turn 11 Board (MAGPIE): 14F OD](./boards/turn-11-14F-OD.svg)

</details>

### Turn 12 (`ADILNNO` — Middle, Bag: 10 | Clock: 7:39)

- **Played:** `5E INLAND` (21, lv `O`) — Macondo: ❌ Large (0.0%, -53.1 eq) | MAGPIE: ✅ Optimal
- **Optimal:** `L1 NONID(E)AL` (72)
- **Coaching:** Both engines agree that playing 5E INLAND missed a massive 72-point bingo via L1 NONID(E)AL, resulting in a large Macondo severity flag.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>L1 NONID(E)AL</code> (72) | Rack: <code>ADILNNO</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: L1 NONID(E)AL](./boards/turn-12-L1-NONIDEAL.svg)

</details>

### Turn 13 (`IIOOSUY` — Endgame, Bag: 0 | Clock: 6:15)

- **Played:** `14F OI` (9, lv `IOSUY`) — Macondo: 🟡 Small (+2 pts) | MAGPIE: 🟡 Suboptimal (+2 pts, -2.0 eq)
- **Optimal:** `N3 OI` (8, lv `IOSUY`)
- **Coaching:** Both engines agree that 14F OI is a minor sub-optimal endgame play yielding a 2-point loss against N3 OI.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>N3 OI</code> (8) | Rack: <code>IIOOSUY</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: N3 OI](./boards/turn-13-N3-OI.svg)

</details>

### Turn 14 (`IOSUY` — Endgame, Bag: 0 | Clock: 5:10)

- **Played:** `3A YOU` (18, lv `IS`) — Macondo: 🟡 Small (+1 pts) | MAGPIE: 🟡 Suboptimal (+1 pts, -1.0 eq)
- **Optimal:** `4M (B)I` (4, lv `OSUY`)
- **Coaching:** Both engines agree that 3A YOU loses 1 point compared to the optimal 4M (B)I play.

<details>
<summary>Board on Turn 14 — Optimal (Macondo & MAGPIE): <code>4M (B)I</code> (4) | Rack: <code>IOSUY</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

![Turn 14 Board: 4M (B)I](./boards/turn-14-4M-BI.svg)

</details>

### Turn 15 (`IS` — Endgame, Bag: 0 | Clock: 4:27)

- **Played:** `B7 SI` (10) — Macondo: 🟡 Small (+6 pts) | MAGPIE: 🟡 Suboptimal (+6 pts, -6.0 eq)
- **Optimal:** `N6 SI` (16)
- **Coaching:** Both engines agree that B7 SI loses 6 points compared to the optimal N6 SI placement in the endgame.

<details>
<summary>Board on Turn 15 — Optimal (Macondo & MAGPIE): <code>N6 SI</code> (16) | Rack: <code>IS</code></summary>

[Shareable position (no moves shown)](./boards/turn-15-position.svg)

![Turn 15 Board: N6 SI](./boards/turn-15-N6-SI.svg)

</details>
