# Scrabble Game Analysis: Cheryl Kagan vs. Mike Thelen

- **Final Score:** Cheryl Kagan 393 – Mike Thelen 401
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 4 | 4.4% | 5/0/5 | 6.00 | - | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (81) | `?ADORWX` | `10H (T)AX` (26, lv `?DORW`) | `I12 AX` (22, lv `?DORW`) | 0.7% | Small | 23:13 |
| 2 | MikeThelen | Early (73) | `?DEHORW` | `K2 HEaDWOR(D)` (80) | `E6 HaR(R)OWED` (78) | 1.1% | Small | 21:04 |
| 3 | MikeThelen | Early (60) | `GINSSUV` | `8K (R)UNGS` (21) | `L1 VINS` (31, lv `GSU`) | 9.4% | Large | 16:50 |
| 4 | MikeThelen | Early (53) | `ABIJSTU` | `D10 (F)UJI` (28) | `2J B(H)AJI` (46, lv `STU`) | 7.6% | Large | - |
| 5 | MikeThelen | Middle (47) | `ABEOSTU` | `5F BOUTA(D)ES` (61) | `5F BOUTA(D)ES` (61) | 0.0% | - | 14:09 |
| 6 | MikeThelen | Middle (40) | `CEFLNOO` | `4J F(a)NO` (23, lv `CELO`) | `J1 LOOF(A)` (23, lv `CEN`) | 1.9% | Small | 12:05 |
| 7 | MikeThelen | Middle (33) | `CEEILNO` | `2J C(H)IEL` (32, lv `ENO`) | `O1 CINEOLE(S)` (83) | 23.4% | Large | 10:15 |
| 8 | MikeThelen | Middle (25) | `AAENNNO` | `1M NAN` (13) | `13A EON(I)AN` (12, lv `AN`) | 8.2% | Large | 8:50 |
| 9 | MikeThelen | Middle (20) | `AAAEENO` | `9A ANA` (16, lv `AEEO`) | `4C ANOA` (12, lv `AEE`) | 1.0% | Small | 7:41 |
| 10 | MikeThelen | Middle (14) | `AEEELOU` | `14G OLEA` (23, lv `EEU`) | `12J (C)OULEE` (18, lv `AE`) | 7.5% | Large | 6:31 |
| 11 | MikeThelen | EarlyPE (6) | `EELRSUY` | `6F YE` (30, lv `ELRSU`) | `15J SURELY` (46, lv `E`) | 0.8% | Small | 5:45 |
| 12 | MikeThelen | PEG (1) | `ELLRSTU` | `14B L(I)S` (25, lv `ELRTU`) | `14B L(I)S` (25, lv `ELRTU`) | 0.0% | - | ⏱️ 2:19 |
| 13 | MikeThelen | Endgame (0) | `ELRTTU` | `12D (J)UTT(Y)` (15, lv `ELR`) | `3C TUTEL(A)R` (18) | 0.0% | - | - |
| 14 | MikeThelen | Endgame (0) | `ELR` | `3F RE(A)L` (6) | `A8 (HA)LER` (9) | 0.0% | - | - |

---

## High-Level Summary

Mike Thelen narrowly defeated Cheryl Kagan 401-393 in a game marked by high volatility and heavy decision errors. The engine metrics indicate five large mistakes and a mistake index of 6.0, reflecting significant strategic inaccuracies throughout the middle game. Despite suboptimal tile management and conversion issues, surviving multiple equity swings preserved the close win.

## Key Mistake Patterns & Top Takeaways

1. Prioritize rack leave balance and distribution over minimal scoring gains, as seen on turn 3 where dumping VINS failed to account for heavy endgame consequences.
2. Calculate multi-tile hook possibilities and high-scoring board expansions instead of playing defensive or sub-optimal spots.
3. Monitor time allocation strictly to prevent unforced endgame errors under pressure, particularly during pre-endgame transitions.

## Clock & Time-Trouble Review

Clock usage was generally adequate early on, though heavy thinking time on turn 3 and turn 12 caused time trouble. Time pressure on turn 12 contributed to entering the endgame with compressed clock management.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`?ADORWX` — Small (0.7%, -2.2 eq) | Clock: 23:13):** Played `10H (T)AX` (26) vs. Optimal `I12 AX` (22). Playing 10H TAX scored slightly higher than the optimal I12 AX, but kept an identical ?DORW leave with minimal equity difference.
- **Turn 2 (`?DEHORW` — Small (1.1%, -2.2 eq) | Clock: 21:04):** Played `K2 HEaDWOR(D)` (80) vs. Optimal `E6 HaR(R)OWED` (78). K2 HEaDWOR(D) capitalized on a major scoring opportunity, narrowly trailing the optimal E6 HARROWED line while maintaining control.
- **Turn 3 (`GINSSUV` — Large (9.4%) | Clock: 16:50):** Played `8K (R)UNGS` (21) vs. Optimal `L1 VINS` (31). 8K RUNGS discarded defensive flexibility; the engine preferred L1 VINS for better board positioning and leave preservation.
- **Turn 4 (`ABIJSTU` — Large (7.6%)):** Played `D10 (F)UJI` (28) vs. Optimal `2J B(H)AJI` (46). D10 FUJI missed the far superior 2J BHAJI, sacrificing substantial equity and board control.
- **Turn 5 (`ABEOSTU` — Optimal | Clock: 14:09):** Played `5F BOUTA(D)ES` (61) vs. Optimal `5F BOUTA(D)ES` (61). 5F BOUTADES matched the engine top choice precisely, executing an optimal scoring play with an empty leave.
- **Turn 6 (`CEFLNOO` — Small (1.9%, -5.5 eq) | Clock: 12:05):** Played `4J F(a)NO` (23) vs. Optimal `J1 LOOF(A)` (23). 4J FANO was a minor inaccuracy compared to J1 LOOFA, retaining a slightly suboptimal vowel-heavy subset.
- **Turn 7 (`CEEILNO` — Large (23.4%, -56.9 eq) | Clock: 10:15):** Played `2J C(H)IEL` (32) vs. Optimal `O1 CINEOLE(S)` (83). 2J CHIEL missed the massive O1 CINEOLES opening, incurring a severe win probability loss of over 23 percent.
- **Turn 8 (`AAENNNO` — Large (8.2%) | Clock: 8:50):** Played `1M NAN` (13) vs. Optimal `13A EON(I)AN` (12). 1M NAN made a redundant low-scoring placement instead of exploring board dynamics with EONIAN.
- **Turn 9 (`AAAEENO` — Small (1.0%, -5.8 eq) | Clock: 7:41):** Played `9A ANA` (16) vs. Optimal `4C ANOA` (12). 9A ANA was a small inaccuracy against the positional preference for 4C ANOA.
- **Turn 10 (`AEEELOU` — Large (7.5%, -11.0 eq) | Clock: 6:31):** Played `14G OLEA` (23) vs. Optimal `12J (C)OULEE` (18). 14G OLEA bypassed 12J COULEE, dropping notable equity in the late middle game.
- **Turn 11 (`EELRSUY` — Small (0.8%, --2.6 eq) | Clock: 5:45):** Played `6F YE` (30) vs. Optimal `15J SURELY` (46). 6F YE scored reasonably well, though 15J SURELY offered superior conversion and board dominance.
- **Turn 12 (`ELLRSTU` — Optimal | Clock: 2:19 (Time Trouble)):** Played `14B L(I)S` (25) vs. Optimal `14B L(I)S` (25). 14B LIS matched the optimal pre-endgame line exactly while operating under time trouble.
- **Turn 13 (`ELRTTU` — Optimal):** Played `12D (J)UTT(Y)` (15) vs. Optimal `3C TUTEL(A)R` (18). 12D JUTTY successfully closed out the board phase, though 3C TUTELAR was mathematically optimal.
- **Turn 14 (`ELR` — Optimal):** Played `3F RE(A)L` (6) vs. Optimal `A8 (HA)LER` (9). 3F REAL concluded the game cleanly, securing the narrow victory despite minor scoring leakage.
