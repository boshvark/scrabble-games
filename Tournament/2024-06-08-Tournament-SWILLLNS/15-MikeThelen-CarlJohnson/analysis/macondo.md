# Scrabble Game Analysis: Mike Thelen vs. Carl Johnson

- **Final Score:** Mike Thelen 435 – Carl Johnson 413
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 4 | 2.5% | 5/1/2 | 3.50 | 1730 | 4 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ABEIOTV` | `8B OBVIATE` (82) | `8B OBVIATE` (82) | 0.0% | - | 24:51 |
| 2 | MikeThelen | Early (72) | `DEEJNNY` | `F6 JE(A)N` (27, lv `DENY`) | `F7 J(A)NNEYED` (75) | 17.4% | Large | 23:43 |
| 3 | MikeThelen | Early (62) | `?DEHNYZ` | `4A N(U)DZH` (38, lv `?EY`) | `4A N(U)DZH` (38, lv `?EY`) | 0.0% | - | 21:42 |
| 4 | MikeThelen | Early (52) | `?BEGIYY` | `12F BEIGY` (19, lv `?Y`) | `B12 Y(A)Y` (18, lv `?BEGI`) | 1.2% | Small | 18:54 |
| 5 | MikeThelen | Middle (44) | `?ALOOWY` | `L9 WA(X)Y` (34, lv `?LOO`) | `A12 A(V)OW` (33, lv `?LOY`) | 3.5% | Medium | 18:29 |
| 6 | MikeThelen | Middle (38) | `??ALOOR` | `H1 fLOORAg(E)` (71) | `H1 fLOORAg(E)` (71) | 0.0% | - | 16:11 |
| 7 | MikeThelen | Middle (28) | `CFGIIOT` | `5G F(R)ICOT` (22, lv `GI`) | `5G F(R)ICOT` (22, lv `GI`) | 0.0% | - | 13:28 |
| 8 | MikeThelen | Middle (20) | `DEGIKRS` | `B12 D(A)K` (31, lv `EGIRS`) | `B12 R(A)KE` (35, lv `DGIS`) | 2.4% | Small | 10:36 |
| 9 | MikeThelen | Middle (15) | `EGINRST` | `N2 RESTING` (76) | `N1 RESTING` (76) | 0.3% | Small | 9:24 |
| 10 | MikeThelen | EarlyPE (5) | `EEFNRRU` | `5A U(S)E` (8, lv `EFNRR`) | `M12 ERNE` (13, lv `FRU`) | 0.4% | Small | 7:16 |
| 11 | MikeThelen | Endgame (0) | `AEEFNRR` | `E4 (H)E` (10) | `M12 ERNE` (13) | +33 pts | Large | 4:53 |
| 12 | MikeThelen | Endgame (0) | `AEFNRR` | `O1 FE` (17) | `M12 ARF` (17) | +2 pts | Small | - |

---

## High-Level Summary

MikeThelen defeated Carl Johnson 435-413 in a twelve-turn match characterized by an estimated ELO of 1730 and a mistake index of 3.5. Despite finding four bingos and converting early power plays, the execution featured multiple medium and large inaccuracies that compressed the spread. Major precision errors on turns two, five, and eleven prevented a more decisive victory.

## Key Mistake Patterns & Top Takeaways

1. Verify complex bingo extensions and high-value board positions thoroughly; missing JANNEYED on turn two cost 48 points and significant win equity.
2. Balance immediate scoring with leave quality and defensive positioning, as seen on turn five where WAXY dumped prime letters instead of stabilizing the rack.
3. Calculate endgame point differentials and out-tribute scenarios precisely to avoid giving up crucial spread advantages during the final plays.

## Clock & Time-Trouble Review

Clock usage was steady throughout the match, with remaining time dropping from 24:51 to 4:53 by the endgame phase. No moves were executed under strict time trouble (under three minutes), indicating that mistakes stemmed from calculation errors rather than clock pressure.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ABEIOTV` — Optimal | Clock: 24:51):** Played `8B OBVIATE` (82) vs. Optimal `8B OBVIATE` (82). Played OBVIATE on 8B for 82 points, leaving an empty rack and capturing maximum value from the opening play without error.
- **Turn 2 (`DEEJNNY` — Large (17.4%, -40.8 eq) | Clock: 23:43):** Played `F6 JE(A)N` (27) vs. Optimal `F7 J(A)NNEYED` (75). Played JE(A)N for 27 points instead of the optimal J(A)NNEYED for 75, committing a large mistake by missing a substantial bingo opportunity.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>F7 J(A)NNEYED</code> (75) | Rack: <code>DEEJNNY</code></summary>

  ![Turn 2 Board: F7 J(A)NNEYED](../boards/turn-02-F7-JANNEYED.svg)

  </details>

- **Turn 3 (`?DEHNYZ` — Optimal | Clock: 21:42):** Played `4A N(U)DZH` (38) vs. Optimal `4A N(U)DZH` (38). Played N(U)DZH for 38 points with a blank and a strong leave, correctly executing the top candidate.
- **Turn 4 (`?BEGIYY` — Small (1.2%, -1.9 eq) | Clock: 18:54):** Played `12F BEIGY` (19) vs. Optimal `B12 Y(A)Y` (18). Played BEIGY for 19 points, a small inaccuracy compared to playing Y(A)Y which preserved a better vowel-consonant balance.
- **Turn 5 (`?ALOOWY` — Medium (3.5%, -6.5 eq) | Clock: 18:29):** Played `L9 WA(X)Y` (34) vs. Optimal `A12 A(V)OW` (33). Played WA(X)Y for 34 points, a medium mistake that failed to optimize the leave compared to A(V)OW.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>A12 A(V)OW</code> (33) | Rack: <code>?ALOOWY</code></summary>

  ![Turn 5 Board: A12 A(V)OW](../boards/turn-05-A12-AVOW.svg)

  </details>

- **Turn 6 (`??ALOOR` — Optimal | Clock: 16:11):** Played `H1 fLOORAg(E)` (71) vs. Optimal `H1 fLOORAg(E)` (71). Played fLOORAg(E) for 71 points using both blanks to secure the top-tier bingo candidate cleanly.
- **Turn 7 (`CFGIIOT` — Optimal | Clock: 13:28):** Played `5G F(R)ICOT` (22) vs. Optimal `5G F(R)ICOT` (22). Played F(R)ICOT for 22 points, executing the optimal defensive and scoring move to manage awkward letters.
- **Turn 8 (`DEGIKRS` — Small (2.4%, -2.9 eq) | Clock: 10:36):** Played `B12 D(A)K` (31) vs. Optimal `B12 R(A)KE` (35). Played D(A)K for 31 points, a small error that sacrificed equity compared to R(A)KE.
- **Turn 9 (`EGINRST` — Small (0.3%, +2.5 eq) | Clock: 9:24):** Played `N2 RESTING` (76) vs. Optimal `N1 RESTING` (76). Played RESTING for 76 points, a minor coordinate sub-optimality that still secured the core bingo effectively.
- **Turn 10 (`EEFNRRU` — Small (0.4%, +0.4 eq) | Clock: 7:16):** Played `5A U(S)E` (8) vs. Optimal `M12 ERNE` (13). Played U(S)E for 8 points in the pre-endgame phase, a small mistake when ERNE offered better structure.
- **Turn 11 (`AEEFNRR` — Large (+33 pts) | Clock: 4:53):** Played `E4 (H)E` (10) vs. Optimal `M12 ERNE` (13). Played (H)E for 10 points in the endgame, committing a large error that lost 33 points in spread compared to the optimal line.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>M12 ERNE</code> (13) | Rack: <code>AEEFNRR</code></summary>

  ![Turn 11 Board: M12 ERNE](../boards/turn-11-M12-ERNE.svg)

  </details>

- **Turn 12 (`AEFNRR` — Small (+2 pts)):** Played `O1 FE` (17) vs. Optimal `M12 ARF` (17). Played FE for 17 points to close out the game, a minor inaccuracy in tile sequencing versus ARF.
