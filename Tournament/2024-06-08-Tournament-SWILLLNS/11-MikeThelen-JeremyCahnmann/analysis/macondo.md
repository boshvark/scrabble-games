# Scrabble Game Analysis: Mike Thelen vs. Jeremy Cahnmann

- **Final Score:** Mike Thelen 473 – Jeremy Cahnmann 353
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 9 | 0.4% | 3/0/0 | 0.60 | 2183 | 3 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `AAGIOST` | `8D TAIGA` (14, lv `OS`) | `8H AGIO` (10, lv `AST`) | 1.7% | Small | 24:13 |
| 2 | MikeThelen | Early (76) | `ADGNORS` | `10G DRAGONS` (68) | `10G DRAGONS` (68) | 0.0% | - | 23:15 |
| 3 | MikeThelen | Early (65) | `?AIJRUV` | `E5 JUR(AT)` (24, lv `?AIV`) | `12B J(E)U` (20, lv `?AIRV`) | 1.4% | Small | - |
| 4 | MikeThelen | Early (55) | `?AINOVY` | `M3 sYNOVIA(S)` (86) | `M3 sYNOVIA(S)` (86) | 0.0% | - | - |
| 5 | MikeThelen | Middle (45) | `BNOPRWZ` | `10B Z(I)P` (39, lv `BNORW`) | `B10 BOW` (35, lv `NPRZ`) | 1.2% | Small | - |
| 6 | MikeThelen | Middle (43) | `BBMNORW` | `12C (E)MBROWN` (36, lv `B`) | `D12 WOMB` (40, lv `BNR`) | 0.0% | - | - |
| 7 | MikeThelen | Middle (35) | `?ABDIMY` | `H12 (W)ADY` (33, lv `?BIM`) | `H12 (W)ADY` (33, lv `?BIM`) | 0.0% | - | 12:57 |
| 8 | MikeThelen | Middle (30) | `?ABEIIM` | `O5 IMI(T)ABlE` (62) | `O5 IMI(T)ABlE` (62) | 0.0% | - | - |
| 9 | MikeThelen | Middle (16) | `AEEINRR` | `13H (A)ERIER` (17, lv `AN`) | `13H (A)ERIER` (17, lv `AN`) | 0.0% | - | 9:14 |
| 10 | MikeThelen | Middle (8) | `AEFHNQU` | `H2 QUEAN` (27, lv `FH`) | `H2 QUEAN` (27, lv `FH`) | 0.0% | - | - |
| 11 | MikeThelen | Endgame (0) | `ACEEFHL` | `D1 CHELA` (39) | `D1 CHELA` (39) | 0.0% | - | 4:33 |
| 12 | MikeThelen | Endgame (0) | `EF` | `12L FE` (22) | `12L FE` (22) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated JeremyCahnmann 473-353 with an estimated ELO of 2183 and an engine-assessed mistake index of 0.60. The player executed 9 optimal moves out of 12 turns, incurring three small mistakes without any medium or large errors. Sound tile tracking and precise pre-endgame management maintained control throughout.

## Key Mistake Patterns & Top Takeaways

1. Prioritize rack leave balance on opening plays rather than forcing low-scoring dumps that concede unnecessary equity.
2. Manage heavy clock expenditure earlier in the game to avoid potential time trouble during complex pre-endgame permutations.
3. Handle power tiles by coordinating positional placement with scoring upside to prevent defensive counterplay.

## Clock & Time-Trouble Review

Clock usage was generally adequate, though heavy time was consumed on turn 7 (spending 618 seconds), leaving 4:33 by turn 11. No mistakes occurred under direct time trouble thresholds.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AAGIOST` — Small (1.7%, -4.3 eq) | Clock: 24:13):** Played `8D TAIGA` (14) vs. Optimal `8H AGIO` (10). Played 8D TAIGA for 14 points, yielding a small mistake over 8H AGIO due to inferior leave evaluation.
- **Turn 2 (`ADGNORS` — Optimal | Clock: 23:15):** Played `10G DRAGONS` (68) vs. Optimal `10G DRAGONS` (68). Played 10G DRAGONS for 68 points, finding the optimal scoring play to clear the heavy vowel-consonant imbalance.
- **Turn 3 (`?AIJRUV` — Small (1.4%, -5.1 eq)):** Played `E5 JUR(AT)` (24) vs. Optimal `12B J(E)U` (20). Played E5 JURAT for 24 points, committing a small mistake by bypassing 12B JEU which preserved a superior leave.
- **Turn 4 (`?AINOVY` — Optimal):** Played `M3 sYNOVIA(S)` (86) vs. Optimal `M3 sYNOVIA(S)` (86). Played M3 SYNOVIAS for 86 points, executing the optimal bingo to capitalize on board geometry.
- **Turn 5 (`BNOPRWZ` — Small (1.2%, -1.2 eq)):** Played `10B Z(I)P` (39) vs. Optimal `B10 BOW` (35). Played 10B ZIP for 39 points, registering a small mistake compared to B10 BOW for rack management.
- **Turn 6 (`BBMNORW` — Optimal):** Played `12C (E)MBROWN` (36) vs. Optimal `D12 WOMB` (40). Played 12C EMBROWN for 36 points, executing an engine-approved line very close to the optimal D12 WOMB.
- **Turn 7 (`?ABDIMY` — Optimal | Clock: 12:57):** Played `H12 (W)ADY` (33) vs. Optimal `H12 (W)ADY` (33). Played H12 WADY for 33 points, executing the optimal play while expending significant clock time.
- **Turn 8 (`?ABEIIM` — Optimal):** Played `O5 IMI(T)ABlE` (62) vs. Optimal `O5 IMI(T)ABlE` (62). Played O5 IMITABLE for 62 points, converting the rack into an optimal bingo continuation.
- **Turn 9 (`AEEINRR` — Optimal | Clock: 9:14):** Played `13H (A)ERIER` (17) vs. Optimal `13H (A)ERIER` (17). Played 13H AERIER for 17 points, executing the optimal low-scoring play to manage duplicates.
- **Turn 10 (`AEFHNQU` — Optimal):** Played `H2 QUEAN` (27) vs. Optimal `H2 QUEAN` (27). Played H2 QUEAN for 27 points, accurately retaining Q-control with the optimal leave.
- **Turn 11 (`ACEEFHL` — Optimal | Clock: 4:33):** Played `D1 CHELA` (39) vs. Optimal `D1 CHELA` (39). Played D1 CHELA for 39 points, executing the optimal endgame line.
- **Turn 12 (`EF` — Optimal):** Played `12L FE` (22) vs. Optimal `12L FE` (22). Played 12L FE for 22 points, closing out the game with the sole legal endgame continuation.
