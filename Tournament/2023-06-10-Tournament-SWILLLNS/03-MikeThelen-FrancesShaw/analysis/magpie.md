# Scrabble Game Analysis: Mike Thelen vs. Frances Shaw

- **Final Score:** Mike Thelen 367 – Frances Shaw 482
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 3 | 2.1% | 5/4/0 | 3.00 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `AEIMOTW` | `8G MOW` (16) | `8D MIAOW` (26, lv `ET`) | 4.3% | Medium | 23:53 |
| 2 | MikeThelen | Early (79) | `ABEEIIT` | `6I TIBIAE` (18, lv `E`) | `9G ABET` (29, lv `EII`) | 1.9% | Small | 21:53 |
| 3 | MikeThelen | Early (69) | `AEEJNUU` | `J8 EAU` (15, lv `EJNU`) | `L1 JANE` (42, lv `EUU`) | 5.7% | Medium | - |
| 4 | MikeThelen | Early (59) | `EFGJNSU` | `L2 JUG` (28, lv `EFNS`) | `13I JEF(E)S` (46, lv `GNU`) | 2.3% | Small | 18:05 |
| 5 | MikeThelen | Early (54) | `CEFGNNS` | `(exch FCNG)` (0) | `N2 FENC(E)` (20, lv `GNS`) | 2.6% | Small | 14:09 |
| 6 | MikeThelen | Early (51) | `BEINRST` | `H7 (YO)B` (8) | `15H BRIN` (31, lv `EST`) | 4.9% | Medium | - |
| 7 | MikeThelen | Middle (48) | `DEINRST` | `5C TINDERS` (73) | `5C TINDERS` (73) | 0.0% | - | - |
| 8 | MikeThelen | Middle (34) | `AILNNOV` | `8A VOL(T)` (21, lv `AINN`) | `15H VAIN` (34, lv `LNO`) | 1.1% | Small | 8:20 |
| 9 | MikeThelen | Middle (24) | `AEINNNZ` | `15G NAZI` (50, lv `ENN`) | `F1 INNE(D)` (8, lv `ANZ`) | 1.7% | Small | - |
| 10 | MikeThelen | Middle (16) | `AEEGNNX` | `M6 (A)X` (17) | `12L (V)ANE` (8, lv `EGNX`) | 4.4% | Medium | 3:46 |
| 11 | MikeThelen | Middle (12) | `AEEGNNW` | `H1 WAGE(R)` (30, lv `ENN`) | `H1 NEWE(R)` (27, lv `AGN`) | 0.0% | - | - |
| 12 | MikeThelen | EarlyPE (5) | `?EEINNR` | `12H REIN(V)ENt` (61) | `9L (T)INE` (5, lv `?ENR`) | 0.1% | None | - |
| 13 | MikeThelen | Endgame (0) | `CIOTU` | `12B COU(PE)` (18, lv `IT`) | `N10 CU(N)IT` (26, lv `O`) | +11 pts | None | ⏱️ 1:45 |
| 14 | MikeThelen | Endgame (0) | `IT` | `J2 (H)IT` (10) | `J2 (H)IT` (10) | 0.0% | - | - |

---

## High-Level Summary

Mike Thelen lost to Frances Shaw 367 to 482 in an NWL23 match featuring numerous tactical inaccuracies. The engine evaluation notes four medium mistakes and five small mistakes, yielding a mistake index of 3.0. Suboptimal rack management early on and uneven tempo control prevented mounting an effective comeback.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-equity openings like MIAOW on turn 1 rather than settling for low-scoring plays that ruin rack leaves and concede early tempo.
2. Manage the clock more evenly across the middle game to avoid rushing complex endgame counting and precision plays under time pressure.
3. Balance vowel and consonant distributions carefully when dumping or exchanging tiles to avoid leaving redundant letters like double Ns or heavy hooks.

## Clock & Time-Trouble Review

Clock management was uneven, with heavy time spent on turns 4, 8, and 10 draining the clock before entering severe time trouble on turn 13 with only 1:45 remaining.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AEIMOTW` — Medium (4.3%) | Clock: 23:53):** Played `8G MOW` (16) vs. Optimal `8D MIAOW` (26). Playing 8G MOW for 16 leaves ET, whereas 8D MIAOW leaves the same ET while scoring 26 points and retaining better board flexibility.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>8D MIAOW</code> (26) | Rack: <code>AEIMOTW</code></summary>

  ![Turn 1 Board: 8D MIAOW](../boards/turn-01-8D-MIAOW.svg)

  </details>

- **Turn 2 (`ABEEIIT` — Small (1.9%, -4.7 eq) | Clock: 21:53):** Played `6I TIBIAE` (18) vs. Optimal `9G ABET` (29). 6I TIBIAE scores 18 while dumping down to E, missing the higher-scoring 9G ABET which preserves three vowels for better drawing potential.
- **Turn 3 (`AEEJNUU` — Medium (5.7%, -12.2 eq)):** Played `J8 EAU` (15) vs. Optimal `L1 JANE` (42). J8 EAU drops 15 points into a low-return spot instead of developing L1 JANE for 42 points and a balanced EUU leave.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>L1 JANE</code> (42) | Rack: <code>AEEJNUU</code></summary>

  ![Turn 3 Board: L1 JANE](../boards/turn-03-L1-JANE.svg)

  </details>

- **Turn 4 (`EFGJNSU` — Small (2.3%, -6.2 eq) | Clock: 18:05):** Played `L2 JUG` (28) vs. Optimal `13I JEF(E)S` (46). L2 JUG scores 28 and keeps EFNS, whereas 13I JEFES maximizes scoring at 46 points while maintaining a cleaner GNU leave.
- **Turn 5 (`CEFGNNS` — Small (2.6%) | Clock: 14:09):** Played `(exch FCNG)` (0) vs. Optimal `N2 FENC(E)` (20). Exchanging FCNG for 0 points manages a clumsy structure, though N2 FENCE offered a 20-point play keeping GNS.
- **Turn 6 (`BEINRST` — Medium (4.9%)):** Played `H7 (YO)B` (8) vs. Optimal `15H BRIN` (31). H7 (YO)B scores 8 and stalls development, whereas 15H BRIN yields 31 points and keeps a strong EST leave.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>15H BRIN</code> (31) | Rack: <code>BEINRST</code></summary>

  ![Turn 6 Board: 15H BRIN](../boards/turn-06-15H-BRIN.svg)

  </details>

- **Turn 7 (`DEINRST` — Optimal):** Played `5C TINDERS` (73) vs. Optimal `5C TINDERS` (73). 5C TINDERS is a clean, optimal bingo capturing 73 points and emptying the rack entirely.
- **Turn 8 (`AILNNOV` — Small (1.1%, -9.8 eq) | Clock: 8:20):** Played `8A VOL(T)` (21) vs. Optimal `15H VAIN` (34). 8A VOLT scores 21 with a minor loss in equity compared to 15H VAIN which generates 34 points and retains LNO.
- **Turn 9 (`AEINNNZ` — Small (1.7%, +26.5 eq)):** Played `15G NAZI` (50) vs. Optimal `F1 INNE(D)` (8). 15G NAZI scores 50 points, keeping ENN on a dwindling board where defensive control is paramount.
- **Turn 10 (`AEEGNNX` — Medium (4.4%) | Clock: 3:46):** Played `M6 (A)X` (17) vs. Optimal `12L (V)ANE` (8). M6 AX scores 17 points but misses the defensive line of 12L VANE or the development potential of F10 GEAN.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>12L (V)ANE</code> (8) | Rack: <code>AEEGNNX</code></summary>

  ![Turn 10 Board: 12L (V)ANE](../boards/turn-10-12L-VANE.svg)

  </details>

- **Turn 11 (`AEEGNNW` — Optimal):** Played `H1 WAGE(R)` (30) vs. Optimal `H1 NEWE(R)` (27). H1 WAGER is an accurate 30-point play that secures a solid 3-point equity gain over NEWER.
- **Turn 12 (`?EEINNR` — Suboptimal (0.1%)):** Played `12H REIN(V)ENt` (61) vs. Optimal `9L (T)INE` (5). 12H REINVENT scores 61 points cleanly in the pre-endgame phase, maintaining optimal win equity.
- **Turn 13 (`CIOTU` — Suboptimal (+11 pts, -11.0 eq) | Clock: 1:45 (Time Trouble)):** Played `12B COU(PE)` (18) vs. Optimal `N10 CU(N)IT` (26). 12B COUPE scores 18 under time trouble (1:45 remaining), slightly trailing the optimal N10 CUNIT line.
- **Turn 14 (`IT` — Optimal):** Played `J2 (H)IT` (10) vs. Optimal `J2 (H)IT` (10). J2 (H)IT executes the final 10-point outplay cleanly to close the game.
