# Scrabble Game Analysis: Mike Baker vs. Mike Thelen

- **Final Score:** Mike Baker 291 – Mike Thelen 495
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 5 | 2.8% | 4/1/2 | 3.30 | 1750 | 3 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (80) | `?CDEEFM` | `I8 FEM` (17, lv `?CDE`) | `5G F(R)EMD` (22, lv `?CE`) | 0.0% | - | 23:37 |
| 2 | MikeThelen | Early (74) | `?CDEGOS` | `11D SOCaGED` (79) | `11E CODGErS` (99) | 10.0% | Large | 21:47 |
| 3 | MikeThelen | Early (64) | `AAGRSTY` | `10I (M)AG` (13, lv `ARSTY`) | `13B SAGY` (41, lv `ART`) | 8.8% | Large | - |
| 4 | MikeThelen | Early (58) | `AEORSTY` | `13B TYRO` (41, lv `AES`) | `13B OATY` (38, lv `ERS`) | 3.0% | Small | 16:58 |
| 5 | MikeThelen | Early (50) | `AELORSU` | `H11 (G)ULAR` (21, lv `EOS`) | `6J (J)OUAL` (14, lv `ERS`) | 5.2% | Medium | 14:23 |
| 6 | MikeThelen | Middle (42) | `BDEEIOS` | `15H (R)EBODIES` (89) | `15H (R)EBODIES` (89) | 0.0% | - | 13:57 |
| 7 | MikeThelen | Middle (31) | `EKORUWW` | `14N WO` (22, lv `EKRUW`) | `L4 WOW` (35, lv `EKRU`) | 0.0% | - | - |
| 8 | MikeThelen | Middle (25) | `?EKORUW` | `C3 WRE(C)K` (38, lv `?OU`) | `1L WOKE` (57, lv `?RU`) | 1.5% | Small | 10:10 |
| 9 | MikeThelen | Middle (17) | `?FOOPUU` | `1M OOF` (23, lv `?PUU`) | `(exch FOOUU)` (0, lv `?P`) | 0.3% | Small | 9:10 |
| 10 | MikeThelen | Middle (11) | `?AAIPUU` | `M5 PIU` (13, lv `?AAU`) | `(exch AAIUU)` (0, lv `?P`) | 2.3% | Small | - |
| 11 | MikeThelen | EarlyPE (5) | `?AAHNTU` | `4F HA(B)U` (19, lv `?ANT`) | `4F HA(B)U` (19, lv `?ANT`) | 0.0% | - | 5:15 |
| 12 | MikeThelen | Endgame (0) | `?AENSTZ` | `A1 ZANiEST` (106) | `A1 ZANiEST` (106) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Mike Baker 495-291 over 12 turns. Engine metrics indicate an estimated ELO of 1750 with a mistake index of 3.3, featuring four small, one medium, and two large inaccuracies. Despite multiple costly tactical errors early on, secure late-game sequences and a decisive final bingo preserved the win.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal bingo and setup lines over defensive dumps; missing higher-scoring placements like CODGErS on turn 2 and SAGY on turn 3 severely degraded win equity.
2. Manage vowel-heavy and duplicate power-tile racks proactively via exchanges rather than dumping them inefficiently onto the board for low scores, as seen on turns 9 and 10.
3. Exploit open board geometry and triple-word lanes fully when holding power tiles like the blank, rather than settling for sub-optimal defensive scoring vectors.

## Clock & Time-Trouble Review

Clock management was generally steady, with no moves falling into severe time trouble (<= 3:00 remaining). Heavy clock usage occurred on complex mid-game board evaluations, notably spending 289 seconds on turn 4 and 235 seconds on turn 11.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`?CDEEFM` — Optimal | Clock: 23:37):** Played `I8 FEM` (17) vs. Optimal `5G F(R)EMD` (22). Played FEM for 17 points, slightly missing the 5G optimal play which maintained a better C-E leave and higher equity.
- **Turn 2 (`?CDEGOS` — Large (10.0%, -21.4 eq) | Clock: 21:47):** Played `11D SOCaGED` (79) vs. Optimal `11E CODGErS` (99). Played 11D SOCaGED for 79 points, registering a large mistake by failing to find the 99-point CODGErS line that cleared the rack entirely.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>11E CODGErS</code> (99) | Rack: <code>?CDEGOS</code></summary>

  ![Turn 2 Board: 11E CODGErS](../boards/turn-02-11E-CODGErS.svg)

  </details>

- **Turn 3 (`AAGRSTY` — Large (8.8%, -18.3 eq)):** Played `10I (M)AG` (13) vs. Optimal `13B SAGY` (41). Played 10I MAG for 13 points, a large error that sacrificed significant scoring and board presence compared to the 13B SAGY alternative.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>13B SAGY</code> (41) | Rack: <code>AAGRSTY</code></summary>

  ![Turn 3 Board: 13B SAGY](../boards/turn-03-13B-SAGY.svg)

  </details>

- **Turn 4 (`AEORSTY` — Small (3.0%, -5.9 eq) | Clock: 16:58):** Played `13B TYRO` (41) vs. Optimal `13B OATY` (38). Played 13B TYRO for 41 points, a small inaccuracy that kept a slightly inferior leave compared to the OATY candidate.
- **Turn 5 (`AELORSU` — Medium (5.2%, -9.5 eq) | Clock: 14:23):** Played `H11 (G)ULAR` (21) vs. Optimal `6J (J)OUAL` (14). Played H11 GULAR for 21 points, representing a medium mistake that missed structural options like 6J JOUAL.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>6J (J)OUAL</code> (14) | Rack: <code>AELORSU</code></summary>

  ![Turn 5 Board: 6J (J)OUAL](../boards/turn-05-6J-JOUAL.svg)

  </details>

- **Turn 6 (`BDEEIOS` — Optimal | Clock: 13:57):** Played `15H (R)EBODIES` (89) vs. Optimal `15H (R)EBODIES` (89). Played 15H REBODIES for 89 points, executing the optimal board-clearing play to lock down the game state.
- **Turn 7 (`EKORUWW` — Optimal):** Played `14N WO` (22) vs. Optimal `L4 WOW` (35). Played 14N WO for 22 points, a minor deviation from the L4 WOW placement which extracted higher immediate value.
- **Turn 8 (`?EKORUW` — Small (1.5%, -27.9 eq) | Clock: 10:10):** Played `C3 WRE(C)K` (38) vs. Optimal `1L WOKE` (57). Played C3 WRECK for 38 points, a small mistake that left major points on the board compared to 1L WOKE.
- **Turn 9 (`?FOOPUU` — Small (0.3%, -0.6 eq) | Clock: 9:10):** Played `1M OOF` (23) vs. Optimal `(exch FOOUU)` (0). Played 1M OOF for 23 points, registering a small error by dumping duplicate vowels instead of utilizing a clean tile exchange.
- **Turn 10 (`?AAIPUU` — Small (2.3%, -16.8 eq)):** Played `M5 PIU` (13) vs. Optimal `(exch AAIUU)` (0). Played M5 PIU for 13 points, a small mistake that failed to clear dead vowel weight through an exchange.
- **Turn 11 (`?AAHNTU` — Optimal | Clock: 5:15):** Played `4F HA(B)U` (19) vs. Optimal `4F HA(B)U` (19). Played 4F HABU for 19 points, safely executing the optimal pre-endgame line to retain the blank and structural consonants.
- **Turn 12 (`?AENSTZ` — Optimal):** Played `A1 ZANiEST` (106) vs. Optimal `A1 ZANiEST` (106). Played A1 ZANiEST for 106 points, perfectly executing the optimal endgame bingo to seal the victory.
