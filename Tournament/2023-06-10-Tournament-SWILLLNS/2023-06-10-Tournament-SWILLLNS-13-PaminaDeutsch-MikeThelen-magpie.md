# Scrabble Game Analysis: Pamina Deutsch vs. Mike Thelen

- **Final Score:** Pamina Deutsch 316 – Mike Thelen 440
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 6 | 1.7% | 3/2/1 | 2.60 | - | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (81) | `AABEIOR` | `7B AEROBIA` (63) | `7B AEROBIA` (63) | 0.0% | - | 23:52 |
| 2 | MikeThelen | Early (69) | `AEILOOS` | `L4 LOOI(E)` (10, lv `AES`) | `L4 LOOI(E)` (10, lv `AES`) | 0.0% | - | 21:53 |
| 3 | MikeThelen | Early (62) | `AAEEOOS` | `J7 O(D)EA` (7, lv `AEOS`) | `(exch AEOO)` (0, lv `AES`) | 1.3% | Small | 21:06 |
| 4 | MikeThelen | Early (56) | `ACEHORS` | `5D CHOREAS` (80) | `A8 (T)HORACES` (92) | 5.0% | Medium | 20:28 |
| 5 | MikeThelen | Middle (49) | `ACIRRUY` | `J2 CUR(S)` (12) | `H1 CURI(E)` (24, lv `ARY`) | 7.9% | Large | 14:13 |
| 6 | MikeThelen | Middle (39) | `AGILRUY` | `2L YAG` (20) | `M10 UGLY` (18, lv `AIR`) | 3.7% | Medium | 11:26 |
| 7 | MikeThelen | Middle (33) | `GILRRUU` | `K10 GURU` (13) | `H1 GUIL(E)` (21, lv `RRU`) | 1.7% | Small | 11:04 |
| 8 | MikeThelen | Middle (29) | `EFILORV` | `12D FRIVOLE(R)` (80) | `12D FRIVOLE(R)` (80) | 0.0% | - | 10:50 |
| 9 | MikeThelen | Middle (18) | `EGMNNRT` | `H1 TENG(E)` (24, lv `MNR`) | `H11 N(O)MEN` (21, lv `GRT`) | 0.7% | Small | - |
| 10 | MikeThelen | Middle (8) | `AEIMNNR` | `A8 (T)RAINMEN` (83) | `A8 (T)RAINMEN` (83) | 0.0% | - | - |
| 11 | MikeThelen | Endgame (0) | `DHOQSTZ` | `10A (A)ZOTH` (37, lv `DQS`) | `10A (A)ZO` (32, lv `DHQST`) | 0.0% | - | 3:38 |
| 12 | MikeThelen | Endgame (0) | `DQS` | `F1 Q(i)S` (11, lv `D`) | `F1 Q(i)S` (11, lv `D`) | 0.0% | - | 3:25 |

---

## High-Level Summary

MikeThelen defeated Pamina Deutsch 440 to 316 in a 12-turn game using the NWL23 lexicon. The engine evaluation noted a mistake index of 2.6 across six optimal moves, featuring one large mistake and two medium inaccuracies that cost win equity. Despite these technical missteps, the final outcome remained secure due to strong scoring plays later in the match.

## Key Mistake Patterns & Top Takeaways

1. Prioritize candidate moves that yield superior leave and board position over conservative dumping; missing the optimal bingo slot on turn 4 with CHOREAS cost substantial equity.
2. Manage clock allocation effectively to avoid deep sinks that force suboptimal tactical choices in the middle game, such as spending over six minutes on turn 5.
3. Retain precise tile tracking entering the endgame to optimize low-value leaves, as seen when dumping auxiliary consonants with AZOTH.

## Clock & Time-Trouble Review

Clock tracking shows a significant time sink on turn 5, consuming 375 seconds. Although no moves fell strictly under the 3-minute time trouble threshold, heavy clock usage in the middle game compressed available time for subsequent turns.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AABEIOR` — Optimal | Clock: 23:52):** Played `7B AEROBIA` (63) vs. Optimal `7B AEROBIA` (63). Played 7B AEROBIA for 63 points, matching the optimal opening move and emptying the rack cleanly.
- **Turn 2 (`AEILOOS` — Optimal | Clock: 21:53):** Played `L4 LOOI(E)` (10) vs. Optimal `L4 LOOI(E)` (10). Played L4 LOOI(E) for 10 points, a standard low-scoring dump that preserves a workable AES leave.
- **Turn 3 (`AAEEOOS` — Small (1.3%, -1.1 eq) | Clock: 21:06):** Played `J7 O(D)EA` (7) vs. Optimal `(exch AEOO)` (0). Played J7 O(D)EA for 7 points instead of exchanging AEOO, marking a small mistake that slightly degraded win equity.
- **Turn 4 (`ACEHORS` — Medium (5.0%, -10.4 eq) | Clock: 20:28):** Played `5D CHOREAS` (80) vs. Optimal `A8 (T)HORACES` (92). Played 5D CHOREAS for 80 points, missing the optimal A8 (T)HORACES which scored 92 and left nothing, registering as a medium mistake.
- **Turn 5 (`ACIRRUY` — Large (7.9%) | Clock: 14:13):** Played `J2 CUR(S)` (12) vs. Optimal `H1 CURI(E)` (24). Played J2 CUR(S) for 12 points after a 375-second think, missing H1 CURI(E) for 24 points and causing a large mistake.
- **Turn 6 (`AGILRUY` — Medium (3.7%) | Clock: 11:26):** Played `2L YAG` (20) vs. Optimal `M10 UGLY` (18). Played 2L YAG for 20 points, a medium mistake that bypassed M10 UGLY for 18 points due to inferior leave coordination.
- **Turn 7 (`GILRRUU` — Small (1.7%) | Clock: 11:04):** Played `K10 GURU` (13) vs. Optimal `H1 GUIL(E)` (21). Played K10 GURU for 13 points, a small mistake that failed to secure the higher-scoring H1 GUIL(E) line.
- **Turn 8 (`EFILORV` — Optimal | Clock: 10:50):** Played `12D FRIVOLE(R)` (80) vs. Optimal `12D FRIVOLE(R)` (80). Played 12D FRIVOLE(R) for 80 points, accurately executing the optimal move to clear a heavy rack.
- **Turn 9 (`EGMNNRT` — Small (0.7%, --5.3 eq)):** Played `H1 TENG(E)` (24) vs. Optimal `H11 N(O)MEN` (21). Played H1 TENG(E) for 24 points, a small inaccuracy compared to H11 N(O)MEN.
- **Turn 10 (`AEIMNNR` — Optimal):** Played `A8 (T)RAINMEN` (83) vs. Optimal `A8 (T)RAINMEN` (83). Played A8 (T)RAINMEN for 83 points, matching the optimal move to seal a dominant board position.
- **Turn 11 (`DHOQSTZ` — Optimal | Clock: 3:38):** Played `10A (A)ZOTH` (37) vs. Optimal `10A (A)ZO` (32). Played 10A (A)ZOTH for 37 points, choosing extra score over the optimal 10A (A)ZO leave refinement in the endgame.
- **Turn 12 (`DQS` — Optimal | Clock: 3:25):** Played `F1 Q(i)S` (11) vs. Optimal `F1 Q(i)S` (11). Played F1 Q(i)S for 11 points, executing the optimal endgame disposal of the Q tile.
