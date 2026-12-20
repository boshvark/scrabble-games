# Scrabble Game Analysis: Mike Thelen vs. Carl Johnson

- **Final Score:** Mike Thelen 435 – Carl Johnson 413
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 5 | 2.5% | 3/1/1 | 2.10 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ABEIOTV` | `8B OBVIATE` (82) | `8B OBVIATE` (82) | 0.0% | - | 24:51 |
| 2 | MikeThelen | Early (72) | `DEEJNNY` | `F6 JE(A)N` (27, lv `DENY`) | `F7 J(A)NNEYED` (75) | 17.8% | Large | 23:43 |
| 3 | MikeThelen | Early (62) | `?DEHNYZ` | `4A N(U)DZH` (38, lv `?EY`) | `4A N(U)DZH` (38, lv `?EY`) | 0.0% | - | 21:42 |
| 4 | MikeThelen | Early (52) | `?BEGIYY` | `12F BEIGY` (19, lv `?Y`) | `B12 Y(A)Y` (18, lv `?BEGI`) | 1.9% | Small | 18:54 |
| 5 | MikeThelen | Middle (44) | `?ALOOWY` | `L9 WA(X)Y` (34, lv `?LOO`) | `A12 A(V)OW` (33, lv `?LOY`) | 2.8% | Small | 18:29 |
| 6 | MikeThelen | Middle (38) | `??ALOOR` | `H1 fLOORAg(E)` (71) | `H1 fLOORAg(E)` (71) | 0.0% | - | 16:11 |
| 7 | MikeThelen | Middle (28) | `CFGIIOT` | `5G F(R)ICOT` (22, lv `GI`) | `5G F(R)ICOT` (22, lv `GI`) | 0.0% | - | 13:28 |
| 8 | MikeThelen | Middle (20) | `DEGIKRS` | `B12 D(A)K` (31) | `I3 KE(I)R` (28, lv `DGIS`) | 6.3% | Medium | 10:36 |
| 9 | MikeThelen | Middle (15) | `EGINRST` | `N2 RESTING` (76) | `N2 RESTING` (76) | 0.0% | - | 9:24 |
| 10 | MikeThelen | EarlyPE (5) | `EEFNRRU` | `5A U(S)E` (8) | `M12 ERNE` (13, lv `FRU`) | 0.9% | Small | 7:16 |
| 11 | MikeThelen | Endgame (0) | `AEEFNRR` | `E4 (H)E` (10, lv `AEFNRR`) | `M12 ERNE` (13, lv `AFR`) | +33 pts | None | 4:53 |
| 12 | MikeThelen | Endgame (0) | `AEFNRR` | `O1 FE` (17, lv `ANRR`) | `M12 ARF` (17, lv `ENR`) | +2 pts | None | - |

---

## High-Level Summary

MikeThelen defeated Carl Johnson 435-413 with an average win probability loss of 2.48% across 12 turns. The performance featured one large mistake and three small mistakes, yielding a mistake index of 2.1. Overall accuracy was solid, though unforced execution errors on specific rack management and scoring decisions created avoidable swings.

## Key Mistake Patterns & Top Takeaways

1. Prioritize deep board vision on high-value scoring plays, as missing a top-tier bingo like JANNEYED on turn 2 severely damages win equity.
2. Evaluate defensive implications and rack leaves carefully when deciding between dump plays and scoring options in congested board phases.
3. Maintain precise calculation during pre-endgame transitions to avoid ceding points on low-scoring dump moves.

## Clock & Time-Trouble Review

Time management was generally controlled with no moves played in time trouble (under 3:00 remaining). Clock usage was substantial on complex midgame turns, but no unforced errors stemmed directly from acute time pressure.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ABEIOTV` — Optimal | Clock: 24:51):** Played `8B OBVIATE` (82) vs. Optimal `8B OBVIATE` (82). Played 8B OBVIATE for 82 points, finding the optimal opening play to clear a heavy vowel-consonant mix for maximum immediate value.
- **Turn 2 (`DEEJNNY` — Large (17.8%, -44.6 eq) | Clock: 23:43):** Played `F6 JE(A)N` (27) vs. Optimal `F7 J(A)NNEYED` (75). Played F6 JE(A)N for 27 points, missing the optimal F7 J(A)NNEYED bingo for 75 points and losing significant equity.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>F7 J(A)NNEYED</code> (75) | Rack: <code>DEEJNNY</code></summary>

  ![Turn 2 Board: F7 J(A)NNEYED](../boards/turn-02-F7-JANNEYED.svg)

  </details>

- **Turn 3 (`?DEHNYZ` — Optimal | Clock: 21:42):** Played `4A N(U)DZH` (38) vs. Optimal `4A N(U)DZH` (38). Played 4A N(U)DZH for 38 points, matching the engine-optimal play to utilize the blank and maintain a flexible ?EY leave.
- **Turn 4 (`?BEGIYY` — Small (1.9%, -3.5 eq) | Clock: 18:54):** Played `12F BEIGY` (19) vs. Optimal `B12 Y(A)Y` (18). Played 12F BEIGY for 19 points, a small inaccuracy compared to B12 Y(A)Y due to suboptimal board positioning and leave retention.
- **Turn 5 (`?ALOOWY` — Small (2.8%, -5.2 eq) | Clock: 18:29):** Played `L9 WA(X)Y` (34) vs. Optimal `A12 A(V)OW` (33). Played L9 WA(X)Y for 34 points, a slight sub-optimal choice that left ?LOO instead of the cleaner ?LOY leave available via A12 A(V)OW.
- **Turn 6 (`??ALOOR` — Optimal | Clock: 16:11):** Played `H1 fLOORAg(E)` (71) vs. Optimal `H1 fLOORAg(E)` (71). Played H1 fLOORAg(E) for 71 points, executing the optimal double-blank bingo to clear the rack and seize the board.
- **Turn 7 (`CFGIIOT` — Optimal | Clock: 13:28):** Played `5G F(R)ICOT` (22) vs. Optimal `5G F(R)ICOT` (22). Played 5G F(R)ICOT for 22 points, correctly selecting the top-engine play to dump awkward consonants while keeping GI.
- **Turn 8 (`DEGIKRS` — Medium (6.3%) | Clock: 10:36):** Played `B12 D(A)K` (31) vs. Optimal `I3 KE(I)R` (28). Played B12 D(A)K for 31 points, a medium mistake that failed to capture the higher equity and board control offered by I3 KE(I)R.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>I3 KE(I)R</code> (28) | Rack: <code>DEGIKRS</code></summary>

  ![Turn 8 Board: I3 KE(I)R](../boards/turn-08-I3-KEIR.svg)

  </details>

- **Turn 9 (`EGINRST` — Optimal | Clock: 9:24):** Played `N2 RESTING` (76) vs. Optimal `N2 RESTING` (76). Played N2 RESTING for 76 points, executing the optimal bingo to secure a commanding win probability advantage in the late game.
- **Turn 10 (`EEFNRRU` — Small (0.9%) | Clock: 7:16):** Played `5A U(S)E` (8) vs. Optimal `M12 ERNE` (13). Played 5A U(S)E for 8 points, a small inaccuracy that lagged behind M12 ERNE in conversion efficiency.
- **Turn 11 (`AEEFNRR` — Suboptimal (+33 pts, -33.0 eq) | Clock: 4:53):** Played `E4 (H)E` (10) vs. Optimal `M12 ERNE` (13). Played E4 (H)E for 10 points in the endgame, foregoing the higher-scoring M12 ERNE option.
- **Turn 12 (`AEFNRR` — Suboptimal (+2 pts, -2.0 eq)):** Played `O1 FE` (17) vs. Optimal `M12 ARF` (17). Played O1 FE for 17 points, matching the equity of the optimal M12 ARF play to close out the game.
