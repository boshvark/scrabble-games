# Scrabble Game Analysis: John Luebkemann vs. Mike Thelen

- **Final Score:** John Luebkemann 331 – Mike Thelen 529
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 7 | 1.3% | 2/1/1 | 1.90 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (82) | `AFIRSTU` | `H4 FAIT(O)URS` (65) | `H4 FAIT(O)URS` (65) | 0.0% | - | - |
| 2 | MikeThelen | Early (73) | `AADFGRT` | `J6 FR(Y)` (17) | `10G G(R)AFT` (17, lv `ADR`) | 7.3% | Large | 22:59 |
| 3 | MikeThelen | Early (69) | `?AADGIT` | `L3 AGAToID` (79) | `L3 AGAToID` (79) | 0.0% | - | 21:04 |
| 4 | MikeThelen | Early (58) | `EEGNUVW` | `11H (S)WUNG` (18, lv `EEV`) | `11H (S)WUNG` (18, lv `EEV`) | 0.0% | - | 20:32 |
| 5 | MikeThelen | Early (51) | `DEEEIUV` | `12J DUI` (22, lv `EEEV`) | `2H VEE` (20, lv `DEIU`) | 1.3% | Small | 18:54 |
| 6 | MikeThelen | Middle (45) | `AEEEKOV` | `N5 EVOKE` (31, lv `AE`) | `N5 EVOKE` (31, lv `AE`) | 0.0% | - | - |
| 7 | MikeThelen | Middle (38) | `AEEHIRS` | `1H EH` (24, lv `AEIRS`) | `1J ASHIER` (45, lv `E`) | 0.3% | None | - |
| 8 | MikeThelen | Middle (34) | `AEEIORS` | `O7 ES` (32, lv `AEIOR`) | `7F OA(T)E(R)` (22, lv `EIRS`) | 2.3% | Small | - |
| 9 | MikeThelen | Middle (25) | `ABEINOR` | `O1 BRAIN` (26, lv `EO`) | `O1 ROBIN` (26, lv `AE`) | 4.2% | Medium | 9:20 |
| 10 | MikeThelen | Middle (16) | `EJORSTU` | `13G JOUSTER` (110) | `13G JOUSTER` (110) | 0.0% | - | 8:46 |
| 11 | MikeThelen | EarlyPE (7) | `?CDEGLR` | `C2 GEL(I)D` (14, lv `?CR`) | `C2 REG(I)LD` (20, lv `?C`) | 0.0% | - | 4:59 |
| 12 | MikeThelen | Endgame (0) | `?CEILRT` | `B5 (V)ERTICaL` (75) | `B5 (V)ERTICaL` (75) | 0.0% | - | - |

---

## High-Level Summary

Mike Thelen defeated John Luebkemann 529 to 331 in NWL23. The engine evaluation noted a mistake index of 1.9 across 12 turns, consisting of two small mistakes, one medium mistake, and one large mistake. Despite these accuracy dips, high-scoring conversions on turns 3 and 10 secured a wide winning margin.

## Key Mistake Patterns & Top Takeaways

1. Monitor rack balance when holding duplicates like AADFGRT, where an exchange or tighter scoring play like G(R)AFT avoids suboptimal tracking leaves.
2. Pay attention to trailing letter permutations such as choosing between BRAIN and ROBIN to maximize leave equity during the middle game.
3. Utilize major power tiles like the J for high-scoring openings (e.g., JOUSTER for 110) when the board opens up to close out win equity.

## Clock & Time-Trouble Review

Clock data indicates substantial consumption of time on turn 9 (574 seconds spent), dropping the remaining time down towards time trouble thresholds later in the game. No time-trouble mistakes occurred under or equal to 3 minutes remaining, but heavy clock usage earlier required rapid decisions in the closing phase.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AFIRSTU` — Optimal):** Played `H4 FAIT(O)URS` (65) vs. Optimal `H4 FAIT(O)URS` (65). Played H4 FAIT(O)URS for 65 points, achieving the optimal opening play and clearing the rack cleanly.
- **Turn 2 (`AADFGRT` — Large (7.3%) | Clock: 22:59):** Played `J6 FR(Y)` (17) vs. Optimal `10G G(R)AFT` (17). Played J6 FR(Y) for 17 points, which was a large mistake (7.34% win loss) compared to 10G G(R)AFT, failing to manage the heavy consonant leave effectively.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>10G G(R)AFT</code> (17) | Rack: <code>AADFGRT</code></summary>

  ![Turn 2 Board: 10G G(R)AFT](../boards/turn-02-10G-GRAFT.svg)

  </details>

- **Turn 3 (`?AADGIT` — Optimal | Clock: 21:04):** Played `L3 AGAToID` (79) vs. Optimal `L3 AGAToID` (79). Played L3 AGAToID for 79 points using the blank, executing the optimal board extension without error.
- **Turn 4 (`EEGNUVW` — Optimal | Clock: 20:32):** Played `11H (S)WUNG` (18) vs. Optimal `11H (S)WUNG` (18). Played 11H (S)WUNG for 18 points, finding the optimal move to retain minimal scoring loss while dealing with a difficult EEV rack.
- **Turn 5 (`DEEEIUV` — Small (1.3%, -2.9 eq) | Clock: 18:54):** Played `12J DUI` (22) vs. Optimal `2H VEE` (20). Played 12J DUI for 22 points, a small mistake (1.28% win loss) that left EEEV instead of the slightly better defensive leave from 2H VEE.
- **Turn 6 (`AEEEKOV` — Optimal):** Played `N5 EVOKE` (31) vs. Optimal `N5 EVOKE` (31). Played N5 EVOKE for 31 points, executing the top engine choice and retaining an optimal AE leave.
- **Turn 7 (`AEEHIRS` — Suboptimal (0.3%, -0.6 eq)):** Played `1H EH` (24) vs. Optimal `1J ASHIER` (45). Played 1H EH for 24 points, a small inaccuracy compared to ASHIER for 45 points, leaving a slightly heavier distribution of AEEIRS.
- **Turn 8 (`AEEIORS` — Small (2.3%, -12.9 eq)):** Played `O7 ES` (32) vs. Optimal `7F OA(T)E(R)` (22). Played O7 ES for 32 points, representing a small mistake (2.31% win loss) that bypassed more balanced board-control options like OA(T)E(R).
- **Turn 9 (`ABEINOR` — Medium (4.2%, -7.7 eq) | Clock: 9:20):** Played `O1 BRAIN` (26) vs. Optimal `O1 ROBIN` (26). Played O1 BRAIN for 26 points, a medium mistake (4.22% win loss) where O1 ROBIN offered superior leave equity with the AE combination.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>O1 ROBIN</code> (26) | Rack: <code>ABEINOR</code></summary>

  ![Turn 9 Board: O1 ROBIN](../boards/turn-09-O1-ROBIN.svg)

  </details>

- **Turn 10 (`EJORSTU` — Optimal | Clock: 8:46):** Played `13G JOUSTER` (110) vs. Optimal `13G JOUSTER` (110). Played 13G JOUSTER for 110 points, converting the J cleanly into a massive triple-lane score that locked up the win probability.
- **Turn 11 (`?CDEGLR` — Optimal | Clock: 4:59):** Played `C2 GEL(I)D` (14) vs. Optimal `C2 REG(I)LD` (20). Played C2 GEL(I)D for 14 points, yielding minor equity to the top-engine REG(I)LD while navigating the pre-endgame phase.
- **Turn 12 (`?CEILRT` — Optimal):** Played `B5 (V)ERTICaL` (75) vs. Optimal `B5 (V)ERTICaL` (75). Played B5 (V)ERTICaL for 75 points, cleanly executing the optimal endgame outplay to seal the final spread.
