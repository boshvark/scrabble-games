# Scrabble Game Analysis: John Luebkemann vs. Mike Thelen

- **Final Score:** John Luebkemann 331 – Mike Thelen 529
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 7 | 1.2% | 2/3/0 | 1.90 | 1950 | 4 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (82) | `AFIRSTU` | `H4 FAIT(O)URS` (65) | `H4 FAIT(O)URS` (65) | 0.0% | - | - |
| 2 | MikeThelen | Early (73) | `AADFGRT` | `J6 FR(Y)` (17, lv `AADGT`) | `10G G(R)AFT` (17, lv `ADR`) | 6.6% | Medium | 22:59 |
| 3 | MikeThelen | Early (69) | `?AADGIT` | `L3 AGAToID` (79) | `L3 AGAToID` (79) | 0.0% | - | 21:04 |
| 4 | MikeThelen | Early (58) | `EEGNUVW` | `11H (S)WUNG` (18, lv `EEV`) | `11H (S)WUNG` (18, lv `EEV`) | 0.0% | - | 20:32 |
| 5 | MikeThelen | Early (51) | `DEEEIUV` | `12J DUI` (22, lv `EEEV`) | `M6 EIDE` (23, lv `EUV`) | 0.8% | Small | 18:54 |
| 6 | MikeThelen | Middle (45) | `AEEEKOV` | `N5 EVOKE` (31, lv `AE`) | `N5 EVOKE` (31, lv `AE`) | 0.0% | - | - |
| 7 | MikeThelen | Middle (38) | `AEEHIRS` | `1H EH` (24, lv `AEIRS`) | `1D HIREES` (45, lv `A`) | 0.0% | - | - |
| 8 | MikeThelen | Middle (34) | `AEEIORS` | `O7 ES` (32, lv `AEIOR`) | `7F OA(T)E(R)` (22, lv `EIRS`) | 2.0% | Small | - |
| 9 | MikeThelen | Middle (25) | `ABEINOR` | `O1 BRAIN` (26, lv `EO`) | `O1 ROBIN` (26, lv `AE`) | 3.5% | Medium | 9:20 |
| 10 | MikeThelen | Middle (16) | `EJORSTU` | `13G JOUSTER` (110) | `13G JOUSTER` (110) | 0.0% | - | 8:46 |
| 11 | MikeThelen | EarlyPE (7) | `?CDEGLR` | `C2 GEL(I)D` (14, lv `?CR`) | `C3 GL(I)DER` (18, lv `?C`) | +8 pts | Medium | 4:59 |
| 12 | MikeThelen | Endgame (0) | `?CEILRT` | `B5 (V)ERTICaL` (75) | `B5 (V)ERTICaL` (75) | 0.0% | - | - |

---

## High-Level Summary

Mike Thelen defeated John Luebkemann 529-331 with an estimated ELO of 1950. The game featured a mistake index of 1.9, including two small and three medium inaccuracies across 12 turns. Despite several sub-optimal rack management and tile placement choices, high-scoring bingos like JOUSTER secured a comfortable win.

## Key Mistake Patterns & Top Takeaways

1. Monitor tile distribution and avoid dumping power tiles onto low-scoring spots when better positional or scoring alternatives exist, as seen on turn 2.
2. Pay close attention to leave equity when multiple anagrams or similar scoring options are available, particularly regarding vowel/consonant balance.
3. Manage clock time efficiently during complex middle-game phases to avoid unforced errors caused by heavy time consumption.

## Clock & Time-Trouble Review

Clock times were recorded throughout most of the match, showing heavy time expenditure on turn 9 (574 seconds) and turn 11 (227 seconds). Time trouble thresholds were not breached, though deep thought phases directly preceded accuracy drops.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AFIRSTU` — Optimal):** Played `H4 FAIT(O)URS` (65) vs. Optimal `H4 FAIT(O)URS` (65). Played H4 FAIT(O)URS for 55.71 win percentage equity, executing an optimal opening bingo.
- **Turn 2 (`AADFGRT` — Medium (6.6%, -14.3 eq) | Clock: 22:59):** Played `J6 FR(Y)` (17) vs. Optimal `10G G(R)AFT` (17). Played J6 FR(Y) for 17 points, missing optimal alternative 10G G(R)AFT and incurring a medium mistake of 6.57 win percentage loss.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>10G G(R)AFT</code> (17) | Rack: <code>AADFGRT</code></summary>

  ![Turn 2 Board: 10G G(R)AFT](../boards/turn-02-10G-GRAFT.svg)

  </details>

- **Turn 3 (`?AADGIT` — Optimal | Clock: 21:04):** Played `L3 AGAToID` (79) vs. Optimal `L3 AGAToID` (79). Played L3 AGAToID for 79 points, executing the top-engine bingo with an empty leave.
- **Turn 4 (`EEGNUVW` — Optimal | Clock: 20:32):** Played `11H (S)WUNG` (18) vs. Optimal `11H (S)WUNG` (18). Played 11H (S)WUNG for 18 points, retaining an EEV leave correctly in an early board phase.
- **Turn 5 (`DEEEIUV` — Small (0.8%, -2.2 eq) | Clock: 18:54):** Played `12J DUI` (22) vs. Optimal `M6 EIDE` (23). Played 12J DUI for 22 points, registering a small mistake compared to M6 EIDE by suboptimally balancing the vowel-heavy rack.
- **Turn 6 (`AEEEKOV` — Optimal):** Played `N5 EVOKE` (31) vs. Optimal `N5 EVOKE` (31). Played N5 EVOKE for 31 points, capturing the optimal move and leaving AE.
- **Turn 7 (`AEEHIRS` — Optimal):** Played `1H EH` (24) vs. Optimal `1D HIREES` (45). Played 1H EH for 24 points, bypassing 1D HIREES for 45 points without significant win percentage penalty.
- **Turn 8 (`AEEIORS` — Small (2.0%, -14.2 eq)):** Played `O7 ES` (32) vs. Optimal `7F OA(T)E(R)` (22). Played O7 ES for 32 points, registering a small mistake by missing positional alternatives like 7F OA(T)E(R).
- **Turn 9 (`ABEINOR` — Medium (3.5%, -7.0 eq) | Clock: 9:20):** Played `O1 BRAIN` (26) vs. Optimal `O1 ROBIN` (26). Played O1 BRAIN for 26 points, marking a medium mistake (3.47% win loss) over the superior O1 ROBIN anagram.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>O1 ROBIN</code> (26) | Rack: <code>ABEINOR</code></summary>

  ![Turn 9 Board: O1 ROBIN](../boards/turn-09-O1-ROBIN.svg)

  </details>

- **Turn 10 (`EJORSTU` — Optimal | Clock: 8:46):** Played `13G JOUSTER` (110) vs. Optimal `13G JOUSTER` (110). Played 13G JOUSTER for 110 points, executing the optimal high-scoring move to lock down the win.
- **Turn 11 (`?CDEGLR` — Medium (+8 pts, -8.2 eq) | Clock: 4:59):** Played `C2 GEL(I)D` (14) vs. Optimal `C3 GL(I)DER` (18). Played C2 GEL(I)D for 14 points, registering a medium equity loss of 8.17 by missing C3 GL(I)DER.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>C3 GL(I)DER</code> (18) | Rack: <code>?CDEGLR</code></summary>

  ![Turn 11 Board: C3 GL(I)DER](../boards/turn-11-C3-GLIDER.svg)

  </details>

- **Turn 12 (`?CEILRT` — Optimal):** Played `B5 (V)ERTICaL` (75) vs. Optimal `B5 (V)ERTICaL` (75). Played B5 (V)ERTICaL for 75 points, cleanly executing the optimal endgame play.
