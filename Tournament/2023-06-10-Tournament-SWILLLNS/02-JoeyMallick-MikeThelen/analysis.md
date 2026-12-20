# Scrabble Game Analysis: Joey Mallick vs. Mike Thelen

- **Final Score:** Joey Mallick 419 – Mike Thelen 389
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 6 | 1.9% | 3/4/0 | 2.60 | 1850 | 2 |
| MAGPIE | MikeThelen | 13 | 4 | 4.1% | 3/3/3 | 5.10 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (82) | `NOOSTUU` | `E8 (B)OUT` (12, lv `NOSU`) | ✅ Optimal | ✅ Optimal | 23:28 |
| 2 | Early (72) | `?HNNOSU` | `H1 NOSH` (47, lv `?NU`) | 🟡 Small: `12B NONSUcH` (83, 1.1%) | 🟡 Small: `12B NONSUcH` (83, 1.9%) | 21:10 |
| 3 | Early (64) | `?EFNQSU` | `2F QU(OD)` (34, lv `?EFNS`) | 🟠 Medium: `J6 FE` (30, 3.1%) | 🟠 Medium: `J6 FE` (30, 3.5%) | 20:41 |
| 4 | Early (60) | `?AEFNSS` | `N1 SuNSAFE` (97) | ✅ Optimal | ❌ Large: `N2 FAStENS` (85, 16.4%) | 19:44 |
| 5 | Early (50) | `CEIILOS` | `O7 LEI` (11, lv `CIOS`) | 🟠 Medium: `O7 LOCIE` (23, 4.1%) | 🟠 Medium: `O7 LOCIE` (23, 3.3%) | - |
| 6 | Middle (40) | `CDEIOOS` | `H11 (D)IODE` (24, lv `COS`) | 🟠 Medium: `5I (TA)O` (12, 3.7%) | 🟡 Small: `3M O(N)` (12, 2.0%) | - |
| 7 | Middle (32) | `CFORRST` | `I13 F(I)R` (21, lv `CORST`) | 🟡 Small: `15A CROFTS` (47, 0.6%) | 🟡 Small: `15A CROFTS` (47, 2.0%) | 10:29 |
| 8 | Middle (26) | `CHJORST` | `14B JOT` (27, lv `CHRS`) | 🟡 Small: `K8 JOTS` (42, 1.7%) | ❌ Large: `K8 JOTS` (42, 7.6%) | 8:45 |
| 9 | Middle (19) | `CHILRST` | `K6 LICHTS` (48, lv `R`) | ✅ Optimal | ✅ Optimal | 8:11 |
| 10 | Middle (10) | `AEEELRY` | `7E AYE` (22, lv `EELR`) | ✅ Optimal | 🟠 Medium: `10I YE(T)` (17, 5.2%) | 5:32 |
| 11 | EarlyPE (3) | `BEEGLNR` | `9D B(O)NG` (21, lv `EELR`) | 🟠 Medium: `G10 R(U)B` (9, 6.4%) | ❌ Large: `9C EB(O)N` (13, 11.8%) | - |
| 12 | Endgame (0) | `CEEEELR` | `M11 CREE(D)` (16, lv `EEL`) | ✅ Optimal | ✅ Optimal | - |
| 13 | Endgame (0) | `EEL` | `10A EEL` (7) | ✅ Optimal | ✅ Optimal | - |

---

## High-Level Summary

Joey Mallick defeated Mike Thelen 419 to 389 in a game characterized by significant engine disagreement and several tactical inaccuracies. MAGPIE and Macondo diverged heavily on error severity, with MAGPIE flagging multiple medium and large mistakes yielding a 5.10 mistake index compared to Macondo's 2.60. The match featured missed high-scoring conversions in the early phase and challenging endgame management.

## Key Mistake Patterns & Top Takeaways

1. Prioritize board control and maximum point generation over defensive or conservative placements, as missed scoring opportunities like 12B NONSUcH heavily impact equity.
2. Monitor tile tracking and endgame scoring thresholds closely to avoid leaving critical points on the board during closing sequences.
3. Manage clock reserves efficiently to prevent downstream calculation errors in the middle and pre-endgame phases.

## Clock & Time-Trouble Review

Clock management was stable overall, with ample time remaining through the middle phase and no entries dipping into severe time trouble below the three-minute threshold.

## Turn-by-Turn Coaching Notes

### Turn 1 (`NOOSTUU` — Early, Bag: 82 | Clock: 23:28)

- **Played:** `E8 (B)OUT` (12, lv `NOSU`) — ✅ Optimal
- **Optimal:** `E8 (B)OUT` (12, lv `NOSU`)
- **Coaching:** Both engines agree that playing E8 (B)OUT to retain NOSU is optimal for maintaining balanced vowel-consonant distribution.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>E8 (B)OUT</code> (12) | Rack: <code>NOOSTUU</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: E8 (B)OUT](./boards/turn-01-E8-BOUT.svg)

</details>

### Turn 2 (`?HNNOSU` — Early, Bag: 72 | Clock: 21:10)

- **Played:** `H1 NOSH` (47, lv `?NU`) — Macondo: 🟡 Small (1.1%, -2.1 eq) | MAGPIE: 🟡 Small (1.9%, -3.8 eq)
- **Optimal:** `12B NONSUcH` (83)
- **Coaching:** Both engines flag H1 NOSH as a small mistake, preferring the higher-scoring 12B NONSUcH to clear the rack and secure the lead.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>12B NONSUcH</code> (83) | Rack: <code>?HNNOSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: 12B NONSUcH](./boards/turn-02-12B-NONSUcH.svg)

</details>

### Turn 3 (`?EFNQSU` — Early, Bag: 64 | Clock: 20:41)

- **Played:** `2F QU(OD)` (34, lv `?EFNS`) — Macondo: 🟠 Medium (3.1%, -6.0 eq) | MAGPIE: 🟠 Medium (3.5%, -7.3 eq)
- **Optimal:** `J6 FE` (30, lv `?NQSU`)
- **Coaching:** Both engines penalize 2F QU(OD) as a medium error, preferring to keep the Q for better board spots rather than dumping it for a low-scoring return.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>J6 FE</code> (30) | Rack: <code>?EFNQSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: J6 FE](./boards/turn-03-J6-FE.svg)

</details>

### Turn 4 (`?AEFNSS` — Early, Bag: 60 | Clock: 19:44)

- **Played:** `N1 SuNSAFE` (97) — Macondo: ✅ Optimal | MAGPIE: ❌ Large (16.4%)
- **Optimal (Macondo):** `N1 SuNSAFE` (97)
- **Optimal (MAGPIE):** `N2 FAStENS` (85)
- **Coaching:** Macondo rates N1 SuNSAFE as optimal, whereas MAGPIE treats the play with an asterisk as an unchallenged phony worth zero points and flags a large mistake.

<details>
<summary>Boards on Turn 4 — Macondo: <code>N1 SuNSAFE</code> (97) | MAGPIE: <code>N2 FAStENS</code> (85) | Rack: <code>?AEFNSS</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Macondo Optimal:** `N1 SuNSAFE` (97)

![Turn 4 Board (Macondo): N1 SuNSAFE](./boards/turn-04-N1-SuNSAFE.svg)

**MAGPIE Optimal:** `N2 FAStENS` (85)

![Turn 4 Board (MAGPIE): N2 FAStENS](./boards/turn-04-N2-FAStENS.svg)

</details>

### Turn 5 (`CEIILOS` — Early, Bag: 50)

- **Played:** `O7 LEI` (11, lv `CIOS`) — Macondo: 🟠 Medium (4.1%, -7.8 eq) | MAGPIE: 🟠 Medium (3.3%, -6.0 eq)
- **Optimal:** `O7 LOCIE` (23, lv `IS`)
- **Coaching:** Both engines identify O7 LEI as a medium mistake, preferring O7 LOCIE for stronger scoring and better leave retention.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>O7 LOCIE</code> (23) | Rack: <code>CEIILOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: O7 LOCIE](./boards/turn-05-O7-LOCIE.svg)

</details>

### Turn 6 (`CDEIOOS` — Middle, Bag: 40)

- **Played:** `H11 (D)IODE` (24, lv `COS`) — Macondo: 🟠 Medium (3.7%, -7.7 eq) | MAGPIE: 🟡 Small (2.0%, -3.3 eq)
- **Optimal (Macondo):** `5I (TA)O` (12, lv `CDEIOS`)
- **Optimal (MAGPIE):** `3M O(N)` (12, lv `CDEIOS`)
- **Coaching:** Macondo rates H11 (D)IODE as a medium mistake in favor of 5I (TA)O, while MAGPIE assesses it as a minor small error compared to 3M O(N).

<details>
<summary>Boards on Turn 6 — Macondo: <code>5I (TA)O</code> (12) | MAGPIE: <code>3M O(N)</code> (12) | Rack: <code>CDEIOOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

**Macondo Optimal:** `5I (TA)O` (12)

![Turn 6 Board (Macondo): 5I (TA)O](./boards/turn-06-5I-TAO.svg)

**MAGPIE Optimal:** `3M O(N)` (12)

![Turn 6 Board (MAGPIE): 3M O(N)](./boards/turn-06-3M-ON.svg)

</details>

### Turn 7 (`CFORRST` — Middle, Bag: 32 | Clock: 10:29)

- **Played:** `I13 F(I)R` (21, lv `CORST`) — Macondo: 🟡 Small (0.6%, -4.1 eq) | MAGPIE: 🟡 Small (2.0%, -8.4 eq)
- **Optimal:** `15A CROFTS` (47, lv `R`)
- **Coaching:** Both engines agree that I13 F(I)R is a small inaccuracy, missing the broader 15A CROFTS bingo opportunity.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>15A CROFTS</code> (47) | Rack: <code>CFORRST</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: 15A CROFTS](./boards/turn-07-15A-CROFTS.svg)

</details>

### Turn 8 (`CHJORST` — Middle, Bag: 26 | Clock: 8:45)

- **Played:** `14B JOT` (27, lv `CHRS`) — Macondo: 🟡 Small (1.7%, -4.3 eq) | MAGPIE: ❌ Large (7.6%, -9.9 eq)
- **Optimal:** `K8 JOTS` (42, lv `CHR`)
- **Coaching:** Macondo views 14B JOT as a minor small mistake, whereas MAGPIE penalizes it more heavily as a large error compared to K8 JOTS.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>K8 JOTS</code> (42) | Rack: <code>CHJORST</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: K8 JOTS](./boards/turn-08-K8-JOTS.svg)

</details>

### Turn 9 (`CHILRST` — Middle, Bag: 19 | Clock: 8:11)

- **Played:** `K6 LICHTS` (48, lv `R`) — ✅ Optimal
- **Optimal:** `K6 LICHTS` (48, lv `R`)
- **Coaching:** Both engines evaluate K6 LICHTS as the optimal play, utilizing the rack efficiently for a strong scoring turn.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>K6 LICHTS</code> (48) | Rack: <code>CHILRST</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: K6 LICHTS](./boards/turn-09-K6-LICHTS.svg)

</details>

### Turn 10 (`AEEELRY` — Middle, Bag: 10 | Clock: 5:32)

- **Played:** `7E AYE` (22, lv `EELR`) — Macondo: ✅ Optimal | MAGPIE: 🟠 Medium (5.2%)
- **Optimal (Macondo):** `7E AYE` (22, lv `EELR`)
- **Optimal (MAGPIE):** `10I YE(T)` (17, lv `AEELR`)
- **Coaching:** Macondo considers 7E AYE optimal, while MAGPIE prefers 10I YE(T) and flags the played move as a medium mistake.

<details>
<summary>Boards on Turn 10 — Macondo: <code>7E AYE</code> (22) | MAGPIE: <code>10I YE(T)</code> (17) | Rack: <code>AEEELRY</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `7E AYE` (22)

![Turn 10 Board (Macondo): 7E AYE](./boards/turn-10-7E-AYE.svg)

**MAGPIE Optimal:** `10I YE(T)` (17)

![Turn 10 Board (MAGPIE): 10I YE(T)](./boards/turn-10-10I-YET.svg)

</details>

### Turn 11 (`BEEGLNR` — EarlyPE, Bag: 3)

- **Played:** `9D B(O)NG` (21, lv `EELR`) — Macondo: 🟠 Medium (6.4%, +7.3 eq) | MAGPIE: ❌ Large (11.8%)
- **Optimal (Macondo):** `G10 R(U)B` (9, lv `EEGLN`)
- **Optimal (MAGPIE):** `9C EB(O)N` (13, lv `EGLR`)
- **Coaching:** Both engines mark 9D B(O)NG as a significant inaccuracy in the pre-endgame phase, with MAGPIE grading it as a large error and Macondo as a medium error.

<details>
<summary>Boards on Turn 11 — Macondo: <code>G10 R(U)B</code> (9) | MAGPIE: <code>9C EB(O)N</code> (13) | Rack: <code>BEEGLNR</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `G10 R(U)B` (9)

![Turn 11 Board (Macondo): G10 R(U)B](./boards/turn-11-G10-RUB.svg)

**MAGPIE Optimal:** `9C EB(O)N` (13)

![Turn 11 Board (MAGPIE): 9C EB(O)N](./boards/turn-11-9C-EBON.svg)

</details>

### Turn 12 (`CEEEELR` — Endgame, Bag: 0)

- **Played:** `M11 CREE(D)` (16, lv `EEL`) — ✅ Optimal
- **Optimal:** `M11 CREE(D)` (16, lv `EEL`)
- **Coaching:** Both engines validate M11 CREE(D) as the optimal endgame play to clear the remaining tiles.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>M11 CREE(D)</code> (16) | Rack: <code>CEEEELR</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: M11 CREE(D)](./boards/turn-12-M11-CREED.svg)

</details>

### Turn 13 (`EEL` — Endgame, Bag: 0)

- **Played:** `10A EEL` (7) — ✅ Optimal
- **Optimal:** `10A EEL` (7)
- **Coaching:** Both engines confirm 10A EEL as the optimal final play to empty the rack and conclude the game.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>10A EEL</code> (7) | Rack: <code>EEL</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: 10A EEL](./boards/turn-13-10A-EEL.svg)

</details>
