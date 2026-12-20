# Scrabble Game Analysis: Mike Thelen vs. Carl Johnson

- **Final Score:** Mike Thelen 435 – Carl Johnson 413
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 12 | 4 | 2.5% | 5/1/2 | 3.50 | 1730 | 4 |
| MAGPIE | MikeThelen | 12 | 5 | 2.5% | 3/1/1 | 2.10 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `ABEIOTV` | `8B OBVIATE` (82) | ✅ Optimal | ✅ Optimal | 24:51 |
| 2 | Early (72) | `DEEJNNY` | `F6 JE(A)N` (27, lv `DENY`) | ❌ Large: `F7 J(A)NNEYED` (75, 17.4%) | ❌ Large: `F7 J(A)NNEYED` (75, 17.8%) | 23:43 |
| 3 | Early (62) | `?DEHNYZ` | `4A N(U)DZH` (38, lv `?EY`) | ✅ Optimal | ✅ Optimal | 21:42 |
| 4 | Early (52) | `?BEGIYY` | `12F BEIGY` (19, lv `?Y`) | 🟡 Small: `B12 Y(A)Y` (18, 1.2%) | 🟡 Small: `B12 Y(A)Y` (18, 1.9%) | 18:54 |
| 5 | Middle (44) | `?ALOOWY` | `L9 WA(X)Y` (34, lv `?LOO`) | 🟠 Medium: `A12 A(V)OW` (33, 3.5%) | 🟡 Small: `A12 A(V)OW` (33, 2.8%) | 18:29 |
| 6 | Middle (38) | `??ALOOR` | `H1 fLOORAg(E)` (71) | ✅ Optimal | ✅ Optimal | 16:11 |
| 7 | Middle (28) | `CFGIIOT` | `5G F(R)ICOT` (22, lv `GI`) | ✅ Optimal | ✅ Optimal | 13:28 |
| 8 | Middle (20) | `DEGIKRS` | `B12 D(A)K` (31, lv `EGIRS`) | 🟡 Small: `B12 R(A)KE` (35, 2.4%) | 🟠 Medium: `I3 KE(I)R` (28, 6.3%) | 10:36 |
| 9 | Middle (15) | `EGINRST` | `N2 RESTING` (76) | 🟡 Small: `N1 RESTING` (76, 0.3%) | ✅ Optimal | 9:24 |
| 10 | EarlyPE (5) | `EEFNRRU` | `5A U(S)E` (8, lv `EFNRR`) | 🟡 Small: `M12 ERNE` (13, 0.4%) | 🟡 Small: `M12 ERNE` (13, 0.9%) | 7:16 |
| 11 | Endgame (0) | `AEEFNRR` | `E4 (H)E` (10, lv `AEFNRR`) | ❌ Large: `M12 ERNE` (13, +33 pts) | 🟡 Suboptimal: `M12 ERNE` (13, +33 pts) | 4:53 |
| 12 | Endgame (0) | `AEFNRR` | `O1 FE` (17, lv `ANRR`) | 🟡 Small: `M12 ARF` (17, +2 pts) | 🟡 Suboptimal: `M12 ARF` (17, +2 pts) | - |

---

## High-Level Summary

Mike Thelen defeated Carl Johnson 435-413 in a 12-turn game characterized by several costly tactical inaccuracies across both engines. Macondo flagged 5 small, 1 medium, and 2 large mistakes with an estimated ELO of 1730, while MAGPIE recorded 3 small, 1 medium, and 1 large mistake. Despite securing the win, the player missed critical scoring opportunities and conversion lines in the midgame and endgame phases.

## Key Mistake Patterns & Top Takeaways

1. Prioritize deep board vision when holding heavy power tiles; missing F7 J(A)NNEYED cost 48 points and a massive equity swing.
2. Manage pre-endgame transitions more accurately by dumping dead weight rather than burying awkward leaves like AEEFNRR into low-scoring dump plays.
3. Exercise caution with endgame tile tracking to ensure outplay values and dump efficiencies match optimal engine sequencing.

## Clock & Time-Trouble Review

Clock management was clean throughout, with the player maintaining over four minutes remaining by the endgame phase. No time-trouble mistakes occurred under the 3:00 threshold.

## Turn-by-Turn Coaching Notes

### Turn 1 (`ABEIOTV` — Early, Bag: 86 | Clock: 24:51)

- **Played:** `8B OBVIATE` (82) — ✅ Optimal
- **Optimal:** `8B OBVIATE` (82)
- **Coaching:** 8B OBVIATE is an optimal opening play, establishing solid board control and burning the bulky opening rack cleanly.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>8B OBVIATE</code> (82) | Rack: <code>ABEIOTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 8B OBVIATE](./boards/turn-01-8B-OBVIATE.svg)

</details>

### Turn 2 (`DEEJNNY` — Early, Bag: 72 | Clock: 23:43)

- **Played:** `F6 JE(A)N` (27, lv `DENY`) — Macondo: ❌ Large (17.4%, -40.8 eq) | MAGPIE: ❌ Large (17.8%, -44.6 eq)
- **Optimal:** `F7 J(A)NNEYED` (75)
- **Coaching:** F6 JE(A)N is a large mistake, sacrificing 48 points and severe equity compared to the optimal F7 J(A)NNEYED bingo line.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>F7 J(A)NNEYED</code> (75) | Rack: <code>DEEJNNY</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: F7 J(A)NNEYED](./boards/turn-02-F7-JANNEYED.svg)

</details>

### Turn 3 (`?DEHNYZ` — Early, Bag: 62 | Clock: 21:42)

- **Played:** `4A N(U)DZH` (38, lv `?EY`) — ✅ Optimal
- **Optimal:** `4A N(U)DZH` (38, lv `?EY`)
- **Coaching:** 4A N(U)DZH plays out the awkward Z and H tiles optimally while retaining a flexible question-mark leave.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>4A N(U)DZH</code> (38) | Rack: <code>?DEHNYZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: 4A N(U)DZH](./boards/turn-03-4A-NUDZH.svg)

</details>

### Turn 4 (`?BEGIYY` — Early, Bag: 52 | Clock: 18:54)

- **Played:** `12F BEIGY` (19, lv `?Y`) — Macondo: 🟡 Small (1.2%, -1.9 eq) | MAGPIE: 🟡 Small (1.9%, -3.5 eq)
- **Optimal:** `B12 Y(A)Y` (18, lv `?BEGI`)
- **Coaching:** 12F BEIGY is a small accuracy loss; both engines slightly prefer the low-scoring B12 Y(A)Y setup to preserve better letters.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>B12 Y(A)Y</code> (18) | Rack: <code>?BEGIYY</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: B12 Y(A)Y](./boards/turn-04-B12-YAY.svg)

</details>

### Turn 5 (`?ALOOWY` — Middle, Bag: 44 | Clock: 18:29)

- **Played:** `L9 WA(X)Y` (34, lv `?LOO`) — Macondo: 🟠 Medium (3.5%, -6.5 eq) | MAGPIE: 🟡 Small (2.8%, -5.2 eq)
- **Optimal:** `A12 A(V)OW` (33, lv `?LOY`)
- **Coaching:** L9 WA(X)Y dumps the awkward X tile acceptably, though Macondo flags this as a medium mistake while MAGPIE rates it a small loss compared to A12 A(V)OW.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>A12 A(V)OW</code> (33) | Rack: <code>?ALOOWY</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: A12 A(V)OW](./boards/turn-05-A12-AVOW.svg)

</details>

### Turn 6 (`??ALOOR` — Middle, Bag: 38 | Clock: 16:11)

- **Played:** `H1 fLOORAg(E)` (71) — ✅ Optimal
- **Optimal:** `H1 fLOORAg(E)` (71)
- **Coaching:** H1 fLOORAg(E) is an optimal, highly rewarding bingo that fully utilizes both blanks to dominate the board.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>H1 fLOORAg(E)</code> (71) | Rack: <code>??ALOOR</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: H1 fLOORAg(E)](./boards/turn-06-H1-fLOORAgE.svg)

</details>

### Turn 7 (`CFGIIOT` — Middle, Bag: 28 | Clock: 13:28)

- **Played:** `5G F(R)ICOT` (22, lv `GI`) — ✅ Optimal
- **Optimal:** `5G F(R)ICOT` (22, lv `GI`)
- **Coaching:** 5G F(R)ICOT is an optimal defensive placement that correctly conserves the G and I vowels.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>5G F(R)ICOT</code> (22) | Rack: <code>CFGIIOT</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: 5G F(R)ICOT](./boards/turn-07-5G-FRICOT.svg)

</details>

### Turn 8 (`DEGIKRS` — Middle, Bag: 20 | Clock: 10:36)

- **Played:** `B12 D(A)K` (31, lv `EGIRS`) — Macondo: 🟡 Small (2.4%, -2.9 eq) | MAGPIE: 🟠 Medium (6.3%)
- **Optimal (Macondo):** `B12 R(A)KE` (35, lv `DGIS`)
- **Optimal (MAGPIE):** `I3 KE(I)R` (28, lv `DGIS`)
- **Coaching:** B12 D(A)K is a minor inaccuracy; Macondo prefers B12 R(A)KE for a better leave, while MAGPIE flags a medium loss favoring I3 KE(I)R.

<details>
<summary>Boards on Turn 8 — Macondo: <code>B12 R(A)KE</code> (35) | MAGPIE: <code>I3 KE(I)R</code> (28) | Rack: <code>DEGIKRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

**Macondo Optimal:** `B12 R(A)KE` (35)

![Turn 8 Board (Macondo): B12 R(A)KE](./boards/turn-08-B12-RAKE.svg)

**MAGPIE Optimal:** `I3 KE(I)R` (28)

![Turn 8 Board (MAGPIE): I3 KE(I)R](./boards/turn-08-I3-KEIR.svg)

</details>

### Turn 9 (`EGINRST` — Middle, Bag: 15 | Clock: 9:24)

- **Played:** `N2 RESTING` (76) — Macondo: 🟡 Small (0.3%, +2.5 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `N1 RESTING` (76)
- **Optimal (MAGPIE):** `N2 RESTING` (76)
- **Coaching:** N2 RESTING scores heavily and executes the bingo cleanly, with engines split only minutely between N2 and N1 placements.

<details>
<summary>Boards on Turn 9 — Macondo: <code>N1 RESTING</code> (76) | MAGPIE: <code>N2 RESTING</code> (76) | Rack: <code>EGINRST</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `N1 RESTING` (76)

![Turn 9 Board (Macondo): N1 RESTING](./boards/turn-09-N1-RESTING.svg)

**MAGPIE Optimal:** `N2 RESTING` (76)

![Turn 9 Board (MAGPIE): N2 RESTING](./boards/turn-09-N2-RESTING.svg)

</details>

### Turn 10 (`EEFNRRU` — EarlyPE, Bag: 5 | Clock: 7:16)

- **Played:** `5A U(S)E` (8, lv `EFNRR`) — Macondo: 🟡 Small (0.4%, +0.4 eq) | MAGPIE: 🟡 Small (0.9%)
- **Optimal:** `M12 ERNE` (13, lv `FRU`)
- **Coaching:** 5A U(S)E is a minor positional play that keeps the endgame conversion moving forward under tight bag conditions.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>M12 ERNE</code> (13) | Rack: <code>EEFNRRU</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: M12 ERNE](./boards/turn-10-M12-ERNE.svg)

</details>

### Turn 11 (`AEEFNRR` — Endgame, Bag: 0 | Clock: 4:53)

- **Played:** `E4 (H)E` (10, lv `AEFNRR`) — Macondo: ❌ Large (+33 pts) | MAGPIE: 🟡 Suboptimal (+33 pts, -33.0 eq)
- **Optimal:** `M12 ERNE` (13, lv `AFR`)
- **Coaching:** E4 (H)E is a large mistake in the endgame phase, dropping 33 points of equity compared to M12 ERNE.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>M12 ERNE</code> (13) | Rack: <code>AEEFNRR</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: M12 ERNE](./boards/turn-11-M12-ERNE.svg)

</details>

### Turn 12 (`AEFNRR` — Endgame, Bag: 0)

- **Played:** `O1 FE` (17, lv `ANRR`) — Macondo: 🟡 Small (+2 pts) | MAGPIE: 🟡 Suboptimal (+2 pts, -2.0 eq)
- **Optimal:** `M12 ARF` (17, lv `ENR`)
- **Coaching:** O1 FE plays a standard endgame out-tile maneuver, matching the point value of M12 ARF but leaving a slightly inferior letter balance.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>M12 ARF</code> (17) | Rack: <code>AEFNRR</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: M12 ARF](./boards/turn-12-M12-ARF.svg)

</details>
