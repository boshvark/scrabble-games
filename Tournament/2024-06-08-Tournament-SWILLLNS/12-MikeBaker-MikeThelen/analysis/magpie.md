# Scrabble Game Analysis: Mike Baker vs. Mike Thelen

- **Final Score:** Mike Baker 291 – Mike Thelen 495
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 3 | 3.7% | 5/1/2 | 3.50 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (80) | `?CDEEFM` | `I8 FEM` (17, lv `?CDE`) | `5G F(R)EMD` (22, lv `?CE`) | 0.9% | Small | 23:37 |
| 2 | MikeThelen | Early (74) | `?CDEGOS` | `11D SOCaGED*` (0) | `11E CODGErS` (99) | 21.1% | Large | 21:47 |
| 3 | MikeThelen | Early (64) | `AAGRSTY` | `10I (M)AG` (13) | `13B SAGY` (41, lv `ART`) | 10.4% | Large | - |
| 4 | MikeThelen | Early (58) | `AEORSTY` | `13B TYRO` (41, lv `AES`) | `13B OATY` (38, lv `ERS`) | 2.6% | Small | 16:58 |
| 5 | MikeThelen | Early (50) | `AELORSU` | `H11 (G)ULAR` (21, lv `EOS`) | `6J (J)OUAL` (14, lv `ERS`) | 4.2% | Medium | 14:23 |
| 6 | MikeThelen | Middle (42) | `BDEEIOS` | `15H (R)EBODIES` (89) | `15H (R)EBODIES` (89) | 0.0% | - | 13:57 |
| 7 | MikeThelen | Middle (31) | `EKORUWW` | `14N WO` (22, lv `EKRUW`) | `L4 WOW` (35, lv `EKRU`) | 0.7% | Small | - |
| 8 | MikeThelen | Middle (25) | `?EKORUW` | `C3 WRE(C)K` (38) | `1L WOKE` (57, lv `?RU`) | 2.4% | Small | 10:10 |
| 9 | MikeThelen | Middle (17) | `?FOOPUU` | `1M OOF` (23, lv `?PUU`) | `(exch FOOPUU)` (0, lv `?`) | 0.1% | None | 9:10 |
| 10 | MikeThelen | Middle (11) | `?AAIPUU` | `M5 PIU` (13) | `(exch AAIUU)` (0, lv `?P`) | 2.4% | Small | - |
| 11 | MikeThelen | EarlyPE (5) | `?AAHNTU` | `4F HA(B)U` (19, lv `?ANT`) | `B1 UTA` (11, lv `?AHN`) | 0.0% | - | 5:15 |
| 12 | MikeThelen | Endgame (0) | `?AENSTZ` | `A1 ZANiEST` (106) | `A1 ZANiEST` (106) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Mike Baker 495-291 in a 12-turn game using NWL23. Despite finishing with a high win percentage, the player committed multiple costly inaccuracies, including two large errors and one medium mistake. The primary turning points involved an unchallenged phony on turn two and a missed scoring opportunity on turn three.

## Key Mistake Patterns & Top Takeaways

1. Verify the validity of high-scoring plays before committing them to the board, as attempting an unchallenged phony like SOCAGED* on turn two results in a severe zero-point penalty and loss of turn.
2. Prioritize optimal board development over passive plays; missing lines like 13B SAGY on turn three squandered critical scoring and board positioning equity.
3. Manage the tile tracking and rack leaves effectively in the pre-endgame phase to set up high-conversion plays like the game-ending ZANIEST bingo.

## Clock & Time-Trouble Review

Clock usage was steady overall, with no moves falling into formal time trouble (under three minutes). The heaviest time expenditure occurred on turn 11 with 235 seconds spent, but this did not trigger immediate time-pressure errors.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`?CDEEFM` — Small (0.9%, -1.9 eq) | Clock: 23:37):** Played `I8 FEM` (17) vs. Optimal `5G F(R)EMD` (22). Played I8 FEM for 17 points, missing the optimal 5G FREMD which yielded 22 points and a superior leave.
- **Turn 2 (`?CDEGOS` — Large (21.1%) | Clock: 21:47):** Played `11D SOCaGED*` (0) vs. Optimal `11E CODGErS` (99). Played an unchallenged phony 11D SOCAGED* for 0 points, missing 11E CODGErS for 99 points and heavily damaging win equity.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>11E CODGErS</code> (99) | Rack: <code>?CDEGOS</code></summary>

  ![Turn 2 Board: 11E CODGErS](../boards/turn-02-11E-CODGErS.svg)

  </details>

- **Turn 3 (`AAGRSTY` — Large (10.4%)):** Played `10I (M)AG` (13) vs. Optimal `13B SAGY` (41). Played 10I MAG for 13 points instead of 13B SAGY for 41 points, failing to capitalize on open board geometry.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>13B SAGY</code> (41) | Rack: <code>AAGRSTY</code></summary>

  ![Turn 3 Board: 13B SAGY](../boards/turn-03-13B-SAGY.svg)

  </details>

- **Turn 4 (`AEORSTY` — Small (2.6%, -5.6 eq) | Clock: 16:58):** Played `13B TYRO` (41) vs. Optimal `13B OATY` (38). Played 13B TYRO for 41 points, a small inaccuracy compared to taking 13B OATY for 38 points with a better leave.
- **Turn 5 (`AELORSU` — Medium (4.2%, -7.4 eq) | Clock: 14:23):** Played `H11 (G)ULAR` (21) vs. Optimal `6J (J)OUAL` (14). Played H11 GULAR for 21 points, a medium mistake that missed 6J JOUAL and left a suboptimal vowel-heavy distribution.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>6J (J)OUAL</code> (14) | Rack: <code>AELORSU</code></summary>

  ![Turn 5 Board: 6J (J)OUAL](../boards/turn-05-6J-JOUAL.svg)

  </details>

- **Turn 6 (`BDEEIOS` — Optimal | Clock: 13:57):** Played `15H (R)EBODIES` (89) vs. Optimal `15H (R)EBODIES` (89). Played the optimal 15H REBODIES for 89 points, clearing the rack entirely and securing a commanding win probability.
- **Turn 7 (`EKORUWW` — Small (0.7%, -8.1 eq)):** Played `14N WO` (22) vs. Optimal `L4 WOW` (35). Played 14N WO for 22 points, missing the optimal L4 WOW for 35 points to maximize score and board access.
- **Turn 8 (`?EKORUW` — Small (2.4%) | Clock: 10:10):** Played `C3 WRE(C)K` (38) vs. Optimal `1L WOKE` (57). Played C3 WRECK for 38 points, a small loss compared to 1L WOKE for 57 points in the triple-word lane.
- **Turn 9 (`?FOOPUU` — Suboptimal (0.1%, -8.4 eq) | Clock: 9:10):** Played `1M OOF` (23) vs. Optimal `(exch FOOPUU)` (0). Played 1M OOF for 23 points, maintaining a reasonable equity profile while holding heavy duplicates in the bag-light phase.
- **Turn 10 (`?AAIPUU` — Small (2.4%)):** Played `M5 PIU` (13) vs. Optimal `(exch AAIUU)` (0). Played M5 PIU for 13 points, a small error compared to an exchange to clear heavy duplicate vowels from the rack.
- **Turn 11 (`?AAHNTU` — Optimal | Clock: 5:15):** Played `4F HA(B)U` (19) vs. Optimal `B1 UTA` (11). Played 4F HABU for 19 points, securing a solid transition into the endgame phase with adequate tempo.
- **Turn 12 (`?AENSTZ` — Optimal):** Played `A1 ZANiEST` (106) vs. Optimal `A1 ZANiEST` (106). Played the optimal endgame bingo A1 ZANIEST for 106 points, cleanly closing out the victory.
