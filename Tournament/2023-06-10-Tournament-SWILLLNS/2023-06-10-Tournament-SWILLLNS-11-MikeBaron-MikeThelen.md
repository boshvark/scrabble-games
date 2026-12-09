# Scrabble Game Analysis: Mike Baron vs. Mike Thelen

- **Final Score:** Mike Baron 387 – Mike Thelen 345
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 2 | 6.3% | 3/3/5 | 7.10 | 1287 | 4 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (80) | `CEIIOTU` | `E5 IOT(A)` (8, lv `CEIU`) | `D4 COUT(H)IE` (24, lv `I`) | 8.5% | Large | - |
| 4 | MikeThelen | Early (73) | `CEEINQU` | `D2 CINQ` (41, lv `EEU`) | `10A QUE(R)CINE` (73) | 19.6% | Large | 18:47 |
| 6 | MikeThelen | Early (65) | `DDEENUU` | `2B UN(C)UED` (22, lv `DE`) | `2B UN(C)UED` (22, lv `DE`) | 0.0% | - | 16:50 |
| 8 | MikeThelen | Early (54) | `ADEEIRW` | `K1 (A)REAWIDE` (74) | `K1 (A)WEARIED` (74) | 0.5% | Small | 15:42 |
| 10 | MikeThelen | Middle (43) | `ABFINOO` | `F6 FO(G)` (30, lv `ABINO`) | `F6 FI(G)O` (31, lv `ABNO`) | 0.3% | Small | 14:44 |
| 12 | MikeThelen | Middle (38) | `ABHINNO` | `7K (D)AH` (29, lv `BINNO`) | `L4 HON` (29, lv `ABIN`) | 6.3% | Medium | 14:19 |
| 14 | MikeThelen | Middle (33) | `ABINNOS` | `4J N(A)B` (10, lv `AINOS`) | `O7 B(E)SONIAN` (67) | 20.7% | Large | - |
| 16 | MikeThelen | Middle (24) | `AIMNOSV` | `H3 VIM` (13, lv `ANOS`) | `F13 AVI` (19, lv `MNOS`) | 4.0% | Medium | - |
| 18 | MikeThelen | Middle (19) | `AALNOSV` | `10B VA(R)` (14, lv `ALNOS`) | `10G VASAL` (27, lv `NO`) | 2.0% | Small | 6:44 |
| 20 | MikeThelen | Middle (13) | `AGLNOSS` | `10N GO` (15, lv `ALNSS`) | `14E SLOGANS` (69) | 7.2% | Large | 5:22 |
| 22 | MikeThelen | EarlyPE (6) | `AAILNSS` | `1A A(J)I` (32, lv `ALNSS`) | `10I SAIL` (31, lv `ANS`) | 6.0% | Medium | 5:04 |
| 24 | MikeThelen | EarlyPE (2) | `AILNRSS` | `11I SNAILS` (17, lv `R`) | `6K (I)S` (13, lv `AILNRS`) | +22 pts | Large | 3:10 |
| 26 | MikeThelen | Endgame (0) | `EPR` | `F10 REP` (24) | `F10 REP` (24) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen lost to Mike Baron 345 to 387 in a game featuring numerous heavy errors. The engine evaluated the player's performance at an estimated 1287 ELO, marked by five large mistakes and three medium inaccuracies. Strategic conversion failures on open scoring boards and missed bingo opportunities heavily contributed to the negative spread outcome.

## Key Mistake Patterns & Top Takeaways

1. Capitalize on high-scoring extensions and bingo boards rather than settling for low-scoring dumps, as seen on turns 4, 14, and 20 where massive point swings were missed.
2. Pay close attention to power tiles and balanced leaves; playing weak 8-point dumps with a Q or heavy consonants severely limits win equity.
3. Manage pre-endgame board control and leave construction carefully to prevent opponents from easily locking down scoring lanes.

## Clock & Time-Trouble Review

Clock usage was generally adequate with no instances of direct time trouble (under three minutes), though heavy time was burned on turn 18 (455 seconds) resulting in a small mistake.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`CEIIOTU` — Large (8.5%, -22.9 eq)):** Played `E5 IOT(A)` (8) vs. Optimal `D4 COUT(H)IE` (24). Played E5 IOT(A) for 8 points, missing the optimal COUTHIE setup at D4 for 24 points and a superior vowel leave.
- **Turn 4 (`CEEINQU` — Large (19.6%, -44.2 eq) | Clock: 18:47):** Played `D2 CINQ` (41) vs. Optimal `10A QUE(R)CINE` (73). Played D2 CINQ for 41 points, leaving behind the much stronger Quercine bingo line at 10A for 73 points.
- **Turn 6 (`DDEENUU` — Optimal | Clock: 16:50):** Played `2B UN(C)UED` (22) vs. Optimal `2B UN(C)UED` (22). Played 2B UN(C)UED for 22 points, matching the optimal engine line while retaining a workable DE leave.
- **Turn 8 (`ADEEIRW` — Small (0.5%, -1.0 eq) | Clock: 15:42):** Played `K1 (A)REAWIDE` (74) vs. Optimal `K1 (A)WEARIED` (74). Played K1 (A)REAWIDE for 74 points, a near-optimal parallel play that marginally trails WEARIED in equity.
- **Turn 10 (`ABFINOO` — Small (0.3%, -1.0 eq) | Clock: 14:44):** Played `F6 FO(G)` (30) vs. Optimal `F6 FI(G)O` (31). Played F6 FO(G) for 30 points, a minor concession compared to FIGO to manage the ABNO leave.
- **Turn 12 (`ABHINNO` — Medium (6.3%, -11.9 eq) | Clock: 14:19):** Played `7K (D)AH` (29) vs. Optimal `L4 HON` (29). Played 7K (D)AH for 29 points, missing the L4 HON placement which offered better rack coordination.
- **Turn 14 (`ABINNOS` — Large (20.7%, -40.3 eq)):** Played `4J N(A)B` (10) vs. Optimal `O7 B(E)SONIAN` (67). Played 4J N(A)B for 10 points, completely bypassing the BESONIAN bingo at O7 or H7 which cost over 40 equity points.
- **Turn 16 (`AIMNOSV` — Medium (4.0%, -6.1 eq)):** Played `H3 VIM` (13) vs. Optimal `F13 AVI` (19). Played H3 VIM for 13 points, a low-scoring defensive maneuver that traded away winning percentage compared to available opening extensions like AVI.
- **Turn 18 (`AALNOSV` — Small (2.0%, -16.9 eq) | Clock: 6:44):** Played `10B VA(R)` (14) vs. Optimal `10G VASAL` (27). Played 10B VA(R) for 14 points after burning heavy clock, missing the higher-scoring VASAL play at 10G.
- **Turn 20 (`AGLNOSS` — Large (7.2%, -41.3 eq) | Clock: 5:22):** Played `10N GO` (15) vs. Optimal `14E SLOGANS` (69). Played 10N GO for 15 points, missing the SLOGANS bingo at 14E which was critical for staying competitive.
- **Turn 22 (`AAILNSS` — Medium (6.0%, -26.0 eq) | Clock: 5:04):** Played `1A A(J)I` (32) vs. Optimal `10I SAIL` (31). Played 1A A(J)I for 32 points, converting a pre-endgame rack sub-optimally instead of developing SAIL at 10I.
- **Turn 24 (`AILNRSS` — Large (+22 pts, -22.0 eq) | Clock: 3:10):** Played `11I SNAILS` (17) vs. Optimal `6K (I)S` (13). Played 11I SNAILS for 17 points in the pre-endgame phase, leaking equity in a tight board state.
- **Turn 26 (`EPR` — Optimal):** Played `F10 REP` (24) vs. Optimal `F10 REP` (24). Played F10 REP for 24 points, cleanly executing the final endgame tile disposal.
