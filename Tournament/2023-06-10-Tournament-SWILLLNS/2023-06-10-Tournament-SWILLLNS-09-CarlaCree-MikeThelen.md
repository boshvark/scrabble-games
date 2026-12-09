# Scrabble Game Analysis: Carla Cree vs. Mike Thelen

- **Final Score:** Carla Cree 424 – Mike Thelen 285
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 1 | 4.3% | 3/7/3 | 7.10 | 1287 | 1 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (79) | `AEIIIOT` | `J6 OI(D)IA` (10, lv `EIT`) | `J6 OI(D)IA` (10, lv `EIT`) | 0.0% | - | - |
| 4 | MikeThelen | Early (75) | `AEIIIOT` | `F7 I(N)IA` (6, lv `EIOT`) | `(exch AIIO)` (0, lv `EIT`) | 0.4% | Small | 23:24 |
| 6 | MikeThelen | Early (68) | `?EIOPTU` | `L4 PITEOUs` (70) | `L8 PITEOUs` (84) | 7.6% | Large | 21:38 |
| 8 | MikeThelen | Early (54) | `AACFNRY` | `M3 CANARY` (40, lv `F`) | `14J FANCY` (48, lv `AR`) | 6.8% | Medium | 19:13 |
| 10 | MikeThelen | Middle (43) | `FJLNPQS` | `(Pass)` (0, lv `FJLNPQS`) | `(exch FLNPQ)` (0, lv `JS`) | 14.1% | Large | - |
| 12 | MikeThelen | Middle (41) | `FJLNPQS` | `6L (TA)J` (26, lv `FLNPQS`) | `(exch FLNPQ)` (0, lv `JS`) | 3.9% | Medium | 18:25 |
| 14 | MikeThelen | Middle (36) | `EFLNPQS` | `M11 P(E)LF` (18, lv `ENQS`) | `14J PELFS` (38, lv `NQ`) | 3.9% | Medium | 16:19 |
| 16 | MikeThelen | Middle (32) | `ENQSSTY` | `15M STY` (28, lv `ENQS`) | `5K Q(IN)` (24, lv `ENSSTY`) | 4.5% | Medium | 14:35 |
| 18 | MikeThelen | Middle (25) | `EENOQSU` | `I2 QUEEN` (17, lv `OS`) | `H4 QUEN(A)` (24, lv `EOS`) | 4.7% | Medium | 10:30 |
| 20 | MikeThelen | Middle (18) | `DDLLMOS` | `13B L(AN)D` (5, lv `DLMOS`) | `4H D(E)` (5, lv `DLLMOS`) | 4.0% | Medium | - |
| 22 | MikeThelen | Middle (10) | `DELMOSW` | `10F (A)W` (5, lv `DELMOS`) | `H3 MOW` (21, lv `DELS`) | 0.5% | Small | - |
| 24 | MikeThelen | EarlyPE (6) | `DEHLMOS` | `14A SOL` (23, lv `DEHM`) | `N8 EDH` (21, lv `LMOS`) | 1.3% | Small | - |
| 26 | MikeThelen | Endgame (0) | `DEHIMRW` | `J1 HID` (28) | `E3 WEIRD(O)` (23) | +29 pts | Large | - |
| 28 | MikeThelen | Endgame (0) | `EMRW` | `O1 (T)ERM` (9) | `N8 ERM` (17) | +8 pts | Medium | - |

---

## High-Level Summary

MikeThelen lost to Carla Cree 424 to 285 in a game marked by heavy inaccuracies, yielding an estimated ELO of 1287 and a mistake index of 7.1. The analysis engine recorded three small mistakes, seven medium mistakes, and three large mistakes across 14 turns. Costly errors included failing to capitalize on power tiles and dropping substantial equity in the midgame and endgame phases.

## Key Mistake Patterns & Top Takeaways

1. Manage power tiles and low-probability letter combinations by evaluating exchanges earlier when stuck with unplayable distributions like FJLNPQS.
2. Prioritize optimal board placement for high-scoring hook opportunities, such as playing PITEOUs on L8 instead of L4 to maximize point differential.
3. Maintain strict tile tracking and endgame arithmetic to prevent leaving high-value counters unplayed or mismanaged in the final phases.

## Clock & Time-Trouble Review

Clock tracking shows steady usage dropping from 23:24 down to 10:30 by turn 18, with no recorded instances of time trouble (<= 3:00 remaining). Errors stemmed from strategic miscalculations during normal pacing rather than time pressure.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`AEIIIOT` — Optimal):** Played `J6 OI(D)IA` (10) vs. Optimal `J6 OI(D)IA` (10). Played J6 OIDIA for 10 points with an EIT leave, maintaining standard vowel-consonant balance without penalty.
- **Turn 4 (`AEIIIOT` — Small (0.4%, --0.9 eq) | Clock: 23:24):** Played `F7 I(N)IA` (6) vs. Optimal `(exch AIIO)` (0). Played F7 INIA for 6 points, registering a small mistake when exchanging AIIO was mathematically superior to improve the heavy vowel rack.
- **Turn 6 (`?EIOPTU` — Large (7.6%, -15.9 eq) | Clock: 21:38):** Played `L4 PITEOUs` (70) vs. Optimal `L8 PITEOUs` (84). Played L4 PITEOUs for 70 points, a large mistake yielding 7.64% win probability loss by missing the superior L8 placement yielding 84 points.
- **Turn 8 (`AACFNRY` — Medium (6.8%, -15.4 eq) | Clock: 19:13):** Played `M3 CANARY` (40) vs. Optimal `14J FANCY` (48). Played M3 CANARY for 40 points, a medium mistake that missed the 14J FANCY alternative for 48 points and a better leave.
- **Turn 10 (`FJLNPQS` — Large (14.1%, -50.0 eq)):** Played `(Pass)` (0) vs. Optimal `(exch FLNPQ)` (0). Passed on a dead FJLNPQS rack, a large mistake resulting in a 14.09% win probability drop compared to exchanging five consonants.
- **Turn 12 (`FJLNPQS` — Medium (3.9%, -9.6 eq) | Clock: 18:25):** Played `6L (TA)J` (26) vs. Optimal `(exch FLNPQ)` (0). Played 6L TAJ for 26 points with FJLNPQS, a medium mistake that failed to clear the stagnant consonants via exchange.
- **Turn 14 (`EFLNPQS` — Medium (3.9%, -12.0 eq) | Clock: 16:19):** Played `M11 P(E)LF` (18) vs. Optimal `14J PELFS` (38). Played M11 PELF for 18 points from EFLNPQS, a medium mistake missing the 14J PELFS extension scoring 38 points.
- **Turn 16 (`ENQSSTY` — Medium (4.5%, -10.7 eq) | Clock: 14:35):** Played `15M STY` (28) vs. Optimal `5K Q(IN)` (24). Played 15M STY for 28 points with ENQSSTY, a medium mistake that bypassed the 5K QIN play to manage the Q more effectively.
- **Turn 18 (`EENOQSU` — Medium (4.7%, -9.3 eq) | Clock: 10:30):** Played `I2 QUEEN` (17) vs. Optimal `H4 QUEN(A)` (24). Played I2 QUEEN for 17 points from EENOQSU, a medium mistake failing to maximize the H4 QUENA option.
- **Turn 20 (`DDLLMOS` — Medium (4.0%, -14.6 eq)):** Played `13B L(AN)D` (5) vs. Optimal `4H D(E)` (5). Played 13B LAND for 5 points from DDLLMOS, a medium mistake that dropped equity compared to subtle positional adjustments.
- **Turn 22 (`DELMOSW` — Small (0.5%, -10.5 eq)):** Played `10F (A)W` (5) vs. Optimal `H3 MOW` (21). Played 10F AW for 5 points with DELMOSW, a small mistake missing the H3 MOW scoring line for 21 points.
- **Turn 24 (`DEHLMOS` — Small (1.3%, -1.5 eq)):** Played `14A SOL` (23) vs. Optimal `N8 EDH` (21). Played 14A SOL for 23 points from DEHLMOS, a small mistake missing the N8 EDH defensive setup.
- **Turn 26 (`DEHIMRW` — Large (+29 pts)):** Played `J1 HID` (28) vs. Optimal `E3 WEIRD(O)` (23). Played J1 HID for 28 points in the endgame with DEHIMRW, registering a large mistake that lost 29 spread points against the optimal E3 WEIRDO play.
- **Turn 28 (`EMRW` — Medium (+8 pts)):** Played `O1 (T)ERM` (9) vs. Optimal `N8 ERM` (17). Played O1 TERM for 9 points with EMRW, a medium mistake that surrendered 8 spread points by failing to execute the N8 ERM endgame line.
