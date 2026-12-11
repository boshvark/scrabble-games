# Scrabble Game Analysis: Mike Thelen vs. Josh Sokol

- **Final Score:** Mike Thelen 333 – Josh Sokol 432
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 5 | 5.2% | 1/3/4 | 5.70 | - | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `AIINRTT` | `8G TI` (4, lv `AINRT`) | `8G TI` (4, lv `AINRT`) | 0.0% | - | 24:15 |
| 2 | MikeThelen | Early (81) | `ACGINRT` | `9E CRATING` (69) | `9E CRATING` (69) | 0.0% | - | 23:42 |
| 3 | MikeThelen | Early (67) | `AAENORR` | `8K ARENA` (21) | `D11 OAR` (17, lv `AENR`) | 7.6% | Large | 22:06 |
| 4 | MikeThelen | Early (59) | `DLNORTZ` | `13C D(WE)LT` (20, lv `NORZ`) | `C12 DOLT` (28, lv `NRZ`) | 4.3% | Medium | 20:29 |
| 5 | MikeThelen | Early (53) | `DENORVZ` | `8A DOZE(N)` (48, lv `NRV`) | `N4 EVZO(NE)` (38, lv `DNR`) | 0.2% | None | 19:26 |
| 6 | MikeThelen | Middle (45) | `AMNORTV` | `K7 V(AG)RANT` (22) | `7M MOT` (32, lv `ANRV`) | 10.6% | Large | - |
| 7 | MikeThelen | Middle (38) | `AEEIMOS` | `7M MOS` (32) | `12H MEA(N)IE` (22, lv `OS`) | 6.6% | Medium | 15:21 |
| 8 | MikeThelen | Middle (30) | `AEEIIOU` | `(exch EIIOU)` (0, lv `AE`) | `13I OU(T)IE` (12, lv `AEI`) | 2.5% | Small | 13:26 |
| 9 | MikeThelen | Middle (26) | `?AELOPY` | `D4 PYA` (18) | `12H OPE(N)LY` (39, lv `?A`) | 20.8% | Large | 11:33 |
| 10 | MikeThelen | Middle (18) | `?EFJLOU` | `C2 JEU` (24, lv `?FLO`) | `C2 JEU` (24, lv `?FLO`) | 0.0% | - | 9:15 |
| 11 | MikeThelen | Middle (8) | `?FLOORW` | `1G OF` (32, lv `?LORW`) | `J13 (N)OW` (8, lv `?FLOR`) | 3.9% | Medium | - |
| 12 | MikeThelen | EarlyPE (3) | `?ELORUW` | `M13 (E)W` (5) | `12M WO` (10, lv `?ELRU`) | 15.8% | Large | 3:02 |
| 13 | MikeThelen | Endgame (0) | `?ELORUU` | `M1 U(T)E` (14, lv `?LORU`) | `14G EUROs` (25, lv `LU`) | 0.0% | - | - |
| 14 | MikeThelen | Endgame (0) | `?LORU` | `5I LOU(V)Re` (16) | `5I LOU(V)Re` (16) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen lost to Josh Sokol 333-432 in a match characterized by frequent inaccuracies across multiple game phases. The engine metrics indicate a mistake index of 5.7, featuring four large and three medium errors that steadily degraded win equity. Board control and conversion errors in the midgame and pre-endgame proved decisive against optimal play.

## Key Mistake Patterns & Top Takeaways

1. Prioritize leaving balanced consonant-vowel combinations and high-probability trailing letters over forcing low-scoring or structurally awkward plays from heavy racks.
2. Maintain strict tempo awareness during the pre-endgame transition to avoid dumping powerful combinations or missing optimal out-plays.
3. Monitor tile tracking closely when holding blanks or power tiles to ensure they are deployed for maximum board control rather than defensive blocking.

## Clock & Time-Trouble Review

Clock management showed heavy time consumption in the midgame, culminating in a drop to 3:02 by turn 12. While direct time trouble under three minutes was narrowly avoided until the final stretch, the lengthy think times contributed to compounding tactical inaccuracies.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AIINRTT` — Optimal | Clock: 24:15):** Played `8G TI` (4) vs. Optimal `8G TI` (4). Played 8G TI for 4 points, maintaining the AINRT leave identically to the engine's top candidate.
- **Turn 2 (`ACGINRT` — Optimal | Clock: 23:42):** Played `9E CRATING` (69) vs. Optimal `9E CRATING` (69). Executed 9E CRATING for 69 points, finding the optimal bingo and clearing the rack completely.
- **Turn 3 (`AAENORR` — Large (7.6%) | Clock: 22:06):** Played `8K ARENA` (21) vs. Optimal `D11 OAR` (17). Played 8K ARENA for 21 points, committing a large mistake by ignoring safer low-scoring setups like D11 OAR.
- **Turn 4 (`DLNORTZ` — Medium (4.3%, -9.0 eq) | Clock: 20:29):** Played `13C D(WE)LT` (20) vs. Optimal `C12 DOLT` (28). Played 13C D(WE)LT for 20 points, missing the higher-scoring C12 DOLT which preserved a superior leave.
- **Turn 5 (`DENORVZ` — None (0.2%, -1.1 eq) | Clock: 19:26):** Played `8A DOZE(N)` (48) vs. Optimal `N4 EVZO(NE)` (38). Played 8A DOZE(N) for 48 points, nearly matching the optimal N4 EVZO(NE) while securing good scoring value.
- **Turn 6 (`AMNORTV` — Large (10.6%)):** Played `K7 V(AG)RANT` (22) vs. Optimal `7M MOT` (32). Played K7 V(AG)RANT for 22 points, a large mistake that sacrificed board tempo compared to 7M MOT.
- **Turn 7 (`AEEIMOS` — Medium (6.6%) | Clock: 15:21):** Played `7M MOS` (32) vs. Optimal `12H MEA(N)IE` (22). Played 7M MOS for 32 points, representing a medium error that ceded board leverage available via 12H MEA(N)IE.
- **Turn 8 (`AEEIIOU` — Small (2.5%, -9.4 eq) | Clock: 13:26):** Played `(exch EIIOU)` (0) vs. Optimal `13I OU(T)IE` (12). Exchanged EIIOU after spending 115 seconds, a small accuracy loss compared to playing 13I OU(T)IE.
- **Turn 9 (`?AELOPY` — Large (20.8%) | Clock: 11:33):** Played `D4 PYA` (18) vs. Optimal `12H OPE(N)LY` (39). Played D4 PYA for 18 points, registering a large mistake by failing to utilize the blank efficiently on 12H OPE(N)LY.
- **Turn 10 (`?EFJLOU` — Optimal | Clock: 9:15):** Played `C2 JEU` (24) vs. Optimal `C2 JEU` (24). Played C2 JEU for 24 points, successfully executing the optimal move to retain the blank and structural balance.
- **Turn 11 (`?FLOORW` — Medium (3.9%, --9.2 eq)):** Played `1G OF` (32) vs. Optimal `J13 (N)OW` (8). Played 1G OF for 32 points, a medium mistake that missed defensive positioning at J13 (N)OW.
- **Turn 12 (`?ELORUW` — Large (15.8%) | Clock: 3:02):** Played `M13 (E)W` (5) vs. Optimal `12M WO` (10). Played M13 (E)W for 5 points under severe time pressure, resulting in a large mistake compared to 12M WO.
- **Turn 13 (`?ELORUU` — Optimal):** Played `M1 U(T)E` (14) vs. Optimal `14G EUROs` (25). Played M1 U(T)E for 14 points in the endgame, missing the higher-scoring 14G EUROs.
- **Turn 14 (`?LORU` — Optimal):** Played `5I LOU(V)Re` (16) vs. Optimal `5I LOU(V)Re` (16). Played 5I LOU(V)Re for 16 points, cleanly executing the optimal out-play to finish the match.
