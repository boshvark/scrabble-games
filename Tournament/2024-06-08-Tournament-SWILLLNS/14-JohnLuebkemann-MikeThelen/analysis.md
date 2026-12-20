# Scrabble Game Analysis: John Luebkemann vs. Mike Thelen

- **Final Score:** John Luebkemann 331 – Mike Thelen 529
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 12 | 7 | 1.2% | 2/3/0 | 1.90 | 1950 | 4 |
| MAGPIE | MikeThelen | 12 | 7 | 1.3% | 2/1/1 | 1.90 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (82) | `AFIRSTU` | `H4 FAIT(O)URS` (65) | ✅ Optimal | ✅ Optimal | - |
| 2 | Early (73) | `AADFGRT` | `J6 FR(Y)` (17, lv `AADGT`) | 🟠 Medium: `10G G(R)AFT` (17, 6.6%) | ❌ Large: `10G G(R)AFT` (17, 7.3%) | 22:59 |
| 3 | Early (69) | `?AADGIT` | `L3 AGAToID` (79) | ✅ Optimal | ✅ Optimal | 21:04 |
| 4 | Early (58) | `EEGNUVW` | `11H (S)WUNG` (18, lv `EEV`) | ✅ Optimal | ✅ Optimal | 20:32 |
| 5 | Early (51) | `DEEEIUV` | `12J DUI` (22, lv `EEEV`) | 🟡 Small: `M6 EIDE` (23, 0.8%) | 🟡 Small: `2H VEE` (20, 1.3%) | 18:54 |
| 6 | Middle (45) | `AEEEKOV` | `N5 EVOKE` (31, lv `AE`) | ✅ Optimal | ✅ Optimal | - |
| 7 | Middle (38) | `AEEHIRS` | `1H EH` (24, lv `AEIRS`) | ✅ Optimal (`1D HIREES`, 45) | 🟡 Suboptimal: `1J ASHIER` (45, 0.3%) | - |
| 8 | Middle (34) | `AEEIORS` | `O7 ES` (32, lv `AEIOR`) | 🟡 Small: `7F OA(T)E(R)` (22, 2.0%) | 🟡 Small: `7F OA(T)E(R)` (22, 2.3%) | - |
| 9 | Middle (25) | `ABEINOR` | `O1 BRAIN` (26, lv `EO`) | 🟠 Medium: `O1 ROBIN` (26, 3.5%) | 🟠 Medium: `O1 ROBIN` (26, 4.2%) | 9:20 |
| 10 | Middle (16) | `EJORSTU` | `13G JOUSTER` (110) | ✅ Optimal | ✅ Optimal | 8:46 |
| 11 | EarlyPE (7) | `?CDEGLR` | `C2 GEL(I)D` (14, lv `?CR`) | 🟠 Medium: `C3 GL(I)DER` (18, +8 pts) | ✅ Optimal (`C2 REG(I)LD`, 20) | 4:59 |
| 12 | Endgame (0) | `?CEILRT` | `B5 (V)ERTICaL` (75) | ✅ Optimal | ✅ Optimal | - |

---

## High-Level Summary

Mike Thelen lost to John Luebkemann 331 to 529. The game featured multiple costly inaccuracies, with both engines registering a mistake index of 1.90 and several medium-to-large errors. Key turning points included failing to balance rack structures cleanly in the early game and dropping equity on sub-optimal leaves.

## Key Mistake Patterns & Top Takeaways

1. Prioritize smooth vowel-consonant distribution and robust leaves over low-scoring dump plays like J6 FR(Y), which incurred a large equity loss.
2. Track pre-endgame tile distributions carefully to avoid defensive tracking errors and maximize scoring avenues during transition phases.
3. Evaluate endgame rack combinations thoroughly to ensure optimal bingo placements or high-scoring closures are not left on the board.

## Clock & Time-Trouble Review

Clock usage remained steady throughout the match, with ample time preserved in the late stages and no time-trouble penalties incurred.

## Turn-by-Turn Coaching Notes

### Turn 1 (`AFIRSTU` — Early, Bag: 82)

- **Played:** `H4 FAIT(O)URS` (65) — ✅ Optimal
- **Optimal:** `H4 FAIT(O)URS` (65)
- **Coaching:** Both engines agree that H4 FAIT(O)URS is the optimal opening play for 65 points.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>H4 FAIT(O)URS</code> (65) | Rack: <code>AFIRSTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: H4 FAIT(O)URS](./boards/turn-01-H4-FAITOURS.svg)

</details>

### Turn 2 (`AADFGRT` — Early, Bag: 73 | Clock: 22:59)

- **Played:** `J6 FR(Y)` (17, lv `AADGT`) — Macondo: 🟠 Medium (6.6%, -14.3 eq) | MAGPIE: ❌ Large (7.3%)
- **Optimal:** `10G G(R)AFT` (17, lv `ADR`)
- **Coaching:** Playing J6 FR(Y) for 17 points leaves AADGT and incurs a large error; both engines prefer 10G G(R)AFT to retain better distribution.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>10G G(R)AFT</code> (17) | Rack: <code>AADFGRT</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: 10G G(R)AFT](./boards/turn-02-10G-GRAFT.svg)

</details>

### Turn 3 (`?AADGIT` — Early, Bag: 69 | Clock: 21:04)

- **Played:** `L3 AGAToID` (79) — ✅ Optimal
- **Optimal:** `L3 AGAToID` (79)
- **Coaching:** Both engines validate L3 AGAToID as the correct optimal play, using the blank efficiently for 79 points.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>L3 AGAToID</code> (79) | Rack: <code>?AADGIT</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: L3 AGAToID](./boards/turn-03-L3-AGAToID.svg)

</details>

### Turn 4 (`EEGNUVW` — Early, Bag: 58 | Clock: 20:32)

- **Played:** `11H (S)WUNG` (18, lv `EEV`) — ✅ Optimal
- **Optimal:** `11H (S)WUNG` (18, lv `EEV`)
- **Coaching:** Both engines mark 11H (S)WUNG as optimal, correctly managing the EEV leave.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>11H (S)WUNG</code> (18) | Rack: <code>EEGNUVW</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: 11H (S)WUNG](./boards/turn-04-11H-SWUNG.svg)

</details>

### Turn 5 (`DEEEIUV` — Early, Bag: 51 | Clock: 18:54)

- **Played:** `12J DUI` (22, lv `EEEV`) — Macondo: 🟡 Small (0.8%, -2.2 eq) | MAGPIE: 🟡 Small (1.3%, -2.9 eq)
- **Optimal (Macondo):** `M6 EIDE` (23, lv `EUV`)
- **Optimal (MAGPIE):** `2H VEE` (20, lv `DEIU`)
- **Coaching:** Macondo prefers M6 EIDE while MAGPIE prefers 2H VEE, but both engines agree that the played 12J DUI is a minor inaccuracy.

<details>
<summary>Boards on Turn 5 — Macondo: <code>M6 EIDE</code> (23) | MAGPIE: <code>2H VEE</code> (20) | Rack: <code>DEEEIUV</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

**Macondo Optimal:** `M6 EIDE` (23)

![Turn 5 Board (Macondo): M6 EIDE](./boards/turn-05-M6-EIDE.svg)

**MAGPIE Optimal:** `2H VEE` (20)

![Turn 5 Board (MAGPIE): 2H VEE](./boards/turn-05-2H-VEE.svg)

</details>

### Turn 6 (`AEEEKOV` — Middle, Bag: 45)

- **Played:** `N5 EVOKE` (31, lv `AE`) — ✅ Optimal
- **Optimal:** `N5 EVOKE` (31, lv `AE`)
- **Coaching:** Both engines agree on N5 EVOKE for 31 points as the exact optimal play.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>N5 EVOKE</code> (31) | Rack: <code>AEEEKOV</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: N5 EVOKE](./boards/turn-06-N5-EVOKE.svg)

</details>

### Turn 7 (`AEEHIRS` — Middle, Bag: 38)

- **Played:** `1H EH` (24, lv `AEIRS`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.3%, -0.6 eq)
- **Optimal (Macondo):** `1D HIREES` (45, lv `A`)
- **Optimal (MAGPIE):** `1J ASHIER` (45, lv `E`)
- **Coaching:** Macondo views 1D HIREES as optimal, while MAGPIE prefers 1J ASHIER; the played 1H EH is a slight sub-optimal loss of equity.

<details>
<summary>Boards on Turn 7 — Macondo: <code>1D HIREES</code> (45) | MAGPIE: <code>1J ASHIER</code> (45) | Rack: <code>AEEHIRS</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

**Macondo Optimal:** `1D HIREES` (45)

![Turn 7 Board (Macondo): 1D HIREES](./boards/turn-07-1D-HIREES.svg)

**MAGPIE Optimal:** `1J ASHIER` (45)

![Turn 7 Board (MAGPIE): 1J ASHIER](./boards/turn-07-1J-ASHIER.svg)

</details>

### Turn 8 (`AEEIORS` — Middle, Bag: 34)

- **Played:** `O7 ES` (32, lv `AEIOR`) — Macondo: 🟡 Small (2.0%, -14.2 eq) | MAGPIE: 🟡 Small (2.3%, -12.9 eq)
- **Optimal:** `7F OA(T)E(R)` (22, lv `EIRS`)
- **Coaching:** Both engines flag O7 ES as a small inaccuracy, preferring 7F OA(T)E(R) for better board control.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>7F OA(T)E(R)</code> (22) | Rack: <code>AEEIORS</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: 7F OA(T)E(R)](./boards/turn-08-7F-OATER.svg)

</details>

### Turn 9 (`ABEINOR` — Middle, Bag: 25 | Clock: 9:20)

- **Played:** `O1 BRAIN` (26, lv `EO`) — Macondo: 🟠 Medium (3.5%, -7.0 eq) | MAGPIE: 🟠 Medium (4.2%, -7.7 eq)
- **Optimal:** `O1 ROBIN` (26, lv `AE`)
- **Coaching:** Both engines agree that O1 BRAIN is a medium mistake compared to the optimal O1 ROBIN which leaves AE.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>O1 ROBIN</code> (26) | Rack: <code>ABEINOR</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: O1 ROBIN](./boards/turn-09-O1-ROBIN.svg)

</details>

### Turn 10 (`EJORSTU` — Middle, Bag: 16 | Clock: 8:46)

- **Played:** `13G JOUSTER` (110) — ✅ Optimal
- **Optimal:** `13G JOUSTER` (110)
- **Coaching:** Both engines confirm 13G JOUSTER for 110 points is the undisputed optimal play.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>13G JOUSTER</code> (110) | Rack: <code>EJORSTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: 13G JOUSTER](./boards/turn-10-13G-JOUSTER.svg)

</details>

### Turn 11 (`?CDEGLR` — EarlyPE, Bag: 7 | Clock: 4:59)

- **Played:** `C2 GEL(I)D` (14, lv `?CR`) — Macondo: 🟠 Medium (+8 pts, -8.2 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `C3 GL(I)DER` (18, lv `?C`)
- **Optimal (MAGPIE):** `C2 REG(I)LD` (20, lv `?C`)
- **Coaching:** Macondo favors C3 GL(I)DER while MAGPIE ranks C2 REG(I)LD as optimal; the played C2 GEL(I)D loses points or equity.

<details>
<summary>Boards on Turn 11 — Macondo: <code>C3 GL(I)DER</code> (18) | MAGPIE: <code>C2 REG(I)LD</code> (20) | Rack: <code>?CDEGLR</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `C3 GL(I)DER` (18)

![Turn 11 Board (Macondo): C3 GL(I)DER](./boards/turn-11-C3-GLIDER.svg)

**MAGPIE Optimal:** `C2 REG(I)LD` (20)

![Turn 11 Board (MAGPIE): C2 REG(I)LD](./boards/turn-11-C2-REGILD.svg)

</details>

### Turn 12 (`?CEILRT` — Endgame, Bag: 0)

- **Played:** `B5 (V)ERTICaL` (75) — ✅ Optimal
- **Optimal:** `B5 (V)ERTICaL` (75)
- **Coaching:** Both engines agree that B5 (V)ERTICaL is the optimal endgame closure for 75 points.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>B5 (V)ERTICaL</code> (75) | Rack: <code>?CEILRT</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: B5 (V)ERTICaL](./boards/turn-12-B5-VERTICaL.svg)

</details>
