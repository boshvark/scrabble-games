# Scrabble Game Analysis: Mariah Smith vs. Mike Thelen

- **Final Score:** Mariah Smith 480 – Mike Thelen 318
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 2 | 3.3% | 6/2/3 | 5.20 | 1525 | 3 |
| MAGPIE | MikeThelen | 13 | 3 | 4.3% | 4/2/3 | 4.80 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (82) | `IKORSTU` | `10H (Y)UK` (20, lv `IORST`) | ❌ Large: `I2 TURKOIS` (70, 19.2%) | ❌ Large: `I2 TURKOIS` (70, 13.1%) | 23:26 |
| 2 | Early (74) | `AIIORST` | `8M AIR` (14, lv `IOST`) | 🟠 Medium: `9J OI` (8, 3.9%) | 🟠 Medium: `11J AI` (10, 3.1%) | - |
| 3 | Early (68) | `EILOSTU` | `I10 (U)LU` (3, lv `EIOST`) | ❌ Large: `5K (Y)OU` (6, 7.8%) | ❌ Large: `5K (Y)OU` (6, 8.7%) | - |
| 4 | Early (61) | `EEIORST` | `13D EROTISE` (64) | ✅ Optimal | ❌ Large: `11I (L)IE` (12, 19.2%) | - |
| 5 | Early (50) | `AAAEEOR` | `12A AREAE` (18, lv `AO`) | ✅ Optimal | ✅ Optimal | - |
| 6 | Middle (40) | `AAEENOT` | `B6 AEON` (17, lv `AET`) | 🟠 Medium: `M1 EATEN` (28, 3.4%) | 🟠 Medium: `M1 EATEN` (28, 3.6%) | - |
| 7 | Middle (33) | `AAEEIST` | `11K AE` (12, lv `AEIST`) | 🟡 Small: `B11 I(R)ATE` (15, 1.7%) | 🟡 Small: `O1 EAT` (20, 0.7%) | - |
| 8 | Middle (29) | `AEISTTW` | `14E AW` (29, lv `EISTT`) | 🟡 Small: `O1 W(A)T` (29, 2.8%) | 🟡 Small: `O1 W(A)T` (29, 2.6%) | 9:24 |
| 9 | Middle (20) | `BEILSTT` | `A8 (JINGAL)LS` (48, lv `BEITT`) | 🟡 Small: `3B S(U)BTITLE` (62, 1.0%) | 🟡 Small: `3B S(U)BTITLE` (62, 2.4%) | 8:09 |
| 10 | Middle (14) | `BEGIRTT` | `(Pass)` (0, lv `BEGIRTT`) | ❌ Large: `A1 BITTER` (29, 0.3%) | 🟡 Small: `L10 B(ES)TIR` (9, 2.2%) | - |
| 11 | Middle (10) | `BEGIRTT` | `A1 BITTER` (29, lv `G`) | 🟡 Small: `2B B(O)G` (12, 0.0%) | ✅ Optimal (`2B G(O)B`, 12) | 7:16 |
| 12 | PEG (1) | `CEGMNTX` | `6J X(U)` (50, lv `CEGMNT`) | 🟡 Small: `J5 EX(I)T` (60, 0.0% (+1)) | ✅ Optimal | 5:34 |
| 13 | Endgame (0) | `CCEGMNT` | `2A (I)C(O)NE` (14, lv `CCEGMNT`) | 🟡 Small: `15F TEC` (21, +3 pts) | 🟡 Suboptimal: `15F TEC` (21, +31 pts) | 3:01 |

---

## High-Level Summary

Mike Thelen defeated Mariah Smith 480 to 318, but the underlying engine metrics indicate significant operational flaws with a mistake index hovering near 5.0 and multiple large inaccuracies. Both engines flagged multiple medium and large errors, demonstrating that the wide victory margin was driven more by opponent board state than high-level execution. Critical turning points included missing open bingo opportunities early and passing on a productive middle-game tile layout.

## Key Mistake Patterns & Top Takeaways

1. Prioritize board connectivity and power-tile development over minimal scoring dumps; holding power tiles like the Y or Q without utilizing open lanes forfeits massive equity.
2. Avoid passing in the mid-game when stable scoring avenues exist, as giving up a turn hands tempo directly to the opponent in tight board geometries.
3. Track tile distributions rigorously into the pre-endgame to ensure phony plays are challenged off or avoided entirely, preventing catastrophic zero-score penalties.

## Clock & Time-Trouble Review

Clock times were recorded consistently throughout the match, starting with 23:26 remaining and concluding safely above the three-minute threshold at 3:01. No mistakes occurred in genuine time trouble, indicating that errors stemmed from evaluation rather than clock pressure.

## Turn-by-Turn Coaching Notes

### Turn 1 (`IKORSTU` — Early, Bag: 82 | Clock: 23:26)

- **Played:** `10H (Y)UK` (20, lv `IORST`) — Macondo: ❌ Large (19.2%, -43.7 eq) | MAGPIE: ❌ Large (13.1%, -32.2 eq)
- **Optimal:** `I2 TURKOIS` (70)
- **Coaching:** Both engines agree that playing 10H (Y)UK for 20 is a severe large mistake, forfeiting massive equity compared to the optimal I2 TURKOIS for 70 points.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>I2 TURKOIS</code> (70) | Rack: <code>IKORSTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: I2 TURKOIS](./boards/turn-01-I2-TURKOIS.svg)

</details>

### Turn 2 (`AIIORST` — Early, Bag: 74)

- **Played:** `8M AIR` (14, lv `IOST`) — Macondo: 🟠 Medium (3.9%, -8.5 eq) | MAGPIE: 🟠 Medium (3.1%)
- **Optimal (Macondo):** `9J OI` (8, lv `AIRST`)
- **Optimal (MAGPIE):** `11J AI` (10, lv `IORST`)
- **Coaching:** Macondo prefers 9J OI, while MAGPIE prefers 11J AI; both engines agree that playing 8M AIR for 14 is a medium inaccuracy that leaves suboptimal vowel distribution.

<details>
<summary>Boards on Turn 2 — Macondo: <code>9J OI</code> (8) | MAGPIE: <code>11J AI</code> (10) | Rack: <code>AIIORST</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `9J OI` (8)

![Turn 2 Board (Macondo): 9J OI](./boards/turn-02-9J-OI.svg)

**MAGPIE Optimal:** `11J AI` (10)

![Turn 2 Board (MAGPIE): 11J AI](./boards/turn-02-11J-AI.svg)

</details>

### Turn 3 (`EILOSTU` — Early, Bag: 68)

- **Played:** `I10 (U)LU` (3, lv `EIOST`) — Macondo: ❌ Large (7.8%, -17.1 eq) | MAGPIE: ❌ Large (8.7%)
- **Optimal:** `5K (Y)OU` (6, lv `EILST`)
- **Coaching:** Both engines flag I10 (U)LU for 3 as a large mistake, missing the superior 5K (Y)OU play which maintains a cleaner rack leave.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>5K (Y)OU</code> (6) | Rack: <code>EILOSTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: 5K (Y)OU](./boards/turn-03-5K-YOU.svg)

</details>

### Turn 4 (`EEIORST` — Early, Bag: 61)

- **Played:** `13D EROTISE` (64) — Macondo: ✅ Optimal | MAGPIE: ❌ Large (19.2%)
- **Optimal (Macondo):** `13D EROTISE` (64)
- **Optimal (MAGPIE):** `11I (L)IE` (12, lv `EORST`)
- **Coaching:** Macondo evaluates 13D EROTISE as optimal for 64 points, but MAGPIE scores it as 0 with an asterisk, indicating an unchallenged phony that remained on the board.

<details>
<summary>Boards on Turn 4 — Macondo: <code>13D EROTISE</code> (64) | MAGPIE: <code>11I (L)IE</code> (12) | Rack: <code>EEIORST</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Macondo Optimal:** `13D EROTISE` (64)

![Turn 4 Board (Macondo): 13D EROTISE](./boards/turn-04-13D-EROTISE.svg)

**MAGPIE Optimal:** `11I (L)IE` (12)

![Turn 4 Board (MAGPIE): 11I (L)IE](./boards/turn-04-11I-LIE.svg)

</details>

### Turn 5 (`AAAEEOR` — Early, Bag: 50)

- **Played:** `12A AREAE` (18, lv `AO`) — ✅ Optimal
- **Optimal:** `12A AREAE` (18, lv `AO`)
- **Coaching:** Both engines agree on playing 12A AREAE for 18 points, recognizing it as the optimal move with the AO leave.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>12A AREAE</code> (18) | Rack: <code>AAAEEOR</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: 12A AREAE](./boards/turn-05-12A-AREAE.svg)

</details>

### Turn 6 (`AAEENOT` — Middle, Bag: 40)

- **Played:** `B6 AEON` (17, lv `AET`) — Macondo: 🟠 Medium (3.4%, -15.3 eq) | MAGPIE: 🟠 Medium (3.6%, -11.8 eq)
- **Optimal:** `M1 EATEN` (28, lv `AO`)
- **Coaching:** Both engines agree that B6 AEON for 17 is a medium mistake, missing the higher-scoring M1 EATEN alternative.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>M1 EATEN</code> (28) | Rack: <code>AAEENOT</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: M1 EATEN](./boards/turn-06-M1-EATEN.svg)

</details>

### Turn 7 (`AAEEIST` — Middle, Bag: 33)

- **Played:** `11K AE` (12, lv `AEIST`) — Macondo: 🟡 Small (1.7%, +4.4 eq) | MAGPIE: 🟡 Small (0.7%, -4.3 eq)
- **Optimal (Macondo):** `B11 I(R)ATE` (15, lv `AES`)
- **Optimal (MAGPIE):** `O1 EAT` (20, lv `AEIS`)
- **Coaching:** Macondo slightly prefers B11 I(R)ATE while MAGPIE prefers O1 EAT, but both consider 11K AE for 12 a minor small-loss inaccuracy.

<details>
<summary>Boards on Turn 7 — Macondo: <code>B11 I(R)ATE</code> (15) | MAGPIE: <code>O1 EAT</code> (20) | Rack: <code>AAEEIST</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

**Macondo Optimal:** `B11 I(R)ATE` (15)

![Turn 7 Board (Macondo): B11 I(R)ATE](./boards/turn-07-B11-IRATE.svg)

**MAGPIE Optimal:** `O1 EAT` (20)

![Turn 7 Board (MAGPIE): O1 EAT](./boards/turn-07-O1-EAT.svg)

</details>

### Turn 8 (`AEISTTW` — Middle, Bag: 29 | Clock: 9:24)

- **Played:** `14E AW` (29, lv `EISTT`) — Macondo: 🟡 Small (2.8%, -7.0 eq) | MAGPIE: 🟡 Small (2.6%, -4.7 eq)
- **Optimal:** `O1 W(A)T` (29, lv `AEIST`)
- **Coaching:** Both engines agree that 14E AW for 29 is a small inaccuracy, with O1 W(A)T providing a marginally superior leave.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>O1 W(A)T</code> (29) | Rack: <code>AEISTTW</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: O1 W(A)T](./boards/turn-08-O1-WAT.svg)

</details>

### Turn 9 (`BEILSTT` — Middle, Bag: 20 | Clock: 8:09)

- **Played:** `A8 (JINGAL)LS` (48, lv `BEITT`) — Macondo: 🟡 Small (1.0%, -30.9 eq) | MAGPIE: 🟡 Small (2.4%)
- **Optimal:** `3B S(U)BTITLE` (62)
- **Coaching:** Both engines agree that A8 (JINGAL)LS for 48 is a small mistake, missing the deeper 3B S(U)BTITLE bingo available in the position.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>3B S(U)BTITLE</code> (62) | Rack: <code>BEILSTT</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: 3B S(U)BTITLE](./boards/turn-09-3B-SUBTITLE.svg)

</details>

### Turn 10 (`BEGIRTT` — Middle, Bag: 14)

- **Played:** `(Pass)` (0, lv `BEGIRTT`) — Macondo: ❌ Large (0.3%, -57.3 eq) | MAGPIE: 🟡 Small (2.2%)
- **Optimal (Macondo):** `A1 BITTER` (29, lv `G`)
- **Optimal (MAGPIE):** `L10 B(ES)TIR` (9, lv `EGT`)
- **Coaching:** Macondo flags passing on this rack as a large error favoring A1 BITTER, while MAGPIE rates passing as a minor error compared to L10 B(ES)TIR.

<details>
<summary>Boards on Turn 10 — Macondo: <code>A1 BITTER</code> (29) | MAGPIE: <code>L10 B(ES)TIR</code> (9) | Rack: <code>BEGIRTT</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `A1 BITTER` (29)

![Turn 10 Board (Macondo): A1 BITTER](./boards/turn-10-A1-BITTER.svg)

**MAGPIE Optimal:** `L10 B(ES)TIR` (9)

![Turn 10 Board (MAGPIE): L10 B(ES)TIR](./boards/turn-10-L10-BESTIR.svg)

</details>

### Turn 11 (`BEGIRTT` — Middle, Bag: 10 | Clock: 7:16)

- **Played:** `A1 BITTER` (29, lv `G`) — Macondo: 🟡 Small (0.0%, -0.8 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `2B B(O)G` (12, lv `EIRTT`)
- **Optimal (MAGPIE):** `2B G(O)B` (12, lv `EIRTT`)
- **Coaching:** Macondo and MAGPIE split slightly on the preferred scoring placement for the recovery tiles, but both register 0.0% loss for playing A1 BITTER for 29.

<details>
<summary>Boards on Turn 11 — Macondo: <code>2B B(O)G</code> (12) | MAGPIE: <code>2B G(O)B</code> (12) | Rack: <code>BEGIRTT</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `2B B(O)G` (12)

![Turn 11 Board (Macondo): 2B B(O)G](./boards/turn-11-2B-BOG.svg)

**MAGPIE Optimal:** `2B G(O)B` (12)

![Turn 11 Board (MAGPIE): 2B G(O)B](./boards/turn-11-2B-GOB.svg)

</details>

### Turn 12 (`CEGMNTX` — PEG, Bag: 1 | Clock: 5:34)

- **Played:** `6J X(U)` (50, lv `CEGMNT`) — Macondo: 🟡 Small (0.0% (+1), -0.6 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `J5 EX(I)T` (60, lv `CGMN`)
- **Optimal (MAGPIE):** `6J X(U)` (50, lv `CEGMNT`)
- **Coaching:** MAGPIE rates 6J X(U) for 50 as optimal, while Macondo calculates a tiny loss compared to J5 EX(I)T.

<details>
<summary>Boards on Turn 12 — Macondo: <code>J5 EX(I)T</code> (60) | MAGPIE: <code>6J X(U)</code> (50) | Rack: <code>CEGMNTX</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

**Macondo Optimal:** `J5 EX(I)T` (60)

![Turn 12 Board (Macondo): J5 EX(I)T](./boards/turn-12-J5-EXIT.svg)

**MAGPIE Optimal:** `6J X(U)` (50)

![Turn 12 Board (MAGPIE): 6J X(U)](./boards/turn-12-6J-XU.svg)

</details>

### Turn 13 (`CCEGMNT` — Endgame, Bag: 0 | Clock: 3:01)

- **Played:** `2A (I)C(O)NE` (14, lv `CCEGMNT`) — Macondo: 🟡 Small (+3 pts) | MAGPIE: 🟡 Suboptimal (+31 pts, -31.0 eq)
- **Optimal:** `15F TEC` (21, lv `CGMN`)
- **Coaching:** Both engines evaluate 15F TEC as optimal for 21 points; MAGPIE penalizes the played 2A (I)C(O)NE* as an unchallenged phony worth 0 points.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>15F TEC</code> (21) | Rack: <code>CCEGMNT</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: 15F TEC](./boards/turn-13-15F-TEC.svg)

</details>
