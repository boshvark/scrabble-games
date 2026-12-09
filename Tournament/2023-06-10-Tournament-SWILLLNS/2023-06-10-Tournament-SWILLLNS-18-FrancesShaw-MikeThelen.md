# Scrabble Game Analysis: Frances Shaw vs. Mike Thelen

- **Final Score:** Frances Shaw 328 – Mike Thelen 482
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 15 | 5 | 1.9% | 6/2/2 | 4.20 | 1650 | 3 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (83) | `?BCEIOR` | `9I aEROBIC` (66) | `J2 CORBIEs` (80) | 9.2% | Large | - |
| 4 | MikeThelen | Early (74) | `AGISTTU` | `G8 (J)UG` (12, lv `AISTT`) | `L7 AG(O)UTI` (18, lv `ST`) | 1.9% | Small | 18:50 |
| 6 | MikeThelen | Early (70) | `AEISTTW` | `K7 WA(R)TIEST` (72) | `K7 WA(R)TIEST` (72) | 0.0% | - | - |
| 8 | MikeThelen | Early (56) | `AADEFIN` | `12D FAD` (31, lv `AEIN`) | `12A FAENA` (34, lv `DI`) | 1.0% | Small | 14:49 |
| 10 | MikeThelen | Early (51) | `AAEINST` | `6E TAENIAS` (73) | `13G ENTA(S)IAS` (85) | 6.7% | Medium | 13:20 |
| 12 | MikeThelen | Middle (42) | `DIQTVYZ` | `5D TIZ` (39, lv `DQVY`) | `5D TIZ` (39, lv `DQVY`) | 0.0% | - | 11:09 |
| 14 | MikeThelen | Middle (36) | `DEHNQVY` | `I5 Q(I)` (11, lv `DEHNVY`) | `N12 VEND` (20, lv `HQY`) | 2.8% | Small | - |
| 16 | MikeThelen | Middle (32) | `ADEHNVY` | `2A YEH` (35, lv `ADNV`) | `13E NAVY` (23, lv `DEH`) | 3.2% | Medium | 7:58 |
| 18 | MikeThelen | Middle (28) | `ADLNORV` | `1A (O)RAD` (22, lv `LNOV`) | `1A (O)RAL` (20, lv `DNOV`) | 0.4% | Small | 6:01 |
| 20 | MikeThelen | Middle (23) | `?GLNOTV` | `N6 GO` (11, lv `?LNTV`) | `N6 GON(IF)` (19, lv `?LTV`) | 0.7% | Small | 5:02 |
| 22 | MikeThelen | Middle (18) | `?HLNTUV` | `13C NTH` (26, lv `?LUV`) | `13C NTH` (26, lv `?LUV`) | 0.0% | - | 4:43 |
| 24 | MikeThelen | Middle (11) | `?LNUUVV` | `(exch LVVUU)` (0) | `3G ULVa` (12, lv `NUV`) | 0.4% | Small | 3:45 |
| 26 | MikeThelen | Middle (10) | `?AEILNO` | `10C ALON(G)` (32, lv `?EI`) | `10C ALON(G)` (32, lv `?EI`) | 0.0% | - | ⏱️ 2:06 |
| 28 | MikeThelen | EarlyPE (2) | `?AEISVV` | `1I SAVVIE(R)` (17, lv `?`) | `C9 V(AR)` (10, lv `?AEISV`) | +53 pts | Large | - |
| 30 | MikeThelen | Endgame (0) | `?GT` | `7D ToG` (22) | `7D TeG` (22) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Frances Shaw 482 to 328 in a game featuring an engine-estimated ELO of 1650 and a mistake index of 4.20. Despite securing the win, the performance included two large and two medium errors that introduced avoidable equity swings. Precision suffered in the pre-endgame phase due to sub-optimal rack management and high tile-duplication holdings.

## Key Mistake Patterns & Top Takeaways

1. Prioritize scoring bingo-pliant extensions over partial anagrams when holding heavy power tiles early, as missed openings like CORBIEs cost severe equity.
2. Manage duplicate vowels and consonants aggressively in the pre-endgame; holding heavy duplicates like VVVUU forces inefficient exchanges or low-scoring dumps.
3. Monitor clock allocation closely during complex board states to prevent rushing decisions under three minutes remaining.

## Clock & Time-Trouble Review

Clock management deteriorated late in the game, culminating in time trouble by turn 26 with 2:06 remaining. This time pressure directly preceded significant valuation errors entering the pre-endgame phase.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`?BCEIOR` — Large (9.2%, -22.6 eq)):** Played `9I aEROBIC` (66) vs. Optimal `J2 CORBIEs` (80). Playing 9I aEROBIC for 66 missed the far superior CORBIEs at J2 for 80, dropping considerable equity on the opening exchange.
- **Turn 4 (`AGISTTU` — Small (1.9%, -3.8 eq) | Clock: 18:50):** Played `G8 (J)UG` (12) vs. Optimal `L7 AG(O)UTI` (18). Dropping G8 (J)UG for 12 kept a heavy AISTT leave, yielding a small tactical loss compared to L7 AG(O)UTI.
- **Turn 6 (`AEISTTW` — Optimal):** Played `K7 WA(R)TIEST` (72) vs. Optimal `K7 WA(R)TIEST` (72). Executing K7 WA(R)TIEST for 72 capitalized fully on the available bingo, matching the top engine line with an empty leave.
- **Turn 8 (`AADEFIN` — Small (1.0%, -1.8 eq) | Clock: 14:49):** Played `12D FAD` (31) vs. Optimal `12A FAENA` (34). Playing 12D FAD for 31 retained an acceptable AEIN leave, though 12A FAENA offered higher scoring and better board posture.
- **Turn 10 (`AAEINST` — Medium (6.7%, -21.6 eq) | Clock: 13:20):** Played `6E TAENIAS` (73) vs. Optimal `13G ENTA(S)IAS` (85). The play 6E TAENIAS for 73 scored well but missed the higher-yielding ENTA(S)IAS at 13G, constituting a medium-weight accuracy loss.
- **Turn 12 (`DIQTVYZ` — Optimal | Clock: 11:09):** Played `5D TIZ` (39) vs. Optimal `5D TIZ` (39). Securing 5D TIZ for 39 was the correct optimal line, maximizing score while managing the awkward DQVY rack.
- **Turn 14 (`DEHNQVY` — Small (2.8%, -9.7 eq)):** Played `I5 Q(I)` (11) vs. Optimal `N12 VEND` (20). Playing I5 Q(I) for 11 preserved heavy defensive flexibility but conceded minor equity compared to VEND at N12.
- **Turn 16 (`ADEHNVY` — Medium (3.2%, -5.8 eq) | Clock: 7:58):** Played `2A YEH` (35) vs. Optimal `13E NAVY` (23). Opting for 2A YEH for 35 was a medium inaccuracy; 13E NAVY offered a superior structural leave from the remaining tiles.
- **Turn 18 (`ADLNORV` — Small (0.4%, -1.1 eq) | Clock: 6:01):** Played `1A (O)RAD` (22) vs. Optimal `1A (O)RAL` (20). Playing 1A (O)RAD for 22 secured a minor point gain over ORAL while retaining a functional leave.
- **Turn 20 (`?GLNOTV` — Small (0.7%, -11.7 eq) | Clock: 5:02):** Played `N6 GO` (11) vs. Optimal `N6 GON(IF)` (19). Dropping N6 GO for 11 was a small inaccuracy, failing to leverage the board for GON(IF) while holding the blank tile.
- **Turn 22 (`?HLNTUV` — Optimal | Clock: 4:43):** Played `13C NTH` (26) vs. Optimal `13C NTH` (26). Playing 13C NTH for 26 correctly executed the optimal tactical line to maintain control over the scoring lanes.
- **Turn 24 (`?LNUUVV` — Small (0.4%) | Clock: 3:45):** Played `(exch LVVUU)` (0) vs. Optimal `3G ULVa` (12). Exchanging LVVUU cleared severe vowel and consonant duplication from the rack, representing a necessary tempo adjustment.
- **Turn 26 (`?AEILNO` — Optimal | Clock: 2:06 (Time Trouble)):** Played `10C ALON(G)` (32) vs. Optimal `10C ALON(G)` (32). Executing 10C ALON(G) for 32 under time trouble matched the top engine line while retaining a strong ?EI leave.
- **Turn 28 (`?AEISVV` — Large (+53 pts, -52.6 eq)):** Played `1I SAVVIE(R)` (17) vs. Optimal `C9 V(AR)` (10). Playing 1I SAVVIE(R) for 17 incurred a severe large mistake, dropping over 50 points of equity in a critical pre-endgame position.
- **Turn 30 (`?GT` — Optimal):** Played `7D ToG` (22) vs. Optimal `7D TeG` (22). Closing the game with 7D ToG for 22 correctly utilized the remaining tiles in the final endgame sequence.
