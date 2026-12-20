# Scrabble Game Analysis: Joey Mallick vs. Mike Thelen

- **Final Score:** Joey Mallick 339 – Mike Thelen 548
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 6 | 0.1% | 5/1/0 | 1.50 | 2050 | 4 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (82) | `AEHIRSW` | `9G WEARISH` (83) | `9G WEARISH` (83) | 0.0% | - | 23:45 |
| 2 | MikeThelen | Early (70) | `ADEJLNR` | `5K J(A)R` (20, lv `ADELN`) | `6J JA(K)ER` (34, lv `DLN`) | 0.0% | - | 21:09 |
| 3 | MikeThelen | Early (64) | `?ADELNO` | `1H bONDA(B)LE` (149) | `1H uNDOA(B)LE` (149) | 0.0% | - | 17:40 |
| 4 | MikeThelen | Early (54) | `AGIIORT` | `2G GIRO` (14, lv `AIT`) | `J3 TRAGI` (21, lv `IO`) | 0.4% | Small | 14:32 |
| 5 | MikeThelen | Middle (48) | `AAEGIMT` | `J5 AM` (21, lv `AEGIT`) | `J4 GAM` (23, lv `AEIT`) | 0.4% | Small | 12:29 |
| 6 | MikeThelen | Middle (43) | `AEGISTY` | `4D GASEITY` (82) | `4D GASEITY` (82) | 0.0% | - | 12:03 |
| 7 | MikeThelen | Middle (30) | `?ACDEIU` | `A12 AIDE` (26, lv `?CU`) | `11A D(E)CIdUAE` (70) | 0.0% | Small | 9:26 |
| 8 | MikeThelen | Middle (21) | `?CEFIOU` | `O6 FE(U)` (6, lv `?CIOU`) | `B3 (P)OUF` (17, lv `?CEI`) | 0.0% | Medium | 7:23 |
| 9 | MikeThelen | Middle (15) | `?CIOOTU` | `2A COT` (20, lv `?IOU`) | `2A COT` (20, lv `?IOU`) | 0.0% | - | - |
| 10 | MikeThelen | Middle (9) | `?GIOTTU` | `J8 T(R)OUTInG` (60) | `2L T(O)OT` (16, lv `?GIU`) | -0.0% | Small | - |
| 11 | MikeThelen | Endgame (0) | `DINNOSZ` | `15G ZIN(G)` (42) | `15E DOZIN(G)` (51) | +1 pts | Small | ⏱️ 1:10 |
| 12 | MikeThelen | Endgame (0) | `DNOS` | `O10 NODS` (24) | `O10 NODS` (24) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Joey Mallick 548 to 339 with an estimated ELO performance of 2050 and a mistake index of 1.5 across 12 turns. The player converted 4 available bingos, including a massive 149-point play on turn 3, but accumulated five small mistakes and one medium inaccuracy. Time trouble on the clock in the late game contributed to suboptimal endgame execution.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal bingo placements and board control over defensive dumps, as seen in turn 7 when failing to play DECIDUAE cost 44 points of equity and 11 spread.
2. Manage power tiles and low-scoring dumps carefully in the pre-endgame phase; on turn 8, playing FEU for 6 points surrendered significant equity compared to POUF.
3. Monitor clock allocation closely to avoid heavy time expenditure and subsequent inaccuracies during complex endgame permutations.

## Clock & Time-Trouble Review

Clock usage was generally heavy throughout the match, culminating in severe time trouble on turn 11 with only 1 minute and 10 seconds remaining. The time pressure directly contributed to inaccuracies in the endgame sequence, such as playing ZING instead of DOZING.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AEHIRSW` — Optimal | Clock: 23:45):** Played `9G WEARISH` (83) vs. Optimal `9G WEARISH` (83). WEARISH played for 83 points sets a strong opening tone while maintaining a clean board state.
- **Turn 2 (`ADEJLNR` — Optimal | Clock: 21:09):** Played `5K J(A)R` (20) vs. Optimal `6J JA(K)ER` (34). JAR played for 20 points correctly dumps awkward consonant-heavy letters while preserving flexibility.
- **Turn 3 (`?ADELNO` — Optimal | Clock: 17:40):** Played `1H bONDA(B)LE` (149) vs. Optimal `1H uNDOA(B)LE` (149). BONDBALE played for 149 points capitalizes on the blank tile to secure a massive scoring bingo.
- **Turn 4 (`AGIIORT` — Small (0.4%, -2.6 eq) | Clock: 14:32):** Played `2G GIRO` (14) vs. Optimal `J3 TRAGI` (21). GIRO played for 14 points is a minor inaccuracy; TRAGI was superior for board dynamics and scoring.
- **Turn 5 (`AAEGIMT` — Small (0.4%, -3.8 eq) | Clock: 12:29):** Played `J5 AM` (21) vs. Optimal `J4 GAM` (23). AM played for 21 points is a slight slip compared to GAM, missing out on optimal rack-clearing synergy.
- **Turn 6 (`AEGISTY` — Optimal | Clock: 12:03):** Played `4D GASEITY` (82) vs. Optimal `4D GASEITY` (82). GASEITY played for 82 points is an engine-top play that maximizes scoring and leaves an empty rack.
- **Turn 7 (`?ACDEIU` — Small (0.0%, -10.6 eq) | Clock: 9:26):** Played `A12 AIDE` (26) vs. Optimal `11A D(E)CIdUAE` (70). AIDE played for 26 points misses the higher-scoring bingo DECIDUAE, losing significant equity.
- **Turn 8 (`?CEFIOU` — Medium (0.0%, -18.8 eq) | Clock: 7:23):** Played `O6 FE(U)` (6) vs. Optimal `B3 (P)OUF` (17). FEU played for 6 points is a medium mistake; POUF offered much better board utility and tile retention.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>B3 (P)OUF</code> (17) | Rack: <code>?CEFIOU</code></summary>

  ![Turn 8 Board: B3 (P)OUF](../boards/turn-08-B3-POUF.svg)

  </details>

- **Turn 9 (`?CIOOTU` — Optimal):** Played `2A COT` (20) vs. Optimal `2A COT` (20). COT played for 20 points appropriately manages the tight board state with no loss in win probability.
- **Turn 10 (`?GIOTTU` — Small (-0.0%, -4.7 eq)):** Played `J8 T(R)OUTInG` (60) vs. Optimal `2L T(O)OT` (16). TROUTING played for 60 points secures a late bingo, though minor equity was sacrificed relative to defensive alternatives.
- **Turn 11 (`DINNOSZ` — Small (+1 pts) | Clock: 1:10 (Time Trouble)):** Played `15G ZIN(G)` (42) vs. Optimal `15E DOZIN(G)` (51). ZING played for 42 points under-scores DOZING by 9 points while operating under severe time trouble.
- **Turn 12 (`DNOS` — Optimal):** Played `O10 NODS` (24) vs. Optimal `O10 NODS` (24). NODS played for 24 points cleanly closes out the game in the final endgame sequence.
