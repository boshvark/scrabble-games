# Scrabble Game Analysis: Mike Thelen vs. Carl Johnson

- **Final Score:** Mike Thelen 364 – Carl Johnson 431
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 5 | 4.0% | 3/4/2 | 4.60 | - | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `CDEERVZ` | `8G ZED` (26, lv `CERV`) | `8G REZ` (24, lv `CDEV`) | 0.7% | Small | 24:02 |
| 2 | MikeThelen | Early (79) | `ACEIRRV` | `9F VAR` (21, lv `CEIR`) | `9F VAR` (21, lv `CEIR`) | 0.0% | - | 22:47 |
| 3 | MikeThelen | Early (69) | `BCEIORX` | `G8 (ZA)X` (19) | `G3 IBEX` (32, lv `COR`) | 5.8% | Medium | - |
| 4 | MikeThelen | Early (63) | `BCEIOPR` | `4L PROB` (32) | `4L EPIC` (30, lv `BOR`) | 1.4% | Small | 15:15 |
| 5 | MikeThelen | Early (56) | `CEEIINR` | `F9 (V)EIN` (20, lv `CEIR`) | `5E REC(L)INE` (36, lv `I`) | 5.0% | Medium | 13:05 |
| 6 | MikeThelen | Middle (48) | `CEEIIRS` | `12B EIRE(N)ICS` (76) | `12B EIRE(N)ICS` (76) | 0.0% | - | 12:06 |
| 7 | MikeThelen | Middle (37) | `BEEKRSS` | `pass` (0) | `E10 SK(E)E` (38, lv `BERS`) | 19.0% | Large | 10:25 |
| 8 | MikeThelen | Middle (34) | `BEEKRSS` | `E10 SK(E)E` (38, lv `BERS`) | `E10 SK(E)E` (38, lv `BERS`) | 0.0% | - | - |
| 9 | MikeThelen | Middle (24) | `BDEEORS` | `L8 BORED` (37, lv `ES`) | `L8 BORED` (37, lv `ES`) | 0.0% | - | 7:19 |
| 10 | MikeThelen | Middle (16) | `DEFISUY` | `15K (D)EIFY` (39, lv `DSU`) | `14J F(E)UED` (34, lv `ISY`) | 1.3% | Small | - |
| 11 | MikeThelen | Middle (9) | `AADEOSU` | `J13 AD` (16) | `9B O(C)A` (5, lv `ADESU`) | 6.2% | Medium | 4:10 |
| 12 | MikeThelen | EarlyPE (4) | `AEOORSU` | `7H (F)O(H)` (14, lv `AEORSU`) | `9B O(C)A` (5, lv `EORSU`) | 3.6% | Medium | ⏱️ 2:25 |
| 13 | MikeThelen | PEG (1) | `AEIORSU` | `1A ARIOSE` (26, lv `U`) | `9B O(C)A` (5, lv `EIRSU`) | 12.5% | Large | ⏱️ 1:34 |
| 14 | MikeThelen | Endgame (0) | `UY` | `pass` (0, lv `UY`) | `D12 (R)YU` (12) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen lost to Carl Johnson 364-431 in a 14-turn game under NWL23 rules. The engine evaluation highlights significant inaccuracy, with 4 medium and 2 large mistakes producing a high mistake index of 4.6. Costly errors included passing with a heavy rack, failing to convert better scoring lines, and endgame execution lapses in time trouble.

## Key Mistake Patterns & Top Takeaways

1. Avoid passing on racks like BEEKRSS when viable defensive or offensive plays such as SKEE exist to preserve win equity and board activity.
2. Monitor clock usage more evenly across the middle game to prevent severe time trouble on critical pre-endgame and endgame decisions.
3. Calculate endgame point distributions carefully to avoid missing trivial out-plays like RYU that preserve crucial spread.

## Clock & Time-Trouble Review

Clock management deteriorated significantly as the game progressed, leading into time trouble (under 3:00 remaining) by turn 12. Heavy time expenditure on turns 4, 10, and 11 (all over 3 minutes total across those turns) forced hurried calculations in the late pre-endgame.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`CDEERVZ` — Small (0.7%, -1.8 eq) | Clock: 24:02):** Played `8G ZED` (26) vs. Optimal `8G REZ` (24). Played 8G ZED for 26 points leaving CERV, marginally trailing the engine preference for REZ.
- **Turn 2 (`ACEIRRV` — Optimal | Clock: 22:47):** Played `9F VAR` (21) vs. Optimal `9F VAR` (21). Played 9F VAR for 21 points with CEIR remaining, matching the top engine candidate cleanly.
- **Turn 3 (`BCEIORX` — Medium (5.8%)):** Played `G8 (ZA)X` (19) vs. Optimal `G3 IBEX` (32). Played G8 ZA-X for 19 points, missing the higher-scoring G3 IBEX which yielded a superior COR leave.
- **Turn 4 (`BCEIOPR` — Small (1.4%) | Clock: 15:15):** Played `4L PROB` (32) vs. Optimal `4L EPIC` (30). Played 4L PROB for 32 points, a small inaccuracy compared to 4L EPIC while burning 452 seconds of clock.
- **Turn 5 (`CEEIINR` — Medium (5.0%, -12.1 eq) | Clock: 13:05):** Played `F9 (V)EIN` (20) vs. Optimal `5E REC(L)INE` (36). Played F9 VEIN for 20 points, missing the stronger 5E RECLINE line which held the single I leave.
- **Turn 6 (`CEEIIRS` — Optimal | Clock: 12:06):** Played `12B EIRE(N)ICS` (76) vs. Optimal `12B EIRE(N)ICS` (76). Played 12B EIRENICS for 76 points cleanly, utilizing the optimal bingo to empty the rack.
- **Turn 7 (`BEEKRSS` — Large (19.0%) | Clock: 10:25):** Played `pass` (0) vs. Optimal `E10 SK(E)E` (38). Passed on rack BEEKRSS, incurring a large mistake and dropping equity significantly compared to playing SKEE.
- **Turn 8 (`BEEKRSS` — Optimal):** Played `E10 SK(E)E` (38) vs. Optimal `E10 SK(E)E` (38). Played E10 SKEE for 38 points, recovering from the previous turn's pass and retaining BERS.
- **Turn 9 (`BDEEORS` — Optimal | Clock: 7:19):** Played `L8 BORED` (37) vs. Optimal `L8 BORED` (37). Played L8 BORED for 37 points with ES remaining, matching the top engine line.
- **Turn 10 (`DEFISUY` — Small (1.3%, -0.6 eq)):** Played `15K (D)EIFY` (39) vs. Optimal `14J F(E)UED` (34). Played 15K DEIFY for 39 points, a minor deviation from the engine preference for FEUED.
- **Turn 11 (`AADEOSU` — Medium (6.2%) | Clock: 4:10):** Played `J13 AD` (16) vs. Optimal `9B O(C)A` (5). Played J13 AD for 16 points, a medium mistake that failed to optimize board position compared to alternative choices.
- **Turn 12 (`AEOORSU` — Medium (3.6%, --4.1 eq) | Clock: 2:25 (Time Trouble)):** Played `7H (F)O(H)` (14) vs. Optimal `9B O(C)A` (5). Played 7H FOH for 14 points in time trouble, conceding win equity by not contesting the board more effectively.
- **Turn 13 (`AEIORSU` — Large (12.5%, -0.0 eq) | Clock: 1:34 (Time Trouble)):** Played `1A ARIOSE` (26) vs. Optimal `9B O(C)A` (5). Played 1A ARIOSE for 26 points under time pressure, a large mistake misevaluating the optimal endgame setup.
- **Turn 14 (`UY` — Optimal):** Played `pass` (0) vs. Optimal `D12 (R)YU` (12). Passed with UY in the final endgame position instead of playing D12 RYU for 12 points, leaking avoidable spread.
