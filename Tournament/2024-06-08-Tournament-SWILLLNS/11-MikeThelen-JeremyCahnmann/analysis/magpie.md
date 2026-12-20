# Scrabble Game Analysis: Mike Thelen vs. Jeremy Cahnmann

- **Final Score:** Mike Thelen 473 – Jeremy Cahnmann 353
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 5 | 0.7% | 6/0/0 | 1.20 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `AAGIOST` | `8D TAIGA` (14) | `8H AGIO` (10, lv `AST`) | 2.9% | Small | 24:13 |
| 2 | MikeThelen | Early (76) | `ADGNORS` | `10G DRAGONS` (68) | `I2 DRAGONS` (68) | 1.1% | Small | 23:15 |
| 3 | MikeThelen | Early (65) | `?AIJRUV` | `E5 JUR(AT)` (24, lv `?AIV`) | `12B J(E)U` (20, lv `?AIRV`) | 2.0% | Small | - |
| 4 | MikeThelen | Early (55) | `?AINOVY` | `M3 sYNOVIA(S)` (86) | `M3 sYNOVIA(S)` (86) | 0.0% | - | - |
| 5 | MikeThelen | Middle (45) | `BNOPRWZ` | `10B Z(I)P` (39, lv `BNORW`) | `6D W(U)Z` (35, lv `BNOPR`) | 0.5% | Small | - |
| 6 | MikeThelen | Middle (43) | `BBMNORW` | `12C (E)MBROWN` (36, lv `B`) | `D12 WOMB` (40, lv `BNR`) | 1.1% | Small | - |
| 7 | MikeThelen | Middle (35) | `?ABDIMY` | `H12 (W)ADY` (33, lv `?BIM`) | `J4 AMID` (31, lv `?BY`) | 0.9% | Small | 12:57 |
| 8 | MikeThelen | Middle (30) | `?ABEIIM` | `O5 IMI(T)ABlE` (62) | `O5 IMI(T)ABlE` (62) | 0.0% | - | - |
| 9 | MikeThelen | Middle (16) | `AEEINRR` | `13H (A)ERIER` (17, lv `AN`) | `14E REE(D)` (16, lv `AINR`) | 0.3% | None | 9:14 |
| 10 | MikeThelen | Middle (8) | `AEFHNQU` | `H2 QUEAN` (27, lv `FH`) | `H2 QUEAN` (27, lv `FH`) | 0.0% | - | - |
| 11 | MikeThelen | Endgame (0) | `ACEEFHL` | `D1 CHELA` (39, lv `EF`) | `D1 CHELA` (39, lv `EF`) | 0.0% | - | 4:33 |
| 12 | MikeThelen | Endgame (0) | `EF` | `12L FE` (22) | `12L FE` (22) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated JeremyCahnmann 473-353 with an engine-measured mistake index of 1.2 and zero medium or large mistakes. The player maintained high accuracy across 12 turns, capitalizing on clean bingo execution and efficient scoring. Play remained steady throughout, featuring five optimal moves and six minor inaccuracies.

## Key Mistake Patterns & Top Takeaways

1. Prioritize cleaner leaves when evaluating opening plays; minor point sacrifices on the board can secure superior vowel/consonant balance for subsequent turns.
2. Execute high-scoring power tile placements, such as DRAGONS and SYNOVIA, to pressure the opponent and dominate board geometry.
3. Maintain strict endgame tile tracking and calculation accuracy to secure optimal out plays without leaking equity.

## Clock & Time-Trouble Review

Clock usage was managed effectively without falling into time trouble (<= 3:00 remaining). Heavy clock expenditure occurred during complex middle-game phases, but no time-pressure errors were registered.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AAGIOST` — Small (2.9%) | Clock: 24:13):** Played `8D TAIGA` (14) vs. Optimal `8H AGIO` (10). Played 8D TAIGA for 14 points, yielding a small mistake over 8H AGIO due to a slightly suboptimal rack leave.
- **Turn 2 (`ADGNORS` — Small (1.1%, -2.7 eq) | Clock: 23:15):** Played `10G DRAGONS` (68) vs. Optimal `I2 DRAGONS` (68). Played 10G DRAGONS for 68 points, matching the top-scoring structure with a negligible win probability loss.
- **Turn 3 (`?AIJRUV` — Small (2.0%, -5.0 eq)):** Played `E5 JUR(AT)` (24) vs. Optimal `12B J(E)U` (20). Played E5 JUR(AT) for 24 points, a small inaccuracy compared to 12B J(E)U which preserved better structural leave.
- **Turn 4 (`?AINOVY` — Optimal):** Played `M3 sYNOVIA(S)` (86) vs. Optimal `M3 sYNOVIA(S)` (86). Played M3 sYNOVIA(S) for 86 points, executing the optimal engine-approved bingo perfectly.
- **Turn 5 (`BNOPRWZ` — Small (0.5%, -0.1 eq)):** Played `10B Z(I)P` (39) vs. Optimal `6D W(U)Z` (35). Played 10B Z(I)P for 39 points, sacrificing a fraction of equity compared to 6D W(U)Z for a minor score gain.
- **Turn 6 (`BBMNORW` — Small (1.1%, -2.0 eq)):** Played `12C (E)MBROWN` (36) vs. Optimal `D12 WOMB` (40). Played 12C (E)MBROWN for 36 points, slightly trailing the optimal D12 WOMB in equity loss.
- **Turn 7 (`?ABDIMY` — Small (0.9%, +2.3 eq) | Clock: 12:57):** Played `H12 (W)ADY` (33) vs. Optimal `J4 AMID` (31). Played H12 (W)ADY for 33 points, a minor deviation from the J4 AMID candidate line.
- **Turn 8 (`?ABEIIM` — Optimal):** Played `O5 IMI(T)ABlE` (62) vs. Optimal `O5 IMI(T)ABlE` (62). Played O5 IMI(T)ABlE for 62 points, matching the optimal choice exactly with zero equity loss.
- **Turn 9 (`AEEINRR` — Suboptimal (0.3%, -2.0 eq) | Clock: 9:14):** Played `13H (A)ERIER` (17) vs. Optimal `14E REE(D)` (16). Played 13H (A)ERIER for 17 points, conceding a minor win probability loss against 14E REE(D).
- **Turn 10 (`AEFHNQU` — Optimal):** Played `H2 QUEAN` (27) vs. Optimal `H2 QUEAN` (27). Played H2 QUEAN for 27 points, securing the exact optimal play with zero win probability loss.
- **Turn 11 (`ACEEFHL` — Optimal | Clock: 4:33):** Played `D1 CHELA` (39) vs. Optimal `D1 CHELA` (39). Played D1 CHELA for 39 points in the endgame, executing the top-ranked optimal move.
- **Turn 12 (`EF` — Optimal):** Played `12L FE` (22) vs. Optimal `12L FE` (22). Played 12L FE for 22 points, flawlessly closing out the final rack exchange of the game.
