# Scrabble Game Analysis: Mike Thelen vs. Jay Levin

- **Final Score:** Mike Thelen 387 – Jay Levin 409
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 16 | 6 | 3.0% | 3/3/1 | 3.10 | - | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `EIINOTU` | `8F ETUI` (8) | `8F OUTIE` (10, lv `IN`) | 2.5% | Small | 24:15 |
| 2 | MikeThelen | Early (76) | `ADIMNOY` | `H1 MONY` (52, lv `ADI`) | `H1 DYNAMO` (52, lv `I`) | 0.2% | None | - |
| 3 | MikeThelen | Early (70) | `ADIIKRV` | `7I KIR` (23, lv `ADIV`) | `7I KIVA` (27, lv `DIR`) | 2.6% | Small | - |
| 4 | MikeThelen | Early (64) | `AADIRVV` | `9I DIVA` (20, lv `ARV`) | `K2 VARI(ER)` (18, lv `ADV`) | 2.0% | Small | - |
| 5 | MikeThelen | Early (56) | `AAIRRSV` | `K3 RAV(ER)` (16, lv `AIRS`) | `K2 VARI(ER)` (18, lv `ARS`) | 0.5% | None | 12:59 |
| 6 | MikeThelen | Early (51) | `AAFIRSW` | `K9 (V)AW` (18, lv `AFIRS`) | `K9 (V)AW` (18, lv `AFIRS`) | 0.0% | - | 11:09 |
| 7 | MikeThelen | Middle (46) | `AAEFIRS` | `J9 (I)F` (26) | `4K (A)FAR` (26, lv `AEIS`) | 6.3% | Medium | - |
| 8 | MikeThelen | Middle (38) | `AAEIRSS` | `H12 (H)AES` (21, lv `AIRS`) | `H10 AS(H)IER` (27, lv `AS`) | 0.1% | None | - |
| 9 | MikeThelen | Middle (31) | `AINPRSZ` | `N7 P(H)IZ` (38, lv `ANRS`) | `O12 SPAZ` (59, lv `INR`) | 6.5% | Medium | 6:31 |
| 10 | MikeThelen | Middle (24) | `AEINRSU` | `15A ANURESI(S)` (77) | `15A ANURESI(S)` (77) | 0.0% | - | 6:00 |
| 11 | MikeThelen | Middle (15) | `EEENPTU` | `M11 T(E)PEE` (14) | `A10 NEPET(A)` (11, lv `EU`) | 6.3% | Medium | 4:48 |
| 12 | MikeThelen | EarlyPE (6) | `ENOOOQU` | `D11 QUE(ER)` (28) | `4J N(A)E` (14, lv `OOOQU`) | 21.6% | Large | - |
| 13 | MikeThelen | Endgame (0) | `LNOOOST` | `4J L(A)T` (14, lv `NOOOS`) | `4J L(A)T` (14, lv `NOOOS`) | 0.0% | - | ⏱️ 1:31 |
| 13 | MikeThelen | Endgame (0) | `NOOOS` | `O5 NOO(N)` (8, lv `OS`) | `F10 OS` (20, lv `NOO`) | 0.0% | - | - |
| 14 | MikeThelen | Endgame (0) | `OS` | `1G O(MA)` (5, lv `S`) | `O1 OS` (14) | 0.0% | - | - |
| 15 | MikeThelen | Endgame (0) | `S` | `11D (Qi)S` (11) | `10J (FA)S` (12) | 0.0% | - | ⏱️ 0:10 |

---

## High-Level Summary

MikeThelen lost a close match 387-409 to Jay Levin in NWL23, registering a 3.1 mistake index with three medium errors and one large error. Engine metrics indicate significant equity bleed through suboptimal leaves and endgame sequencing inaccuracies, notably dumping power tiles incorrectly in the pre-endgame phase. Time management deteriorated late, culminating in time trouble during the final endgame turns.

## Key Mistake Patterns & Top Takeaways

1. Manage awkward Q and vowel distributions carefully in the pre-endgame rather than forcing low-scoring dumps that concede massive win probability.
2. Prioritize rack leaves that maintain vowel/consonant balance over marginal scoring gains, particularly when holding flexible helper tiles.
3. Calculate endgame point-differential and out-tiles strictly before committing to low-scoring plays that fail to clear dead weight efficiently.

## Clock & Time-Trouble Review

Clock usage was heavy in the early phase, notably consuming 676 seconds on turn 5. Time trouble (under 3:00 remaining) was reached by turn 13, leading to hurried decisions in the endgame phase.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EIINOTU` — Small (2.5%) | Clock: 24:15):** Played `8F ETUI` (8) vs. Optimal `8F OUTIE` (10). Played 8F ETUI for 8 points, missing 8F OUTIE which yields a better IN leave and higher equity.
- **Turn 2 (`ADIMNOY` — None (0.2%, --0.4 eq)):** Played `H1 MONY` (52) vs. Optimal `H1 DYNAMO` (52). Played H1 MONY for 52 points, securing an acceptable ADI leave while matching the top-scoring DYNAMO line.
- **Turn 3 (`ADIIKRV` — Small (2.6%, -6.0 eq)):** Played `7I KIR` (23) vs. Optimal `7I KIVA` (27). Played 7I KIR for 23 points, missing the cleaner DIR leave available via 7I KIVA.
- **Turn 4 (`AADIRVV` — Small (2.0%, -4.7 eq)):** Played `9I DIVA` (20) vs. Optimal `K2 VARI(ER)` (18). Played 9I DIVA for 20 points, slightly mismanaging the heavy vowel/consonant distribution compared to K2 VARI(ER).
- **Turn 5 (`AAIRRSV` — None (0.5%, -1.7 eq) | Clock: 12:59):** Played `K3 RAV(ER)` (16) vs. Optimal `K2 VARI(ER)` (18). Played K3 RAV(ER) for 16 points after heavy clock expenditure, retaining an adequate AIRS leave.
- **Turn 6 (`AAFIRSW` — Optimal | Clock: 11:09):** Played `K9 (V)AW` (18) vs. Optimal `K9 (V)AW` (18). Played K9 (V)AW for 18 points, correctly holding the AFIRS leave in a locked board state.
- **Turn 7 (`AAEFIRS` — Medium (6.3%)):** Played `J9 (I)F` (26) vs. Optimal `4K (A)FAR` (26). Played J9 (I)F for 26 points, committing a medium mistake by failing to play 4K (A)FAR for a superior AEIS leave.
- **Turn 8 (`AAEIRSS` — None (0.1%, -2.1 eq)):** Played `H12 (H)AES` (21) vs. Optimal `H10 AS(H)IER` (27). Played H12 (H)AES for 21 points, maintaining parity with the top candidate evaluations.
- **Turn 9 (`AINPRSZ` — Medium (6.5%, -10.4 eq) | Clock: 6:31):** Played `N7 P(H)IZ` (38) vs. Optimal `O12 SPAZ` (59). Played N7 P(H)IZ for 38 points, missing the much stronger O12 SPAZ alternative which maximizes both score and equity.
- **Turn 10 (`AEINRSU` — Optimal | Clock: 6:00):** Played `15A ANURESI(S)` (77) vs. Optimal `15A ANURESI(S)` (77). Played 15A ANURESI(S) for 77 points, successfully clearing the rack with an optimal full bingo.
- **Turn 11 (`EEENPTU` — Medium (6.3%) | Clock: 4:48):** Played `M11 T(E)PEE` (14) vs. Optimal `A10 NEPET(A)` (11). Played M11 T(E)PEE for 14 points, registering a medium mistake by mishandling the EEENPTU rack.
- **Turn 12 (`ENOOOQU` — Large (21.6%)):** Played `D11 QUE(ER)` (28) vs. Optimal `4J N(A)E` (14). Played D11 QUE(ER) for 28 points, committing a large error (-21.56% win prob loss) by dumping the awkward Q-rack inefficiently.
- **Turn 13 (`LNOOOST` — Optimal | Clock: 1:31 (Time Trouble)):** Played `4J L(A)T` (14) vs. Optimal `4J L(A)T` (14). Played 4J L(A)T for 14 points under time pressure, initiating the endgame phase.
- **Turn 13 (`NOOOS` — Optimal):** Played `O5 NOO(N)` (8) vs. Optimal `F10 OS` (20). Played O5 NOO(N) for 8 points, leaving unnecessary points on the board compared to F10 OS.
- **Turn 14 (`OS` — Optimal):** Played `1G O(MA)` (5) vs. Optimal `O1 OS` (14). Played 1G O(MA) for 5 points, failing to secure the optimal O1 OS clearance.
- **Turn 15 (`S` — Optimal | Clock: 0:10 (Time Trouble)):** Played `11D (Qi)S` (11) vs. Optimal `10J (FA)S` (12). Played 11D (Qi)S for 11 points in acute time trouble, closing out the match with a standard scoring play.
