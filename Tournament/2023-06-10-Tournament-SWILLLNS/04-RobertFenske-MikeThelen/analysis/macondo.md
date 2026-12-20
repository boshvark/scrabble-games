# Scrabble Game Analysis: Robert Fenske vs. Mike Thelen

- **Final Score:** Robert Fenske 349 – Mike Thelen 529
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 9 | 1.0% | 3/0/1 | 1.60 | 2025 | 3 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (82) | `AEIPRSU` | `7C SPIRU(L)AE` (63) | `4C UPRAISE` (78) | 7.2% | Large | - |
| 2 | MikeThelen | Early (72) | `DJOORTU` | `C3 JUDO(S)` (26, lv `ORT`) | `5K DOJO` (32, lv `RTU`) | 0.0% | - | 21:47 |
| 3 | MikeThelen | Early (65) | `AENORTV` | `L4 OV(E)RNEAT` (74) | `L4 OV(E)RNEAT` (74) | 0.0% | - | 20:38 |
| 4 | MikeThelen | Early (56) | `AFFMOSY` | `K10 YAFF` (35, lv `MOS`) | `K8 OFFA` (36, lv `MSY`) | 0.0% | - | 19:01 |
| 5 | MikeThelen | Middle (49) | `DMOORSS` | `B4 DOM` (32, lv `ORSS`) | `B4 DOM` (32, lv `ORSS`) | 0.0% | - | - |
| 6 | MikeThelen | Middle (41) | `ORSSSTT` | `J9 ORT` (16, lv `SSST`) | `10B TROTS` (16, lv `SS`) | 2.0% | Small | 14:10 |
| 7 | MikeThelen | Middle (38) | `CLRSSST` | `N6 CR(A)SS` (15, lv `LST`) | `N6 CL(A)STS` (16, lv `RS`) | 0.6% | Small | - |
| 8 | MikeThelen | Middle (27) | `BELLSTW` | `A12 BETS` (37, lv `LLW`) | `12A W(i)LLET` (24, lv `BS`) | 2.3% | Small | 9:04 |
| 9 | MikeThelen | Middle (20) | `ACLLNVW` | `1L WALL` (38, lv `CNV`) | `1L WALL` (38, lv `CNV`) | 0.0% | - | - |
| 10 | MikeThelen | Middle (16) | `ACKNQTV` | `9E Q(A)T` (13, lv `ACKNV`) | `2D NAV` (20, lv `CKQT`) | 0.0% | - | - |
| 11 | MikeThelen | EarlyPE (7) | `ACKNPTV` | `1F PAK` (50, lv `CNTV`) | `1F PAK` (50, lv `CNTV`) | 0.0% | - | - |
| 12 | MikeThelen | EarlyPE (2) | `CENORTV` | `15I CONVERT` (108) | `15I CONVERT` (108) | 0.0% | - | - |
| 13 | MikeThelen | Endgame (0) | `DU` | `M13 DU(E)` (8) | `M13 DU(E)` (8) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Robert Fenske 529-349 over 13 turns with an estimated ELO of 2025 and an average win probability loss of 1.04%. Accuracy was generally solid across 9 optimal moves, marred primarily by one large error on turn 1 and three small inaccuracies. Time management was unhurried overall, with substantial clock remaining throughout.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-scoring anagram lookups such as UPRAISE over lower-scoring extensions like SPIRULAE on turn 1 to preserve win equity.
2. Monitor duplicate letter distributions and tempo carefully when converting stagnant racks into short parallel or balancing plays.
3. Capitalize on late-board bingo opportunities, exemplified by finding CONVERT on turn 12 to decisively close out the match.

## Clock & Time-Trouble Review

Clock usage was conservative, with 13:07 remaining after turn 2 and 5:44 remaining after turn 8. No moves were played under time trouble conditions, indicating that execution errors stemmed from calculation rather than clock pressure.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AEIPRSU` — Large (7.2%, -18.6 eq)):** Played `7C SPIRU(L)AE` (63) vs. Optimal `4C UPRAISE` (78). Playing SPIRULAE for 63 missed the cleaner anagram UPRAISE for 78 at 4C, dropping 7.21% in win probability.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>4C UPRAISE</code> (78) | Rack: <code>AEIPRSU</code></summary>

  ![Turn 1 Board: 4C UPRAISE](../boards/turn-01-4C-UPRAISE.svg)

  </details>

- **Turn 2 (`DJOORTU` — Optimal | Clock: 21:47):** Played `C3 JUDO(S)` (26) vs. Optimal `5K DOJO` (32). JUDOS at C3 scored 26 and preserved a clean ORT leave, closely matching the equity of 5K DOJO.
- **Turn 3 (`AENORTV` — Optimal | Clock: 20:38):** Played `L4 OV(E)RNEAT` (74) vs. Optimal `L4 OV(E)RNEAT` (74). OVERNEAT at L4 capitalized on the board geometry for 74 points with zero equity loss.
- **Turn 4 (`AFFMOSY` — Optimal | Clock: 19:01):** Played `K10 YAFF` (35) vs. Optimal `K8 OFFA` (36). YAFF at K10 scored 35 points while maintaining an efficient MOS leave in a congested corner.
- **Turn 5 (`DMOORSS` — Optimal):** Played `B4 DOM` (32) vs. Optimal `B4 DOM` (32). DOM at B4 safely held the ORSS leave without losing equity in the midgame phase.
- **Turn 6 (`ORSSSTT` — Small (2.0%, -10.5 eq) | Clock: 14:10):** Played `J9 ORT` (16) vs. Optimal `10B TROTS` (16). ORT at J9 for 16 was a small inaccuracy compared to 10B TROTS, leaking 1.95% in win probability.
- **Turn 7 (`CLRSSST` — Small (0.6%, -4.8 eq)):** Played `N6 CR(A)SS` (15) vs. Optimal `N6 CL(A)STS` (16). CRASS at N6 was a slight sub-optimal choice yielding 15 points, narrowly trailing 16-point alternatives.
- **Turn 8 (`BELLSTW` — Small (2.3%, -7.9 eq) | Clock: 9:04):** Played `A12 BETS` (37) vs. Optimal `12A W(i)LLET` (24). BETS at A12 scored 37 points but bypassed the more board-aware WILLETT option, costing 2.29% in win equity.
- **Turn 9 (`ACLLNVW` — Optimal):** Played `1L WALL` (38) vs. Optimal `1L WALL` (38). WALL at 1L accurately secured 38 points while retaining the CNV leave.
- **Turn 10 (`ACKNQTV` — Optimal):** Played `9E Q(A)T` (13) vs. Optimal `2D NAV` (20). QT at 9E managed the Q safely for 13 points without committing a major evaluation error.
- **Turn 11 (`ACKNPTV` — Optimal):** Played `1F PAK` (50) vs. Optimal `1F PAK` (50). PAK at 1F was the optimal pre-endgame play, netting 50 points while keeping CNTV.
- **Turn 12 (`CENORTV` — Optimal):** Played `15I CONVERT` (108) vs. Optimal `15I CONVERT` (108). CONVERT at 15I executed the optimal 108-point bingo to secure an insurmountable advantage entering the endgame.
- **Turn 13 (`DU` — Optimal):** Played `M13 DU(E)` (8) vs. Optimal `M13 DU(E)` (8). DUE at M13 successfully closed out the game as the optimal endgame outplay.
