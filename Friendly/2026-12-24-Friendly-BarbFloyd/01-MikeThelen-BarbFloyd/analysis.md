# Scrabble Game Analysis: Mike Thelen vs. Barb Floyd

- **Final Score:** Mike Thelen 346 – Barb Floyd 294
- **Lexicon:** `CSW24`
- **Individual Engine Reports:** [Macondo (`v1.0.2-10-gdefa396b`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 15 | 4 | 2.9% | 6/2/3 | 5.20 | 1525 | 1 |
| MAGPIE | MikeThelen | 15 | 5 | 3.0% | 2/2/3 | 4.40 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | Early (86) | `AIILLMR` | `8D MAILL` (20, lv `IR`) | ✅ Optimal | ✅ Optimal |
| 2 | Early (77) | `EEIORRT` | `10C TOR(T)IERE` (60) | 🟠 Medium: `H8 (L)OITERER` (77, 5.6%) | 🟠 Medium: `H8 (L)OITERER` (77, 5.1%) |
| 3 | Early (68) | `AFKNOOS` | `11J FANK` (27, lv `OOS`) | 🟡 Small: `C10 (T)OOK` (21, 0.4%) | 🟡 Small: `C10 (T)OOK` (21, 1.2%) |
| 4 | Early (61) | `DOOOOSS` | `D4 SODO(M)` (16, lv `OOS`) | 🟡 Small: `12D (D)OODOO` (9, 2.6%) | 🟡 Small: `12D (D)OODOO` (9, 2.4%) |
| 5 | Early (55) | `HLNOOSU` | `E10 (R)HO` (25, lv `LNOSU`) | 🟡 Small: `M11 (KI)LO` (16, 0.9%) | 🟡 Suboptimal: `M11 (KI)LO` (16, 0.3%) |
| 6 | Early (50) | `LNORSUV` | `B2 LUV` (22, lv `NORS`) | ❌ Large: `13I VULNS` (47, 8.4%) | ❌ Large: `13I VULNS` (47, 10.5%) |
| 7 | Middle (44) | `EMNNORS` | `13J NEMN` (37, lv `ORS`) | 🟡 Small: `13I MONER` (43, 1.3%) | ✅ Optimal |
| 8 | Middle (35) | `AAOORST` | `G13 TAO` (11, lv `AORS`) | 🟡 Small: `14H (R)OO` (9, 0.5%) | ✅ Optimal |
| 9 | Middle (30) | `AEEGORS` | `H2 AEROGE(L)` (9, lv `S`) | ❌ Large: `14L EGO` (23, 11.3%) | ❌ Large: `14L EGO` (23, 12.4%) |
| 10 | Middle (20) | `EEHNORS` | `F2 ORE` (18, lv `EHNS`) | 🟠 Medium: `14M EH` (18, 5.8%) | ❌ Large: `I1 HONER` (24, 8.2%) |
| 11 | Middle (14) | `CDEHNNS` | `9J DENCH` (21, lv `NS`) | ✅ Optimal | 🟡 Suboptimal: `7H (E)ND` (5, 0.3%) |
| 12 | EarlyPE (7) | `?DEIJNS` | `L6 JIN(N)` (12, lv `?DES`) | 🟡 Small: `7L NID` (12, 0.5%) | 🟠 Medium: `7K JeED` (19, 3.8%) |
| 13 | EarlyPE (2) | `??DEOSY` | `7C Y(O)` (9, lv `??DEOS`) | ✅ Optimal | ✅ Optimal (`I5 YO`, 14) |
| 14 | Endgame (0) | `??DEOQS` | `I5 DOES` (24, lv `??Q`) | ❌ Large: `N2 SQuEg` (38, +20 pts) | 🟡 Suboptimal: `N2 SQuEg` (38, +20 pts) |
| 15 | Endgame (0) | `??Q` | `14M suQ` (27) | ✅ Optimal | ✅ Optimal |

---

## High-Level Summary

Mike Thelen defeated Barb Floyd 346 to 294 in a 15-turn game adjudicated under the CSW24 lexicon. Both engines highlight multiple costly inaccuracies, with Macondo recording a 5.20 mistake index and MAGPIE a 4.40 mistake index, reflecting several medium and large tactical errors. The game was largely shaped by missed scoring opportunities in the midgame and endgame transition, alongside imperfect rack management.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-scoring developmental plays and board control over defensive stagnation; playing low-scoring dumps like 8D MAILL or B2 LUV unnecessarily surrenders substantial equity.
2. Monitor tile distributions closely in the pre-endgame phase to avoid dumping power tiles like the Q incorrectly or failing to convert leaves into optimal endgames.
3. Eliminate large tactical swings by thoroughly evaluating board openings, as seen in costly errors like playing 10C TOR(T)IERE instead of H8 (L)OITERER and H2 AEROGE(L) instead of 14L EGO.

## Clock & Time-Trouble Review

No clock times were recorded in the game data, preventing analysis of time management or time-trouble mistakes.

## Turn-by-Turn Coaching Notes

### Turn 1 (`AIILLMR` — Early, Bag: 86)

- **Played:** `8D MAILL` (20, lv `IR`) — ✅ Optimal
- **Optimal:** `8D MAILL` (20, lv `IR`)
- **Coaching:** Both engines agree that 8D MAILL is optimal for 20 points, retaining an IR leave.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>8D MAILL</code> (20) | Rack: <code>AIILLMR</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 8D MAILL](./boards/turn-01-8D-MAILL.svg)

</details>

### Turn 2 (`EEIORRT` — Early, Bag: 77)

- **Played:** `10C TOR(T)IERE` (60) — Macondo: 🟠 Medium (5.6%, -15.6 eq) | MAGPIE: 🟠 Medium (5.1%, -14.1 eq)
- **Optimal:** `H8 (L)OITERER` (77)
- **Coaching:** Both engines penalize 10C TOR(T)IERE as a medium mistake, noting that H8 (L)OITERER yields 77 points and a better transition.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>H8 (L)OITERER</code> (77) | Rack: <code>EEIORRT</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: H8 (L)OITERER](./boards/turn-02-H8-LOITERER.svg)

</details>

### Turn 3 (`AFKNOOS` — Early, Bag: 68)

- **Played:** `11J FANK` (27, lv `OOS`) — Macondo: 🟡 Small (0.4%, -1.6 eq) | MAGPIE: 🟡 Small (1.2%, -4.0 eq)
- **Optimal:** `C10 (T)OOK` (21, lv `AFNS`)
- **Coaching:** Both engines categorize 11J FANK for 27 points as a small inaccuracy, preferring C10 (T)OOK for a safer leave.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>C10 (T)OOK</code> (21) | Rack: <code>AFKNOOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: C10 (T)OOK](./boards/turn-03-C10-TOOK.svg)

</details>

### Turn 4 (`DOOOOSS` — Early, Bag: 61)

- **Played:** `D4 SODO(M)` (16, lv `OOS`) — Macondo: 🟡 Small (2.6%, -6.3 eq) | MAGPIE: 🟡 Small (2.4%, -6.7 eq)
- **Optimal:** `12D (D)OODOO` (9, lv `SS`)
- **Coaching:** Both engines evaluate D4 SODO(M) for 16 points as a small mistake, with 12D (D)OODOO preferred to manage the double-S.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>12D (D)OODOO</code> (9) | Rack: <code>DOOOOSS</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: 12D (D)OODOO](./boards/turn-04-12D-DOODOO.svg)

</details>

### Turn 5 (`HLNOOSU` — Early, Bag: 55)

- **Played:** `E10 (R)HO` (25, lv `LNOSU`) — Macondo: 🟡 Small (0.9%, -3.7 eq) | MAGPIE: 🟡 Suboptimal (0.3%, -1.2 eq)
- **Optimal:** `M11 (KI)LO` (16, lv `HNOSU`)
- **Coaching:** Both engines validate E10 (R)HO for 25 points as an optimal or near-optimal move with minor leave divergence.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>M11 (KI)LO</code> (16) | Rack: <code>HLNOOSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: M11 (KI)LO](./boards/turn-05-M11-KILO.svg)

</details>

### Turn 6 (`LNORSUV` — Early, Bag: 50)

- **Played:** `B2 LUV` (22, lv `NORS`) — Macondo: ❌ Large (8.4%, -22.1 eq) | MAGPIE: ❌ Large (10.5%, -30.6 eq)
- **Optimal:** `13I VULNS` (47, lv `OR`)
- **Coaching:** Both engines flag B2 LUV for 22 points as a large error, missing the much stronger 13I VULNS scoring 47 points.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>13I VULNS</code> (47) | Rack: <code>LNORSUV</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: 13I VULNS](./boards/turn-06-13I-VULNS.svg)

</details>

### Turn 7 (`EMNNORS` — Middle, Bag: 44)

- **Played:** `13J NEMN` (37, lv `ORS`) — Macondo: 🟡 Small (1.3%, -4.6 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `13I MONER` (43, lv `NS`)
- **Optimal (MAGPIE):** `13J NEMN` (37, lv `ORS`)
- **Coaching:** Macondo rates 13J NEMN for 37 points as a small error compared to 13I MONER, while MAGPIE ranks it as optimal.

<details>
<summary>Boards on Turn 7 — Macondo: <code>13I MONER</code> (43) | MAGPIE: <code>13J NEMN</code> (37) | Rack: <code>EMNNORS</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

**Macondo Optimal:** `13I MONER` (43)

![Turn 7 Board (Macondo): 13I MONER](./boards/turn-07-13I-MONER.svg)

**MAGPIE Optimal:** `13J NEMN` (37)

![Turn 7 Board (MAGPIE): 13J NEMN](./boards/turn-07-13J-NEMN.svg)

</details>

### Turn 8 (`AAOORST` — Middle, Bag: 35)

- **Played:** `G13 TAO` (11, lv `AORS`) — Macondo: 🟡 Small (0.5%, -1.7 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `14H (R)OO` (9, lv `AARST`)
- **Optimal (MAGPIE):** `G13 TAO` (11, lv `AORS`)
- **Coaching:** Macondo views G13 TAO for 11 points as a small inaccuracy compared to 14H (R)OO, while MAGPIE considers it optimal.

<details>
<summary>Boards on Turn 8 — Macondo: <code>14H (R)OO</code> (9) | MAGPIE: <code>G13 TAO</code> (11) | Rack: <code>AAOORST</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

**Macondo Optimal:** `14H (R)OO` (9)

![Turn 8 Board (Macondo): 14H (R)OO](./boards/turn-08-14H-ROO.svg)

**MAGPIE Optimal:** `G13 TAO` (11)

![Turn 8 Board (MAGPIE): G13 TAO](./boards/turn-08-G13-TAO.svg)

</details>

### Turn 9 (`AEEGORS` — Middle, Bag: 30)

- **Played:** `H2 AEROGE(L)` (9, lv `S`) — Macondo: ❌ Large (11.3%, -28.4 eq) | MAGPIE: ❌ Large (12.4%)
- **Optimal:** `14L EGO` (23, lv `AERS`)
- **Coaching:** Both engines agree that H2 AEROGE(L) for 9 points is a large mistake, missing 14L EGO which scores 23 points.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>14L EGO</code> (23) | Rack: <code>AEEGORS</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: 14L EGO](./boards/turn-09-14L-EGO.svg)

</details>

### Turn 10 (`EEHNORS` — Middle, Bag: 20)

- **Played:** `F2 ORE` (18, lv `EHNS`) — Macondo: 🟠 Medium (5.8%, -14.7 eq) | MAGPIE: ❌ Large (8.2%)
- **Optimal (Macondo):** `14M EH` (18, lv `ENORS`)
- **Optimal (MAGPIE):** `I1 HONER` (24, lv `ES`)
- **Coaching:** Macondo classifies F2 ORE for 18 points as a medium mistake, whereas MAGPIE rates it as a large mistake preferring I1 HONER for 24 points.

<details>
<summary>Boards on Turn 10 — Macondo: <code>14M EH</code> (18) | MAGPIE: <code>I1 HONER</code> (24) | Rack: <code>EEHNORS</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `14M EH` (18)

![Turn 10 Board (Macondo): 14M EH](./boards/turn-10-14M-EH.svg)

**MAGPIE Optimal:** `I1 HONER` (24)

![Turn 10 Board (MAGPIE): I1 HONER](./boards/turn-10-I1-HONER.svg)

</details>

### Turn 11 (`CDEHNNS` — Middle, Bag: 14)

- **Played:** `9J DENCH` (21, lv `NS`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.3%, -9.0 eq)
- **Optimal (Macondo):** `9J DENCH` (21, lv `NS`)
- **Optimal (MAGPIE):** `7H (E)ND` (5, lv `CEHNS`)
- **Coaching:** Macondo considers 9J DENCH for 21 points optimal, while MAGPIE grades it suboptimally in favor of 7H (E)ND.

<details>
<summary>Boards on Turn 11 — Macondo: <code>9J DENCH</code> (21) | MAGPIE: <code>7H (E)ND</code> (5) | Rack: <code>CDEHNNS</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `9J DENCH` (21)

![Turn 11 Board (Macondo): 9J DENCH](./boards/turn-11-9J-DENCH.svg)

**MAGPIE Optimal:** `7H (E)ND` (5)

![Turn 11 Board (MAGPIE): 7H (E)ND](./boards/turn-11-7H-END.svg)

</details>

### Turn 12 (`?DEIJNS` — EarlyPE, Bag: 7)

- **Played:** `L6 JIN(N)` (12, lv `?DES`) — Macondo: 🟡 Small (0.5%, +5.1 eq) | MAGPIE: 🟠 Medium (3.8%)
- **Optimal (Macondo):** `7L NID` (12, lv `?EJS`)
- **Optimal (MAGPIE):** `7K JeED` (19, lv `INS`)
- **Coaching:** Macondo evaluates L6 JIN(N) for 12 points as a small inaccuracy, while MAGPIE flags it as a medium mistake preferring 7K JeED.

<details>
<summary>Boards on Turn 12 — Macondo: <code>7L NID</code> (12) | MAGPIE: <code>7K JeED</code> (19) | Rack: <code>?DEIJNS</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

**Macondo Optimal:** `7L NID` (12)

![Turn 12 Board (Macondo): 7L NID](./boards/turn-12-7L-NID.svg)

**MAGPIE Optimal:** `7K JeED` (19)

![Turn 12 Board (MAGPIE): 7K JeED](./boards/turn-12-7K-JeED.svg)

</details>

### Turn 13 (`??DEOSY` — EarlyPE, Bag: 2)

- **Played:** `7C Y(O)` (9, lv `??DEOS`) — ✅ Optimal
- **Optimal (Macondo):** `7C Y(O)` (9, lv `??DEOS`)
- **Optimal (MAGPIE):** `I5 YO` (14, lv `??DES`)
- **Coaching:** Macondo scores 7C Y(O) for 9 points as optimal, and MAGPIE matches the assessment while noting alternative placement options.

<details>
<summary>Boards on Turn 13 — Macondo: <code>7C Y(O)</code> (9) | MAGPIE: <code>I5 YO</code> (14) | Rack: <code>??DEOSY</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

**Macondo Optimal:** `7C Y(O)` (9)

![Turn 13 Board (Macondo): 7C Y(O)](./boards/turn-13-7C-YO.svg)

**MAGPIE Optimal:** `I5 YO` (14)

![Turn 13 Board (MAGPIE): I5 YO](./boards/turn-13-I5-YO.svg)

</details>

### Turn 14 (`??DEOQS` — Endgame, Bag: 0)

- **Played:** `I5 DOES` (24, lv `??Q`) — Macondo: ❌ Large (+20 pts) | MAGPIE: 🟡 Suboptimal (+20 pts, -20.0 eq)
- **Optimal:** `N2 SQuEg` (38, lv `DO`)
- **Coaching:** Both engines mark I5 DOES for 24 points as suboptimal, missing the superior N2 SQuEg conversion.

<details>
<summary>Board on Turn 14 — Optimal (Macondo & MAGPIE): <code>N2 SQuEg</code> (38) | Rack: <code>??DEOQS</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

![Turn 14 Board: N2 SQuEg](./boards/turn-14-N2-SQuEg.svg)

</details>

### Turn 15 (`??Q` — Endgame, Bag: 0)

- **Played:** `14M suQ` (27) — ✅ Optimal
- **Optimal:** `14M suQ` (27)
- **Coaching:** Both engines confirm 14M suQ for 27 points as the optimal endgame play to clear the rack.

<details>
<summary>Board on Turn 15 — Optimal (Macondo & MAGPIE): <code>14M suQ</code> (27) | Rack: <code>??Q</code></summary>

[Shareable position (no moves shown)](./boards/turn-15-position.svg)

![Turn 15 Board: 14M suQ](./boards/turn-15-14M-suQ.svg)

</details>
