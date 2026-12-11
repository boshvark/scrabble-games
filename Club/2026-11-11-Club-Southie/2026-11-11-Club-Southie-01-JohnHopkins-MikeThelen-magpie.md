# Scrabble Game Analysis: John Hopkins vs. Mike Thelen

- **Final Score:** John Hopkins 393 – Mike Thelen 386
- **Lexicon:** `WOW24`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 4 | 5.3% | 1/3/4 | 5.70 | - | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (81) | `ACEEMNT` | `E5 CEM(E)NTA` (44, lv `E`) | `7A CEMENTA` (77) | 12.3% | Large | 23:00 |
| 2 | MikeThelen | Early (71) | `EIIJOPT` | `D6 (D)O(W)IE` (17) | `I7 JOE` (29, lv `IIPT`) | 4.5% | Medium | 20:00 |
| 3 | MikeThelen | Early (65) | `BIJNPST` | `C10 BINT` (21, lv `JPS`) | `I3 JIBS` (30, lv `NPT`) | 3.9% | Medium | 20:00 |
| 4 | MikeThelen | Early (54) | `AIJPRSV` | `1G JA(W)` (39, lv `IPRSV`) | `1G JA(W)` (39, lv `IPRSV`) | 0.0% | - | 18:00 |
| 5 | MikeThelen | Middle (46) | `AIIPRSV` | `12A VI(N)A` (22, lv `IPRS`) | `12A VI(N)A` (22, lv `IPRS`) | 0.0% | - | 16:00 |
| 6 | MikeThelen | Middle (40) | `?GIPRRS` | `K1 PRI(G)GeRS*` (0) | `7B PR(OM)` (9, lv `?GIRS`) | 17.6% | Large | 15:00 |
| 7 | MikeThelen | Middle (30) | `DEEEFIQ` | `3D FEE` (12, lv `DEIQ`) | `2K (R)EEF` (14, lv `DEIQ`) | 1.6% | Small | - |
| 8 | MikeThelen | Middle (23) | `ADEIOQX` | `K10 AX` (47, lv `DEIOQ`) | `K10 AXED` (53, lv `IOQ`) | 3.9% | Medium | 11:00 |
| 9 | MikeThelen | Middle (17) | `DEIMOQT` | `A1 TEM(P)O` (27, lv `DIQ`) | `A1 TEM(P)O` (27, lv `DIQ`) | 0.0% | - | 9:00 |
| 10 | MikeThelen | Middle (9) | `DINOOQU` | `11B Q(I)` (22) | `(exch DIOOQU)` (0, lv `N`) | 11.9% | Large | 6:00 |
| 11 | MikeThelen | EarlyPE (5) | `DHINOOU` | `B1 OHI(A)` (30, lv `DNOU`) | `N1 (V)ODOU` (18, lv `HIN`) | 7.9% | Large | 3:53 |
| 12 | MikeThelen | Endgame (0) | `DEENOSU` | `O4 DONEES` (35, lv `U`) | `O4 DONEES` (35, lv `U`) | 0.0% | - | ⏱️ 0:30 |

---

## High-Level Summary

MikeThelen lost a tight 393-386 game in WOW24 against John Hopkins. The engine evaluation reflects significant structural leakage, featuring a high mistake index of 5.7 with four large inaccuracies and three medium errors. Costly decisions regarding power-tile management, unforced low-scoring plays, and failing to dump dead weight in the late bag phases ultimately decided the outcome.

## Key Mistake Patterns & Top Takeaways

1. Prioritize top-line board placement over defensive minor-scoring plays when holding prime hook opportunities; playing CEMENTA at 7A was superior to dumping E5 CEM(E)NTA for a massive equity and score gain.
2. Recognize when a rack contains unplayable or clunky consonant-vowel clumps and execute an exchange rather than burning turns on zero-scoring blanks or inefficient drop plays.
3. Manage the clock effectively into the pre-endgame to avoid compounding tactical errors under time pressure, particularly when calculating endgameouts and defensive blocks.

## Clock & Time-Trouble Review

Time management deteriorated significantly as the game progressed, culminating in a drop to 30 seconds remaining on turn 12 and entering time trouble. Heavy clock consumption on turns 2 and 8 preceded subsequent inaccuracies, showing that deep tanking did not consistently translate to optimal candidate selection.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ACEEMNT` — Large (12.3%, -29.2 eq) | Clock: 23:00):** Played `E5 CEM(E)NTA` (44) vs. Optimal `7A CEMENTA` (77). Playing E5 CEM(E)NTA missed the superior 7A CEMENTA slot, sacrificing 33 points and critical board dominance right out of the gate.
- **Turn 2 (`EIIJOPT` — Medium (4.5%) | Clock: 20:00):** Played `D6 (D)O(W)IE` (17) vs. Optimal `I7 JOE` (29). D6 (D)O(W)IE scored a meager 17 points, ignoring the stronger I7 JOE line which yields better board position and tempo.
- **Turn 3 (`BIJNPST` — Medium (3.9%, -8.7 eq) | Clock: 20:00):** Played `C10 BINT` (21) vs. Optimal `I3 JIBS` (30). C10 BINT left an awkward JPS combination on the rack; I3 JIBS offered superior scoring and a cleaner NPT leave.
- **Turn 4 (`AIJPRSV` — Optimal | Clock: 18:00):** Played `1G JA(W)` (39) vs. Optimal `1G JA(W)` (39). 1G JA(W) correctly utilized the high-value letter for solid scoring while maintaining a flexible endgame leave.
- **Turn 5 (`AIIPRSV` — Optimal | Clock: 16:00):** Played `12A VI(N)A` (22) vs. Optimal `12A VI(N)A` (22). 12A VI(N)A was a standard, engine-approved development play that kept a functional IPRS leave.
- **Turn 6 (`?GIPRRS` — Large (17.6%) | Clock: 15:00):** Played `K1 PRI(G)GeRS*` (0) vs. Optimal `7B PR(OM)` (9). Attempting K1 PRI(G)GeRS* resulted in a zero-score invalid or dead turn, missing the chance to stabilize via 7B PR(OM) or an exchange.
- **Turn 7 (`DEEEFIQ` — Small (1.6%, -2.2 eq)):** Played `3D FEE` (12) vs. Optimal `2K (R)EEF` (14). 3D FEE was a slight sub-optimal choice compared to 2K (R)EEF, marginally degrading the resulting DEIQ leave.
- **Turn 8 (`ADEIOQX` — Medium (3.9%, -11.0 eq) | Clock: 11:00):** Played `K10 AX` (47) vs. Optimal `K10 AXED` (53). K10 AX secured 47 points but left behind heavier letters than the optimal K10 AXED line, losing minor equity.
- **Turn 9 (`DEIMOQT` — Optimal | Clock: 9:00):** Played `A1 TEM(P)O` (27) vs. Optimal `A1 TEM(P)O` (27). A1 TEM(P)O correctly captured available board openings while retaining a manageable DIQ leave.
- **Turn 10 (`DINOOQU` — Large (11.9%) | Clock: 6:00):** Played `11B Q(I)` (22) vs. Optimal `(exch DIOOQU)` (0). Dropping 11B Q(I) for 22 points was a severe positional error in a nine-tile bag phase where clearing the unplayable DINOOQU via an exchange was mandatory.
- **Turn 11 (`DHINOOU` — Large (7.9%, -6.4 eq) | Clock: 3:53):** Played `B1 OHI(A)` (30) vs. Optimal `N1 (V)ODOU` (18). B1 OHI(A) scored 30 points but bypassed N1 (V)ODOU, mishandling the pre-endgame tile distribution.
- **Turn 12 (`DEENOSU` — Optimal | Clock: 0:30 (Time Trouble)):** Played `O4 DONEES` (35) vs. Optimal `O4 DONEES` (35). O4 DONEES executed the clear top-scoring endgame out cleanly under severe time pressure with 30 seconds remaining.
