# Scrabble Game Analysis: Mike Thelen vs. Barb Floyd

- **Final Score:** Mike Thelen 379 – Barb Floyd 371
- **Lexicon:** `CSW24`
- **Individual Engine Reports:** [Macondo (`v1.0.2-10-gdefa396b`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 14 | 4 | 6.7% | 5/2/3 | 5.00 | 1550 | 3 |
| MAGPIE | MikeThelen | 14 | 3 | 8.0% | 3/5/3 | 6.10 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | Early (86) | `GILRTVV` | `8G VIRL` (14, lv `GTV`) | 🟡 Small: `(exch GLVV)` (0, 2.3%) | 🟡 Small: `(exch GLVV)` (0, 2.3%) |
| 2 | Early (79) | `BGLOOTV` | `K4 GLOB` (27, lv `OTV`) | ✅ Optimal (`K5 GOB`, 25) | ✅ Optimal |
| 3 | Early (73) | `ILORTVX` | `L3 VIOL` (32, lv `RTX`) | ✅ Optimal | ✅ Optimal |
| 4 | Early (66) | `BOQRSTX` | `H7 Q(I)` (11, lv `BORSTX`) | ✅ Optimal | 🟡 Small: `H7 B(I)RO` (12, 1.0%) |
| 5 | Early (63) | `?BORSTX` | `M4 (PRE)X` (21, lv `?BORST`) | ❌ Large: `12D BOSTRyX` (87, 14.8%) | ❌ Large: `12D BOSTRyX` (87, 16.5%) |
| 6 | Early (61) | `?BHORST` | `12F BORScHT` (80) | 🟡 Small: `12D BROTHaS` (85, 2.7%) | 🟠 Medium: `12D BROTHaS` (85, 5.2%) |
| 7 | Early (51) | `AEIIORU` | `11K EUOI` (20, lv `AIR`) | ✅ Optimal | ✅ Optimal |
| 8 | Middle (43) | `AAAEIKR` | `10N KA` (32, lv `AAEIR`) | 🟡 Small: `F9 AKE(B)IA` (24, 2.5%) | 🟠 Medium: `F9 AKE(B)IA` (24, 3.4%) |
| 9 | Middle (38) | `AAEEIIR` | `13B AERIE` (14, lv `AI`) | 🟠 Medium: `I14 AI` (9, 3.1%) | 🟠 Medium: `15H (T)AIRA` (6, 3.6%) |
| 10 | Middle (31) | `ADEEEIN` | `A7 AEDINE` (28, lv `E`) | ❌ Large: `15F DE(T)AINEE` (60, 11.0%) | ❌ Large: `15F DE(T)AINEE` (60, 15.8%) |
| 11 | Middle (21) | `EEORTUU` | `14D UTE` (18, lv `EORU`) | 🟡 Small: `(exch EOUU)` (0, 1.6%) | 🟠 Medium: `14H (F)EU` (8, 6.3%) |
| 12 | Middle (16) | `ACEORUY` | `B6 CERO` (19, lv `AUY`) | 🟠 Medium: `B4 COYER` (22, 3.8%) | 🟠 Medium: `B5 OCREA` (20, 5.0%) |
| 13 | Middle (8) | `AETUUYZ` | `5E YUZU` (44, lv `AET`) | 🟡 Small: `5E ZETA` (50, 1.6%) | 🟡 Small: `14N YU` (20, 2.6%) |
| 14 | PEG (1) | `AEEIITW` | `G3 WI(Z)` (19, lv `AEEIT`) | ❌ Large: `G3 WA(Z)` (19, 50.0%) | ❌ Large: `3F TWI(G)` (12, 50.0%) |

---

## High-Level Summary

Mike Thelen won a close match 379–371 against Barb Floyd, but both engines flagged substantial tactical inaccuracies, resulting in a Macondo mistake index of 5.00 and a MAGPIE mistake index of 6.10. The primary errors stemmed from missing an available 8-letter bingo with a blank and making critical late-game leave and defensive miscalculations. The decisive strategic blunder occurred on Turn 14, where playing G3 WI(Z) exposed a fatal hook that gave the opponent a 100% bingo response rate.

## Key Mistake Patterns & Top Takeaways

1. Prioritize playing natural bingos immediately over saving blanks for future turns when a high-scoring 8-letter play is available on the board.
2. Evaluate defensive board geometry carefully in the late game, avoiding tile placements that create high-probability bingo hooks for the opponent.
3. Balance short-term scoring with rack dynamics to prevent clunky, duplicate-vowel leaves that compromise future turn turnover.

## Clock & Time-Trouble Review

No clock remaining data was provided for this match. Consequently, it cannot be evaluated whether late-game mistakes occurred under severe time pressure or were due to miscalculations.

## Turn-by-Turn Coaching Notes

### Turn 1 (`GILRTVV` — Early, Bag: 86)

- **Played:** `8G VIRL` (14, lv `GTV`) — Macondo: 🟡 Small (2.3%, -4.9 eq) | MAGPIE: 🟡 Small (2.3%)
- **Optimal:** `(exch GLVV)` (0, lv `IRT`)
- **Coaching:** Playing 8G VIRL trades away strategic patience for a severely negative GTV leave that cripples early bingo potential. Exchanging via (exch GLVV) holds the clean IRT leave, yielding a far higher second-ply bingo rate and overall equity.

| 2-Ply Sim Metric | Played: `8G VIRL` (`GTV`) | Optimal: `(exch GLVV)` (`IRT`) | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 14 | 0 | +14 |
| **Static Leave Value** | -13.8 | +3.1 | -16.9 |
| **Opp Next Turn (Bingo %)** | 32.4 (24.6%) | 32.0 (16.3%) | -0.4 pts (+8.3% bingo) |
| **Your Next Turn (Bingo %)** | 42.3 (26.6%) | 44.9 (29.9%) | -2.5 pts (-3.3% bingo) |
| **2-Ply Win % / Equity** | 42.8% / -37.8 | 45.2% / -32.8 | -2.4% / -5.1 |

<details>
<summary>Boards on Turn 1 — Played (Small): <code>8G VIRL</code> (14) | Optimal (Macondo & MAGPIE): <code>(exch GLVV)</code> (0) | Rack: <code>GILRTVV</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

**Played (Small):** `8G VIRL` (14)

![Turn 1 Board (Played (Small)): 8G VIRL](./boards/turn-01-played-8G-VIRL.svg)

**Optimal (Macondo & MAGPIE):** `(exch GLVV)` (0)

![Turn 1 Board (Optimal (Macondo & MAGPIE)): (exch GLVV)](./boards/turn-01-exch-GLVV.svg)

</details>

### Turn 2 (`BGLOOTV` — Early, Bag: 79)

- **Played:** `K4 GLOB` (27, lv `OTV`) — ✅ Optimal
- **Optimal (Macondo):** `K5 GOB` (25, lv `LOTV`)
- **Optimal (MAGPIE):** `K4 GLOB` (27, lv `OTV`)
- **Coaching:** Played optimal move K4 GLOB to score well while retaining a workable vowel-consonant balance.

| 2-Ply Sim Metric | Played: `K4 GLOB` (`OTV`) | Macondo Opt: `K5 GOB` (`LOTV`) | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 27 | 25 | +2 |
| **Static Leave Value** | -7.2 | -7.8 | +0.6 |
| **Opp Next Turn (Bingo %)** | 42.5 (23.3%) | 42.8 (21.7%) | +0.3 pts (+1.6% bingo) |
| **Your Next Turn (Bingo %)** | 46.1 (26.4%) | 43.3 (24.1%) | +2.8 pts (+2.4% bingo) |
| **2-Ply Win % / Equity** | 41.3% / -28.1 | 41.5% / -27.9 | -0.1% / -0.2 |

<details>
<summary>Boards on Turn 2 — Played (Optimal): <code>K4 GLOB</code> (27) | Macondo Optimal: <code>K5 GOB</code> (25) | Rack: <code>BGLOOTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Played (Optimal):** `K4 GLOB` (27)

![Turn 2 Board (Played (Optimal)): K4 GLOB](./boards/turn-02-played-K4-GLOB.svg)

**Macondo Optimal:** `K5 GOB` (25)

![Turn 2 Board (Macondo Optimal): K5 GOB](./boards/turn-02-K5-GOB.svg)

</details>

### Turn 3 (`ILORTVX` — Early, Bag: 73)

- **Played:** `L3 VIOL` (32, lv `RTX`) — ✅ Optimal
- **Optimal:** `L3 VIOL` (32, lv `RTX`)
- **Coaching:** Played optimal move L3 VIOL, effectively dumping excess vowels while retaining a strong RTX leave.

<details>
<summary>Board on Turn 3 — Optimal (Played): <code>L3 VIOL</code> (32) | Rack: <code>ILORTVX</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: L3 VIOL](./boards/turn-03-L3-VIOL.svg)

</details>

### Turn 4 (`BOQRSTX` — Early, Bag: 66)

- **Played:** `H7 Q(I)` (11, lv `BORSTX`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.0%, -2.3 eq)
- **Optimal (Macondo):** `H7 Q(I)` (11, lv `BORSTX`)
- **Optimal (MAGPIE):** `H7 B(I)RO` (12, lv `QSTX`)
- **Coaching:** While MAGPIE slightly prefers H7 B(I)RO to shed tiles, Macondo endorses H7 Q(I) for preserving the flexible BORSTX leave, making H7 Q(I) a sound play.

| 2-Ply Sim Metric | Played: `H7 Q(I)` (`BORSTX`) | MAGPIE Opt: `H7 B(I)RO` (`QSTX`) | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 11 | 12 | -1 |
| **Static Leave Value** | +8.1 | -1.9 | +9.9 |
| **Opp Next Turn (Bingo %)** | 34.2 (14.2%) | 31.3 (11.6%) | -2.8 pts (+2.6% bingo) |
| **Your Next Turn (Bingo %)** | 40.4 (20.9%) | 39.2 (19.7%) | +1.2 pts (+1.2% bingo) |
| **2-Ply Win % / Equity** | 44.7% / -17.6 | 43.1% / -21.0 | +1.6% / +3.4 |

<details>
<summary>Boards on Turn 4 — Played (Small): <code>H7 Q(I)</code> (11) | MAGPIE Optimal: <code>H7 B(I)RO</code> (12) | Rack: <code>BOQRSTX</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Played (Small):** `H7 Q(I)` (11)

![Turn 4 Board (Played (Small)): H7 Q(I)](./boards/turn-04-played-H7-QI.svg)

**MAGPIE Optimal:** `H7 B(I)RO` (12)

![Turn 4 Board (MAGPIE Optimal): H7 B(I)RO](./boards/turn-04-H7-BIRO.svg)

</details>

### Turn 5 (`?BORSTX` — Early, Bag: 63)

- **Played:** `M4 (PRE)X` (21, lv `?BORST`) — Macondo: ❌ Large (14.8%, -34.3 eq) | MAGPIE: ❌ Large (16.5%, -37.8 eq)
- **Optimal:** `12D BOSTRyX` (87)
- **Coaching:** Missing the natural blank bingo 12D BOSTRyX for 87 points is a major blunder that forfeits massive immediate score. Choosing M4 (PRE)X instead keeps the blank but sacrifices over 14% win probability by allowing the opponent easy board counterplay.

| 2-Ply Sim Metric | Played: `M4 (PRE)X` (`?BORST`) | Optimal: `12D BOSTRyX` | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 21 | 87 | -66 |
| **Static Leave Value** | +39.2 | +0.0 | +39.2 |
| **Opp Next Turn (Bingo %)** | 41.6 (17.7%) | 35.4 (10.3%) | -6.2 pts (+7.5% bingo) |
| **Your Next Turn (Bingo %)** | 43.1 (19.3%) | 41.0 (17.8%) | +2.2 pts (+1.5% bingo) |
| **2-Ply Win % / Equity** | 61.0% / +13.3 | 76.8% / +49.2 | -15.8% / -35.9 |

<details>
<summary>Boards on Turn 5 — Played (Large): <code>M4 (PRE)X</code> (21) | Optimal (Macondo & MAGPIE): <code>12D BOSTRyX</code> (87) | Rack: <code>?BORSTX</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

**Played (Large):** `M4 (PRE)X` (21)

![Turn 5 Board (Played (Large)): M4 (PRE)X](./boards/turn-05-played-M4-PREX.svg)

**Optimal (Macondo & MAGPIE):** `12D BOSTRyX` (87)

![Turn 5 Board (Optimal (Macondo & MAGPIE)): 12D BOSTRyX](./boards/turn-05-12D-BOSTRyX.svg)

</details>

### Turn 6 (`?BHORST` — Early, Bag: 61)

- **Played:** `12F BORScHT` (80) — Macondo: 🟡 Small (2.7%, -6.7 eq) | MAGPIE: 🟠 Medium (5.2%)
- **Optimal:** `12D BROTHaS` (85)
- **Coaching:** Playing 12F BORScHT scores a solid bingo, though 12D BROTHaS is marginally superior across both engines due to slightly higher immediate points and tighter board control.

| 2-Ply Sim Metric | Played: `12F BORScHT` | Optimal: `12D BROTHaS` | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 80 | 85 | -5 |
| **Static Leave Value** | +0.0 | +0.0 | +0.0 |
| **Opp Next Turn (Bingo %)** | 39.0 (14.0%) | 38.5 (13.2%) | -0.5 pts (+0.8% bingo) |
| **Your Next Turn (Bingo %)** | 44.5 (20.4%) | 43.0 (21.3%) | +1.5 pts (-0.9% bingo) |
| **2-Ply Win % / Equity** | 75.0% / +38.6 | 77.0% / +43.9 | -2.0% / -5.3 |

<details>
<summary>Boards on Turn 6 — Played (Medium): <code>12F BORScHT</code> (80) | Optimal (Macondo & MAGPIE): <code>12D BROTHaS</code> (85) | Rack: <code>?BHORST</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

**Played (Medium):** `12F BORScHT` (80)

![Turn 6 Board (Played (Medium)): 12F BORScHT](./boards/turn-06-played-12F-BORScHT.svg)

**Optimal (Macondo & MAGPIE):** `12D BROTHaS` (85)

![Turn 6 Board (Optimal (Macondo & MAGPIE)): 12D BROTHaS](./boards/turn-06-12D-BROTHaS.svg)

</details>

### Turn 7 (`AEIIORU` — Early, Bag: 51)

- **Played:** `11K EUOI` (20, lv `AIR`) — ✅ Optimal
- **Optimal:** `11K EUOI` (20, lv `AIR`)
- **Coaching:** Played optimal move 11K EUOI to shed four surplus vowels while preserving the balanced AIR leave.

<details>
<summary>Board on Turn 7 — Optimal (Played): <code>11K EUOI</code> (20) | Rack: <code>AEIIORU</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: 11K EUOI](./boards/turn-07-11K-EUOI.svg)

</details>

### Turn 8 (`AAAEIKR` — Middle, Bag: 43)

- **Played:** `10N KA` (32, lv `AAEIR`) — Macondo: 🟡 Small (2.5%, -5.5 eq) | MAGPIE: 🟠 Medium (3.4%, -4.9 eq)
- **Optimal:** `F9 AKE(B)IA` (24, lv `AR`)
- **Coaching:** Playing 10N KA prioritizes immediate score but leaves an awkward, vowel-heavy AAEIR rack. The optimal play F9 AKE(B)IA consumes the duplicate vowels, generating higher second-ply scoring and bingo frequency.

| 2-Ply Sim Metric | Played: `10N KA` (`AAEIR`) | Optimal: `F9 AKE(B)IA` (`AR`) | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 32 | 24 | +8 |
| **Static Leave Value** | -3.2 | +3.4 | -6.5 |
| **Opp Next Turn (Bingo %)** | 39.7 (15.2%) | 41.9 (16.1%) | +2.2 pts (-0.9% bingo) |
| **Your Next Turn (Bingo %)** | 40.2 (18.6%) | 42.9 (20.7%) | -2.7 pts (-2.1% bingo) |
| **2-Ply Win % / Equity** | 75.8% / -20.8 | 77.2% / -18.0 | -1.4% / -2.8 |

<details>
<summary>Boards on Turn 8 — Played (Medium): <code>10N KA</code> (32) | Optimal (Macondo & MAGPIE): <code>F9 AKE(B)IA</code> (24) | Rack: <code>AAAEIKR</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

**Played (Medium):** `10N KA` (32)

![Turn 8 Board (Played (Medium)): 10N KA](./boards/turn-08-played-10N-KA.svg)

**Optimal (Macondo & MAGPIE):** `F9 AKE(B)IA` (24)

![Turn 8 Board (Optimal (Macondo & MAGPIE)): F9 AKE(B)IA](./boards/turn-08-F9-AKEBIA.svg)

</details>

### Turn 9 (`AAEEIIR` — Middle, Bag: 38)

- **Played:** `13B AERIE` (14, lv `AI`) — Macondo: 🟠 Medium (3.1%, -3.4 eq) | MAGPIE: 🟠 Medium (3.6%)
- **Optimal (Macondo):** `I14 AI` (9, lv `AEEIR`)
- **Optimal (MAGPIE):** `15H (T)AIRA` (6, lv `EEI`)
- **Coaching:** Playing 13B AERIE exposes an open vowel next to a double-word lane, boosting the opponent's bingo counterplay significantly. Defensive options like I14 AI or 15H (T)AIRA keep the board constrained while protecting the lead.

| 2-Ply Sim Metric | Played: `13B AERIE` (`AI`) | Macondo Opt: `I14 AI` (`AEEIR`) | MAGPIE Opt: `15H (T)AIRA` (`EEI`) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 14 | 9 | 6 |
| **Static Leave Value** | -0.9 | -0.6 | -4.4 |
| **Opp Next Turn (Bingo %)** | 44.0 (26.4%) | 29.5 (7.2%) | 28.7 (4.0%) |
| **Your Next Turn (Bingo %)** | 40.6 (20.8%) | 34.7 (13.4%) | 32.9 (12.1%) |
| **2-Ply Win % / Equity** | 71.5% / -36.3 | 74.9% / -31.1 | 72.7% / -35.9 |

<details>
<summary>Boards on Turn 9 — Played (Medium): <code>13B AERIE</code> (14) | Macondo Optimal: <code>I14 AI</code> (9) | MAGPIE Optimal: <code>15H (T)AIRA</code> (6) | Rack: <code>AAEEIIR</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Played (Medium):** `13B AERIE` (14)

![Turn 9 Board (Played (Medium)): 13B AERIE](./boards/turn-09-played-13B-AERIE.svg)

**Macondo Optimal:** `I14 AI` (9)

![Turn 9 Board (Macondo Optimal): I14 AI](./boards/turn-09-I14-AI.svg)

**MAGPIE Optimal:** `15H (T)AIRA` (6)

![Turn 9 Board (MAGPIE Optimal): 15H (T)AIRA](./boards/turn-09-15H-TAIRA.svg)

</details>

### Turn 10 (`ADEEEIN` — Middle, Bag: 31)

- **Played:** `A7 AEDINE` (28, lv `E`) — Macondo: ❌ Large (11.0%, -36.3 eq) | MAGPIE: ❌ Large (15.8%, -44.9 eq)
- **Optimal:** `15F DE(T)AINEE` (60)
- **Coaching:** Overlooking the 8-letter bingo 15F DE(T)AINEE for 60 points in favor of A7 AEDINE represents a costly oversight. Playing A7 AEDINE leaves an exposed triple-word lane and reduces win probability substantially.

| 2-Ply Sim Metric | Played: `A7 AEDINE` (`E`) | Optimal: `15F DE(T)AINEE` | Diff (Played vs. Opt) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 28 | 60 | -32 |
| **Static Leave Value** | +1.8 | +0.0 | +1.8 |
| **Opp Next Turn (Bingo %)** | 48.3 (26.8%) | 41.5 (14.6%) | -6.8 pts (+12.1% bingo) |
| **Your Next Turn (Bingo %)** | 43.2 (25.4%) | 36.9 (18.6%) | +6.3 pts (+6.8% bingo) |
| **2-Ply Win % / Equity** | 81.6% / -20.2 | 93.9% / +18.0 | -12.4% / -38.2 |

<details>
<summary>Boards on Turn 10 — Played (Large): <code>A7 AEDINE</code> (28) | Optimal (Macondo & MAGPIE): <code>15F DE(T)AINEE</code> (60) | Rack: <code>ADEEEIN</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Played (Large):** `A7 AEDINE` (28)

![Turn 10 Board (Played (Large)): A7 AEDINE](./boards/turn-10-played-A7-AEDINE.svg)

**Optimal (Macondo & MAGPIE):** `15F DE(T)AINEE` (60)

![Turn 10 Board (Optimal (Macondo & MAGPIE)): 15F DE(T)AINEE](./boards/turn-10-15F-DETAINEE.svg)

</details>

### Turn 11 (`EEORTUU` — Middle, Bag: 21)

- **Played:** `14D UTE` (18, lv `EORU`) — Macondo: 🟡 Small (1.6%, -0.7 eq) | MAGPIE: 🟠 Medium (6.3%)
- **Optimal (Macondo):** `(exch EOUU)` (0, lv `ERT`)
- **Optimal (MAGPIE):** `14H (F)EU` (8, lv `EORTU`)
- **Coaching:** Playing 14D UTE leaves a sluggish EORU rack with low turnover. Macondo prefers (exch EOUU) to reset rack flexibility, while MAGPIE prefers 14H (F)EU to promote better tile draw potential.

| 2-Ply Sim Metric | Played: `14D UTE` (`EORU`) | Macondo Opt: `(exch EOUU)` (`ERT`) | MAGPIE Opt: `14H (F)EU` (`EORTU`) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 18 | 0 | 8 |
| **Static Leave Value** | -1.6 | +8.1 | +6.2 |
| **Opp Next Turn (Bingo %)** | 40.2 (23.0%) | 44.8 (24.7%) | 43.8 (23.1%) |
| **Your Next Turn (Bingo %)** | 43.1 (23.4%) | 40.3 (22.5%) | 44.3 (23.7%) |
| **2-Ply Win % / Equity** | 73.3% / -35.3 | 72.9% / -35.9 | 71.3% / -39.0 |

<details>
<summary>Boards on Turn 11 — Played (Medium): <code>14D UTE</code> (18) | Macondo Optimal: <code>(exch EOUU)</code> (0) | MAGPIE Optimal: <code>14H (F)EU</code> (8) | Rack: <code>EEORTUU</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Played (Medium):** `14D UTE` (18)

![Turn 11 Board (Played (Medium)): 14D UTE](./boards/turn-11-played-14D-UTE.svg)

**Macondo Optimal:** `(exch EOUU)` (0)

![Turn 11 Board (Macondo Optimal): (exch EOUU)](./boards/turn-11-exch-EOUU.svg)

**MAGPIE Optimal:** `14H (F)EU` (8)

![Turn 11 Board (MAGPIE Optimal): 14H (F)EU](./boards/turn-11-14H-FEU.svg)

</details>

### Turn 12 (`ACEORUY` — Middle, Bag: 16)

- **Played:** `B6 CERO` (19, lv `AUY`) — Macondo: 🟠 Medium (3.8%, -13.2 eq) | MAGPIE: 🟠 Medium (5.0%, -5.9 eq)
- **Optimal (Macondo):** `B4 COYER` (22, lv `AU`)
- **Optimal (MAGPIE):** `B5 OCREA` (20, lv `UY`)
- **Coaching:** Playing B6 CERO leaves an uncomfortable AUY leave that restricts upcoming scoring. Choosing B4 COYER or B5 OCREA sheds tiles more efficiently while keeping opponent counterplay low.

| 2-Ply Sim Metric | Played: `B6 CERO` (`AUY`) | Macondo Opt: `B4 COYER` (`AU`) | MAGPIE Opt: `B5 OCREA` (`UY`) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 19 | 22 | 20 |
| **Static Leave Value** | -4.9 | -4.6 | -4.5 |
| **Opp Next Turn (Bingo %)** | 22.9 (0.0%) | 33.5 (21.0%) | 35.5 (13.6%) |
| **Your Next Turn (Bingo %)** | 46.3 (36.4%) | 43.3 (28.9%) | 46.0 (31.7%) |
| **2-Ply Win % / Equity** | 84.4% / -26.0 | 82.2% / -27.4 | 81.6% / -29.4 |

<details>
<summary>Boards on Turn 12 — Played (Medium): <code>B6 CERO</code> (19) | Macondo Optimal: <code>B4 COYER</code> (22) | MAGPIE Optimal: <code>B5 OCREA</code> (20) | Rack: <code>ACEORUY</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

**Played (Medium):** `B6 CERO` (19)

![Turn 12 Board (Played (Medium)): B6 CERO](./boards/turn-12-played-B6-CERO.svg)

**Macondo Optimal:** `B4 COYER` (22)

![Turn 12 Board (Macondo Optimal): B4 COYER](./boards/turn-12-B4-COYER.svg)

**MAGPIE Optimal:** `B5 OCREA` (20)

![Turn 12 Board (MAGPIE Optimal): B5 OCREA](./boards/turn-12-B5-OCREA.svg)

</details>

### Turn 13 (`AETUUYZ` — Middle, Bag: 8)

- **Played:** `5E YUZU` (44, lv `AET`) — Macondo: 🟡 Small (1.6%, +18.7 eq) | MAGPIE: 🟡 Small (2.6%)
- **Optimal (Macondo):** `5E ZETA` (50, lv `UUY`)
- **Optimal (MAGPIE):** `14N YU` (20, lv `AETUZ`)
- **Coaching:** Playing 5E YUZU scores 44 points and leaves a playable AET, though Macondo slightly favors 5E ZETA for maximum point intake despite its clunky leave.

| 2-Ply Sim Metric | Played: `5E YUZU` (`AET`) | Macondo Opt: `5E ZETA` (`UUY`) | MAGPIE Opt: `14N YU` (`AETUZ`) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 44 | 50 | 20 |
| **Static Leave Value** | +5.1 | -15.4 | +9.4 |
| **Opp Next Turn (Bingo %)** | 22.7 (0.5%) | 24.3 (0.3%) | 51.1 (30.8%) |
| **Your Next Turn (Bingo %)** | 44.0 (23.0%) | 49.8 (33.9%) | 37.6 (6.8%) |
| **2-Ply Win % / Equity** | 98.1% / +15.7 | 99.6% / -4.3 | 93.9% / -14.2 |

<details>
<summary>Boards on Turn 13 — Played (Small): <code>5E YUZU</code> (44) | Macondo Optimal: <code>5E ZETA</code> (50) | MAGPIE Optimal: <code>14N YU</code> (20) | Rack: <code>AETUUYZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

**Played (Small):** `5E YUZU` (44)

![Turn 13 Board (Played (Small)): 5E YUZU](./boards/turn-13-played-5E-YUZU.svg)

**Macondo Optimal:** `5E ZETA` (50)

![Turn 13 Board (Macondo Optimal): 5E ZETA](./boards/turn-13-5E-ZETA.svg)

**MAGPIE Optimal:** `14N YU` (20)

![Turn 13 Board (MAGPIE Optimal): 14N YU](./boards/turn-13-14N-YU.svg)

</details>

### Turn 14 (`AEEIITW` — PEG, Bag: 1)

- **Played:** `G3 WI(Z)` (19, lv `AEEIT`) — Macondo: ❌ Large (50.0%) | MAGPIE: ❌ Large (50.0%)
- **Optimal (Macondo):** `G3 WA(Z)` (19, lv `EEIIT`)
- **Optimal (MAGPIE):** `3F TWI(G)` (12, lv `AEEI`)
- **Coaching:** Playing G3 WI(Z) is a severe endgame error that leaves an 'A' hook at G2, granting the opponent a guaranteed 100% bingo response rate. Playing G3 WA(Z) or 3F TWI(G) avoids exposing the hook and guarantees the victory.

| 2-Ply Sim Metric | Played: `G3 WI(Z)` (`AEEIT`) | Macondo Opt: `G3 WA(Z)` (`EEIIT`) | MAGPIE Opt: `3F TWI(G)` (`AEEI`) |
| :--- | :---: | :---: | :---: |
| **Immediate Score** | 19 | 19 | 12 |
| **Static Leave Value** | -2.5 | -12.8 | -7.7 |
| **Opp Next Turn (Bingo %)** | 93.1 (100.0%) | 35.1 (12.7%) | 36.0 (12.7%) |
| **Your Next Turn (Bingo %)** | 0.0 (0.0%) | 12.2 (0.0%) | 12.0 (0.0%) |
| **2-Ply Win % / Equity** | 49.9% / -86.9 | 100.0% / -13.6 | 100.0% / -21.7 |

<details>
<summary>Boards on Turn 14 — Played (Large): <code>G3 WI(Z)</code> (19) | Macondo Optimal: <code>G3 WA(Z)</code> (19) | MAGPIE Optimal: <code>3F TWI(G)</code> (12) | Rack: <code>AEEIITW</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

**Played (Large):** `G3 WI(Z)` (19)

![Turn 14 Board (Played (Large)): G3 WI(Z)](./boards/turn-14-played-G3-WIZ.svg)

**Macondo Optimal:** `G3 WA(Z)` (19)

![Turn 14 Board (Macondo Optimal): G3 WA(Z)](./boards/turn-14-G3-WAZ.svg)

**MAGPIE Optimal:** `3F TWI(G)` (12)

![Turn 14 Board (MAGPIE Optimal): 3F TWI(G)](./boards/turn-14-3F-TWIG.svg)

</details>
