# Scrabble Game Analysis: Mike Thelen vs. Frances Shaw

- **Final Score:** Mike Thelen 367 – Frances Shaw 482
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 3 | 2.0% | 4/6/1 | 4.80 | 1575 | 1 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `AEIMOTW` | `8G MOW` (16, lv `AEIT`) | `8H MIAOW` (28, lv `ET`) | 4.7% | Medium | 23:53 |
| 2 | MikeThelen | Early (79) | `ABEEIIT` | `6I TIBIAE` (18, lv `E`) | `9G ABET` (29, lv `EII`) | 3.3% | Medium | 21:53 |
| 3 | MikeThelen | Early (69) | `AEEJNUU` | `J8 EAU` (15, lv `EJNU`) | `L1 JANE` (42, lv `EUU`) | 4.5% | Medium | - |
| 4 | MikeThelen | Early (59) | `EFGJNSU` | `L2 JUG` (28, lv `EFNS`) | `13I JEF(E)S` (46, lv `GNU`) | 3.0% | Medium | 18:05 |
| 5 | MikeThelen | Early (54) | `CEFGNNS` | `(exch FCNG)` (0) | `N2 FENC(E)` (20, lv `GNS`) | 3.1% | Medium | 14:09 |
| 6 | MikeThelen | Early (51) | `BEINRST` | `H7 (YO)B` (8, lv `EINRST`) | `15H BRIN` (31, lv `EST`) | 2.8% | Small | - |
| 7 | MikeThelen | Middle (48) | `DEINRST` | `5C TINDERS` (73) | `5C TINDERS` (73) | 0.0% | - | - |
| 8 | MikeThelen | Middle (34) | `AILNNOV` | `8A VOL(T)` (21, lv `AINN`) | `15H VAIN` (34, lv `LNO`) | 0.8% | Small | 8:20 |
| 9 | MikeThelen | Middle (24) | `AEINNNZ` | `15G NAZI` (50, lv `ENN`) | `F1 INNE(D)` (8, lv `ANZ`) | 0.7% | Small | - |
| 10 | MikeThelen | Middle (16) | `AEEGNNX` | `M6 (A)X` (17, lv `AEEGNN`) | `F10 GEAN` (28, lv `ENX`) | 0.1% | Large | 3:46 |
| 11 | MikeThelen | Middle (12) | `AEEGNNW` | `H1 WAGE(R)` (30, lv `ENN`) | `H1 WAGE(R)` (30, lv `ENN`) | 0.0% | - | - |
| 12 | MikeThelen | EarlyPE (5) | `?EEINNR` | `12H REIN(V)ENt` (61) | `12E (PE)IN` (7, lv `?EENR`) | 1.4% | Small | - |
| 13 | MikeThelen | Endgame (0) | `CIOTU` | `12B COU(PE)` (18) | `N10 CU(N)IT` (26) | +11 pts | Medium | ⏱️ 1:45 |
| 14 | MikeThelen | Endgame (0) | `IT` | `J2 (H)IT` (10) | `J2 (H)IT` (10) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen lost to Frances Shaw 367-482 with an estimated ELO of 1575. The game featured multiple costly inaccuracies, characterized by six medium mistakes and one large mistake over 14 turns. Suboptimal rack management, weak scoring choices, and failing to protect the board state compromised win equity throughout the match.

## Key Mistake Patterns & Top Takeaways

1. Prioritize higher-scoring foundational plays like MIAOW or ABET over weak low-scoring openings that fail to contest the board.
2. Manage power tiles and low-density letter distributions carefully; avoid unnecessary exchanges or inefficient non-bingo drops when better scoring paths exist.
3. Execute precise pre-endgame tile tracking and count considerations to avoid bleeding win probability in tight endgame sequences.

## Clock & Time-Trouble Review

Clock management was generally adequate during the early and middle phases, though pace slowed significantly before entering time trouble on turn 13 with 1:45 remaining. Mistakes on late turns reflect standard time-pressure degradation rather than isolated early clock burning.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AEIMOTW` — Medium (4.7%, -11.1 eq) | Clock: 23:53):** Played `8G MOW` (16) vs. Optimal `8H MIAOW` (28). Playing 8G MOW for 16 missed the stronger 8H MIAOW, leaving cleaner equity on the board.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>8H MIAOW</code> (28) | Rack: <code>AEIMOTW</code></summary>

  ![Turn 1 Board: 8H MIAOW](../boards/turn-01-8H-MIAOW.svg)

  </details>

- **Turn 2 (`ABEEIIT` — Medium (3.3%, -7.9 eq) | Clock: 21:53):** Played `6I TIBIAE` (18) vs. Optimal `9G ABET` (29). 6I TIBIAE scored only 18 points and conceded board control compared to the optimal 9G ABET.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>9G ABET</code> (29) | Rack: <code>ABEEIIT</code></summary>

  ![Turn 2 Board: 9G ABET](../boards/turn-02-9G-ABET.svg)

  </details>

- **Turn 3 (`AEEJNUU` — Medium (4.5%, -9.2 eq)):** Played `J8 EAU` (15) vs. Optimal `L1 JANE` (42). Dropping J8 EAU for 15 left significant point value on the table versus L1 JANE.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>L1 JANE</code> (42) | Rack: <code>AEEJNUU</code></summary>

  ![Turn 3 Board: L1 JANE](../boards/turn-03-L1-JANE.svg)

  </details>

- **Turn 4 (`EFGJNSU` — Medium (3.0%, -6.6 eq) | Clock: 18:05):** Played `L2 JUG` (28) vs. Optimal `13I JEF(E)S` (46). L2 JUG for 28 missed the higher-scoring 13I JEF(E)S line which better preserved win equity.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>13I JEF(E)S</code> (46) | Rack: <code>EFGJNSU</code></summary>

  ![Turn 4 Board: 13I JEF(E)S](../boards/turn-04-13I-JEFES.svg)

  </details>

- **Turn 5 (`CEFGNNS` — Medium (3.1%) | Clock: 14:09):** Played `(exch FCNG)` (0) vs. Optimal `N2 FENC(E)` (20). Exchanging FCNG scored zero and discarded useful consonants when N2 FENC(E) was available.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>N2 FENC(E)</code> (20) | Rack: <code>CEFGNNS</code></summary>

  ![Turn 5 Board: N2 FENC(E)](../boards/turn-05-N2-FENCE.svg)

  </details>

- **Turn 6 (`BEINRST` — Small (2.8%, -9.4 eq)):** Played `H7 (YO)B` (8) vs. Optimal `15H BRIN` (31). H7 YO(B) for 8 points was too defensive; 15H BRIN kept better leaves and scoring potential.
- **Turn 7 (`DEINRST` — Optimal):** Played `5C TINDERS` (73) vs. Optimal `5C TINDERS` (73). 5C TINDERS was an optimal bingo play that maximized both score and leave utilization.
- **Turn 8 (`AILNNOV` — Small (0.8%, -11.1 eq) | Clock: 8:20):** Played `8A VOL(T)` (21) vs. Optimal `15H VAIN` (34). 8A VOLT for 21 points gave up too much equity compared to 15H VAIN.
- **Turn 9 (`AEINNNZ` — Small (0.7%, +28.1 eq)):** Played `15G NAZI` (50) vs. Optimal `F1 INNE(D)` (8). 15G NAZI scored 50 but bypassed more balanced defensive options in the late-bag phase.
- **Turn 10 (`AEEGNNX` — Large (0.1%, -39.1 eq) | Clock: 3:46):** Played `M6 (A)X` (17) vs. Optimal `F10 GEAN` (28). M6 AX for 17 was a large mistake missing F10 GEAN, severely dropping win equity.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>F10 GEAN</code> (28) | Rack: <code>AEEGNNX</code></summary>

  ![Turn 10 Board: F10 GEAN](../boards/turn-10-F10-GEAN.svg)

  </details>

- **Turn 11 (`AEEGNNW` — Optimal):** Played `H1 WAGE(R)` (30) vs. Optimal `H1 WAGE(R)` (30). H1 WAGER accurately matched the engine-optimal play for 30 points and a clean leave.
- **Turn 12 (`?EEINNR` — Small (1.4%, -14.3 eq)):** Played `12H REIN(V)ENt` (61) vs. Optimal `12E (PE)IN` (7). 12H REINVENT scored 61 in the pre-endgame, though simpler defensive leaves like 12E PEIN maintained better control.
- **Turn 13 (`CIOTU` — Medium (+11 pts) | Clock: 1:45 (Time Trouble)):** Played `12B COU(PE)` (18) vs. Optimal `N10 CU(N)IT` (26). 12B COUPE in time trouble missed N10 CUNIT, costing crucial spread in the endgame.

  <details>
  <summary>Board on Turn 13 — Optimal: <code>N10 CU(N)IT</code> (26) | Rack: <code>CIOTU</code></summary>

  ![Turn 13 Board: N10 CU(N)IT](../boards/turn-13-N10-CUNIT.svg)

  </details>

- **Turn 14 (`IT` — Optimal):** Played `J2 (H)IT` (10) vs. Optimal `J2 (H)IT` (10). J2 HIT accurately captured the remaining endgame points.
