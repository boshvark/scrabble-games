# Scrabble Game Analysis: Carla Cree vs. Mike Thelen

- **Final Score:** Carla Cree 424 – Mike Thelen 285
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 5 | 2.6% | 3/4/1 | 3.60 | - | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (79) | `AEIIIOT` | `J6 OI(D)IA` (10, lv `EIT`) | `J6 OI(D)IA` (10, lv `EIT`) | 0.0% | - | - |
| 2 | MikeThelen | Early (75) | `AEIIIOT` | `F7 I(N)IA` (6, lv `EIOT`) | `(exch IIIO)` (0, lv `AET`) | 0.3% | None | 23:24 |
| 3 | MikeThelen | Early (68) | `?EIOPTU` | `L4 PITEOUs` (70) | `14H wIPEOUT` (84) | 6.1% | Medium | 21:38 |
| 4 | MikeThelen | Early (54) | `AACFNRY` | `M3 CANARY` (40, lv `F`) | `M3 CANARY` (40, lv `F`) | 0.0% | - | 19:13 |
| 5 | MikeThelen | Middle (43) | `FJLNPQS` | `pass` (0) | `(exch FLNQ)` (0, lv `JPS`) | 13.3% | Large | - |
| 6 | MikeThelen | Middle (41) | `FJLNPQS` | `6L (TA)J` (26) | `(exch FLNPQ)` (0, lv `JS`) | 2.6% | Small | 18:25 |
| 7 | MikeThelen | Middle (36) | `EFLNPQS` | `M11 P(E)LF` (18, lv `ENQS`) | `14J PELFS` (38, lv `NQ`) | 3.7% | Medium | 16:19 |
| 8 | MikeThelen | Middle (32) | `ENQSSTY` | `15M STY` (28, lv `ENQS`) | `14C STEY` (27, lv `NQS`) | 1.0% | Small | 14:35 |
| 9 | MikeThelen | Middle (25) | `EENOQSU` | `I2 QUEEN` (17) | `O12 QUE(Y)` (26, lv `ENOS`) | 6.2% | Medium | 10:30 |
| 10 | MikeThelen | Middle (18) | `DDLLMOS` | `13B L(AN)D` (5) | `5H D(E)` (3, lv `DLLMOS`) | 3.1% | Medium | - |
| 11 | MikeThelen | Middle (10) | `DELMOSW` | `10F (A)W` (5) | `H4 WO` (20, lv `DELMS`) | 0.5% | Small | - |
| 12 | MikeThelen | EarlyPE (6) | `DEHLMOS` | `14A SOL` (23) | `14G H(E)MES` (32, lv `DLO`) | 0.0% | - | - |
| 13 | MikeThelen | Endgame (0) | `DEHIMRW` | `J1 HID` (28, lv `EMRW`) | `J1 MID` (27, lv `EHRW`) | 0.0% | - | - |
| 14 | MikeThelen | Endgame (0) | `EMRW` | `O1 (T)ERM` (9, lv `W`) | `B9 WE` (16, lv `MR`) | 0.0% | - | - |

---

## High-Level Summary

Mike Thelen lost to Carla Cree 424-285 in a 14-turn game characterized by multiple medium and large inaccuracies that severely compromised win probability. The engine flagged 1 large mistake, 4 medium mistakes, and 3 small mistakes, yielding a high mistake index of 3.6. Suboptimal play on power tiles and a costly pass turned a competitive board into an insurmountable deficit.

## Key Mistake Patterns & Top Takeaways

1. Manage awkward heavy-consonant racks by exercising exchange options instead of passing, as seen on turn 5 when passing surrendered all equity.
2. Prioritize bingo execution when available on open boards, such as missing the 14H WIPEOUT opportunity on turn 3.
3. Handle letter Q strictly with proper tracking or positional setups (e.g., O12 QUE(Y) on turn 9) rather than dumping onto low-scoring squares.

## Clock & Time-Trouble Review

Clock management was generally steady through the middle game, with time expenditures distributed reasonably across complex turns. No moves were executed under severe time trouble (<= 3:00 remaining), indicating that the errors stemmed from strategic miscalculation rather than clock pressure.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AEIIIOT` — Optimal):** Played `J6 OI(D)IA` (10) vs. Optimal `J6 OI(D)IA` (10). Played OI(D)IA for 10 points to shed vowels from a heavy rack, maintaining standard vowel-consonant balance.
- **Turn 2 (`AEIIIOT` — None (0.3%, --0.0 eq) | Clock: 23:24):** Played `F7 I(N)IA` (6) vs. Optimal `(exch IIIO)` (0). Played I(N)IA for 6 points; an exchange of the excess vowels was technically optimal, but the minor point loss had negligible impact.
- **Turn 3 (`?EIOPTU` — Medium (6.1%, -14.3 eq) | Clock: 21:38):** Played `L4 PITEOUs` (70) vs. Optimal `14H wIPEOUT` (84). Played PITEOUs for 70 points, missing the optimal 14H wIPEOUT bingo for 84 points and a superior leave.
- **Turn 4 (`AACFNRY` — Optimal | Clock: 19:13):** Played `M3 CANARY` (40) vs. Optimal `M3 CANARY` (40). Played CANARY for 40 points, correctly utilizing the C and Y while retaining the F for future placements.
- **Turn 5 (`FJLNPQS` — Large (13.3%)):** Played `pass` (0) vs. Optimal `(exch FLNQ)` (0). Passed on a dead rack of FJLNPQS, incurring a large equity loss; exchanging a subset like FLNQ was mandatory.
- **Turn 6 (`FJLNPQS` — Small (2.6%) | Clock: 18:25):** Played `6L (TA)J` (26) vs. Optimal `(exch FLNPQ)` (0). Played (TA)J for 26 points to salvage value from the stuck J, though an exchange of the unplayable power tiles remained engine-preferred.
- **Turn 7 (`EFLNPQS` — Medium (3.7%, -9.7 eq) | Clock: 16:19):** Played `M11 P(E)LF` (18) vs. Optimal `14J PELFS` (38). Played P(E)LF for 18 points, missing the stronger 14J PELFS which scored 38 and left NQ.
- **Turn 8 (`ENQSSTY` — Small (1.0%, -5.6 eq) | Clock: 14:35):** Played `15M STY` (28) vs. Optimal `14C STEY` (27). Played STY for 28 points on the edge, securing a reasonable score while holding onto the NQS combination.
- **Turn 9 (`EENOQSU` — Medium (6.2%) | Clock: 10:30):** Played `I2 QUEEN` (17) vs. Optimal `O12 QUE(Y)` (26). Played QUEEN for 17 points, an inefficient use of the Q compared to the optimal O12 QUE(Y) which scored higher and preserved better defensive leaves.
- **Turn 10 (`DDLLMOS` — Medium (3.1%)):** Played `13B L(AN)D` (5) vs. Optimal `5H D(E)` (3). Played L(AN)D for 5 points, dumping redundant low-value tiles in an awkward spot rather than seeking defensive board coverage.
- **Turn 11 (`DELMOSW` — Small (0.5%)):** Played `10F (A)W` (5) vs. Optimal `H4 WO` (20). Played (A)W for 5 points, missing the higher-scoring H4 WO which capitalized on better scoring lanes.
- **Turn 12 (`DEHLMOS` — Optimal):** Played `14A SOL` (23) vs. Optimal `14G H(E)MES` (32). Played SOL for 23 points in the pre-endgame, maintaining basic board tempo as the bag emptied.
- **Turn 13 (`DEHIMRW` — Optimal):** Played `J1 HID` (28) vs. Optimal `J1 MID` (27). Played HID for 28 points in the endgame, executing a standard tile-in-hand scoring maneuver.
- **Turn 14 (`EMRW` — Optimal):** Played `O1 (T)ERM` (9) vs. Optimal `B9 WE` (16). Played (T)ERM for 9 points to close out the final rack in the endgame phase.
