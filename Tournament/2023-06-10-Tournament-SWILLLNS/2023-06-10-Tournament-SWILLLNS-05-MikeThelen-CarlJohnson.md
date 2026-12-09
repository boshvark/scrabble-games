# Scrabble Game Analysis: Mike Thelen vs. Carl Johnson

- **Final Score:** Mike Thelen 364 – Carl Johnson 431
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 6 | 3.9% | 2/3/3 | 4.90 | 1562 | 1 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `CDEERVZ` | `8G ZED` (26, lv `CERV`) | `8G ZED` (26, lv `CERV`) | 0.0% | - | 24:02 |
| 3 | MikeThelen | Early (79) | `ACEIRRV` | `9F VAR` (21, lv `CEIR`) | `9D VICAR` (25, lv `ER`) | 0.6% | Small | 22:47 |
| 5 | MikeThelen | Early (69) | `BCEIORX` | `G8 (ZA)X` (19, lv `BCEIOR`) | `J4 BOX(HAUL)` (35, lv `CEIR`) | 6.2% | Medium | - |
| 7 | MikeThelen | Early (63) | `BCEIOPR` | `4L PROB` (32, lv `CEI`) | `4L PROB` (32, lv `CEI`) | 0.0% | - | 15:15 |
| 9 | MikeThelen | Early (56) | `CEEIINR` | `F9 (V)EIN` (20, lv `CEIR`) | `5E REC(L)INE` (36, lv `I`) | 5.0% | Medium | 13:05 |
| 11 | MikeThelen | Middle (48) | `CEEIIRS` | `12B EIRE(N)ICS` (76) | `12B EIRE(N)ICS` (76) | 0.0% | - | 12:06 |
| 13 | MikeThelen | Middle (37) | `BEEKRSS` | `(Pass)` (0, lv `BEEKRSS`) | `E10 SK(E)E` (38, lv `BERS`) | 18.9% | Large | 10:25 |
| 15 | MikeThelen | Middle (34) | `BEEKRSS` | `E10 SK(E)E` (38, lv `BERS`) | `E10 SK(E)E` (38, lv `BERS`) | 0.0% | - | - |
| 17 | MikeThelen | Middle (24) | `BDEEORS` | `L8 BORED` (37, lv `ES`) | `L8 BORED` (37, lv `ES`) | 0.0% | - | 7:19 |
| 19 | MikeThelen | Middle (16) | `DEFISUY` | `15K (D)EIFY` (39, lv `DSU`) | `15K (D)EIFY` (39, lv `DSU`) | 0.0% | - | - |
| 21 | MikeThelen | Middle (9) | `AADEOSU` | `J13 AD` (16, lv `AEOSU`) | `14C SODA` (25, lv `AEU`) | 4.4% | Medium | 4:10 |
| 23 | MikeThelen | EarlyPE (4) | `AEOORSU` | `7H (F)O(H)` (14, lv `AEORSU`) | `9B O(C)A` (5, lv `EORSU`) | 2.7% | Small | ⏱️ 2:25 |
| 25 | MikeThelen | PEG (1) | `AEIORSU` | `1A ARIOSE` (26, lv `U`) | `9B O(C)A` (5, lv `EIRSU`) | 12.5% | Large | ⏱️ 1:34 |
| 27 | MikeThelen | Endgame (0) | `UY` | `(Pass)` (0) | `D12 (R)YU` (12) | +37 pts | Large | - |

---

## High-Level Summary

MikeThelen lost to Carl Johnson 364-431 in NWL23. The engine evaluation reveals a sub-optimal accuracy profile with an estimated ELO of 1562, featuring multiple medium and large errors including a missed bingo and a critical pass. Deficiencies in board management and endgame precision heavily impacted the final spread loss.

## Key Mistake Patterns & Top Takeaways

1. Avoid passive tile preservation errors like passing with BEEKRSS on turn 13 when productive scoring plays such as SKEE are available.
2. Prioritize optimal leave construction and defensive placement over minor point gains, as seen on turn 5 where BOXHAUL was missed for an inferior play.
3. Maintain endgame tempo discipline by executing available scoring moves rather than passing out with tiles like UY.

## Clock & Time-Trouble Review

Clock management deteriorated in the late stages, with time trouble (<= 3:00) reached by turn 23. This time pressure contributed directly to execution errors during the pre-endgame and endgame phases.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`CDEERVZ` — Optimal | Clock: 24:02):** Played `8G ZED` (26) vs. Optimal `8G ZED` (26). Played ZED at 8G for 26 points, leaving CERV, matching the optimal line and establishing a balanced vowel-consonant structure.
- **Turn 3 (`ACEIRRV` — Small (0.6%, -1.2 eq) | Clock: 22:47):** Played `9F VAR` (21) vs. Optimal `9D VICAR` (25). Played VAR at 9F for 21 points, leaving CEIR, which is a small error compared to VICAR at 9D for 25 points that maintains a better ER leave.
- **Turn 5 (`BCEIORX` — Medium (6.2%, -16.7 eq)):** Played `G8 (ZA)X` (19) vs. Optimal `J4 BOX(HAUL)` (35). Played ZA[X] at G8 for 19 points, representing a medium error that misses the higher-scoring BOXHAUL at J4 and sacrifices significant equity.
- **Turn 7 (`BCEIOPR` — Optimal | Clock: 15:15):** Played `4L PROB` (32) vs. Optimal `4L PROB` (32). Played PROB at 4L for 32 points, leaving CEI, correctly matching the optimal line for score and leave.
- **Turn 9 (`CEEIINR` — Medium (5.0%, -13.7 eq) | Clock: 13:05):** Played `F9 (V)EIN` (20) vs. Optimal `5E REC(L)INE` (36). Played [V]EIN at F9 for 20 points, a medium mistake that fails to find the superior RECLINE at 5E.
- **Turn 11 (`CEEIIRS` — Optimal | Clock: 12:06):** Played `12B EIRE(N)ICS` (76) vs. Optimal `12B EIRE(N)ICS` (76). Played EIRE[N]ICS at 12B for 76 points with an empty leave, perfectly executing the game's only available bingo.
- **Turn 13 (`BEEKRSS` — Large (18.9%, -32.8 eq) | Clock: 10:25):** Played `(Pass)` (0) vs. Optimal `E10 SK(E)E` (38). Passed on a rack of BEEKRSS, a large error that forfeits 38 potential points from SKEE at E10 and destroys win equity.
- **Turn 15 (`BEEKRSS` — Optimal):** Played `E10 SK(E)E` (38) vs. Optimal `E10 SK(E)E` (38). Played SKEE at E10 for 38 points, leaving BERS, recovering the optimal move previously missed on turn 13.
- **Turn 17 (`BDEEORS` — Optimal | Clock: 7:19):** Played `L8 BORED` (37) vs. Optimal `L8 BORED` (37). Played BORED at L8 for 37 points, leaving ES, matching the optimal board continuation.
- **Turn 19 (`DEFISUY` — Optimal):** Played `15K (D)EIFY` (39) vs. Optimal `15K (D)EIFY` (39). [D]EIFY at 15K for 39 points with a DSU leave matches the engine top choice and makes efficient use of the board edge.
- **Turn 21 (`AADEOSU` — Medium (4.4%, -16.8 eq) | Clock: 4:10):** Played `J13 AD` (16) vs. Optimal `14C SODA` (25). Played AD at J13 for 16 points, a medium mistake that misses SODA at 14C for 25 points.
- **Turn 23 (`AEOORSU` — Small (2.7%, --20.3 eq) | Clock: 2:25 (Time Trouble)):** Played `7H (F)O(H)` (14) vs. Optimal `9B O(C)A` (5). Played [F]O[H] at 7H for 14 points while under time trouble, incurring a small error by ignoring better board options.
- **Turn 25 (`AEIORSU` — Large (12.5%) | Clock: 1:34 (Time Trouble)):** Played `1A ARIOSE` (26) vs. Optimal `9B O(C)A` (5). Played ARIOSE at 1A for 26 points under time trouble, representing a large error in win probability loss against defensive alternatives.
- **Turn 27 (`UY` — Large (+37 pts)):** Played `(Pass)` (0) vs. Optimal `D12 (R)YU` (12). Passed with UY in the endgame, a large error that leaves available points on the board via RYU at D12.
