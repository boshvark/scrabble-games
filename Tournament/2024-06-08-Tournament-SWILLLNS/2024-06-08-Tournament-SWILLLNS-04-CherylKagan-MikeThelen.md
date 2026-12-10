# Scrabble Game Analysis: Cheryl Kagan vs. Mike Thelen

- **Final Score:** Cheryl Kagan 393 – Mike Thelen 401
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 4 | 5.3% | 3/1/6 | 7.10 | 1287 | 3 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (81) | `?ADORWX` | `10H (T)AX` (26, lv `?DORW`) | `I12 OX` (22, lv `?ADRW`) | 0.4% | Small | 23:13 |
| 4 | MikeThelen | Early (73) | `?DEHORW` | `K2 HEaDWOR(D)` (80) | `K2 HEaDWOR(D)` (80) | 0.0% | - | 21:04 |
| 6 | MikeThelen | Early (60) | `GINSSUV` | `8K (R)UNGS` (21, lv `ISV`) | `L1 VINS` (31, lv `GSU`) | 7.7% | Large | 16:50 |
| 8 | MikeThelen | Early (53) | `ABIJSTU` | `D10 (F)UJI` (28, lv `ABST`) | `2J B(H)AJI` (46, lv `STU`) | 10.4% | Large | - |
| 10 | MikeThelen | Middle (47) | `ABEOSTU` | `5F BOUTA(D)ES` (61) | `5F BOUTA(D)ES` (61) | 0.0% | - | 14:09 |
| 12 | MikeThelen | Middle (40) | `CEFLNOO` | `4J F(a)NO` (23, lv `CELO`) | `4J F(a)NO` (23, lv `CELO`) | 0.0% | - | 12:05 |
| 14 | MikeThelen | Middle (33) | `CEEILNO` | `2J C(H)IEL` (32, lv `ENO`) | `O1 CINEOLE(S)` (83) | 23.8% | Large | 10:15 |
| 16 | MikeThelen | Middle (25) | `AAENNNO` | `1M NAN` (13, lv `AENO`) | `4A ANNONA` (18, lv `E`) | 6.2% | Medium | 8:50 |
| 18 | MikeThelen | Middle (20) | `AAAEENO` | `9A ANA` (16, lv `AEEO`) | `4C ANOA` (12, lv `AEE`) | 0.7% | Small | 7:41 |
| 20 | MikeThelen | Middle (14) | `AEEELOU` | `14G OLEA` (23, lv `EEU`) | `12J (C)OULEE` (18, lv `AE`) | 14.7% | Large | 6:31 |
| 22 | MikeThelen | EarlyPE (6) | `EELRSUY` | `6F YE` (30, lv `ELRSU`) | `6F YE` (30, lv `ELRSU`) | 0.0% | - | 5:45 |
| 24 | MikeThelen | PEG (1) | `ELLRSTU` | `14B L(I)S` (25, lv `ELRTU`) | `15J SUTLER` (37, lv `L`) | 0.0% (+16) | Large | ⏱️ 2:19 |
| 26 | MikeThelen | Endgame (0) | `ELRTTU` | `12D (J)UTT(Y)` (15) | `3C TUTEL(A)R` (18) | +28 pts | Large | - |
| 28 | MikeThelen | Endgame (0) | `ELR` | `3F RE(A)L` (6) | `A8 (HA)LER` (9) | +3 pts | Small | - |

---

## High-Level Summary

MikeThelen secured a narrow 401-393 win against Cheryl Kagan in NWL23, but the engine metrics reveal severe technical leakage. With a mistake index of 7.1, six large mistakes, and an average win probability loss exceeding 5%, the victory was heavily insulated by favorable variance rather than sound conversion. Multiple unpunished inaccuracies in the midgame and pre-endgame squandered winning margins and preserved unnecessary tactical risk.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-equity defensive or scoring plays over low-scoring positional blocking when holding balanced or power-tile racks, as seen on Turn 8.
2. Exhaust board geometry checks before playing low-scoring dump tiles; failing to spot deep scoring lanes like turn 14's CINEOLE(S) destroys winning equity.
3. Maintain strict tempo awareness in the pre-endgame and endgame phases, as spending excessive time in low-bag states directly correlates with large valuation errors.

## Clock & Time-Trouble Review

Clock management deteriorated severely in the latter stages of the game, culminating in time trouble (under three minutes remaining) by turn 24. Heavy time expenditure on earlier complex turns directly precipitated the large valuation errors recorded in the pre-endgame and endgame phases.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`?ADORWX` — Small (0.4%, -1.3 eq) | Clock: 23:13):** Played `10H (T)AX` (26) vs. Optimal `I12 OX` (22). Turn 2: Played (T)AX for 26 leaving ?DORW, narrowly missing the optimal I12 OX which preserved a cleaner ?ADRW leave for a minor equity loss.
- **Turn 4 (`?DEHORW` — Optimal | Clock: 21:04):** Played `K2 HEaDWOR(D)` (80) vs. Optimal `K2 HEaDWOR(D)` (80). Turn 4: Cleanly executed HEaDWOR(D) for 80 points, capturing the optimal top-candidate line with an empty leave.
- **Turn 6 (`GINSSUV` — Large (7.7%, -14.8 eq) | Clock: 16:50):** Played `8K (R)UNGS` (21) vs. Optimal `L1 VINS` (31). Turn 6: Played (R)UNGS for 21, committing a large mistake by failing to contest or develop with L1 VINS for 31, dropping nearly 8 percentage points of win equity.
- **Turn 8 (`ABIJSTU` — Large (10.4%, -21.3 eq)):** Played `D10 (F)UJI` (28) vs. Optimal `2J B(H)AJI` (46). Turn 8: Dropped 10.39 win percentage points by playing (F)UJI for 28 instead of 2J B(H)AJI for 46, severely undervaluing the scoring and board control of the higher line.
- **Turn 10 (`ABEOSTU` — Optimal | Clock: 14:09):** Played `5F BOUTA(D)ES` (61) vs. Optimal `5F BOUTA(D)ES` (61). Turn 10: Executed the optimal BOUTA(D)ES for 61 points, successfully clearing a heavy vowel-consonant rack with zero equity loss.
- **Turn 12 (`CEFLNOO` — Optimal | Clock: 12:05):** Played `4J F(a)NO` (23) vs. Optimal `4J F(a)NO` (23). Turn 12: Played F(a)NO for 23, correctly matching the engine's top evaluation while maintaining a functional CELO leave.
- **Turn 14 (`CEEILNO` — Large (23.8%, -59.8 eq) | Clock: 10:15):** Played `2J C(H)IEL` (32) vs. Optimal `O1 CINEOLE(S)` (83). Turn 14: Committed a massive error by playing C(H)IEL for 32 instead of the O1 bingo CINEOLE(S) for 83, shedding over 23 percent in win equity.
- **Turn 16 (`AAENNNO` — Medium (6.2%, -9.5 eq) | Clock: 8:50):** Played `1M NAN` (13) vs. Optimal `4A ANNONA` (18). Turn 16: Played NAN for 13 with an AAENNNO rack, a medium mistake that missed the higher-scoring 4A ANNONA and failed to shed duplicate letters efficiently.
- **Turn 18 (`AAAEENO` — Small (0.7%, -3.0 eq) | Clock: 7:41):** Played `9A ANA` (16) vs. Optimal `4C ANOA` (12). Turn 18: Played ANA for 16, a minor inaccuracy that slightly worsened the AAAEENO leave compared to the optimal 4C ANOA line.
- **Turn 20 (`AEEELOU` — Large (14.7%, -23.3 eq) | Clock: 6:31):** Played `14G OLEA` (23) vs. Optimal `12J (C)OULEE` (18). Turn 20: Played OLEA for 23, incurring a large mistake by ignoring 12J (C)OULEE which held significantly higher win equity in a tightening bag.
- **Turn 22 (`EELRSUY` — Optimal | Clock: 5:45):** Played `6F YE` (30) vs. Optimal `6F YE` (30). Turn 22: Cleanly played YE for 30, matching the optimal candidate and correctly retaining the ELRSU leave entering the late game.
- **Turn 24 (`ELLRSTU` — Large (0.0% (+16), -15.9 eq) | Clock: 2:19 (Time Trouble)):** Played `14B L(I)S` (25) vs. Optimal `15J SUTLER` (37). Turn 24: Under heavy time trouble, played L(I)S for 25 instead of 15J SUTLER for 37, losing 16 spread points and further compromising endgame conversion.
- **Turn 26 (`ELRTTU` — Large (+28 pts)):** Played `12D (J)UTT(Y)` (15) vs. Optimal `3C TUTEL(A)R` (18). Turn 26: Played (J)UTT(Y) for 15 in the endgame, sacrificing 28 spread points relative to optimal tracking and execution.
- **Turn 28 (`ELR` — Small (+3 pts)):** Played `3F RE(A)L` (6) vs. Optimal `A8 (HA)LER` (9). Turn 28: Concluded the game with RE(A)L for 6, a small endgame inaccuracy costing 3 spread points against the optimal line.
