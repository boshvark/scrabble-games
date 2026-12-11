# Scrabble Game Analysis: Mike Thelen vs. Laurie Cohen

- **Final Score:** Mike Thelen 475 – Laurie Cohen 463
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 11 | 2 | 8.0% | 2/2/4 | 5.40 | - | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ADEFILS` | `8D FIELD` (26, lv `AS`) | `8D FLIED` (26, lv `AS`) | 0.3% | None | 23:29 |
| 2 | MikeThelen | Early (78) | `ABEHIRS` | `11E BEARISH*` (0) | `6D BEARISH` (80) | 12.3% | Large | - |
| 3 | MikeThelen | Early (68) | `HINOOVV` | `H5 VOI(D)` (8) | `H11 (R)HINO` (36, lv `OVV`) | 4.7% | Medium | 20:15 |
| 4 | MikeThelen | Early (58) | `DEHNOUV` | `H11 (R)OVEN` (27, lv `DHU`) | `C10 VO(D)UN` (18, lv `DEH`) | 1.3% | Small | 17:48 |
| 5 | MikeThelen | Middle (47) | `AAHOQUU` | `10I QUA` (34, lv `AHOU`) | `2F QUAHAU(G)` (42, lv `O`) | 4.5% | Medium | 14:02 |
| 6 | MikeThelen | Middle (42) | `AHIINOU` | `C9 HOU(D)IN*` (0) | `C10 AU(D)IO` (12, lv `HIN`) | 27.3% | Large | 11:11 |
| 7 | MikeThelen | Middle (30) | `ABIPSTT` | `B4 BAPTIST` (78) | `B4 BAPTIST` (78) | 0.0% | - | 9:59 |
| 8 | MikeThelen | Middle (20) | `ACEGUXY` | `A7 AX` (56) | `B13 GUY` (21, lv `ACEX`) | 9.2% | Large | 9:06 |
| 9 | MikeThelen | Middle (11) | `ACEEGUY` | `A1 YUGA` (32, lv `CEE`) | `A1 YUCA` (35, lv `EEG`) | 1.9% | Small | 6:34 |
| 10 | MikeThelen | EarlyPE (5) | `CDEEJKP` | `2L (G)ECK` (22) | `3C PECK` (30, lv `DEJ`) | 26.4% | Large | 4:12 |
| 11 | MikeThelen | PEG (1) | `DEEJPUZ` | `12L J(E)EZ` (60, lv `DEPU`) | `12L J(E)EZ` (60, lv `DEPU`) | 0.0% | - | 3:01 |

---

## High-Level Summary

MikeThelen defeated Laurie Cohen 475-463 in an 11-turn game featuring heavy scoring volatility and multiple severe execution errors. Engine evaluation reveals a low accuracy profile with four large mistakes and a mistake index of 5.4, indicating that the victory relied heavily on board dynamics rather than precise play. Several turns suffered from severe equity loss and missed high-scoring options.

## Key Mistake Patterns & Top Takeaways

1. Prioritize board position and point maximization over holding awkward leaves; failing to play BEARISH on turn 2 cost 80 points and severely impacted win equity.
2. Monitor tile distribution and track vowels carefully when managing vowel-heavy or awkward combinations like HINOOVV to avoid playing low-scoring defensive drops.
3. Calculate endgame and pre-endgame transitions rigorously; playing GECK instead of PECK on turn 10 dropped win probability by over 26 percent.

## Clock & Time-Trouble Review

The player managed the clock reasonably well, finishing all 11 turns with 3:01 remaining and never entering formal time trouble (under 3 minutes). However, heavy chunks of time were burned on turns 3 and 5 (194 and 226 seconds respectively) without yielding optimal tactical accuracy.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ADEFILS` — None (0.3%, --0.4 eq) | Clock: 23:29):** Played `8D FIELD` (26) vs. Optimal `8D FLIED` (26). Played FIELD for 26 points, leaving AS. FLIED was tied in score with an identical leave, making this a nominal preference choice.
- **Turn 2 (`ABEHIRS` — Large (12.3%)):** Played `11E BEARISH*` (0) vs. Optimal `6D BEARISH` (80). Played a blank-tile move (BEARISH*) incorrectly or invalidly for 0 points instead of capturing 80 points on the board, resulting in a large equity drop.
- **Turn 3 (`HINOOVV` — Medium (4.7%) | Clock: 20:15):** Played `H5 VOI(D)` (8) vs. Optimal `H11 (R)HINO` (36). Played VOI(D) for 8 points from HINOOVV. The optimal hook play (R)HINO scored 36, retaining a cleaner OVV leave.
- **Turn 4 (`DEHNOUV` — Small (1.3%, -2.3 eq) | Clock: 17:48):** Played `H11 (R)OVEN` (27) vs. Optimal `C10 VO(D)UN` (18). (R)OVEN scored 27 points, preserving a standard board presence. The minor divergence from VO(D)UN was a small mistake.
- **Turn 5 (`AAHOQUU` — Medium (4.5%, -9.4 eq) | Clock: 14:02):** Played `10I QUA` (34) vs. Optimal `2F QUAHAU(G)` (42). Played QUA for 34 points with AAHOQUU. The optimal QUAHAU(G) scored 42 and utilized the power tile more efficiently.
- **Turn 6 (`AHIINOU` — Large (27.3%) | Clock: 11:11):** Played `C9 HOU(D)IN*` (0) vs. Optimal `C10 AU(D)IO` (12). Played HOU(D)IN* for 0 points, missing the AU(D)IO defensive alternative and crashing win probability by over 27 percent.
- **Turn 7 (`ABIPSTT` — Optimal | Clock: 9:59):** Played `B4 BAPTIST` (78) vs. Optimal `B4 BAPTIST` (78). Executed the optimal BAPTIST bingo for 78 points, immediately reclaiming tempo and board control.
- **Turn 8 (`ACEGUXY` — Large (9.2%) | Clock: 9:06):** Played `A7 AX` (56) vs. Optimal `B13 GUY` (21). Played AX for 56 points from ACEGUXY, which incurred a large win-percentage loss compared to positional alternatives like GUY.
- **Turn 9 (`ACEEGUY` — Small (1.9%, -3.9 eq) | Clock: 6:34):** Played `A1 YUGA` (32) vs. Optimal `A1 YUCA` (35). Played YUGA for 32 points with ACEEGUY, missing the slightly superior YUCA which scored 35 and left a better vowel balance.
- **Turn 10 (`CDEEJKP` — Large (26.4%) | Clock: 4:12):** Played `2L (G)ECK` (22) vs. Optimal `3C PECK` (30). (G)ECK scored 22 points, but missed PECK for 30 which preserved a significantly stronger win equity profile in the pre-endgame.
- **Turn 11 (`DEEJPUZ` — Optimal | Clock: 3:01):** Played `12L J(E)EZ` (60) vs. Optimal `12L J(E)EZ` (60). Played J(E)EZ for 60 points, matching the optimal line to close out the endgame cleanly.
