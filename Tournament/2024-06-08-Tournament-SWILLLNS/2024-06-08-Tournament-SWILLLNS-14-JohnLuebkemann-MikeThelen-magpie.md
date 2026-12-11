# Scrabble Game Analysis: John Luebkemann vs. Mike Thelen

- **Final Score:** John Luebkemann 331 – Mike Thelen 529
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 7 | 1.4% | 3/2/0 | 1.60 | - | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (82) | `AFIRSTU` | `H4 FAIT(O)URS` (65) | `H4 FAIT(O)URS` (65) | 0.0% | - | - |
| 2 | MikeThelen | Early (73) | `AADFGRT` | `J6 FR(Y)` (17) | `10F FA(R)D` (16, lv `AGRT`) | 5.8% | Medium | 22:59 |
| 3 | MikeThelen | Early (69) | `?AADGIT` | `L3 AGAToID` (79) | `L3 AGAToID` (79) | 0.0% | - | 21:04 |
| 4 | MikeThelen | Early (58) | `EEGNUVW` | `11H (S)WUNG` (18, lv `EEV`) | `F4 GUV` (22, lv `EENW`) | 0.0% | - | 20:32 |
| 5 | MikeThelen | Early (51) | `DEEEIUV` | `12J DUI` (22, lv `EEEV`) | `M6 EIDE` (23, lv `EUV`) | 1.5% | Small | 18:54 |
| 6 | MikeThelen | Middle (45) | `AEEEKOV` | `N5 EVOKE` (31, lv `AE`) | `N5 EVOKE` (31, lv `AE`) | 0.0% | - | - |
| 7 | MikeThelen | Middle (38) | `AEEHIRS` | `1H EH` (24, lv `AEIRS`) | `1J ASHIER` (45, lv `E`) | 0.8% | Small | - |
| 8 | MikeThelen | Middle (34) | `AEEIORS` | `O7 ES` (32, lv `AEIOR`) | `7F OA(T)E(R)` (22, lv `EIRS`) | 2.1% | Small | - |
| 9 | MikeThelen | Middle (25) | `ABEINOR` | `O1 BRAIN` (26) | `O1 ROBIN` (26, lv `AE`) | 6.9% | Medium | 9:20 |
| 10 | MikeThelen | Middle (16) | `EJORSTU` | `13G JOUSTER` (110) | `13G JOUSTER` (110) | 0.0% | - | 8:46 |
| 11 | MikeThelen | EarlyPE (7) | `?CDEGLR` | `C2 GEL(I)D` (14, lv `?CR`) | `C2 REG(I)LD` (20, lv `?C`) | 0.0% | - | 4:59 |
| 12 | MikeThelen | Endgame (0) | `?CEILRT` | `B5 (V)ERTICaL` (75) | `B5 (V)ERTICaL` (75) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen secured a 529-331 victory over John Luebkemann in NWL23. Engine metrics show an average win probability loss of 1.42% across 12 turns, featuring three small mistakes and two medium mistakes for a mistake index of 1.6. The game's accuracy was marred by a few sub-optimal rack management and anagram choices, though a massive 110-point play on turn 10 effectively closed out the match.

## Key Mistake Patterns & Top Takeaways

1. Prioritize leaving superior tile balances over marginally higher scores in early-to-midgame board building, as seen on turn 2 where FR(Y) discarded better rack coordination.
2. Verify anagram permutations carefully before committing to plays with power tiles or hooks, avoiding equity losses like playing BRAIN over ROBIN on turn 9.
3. Manage clock reserves efficiently across complex middle-game phases; spending over nine minutes on turn 9 left time pressure heading into the pre-endgame.

## Clock & Time-Trouble Review

Clock usage was generally adequate early on, but heavy consumption on turn 9 (574 seconds spent) reduced the remaining bank to 4:59 by turn 11. Although time trouble (<= 3:00) was strictly avoided until the late stages, deep deliberation on turn 9 contributed to an inaccurate tile placement.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AFIRSTU` — Optimal):** Played `H4 FAIT(O)URS` (65) vs. Optimal `H4 FAIT(O)URS` (65). Played H4 FAIT(O)URS for 65 points, fully utilizing the opening rack with no equity loss.
- **Turn 2 (`AADFGRT` — Medium (5.8%) | Clock: 22:59):** Played `J6 FR(Y)` (17) vs. Optimal `10F FA(R)D` (16). Played J6 FR(Y) for 17 points, a medium mistake that failed to optimize the AGRT leave compared to 10F FARD.
- **Turn 3 (`?AADGIT` — Optimal | Clock: 21:04):** Played `L3 AGAToID` (79) vs. Optimal `L3 AGAToID` (79). Played L3 AGAToID for 79 points, dropping the blank cleanly to maximize score and empty the rack.
- **Turn 4 (`EEGNUVW` — Optimal | Clock: 20:32):** Played `11H (S)WUNG` (18) vs. Optimal `F4 GUV` (22). Played 11H (S)WUNG for 18 points, retaining an EEV leave in a reasonable defensive posture.
- **Turn 5 (`DEEEIUV` — Small (1.5%, -2.7 eq) | Clock: 18:54):** Played `12J DUI` (22) vs. Optimal `M6 EIDE` (23). Played 12J DUI for 22 points, a small mistake missing the EIDE alternative at M6 which better managed the remaining vowels.
- **Turn 6 (`AEEEKOV` — Optimal):** Played `N5 EVOKE` (31) vs. Optimal `N5 EVOKE` (31). Played N5 EVOKE for 31 points, accurately retaining the AE leave to maintain board flexibility.
- **Turn 7 (`AEEHIRS` — Small (0.8%, -1.8 eq)):** Played `1H EH` (24) vs. Optimal `1J ASHIER` (45). Played 1H EH for 24 points, a small mistake that missed the higher-scoring ASHIER at 1J.
- **Turn 8 (`AEEIORS` — Small (2.1%, -10.9 eq)):** Played `O7 ES` (32) vs. Optimal `7F OA(T)E(R)` (22). Played O7 ES for 32 points, a small mistake that bypassed the board control of 7F OA(T)E(R).
- **Turn 9 (`ABEINOR` — Medium (6.9%) | Clock: 9:20):** Played `O1 BRAIN` (26) vs. Optimal `O1 ROBIN` (26). Played O1 BRAIN for 26 points, a medium mistake after heavy clock usage that missed the superior ROBIN anagram.
- **Turn 10 (`EJORSTU` — Optimal | Clock: 8:46):** Played `13G JOUSTER` (110) vs. Optimal `13G JOUSTER` (110). Played 13G JOUSTER for 110 points, a top-engine play that capitalized on the bonus lane to secure a massive advantage.
- **Turn 11 (`?CDEGLR` — Optimal | Clock: 4:59):** Played `C2 GEL(I)D` (14) vs. Optimal `C2 REG(I)LD` (20). Played C2 GEL(I)D for 14 points, ceding minor equity compared to the optimal REG(I)LD while managing the pre-endgame rack.
- **Turn 12 (`?CEILRT` — Optimal):** Played `B5 (V)ERTICaL` (75) vs. Optimal `B5 (V)ERTICaL` (75). Played B5 (V)ERTICaL for 75 points, cleanly executing the endgame outplay.
