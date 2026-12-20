# Scrabble Game Analysis: Josh Sokol vs. Mike Thelen

- **Final Score:** Josh Sokol 484 – Mike Thelen 349
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 12 | 6 | 0.5% | 5/1/0 | 1.50 | 2050 | 2 |
| MAGPIE | MikeThelen | 12 | 6 | 0.8% | 3/1/0 | 1.10 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (83) | `ADEOTUW` | `7H (J)OW` (14, lv `ADETU`) | 🟠 Medium: `6F WUD` (27, 3.2%) | 🟠 Medium: `7H (J)AW` (14, 3.6%) | - |
| 2 | Early (74) | `AEEIITU` | `1K (O)UTIE` (18, lv `AEI`) | ✅ Optimal | ✅ Optimal | 23:12 |
| 3 | Early (65) | `ADEEITY` | `L3 AYE` (26, lv `DEIT`) | ✅ Optimal | 🟡 Small: `5C DEY` (28, 2.9%) | - |
| 4 | Early (60) | `BDEEIMT` | `M5 BEDTIME` (70) | ✅ Optimal (`G8 BEDTIME`, 73) | ✅ Optimal | - |
| 5 | Middle (46) | `EGLNORR` | `8M (T)OR` (9, lv `EGLNR`) | 🟡 Small: `10D L(O)GON` (23, 1.1%) | 🟡 Small: `11J ORL(E)` (8, 1.9%) | 16:39 |
| 6 | Middle (37) | `EGLNRRS` | `4I GR(AY)` (8, lv `ELNRS`) | ✅ Optimal (`10D L(O)R`, 5) | 🟡 Suboptimal: `4J R(AY)` (6, 0.2%) | 15:06 |
| 7 | Middle (29) | `EIKLNRS` | `13I SLINKER` (79) | ✅ Optimal | 🟡 Small: `G8 KERN(E)` (19, 1.2%) | 14:00 |
| 8 | Middle (19) | `EOOPRWY` | `13B YOW` (23, lv `EOPR`) | 🟡 Small: `13F OW` (20, 0.0%) | ✅ Optimal | 11:38 |
| 9 | Middle (15) | `DEFNOPR` | `14A ROPED` (36, lv `FN`) | 🟡 Small: `14A FOP` (30, 0.6%) | ✅ Optimal (`14A PERNOD`, 44) | 5:49 |
| 10 | EarlyPE (5) | `EFGNUUV` | `F9 EF` (27, lv `GNUUV`) | 🟡 Small: `L11 FU(N)` (17, 0.3%) | ✅ Optimal (`10E (O)VEN`, 28) | 4:03 |
| 11 | PEG (1) | `AGNTUUV` | `8A VAUN(T)` (27, lv `GTU`) | ✅ Optimal | ✅ Optimal (`I9 UT`, 7) | - |
| 12 | Endgame (0) | `GITU` | `L11 TU(N)G` (12, lv `I`) | 🟡 Small: `G8 GIT` (18, +2 pts) | 🟡 Suboptimal: `G8 GIT` (18, +2 pts) | ⏱️ 0:48 |

---

## High-Level Summary

Josh Sokol defeated Mike Thelen 484 to 349 in a match featuring several moderate inaccuracies from Thelen. Macondo recorded five small and one medium mistake with an average win loss of 0.5% and a mistake index of 1.50, while MAGPIE registered three small mistakes with an average win loss of 0.8%. The game was shaped by early board control choices and an unchallenged play that persisted on the board.

## Key Mistake Patterns & Top Takeaways

1. Balance rack equity with scoring output on early turns, as seen when dropping the J for low value rather than looking for a cleaner exchange or setup.
2. Pay attention to positional engine preferences in the midgame where small differences in leave retention can swing win equity by double digits.
3. Manage the clock effectively into the pre-endgame and endgame phases to avoid suboptimal rack dumps under time pressure.

## Clock & Time-Trouble Review

The player maintained adequate time through the early and middle stages before dropping below three minutes remaining in the endgame. Clock management deteriorated slightly near the finish, though no catastrophic time-forfeit errors occurred.

## Turn-by-Turn Coaching Notes

### Turn 1 (`ADEOTUW` — Early, Bag: 83)

- **Played:** `7H (J)OW` (14, lv `ADETU`) — Macondo: 🟠 Medium (3.2%, -8.2 eq) | MAGPIE: 🟠 Medium (3.6%)
- **Optimal (Macondo):** `6F WUD` (27, lv `AEOT`)
- **Optimal (MAGPIE):** `7H (J)AW` (14, lv `DEOTU`)
- **Coaching:** Macondo prefers 6F WUD for better scoring and leave equity, penalizing 7H (J)OW as a medium mistake, while MAGPIE notes 7H (J)AW as an alternative.

<details>
<summary>Boards on Turn 1 — Macondo: <code>6F WUD</code> (27) | MAGPIE: <code>7H (J)AW</code> (14) | Rack: <code>ADEOTUW</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

**Macondo Optimal:** `6F WUD` (27)

![Turn 1 Board (Macondo): 6F WUD](./boards/turn-01-6F-WUD.svg)

**MAGPIE Optimal:** `7H (J)AW` (14)

![Turn 1 Board (MAGPIE): 7H (J)AW](./boards/turn-01-7H-JAW.svg)

</details>

### Turn 2 (`AEEIITU` — Early, Bag: 74 | Clock: 23:12)

- **Played:** `1K (O)UTIE` (18, lv `AEI`) — ✅ Optimal
- **Optimal:** `1K (O)UTIE` (18, lv `AEI`)
- **Coaching:** Both engines agree that 1K (O)UTIE is optimal, leaving a strong AEI.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>1K (O)UTIE</code> (18) | Rack: <code>AEEIITU</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: 1K (O)UTIE](./boards/turn-02-1K-OUTIE.svg)

</details>

### Turn 3 (`ADEEITY` — Early, Bag: 65)

- **Played:** `L3 AYE` (26, lv `DEIT`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (2.9%)
- **Optimal (Macondo):** `L3 AYE` (26, lv `DEIT`)
- **Optimal (MAGPIE):** `5C DEY` (28, lv `AEIT`)
- **Coaching:** Macondo ranks L3 AYE as optimal, whereas MAGPIE flags it as a small mistake in favor of 5C DEY for a slightly better leave and score.

<details>
<summary>Boards on Turn 3 — Macondo: <code>L3 AYE</code> (26) | MAGPIE: <code>5C DEY</code> (28) | Rack: <code>ADEEITY</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

**Macondo Optimal:** `L3 AYE` (26)

![Turn 3 Board (Macondo): L3 AYE](./boards/turn-03-L3-AYE.svg)

**MAGPIE Optimal:** `5C DEY` (28)

![Turn 3 Board (MAGPIE): 5C DEY](./boards/turn-03-5C-DEY.svg)

</details>

### Turn 4 (`BDEEIMT` — Early, Bag: 60)

- **Played:** `M5 BEDTIME` (70) — ✅ Optimal
- **Optimal (Macondo):** `G8 BEDTIME` (73)
- **Optimal (MAGPIE):** `M5 BEDTIME` (70)
- **Coaching:** Both engines evaluate M5 BEDTIME as the top choice, though Macondo identifies G8 BEDTIME as an equivalent optimal placement.

<details>
<summary>Boards on Turn 4 — Macondo: <code>G8 BEDTIME</code> (73) | MAGPIE: <code>M5 BEDTIME</code> (70) | Rack: <code>BDEEIMT</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Macondo Optimal:** `G8 BEDTIME` (73)

![Turn 4 Board (Macondo): G8 BEDTIME](./boards/turn-04-G8-BEDTIME.svg)

**MAGPIE Optimal:** `M5 BEDTIME` (70)

![Turn 4 Board (MAGPIE): M5 BEDTIME](./boards/turn-04-M5-BEDTIME.svg)

</details>

### Turn 5 (`EGLNORR` — Middle, Bag: 46 | Clock: 16:39)

- **Played:** `8M (T)OR` (9, lv `EGLNR`) — Macondo: 🟡 Small (1.1%, -13.6 eq) | MAGPIE: 🟡 Small (1.9%)
- **Optimal (Macondo):** `10D L(O)GON` (23, lv `ERR`)
- **Optimal (MAGPIE):** `11J ORL(E)` (8, lv `EGNR`)
- **Coaching:** Both engines classify 8M (T)OR as a small mistake, with Macondo preferring 10D L(O)GON and MAGPIE suggesting 11J ORL(E).

<details>
<summary>Boards on Turn 5 — Macondo: <code>10D L(O)GON</code> (23) | MAGPIE: <code>11J ORL(E)</code> (8) | Rack: <code>EGLNORR</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

**Macondo Optimal:** `10D L(O)GON` (23)

![Turn 5 Board (Macondo): 10D L(O)GON](./boards/turn-05-10D-LOGON.svg)

**MAGPIE Optimal:** `11J ORL(E)` (8)

![Turn 5 Board (MAGPIE): 11J ORL(E)](./boards/turn-05-11J-ORLE.svg)

</details>

### Turn 6 (`EGLNRRS` — Middle, Bag: 37 | Clock: 15:06)

- **Played:** `4I GR(AY)` (8, lv `ELNRS`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.2%)
- **Optimal (Macondo):** `10D L(O)R` (5, lv `EGNRS`)
- **Optimal (MAGPIE):** `4J R(AY)` (6, lv `EGLNRS`)
- **Coaching:** Macondo treats 4I GR(AY) as optimal while MAGPIE rates 4J R(AY) slightly higher, resulting in minor engine divergence on rack retention.

<details>
<summary>Boards on Turn 6 — Macondo: <code>10D L(O)R</code> (5) | MAGPIE: <code>4J R(AY)</code> (6) | Rack: <code>EGLNRRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

**Macondo Optimal:** `10D L(O)R` (5)

![Turn 6 Board (Macondo): 10D L(O)R](./boards/turn-06-10D-LOR.svg)

**MAGPIE Optimal:** `4J R(AY)` (6)

![Turn 6 Board (MAGPIE): 4J R(AY)](./boards/turn-06-4J-RAY.svg)

</details>

### Turn 7 (`EIKLNRS` — Middle, Bag: 29 | Clock: 14:00)

- **Played:** `13I SLINKER` (79) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.2%)
- **Optimal (Macondo):** `13I SLINKER` (79)
- **Optimal (MAGPIE):** `G8 KERN(E)` (19, lv `ILS`)
- **Coaching:** MAGPIE evaluates 13I SLINKER* at zero because it ended with an asterisk as an unchallenged phony that remained on the board, whereas Macondo scores it at face value.

<details>
<summary>Boards on Turn 7 — Macondo: <code>13I SLINKER</code> (79) | MAGPIE: <code>G8 KERN(E)</code> (19) | Rack: <code>EIKLNRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

**Macondo Optimal:** `13I SLINKER` (79)

![Turn 7 Board (Macondo): 13I SLINKER](./boards/turn-07-13I-SLINKER.svg)

**MAGPIE Optimal:** `G8 KERN(E)` (19)

![Turn 7 Board (MAGPIE): G8 KERN(E)](./boards/turn-07-G8-KERNE.svg)

</details>

### Turn 8 (`EOOPRWY` — Middle, Bag: 19 | Clock: 11:38)

- **Played:** `13B YOW` (23, lv `EOPR`) — Macondo: 🟡 Small (0.0%, -9.2 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `13F OW` (20, lv `EOPRY`)
- **Optimal (MAGPIE):** `13B YOW` (23, lv `EOPR`)
- **Coaching:** Macondo flags 13B YOW as a small mistake relative to 13F OW, while MAGPIE considers 13B YOW optimal.

<details>
<summary>Boards on Turn 8 — Macondo: <code>13F OW</code> (20) | MAGPIE: <code>13B YOW</code> (23) | Rack: <code>EOOPRWY</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

**Macondo Optimal:** `13F OW` (20)

![Turn 8 Board (Macondo): 13F OW](./boards/turn-08-13F-OW.svg)

**MAGPIE Optimal:** `13B YOW` (23)

![Turn 8 Board (MAGPIE): 13B YOW](./boards/turn-08-13B-YOW.svg)

</details>

### Turn 9 (`DEFNOPR` — Middle, Bag: 15 | Clock: 5:49)

- **Played:** `14A ROPED` (36, lv `FN`) — Macondo: 🟡 Small (0.6%, +1.6 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `14A FOP` (30, lv `DENR`)
- **Optimal (MAGPIE):** `14A PERNOD` (44, lv `F`)
- **Coaching:** MAGPIE rates 14A ROPED as optimal, whereas Macondo prefers 14A FOP for a better leave.

<details>
<summary>Boards on Turn 9 — Macondo: <code>14A FOP</code> (30) | MAGPIE: <code>14A PERNOD</code> (44) | Rack: <code>DEFNOPR</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `14A FOP` (30)

![Turn 9 Board (Macondo): 14A FOP](./boards/turn-09-14A-FOP.svg)

**MAGPIE Optimal:** `14A PERNOD` (44)

![Turn 9 Board (MAGPIE): 14A PERNOD](./boards/turn-09-14A-PERNOD.svg)

</details>

### Turn 10 (`EFGNUUV` — EarlyPE, Bag: 5 | Clock: 4:03)

- **Played:** `F9 EF` (27, lv `GNUUV`) — Macondo: 🟡 Small (0.3%, -4.2 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `L11 FU(N)` (17, lv `EGNUV`)
- **Optimal (MAGPIE):** `10E (O)VEN` (28, lv `FGUU`)
- **Coaching:** MAGPIE finds 10E (O)VEN optimal, while Macondo assesses the played F9 EF as a small inaccuracy.

<details>
<summary>Boards on Turn 10 — Macondo: <code>L11 FU(N)</code> (17) | MAGPIE: <code>10E (O)VEN</code> (28) | Rack: <code>EFGNUUV</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `L11 FU(N)` (17)

![Turn 10 Board (Macondo): L11 FU(N)](./boards/turn-10-L11-FUN.svg)

**MAGPIE Optimal:** `10E (O)VEN` (28)

![Turn 10 Board (MAGPIE): 10E (O)VEN](./boards/turn-10-10E-OVEN.svg)

</details>

### Turn 11 (`AGNTUUV` — PEG, Bag: 1)

- **Played:** `8A VAUN(T)` (27, lv `GTU`) — ✅ Optimal
- **Optimal (Macondo):** `8A VAUN(T)` (27, lv `GTU`)
- **Optimal (MAGPIE):** `I9 UT` (7, lv `AGNUV`)
- **Coaching:** Both engines agree that 8A VAUN(T) is optimal during the pre-endgame phase.

<details>
<summary>Boards on Turn 11 — Macondo: <code>8A VAUN(T)</code> (27) | MAGPIE: <code>I9 UT</code> (7) | Rack: <code>AGNTUUV</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `8A VAUN(T)` (27)

![Turn 11 Board (Macondo): 8A VAUN(T)](./boards/turn-11-8A-VAUNT.svg)

**MAGPIE Optimal:** `I9 UT` (7)

![Turn 11 Board (MAGPIE): I9 UT](./boards/turn-11-I9-UT.svg)

</details>

### Turn 12 (`GITU` — Endgame, Bag: 0 | Clock: ⏱️ 0:48)

- **Played:** `L11 TU(N)G` (12, lv `I`) — Macondo: 🟡 Small (+2 pts) | MAGPIE: 🟡 Suboptimal (+2 pts, -2.0 eq)
- **Optimal:** `G8 GIT` (18, lv `U`)
- **Coaching:** Both engines agree that L11 TU(N)G is suboptimal by two points compared to G8 GIT in the endgame.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>G8 GIT</code> (18) | Rack: <code>GITU</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: G8 GIT](./boards/turn-12-G8-GIT.svg)

</details>
