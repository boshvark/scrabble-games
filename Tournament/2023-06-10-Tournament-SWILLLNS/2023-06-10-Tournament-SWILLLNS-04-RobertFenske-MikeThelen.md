# Scrabble Game Analysis: Robert Fenske vs. Mike Thelen

- **Final Score:** Robert Fenske 349 – Mike Thelen 529
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 9 | 1.0% | 3/0/1 | 1.60 | 2025 | 3 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (82) | `AEIPRSU` | `7C SPIRU(L)AE` (63) | `4C UPRAISE` (78) | 7.2% | Large | - |
| 4 | MikeThelen | Early (72) | `DJOORTU` | `C3 JUDO(S)` (26, lv `ORT`) | `5K DOJO` (32, lv `RTU`) | 0.0% | - | 21:47 |
| 6 | MikeThelen | Early (65) | `AENORTV` | `L4 OV(E)RNEAT` (74) | `L4 OV(E)RNEAT` (74) | 0.0% | - | 20:38 |
| 8 | MikeThelen | Early (56) | `AFFMOSY` | `K10 YAFF` (35, lv `MOS`) | `K8 OFFA` (36, lv `MSY`) | 0.0% | - | 19:01 |
| 10 | MikeThelen | Middle (49) | `DMOORSS` | `B4 DOM` (32, lv `ORSS`) | `B4 DOM` (32, lv `ORSS`) | 0.0% | - | - |
| 12 | MikeThelen | Middle (41) | `ORSSSTT` | `J9 ORT` (16, lv `SSST`) | `10B TROTS` (16, lv `SS`) | 2.0% | Small | 14:10 |
| 14 | MikeThelen | Middle (38) | `CLRSSST` | `N6 CR(A)SS` (15, lv `LST`) | `N6 CL(A)STS` (16, lv `RS`) | 0.6% | Small | - |
| 16 | MikeThelen | Middle (27) | `BELLSTW` | `A12 BETS` (37, lv `LLW`) | `12A W(i)LLET` (24, lv `BS`) | 2.3% | Small | 9:04 |
| 18 | MikeThelen | Middle (20) | `ACLLNVW` | `1L WALL` (38, lv `CNV`) | `1L WALL` (38, lv `CNV`) | 0.0% | - | - |
| 20 | MikeThelen | Middle (16) | `ACKNQTV` | `9E Q(A)T` (13, lv `ACKNV`) | `2D NAV` (20, lv `CKQT`) | 0.0% | - | - |
| 22 | MikeThelen | EarlyPE (7) | `ACKNPTV` | `1F PAK` (50, lv `CNTV`) | `1F PAK` (50, lv `CNTV`) | 0.0% | - | - |
| 24 | MikeThelen | EarlyPE (2) | `CENORTV` | `15I CONVERT` (108) | `15I CONVERT` (108) | 0.0% | - | - |
| 26 | MikeThelen | Endgame (0) | `DU` | `M13 DU(E)` (8) | `M13 DU(E)` (8) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Robert Fenske 529-349 with an estimated ELO of 2025 and a mistake index of 1.60. The gameplay featured nine optimal moves and three small inaccuracies alongside one large error. Turn management was generally sound with no severe time trouble, though substantial clock time was invested on several mid-game decisions.

## Key Mistake Patterns & Top Takeaways

1. Prioritize cleaner leaves on opening plays; missing UPRAISE on turn 2 cost a large equity margin compared to the played SPIRULAE.
2. Manage heavy racks efficiently in the mid-game, avoiding unnecessary tempo losses when drawing dense consonant clusters.
3. Execute endgame tile-out sequences cleanly, ensuring maximum point capture when holding minimal remainders.

## Clock & Time-Trouble Review

Clock usage was steady with no moves executed in time trouble below three minutes. Significant time was allocated on turn 12 (291 seconds) and turn 16 (306 seconds) to navigate complex mid-game tactical spots.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`AEIPRSU` — Large (7.2%, -18.6 eq)):** Played `7C SPIRU(L)AE` (63) vs. Optimal `4C UPRAISE` (78). Played SPIRULAE for 63 points, missing the cleaner bingo UPRAISE which yielded superior board position and equity.
- **Turn 4 (`DJOORTU` — Optimal | Clock: 21:47):** Played `C3 JUDO(S)` (26) vs. Optimal `5K DOJO` (32). Played JUDOS for 26 points, matching the optimal line closely while retaining standard tile balance.
- **Turn 6 (`AENORTV` — Optimal | Clock: 20:38):** Played `L4 OV(E)RNEAT` (74) vs. Optimal `L4 OV(E)RNEAT` (74). Played OVERNEAT for 74 points, correctly finding the top-engine slot to maximize scoring and leave.
- **Turn 8 (`AFFMOSY` — Optimal | Clock: 19:01):** Played `K10 YAFF` (35) vs. Optimal `K8 OFFA` (36). Played YAFF for 35 points, securing a minor score while maintaining an acceptable tile distribution.
- **Turn 10 (`DMOORSS` — Optimal):** Played `B4 DOM` (32) vs. Optimal `B4 DOM` (32). Played DOM for 32 points, executing the optimal scoring line while holding onto redundant duplicates.
- **Turn 12 (`ORSSSTT` — Small (2.0%, -10.5 eq) | Clock: 14:10):** Played `J9 ORT` (16) vs. Optimal `10B TROTS` (16). Played ORT for 16 points after heavy clock consumption, registering a small inaccuracy by missing alternative placement options.
- **Turn 14 (`CLRSSST` — Small (0.6%, -4.8 eq)):** Played `N6 CR(A)SS` (15) vs. Optimal `N6 CL(A)STS` (16). Played CRASS for 15 points, a minor deviation from the engine preference of CLASTS.
- **Turn 16 (`BELLSTW` — Small (2.3%, -7.9 eq) | Clock: 9:04):** Played `A12 BETS` (37) vs. Optimal `12A W(i)LLET` (24). Played BETS for 37 points after extensive clock usage, diverging from the optimal defensive placement WILLET.
- **Turn 18 (`ACLLNVW` — Optimal):** Played `1L WALL` (38) vs. Optimal `1L WALL` (38). Played WALL for 38 points, correctly capturing the top-evaluated scoring and leave combination.
- **Turn 20 (`ACKNQTV` — Optimal):** Played `9E Q(A)T` (13) vs. Optimal `2D NAV` (20). Played QT for 13 points to dump the Q, keeping the position stable against defensive counters.
- **Turn 22 (`ACKNPTV` — Optimal):** Played `1F PAK` (50) vs. Optimal `1F PAK` (50). Played PAK for 50 points, executing the top-scoring local play entering the pre-endgame phase.
- **Turn 24 (`CENORTV` — Optimal):** Played `15I CONVERT` (108) vs. Optimal `15I CONVERT` (108). Played CONVERT for 108 points, locking in the decisive bingo to secure the match outcome.
- **Turn 26 (`DU` — Optimal):** Played `M13 DU(E)` (8) vs. Optimal `M13 DU(E)` (8). Played DUE for 8 points to close out the endgame sequence cleanly.
