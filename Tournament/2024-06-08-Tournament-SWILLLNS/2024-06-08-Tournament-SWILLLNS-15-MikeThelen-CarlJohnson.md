# Scrabble Game Analysis: Mike Thelen vs. Carl Johnson

- **Final Score:** Mike Thelen 435 – Carl Johnson 413
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 4 | 2.5% | 5/1/2 | 3.50 | 1730 | 4 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ABEIOTV` | `8B OBVIATE` (82) | `8B OBVIATE` (82) | 0.0% | - | 24:51 |
| 3 | MikeThelen | Early (72) | `DEEJNNY` | `F6 JE(A)N` (27, lv `DENY`) | `F7 J(A)NNEYED` (75) | 17.4% | Large | 23:43 |
| 5 | MikeThelen | Early (62) | `?DEHNYZ` | `4A N(U)DZH` (38, lv `?EY`) | `4A N(U)DZH` (38, lv `?EY`) | 0.0% | - | 21:42 |
| 7 | MikeThelen | Early (52) | `?BEGIYY` | `12F BEIGY` (19, lv `?Y`) | `B12 Y(A)Y` (18, lv `?BEGI`) | 1.2% | Small | 18:54 |
| 9 | MikeThelen | Middle (44) | `?ALOOWY` | `L9 WA(X)Y` (34, lv `?LOO`) | `A12 A(V)OW` (33, lv `?LOY`) | 3.5% | Medium | 18:29 |
| 11 | MikeThelen | Middle (38) | `??ALOOR` | `H1 fLOORAg(E)` (71) | `H1 fLOORAg(E)` (71) | 0.0% | - | 16:11 |
| 13 | MikeThelen | Middle (28) | `CFGIIOT` | `5G F(R)ICOT` (22, lv `GI`) | `5G F(R)ICOT` (22, lv `GI`) | 0.0% | - | 13:28 |
| 15 | MikeThelen | Middle (20) | `DEGIKRS` | `B12 D(A)K` (31, lv `EGIRS`) | `B12 R(A)KE` (35, lv `DGIS`) | 2.4% | Small | 10:36 |
| 17 | MikeThelen | Middle (15) | `EGINRST` | `N2 RESTING` (76) | `N1 RESTING` (76) | 0.3% | Small | 9:24 |
| 19 | MikeThelen | EarlyPE (5) | `EEFNRRU` | `5A U(S)E` (8, lv `EFNRR`) | `M12 ERNE` (13, lv `FRU`) | 0.4% | Small | 7:16 |
| 21 | MikeThelen | Endgame (0) | `AEEFNRR` | `E4 (H)E` (10) | `M12 ERNE` (13) | +33 pts | Large | 4:53 |
| 23 | MikeThelen | Endgame (0) | `AEFNRR` | `O1 FE` (17) | `M12 ARF` (17) | +2 pts | Small | - |

---

## High-Level Summary

MikeThelen defeated Carl Johnson 435-413 with an estimated ELO of 1730 and a mistake index of 3.50. The performance featured one large early accuracy drop on turn 3 and a costly endgame miscalculation on turn 21, offset by several optimal bingo executions. Time management remained steady throughout, with all moves executed outside of formal time trouble.

## Key Mistake Patterns & Top Takeaways

1. Verify complex extension options before playing low-scoring partial anagrams, as missing a 75-point bingo like JANNEYED on turn 3 severely damages win probability.
2. Pay attention to endgame out-play valuations and precise tile placements, as minor placement errors like turn 21 cost crucial spread points.
3. Maintain tracking discipline on remaining letters during the pre-endgame phase to optimize leave retention and board closing.

## Clock & Time-Trouble Review

Clock usage was well-paced, with remaining time dropping from 24:51 down to 4:53 by the endgame without ever breaching the 3-minute time trouble threshold. Turn decisions averaged over a minute of thought time on complex turns without inducing panic-driven errors.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ABEIOTV` — Optimal | Clock: 24:51):** Played `8B OBVIATE` (82) vs. Optimal `8B OBVIATE` (82). Played the top-equity opening bingo OBVIATE for 82 points, instantly establishing optimal board control and clearing the entire rack.
- **Turn 3 (`DEEJNNY` — Large (17.4%, -40.8 eq) | Clock: 23:43):** Played `F6 JE(A)N` (27) vs. Optimal `F7 J(A)NNEYED` (75). Played JE(A)N for 27 points, missing the optimal 75-point bingo J(A)NNEYED and incurring a large equity loss of 40.79.
- **Turn 5 (`?DEHNYZ` — Optimal | Clock: 21:42):** Played `4A N(U)DZH` (38) vs. Optimal `4A N(U)DZH` (38). Correctly executed N(U)DZH for 38 points using the blank, retaining a strong ?EY leave and holding the top engine evaluation.
- **Turn 7 (`?BEGIYY` — Small (1.2%, -1.9 eq) | Clock: 18:54):** Played `12F BEIGY` (19) vs. Optimal `B12 Y(A)Y` (18). Played BEIGY for 19 points, a small inaccuracy compared to Y(A)Y due to suboptimal handling of the duplicate Y tiles.
- **Turn 9 (`?ALOOWY` — Medium (3.5%, -6.5 eq) | Clock: 18:29):** Played `L9 WA(X)Y` (34) vs. Optimal `A12 A(V)OW` (33). Played WA(X)Y for 34 points, committing a medium-sized error by failing to find A12 A(V)OW which offered better defensive leave equity.
- **Turn 11 (`??ALOOR` — Optimal | Clock: 16:11):** Played `H1 fLOORAg(E)` (71) vs. Optimal `H1 fLOORAg(E)` (71). Played fLOORAg(E) for 71 points, accurately capitalizing on the double-blank rack to lock down the top-scoring bingo option.
- **Turn 13 (`CFGIIOT` — Optimal | Clock: 13:28):** Played `5G F(R)ICOT` (22) vs. Optimal `5G F(R)ICOT` (22). Played F(R)ICOT for 22 points, executing the optimal defensive consonants-heavy placement to manage the CFGIIOT rack.
- **Turn 15 (`DEGIKRS` — Small (2.4%, -2.9 eq) | Clock: 10:36):** Played `B12 D(A)K` (31) vs. Optimal `B12 R(A)KE` (35). Played D(A)K for 31 points, a small error that sacrificed 4 points and lower win equity compared to the optimal R(A)KE.
- **Turn 17 (`EGINRST` — Small (0.3%, --2.5 eq) | Clock: 9:24):** Played `N2 RESTING` (76) vs. Optimal `N1 RESTING` (76). Played RESTING at N2 for 76 points, a minor coordinate inaccuracy compared to N1 that slightly impacted equity without losing the bingo.
- **Turn 19 (`EEFNRRU` — Small (0.4%, --0.4 eq) | Clock: 7:16):** Played `5A U(S)E` (8) vs. Optimal `M12 ERNE` (13). Played U(S)E for 8 points in the pre-endgame phase, a small preference deviation from ERNE that preserved redundant scoring flexibility.
- **Turn 21 (`AEEFNRR` — Large (+33 pts) | Clock: 4:53):** Played `E4 (H)E` (10) vs. Optimal `M12 ERNE` (13). Played (H)E for 10 points in the endgame, committing a large 33-point spread loss by failing to execute the higher-scoring ERNE line.
- **Turn 23 (`AEFNRR` — Small (+2 pts)):** Played `O1 FE` (17) vs. Optimal `M12 ARF` (17). Played FE for 17 points in the closing endgame sequence, conceding a minor 2-point spread loss relative to the optimal ARF placement.
