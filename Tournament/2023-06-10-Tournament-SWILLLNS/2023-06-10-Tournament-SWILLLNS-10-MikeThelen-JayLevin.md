# Scrabble Game Analysis: Mike Thelen vs. Jay Levin

- **Final Score:** Mike Thelen 387 – Jay Levin 409
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 16 | 1 | 5.8% | 4/7/4 | 8.30 | 1137 | 2 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `EIINOTU` | `8F ETUI` (8, lv `INO`) | `(exch IOU)` (0, lv `EINT`) | 3.9% | Medium | 24:15 |
| 3 | MikeThelen | Early (76) | `ADIMNOY` | `H1 MONY` (52, lv `ADI`) | `H1 DOMY` (57, lv `AIN`) | 2.3% | Small | - |
| 5 | MikeThelen | Early (70) | `ADIIKRV` | `7I KIR` (23, lv `ADIV`) | `7I KIVA` (27, lv `DIR`) | 4.4% | Medium | - |
| 7 | MikeThelen | Early (64) | `AADIRVV` | `9I DIVA` (20, lv `ARV`) | `K3 VIV(ER)RA` (26, lv `AD`) | 10.2% | Large | - |
| 9 | MikeThelen | Early (56) | `AAIRRSV` | `K3 RAV(ER)` (16, lv `AIRS`) | `K2 VARI(ER)` (18, lv `ARS`) | 1.3% | Small | 12:59 |
| 11 | MikeThelen | Early (51) | `AAFIRSW` | `K9 (V)AW` (18, lv `AFIRS`) | `7M WAI` (26, lv `AFRS`) | 4.1% | Medium | 11:09 |
| 13 | MikeThelen | Middle (46) | `AAEFIRS` | `J9 (I)F` (26) | `10J F(A)A` (33, lv `AEIRS`) | 12.1% | Large | - |
| 15 | MikeThelen | Middle (38) | `AAEIRSS` | `H12 (H)AES` (21, lv `AIRS`) | `13C ARAISES` (76) | 16.4% | Large | - |
| 17 | MikeThelen | Middle (31) | `AINPRSZ` | `N7 P(H)IZ` (38, lv `ANRS`) | `7M ZA` (47, lv `INPRS`) | 5.1% | Medium | 6:31 |
| 19 | MikeThelen | Middle (24) | `AEINRSU` | `15A ANURESI(S)` (77) | `15A ANURESI(S)` (77) | 0.0% | - | 6:00 |
| 21 | MikeThelen | Middle (15) | `EEENPTU` | `M11 T(E)PEE` (14, lv `ENU`) | `O6 TE(N)NE` (22, lv `EPU`) | 6.8% | Medium | 4:48 |
| 23 | MikeThelen | EarlyPE (6) | `ENOOOQU` | `D11 QUE(ER)` (28, lv `NOOO`) | `E12 NO(DE)` (5, lv `EOOQU`) | 3.5% | Medium | - |
| 25 | MikeThelen | Endgame (0) | `LNOOOST` | `4J L(A)T` (14) | `4J L(A)TS` (19) | +2 pts | Small | ⏱️ 1:31 |
| 27 | MikeThelen | Endgame (0) | `NOOOS` | `O5 NOO(N)` (8) | `F10 ONS` (26) | +14 pts | Large | - |
| 29 | MikeThelen | Endgame (0) | `OS` | `1G O(MA)` (5) | `O1 OS` (14) | +14 pts | Medium | - |
| 31 | MikeThelen | Endgame (0) | `S` | `11D (Qi)S` (11) | `10J (FA)S` (12) | +1 pts | Small | ⏱️ 0:10 |

---

## High-Level Summary

Mike Thelen lost a 387-409 game to Jay Levin under CSW24. Engine metrics show heavy inaccuracies with 4 small, 7 medium, and 4 large mistakes, resulting in a mistake index of 8.3 and an estimated ELO of 1137. Suboptimal rack management, missed bingo opportunities in the midgame, and endgame spread leakage determined the outcome.

## Key Mistake Patterns & Top Takeaways

1. Prioritize clearing awkward consonant clumps or exchanging dead power tiles rather than forcing low-scoring plays that ruin rack leaves.
2. Verify deep bingo extensions like ARAISES before settling for short setups when holding clean vowel-consonant distribution.
3. Maintain strict tempo discipline in the endgame to avoid conceding unnecessary point differentials on the final few turns.

## Clock & Time-Trouble Review

Clock management deteriorated severely in the second half, leading directly to time trouble on turns 25 and 31 (under 3 minutes remaining). The final endgame inaccuracies were compounded by having only 10 seconds left on the clock.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EIINOTU` — Medium (3.9%, -9.1 eq) | Clock: 24:15):** Played `8F ETUI` (8) vs. Optimal `(exch IOU)` (0). Playing 8F ETUI for 8 points keeps a poor leave; exchanging IOU was engine-preferred to fix the vowel-heavy distribution.
- **Turn 3 (`ADIMNOY` — Small (2.3%, -5.6 eq)):** Played `H1 MONY` (52) vs. Optimal `H1 DOMY` (57). H1 MONY scores 52, missing the slightly better H1 DOMY for 57 which leaves a cleaner AIN.
- **Turn 5 (`ADIIKRV` — Medium (4.4%, -9.9 eq)):** Played `7I KIR` (23) vs. Optimal `7I KIVA` (27). 7I KIR scores 23 while giving up the superior 7I KIVA line that yielded better structural equity.
- **Turn 7 (`AADIRVV` — Large (10.2%, -22.2 eq)):** Played `9I DIVA` (20) vs. Optimal `K3 VIV(ER)RA` (26). 9I DIVA for 20 is a large error; K3 VIV(ER)RA leveraged the V tiles far more effectively for 26 points.
- **Turn 9 (`AAIRRSV` — Small (1.3%, -2.8 eq) | Clock: 12:59):** Played `K3 RAV(ER)` (16) vs. Optimal `K2 VARI(ER)` (18). K3 RAV(ER) for 16 is a slight sub-optimal choice compared to K2 VARI(ER), though the difference is minor.
- **Turn 11 (`AAFIRSW` — Medium (4.1%, -7.7 eq) | Clock: 11:09):** Played `K9 (V)AW` (18) vs. Optimal `7M WAI` (26). K9 (V)AW for 18 ignores 7M WAI for 26, conceding valuable board space and score.
- **Turn 13 (`AAEFIRS` — Large (12.1%)):** Played `J9 (I)F` (26) vs. Optimal `10J F(A)A` (33). J9 (I)F for 26 misses the stronger 10J F(A)A line which scores 33 and preserves better scoring potential.
- **Turn 15 (`AAEIRSS` — Large (16.4%, -36.5 eq)):** Played `H12 (H)AES` (21) vs. Optimal `13C ARAISES` (76). H12 (H)AES for 21 completely misses the open bingo ARAISES at 13C for 76 points, destroying win equity.
- **Turn 17 (`AINPRSZ` — Medium (5.1%, -10.5 eq) | Clock: 6:31):** Played `N7 P(H)IZ` (38) vs. Optimal `7M ZA` (47). N7 P(H)IZ scores 38 but discards the chance to play 7M ZA for 47, failing to optimize the Z coordinate.
- **Turn 19 (`AEINRSU` — Optimal | Clock: 6:00):** Played `15A ANURESI(S)` (77) vs. Optimal `15A ANURESI(S)` (77). 15A ANURESI(S) is played optimally for 77 points, fully capitalizing on the available bingo.
- **Turn 21 (`EEENPTU` — Medium (6.8%, -11.1 eq) | Clock: 4:48):** Played `M11 T(E)PEE` (14) vs. Optimal `O6 TE(N)NE` (22). M11 T(E)PEE scores 14, missing the O6 TE(N)NE line for 22 points and a superior leave.
- **Turn 23 (`ENOOOQU` — Medium (3.5%, -4.7 eq)):** Played `D11 QUE(ER)` (28) vs. Optimal `E12 NO(DE)` (5). D11 QUE(ER) dumps the Q awkwardly for 28 points, whereas E12 NO(DE) attempted to salvage endgame tile balance.
- **Turn 25 (`LNOOOST` — Small (+2 pts) | Clock: 1:31 (Time Trouble)):** Played `4J L(A)T` (14) vs. Optimal `4J L(A)TS` (19). 4J L(A)T for 14 leaves the S behind in time trouble; playing L(A)TS captures 19 points and closes the spread.
- **Turn 27 (`NOOOS` — Large (+14 pts)):** Played `O5 NOO(N)` (8) vs. Optimal `F10 ONS` (26). O5 NOO(N) scores 8 in the endgame, missing F10 ONS for 26 points and leaking critical spread.
- **Turn 29 (`OS` — Medium (+14 pts)):** Played `1G O(MA)` (5) vs. Optimal `O1 OS` (14). 1G O(MA) scores 5, failing to secure O1 OS for 14 points in the closing phase.
- **Turn 31 (`S` — Small (+1 pts) | Clock: 0:10 (Time Trouble)):** Played `11D (Qi)S` (11) vs. Optimal `10J (FA)S` (12). 11D (Qi)S scores 11 under severe time trouble with only 10 seconds left, conceding a slight spread loss versus 10J (FA)S.
