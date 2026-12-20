# Scrabble Game Analysis: Mike Thelen vs. Barb Floyd

- **Final Score:** Mike Thelen 531 – Barb Floyd 254
- **Lexicon:** `CSW24`
- **Individual Engine Reports:** [Macondo (`v1.0.2-10-gdefa396b`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 14 | 6 | 0.3% | 6/0/2 | 3.20 | 1762 | 4 |
| MAGPIE | MikeThelen | 14 | 9 | 0.3% | 4/0/0 | 0.80 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | Early (86) | `ADEIQRU` | `8D QUERIDA` (104) | ✅ Optimal | ✅ Optimal |
| 2 | Early (77) | `DEELMTZ` | `J8 (A)DZ` (33, lv `EELMT`) | 🟡 Small: `J6 ZE(A)L` (33, 0.5%) | 🟡 Suboptimal: `J6 ZE(A)L` (33, 0.4%) |
| 3 | Early (72) | `EEJLMTU` | `D8 (Q)UEME` (32, lv `JLT`) | 🟡 Small: `12G EMUL(A)TE` (24, 0.9%) | 🟡 Small: `12G EMUL(A)TE` (24, 0.9%) |
| 4 | Early (66) | `ADEJLST` | `K5 JETS` (40, lv `ADL`) | 🟡 Small: `13B JADE` (42, 0.6%) | 🟡 Small: `M11 TAJ` (25, 1.5%) |
| 5 | Early (58) | `ADILNVY` | `M9 VINAL` (29, lv `DY`) | 🟡 Small: `13A AVIDLY` (44, 0.7%) | 🟡 Small: `13A AVIDLY` (44, 0.8%) |
| 6 | Early (51) | `DDEOSTY` | `13A DOYS` (33, lv `DET`) | 🟡 Small: `13A TODDY` (38, 0.4%) | 🟡 Small: `13B TODY` (34, 0.9%) |
| 7 | Middle (45) | `DEELNRT` | `6H REL(E)NTED` (63) | ✅ Optimal | ✅ Optimal |
| 8 | Middle (32) | `CIIOPRT` | `H10 TROPIC` (38, lv `I`) | ✅ Optimal | ✅ Optimal |
| 9 | Middle (23) | `AEFINOS` | `N8 OAF` (36, lv `EINS`) | ✅ Optimal | ✅ Optimal |
| 10 | Middle (17) | `?AEILNS` | `I6 (E)L(D)` (5, lv `?AEINS`) | ❌ Large: `B10 S(C)I(O)N` (22, 0.0%) | ✅ Optimal (`12C N(E)AL`, 19) |
| 11 | Middle (14) | `?AEINSU` | `H5 U(R)` (2, lv `?AEINS`) | ❌ Large: `15F pI(C)A(Y)UNES` (64, 0.0%) | ✅ Optimal (`15F pI(C)A(Y)UNES`, 64) |
| 12 | Middle (10) | `??AEINS` | `3B rEgINAS` (66) | 🟡 Small: `3B jANnIES` (66, +2 pts) | ✅ Optimal (`3B kAIzENS`, 66) |
| 13 | Endgame (0) | `EFHIKOR` | `B1 FO(r)KER` (28, lv `HI`) | ✅ Optimal | ✅ Optimal |
| 14 | Endgame (0) | `HI` | `M2 HI` (18) | ✅ Optimal | ✅ Optimal |

---

## High-Level Summary

Mike Thelen defeated Barb Floyd 531 to 254 in a lopsided match. Macondo flagged 2 large mistakes with an estimated ELO of 1762 and a mistake index of 3.20, while MAGPIE recorded a cleaner 0.80 mistake index with 0 large errors. The primary point losses stemmed from dumping tiles or failing to convert available high-scoring plays in the midgame before finishing with a comfortable win.

## Key Mistake Patterns & Top Takeaways

1. Prioritize capitalizing on high-scoring bingo opportunities like 15F pI(C)A(Y)UNES rather than holding power tiles for minimal point dumps.
2. Manage rack balance carefully when holding multiple vowels and consonants to avoid locking yourself out of optimal scoring lanes.
3. Maintain focus during the pre-endgame phase to ensure tile tracking and point conversion align with engine-optimal lines.

## Clock & Time-Trouble Review

No clock times were recorded for this match, so time management cannot be evaluated.

## Turn-by-Turn Coaching Notes

### Turn 1 (`ADEIQRU` — Early, Bag: 86)

- **Played:** `8D QUERIDA` (104) — ✅ Optimal
- **Optimal:** `8D QUERIDA` (104)
- **Coaching:** Both engines agree that 8D QUERIDA is the optimal opening play, securing 104 points and an empty leave.

### Turn 2 (`DEELMTZ` — Early, Bag: 77)

- **Played:** `J8 (A)DZ` (33, lv `EELMT`) — Macondo: 🟡 Small (0.5%, +0.4 eq) | MAGPIE: 🟡 Suboptimal (0.4%, +1.1 eq)
- **Optimal:** `J6 ZE(A)L` (33, lv `DEMT`)
- **Coaching:** Playing J8 (A)DZ scores 33 points with an EELMT leave; Macondo and MAGPIE slightly prefer J6 ZE(A)L for a better remaining balance.

### Turn 3 (`EEJLMTU` — Early, Bag: 72)

- **Played:** `D8 (Q)UEME` (32, lv `JLT`) — Macondo: 🟡 Small (0.9%, -2.9 eq) | MAGPIE: 🟡 Small (0.9%, -3.2 eq)
- **Optimal:** `12G EMUL(A)TE` (24, lv `J`)
- **Coaching:** Both engines evaluate D8 (Q)UEME as a small loss compared to exploring 12G EMUL(A)TE.

### Turn 4 (`ADEJLST` — Early, Bag: 66)

- **Played:** `K5 JETS` (40, lv `ADL`) — Macondo: 🟡 Small (0.6%, -6.0 eq) | MAGPIE: 🟡 Small (1.5%)
- **Optimal (Macondo):** `13B JADE` (42, lv `LST`)
- **Optimal (MAGPIE):** `M11 TAJ` (25, lv `DELS`)
- **Coaching:** Playing K5 JETS scores 40 points; Macondo and MAGPIE diverge on the optimal alternative but both assess the played line as a small inaccuracy.

### Turn 5 (`ADILNVY` — Early, Bag: 58)

- **Played:** `M9 VINAL` (29, lv `DY`) — Macondo: 🟡 Small (0.7%, -11.5 eq) | MAGPIE: 🟡 Small (0.8%, -13.3 eq)
- **Optimal:** `13A AVIDLY` (44, lv `N`)
- **Coaching:** M9 VINAL scores 29 points, with both engines favoring 13A AVIDLY for higher scoring output.

### Turn 6 (`DDEOSTY` — Early, Bag: 51)

- **Played:** `13A DOYS` (33, lv `DET`) — Macondo: 🟡 Small (0.4%, -10.4 eq) | MAGPIE: 🟡 Small (0.9%)
- **Optimal (Macondo):** `13A TODDY` (38, lv `ES`)
- **Optimal (MAGPIE):** `13B TODY` (34, lv `DES`)
- **Coaching:** 13A DOYS is played for 33 points; engines point to 13A TODDY or 13B TODY as superior alternatives.

### Turn 7 (`DEELNRT` — Middle, Bag: 45)

- **Played:** `6H REL(E)NTED` (63) — ✅ Optimal
- **Optimal:** `6H REL(E)NTED` (63)
- **Coaching:** Both engines agree on 6H REL(E)NTED as the optimal bingo, scoring 63 points with an empty leave.

### Turn 8 (`CIIOPRT` — Middle, Bag: 32)

- **Played:** `H10 TROPIC` (38, lv `I`) — ✅ Optimal
- **Optimal:** `H10 TROPIC` (38, lv `I`)
- **Coaching:** H10 TROPIC is unanimously validated by both engines as the optimal 38-point play.

### Turn 9 (`AEFINOS` — Middle, Bag: 23)

- **Played:** `N8 OAF` (36, lv `EINS`) — ✅ Optimal
- **Optimal:** `N8 OAF` (36, lv `EINS`)
- **Coaching:** N8 OAF is recognized by both engines as the optimal play, maintaining an EINS leave.

### Turn 10 (`?AEILNS` — Middle, Bag: 17)

- **Played:** `I6 (E)L(D)` (5, lv `?AEINS`) — Macondo: ❌ Large (0.0%, -36.2 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `B10 S(C)I(O)N` (22, lv `?AEL`)
- **Optimal (MAGPIE):** `12C N(E)AL` (19, lv `?EIS`)
- **Coaching:** Macondo flags I6 (E)L(D) as a large equity loss (-36.2 eq) compared to B10 S(C)I(O)N, while MAGPIE rates it as optimal.

<details>
<summary>Boards on Turn 10 — Macondo: <code>B10 S(C)I(O)N</code> (22) | MAGPIE: <code>12C N(E)AL</code> (19) | Rack: <code>?AEILNS</code></summary>

**Macondo Optimal:** `B10 S(C)I(O)N` (22)

![Turn 10 Board (Macondo): B10 S(C)I(O)N](./boards/turn-10-B10-SCION.svg)

**MAGPIE Optimal:** `12C N(E)AL` (19)

![Turn 10 Board (MAGPIE): 12C N(E)AL](./boards/turn-10-12C-NEAL.svg)

</details>

### Turn 11 (`?AEINSU` — Middle, Bag: 14)

- **Played:** `H5 U(R)` (2, lv `?AEINS`) — Macondo: ❌ Large (0.0%, -33.3 eq) | MAGPIE: ✅ Optimal
- **Optimal:** `15F pI(C)A(Y)UNES` (64)
- **Coaching:** Macondo assesses H5 U(R) as a large equity drop (-33.3 eq) by missing the available bingo at 15F pI(C)A(Y)UNES, whereas MAGPIE treats it as optimal.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>15F pI(C)A(Y)UNES</code> (64) | Rack: <code>?AEINSU</code></summary>

![Turn 11 Board: 15F pI(C)A(Y)UNES](./boards/turn-11-15F-pICAYUNES.svg)

</details>

### Turn 12 (`??AEINS` — Middle, Bag: 10)

- **Played:** `3B rEgINAS` (66) — Macondo: 🟡 Small (+2 pts, -2.2 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `3B jANnIES` (66)
- **Optimal (MAGPIE):** `3B kAIzENS` (66)
- **Coaching:** Playing 3B rEgINAS scores 66 points; Macondo prefers 3B jANnIES while MAGPIE rates the played move as optimal alongside 3B kAIzENS.

### Turn 13 (`EFHIKOR` — Endgame, Bag: 0)

- **Played:** `B1 FO(r)KER` (28, lv `HI`) — ✅ Optimal
- **Optimal:** `B1 FO(r)KER` (28, lv `HI`)
- **Coaching:** Both engines agree that B1 FO(r)KER is the optimal endgame play for 28 points.

### Turn 14 (`HI` — Endgame, Bag: 0)

- **Played:** `M2 HI` (18) — ✅ Optimal
- **Optimal:** `M2 HI` (18)
- **Coaching:** M2 HI is unanimously agreed upon as the optimal closing play to empty the rack.
