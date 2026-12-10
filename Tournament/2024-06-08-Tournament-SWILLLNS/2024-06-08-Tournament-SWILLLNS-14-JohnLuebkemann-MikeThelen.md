# Scrabble Game Analysis: John Luebkemann vs. Mike Thelen

- **Final Score:** John Luebkemann 331 – Mike Thelen 529
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 7 | 1.2% | 2/3/0 | 1.90 | 1950 | 4 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (82) | `AFIRSTU` | `H4 FAIT(O)URS` (65) | `H4 FAIT(O)URS` (65) | 0.0% | - | - |
| 4 | MikeThelen | Early (73) | `AADFGRT` | `J6 FR(Y)` (17, lv `AADGT`) | `10G G(R)AFT` (17, lv `ADR`) | 6.6% | Medium | 22:59 |
| 6 | MikeThelen | Early (69) | `?AADGIT` | `L3 AGAToID` (79) | `L3 AGAToID` (79) | 0.0% | - | 21:04 |
| 8 | MikeThelen | Early (58) | `EEGNUVW` | `11H (S)WUNG` (18, lv `EEV`) | `11H (S)WUNG` (18, lv `EEV`) | 0.0% | - | 20:32 |
| 10 | MikeThelen | Early (51) | `DEEEIUV` | `12J DUI` (22, lv `EEEV`) | `M6 EIDE` (23, lv `EUV`) | 0.8% | Small | 18:54 |
| 12 | MikeThelen | Middle (45) | `AEEEKOV` | `N5 EVOKE` (31, lv `AE`) | `N5 EVOKE` (31, lv `AE`) | 0.0% | - | - |
| 14 | MikeThelen | Middle (38) | `AEEHIRS` | `1H EH` (24, lv `AEIRS`) | `1D HIREES` (45, lv `A`) | 0.0% | - | - |
| 16 | MikeThelen | Middle (34) | `AEEIORS` | `O7 ES` (32, lv `AEIOR`) | `7F OA(T)E(R)` (22, lv `EIRS`) | 2.0% | Small | - |
| 18 | MikeThelen | Middle (25) | `ABEINOR` | `O1 BRAIN` (26, lv `EO`) | `O1 ROBIN` (26, lv `AE`) | 3.5% | Medium | 9:20 |
| 20 | MikeThelen | Middle (16) | `EJORSTU` | `13G JOUSTER` (110) | `13G JOUSTER` (110) | 0.0% | - | 8:46 |
| 22 | MikeThelen | EarlyPE (7) | `?CDEGLR` | `C2 GEL(I)D` (14, lv `?CR`) | `C3 GL(I)DER` (18, lv `?C`) | +8 pts | Medium | 4:59 |
| 24 | MikeThelen | Endgame (0) | `?CEILRT` | `B5 (V)ERTICaL` (75) | `B5 (V)ERTICaL` (75) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated John Luebkemann 529-331 with an estimated ELO of 1950. Accuracy was impacted by three medium mistakes and two small mistakes, resulting in a mistake index of 1.9. Despite these tactical inaccuracies, early board dominance and a large bingo on turn 20 secured the win.

## Key Mistake Patterns & Top Takeaways

1. Prioritize cleaner letter distribution over suboptimal spot selection when managing racks with duplicates, as seen on turn 4 where GRAFT options preserved better leaves than playing FR(Y).
2. Calculate leave equities carefully in the pre-endgame phase; choosing GEL(I)D over GL(I)DER on turn 22 sacrificed valuable endgame tile flexibility.
3. Pay attention to anagram selections that maximize leave quality, such as playing ROBIN instead of BRAIN on turn 18 to retain a superior vowel-consonant balance.

## Clock & Time-Trouble Review

Clock management was generally steady, though heavy time was burned prior to turn 18. No moves crossed into critical time trouble under three minutes remaining.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`AFIRSTU` — Optimal):** Played `H4 FAIT(O)URS` (65) vs. Optimal `H4 FAIT(O)URS` (65). FAIT(O)URS is the optimal play, fully utilizing the rack for maximum scoring and emptying the initial holding.
- **Turn 4 (`AADFGRT` — Medium (6.6%, -14.3 eq) | Clock: 22:59):** Played `J6 FR(Y)` (17) vs. Optimal `10G G(R)AFT` (17). Playing FR(Y) is a medium mistake that mishandles the AADFGRT rack; 10G G(R)AFT maintains a much stronger ADR leave.
- **Turn 6 (`?AADGIT` — Optimal | Clock: 21:04):** Played `L3 AGAToID` (79) vs. Optimal `L3 AGAToID` (79). AGAToID is an optimal blank-using bingo that clears the rack entirely while capitalizing on scoring lanes.
- **Turn 8 (`EEGNUVW` — Optimal | Clock: 20:32):** Played `11H (S)WUNG` (18) vs. Optimal `11H (S)WUNG` (18). (S)WUNG correctly plays off the available board structure while dumping heavy duplicates to yield an EEV leave.
- **Turn 10 (`DEEEIUV` — Small (0.8%, -2.2 eq) | Clock: 18:54):** Played `12J DUI` (22) vs. Optimal `M6 EIDE` (23). DUI is a small mistake leaving an awkward EEEV combination; M6 EIDE would have retained a superior UV pairing.
- **Turn 12 (`AEEEKOV` — Optimal):** Played `N5 EVOKE` (31) vs. Optimal `N5 EVOKE` (31). EVOKE is the optimal choice, efficiently dumping heavy vowels and consonants while keeping a balanced AE leave.
- **Turn 14 (`AEEHIRS` — Optimal):** Played `1H EH` (24) vs. Optimal `1D HIREES` (45). EH is a conservative defensive or holding move, though 1D HIREES was available for a much larger score.
- **Turn 16 (`AEEIORS` — Small (2.0%, -14.2 eq)):** Played `O7 ES` (32) vs. Optimal `7F OA(T)E(R)` (22). ES is a small mistake that misses the optimal 7F OA(T)E(R) line for better board management.
- **Turn 18 (`ABEINOR` — Medium (3.5%, -7.0 eq) | Clock: 9:20):** Played `O1 BRAIN` (26) vs. Optimal `O1 ROBIN` (26). BRAIN is a medium mistake that leaves EO; optimal play ROBIN preserves the more flexible AE leave.
- **Turn 20 (`EJORSTU` — Optimal | Clock: 8:46):** Played `13G JOUSTER` (110) vs. Optimal `13G JOUSTER` (110). JOUSTER is the optimal bingo, capitalizing on the open board to secure a massive 110-point return.
- **Turn 22 (`?CDEGLR` — Medium (+8 pts, -8.2 eq) | Clock: 4:59):** Played `C2 GEL(I)D` (14) vs. Optimal `C3 GL(I)DER` (18). GEL(I)D is a medium mistake in the pre-endgame; GL(I)DER scores higher and maintains better control.
- **Turn 24 (`?CEILRT` — Optimal):** Played `B5 (V)ERTICaL` (75) vs. Optimal `B5 (V)ERTICaL` (75). (V)ERTICaL executes the optimal endgame out correctly using the remaining tiles.
