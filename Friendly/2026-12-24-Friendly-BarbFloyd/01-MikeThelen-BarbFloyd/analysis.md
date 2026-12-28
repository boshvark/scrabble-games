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

Mike Thelen defeated Barb Floyd 346–294, but both engines flagged several costly inaccuracies across the middle and endgame phases. Macondo assessed a Mistake Index of 5.20 (1525 estimated ELO) with 6 small, 2 medium, and 3 large errors, while MAGPIE assessed a 4.40 Mistake Index with 2 small, 2 medium, and 3 large errors. Strategic breakdowns were driven by suboptimal tile turnover, sacrificing high-scoring mainlines to retain redundant consonants, and missing an endgame bingo with N2 SQuEg. Despite these mistakes, early board control and favorable bag draws allowed Thelen to maintain the lead throughout.

## Key Mistake Patterns & Top Takeaways

1. Prioritize tile turnover and raw scoring over keeping defensive leaves when high-scoring mainlines are available, as seen on Turn 6 where 13I VULNS outscored B2 LUV by 25 points.
2. Avoid partial rack dumps that open dangerous triple-word lanes without compensation; Turn 9's H2 AEROGE(L) opened H1 to opponent bingos while skipping the 23-point 14L EGO.
3. Maintain strict endgame tracking of heavy tiles and blanks to spot out-bingos or high-scoring plays like N2 SQuEg rather than leaving the Q stranded.

## Clock & Time-Trouble Review

No clock remaining times were recorded in the game data. Consequently, it is not possible to evaluate whether specific inaccuracies occurred under time pressure or during severe time trouble. Players should ensure time tracking is enabled in future logs for comprehensive clock management analysis.

## Turn-by-Turn Coaching Notes

### Turn 1 (`AIILLMR` — Early, Bag: 86)

- **Played:** `8D MAILL` (20, lv `IR`) — ✅ Optimal
- **Optimal:** `8D MAILL` (20, lv `IR`)
- **Coaching:** 8D MAILL is the optimal opening play, balancing 20 immediate points with a clean IR leave.

<details>
<summary>Board on Turn 1 — Optimal (Played): <code>8D MAILL</code> (20) | Rack: <code>AIILLMR</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 8D MAILL](./boards/turn-01-8D-MAILL.svg)

</details>

### Turn 2 (`EEIORRT` — Early, Bag: 77)

- **Played:** `10C TOR(T)IERE` (60) — Macondo: 🟠 Medium (5.6%, -15.6 eq) | MAGPIE: 🟠 Medium (5.1%, -14.1 eq)
- **Optimal:** `H8 (L)OITERER` (77)
- **Coaching:** Playing 10C TOR(T)IERE surrenders 17 immediate points compared to H8 (L)OITERER. Although H8 (L)OITERER claims the H15 triple-word score lane and slightly elevates opponent counterplay, the raw score gain far outweighs the minor defensive exposure.

| 2-Ply Sim Metric | Played: `10C TOR(T)IERE` | Optimal: `H8 (L)OITERER` | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 60 | 77 | -17 |
| **Static Leave Value** | +0.0 | +0.0 | +0.0 |
| **Opp Next Turn (Bingo %)** | 34.4 (17.4%) | 37.1 (22.6%) | +2.7 pts (-5.2% bingo) |
| **Your Next Turn (Bingo %)** | 40.6 (17.7%) | 40.4 (21.0%) | +0.2 pts (-3.4% bingo) |
| **2-Ply Win % / Equity** | 71.2% / +65.5 | 76.3% / +79.8 | -5.1% / -14.3 |

<details>
<summary>Boards on Turn 2 — Played (Medium): <code>10C TOR(T)IERE</code> (60) | Optimal (Macondo & MAGPIE): <code>H8 (L)OITERER</code> (77) | Rack: <code>EEIORRT</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Played (Medium):** `10C TOR(T)IERE` (60)

![Turn 2 Board (Played (Medium)): 10C TOR(T)IERE](./boards/turn-02-played-10C-TORTIERE.svg)

**Optimal (Macondo & MAGPIE):** `H8 (L)OITERER` (77)

![Turn 2 Board (Optimal (Macondo & MAGPIE)): H8 (L)OITERER](./boards/turn-02-H8-LOITERER.svg)

</details>

### Turn 3 (`AFKNOOS` — Early, Bag: 68)

- **Played:** `11J FANK` (27, lv `OOS`) — Macondo: 🟡 Small (0.4%, -1.6 eq) | MAGPIE: 🟡 Small (1.2%, -4.0 eq)
- **Optimal:** `C10 (T)OOK` (21, lv `AFNS`)
- **Coaching:** 11J FANK takes 6 additional points but leaves a clunky OOS rack, whereas C10 (T)OOK holds the superior AFNS leave. Retaining AFNS yields significantly higher leave value and improves ply-2 bingo production.

| 2-Ply Sim Metric | Played: `11J FANK` (`OOS`) | Optimal: `C10 (T)OOK` (`AFNS`) | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 27 | 21 | +6 |
| **Static Leave Value** | +1.9 | +8.1 | -6.2 |
| **Opp Next Turn (Bingo %)** | 40.4 (19.3%) | 35.3 (18.5%) | -5.0 pts (+0.8% bingo) |
| **Your Next Turn (Bingo %)** | 40.9 (19.5%) | 41.8 (20.5%) | -0.8 pts (-0.9% bingo) |
| **2-Ply Win % / Equity** | 78.6% / +30.4 | 78.8% / +31.3 | -0.1% / -0.9 |

<details>
<summary>Boards on Turn 3 — Played (Small): <code>11J FANK</code> (27) | Optimal (Macondo & MAGPIE): <code>C10 (T)OOK</code> (21) | Rack: <code>AFKNOOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

**Played (Small):** `11J FANK` (27)

![Turn 3 Board (Played (Small)): 11J FANK](./boards/turn-03-played-11J-FANK.svg)

**Optimal (Macondo & MAGPIE):** `C10 (T)OOK` (21)

![Turn 3 Board (Optimal (Macondo & MAGPIE)): C10 (T)OOK](./boards/turn-03-C10-TOOK.svg)

</details>

### Turn 4 (`DOOOOSS` — Early, Bag: 61)

- **Played:** `D4 SODO(M)` (16, lv `OOS`) — Macondo: 🟡 Small (2.6%, -6.3 eq) | MAGPIE: 🟡 Small (2.4%, -6.7 eq)
- **Optimal:** `12D (D)OODOO` (9, lv `SS`)
- **Coaching:** D4 SODO(M) grabs 16 points but leaves OOS and exposes a vowel next to the E5 double-word square. In contrast, 12D (D)OODOO unloads four vowels to keep an SS leave (+9.98 leave value), elevating ply-2 bingo equity to 24.9% while suppressing opponent scoring.

| 2-Ply Sim Metric | Played: `D4 SODO(M)` (`OOS`) | Optimal: `12D (D)OODOO` (`SS`) | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 16 | 9 | +7 |
| **Static Leave Value** | +1.9 | +10.0 | -8.1 |
| **Opp Next Turn (Bingo %)** | 46.7 (18.4%) | 43.1 (13.3%) | -3.6 pts (+5.1% bingo) |
| **Your Next Turn (Bingo %)** | 41.2 (18.9%) | 47.7 (25.4%) | -6.5 pts (-6.4% bingo) |
| **2-Ply Win % / Equity** | 73.8% / +14.7 | 75.3% / +18.1 | -1.5% / -3.4 |

<details>
<summary>Boards on Turn 4 — Played (Small): <code>D4 SODO(M)</code> (16) | Optimal (Macondo & MAGPIE): <code>12D (D)OODOO</code> (9) | Rack: <code>DOOOOSS</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Played (Small):** `D4 SODO(M)` (16)

![Turn 4 Board (Played (Small)): D4 SODO(M)](./boards/turn-04-played-D4-SODOM.svg)

**Optimal (Macondo & MAGPIE):** `12D (D)OODOO` (9)

![Turn 4 Board (Optimal (Macondo & MAGPIE)): 12D (D)OODOO](./boards/turn-04-12D-DOODOO.svg)

</details>

### Turn 5 (`HLNOOSU` — Early, Bag: 55)

- **Played:** `E10 (R)HO` (25, lv `LNOSU`) — Macondo: 🟡 Small (0.9%, -3.7 eq) | MAGPIE: 🟡 Suboptimal (0.3%, -1.2 eq)
- **Optimal:** `M11 (KI)LO` (16, lv `HNOSU`)
- **Coaching:** E10 (R)HO takes 25 points but leaves LNOSU, whereas M11 (KI)LO holds HNOSU while exposing a vowel at N14. M11 (KI)LO provides higher ply-2 mean scoring and superior rack balance despite giving up 9 immediate points.

| 2-Ply Sim Metric | Played: `E10 (R)HO` (`LNOSU`) | Optimal: `M11 (KI)LO` (`HNOSU`) | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 25 | 16 | +9 |
| **Static Leave Value** | +7.6 | +9.1 | -1.5 |
| **Opp Next Turn (Bingo %)** | 44.4 (15.3%) | 41.2 (17.7%) | -3.2 pts (-2.4% bingo) |
| **Your Next Turn (Bingo %)** | 46.6 (35.4%) | 55.8 (32.8%) | -9.2 pts (+2.6% bingo) |
| **2-Ply Win % / Equity** | 75.6% / +28.1 | 76.1% / +29.9 | -0.5% / -1.8 |

<details>
<summary>Boards on Turn 5 — Played (Small): <code>E10 (R)HO</code> (25) | Optimal (Macondo & MAGPIE): <code>M11 (KI)LO</code> (16) | Rack: <code>HLNOOSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

**Played (Small):** `E10 (R)HO` (25)

![Turn 5 Board (Played (Small)): E10 (R)HO](./boards/turn-05-played-E10-RHO.svg)

**Optimal (Macondo & MAGPIE):** `M11 (KI)LO` (16)

![Turn 5 Board (Optimal (Macondo & MAGPIE)): M11 (KI)LO](./boards/turn-05-M11-KILO.svg)

</details>

### Turn 6 (`LNORSUV` — Early, Bag: 50)

- **Played:** `B2 LUV` (22, lv `NORS`) — Macondo: ❌ Large (8.4%, -22.1 eq) | MAGPIE: ❌ Large (10.5%, -30.6 eq)
- **Optimal:** `13I VULNS` (47, lv `OR`)
- **Coaching:** B2 LUV represents a major strategic error, sacrificing 25 immediate points to preserve NORS. The optimal 13I VULNS cashes 47 points while holding OR, limiting opponent counterplay (mean opponent score 36.7 vs 47.4) and generating far greater overall equity.

| 2-Ply Sim Metric | Played: `B2 LUV` (`NORS`) | Optimal: `13I VULNS` (`OR`) | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 22 | 47 | -25 |
| **Static Leave Value** | +12.9 | +0.9 | +12.0 |
| **Opp Next Turn (Bingo %)** | 47.4 (17.0%) | 36.7 (15.5%) | -10.7 pts (+1.5% bingo) |
| **Your Next Turn (Bingo %)** | 53.6 (41.3%) | 42.8 (19.1%) | +10.8 pts (+22.2% bingo) |
| **2-Ply Win % / Equity** | 77.7% / +30.3 | 85.2% / +51.4 | -7.5% / -21.1 |

<details>
<summary>Boards on Turn 6 — Played (Large): <code>B2 LUV</code> (22) | Optimal (Macondo & MAGPIE): <code>13I VULNS</code> (47) | Rack: <code>LNORSUV</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

**Played (Large):** `B2 LUV` (22)

![Turn 6 Board (Played (Large)): B2 LUV](./boards/turn-06-played-B2-LUV.svg)

**Optimal (Macondo & MAGPIE):** `13I VULNS` (47)

![Turn 6 Board (Optimal (Macondo & MAGPIE)): 13I VULNS](./boards/turn-06-13I-VULNS.svg)

</details>

### Turn 7 (`EMNNORS` — Middle, Bag: 44)

- **Played:** `13J NEMN` (37, lv `ORS`) — Macondo: 🟡 Small (1.3%, -4.6 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `13I MONER` (43, lv `NS`)
- **Optimal (MAGPIE):** `13J NEMN` (37, lv `ORS`)
- **Coaching:** Macondo prefers 13I MONER for 6 extra points and an NS leave, while MAGPIE rates the played 13J NEMN as optimal due to its strong ORS leave (+12.3 leave value) promoting 37.3% ply-2 bingo odds.

| 2-Ply Sim Metric | Played: `13J NEMN` (`ORS`) | Macondo Opt: `13I MONER` (`NS`) | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 37 | 43 | -6 |
| **Static Leave Value** | +12.3 | +9.7 | +2.6 |
| **Opp Next Turn (Bingo %)** | 36.0 (16.7%) | 40.5 (17.7%) | +4.5 pts (-1.1% bingo) |
| **Your Next Turn (Bingo %)** | 51.7 (37.3%) | 54.0 (32.5%) | -2.2 pts (+4.9% bingo) |
| **2-Ply Win % / Equity** | 80.4% / +54.9 | 81.3% / +58.0 | -1.0% / -3.1 |

<details>
<summary>Boards on Turn 7 — Played (Small): <code>13J NEMN</code> (37) | Macondo Optimal: <code>13I MONER</code> (43) | Rack: <code>EMNNORS</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

**Played (Small):** `13J NEMN` (37)

![Turn 7 Board (Played (Small)): 13J NEMN](./boards/turn-07-played-13J-NEMN.svg)

**Macondo Optimal:** `13I MONER` (43)

![Turn 7 Board (Macondo Optimal): 13I MONER](./boards/turn-07-13I-MONER.svg)

</details>

### Turn 8 (`AAOORST` — Middle, Bag: 35)

- **Played:** `G13 TAO` (11, lv `AORS`) — Macondo: 🟡 Small (0.5%, -1.7 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `14H (R)OO` (9, lv `AARST`)
- **Optimal (MAGPIE):** `G13 TAO` (11, lv `AORS`)
- **Coaching:** Macondo favors 14H (R)OO to dump double-O and keep AARST (+15.09 leave value) for a 51.8% ply-2 bingo rate, whereas MAGPIE agrees with G13 TAO for immediate score and balanced AORS equity.

| 2-Ply Sim Metric | Played: `G13 TAO` (`AORS`) | Macondo Opt: `14H (R)OO` (`AARST`) | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 11 | 9 | +2 |
| **Static Leave Value** | +13.2 | +15.1 | -1.9 |
| **Opp Next Turn (Bingo %)** | 32.4 (10.7%) | 35.3 (14.2%) | +2.9 pts (-3.5% bingo) |
| **Your Next Turn (Bingo %)** | 45.9 (34.1%) | 53.4 (51.8%) | -7.6 pts (-17.7% bingo) |
| **2-Ply Win % / Equity** | 77.0% / +25.7 | 78.1% / +28.0 | -1.1% / -2.3 |

<details>
<summary>Boards on Turn 8 — Played (Small): <code>G13 TAO</code> (11) | Macondo Optimal: <code>14H (R)OO</code> (9) | Rack: <code>AAOORST</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

**Played (Small):** `G13 TAO` (11)

![Turn 8 Board (Played (Small)): G13 TAO](./boards/turn-08-played-G13-TAO.svg)

**Macondo Optimal:** `14H (R)OO` (9)

![Turn 8 Board (Macondo Optimal): 14H (R)OO](./boards/turn-08-14H-ROO.svg)

</details>

### Turn 9 (`AEEGORS` — Middle, Bag: 30)

- **Played:** `H2 AEROGE(L)` (9, lv `S`) — Macondo: ❌ Large (11.3%, -28.4 eq) | MAGPIE: ❌ Large (12.4%)
- **Optimal:** `14L EGO` (23, lv `AERS`)
- **Coaching:** H2 AEROGE(L) scores only 9 points while exposing the H1 triple-word lane, allowing opponent bingo rates to reach 22.0%. 14L EGO was vastly superior, scoring 23 points and holding AERS (+21.05 leave value) to boost future bingo equity to 46.1%.

| 2-Ply Sim Metric | Played: `H2 AEROGE(L)` (`S`) | Optimal: `14L EGO` (`AERS`) | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 9 | 23 | -14 |
| **Static Leave Value** | +9.2 | +21.1 | -11.9 |
| **Opp Next Turn (Bingo %)** | 40.5 (21.4%) | 32.5 (11.6%) | -8.0 pts (+9.8% bingo) |
| **Your Next Turn (Bingo %)** | 48.4 (28.9%) | 53.3 (45.7%) | -4.9 pts (-16.9% bingo) |
| **2-Ply Win % / Equity** | 76.7% / +19.6 | 86.1% / +45.4 | -9.4% / -25.9 |

<details>
<summary>Boards on Turn 9 — Played (Large): <code>H2 AEROGE(L)</code> (9) | Optimal (Macondo & MAGPIE): <code>14L EGO</code> (23) | Rack: <code>AEEGORS</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Played (Large):** `H2 AEROGE(L)` (9)

![Turn 9 Board (Played (Large)): H2 AEROGE(L)](./boards/turn-09-played-H2-AEROGEL.svg)

**Optimal (Macondo & MAGPIE):** `14L EGO` (23)

![Turn 9 Board (Optimal (Macondo & MAGPIE)): 14L EGO](./boards/turn-09-14L-EGO.svg)

</details>

### Turn 10 (`EEHNORS` — Middle, Bag: 20)

- **Played:** `F2 ORE` (18, lv `EHNS`) — Macondo: 🟠 Medium (5.8%, -14.7 eq) | MAGPIE: ❌ Large (8.2%)
- **Optimal (Macondo):** `14M EH` (18, lv `ENORS`)
- **Optimal (MAGPIE):** `I1 HONER` (24, lv `ES`)
- **Coaching:** F2 ORE leaves EHNS with limited bingo potential (23.5%), missing better strategic alternatives. Macondo prefers 14M EH for its ENORS leave (+21.97 leave value) yielding 55.1% bingo equity, while MAGPIE favors I1 HONER for 6 extra immediate points despite opening the H1 lane.

| 2-Ply Sim Metric | Played: `F2 ORE` (`EHNS`) | Macondo Opt: `14M EH` (`ENORS`) | MAGPIE Opt: `I1 HONER` (`ES`) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 18 | 18 | 24 |
| **Static Leave Value** | +15.5 | +22.0 | +12.8 |
| **Opp Next Turn (Bingo %)** | 32.2 (9.7%) | 36.0 (10.5%) | 31.3 (9.2%) |
| **Your Next Turn (Bingo %)** | 46.1 (23.8%) | 59.6 (55.7%) | 46.2 (22.9%) |
| **2-Ply Win % / Equity** | 80.4% / +31.3 | 83.6% / +39.6 | 84.3% / +38.2 |

<details>
<summary>Boards on Turn 10 — Played (Large): <code>F2 ORE</code> (18) | Macondo Optimal: <code>14M EH</code> (18) | MAGPIE Optimal: <code>I1 HONER</code> (24) | Rack: <code>EEHNORS</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Played (Large):** `F2 ORE` (18)

![Turn 10 Board (Played (Large)): F2 ORE](./boards/turn-10-played-F2-ORE.svg)

**Macondo Optimal:** `14M EH` (18)

![Turn 10 Board (Macondo Optimal): 14M EH](./boards/turn-10-14M-EH.svg)

**MAGPIE Optimal:** `I1 HONER` (24)

![Turn 10 Board (MAGPIE Optimal): I1 HONER](./boards/turn-10-I1-HONER.svg)

</details>

### Turn 11 (`CDEHNNS` — Middle, Bag: 14)

- **Played:** `9J DENCH` (21, lv `NS`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.3%, -9.0 eq)
- **Optimal (Macondo):** `9J DENCH` (21, lv `NS`)
- **Optimal (MAGPIE):** `7H (E)ND` (5, lv `CEHNS`)
- **Coaching:** Macondo considers 9J DENCH optimal for scoring 21 points while shedding heavy consonants, whereas MAGPIE slightly prefers 7H (E)ND for a 5-point score to preserve CEHNS (+22.0 leave value) and maximize next-turn bingo potential.

| 2-Ply Sim Metric | Played: `9J DENCH` (`NS`) | MAGPIE Opt: `7H (E)ND` (`CEHNS`) | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 21 | 5 | +16 |
| **Static Leave Value** | +9.7 | +22.0 | -12.3 |
| **Opp Next Turn (Bingo %)** | 30.2 (9.9%) | 26.4 (6.5%) | -3.8 pts (+3.5% bingo) |
| **Your Next Turn (Bingo %)** | 40.1 (16.9%) | 60.7 (44.3%) | -20.5 pts (-27.3% bingo) |
| **2-Ply Win % / Equity** | 81.8% / +31.3 | 80.0% / +32.4 | +1.9% / -1.0 |

<details>
<summary>Boards on Turn 11 — Played (Suboptimal): <code>9J DENCH</code> (21) | MAGPIE Optimal: <code>7H (E)ND</code> (5) | Rack: <code>CDEHNNS</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Played (Suboptimal):** `9J DENCH` (21)

![Turn 11 Board (Played (Suboptimal)): 9J DENCH](./boards/turn-11-played-9J-DENCH.svg)

**MAGPIE Optimal:** `7H (E)ND` (5)

![Turn 11 Board (MAGPIE Optimal): 7H (E)ND](./boards/turn-11-7H-END.svg)

</details>

### Turn 12 (`?DEIJNS` — EarlyPE, Bag: 7)

- **Played:** `L6 JIN(N)` (12, lv `?DES`) — Macondo: 🟡 Small (0.5%, +5.1 eq) | MAGPIE: 🟠 Medium (3.8%)
- **Optimal (Macondo):** `7L NID` (12, lv `?EJS`)
- **Optimal (MAGPIE):** `7K JeED` (19, lv `INS`)
- **Coaching:** L6 JIN(N) holds a strong ?DES leave (+40.31 leave value), though engines diverge on the best line. Macondo prefers 7L NID to retain ?EJS for maximum win percentage, while MAGPIE advocates 7K JeED to cash the J for 19 points using a blank.

| 2-Ply Sim Metric | Played: `L6 JIN(N)` (`?DES`) | Macondo Opt: `7L NID` (`?EJS`) | MAGPIE Opt: `7K JeED` (`INS`) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 12 | 12 | 19 |
| **Static Leave Value** | +40.3 | +35.2 | +13.5 |
| **Opp Next Turn (Bingo %)** | 27.1 (3.0%) | 23.8 (1.0%) | 23.6 (0.0%) |
| **Your Next Turn (Bingo %)** | 51.8 (33.0%) | 38.3 (7.0%) | 30.7 (2.0%) |
| **2-Ply Win % / Equity** | 95.8% / +35.2 | 96.0% / +21.2 | 96.9% / -0.9 |

<details>
<summary>Boards on Turn 12 — Played (Medium): <code>L6 JIN(N)</code> (12) | Macondo Optimal: <code>7L NID</code> (12) | MAGPIE Optimal: <code>7K JeED</code> (19) | Rack: <code>?DEIJNS</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

**Played (Medium):** `L6 JIN(N)` (12)

![Turn 12 Board (Played (Medium)): L6 JIN(N)](./boards/turn-12-played-L6-JINN.svg)

**Macondo Optimal:** `7L NID` (12)

![Turn 12 Board (Macondo Optimal): 7L NID](./boards/turn-12-7L-NID.svg)

**MAGPIE Optimal:** `7K JeED` (19)

![Turn 12 Board (MAGPIE Optimal): 7K JeED](./boards/turn-12-7K-JeED.svg)

</details>

### Turn 13 (`??DEOSY` — EarlyPE, Bag: 2)

- **Played:** `7C Y(O)` (9, lv `??DEOS`) — ✅ Optimal
- **Optimal (Macondo):** `7C Y(O)` (9, lv `??DEOS`)
- **Optimal (MAGPIE):** `I5 YO` (14, lv `??DES`)
- **Coaching:** 7C Y(O) is optimal under Macondo for preserving double blanks with ??DEOS to solidify win probability, while MAGPIE prefers I5 YO to gain 5 extra points while leaving ??DES.

<details>
<summary>Boards on Turn 13 — Played (Optimal): <code>7C Y(O)</code> (9) | MAGPIE Optimal: <code>I5 YO</code> (14) | Rack: <code>??DEOSY</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

**Played (Optimal):** `7C Y(O)` (9)

![Turn 13 Board (Played (Optimal)): 7C Y(O)](./boards/turn-13-played-7C-YO.svg)

**MAGPIE Optimal:** `I5 YO` (14)

![Turn 13 Board (MAGPIE Optimal): I5 YO](./boards/turn-13-I5-YO.svg)

</details>

### Turn 14 (`??DEOQS` — Endgame, Bag: 0)

- **Played:** `I5 DOES` (24, lv `??Q`) — Macondo: ❌ Large (+20 pts) | MAGPIE: 🟡 Suboptimal (+20 pts, -20.0 eq)
- **Optimal:** `N2 SQuEg` (38, lv `DO`)
- **Coaching:** I5 DOES is a costly endgame mistake that leaves the Q unplayed on a rack containing double blanks against an unseen rack of EIIRTW. Playing N2 SQuEg utilizes both blanks to score 38 points, disposes of the Q, and cleanly guarantees an out-bingo sequence.

<details>
<summary>Boards on Turn 14 — Played (Large): <code>I5 DOES</code> (24) | Optimal (Macondo & MAGPIE): <code>N2 SQuEg</code> (38) | Rack: <code>??DEOQS</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

**Played (Large):** `I5 DOES` (24)

![Turn 14 Board (Played (Large)): I5 DOES](./boards/turn-14-played-I5-DOES.svg)

**Optimal (Macondo & MAGPIE):** `N2 SQuEg` (38)

![Turn 14 Board (Optimal (Macondo & MAGPIE)): N2 SQuEg](./boards/turn-14-N2-SQuEg.svg)

</details>

### Turn 15 (`??Q` — Endgame, Bag: 0)

- **Played:** `14M suQ` (27) — ✅ Optimal
- **Optimal:** `14M suQ` (27)
- **Coaching:** 14M suQ cleanly plays off the Q for 27 points to complete the game victory.

<details>
<summary>Board on Turn 15 — Optimal (Played): <code>14M suQ</code> (27) | Rack: <code>??Q</code></summary>

[Shareable position (no moves shown)](./boards/turn-15-position.svg)

![Turn 15 Board: 14M suQ](./boards/turn-15-14M-suQ.svg)

</details>
