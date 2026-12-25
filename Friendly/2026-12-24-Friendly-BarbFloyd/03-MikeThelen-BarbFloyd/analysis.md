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

Mike Thelen narrowly defeated Barb Floyd 379-371 in a tightly contested game characterized by several severe execution errors on both sides. Both engines flagged multiple large and medium mistakes, resulting in a modest Macondo mistake index of 5.00 and an estimated ELO of 1550. The game's turning points centered on missed bingo opportunities and sub-optimal rack management during the early and middle phases.

## Key Mistake Patterns & Top Takeaways

1. Prioritize scoring bingo extensions over defensive or low-scoring letter dumps, as missing high-equity plays like BOSTRyX severely impacts win probability.
2. Monitor vowel-heavy leaves and heavy letter duplication in the pre-endgame to avoid being caught with inflexibility in tight board geometries.
3. Maintain strict tracking of power tiles and hooks in the endgame to prevent large equity losses on terminal plays.

## Clock & Time-Trouble Review

No clock times were recorded for this match, so time trouble cannot be directly correlated with specific inaccuracies.

## Turn-by-Turn Coaching Notes

### Turn 1 (`GILRTVV` — Early, Bag: 86)

- **Played:** `8G VIRL` (14, lv `GTV`) — Macondo: 🟡 Small (2.3%, -4.9 eq) | MAGPIE: 🟡 Small (2.3%)
- **Optimal:** `(exch GLVV)` (0, lv `IRT`)
- **Coaching:** Both engines agree that exchanging GLVV to retain IRT is superior to playing 8G VIRL, which leaves a clunky GTV.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>(exch GLVV)</code> (0) | Rack: <code>GILRTVV</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: (exch GLVV)](./boards/turn-01-exch-GLVV.svg)

</details>

### Turn 2 (`BGLOOTV` — Early, Bag: 79)

- **Played:** `K4 GLOB` (27, lv `OTV`) — ✅ Optimal
- **Optimal (Macondo):** `K5 GOB` (25, lv `LOTV`)
- **Optimal (MAGPIE):** `K4 GLOB` (27, lv `OTV`)
- **Coaching:** Macondo prefers K5 GOB for a slightly better leave, while MAGPIE rates K4 GLOB equally optimal for immediate scoring.

<details>
<summary>Boards on Turn 2 — Macondo: <code>K5 GOB</code> (25) | MAGPIE: <code>K4 GLOB</code> (27) | Rack: <code>BGLOOTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `K5 GOB` (25)

![Turn 2 Board (Macondo): K5 GOB](./boards/turn-02-K5-GOB.svg)

**MAGPIE Optimal:** `K4 GLOB` (27)

![Turn 2 Board (MAGPIE): K4 GLOB](./boards/turn-02-K4-GLOB.svg)

</details>

### Turn 3 (`ILORTVX` — Early, Bag: 73)

- **Played:** `L3 VIOL` (32, lv `RTX`) — ✅ Optimal
- **Optimal:** `L3 VIOL` (32, lv `RTX`)
- **Coaching:** Both engines validate L3 VIOL as the optimal play, maintaining a workable RTX leave.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>L3 VIOL</code> (32) | Rack: <code>ILORTVX</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: L3 VIOL](./boards/turn-03-L3-VIOL.svg)

</details>

### Turn 4 (`BOQRSTX` — Early, Bag: 66)

- **Played:** `H7 Q(I)` (11, lv `BORSTX`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.0%, -2.3 eq)
- **Optimal (Macondo):** `H7 Q(I)` (11, lv `BORSTX`)
- **Optimal (MAGPIE):** `H7 B(I)RO` (12, lv `QSTX`)
- **Coaching:** Macondo views H7 Q(I) as optimal, whereas MAGPIE narrowly favors H7 B(I)RO for a marginally better score and leave.

<details>
<summary>Boards on Turn 4 — Macondo: <code>H7 Q(I)</code> (11) | MAGPIE: <code>H7 B(I)RO</code> (12) | Rack: <code>BOQRSTX</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Macondo Optimal:** `H7 Q(I)` (11)

![Turn 4 Board (Macondo): H7 Q(I)](./boards/turn-04-H7-QI.svg)

**MAGPIE Optimal:** `H7 B(I)RO` (12)

![Turn 4 Board (MAGPIE): H7 B(I)RO](./boards/turn-04-H7-BIRO.svg)

</details>

### Turn 5 (`?BORSTX` — Early, Bag: 63)

- **Played:** `M4 (PRE)X` (21, lv `?BORST`) — Macondo: ❌ Large (14.8%, -34.3 eq) | MAGPIE: ❌ Large (16.5%, -37.8 eq)
- **Optimal:** `12D BOSTRyX` (87)
- **Coaching:** Both engines flag M4 (PRE)X as a large mistake, missing the much stronger bingo 12D BOSTRyX for 87 points.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>12D BOSTRyX</code> (87) | Rack: <code>?BORSTX</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: 12D BOSTRyX](./boards/turn-05-12D-BOSTRyX.svg)

</details>

### Turn 6 (`?BHORST` — Early, Bag: 61)

- **Played:** `12F BORScHT` (80) — Macondo: 🟡 Small (2.7%, -6.7 eq) | MAGPIE: 🟠 Medium (5.2%)
- **Optimal:** `12D BROTHaS` (85)
- **Coaching:** Both engines evaluate 12F BORScHT as slightly inferior to 12D BROTHaS, with MAGPIE noting this as a medium severity loss.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>12D BROTHaS</code> (85) | Rack: <code>?BHORST</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: 12D BROTHaS](./boards/turn-06-12D-BROTHaS.svg)

</details>

### Turn 7 (`AEIIORU` — Early, Bag: 51)

- **Played:** `11K EUOI` (20, lv `AIR`) — ✅ Optimal
- **Optimal:** `11K EUOI` (20, lv `AIR`)
- **Coaching:** Both engines agree that 11K EUOI is the optimal way to cycle vowels and retain AIR.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>11K EUOI</code> (20) | Rack: <code>AEIIORU</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: 11K EUOI](./boards/turn-07-11K-EUOI.svg)

</details>

### Turn 8 (`AAAEIKR` — Middle, Bag: 43)

- **Played:** `10N KA` (32, lv `AAEIR`) — Macondo: 🟡 Small (2.5%, -5.5 eq) | MAGPIE: 🟠 Medium (3.4%, -4.9 eq)
- **Optimal:** `F9 AKE(B)IA` (24, lv `AR`)
- **Coaching:** Both engines agree that 10N KA is slightly sub-optimal compared to F9 AKE(B)IA, resulting in a medium loss in equity.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>F9 AKE(B)IA</code> (24) | Rack: <code>AAAEIKR</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: F9 AKE(B)IA](./boards/turn-08-F9-AKEBIA.svg)

</details>

### Turn 9 (`AAEEIIR` — Middle, Bag: 38)

- **Played:** `13B AERIE` (14, lv `AI`) — Macondo: 🟠 Medium (3.1%, -3.4 eq) | MAGPIE: 🟠 Medium (3.6%)
- **Optimal (Macondo):** `I14 AI` (9, lv `AEEIR`)
- **Optimal (MAGPIE):** `15H (T)AIRA` (6, lv `EEI`)
- **Coaching:** Macondo prefers recycling the heavy vowel-heavy duplication via I14 AI, while MAGPIE suggests 15H (T)AIRA, both pointing to medium inaccuracies in the played AERIE.

<details>
<summary>Boards on Turn 9 — Macondo: <code>I14 AI</code> (9) | MAGPIE: <code>15H (T)AIRA</code> (6) | Rack: <code>AAEEIIR</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `I14 AI` (9)

![Turn 9 Board (Macondo): I14 AI](./boards/turn-09-I14-AI.svg)

**MAGPIE Optimal:** `15H (T)AIRA` (6)

![Turn 9 Board (MAGPIE): 15H (T)AIRA](./boards/turn-09-15H-TAIRA.svg)

</details>

### Turn 10 (`ADEEEIN` — Middle, Bag: 31)

- **Played:** `A7 AEDINE` (28, lv `E`) — Macondo: ❌ Large (11.0%, -36.3 eq) | MAGPIE: ❌ Large (15.8%, -44.9 eq)
- **Optimal:** `15F DE(T)AINEE` (60)
- **Coaching:** Both engines classify A7 AEDINE as a large mistake, missing the chance to go out or score heavily with 15F DE(T)AINEE.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>15F DE(T)AINEE</code> (60) | Rack: <code>ADEEEIN</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: 15F DE(T)AINEE](./boards/turn-10-15F-DETAINEE.svg)

</details>

### Turn 11 (`EEORTUU` — Middle, Bag: 21)

- **Played:** `14D UTE` (18, lv `EORU`) — Macondo: 🟡 Small (1.6%, -0.7 eq) | MAGPIE: 🟠 Medium (6.3%)
- **Optimal (Macondo):** `(exch EOUU)` (0, lv `ERT`)
- **Optimal (MAGPIE):** `14H (F)EU` (8, lv `EORTU`)
- **Coaching:** Macondo prefers an outright exchange of EOUU, while MAGPIE evaluates 14H (F)EU differently; both agree 14D UTE is sub-optimal.

<details>
<summary>Boards on Turn 11 — Macondo: <code>(exch EOUU)</code> (0) | MAGPIE: <code>14H (F)EU</code> (8) | Rack: <code>EEORTUU</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `(exch EOUU)` (0)

![Turn 11 Board (Macondo): (exch EOUU)](./boards/turn-11-exch-EOUU.svg)

**MAGPIE Optimal:** `14H (F)EU` (8)

![Turn 11 Board (MAGPIE): 14H (F)EU](./boards/turn-11-14H-FEU.svg)

</details>

### Turn 12 (`ACEORUY` — Middle, Bag: 16)

- **Played:** `B6 CERO` (19, lv `AUY`) — Macondo: 🟠 Medium (3.8%, -13.2 eq) | MAGPIE: 🟠 Medium (5.0%, -5.9 eq)
- **Optimal (Macondo):** `B4 COYER` (22, lv `AU`)
- **Optimal (MAGPIE):** `B5 OCREA` (20, lv `UY`)
- **Coaching:** Macondo favors B4 COYER while MAGPIE prefers B5 OCREA; both engines agree that playing B6 CERO incurs a medium loss.

<details>
<summary>Boards on Turn 12 — Macondo: <code>B4 COYER</code> (22) | MAGPIE: <code>B5 OCREA</code> (20) | Rack: <code>ACEORUY</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

**Macondo Optimal:** `B4 COYER` (22)

![Turn 12 Board (Macondo): B4 COYER](./boards/turn-12-B4-COYER.svg)

**MAGPIE Optimal:** `B5 OCREA` (20)

![Turn 12 Board (MAGPIE): B5 OCREA](./boards/turn-12-B5-OCREA.svg)

</details>

### Turn 13 (`AETUUYZ` — Middle, Bag: 8)

- **Played:** `5E YUZU` (44, lv `AET`) — Macondo: 🟡 Small (1.6%, +18.7 eq) | MAGPIE: 🟡 Small (2.6%)
- **Optimal (Macondo):** `5E ZETA` (50, lv `UUY`)
- **Optimal (MAGPIE):** `14N YU` (20, lv `AETUZ`)
- **Coaching:** Macondo prefers 5E ZETA for higher scoring and equity, whereas MAGPIE rates 14N YU as an alternative, but both engines agree 5E YUZU is a small inaccuracy.

<details>
<summary>Boards on Turn 13 — Macondo: <code>5E ZETA</code> (50) | MAGPIE: <code>14N YU</code> (20) | Rack: <code>AETUUYZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

**Macondo Optimal:** `5E ZETA` (50)

![Turn 13 Board (Macondo): 5E ZETA](./boards/turn-13-5E-ZETA.svg)

**MAGPIE Optimal:** `14N YU` (20)

![Turn 13 Board (MAGPIE): 14N YU](./boards/turn-13-14N-YU.svg)

</details>

### Turn 14 (`AEEIITW` — PEG, Bag: 1)

- **Played:** `G3 WI(Z)` (19, lv `AEEIT`) — Macondo: ❌ Large (50.0%) | MAGPIE: ❌ Large (50.0%)
- **Optimal (Macondo):** `G3 WA(Z)` (19, lv `EEIIT`)
- **Optimal (MAGPIE):** `3F TWI(G)` (12, lv `AEEI`)
- **Coaching:** Macondo and MAGPIE disagree on the exact letter choice for the terminal play G3 WI(Z) versus WA(Z) or TWI(G), resulting in a divergent large evaluation loss at game end.

<details>
<summary>Boards on Turn 14 — Macondo: <code>G3 WA(Z)</code> (19) | MAGPIE: <code>3F TWI(G)</code> (12) | Rack: <code>AEEIITW</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

**Macondo Optimal:** `G3 WA(Z)` (19)

![Turn 14 Board (Macondo): G3 WA(Z)](./boards/turn-14-G3-WAZ.svg)

**MAGPIE Optimal:** `3F TWI(G)` (12)

![Turn 14 Board (MAGPIE): 3F TWI(G)](./boards/turn-14-3F-TWIG.svg)

</details>
