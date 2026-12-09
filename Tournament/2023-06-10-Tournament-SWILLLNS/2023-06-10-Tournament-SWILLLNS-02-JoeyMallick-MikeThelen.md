# Scrabble Game Analysis: Joey Mallick vs. Mike Thelen

- **Final Score:** Joey Mallick 419 – Mike Thelen 389
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 6 | 1.9% | 3/4/0 | 2.60 | 1850 | 2 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (82) | `NOOSTUU` | `E8 (B)OUT` (12, lv `NOSU`) | `E8 (B)OUT` (12, lv `NOSU`) | 0.0% | - | 23:28 |
| 4 | MikeThelen | Early (72) | `?HNNOSU` | `H1 NOSH` (47, lv `?NU`) | `12B NONSUcH` (83) | 1.1% | Small | 21:10 |
| 6 | MikeThelen | Early (64) | `?EFNQSU` | `2F QU(OD)` (34, lv `?EFNS`) | `J6 FE` (30, lv `?NQSU`) | 3.1% | Medium | 20:41 |
| 8 | MikeThelen | Early (60) | `?AEFNSS` | `N1 SuNSAFE` (97) | `N1 SuNSAFE` (97) | 0.0% | - | 19:44 |
| 10 | MikeThelen | Early (50) | `CEIILOS` | `O7 LEI` (11, lv `CIOS`) | `O7 LOCIE` (23, lv `IS`) | 4.1% | Medium | - |
| 12 | MikeThelen | Middle (40) | `CDEIOOS` | `H11 (D)IODE` (24, lv `COS`) | `5I (TA)O` (12, lv `CDEIOS`) | 3.7% | Medium | - |
| 14 | MikeThelen | Middle (32) | `CFORRST` | `I13 F(I)R` (21, lv `CORST`) | `15A CROFTS` (47, lv `R`) | 0.6% | Small | 10:29 |
| 16 | MikeThelen | Middle (26) | `CHJORST` | `14B JOT` (27, lv `CHRS`) | `K8 JOTS` (42, lv `CHR`) | 1.7% | Small | 8:45 |
| 18 | MikeThelen | Middle (19) | `CHILRST` | `K6 LICHTS` (48, lv `R`) | `K6 LICHTS` (48, lv `R`) | 0.0% | - | 8:11 |
| 20 | MikeThelen | Middle (10) | `AEEELRY` | `7E AYE` (22, lv `EELR`) | `7E AYE` (22, lv `EELR`) | 0.0% | - | 5:32 |
| 22 | MikeThelen | EarlyPE (3) | `BEEGLNR` | `9D B(O)NG` (21, lv `EELR`) | `G10 R(U)B` (9, lv `EEGLN`) | 6.4% | Medium | - |
| 24 | MikeThelen | Endgame (0) | `CEEEELR` | `M11 CREE(D)` (16) | `M11 CREE(D)` (16) | 0.0% | - | - |
| 26 | MikeThelen | Endgame (0) | `EEL` | `10A EEL` (7) | `10A EEL` (7) | 0.0% | - | - |

---

## High-Level Summary

Mike Thelen lost to Joey Mallick 389-419 in a 26-turn game. The engine evaluation shows an estimated ELO of 1850 with a mistake index of 2.6, driven by four medium and three small inaccuracies. Key turning points included failing to capitalize on higher-scoring board openings early and sub-optimal tile management during the middle game transitions.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-scoring board lines over modest dumps; missing the 83-point bingo on turn 4 cost substantial equity.
2. Evaluate rack leave consequences when deploying power tiles like Q to ensure balanced follow-up leaves.
3. Manage pre-endgame transitions tightly by avoiding heavy equity losses on low-scoring plays when the bag empties.

## Clock & Time-Trouble Review

Clock management was generally sound, with ample time preserved through the middle game and no moves executed under direct time trouble (<= 3:00 remaining). Heavy time investment on turn 14 (555 seconds) preceded a small accuracy drop, but overall time allocation remained stable.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`NOOSTUU` — Optimal | Clock: 23:28):** Played `E8 (B)OUT` (12) vs. Optimal `E8 (B)OUT` (12). Played E8 (B)OUT for 12 points leaving NOSU, matching the optimal choice and retaining a flexible four-tile vowel-consonant balance.
- **Turn 4 (`?HNNOSU` — Small (1.1%, -2.1 eq) | Clock: 21:10):** Played `H1 NOSH` (47) vs. Optimal `12B NONSUcH` (83). Played H1 NOSH for 47 points leaving ?NU, missing the optimal 83-point bingo 12B NONSUCH and incurring a small mistake.
- **Turn 6 (`?EFNQSU` — Medium (3.1%, -6.0 eq) | Clock: 20:41):** Played `2F QU(OD)` (34) vs. Optimal `J6 FE` (30). Played 2F QU(OD) for 34 points leaving ?EFNS, registering a medium mistake by mishandling the Q-tile instead of playing J6 FE.
- **Turn 8 (`?AEFNSS` — Optimal | Clock: 19:44):** Played `N1 SuNSAFE` (97) vs. Optimal `N1 SuNSAFE` (97). Played N1 SuNSAFE for 97 points with an empty leave, executing the optimal scoring and board-control play.
- **Turn 10 (`CEIILOS` — Medium (4.1%, -7.8 eq)):** Played `O7 LEI` (11) vs. Optimal `O7 LOCIE` (23). Played O7 LEI for 11 points, committing a medium mistake by failing to maximize score and leave efficiency compared to O7 LOCIE.
- **Turn 12 (`CDEIOOS` — Medium (3.7%, -7.7 eq)):** Played `H11 (D)IODE` (24) vs. Optimal `5I (TA)O` (12). Played H11 (D)IODE for 24 points, a medium mistake that lost equity against the defensive 5I (TA)O line.
- **Turn 14 (`CFORRST` — Small (0.6%, -4.1 eq) | Clock: 10:29):** Played `I13 F(I)R` (21) vs. Optimal `15A CROFTS` (47). Played I13 F(I)R for 21 points leaving CORST after heavy clock usage, representing a small mistake compared to 15A CROFTS.
- **Turn 16 (`CHJORST` — Small (1.7%, -4.3 eq) | Clock: 8:45):** Played `14B JOT` (27) vs. Optimal `K8 JOTS` (42). Played 14B JOT for 27 points leaving CHRS, a small inaccuracy relative to the optimal K8 JOTS.
- **Turn 18 (`CHILRST` — Optimal | Clock: 8:11):** Played `K6 LICHTS` (48) vs. Optimal `K6 LICHTS` (48). Played K6 LICHTS for 48 points leaving R, executing the optimal high-scoring extension.
- **Turn 20 (`AEEELRY` — Optimal | Clock: 5:32):** Played `7E AYE` (22) vs. Optimal `7E AYE` (22). Played 7E AYE for 22 points leaving EELR, cleanly matching the optimal move.
- **Turn 22 (`BEEGLNR` — Medium (6.4%, --7.3 eq)):** Played `9D B(O)NG` (21) vs. Optimal `G10 R(U)B` (9). Played 9D B(O)NG for 21 points leaving EEGLN, a medium mistake in the pre-endgame phase where G10 R(U)B preserved better equity.
- **Turn 24 (`CEEEELR` — Optimal):** Played `M11 CREE(D)` (16) vs. Optimal `M11 CREE(D)` (16). Played M11 CREE(D) for 16 points into an empty bag, executing the forced endgame play accurately.
- **Turn 26 (`EEL` — Optimal):** Played `10A EEL` (7) vs. Optimal `10A EEL` (7). Played 10A EEL for 7 points to close out the remaining tiles in the final endgame position.
