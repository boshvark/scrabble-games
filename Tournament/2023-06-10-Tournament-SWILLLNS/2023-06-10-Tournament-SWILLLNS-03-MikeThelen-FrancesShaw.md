# Scrabble Game Analysis: Mike Thelen vs. Frances Shaw

- **Final Score:** Mike Thelen 367 – Frances Shaw 482
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 3 | 2.0% | 4/6/1 | 4.80 | 1575 | 1 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `AEIMOTW` | `8G MOW` (16, lv `AEIT`) | `8H MIAOW` (28, lv `ET`) | 4.7% | Medium | 23:53 |
| 3 | MikeThelen | Early (79) | `ABEEIIT` | `6I TIBIAE` (18, lv `E`) | `9G ABET` (29, lv `EII`) | 3.3% | Medium | 21:53 |
| 5 | MikeThelen | Early (69) | `AEEJNUU` | `J8 EAU` (15, lv `EJNU`) | `L1 JANE` (42, lv `EUU`) | 4.5% | Medium | - |
| 7 | MikeThelen | Early (59) | `EFGJNSU` | `L2 JUG` (28, lv `EFNS`) | `13I JEF(E)S` (46, lv `GNU`) | 3.0% | Medium | 18:05 |
| 9 | MikeThelen | Early (54) | `CEFGNNS` | `(exch FCNG)` (0) | `N2 FENC(E)` (20, lv `GNS`) | 3.1% | Medium | 14:09 |
| 11 | MikeThelen | Early (51) | `BEINRST` | `H7 (YO)B` (8, lv `EINRST`) | `15H BRIN` (31, lv `EST`) | 2.8% | Small | - |
| 13 | MikeThelen | Middle (48) | `DEINRST` | `5C TINDERS` (73) | `5C TINDERS` (73) | 0.0% | - | - |
| 15 | MikeThelen | Middle (34) | `AILNNOV` | `8A VOL(T)` (21, lv `AINN`) | `15H VAIN` (34, lv `LNO`) | 0.8% | Small | 8:20 |
| 17 | MikeThelen | Middle (24) | `AEINNNZ` | `15G NAZI` (50, lv `ENN`) | `F1 INNE(D)` (8, lv `ANZ`) | 0.7% | Small | - |
| 19 | MikeThelen | Middle (16) | `AEEGNNX` | `M6 (A)X` (17, lv `AEEGNN`) | `F10 GEAN` (28, lv `ENX`) | 0.1% | Large | 3:46 |
| 21 | MikeThelen | Middle (12) | `AEEGNNW` | `H1 WAGE(R)` (30, lv `ENN`) | `H1 WAGE(R)` (30, lv `ENN`) | 0.0% | - | - |
| 23 | MikeThelen | EarlyPE (5) | `?EEINNR` | `12H REIN(V)ENt` (61) | `12E (PE)IN` (7, lv `?EENR`) | 1.4% | Small | - |
| 25 | MikeThelen | Endgame (0) | `CIOTU` | `12B COU(PE)` (18) | `N10 CU(N)IT` (26) | +11 pts | Medium | ⏱️ 1:45 |
| 27 | MikeThelen | Endgame (0) | `IT` | `J2 (H)IT` (10) | `J2 (H)IT` (10) | 0.0% | - | - |

---

## High-Level Summary

Mike Thelen finished with a 367-482 loss against Frances Shaw in NWL23, recording a high mistake index of 4.8 with six medium inaccuracies and one large error. The performance reflected persistent sub-optimal rack management and strategic timing issues throughout the opening and middle game phases. Costly inaccuracies compounded across multiple turns, ultimately preventing any meaningful path back into the match.

## Key Mistake Patterns & Top Takeaways

1. Prioritize full-rack development and board opening over defensive low-scoring plays when holding flexible vowels and consonants.
2. Manage clock reserves more evenly across the middle game to avoid rushing complex endgame tracking decisions under 3 minutes.
3. Strictly evaluate high-probability bingo lines and leave preservation over minimal score gains to maintain competitive equity.

## Clock & Time-Trouble Review

Clock management deteriorated severely in the middle and late game, culminating in time trouble on turn 25 where remaining time fell to 1:45 after consuming over two minutes on prior turns. Heavy time expenditure on turns 7, 9, 15, and 19 contributed directly to cascading inaccuracies under time pressure.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AEIMOTW` — Medium (4.7%, -11.1 eq) | Clock: 23:53):** Played `8G MOW` (16) vs. Optimal `8H MIAOW` (28). Played 8G MOW for 16 points, missing the stronger 8H MIAOW scoring 28 while retaining better vowels.
- **Turn 3 (`ABEEIIT` — Medium (3.3%, -7.9 eq) | Clock: 21:53):** Played `6I TIBIAE` (18) vs. Optimal `9G ABET` (29). Played 6I TIBIAE for 18 points instead of 9G ABET for 29, sacrificing both score and optimal vowel leave.
- **Turn 5 (`AEEJNUU` — Medium (4.5%, -9.2 eq)):** Played `J8 EAU` (15) vs. Optimal `L1 JANE` (42). Played J8 EAU for 15 points, forgoing the higher-scoring L1 JANE (42 points) and failing to capitalize on the open board.
- **Turn 7 (`EFGJNSU` — Medium (3.0%, -6.6 eq) | Clock: 18:05):** Played `L2 JUG` (28) vs. Optimal `13I JEF(E)S` (46). Played L2 JUG for 28 points, missing 13I JEFES for 46 points after spending nearly four minutes on the clock.
- **Turn 9 (`CEFGNNS` — Medium (3.1%) | Clock: 14:09):** Played `(exch FCNG)` (0) vs. Optimal `N2 FENC(E)` (20). Exchanged four tiles (FCNG), yielding a medium equity loss when N2 FENCE offered active board play.
- **Turn 11 (`BEINRST` — Small (2.8%, -9.4 eq)):** Played `H7 (YO)B` (8) vs. Optimal `15H BRIN` (31). Played H7 (YO)B for 8 points, missing 15H BRIN for 31 points and failing to leverage the consonant-vowel balance.
- **Turn 13 (`DEINRST` — Optimal):** Played `5C TINDERS` (73) vs. Optimal `5C TINDERS` (73). Played 5C TINDERS for 73 points, executing the optimal board hit to clear the rack completely.
- **Turn 15 (`AILNNOV` — Small (0.8%, -11.1 eq) | Clock: 8:20):** Played `8A VOL(T)` (21) vs. Optimal `15H VAIN` (34). Played 8A VOLT for 21 points after heavy clock consumption, missing 15H VAIN for 34 points.
- **Turn 17 (`AEINNNZ` — Small (0.7%, --28.1 eq)):** Played `15G NAZI` (50) vs. Optimal `F1 INNE(D)` (8). Played 15G NAZI for 50 points, securing a high-scoring play despite leaving duplicate nines.
- **Turn 19 (`AEEGNNX` — Large (0.1%, -39.1 eq) | Clock: 3:46):** Played `M6 (A)X` (17) vs. Optimal `F10 GEAN` (28). Played M6 AX for 17 points, committing a large mistake (39.0 spread loss) by missing F10 GEAN for 28 points.
- **Turn 21 (`AEEGNNW` — Optimal):** Played `H1 WAGE(R)` (30) vs. Optimal `H1 WAGE(R)` (30). Played H1 WAGER for 30 points, executing the optimal line to maintain board connectivity.
- **Turn 23 (`?EEINNR` — Small (1.4%, -14.3 eq)):** Played `12H REIN(V)ENt` (61) vs. Optimal `12E (PE)IN` (7). Played 12H REINVENT for 61 points, opting for high scoring over the defensive 12E PEIN play.
- **Turn 25 (`CIOTU` — Medium (+11 pts) | Clock: 1:45 (Time Trouble)):** Played `12B COU(PE)` (18) vs. Optimal `N10 CU(N)IT` (26). Played 12B COUPE for 18 points under time trouble (1:45 remaining), dropping 11 spread against optimal endgame positioning.
- **Turn 27 (`IT` — Optimal):** Played `J2 (H)IT` (10) vs. Optimal `J2 (H)IT` (10). Played J2 HIT for 10 points, executing the forced optimal endgame closure.
