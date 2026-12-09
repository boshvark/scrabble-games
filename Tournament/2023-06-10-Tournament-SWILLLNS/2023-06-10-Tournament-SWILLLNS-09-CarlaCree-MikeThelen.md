# Scrabble Game Analysis: Carla Cree vs. Mike Thelen

- **Final Score:** Carla Cree 424 – Mike Thelen 285
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 2 | 3.2% | 5/5/2 | 5.50 | 1487 | 1 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (79) | `AEIIIOT` | `J6 OI(D)IA` (10, lv `EIT`) | `J6 OI(D)IA` (10, lv `EIT`) | 0.0% | - | - |
| 4 | MikeThelen | Early (75) | `AEIIIOT` | `F7 I(N)IA` (6, lv `EIOT`) | `(exch IIIO)` (0, lv `AET`) | 0.5% | Small | 23:24 |
| 6 | MikeThelen | Early (68) | `?EIOPTU` | `L4 PITEOUs` (70) | `14H wIPEOUT` (84) | 6.3% | Medium | 21:38 |
| 8 | MikeThelen | Early (54) | `AACFNRY` | `M3 CANARY` (40, lv `F`) | `M3 CANARY` (40, lv `F`) | 0.0% | - | 19:13 |
| 10 | MikeThelen | Middle (43) | `FJLNPQS` | `(Pass)` (0, lv `FJLNPQS`) | `(exch FLNPQ)` (0, lv `JS`) | 12.8% | Large | - |
| 12 | MikeThelen | Middle (41) | `FJLNPQS` | `6L (TA)J` (26, lv `FLNPQS`) | `(exch FLNPQ)` (0, lv `JS`) | 2.8% | Small | 18:25 |
| 14 | MikeThelen | Middle (36) | `EFLNPQS` | `M11 P(E)LF` (18, lv `ENQS`) | `14J PELFS` (38, lv `NQ`) | 3.5% | Medium | 16:19 |
| 16 | MikeThelen | Middle (32) | `ENQSSTY` | `15M STY` (28, lv `ENQS`) | `14C STEY` (27, lv `NQS`) | 1.4% | Small | 14:35 |
| 18 | MikeThelen | Middle (25) | `EENOQSU` | `I2 QUEEN` (17, lv `OS`) | `O12 QUE(Y)` (26, lv `ENOS`) | 5.5% | Medium | 10:30 |
| 20 | MikeThelen | Middle (18) | `DDLLMOS` | `13B L(AN)D` (5, lv `DLMOS`) | `4H D(E)` (5, lv `DLLMOS`) | 4.8% | Medium | - |
| 22 | MikeThelen | Middle (10) | `DELMOSW` | `10F (A)W` (5, lv `DELMOS`) | `H3 MOW` (21, lv `DELS`) | 0.6% | Small | - |
| 24 | MikeThelen | EarlyPE (6) | `DEHLMOS` | `14A SOL` (23, lv `DEHM`) | `14A SOH` (32, lv `DELM`) | 0.4% | Medium | - |
| 26 | MikeThelen | Endgame (0) | `DEHIMRW` | `J1 HID` (28) | `J1 MID` (27) | +20 pts | Large | - |
| 28 | MikeThelen | Endgame (0) | `EMRW` | `O1 (T)ERM` (9) | `B9 WE` (16) | +7 pts | Small | - |

---

## High-Level Summary

MikeThelen lost to Carla Cree 424-285 across 14 turns. The engine evaluation highlights an estimated Elo of 1487 with a mistake index of 5.5, characterized by five medium and two large mistakes. Suboptimal tile management, particularly failing to process awkward letter combinations and missing defensive options in the endgame phase, heavily contributed to the spread deficit.

## Key Mistake Patterns & Top Takeaways

1. Manage severe vowel or consonant clusters proactively through early exchanges rather than dumping power tiles or passing awkwardly.
2. Prioritize high-scoring positional candidates like WIPEOUT over marginal spot plays to maintain board control and competitive equity.
3. Calculate endgame point differentials meticulously to avoid sub-optimal terminal plays that surrender critical net spread.

## Clock & Time-Trouble Review

Clock usage was generally steady throughout the early and middle game, with 16 to 23 minutes remaining on most turns. The player occasionally invested heavy clock time on complex rack decisions without avoiding subsequent inaccuracies.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`AEIIIOT` — Optimal):** Played `J6 OI(D)IA` (10) vs. Optimal `J6 OI(D)IA` (10). Played a minimal opening cross to retain flexible vowel depth.
- **Turn 4 (`AEIIIOT` — Small (0.5%, -0.2 eq) | Clock: 23:24):** Played `F7 I(N)IA` (6) vs. Optimal `(exch IIIO)` (0). Retained an unbalanced vowel-heavy leave instead of executing an optimal tile exchange.
- **Turn 6 (`?EIOPTU` — Medium (6.3%, -12.5 eq) | Clock: 21:38):** Played `L4 PITEOUs` (70) vs. Optimal `14H wIPEOUT` (84). Missed the high-scoring optimal spot 14H wIPEOUT, settling for a lower equity return.
- **Turn 8 (`AACFNRY` — Optimal | Clock: 19:13):** Played `M3 CANARY` (40) vs. Optimal `M3 CANARY` (40). Cleanly developed the board with a standard 7-tile play preserving a lone F leave.
- **Turn 10 (`FJLNPQS` — Large (12.8%, -41.1 eq)):** Played `(Pass)` (0) vs. Optimal `(exch FLNPQ)` (0). Passed with an awkward FJLNPQS rack, incurring a severe penalty when an exchange was necessary.
- **Turn 12 (`FJLNPQS` — Small (2.8%, -5.7 eq) | Clock: 18:25):** Played `6L (TA)J` (26) vs. Optimal `(exch FLNPQ)` (0). Lacked a constructive outlet for the stagnant rack, resorting to a low-scoring hook.
- **Turn 14 (`EFLNPQS` — Medium (3.5%, -9.7 eq) | Clock: 16:19):** Played `M11 P(E)LF` (18) vs. Optimal `14J PELFS` (38). Opted for a defensive position at M11 instead of the more productive PELFS placement.
- **Turn 16 (`ENQSSTY` — Small (1.4%, -5.9 eq) | Clock: 14:35):** Played `15M STY` (28) vs. Optimal `14C STEY` (27). Executed a compact scoring play on the bottom edge while holding a heavy duplicate-consonant mix.
- **Turn 18 (`EENOQSU` — Medium (5.5%, -9.3 eq) | Clock: 10:30):** Played `I2 QUEEN` (17) vs. Optimal `O12 QUE(Y)` (26). Burnt over four minutes of clock only to play an under-optimized QUEEN spot.
- **Turn 20 (`DDLLMOS` — Medium (4.8%, -18.1 eq)):** Played `13B L(AN)D` (5) vs. Optimal `4H D(E)` (5). dumped a low-scoring play on a crowded board, sacrificing critical win equity.
- **Turn 22 (`DELMOSW` — Small (0.6%, -13.0 eq)):** Played `10F (A)W` (5) vs. Optimal `H3 MOW` (21). Played a micro-scoring anchor on a-side cross spaces, missing stronger alternate avenues.
- **Turn 24 (`DEHLMOS` — Medium (0.4%, -8.1 eq)):** Played `14A SOL` (23) vs. Optimal `14A SOH` (32). Scored 23 points with SOL while the engine preferred SOH for superior board evaluation.
- **Turn 26 (`DEHIMRW` — Large (+20 pts)):** Played `J1 HID` (28) vs. Optimal `J1 MID` (27). Navigated the strict endgame phase by dropping HID, dropping a small margin in final spread conversion.
- **Turn 28 (`EMRW` — Small (+7 pts)):** Played `O1 (T)ERM` (9) vs. Optimal `B9 WE` (16). Closed out the match with a terminal play that yielded slightly fewer points than the optimal WE placement.
