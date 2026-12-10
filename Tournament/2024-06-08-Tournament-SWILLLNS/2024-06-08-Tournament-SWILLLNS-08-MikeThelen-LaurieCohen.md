# Scrabble Game Analysis: Mike Thelen vs. Laurie Cohen

- **Final Score:** Mike Thelen 475 – Laurie Cohen 463
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 11 | 4 | 4.4% | 3/2/2 | 3.60 | 1720 | 2 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ADEFILS` | `8D FIELD` (26, lv `AS`) | `8H IF` (10, lv `ADELS`) | 2.1% | Small | 23:29 |
| 3 | MikeThelen | Early (78) | `ABEHIRS` | `11E BEARISH` (104) | `11E BEARISH` (104) | 0.0% | - | - |
| 5 | MikeThelen | Early (68) | `HINOOVV` | `H5 VOI(D)` (8, lv `HNOV`) | `H11 (R)HINO` (36, lv `OVV`) | 4.9% | Medium | 20:15 |
| 7 | MikeThelen | Early (58) | `DEHNOUV` | `H11 (R)OVEN` (27, lv `DHU`) | `C9 HUN(D)O` (26, lv `DEV`) | 2.0% | Small | 17:48 |
| 9 | MikeThelen | Middle (47) | `AAHOQUU` | `10I QUA` (34, lv `AHOU`) | `2F QUAHAU(G)` (42, lv `O`) | 9.5% | Large | 14:02 |
| 11 | MikeThelen | Middle (42) | `AHIINOU` | `C9 HOU(D)IN` (28, lv `AI`) | `C9 HOU(D)IN` (28, lv `AI`) | 0.0% | - | 11:11 |
| 13 | MikeThelen | Middle (30) | `ABIPSTT` | `B4 BAPTIST` (78) | `B4 BAPTIST` (78) | 0.0% | - | 9:59 |
| 15 | MikeThelen | Middle (20) | `ACEGUXY` | `A7 AX` (56, lv `CEGUY`) | `A7 EX` (56, lv `ACGUY`) | 5.7% | Medium | 9:06 |
| 17 | MikeThelen | Middle (11) | `ACEEGUY` | `A1 YUGA` (32, lv `CEE`) | `A1 YUCA` (35, lv `EEG`) | 1.7% | Small | 6:34 |
| 19 | MikeThelen | EarlyPE (5) | `CDEEJKP` | `2L (G)ECK` (22, lv `DEJP`) | `3C PECK` (30, lv `DEJ`) | 22.4% | Large | 4:12 |
| 21 | MikeThelen | PEG (1) | `DEEJPUZ` | `12L J(E)EZ` (60, lv `DEPU`) | `12L J(E)EZ` (60, lv `DEPU`) | 0.0% | - | 3:01 |

---

## High-Level Summary

Mike Thelen defeated Laurie Cohen 475-463 in a high-scoring contest featuring two available bingos and an estimated ELO of 1720. Accuracy suffered from two medium mistakes and two large mistakes, culminating in an overall mistake index of 3.6. Suboptimal handling of power tiles and pre-endgame positioning diluted win equity during critical middle and late phases.

## Key Mistake Patterns & Top Takeaways

1. Prioritize deep leave evaluation over immediate scoring when holding power tiles like the Q, as seen on turn 9 where playing QUA left an awkward AHOU instead of setting up QUAHAUG.
2. Evaluate defensive scoring and leave retention carefully in the pre-endgame; playing GECK on turn 19 sacrificed significant win equity compared to PECK.
3. Maintain attention to leave distribution when dumping vowels or power consonants, ensuring that plays like VOID do not needlessly fracture scoring potential.

## Clock & Time-Trouble Review

Clock management was generally steady, with time reserves remaining above the three-minute threshold throughout the match. No mistakes were directly attributed to acute time trouble, though heavy consumption occurred on complex turns like turn 9.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ADEFILS` — Small (2.1%, -4.9 eq) | Clock: 23:29):** Played `8D FIELD` (26) vs. Optimal `8H IF` (10). Played 8D FIELD for 26 points, committing a small mistake by bypassing 8H IF or an exchange which better preserved the vowel-consonant balance.
- **Turn 3 (`ABEHIRS` — Optimal):** Played `11E BEARISH` (104) vs. Optimal `11E BEARISH` (104). Played 11E BEARISH for 104 points, an optimal bingo maximizing both score and board connectivity.
- **Turn 5 (`HINOOVV` — Medium (4.9%, -19.2 eq) | Clock: 20:15):** Played `H5 VOI(D)` (8) vs. Optimal `H11 (R)HINO` (36). Played H5 VOI(D) for 8 points, a medium mistake that mishandled the HINOOVV rack by failing to leverage H11 (R)HINO for better board control.
- **Turn 7 (`DEHNOUV` — Small (2.0%, -4.5 eq) | Clock: 17:48):** Played `H11 (R)OVEN` (27) vs. Optimal `C9 HUN(D)O` (26). Played H11 (R)OVEN for 27 points, a small inaccuracy that conceded a slight equity drop compared to C9 HUNDO.
- **Turn 9 (`AAHOQUU` — Large (9.5%, -17.7 eq) | Clock: 14:02):** Played `10I QUA` (34) vs. Optimal `2F QUAHAU(G)` (42). Played 10I QUA for 34 points, a large mistake missing the optimal 2F QUAHAUG conversion which would have disposed of the heavy Q and excess vowels.
- **Turn 11 (`AHIINOU` — Optimal | Clock: 11:11):** Played `C9 HOU(D)IN` (28) vs. Optimal `C9 HOU(D)IN` (28). Played C9 HOU(D)IN for 28 points, matching the engine's optimal line and stabilizing the rack with an AI leave.
- **Turn 13 (`ABIPSTT` — Optimal | Clock: 9:59):** Played `B4 BAPTIST` (78) vs. Optimal `B4 BAPTIST` (78). Played B4 BAPTIST for 78 points, executing the optimal high-scoring placement to clear a congested rack.
- **Turn 15 (`ACEGUXY` — Medium (5.7%, -7.1 eq) | Clock: 9:06):** Played `A7 AX` (56) vs. Optimal `A7 EX` (56). Played A7 AX for 56 points, registering a medium mistake by keeping CEGUY instead of the cleaner ACGUY leave via EX.
- **Turn 17 (`ACEEGUY` — Small (1.7%, --0.6 eq) | Clock: 6:34):** Played `A1 YUGA` (32) vs. Optimal `A1 YUCA` (35). Played A1 YUGA for 32 points, a small inaccuracy compared to taking 35 points with YUCA while retaining a better EEG leave.
- **Turn 19 (`CDEEJKP` — Large (22.4%, -23.2 eq) | Clock: 4:12):** Played `2L (G)ECK` (22) vs. Optimal `3C PECK` (30). Played 2L (G)ECK for 22 points, a large pre-endgame mistake that dropped win probability significantly against the superior 3C PECK.
- **Turn 21 (`DEEJPUZ` — Optimal | Clock: 3:01):** Played `12L J(E)EZ` (60) vs. Optimal `12L J(E)EZ` (60). Played 12L J(E)EZ for 60 points, executing the optimal endgame dump to secure the win.
