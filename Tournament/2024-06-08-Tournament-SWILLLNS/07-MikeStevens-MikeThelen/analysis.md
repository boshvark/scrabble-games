# Scrabble Game Analysis: Mike Stevens vs. Mike Thelen

- **Final Score:** Mike Stevens 355 – Mike Thelen 476
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 4 | 2.0% | 6/2/1 | 3.20 | 1762 | 3 |
| MAGPIE | MikeThelen | 13 | 5 | 1.6% | 3/2/1 | 2.60 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (83) | `?ADDGIW` | `7H WADDInG` (78) | ✅ Optimal | ✅ Optimal | 24:06 |
| 2 | Early (69) | `AAAEIRT` | `6I TIA(R)A` (26, lv `AER`) | 🟡 Small: `6F RIATA` (30, 0.7%) | 🟡 Small: `6F RIATA` (30, 1.4%) | 22:04 |
| 3 | Early (61) | `AEPRRST` | `10B PRATERS` (75) | ❌ Large: `O1 PRATERS` (93, 11.6%) | ❌ Large: `O1 PRATERS` (93, 9.7%) | - |
| 4 | Middle (49) | `CEENOTV` | `5K C(E)TE` (26, lv `ENOV`) | 🟠 Medium: `D7 OCT(A)VE` (28, 3.8%) | 🟠 Medium: `D7 OCT(A)VE` (28, 4.4%) | - |
| 5 | Middle (41) | `ENNOPTV` | `C9 P(R)OVEN` (28, lv `NT`) | ✅ Optimal | ✅ Optimal | 17:50 |
| 6 | Middle (33) | `EMNSTYY` | `2J YE` (28, lv `MNSTY`) | 🟡 Small: `O7 STYMY` (52, 2.3%) | 🟠 Medium: `O7 STYMY` (52, 3.8%) | 16:40 |
| 7 | Middle (28) | `AHMNSTY` | `1N HM` (39, lv `ANSTY`) | 🟡 Small: `O7 SHANTY` (61, 1.1%) | 🟡 Small: `O7 SHANTY` (61, 0.8%) | - |
| 8 | Middle (21) | `AGINSTY` | `14E STAYING` (72) | 🟡 Small: `O7 STYGIAN` (99, 0.6%) | 🟡 Small: `O7 STYGIAN` (99, 0.6%) | - |
| 9 | Middle (12) | `EIINORS` | `15F IRES` (43, lv `INO`) | ✅ Optimal (`O7 SENIOR`, 34) | ✅ Optimal | - |
| 10 | EarlyPE (4) | `EINNOOU` | `8N ON` (9, lv `EINOU`) | 🟡 Small: `10J OU(T)` (14, +7 pts) | ✅ Optimal (`15K ONION`, 21) | 7:51 |
| 11 | Endgame (0) | `EIINOSU` | `12C (V)I(A)` (12, lv `EINOSU`) | 🟠 Medium: `10J OU(T)` (14, +10 pts) | 🟡 Suboptimal: `10J OU(T)` (14, +10 pts) | 4:09 |
| 12 | Endgame (0) | `EINOSU` | `10K U(T)` (4, lv `EINOS`) | 🟡 Small: `10J OU(T)` (14, +4 pts) | 🟡 Suboptimal: `10J OU(T)` (14, +4 pts) | - |
| 13 | Endgame (0) | `EINOS` | `N10 EOSIN` (30) | ✅ Optimal | ✅ Optimal | - |

---

## High-Level Summary

Mike Thelen lost the game to Mike Stevens with a final score of 355 to 476. The game featured multiple medium and large engine-flagged mistakes, indicating notable tactical inaccuracies throughout the board play. Key errors stemmed from missing higher-scoring placements and sub-optimal rack management in the midgame.

## Key Mistake Patterns & Top Takeaways

1. Prioritize deep board vision for high-scoring bingo and placement opportunities, as missed optimal spots like O1 PRATERS significantly hurt win equity.
2. Evaluate scoring versus leave retention carefully in the midgame to avoid leaving heavy or redundant tiles that limit future options.
3. Maintain strict endgame tile tracking and calculation to ensure maximum out-plays and prevent leaving points on the board.

## Clock & Time-Trouble Review

Clock remaining times were recorded at several intervals, showing adequate time reserves above the critical 3-minute time trouble threshold throughout the match.

## Turn-by-Turn Coaching Notes

### Turn 1 (`?ADDGIW` — Early, Bag: 83 | Clock: 24:06)

- **Played:** `7H WADDInG` (78) — ✅ Optimal
- **Optimal:** `7H WADDInG` (78)
- **Coaching:** Both engines agree that 7H WADDInG is the optimal opening play for 78 points.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>7H WADDInG</code> (78) | Rack: <code>?ADDGIW</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 7H WADDInG](./boards/turn-01-7H-WADDInG.svg)

</details>

### Turn 2 (`AAAEIRT` — Early, Bag: 69 | Clock: 22:04)

- **Played:** `6I TIA(R)A` (26, lv `AER`) — Macondo: 🟡 Small (0.7%, -1.4 eq) | MAGPIE: 🟡 Small (1.4%, -3.3 eq)
- **Optimal:** `6F RIATA` (30, lv `AE`)
- **Coaching:** 6I TIA(R)A is a small inaccuracy; both engines prefer 6F RIATA for better scoring and leave equity.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>6F RIATA</code> (30) | Rack: <code>AAAEIRT</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: 6F RIATA](./boards/turn-02-6F-RIATA.svg)

</details>

### Turn 3 (`AEPRRST` — Early, Bag: 61)

- **Played:** `10B PRATERS` (75) — Macondo: ❌ Large (11.6%, -26.7 eq) | MAGPIE: ❌ Large (9.7%, -23.0 eq)
- **Optimal:** `O1 PRATERS` (93)
- **Coaching:** 10B PRATERS misses the top-engine O1 PRATERS line, registering as a large mistake for both engines by dropping significant equity.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>O1 PRATERS</code> (93) | Rack: <code>AEPRRST</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: O1 PRATERS](./boards/turn-03-O1-PRATERS.svg)

</details>

### Turn 4 (`CEENOTV` — Middle, Bag: 49)

- **Played:** `5K C(E)TE` (26, lv `ENOV`) — Macondo: 🟠 Medium (3.8%, -7.5 eq) | MAGPIE: 🟠 Medium (4.4%)
- **Optimal:** `D7 OCT(A)VE` (28, lv `EN`)
- **Coaching:** 5K C(E)TE is flagged as a medium error by both engines, which prefer D7 OCT(A)VE for superior board interaction and leave.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>D7 OCT(A)VE</code> (28) | Rack: <code>CEENOTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: D7 OCT(A)VE](./boards/turn-04-D7-OCTAVE.svg)

</details>

### Turn 5 (`ENNOPTV` — Middle, Bag: 41 | Clock: 17:50)

- **Played:** `C9 P(R)OVEN` (28, lv `NT`) — ✅ Optimal
- **Optimal:** `C9 P(R)OVEN` (28, lv `NT`)
- **Coaching:** C9 P(R)OVEN is recognized as optimal by both Macondo and MAGPIE.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>C9 P(R)OVEN</code> (28) | Rack: <code>ENNOPTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: C9 P(R)OVEN](./boards/turn-05-C9-PROVEN.svg)

</details>

### Turn 6 (`EMNSTYY` — Middle, Bag: 33 | Clock: 16:40)

- **Played:** `2J YE` (28, lv `MNSTY`) — Macondo: 🟡 Small (2.3%, -9.4 eq) | MAGPIE: 🟠 Medium (3.8%, -10.6 eq)
- **Optimal:** `O7 STYMY` (52, lv `EN`)
- **Coaching:** 2J YE is an understatement of the rack's potential; both engines favor O7 STYMY for a much higher score and better leave.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>O7 STYMY</code> (52) | Rack: <code>EMNSTYY</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: O7 STYMY](./boards/turn-06-O7-STYMY.svg)

</details>

### Turn 7 (`AHMNSTY` — Middle, Bag: 28)

- **Played:** `1N HM` (39, lv `ANSTY`) — Macondo: 🟡 Small (1.1%, -3.1 eq) | MAGPIE: 🟡 Small (0.8%, -5.2 eq)
- **Optimal:** `O7 SHANTY` (61, lv `M`)
- **Coaching:** 1N HM is a small mistake, with both engines rating O7 SHANTY as the superior high-scoring alternative.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>O7 SHANTY</code> (61) | Rack: <code>AHMNSTY</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: O7 SHANTY](./boards/turn-07-O7-SHANTY.svg)

</details>

### Turn 8 (`AGINSTY` — Middle, Bag: 21)

- **Played:** `14E STAYING` (72) — Macondo: 🟡 Small (0.6%, -36.1 eq) | MAGPIE: 🟡 Small (0.6%, -34.8 eq)
- **Optimal:** `O7 STYGIAN` (99)
- **Coaching:** 14E STAYING scores well, though both engines indicate O7 STYGIAN yields a significantly higher score.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>O7 STYGIAN</code> (99) | Rack: <code>AGINSTY</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: O7 STYGIAN](./boards/turn-08-O7-STYGIAN.svg)

</details>

### Turn 9 (`EIINORS` — Middle, Bag: 12)

- **Played:** `15F IRES` (43, lv `INO`) — ✅ Optimal
- **Optimal (Macondo):** `O7 SENIOR` (34, lv `I`)
- **Optimal (MAGPIE):** `15F IRES` (43, lv `INO`)
- **Coaching:** Macondo rates O7 SENIOR as optimal, while MAGPIE rates the played 15F IRES as optimal.

<details>
<summary>Boards on Turn 9 — Macondo: <code>O7 SENIOR</code> (34) | MAGPIE: <code>15F IRES</code> (43) | Rack: <code>EIINORS</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `O7 SENIOR` (34)

![Turn 9 Board (Macondo): O7 SENIOR](./boards/turn-09-O7-SENIOR.svg)

**MAGPIE Optimal:** `15F IRES` (43)

![Turn 9 Board (MAGPIE): 15F IRES](./boards/turn-09-15F-IRES.svg)

</details>

### Turn 10 (`EINNOOU` — EarlyPE, Bag: 4 | Clock: 7:51)

- **Played:** `8N ON` (9, lv `EINOU`) — Macondo: 🟡 Small (+7 pts, -7.2 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `10J OU(T)` (14, lv `EINNO`)
- **Optimal (MAGPIE):** `15K ONION` (21, lv `EU`)
- **Coaching:** MAGPIE marks 8N ON as optimal, whereas Macondo prefers 10J OU(T) for better scoring.

<details>
<summary>Boards on Turn 10 — Macondo: <code>10J OU(T)</code> (14) | MAGPIE: <code>15K ONION</code> (21) | Rack: <code>EINNOOU</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `10J OU(T)` (14)

![Turn 10 Board (Macondo): 10J OU(T)](./boards/turn-10-10J-OUT.svg)

**MAGPIE Optimal:** `15K ONION` (21)

![Turn 10 Board (MAGPIE): 15K ONION](./boards/turn-10-15K-ONION.svg)

</details>

### Turn 11 (`EIINOSU` — Endgame, Bag: 0 | Clock: 4:09)

- **Played:** `12C (V)I(A)` (12, lv `EINOSU`) — Macondo: 🟠 Medium (+10 pts) | MAGPIE: 🟡 Suboptimal (+10 pts, -10.0 eq)
- **Optimal:** `10J OU(T)` (14, lv `EIINS`)
- **Coaching:** Both engines flag 12C (V)I(A) as sub-optimal compared to 10J OU(T) in the endgame phase.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>10J OU(T)</code> (14) | Rack: <code>EIINOSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: 10J OU(T)](./boards/turn-11-10J-OUT.svg)

</details>

### Turn 12 (`EINOSU` — Endgame, Bag: 0)

- **Played:** `10K U(T)` (4, lv `EINOS`) — Macondo: 🟡 Small (+4 pts) | MAGPIE: 🟡 Suboptimal (+4 pts, -4.0 eq)
- **Optimal:** `10J OU(T)` (14, lv `EINS`)
- **Coaching:** 10K U(T) loses points relative to 10J OU(T) according to both engines.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>10J OU(T)</code> (14) | Rack: <code>EINOSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: 10J OU(T)](./boards/turn-12-10J-OUT.svg)

</details>

### Turn 13 (`EINOS` — Endgame, Bag: 0)

- **Played:** `N10 EOSIN` (30) — ✅ Optimal
- **Optimal:** `N10 EOSIN` (30)
- **Coaching:** N10 EOSIN is recognized as optimal by both engines to conclude the game.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>N10 EOSIN</code> (30) | Rack: <code>EINOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: N10 EOSIN](./boards/turn-13-N10-EOSIN.svg)

</details>
