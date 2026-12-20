# Scrabble Game Analysis: Mike Baker vs. Mike Thelen

- **Final Score:** Mike Baker 524 – Mike Thelen 325
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 14 | 3 | 3.2% | 7/2/2 | 4.40 | 1624 | 1 |
| MAGPIE | MikeThelen | 14 | 3 | 3.2% | 6/1/2 | 3.70 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `BDIILST` | `8G DIB` (12, lv `ILST`) | ✅ Optimal | ✅ Optimal | 24:11 |
| 2 | Early (79) | `EEILNST` | `10D LENITES` (77) | 🟡 Small: `10H LISENTE` (77, 1.0%) | 🟡 Suboptimal: `10H LISENTE` (77, 0.2%) | 23:09 |
| 3 | Early (67) | `DEFILMO` | `(Pass)` (0, lv `DEFILMO`) | ❌ Large: `12H MELOID` (35, 18.7%) | ❌ Large: `12H MELOID` (35, 18.8%) | 22:59 |
| 4 | Early (62) | `DEFILMO` | `12C LIFE` (26, lv `DMO`) | ✅ Optimal | 🟡 Small: `13K FIL` (19, 1.0%) | 21:43 |
| 5 | Early (54) | `DEHMOOX` | `L4 OX` (33, lv `DEHMO`) | 🟡 Small: `L3 DOX` (37, 2.5%) | 🟠 Medium: `L3 DOH` (25, 4.7%) | 20:28 |
| 6 | Middle (49) | `DEHMOTU` | `2M MOD` (28, lv `EHTU`) | ❌ Large: `2L MHO` (48, 11.6%) | ❌ Large: `2L MHO` (48, 10.1%) | 18:02 |
| 7 | Middle (43) | `CEEGHTU` | `7C CHUTE` (18, lv `EG`) | 🟡 Small: `C12 (L)UG` (8, 2.6%) | 🟡 Small: `C12 (L)UG` (8, 2.4%) | 16:34 |
| 8 | Middle (31) | `ACEGORU` | `15H ARGUE(R)` (24, lv `CO`) | 🟡 Small: `15H COUGA(R)` (30, 2.6%) | 🟡 Small: `15H COUGA(R)` (30, 2.5%) | 14:30 |
| 9 | Middle (19) | `CEILOQW` | `15A QI` (38, lv `CELOW`) | ✅ Optimal | 🟡 Small: `15A LOWE` (37, 0.7%) | - |
| 10 | Middle (17) | `?CELOUW` | `D3 WELC(H)` (26, lv `?OU`) | 🟡 Small: `M5 OWL` (17, 0.9%) | 🟡 Small: `D7 (H)UL(L)` (8, 2.6%) | - |
| 11 | Middle (10) | `?IIORUV` | `5B V(AL)OR` (16, lv `?IIU`) | 🟡 Small: `M5 OUR` (14, 1.6%) | 🟡 Small: `M5 OUR` (14, 1.6%) | 7:22 |
| 12 | EarlyPE (4) | `?IIIOTU` | `C11 I(LEA)` (4, lv `?IIOTU`) | 🟠 Medium: `M5 OI` (12, 0.4%) | ✅ Optimal (`M5 OUT`, 14) | 4:48 |
| 13 | PEG (1) | `?IIOTUV` | `9M (M)I` (4, lv `?IOTUV`) | 🟠 Medium: `N5 qIVIUT` (20, 0.0% (+10)) | ✅ Optimal | ⏱️ 2:44 |
| 14 | Endgame (0) | `?INOTUV` | `B1 lUV` (19, lv `INOT`) | 🟡 Small: `B3 Va(V)` (22, +1 pts) | 🟡 Suboptimal: `B1 VIN` (18, +1 pts) | - |

---

## High-Level Summary

Mike Thelen defeated Mike Baker 524-325 in a lopsided contest, though engine evaluations flag multiple inaccuracies and costly errors. Macondo records a 4.40 mistake index with two large errors, while MAGPIE notes a 3.70 mistake index, highlighting uneven board management and suboptimal tile retention. Despite the comfortable final margin, the game featured several critical strategic missteps in rack management and endgame setup.

## Key Mistake Patterns & Top Takeaways

1. Passing with heavy balanced vowels and consonants like DEFILMO on turn 3 carries a massive equity penalty; always prioritize finding a low-scoring dump or exchange over forfeiting a turn.
2. Pay close attention to board geometry and opening up high-scoring lanes, such as failing to maximize scoring lines with MHO on turn 6.
3. Monitor clock allocation during the pre-endgame phase to avoid rushed dump plays under time pressure.

## Clock & Time-Trouble Review

Clock management was generally steady through the early and middle phases, with ample time remaining above 14 minutes through turn 8. However, time pressure set in by turn 13 where clock_remaining dropped to 2:44, resulting in a suboptimal defensive dump.

## Turn-by-Turn Coaching Notes

### Turn 1 (`BDIILST` — Early, Bag: 86 | Clock: 24:11)

- **Played:** `8G DIB` (12, lv `ILST`) — ✅ Optimal
- **Optimal:** `8G DIB` (12, lv `ILST`)
- **Coaching:** Both engines agree that 8G DIB is the optimal opening play, retaining a clean ILST leave.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>8G DIB</code> (12) | Rack: <code>BDIILST</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 8G DIB](./boards/turn-01-8G-DIB.svg)

</details>

### Turn 2 (`EEILNST` — Early, Bag: 79 | Clock: 23:09)

- **Played:** `10D LENITES` (77) — Macondo: 🟡 Small (1.0%, -2.0 eq) | MAGPIE: 🟡 Suboptimal (0.2%, -0.5 eq)
- **Optimal:** `10H LISENTE` (77)
- **Coaching:** Both engines validate the score of 10D LENITES, with minor engine discrepancies regarding the exact preferred tracking leave.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>10H LISENTE</code> (77) | Rack: <code>EEILNST</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: 10H LISENTE](./boards/turn-02-10H-LISENTE.svg)

</details>

### Turn 3 (`DEFILMO` — Early, Bag: 67 | Clock: 22:59)

- **Played:** `(Pass)` (0, lv `DEFILMO`) — Macondo: ❌ Large (18.7%, -39.8 eq) | MAGPIE: ❌ Large (18.8%)
- **Optimal:** `12H MELOID` (35, lv `F`)
- **Coaching:** (Pass) incurs a massive large penalty of over 18% win loss; 12H MELOID was required to maintain board tempo and avoid dead-turning.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>12H MELOID</code> (35) | Rack: <code>DEFILMO</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: 12H MELOID](./boards/turn-03-12H-MELOID.svg)

</details>

### Turn 4 (`DEFILMO` — Early, Bag: 62 | Clock: 21:43)

- **Played:** `12C LIFE` (26, lv `DMO`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.0%, -2.5 eq)
- **Optimal (Macondo):** `12C LIFE` (26, lv `DMO`)
- **Optimal (MAGPIE):** `13K FIL` (19, lv `DEMO`)
- **Coaching:** Macondo rates 12C LIFE as optimal, while MAGPIE prefers 13K FIL for a slightly better leave at a minor equity loss.

<details>
<summary>Boards on Turn 4 — Macondo: <code>12C LIFE</code> (26) | MAGPIE: <code>13K FIL</code> (19) | Rack: <code>DEFILMO</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Macondo Optimal:** `12C LIFE` (26)

![Turn 4 Board (Macondo): 12C LIFE](./boards/turn-04-12C-LIFE.svg)

**MAGPIE Optimal:** `13K FIL` (19)

![Turn 4 Board (MAGPIE): 13K FIL](./boards/turn-04-13K-FIL.svg)

</details>

### Turn 5 (`DEHMOOX` — Early, Bag: 54 | Clock: 20:28)

- **Played:** `L4 OX` (33, lv `DEHMO`) — Macondo: 🟡 Small (2.5%, -4.4 eq) | MAGPIE: 🟠 Medium (4.7%)
- **Optimal (Macondo):** `L3 DOX` (37, lv `EHMO`)
- **Optimal (MAGPIE):** `L3 DOH` (25, lv `EMOX`)
- **Coaching:** Macondo prefers L3 DOX for better scoring, while MAGPIE flags L4 OX as a medium mistake in equity compared to L3 DOH.

<details>
<summary>Boards on Turn 5 — Macondo: <code>L3 DOX</code> (37) | MAGPIE: <code>L3 DOH</code> (25) | Rack: <code>DEHMOOX</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

**Macondo Optimal:** `L3 DOX` (37)

![Turn 5 Board (Macondo): L3 DOX](./boards/turn-05-L3-DOX.svg)

**MAGPIE Optimal:** `L3 DOH` (25)

![Turn 5 Board (MAGPIE): L3 DOH](./boards/turn-05-L3-DOH.svg)

</details>

### Turn 6 (`DEHMOTU` — Middle, Bag: 49 | Clock: 18:02)

- **Played:** `2M MOD` (28, lv `EHTU`) — Macondo: ❌ Large (11.6%, -22.4 eq) | MAGPIE: ❌ Large (10.1%, -21.2 eq)
- **Optimal:** `2L MHO` (48, lv `DETU`)
- **Coaching:** Both engines agree that 2M MOD is a large mistake, missing the superior 2L MHO scoring opportunity.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>2L MHO</code> (48) | Rack: <code>DEHMOTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: 2L MHO](./boards/turn-06-2L-MHO.svg)

</details>

### Turn 7 (`CEEGHTU` — Middle, Bag: 43 | Clock: 16:34)

- **Played:** `7C CHUTE` (18, lv `EG`) — Macondo: 🟡 Small (2.6%, -4.2 eq) | MAGPIE: 🟡 Small (2.4%)
- **Optimal:** `C12 (L)UG` (8, lv `CEEHT`)
- **Coaching:** Both engines classify 7C CHUTE as a small inaccuracy, preferring C12 (L)UG to preserve better defensive structure.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>C12 (L)UG</code> (8) | Rack: <code>CEEGHTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: C12 (L)UG](./boards/turn-07-C12-LUG.svg)

</details>

### Turn 8 (`ACEGORU` — Middle, Bag: 31 | Clock: 14:30)

- **Played:** `15H ARGUE(R)` (24, lv `CO`) — Macondo: 🟡 Small (2.6%, -9.3 eq) | MAGPIE: 🟡 Small (2.5%, -9.5 eq)
- **Optimal:** `15H COUGA(R)` (30, lv `ER`)
- **Coaching:** Both engines agree that 15H ARGUE(R) is a small inaccuracy compared to the slightly more efficient 15H COUGA(R).

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>15H COUGA(R)</code> (30) | Rack: <code>ACEGORU</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: 15H COUGA(R)](./boards/turn-08-15H-COUGAR.svg)

</details>

### Turn 9 (`CEILOQW` — Middle, Bag: 19)

- **Played:** `15A QI` (38, lv `CELOW`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (0.7%, +6.5 eq)
- **Optimal (Macondo):** `15A QI` (38, lv `CELOW`)
- **Optimal (MAGPIE):** `15A LOWE` (37, lv `CIQ`)
- **Coaching:** Macondo considers 15A QI optimal, while MAGPIE evaluates 15A LOWE as a slight fractional equity preference.

<details>
<summary>Boards on Turn 9 — Macondo: <code>15A QI</code> (38) | MAGPIE: <code>15A LOWE</code> (37) | Rack: <code>CEILOQW</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `15A QI` (38)

![Turn 9 Board (Macondo): 15A QI](./boards/turn-09-15A-QI.svg)

**MAGPIE Optimal:** `15A LOWE` (37)

![Turn 9 Board (MAGPIE): 15A LOWE](./boards/turn-09-15A-LOWE.svg)

</details>

### Turn 10 (`?CELOUW` — Middle, Bag: 17)

- **Played:** `D3 WELC(H)` (26, lv `?OU`) — Macondo: 🟡 Small (0.9%, -7.8 eq) | MAGPIE: 🟡 Small (2.6%)
- **Optimal (Macondo):** `M5 OWL` (17, lv `?CEU`)
- **Optimal (MAGPIE):** `D7 (H)UL(L)` (8, lv `?CEOW`)
- **Coaching:** Macondo and MAGPIE split on minor preference between D3 WELC(H) and alternative defensive placements like M5 OWL or D7 (H)UL(L).

<details>
<summary>Boards on Turn 10 — Macondo: <code>M5 OWL</code> (17) | MAGPIE: <code>D7 (H)UL(L)</code> (8) | Rack: <code>?CELOUW</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `M5 OWL` (17)

![Turn 10 Board (Macondo): M5 OWL](./boards/turn-10-M5-OWL.svg)

**MAGPIE Optimal:** `D7 (H)UL(L)` (8)

![Turn 10 Board (MAGPIE): D7 (H)UL(L)](./boards/turn-10-D7-HULL.svg)

</details>

### Turn 11 (`?IIORUV` — Middle, Bag: 10 | Clock: 7:22)

- **Played:** `5B V(AL)OR` (16, lv `?IIU`) — Macondo: 🟡 Small (1.6%, -9.1 eq) | MAGPIE: 🟡 Small (1.6%)
- **Optimal:** `M5 OUR` (14, lv `?IIV`)
- **Coaching:** Both engines agree that 5B V(AL)OR is a small inaccuracy, with M5 OUR preferred for leave retention.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>M5 OUR</code> (14) | Rack: <code>?IIORUV</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: M5 OUR](./boards/turn-11-M5-OUR.svg)

</details>

### Turn 12 (`?IIIOTU` — EarlyPE, Bag: 4 | Clock: 4:48)

- **Played:** `C11 I(LEA)` (4, lv `?IIOTU`) — Macondo: 🟠 Medium (0.4%, -14.9 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `M5 OI` (12, lv `?IITU`)
- **Optimal (MAGPIE):** `M5 OUT` (14, lv `?III`)
- **Coaching:** MAGPIE rates C11 I(LEA) as optimal, whereas Macondo flags it as a medium mistake preferring M5 OI.

<details>
<summary>Boards on Turn 12 — Macondo: <code>M5 OI</code> (12) | MAGPIE: <code>M5 OUT</code> (14) | Rack: <code>?IIIOTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

**Macondo Optimal:** `M5 OI` (12)

![Turn 12 Board (Macondo): M5 OI](./boards/turn-12-M5-OI.svg)

**MAGPIE Optimal:** `M5 OUT` (14)

![Turn 12 Board (MAGPIE): M5 OUT](./boards/turn-12-M5-OUT.svg)

</details>

### Turn 13 (`?IIOTUV` — PEG, Bag: 1 | Clock: ⏱️ 2:44)

- **Played:** `9M (M)I` (4, lv `?IOTUV`) — Macondo: 🟠 Medium (0.0% (+10), -10.4 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `N5 qIVIUT` (20, lv `O`)
- **Optimal (MAGPIE):** `9M (M)I` (4, lv `?IOTUV`)
- **Coaching:** Under time trouble with 2:44 left, 9M (M)I is played; Macondo highlights N5 qIVIUT as a missed conversion while MAGPIE rates the played move as optimal.

<details>
<summary>Boards on Turn 13 — Macondo: <code>N5 qIVIUT</code> (20) | MAGPIE: <code>9M (M)I</code> (4) | Rack: <code>?IIOTUV</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

**Macondo Optimal:** `N5 qIVIUT` (20)

![Turn 13 Board (Macondo): N5 qIVIUT](./boards/turn-13-N5-qIVIUT.svg)

**MAGPIE Optimal:** `9M (M)I` (4)

![Turn 13 Board (MAGPIE): 9M (M)I](./boards/turn-13-9M-MI.svg)

</details>

### Turn 14 (`?INOTUV` — Endgame, Bag: 0)

- **Played:** `B1 lUV` (19, lv `INOT`) — Macondo: 🟡 Small (+1 pts) | MAGPIE: 🟡 Suboptimal (+1 pts, -1.0 eq)
- **Optimal (Macondo):** `B3 Va(V)` (22)
- **Optimal (MAGPIE):** `B1 VIN` (18, lv `?OTU`)
- **Coaching:** In the final endgame phase, B1 lUV is played; Macondo prefers B3 Va(V) while MAGPIE prefers B1 VIN.

<details>
<summary>Boards on Turn 14 — Macondo: <code>B3 Va(V)</code> (22) | MAGPIE: <code>B1 VIN</code> (18) | Rack: <code>?INOTUV</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

**Macondo Optimal:** `B3 Va(V)` (22)

![Turn 14 Board (Macondo): B3 Va(V)](./boards/turn-14-B3-VaV.svg)

**MAGPIE Optimal:** `B1 VIN` (18)

![Turn 14 Board (MAGPIE): B1 VIN](./boards/turn-14-B1-VIN.svg)

</details>
