# Scrabble Game Analysis: John Hopkins vs. Mike Thelen

- **Final Score:** John Hopkins 393 – Mike Thelen 386
- **Lexicon:** `WOW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 4 | 4.7% | 3/2/3 | 4.60 | 1600 | 2 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (81) | `ACEEMNT` | `E5 CEM(E)NTA` (44, lv `E`) | `7A CEMENTA` (77) | 11.2% | Large | 23:00 |
| 4 | MikeThelen | Early (71) | `EIIJOPT` | `D6 (D)O(W)IE` (17, lv `IJPT`) | `I7 JOE` (29, lv `IIPT`) | 4.5% | Medium | 20:00 |
| 6 | MikeThelen | Early (65) | `BIJNPST` | `C10 BINT` (21, lv `JPS`) | `I3 JIBS` (30, lv `NPT`) | 1.9% | Small | 20:00 |
| 8 | MikeThelen | Early (54) | `AIJPRSV` | `1G JA(W)` (39, lv `IPRSV`) | `1G JA(W)` (39, lv `IPRSV`) | 0.0% | - | 18:00 |
| 10 | MikeThelen | Middle (46) | `AIIPRSV` | `12A VI(N)A` (22, lv `IPRS`) | `12A VI(N)A` (22, lv `IPRS`) | 0.0% | - | 16:00 |
| 12 | MikeThelen | Middle (40) | `?GIPRRS` | `K1 PRI(G)GeRS` (72) | `K1 PRI(G)GeRS` (72) | 0.0% | - | 15:00 |
| 14 | MikeThelen | Middle (30) | `DEEEFIQ` | `3D FEE` (12, lv `DEIQ`) | `2K (R)EFED` (18, lv `EIQ`) | 0.4% | Small | - |
| 16 | MikeThelen | Middle (23) | `ADEIOQX` | `K10 AX` (47, lv `DEIOQ`) | `K10 AXED` (53, lv `IOQ`) | 4.9% | Medium | 11:00 |
| 18 | MikeThelen | Middle (17) | `DEIMOQT` | `A1 TEM(P)O` (27, lv `DIQ`) | `A4 (P)ODITE` (27, lv `MQ`) | 0.8% | Small | 9:00 |
| 20 | MikeThelen | Middle (9) | `DINOOQU` | `11B Q(I)` (22, lv `DINOOU`) | `(exch OOQU)` (0, lv `DIN`) | 9.2% | Large | 6:00 |
| 22 | MikeThelen | EarlyPE (5) | `DHINOOU` | `B1 OHI(A)` (30, lv `DNOU`) | `N1 (V)ODOU` (18, lv `HIN`) | 18.7% | Large | 3:53 |
| 24 | MikeThelen | Endgame (0) | `DEENOSU` | `O4 DONEES` (35) | `O4 DONEES` (35) | 0.0% | - | ⏱️ 0:30 |

---

## High-Level Summary

Mike Thelen lost a close match 393-386 to John Hopkins, hampered by a high mistake index of 4.6 and eight total inaccuracies including three large errors. Engine metrics indicate an estimated performance level of 1600, reflecting persistent tactical lapses in rack management and tile balancing. Costly point losses on turns 2, 20, and 22 ultimately erased equity advantages and decided the outcome.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-scoring developmental lines over defensive underplays when opening the board; missing CEMENTA on turn 2 cost 33 points and a large equity swing.
2. Manage awkward unplayable consonant-vowel clumps like DINOOQU by exercising the exchange option rather than dumping power tiles for minimal score.
3. Track bag density and opponent holdings carefully in the pre-endgame phase to avoid leaving terminal defensive liabilities.

## Clock & Time-Trouble Review

Clock management deteriorated severely in the final stretch, culminating in time trouble on turn 24 with only 30 seconds remaining. Heavy time expenditure across middle-game turns (such as 240 seconds on turn 16 and 203 seconds on turn 24) created severe time pressure.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`ACEEMNT` — Large (11.2%, -23.7 eq) | Clock: 23:00):** Played `E5 CEM(E)NTA` (44) vs. Optimal `7A CEMENTA` (77). Playing CEMENTA at 7A was the clear engine preference for 77 points, whereas CEMENTA at E5 sacrificed significant scoring and left a weak single-tile leave.
- **Turn 4 (`EIIJOPT` — Medium (4.5%, -9.6 eq) | Clock: 20:00):** Played `D6 (D)O(W)IE` (17) vs. Optimal `I7 JOE` (29). DOWIE scored only 17 points; playing JOE at I7 was superior for both score and board connectivity.
- **Turn 6 (`BIJNPST` — Small (1.9%, -3.8 eq) | Clock: 20:00):** Played `C10 BINT` (21) vs. Optimal `I3 JIBS` (30). BINT at C10 was a slight sub-optimal choice compared to JIBS at I3, giving up board access and scoring potential.
- **Turn 8 (`AIJPRSV` — Optimal | Clock: 18:00):** Played `1G JA(W)` (39) vs. Optimal `1G JA(W)` (39). JAW at 1G was played correctly, securing optimal score and shape given the awkward IPRSV leave.
- **Turn 10 (`AIIPRSV` — Optimal | Clock: 16:00):** Played `12A VI(N)A` (22) vs. Optimal `12A VI(N)A` (22). VINA at 12A correctly matched the engine top line, maintaining the IPRS leave without loss.
- **Turn 12 (`?GIPRRS` — Optimal | Clock: 15:00):** Played `K1 PRI(G)GeRS` (72) vs. Optimal `K1 PRI(G)GeRS` (72). PRIGERS at K1 was played accurately to clear the rack completely for 72 points.
- **Turn 14 (`DEEEFIQ` — Small (0.4%, -0.4 eq)):** Played `3D FEE` (12) vs. Optimal `2K (R)EFED` (18). FEE at 3D yielded a minor equity loss compared to the higher-scoring REFED option at 2K.
- **Turn 16 (`ADEIOQX` — Medium (4.9%, -8.0 eq) | Clock: 11:00):** Played `K10 AX` (47) vs. Optimal `K10 AXED` (53). AX at K10 left an awkward heavy vowel-consonant mix; AXED was superior for both points and leave.
- **Turn 18 (`DEIMOQT` — Small (0.8%, -1.2 eq) | Clock: 9:00):** Played `A1 TEM(P)O` (27) vs. Optimal `A4 (P)ODITE` (27). TEMPO at A1 was a minor inaccuracy compared to PODITE at A4, though evaluation differences were small.
- **Turn 20 (`DINOOQU` — Large (9.2%, -13.5 eq) | Clock: 6:00):** Played `11B Q(I)` (22) vs. Optimal `(exch OOQU)` (0). Dumping Q with QI at 11B was a large error; exchanging OOQU to keep DIN was mandatory.
- **Turn 22 (`DHINOOU` — Large (18.7%, -11.6 eq) | Clock: 3:53):** Played `B1 OHI(A)` (30) vs. Optimal `N1 (V)ODOU` (18). OHIA at B1 was a severe large mistake, whereas VODOU at N1 preserved better endgame equity.
- **Turn 24 (`DEENOSU` — Optimal | Clock: 0:30 (Time Trouble)):** Played `O4 DONEES` (35) vs. Optimal `O4 DONEES` (35). DONEES at O4 was played correctly as the mandatory optimal move to close out the game under time pressure.
