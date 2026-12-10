# Scrabble Game Analysis: Mike Thelen vs. Jeremy Cahnmann

- **Final Score:** Mike Thelen 473 – Jeremy Cahnmann 353
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 9 | 0.4% | 3/0/0 | 0.60 | 2183 | 3 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `AAGIOST` | `8D TAIGA` (14, lv `OS`) | `8H AGIO` (10, lv `AST`) | 1.7% | Small | 24:13 |
| 3 | MikeThelen | Early (76) | `ADGNORS` | `10G DRAGONS` (68) | `10G DRAGONS` (68) | 0.0% | - | 23:15 |
| 5 | MikeThelen | Early (65) | `?AIJRUV` | `E5 JUR(AT)` (24, lv `?AIV`) | `12B J(E)U` (20, lv `?AIRV`) | 1.4% | Small | - |
| 7 | MikeThelen | Early (55) | `?AINOVY` | `M3 sYNOVIA(S)` (86) | `M3 sYNOVIA(S)` (86) | 0.0% | - | - |
| 9 | MikeThelen | Middle (45) | `BNOPRWZ` | `10B Z(I)P` (39, lv `BNORW`) | `B10 BOW` (35, lv `NPRZ`) | 1.2% | Small | - |
| 11 | MikeThelen | Middle (43) | `BBMNORW` | `12C (E)MBROWN` (36, lv `B`) | `D12 WOMB` (40, lv `BNR`) | 0.0% | - | - |
| 13 | MikeThelen | Middle (35) | `?ABDIMY` | `H12 (W)ADY` (33, lv `?BIM`) | `H12 (W)ADY` (33, lv `?BIM`) | 0.0% | - | 12:57 |
| 15 | MikeThelen | Middle (30) | `?ABEIIM` | `O5 IMI(T)ABlE` (62) | `O5 IMI(T)ABlE` (62) | 0.0% | - | - |
| 17 | MikeThelen | Middle (16) | `AEEINRR` | `13H (A)ERIER` (17, lv `AN`) | `13H (A)ERIER` (17, lv `AN`) | 0.0% | - | 9:14 |
| 19 | MikeThelen | Middle (8) | `AEFHNQU` | `H2 QUEAN` (27, lv `FH`) | `H2 QUEAN` (27, lv `FH`) | 0.0% | - | - |
| 21 | MikeThelen | Endgame (0) | `ACEEFHL` | `D1 CHELA` (39) | `D1 CHELA` (39) | 0.0% | - | 4:33 |
| 23 | MikeThelen | Endgame (0) | `EF` | `12L FE` (22) | `12L FE` (22) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Jeremy Cahnmann 473-353 with a mistake index of 0.60 and an estimated ELO of 2183. The player maintained high accuracy across 12 turns with three small inaccuracies and zero medium or large errors. Sound tile tracking and endgame conversions secured the comfortable spread victory.

## Key Mistake Patterns & Top Takeaways

1. Prioritize cleaner rack leaves over immediate small scoring gains on early board openings, as demonstrated by the Turn 1 and Turn 5 sub-optimal scoring choices.
2. Manage heavy clock expenditure in complex middle-game positions to avoid potential time pressure later in the match.
3. Utilize precise pre-endgame tracking of remaining tiles to execute optimal closing sequences like the Turn 21 CHELA and Turn 23 FE plays.

## Clock & Time-Trouble Review

Clock management was generally steady, though heavy time was consumed on Turn 13 (618 seconds spent). No moves crossed into critical time trouble (under 3:00 remaining), and the remaining clock was sufficient to navigate the endgame cleanly.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AAGIOST` — Small (1.7%, -4.3 eq) | Clock: 24:13):** Played `8D TAIGA` (14) vs. Optimal `8H AGIO` (10). Played 8D TAIGA for 14 points, yielding a small equity loss compared to 8H AGIO due to inferior leave retention.
- **Turn 3 (`ADGNORS` — Optimal | Clock: 23:15):** Played `10G DRAGONS` (68) vs. Optimal `10G DRAGONS` (68). Played 10G DRAGONS for 0.0 equity loss, perfectly executing the optimal bingo to capitalize on the open board.
- **Turn 5 (`?AIJRUV` — Small (1.4%, -5.1 eq)):** Played `E5 JUR(AT)` (24) vs. Optimal `12B J(E)U` (20). Played E5 JUR(AT) for 24 points, accepting a minor equity loss to secure immediate points with the blank tile.
- **Turn 7 (`?AINOVY` — Optimal):** Played `M3 sYNOVIA(S)` (86) vs. Optimal `M3 sYNOVIA(S)` (86). Played M3 sYNOVIA(S) for 86 points, matching the optimal top-engine candidate for maximum score and board control.
- **Turn 9 (`BNOPRWZ` — Small (1.2%, -1.2 eq)):** Played `10B Z(I)P` (39) vs. Optimal `B10 BOW` (35). Played 10B Z(I)P for 39 points, incurring a small loss while deploying the Z power tile in the middle game.
- **Turn 11 (`BBMNORW` — Optimal):** Played `12C (E)MBROWN` (36) vs. Optimal `D12 WOMB` (40). Played 12C (E)MBROWN for 36 points, keeping a single B tile and staying very close to the optimal D12 WOMB line.
- **Turn 13 (`?ABDIMY` — Optimal | Clock: 12:57):** Played `H12 (W)ADY` (33) vs. Optimal `H12 (W)ADY` (33). Played H12 (W)ADY for 33 points, executing the top-engine play and burning significant clock time to verify the line.
- **Turn 15 (`?ABEIIM` — Optimal):** Played `O5 IMI(T)ABlE` (62) vs. Optimal `O5 IMI(T)ABlE` (62). Played O5 IMI(T)ABlE for 62 points, hitting the optimal bingo to heavily solidify win equity.
- **Turn 17 (`AEEINRR` — Optimal | Clock: 9:14):** Played `13H (A)ERIER` (17) vs. Optimal `13H (A)ERIER` (17). Played 13H (A)ERIER for 17 points, maintaining optimal play to drain the bag efficiently.
- **Turn 19 (`AEFHNQU` — Optimal):** Played `H2 QUEAN` (27) vs. Optimal `H2 QUEAN` (27). Played H2 QUEAN for 27 points, safely deploying the Q tile without risking unnecessary score leakage.
- **Turn 21 (`ACEEFHL` — Optimal | Clock: 4:33):** Played `D1 CHELA` (39) vs. Optimal `D1 CHELA` (39). Played D1 CHELA for 39 points, executing the optimal endgame scoring move with zero tiles remaining in the bag.
- **Turn 23 (`EF` — Optimal):** Played `12L FE` (22) vs. Optimal `12L FE` (22). Played 12L FE for 22 points, accurately closing out the board in the final endgame phase.
