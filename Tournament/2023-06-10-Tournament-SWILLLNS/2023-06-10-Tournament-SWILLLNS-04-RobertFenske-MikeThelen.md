# Scrabble Game Analysis: Robert Fenske vs. Mike Thelen

- **Final Score:** Robert Fenske 349 – Mike Thelen 529
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 5 | 1.7% | 5/2/1 | 3.00 | 1787 | 3 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (82) | `AEIPRSU` | `7C SPIRU(L)AE` (63) | `4H SPURIAE` (78) | 7.2% | Large | - |
| 4 | MikeThelen | Early (72) | `DJOORTU` | `C3 JUDO(S)` (26, lv `ORT`) | `5K JOUR` (42, lv `DOT`) | 5.8% | Medium | 21:47 |
| 6 | MikeThelen | Early (65) | `AENORTV` | `L4 OV(E)RNEAT` (74) | `M2 VENATOR` (79) | 1.5% | Small | 20:38 |
| 8 | MikeThelen | Early (56) | `AFFMOSY` | `K10 YAFF` (35, lv `MOS`) | `K10 YAFF` (35, lv `MOS`) | 0.0% | - | 19:01 |
| 10 | MikeThelen | Middle (49) | `DMOORSS` | `B4 DOM` (32, lv `ORSS`) | `14J DSOMO` (38, lv `RS`) | 0.0% | - | - |
| 12 | MikeThelen | Middle (41) | `ORSSSTT` | `J9 ORT` (16, lv `SSST`) | `14K SORTS` (24, lv `ST`) | 2.4% | Small | 14:10 |
| 14 | MikeThelen | Middle (38) | `CLRSSST` | `N6 CR(A)SS` (15, lv `LST`) | `9C SCR(A)TS` (17, lv `LS`) | 1.0% | Small | - |
| 16 | MikeThelen | Middle (27) | `BELLSTW` | `A12 BETS` (37, lv `LLW`) | `12A W(i)LLET` (24, lv `BS`) | 2.1% | Small | 9:04 |
| 18 | MikeThelen | Middle (20) | `ACLLNVW` | `1L WALL` (38, lv `CNV`) | `1L WALL` (38, lv `CNV`) | 0.0% | - | - |
| 20 | MikeThelen | Middle (16) | `ACKNQTV` | `9E Q(A)T` (13, lv `ACKNV`) | `C12 TACK` (35, lv `NQV`) | 0.5% | Small | - |
| 22 | MikeThelen | EarlyPE (7) | `ACKNPTV` | `1F PAK` (50, lv `CNTV`) | `H1 V(I)N` (18, lv `ACKPT`) | 0.0% | - | - |
| 24 | MikeThelen | EarlyPE (2) | `CENORTV` | `15I CONVERT` (108) | `15I CONVERT` (108) | 0.0% | - | - |
| 26 | MikeThelen | Endgame (0) | `DU` | `M13 DU(E)` (8) | `N1 (L)UD` (17) | +9 pts | Medium | - |

---

## High-Level Summary

MikeThelen defeated Robert Fenske 529-349 in a game featuring one large mistake, two medium mistakes, and five small mistakes for a mistake index of 3.00, corresponding to an estimated ELO of 1787. Despite several scoring and leave inaccuracies across the turns, the player maintained a solid overall trajectory and converted late opportunities effectively. Key errors stemmed from suboptimal rack management in the early and middle phases.

## Key Mistake Patterns & Top Takeaways

1. Prioritize cleaner vowel-consonant distribution and leave preservation on high-scoring early plays, avoiding plays like SPIRULAE that miss optimal board setups.
2. Monitor tile tracking and endgame scoring values closely to maximize minor outplays, such as capturing the optimal N1 LUD instead of DU.
3. Manage clock reserves more efficiently during complex middle-game transitions to prevent high time expenditure on standard tactical sequences.

## Clock & Time-Trouble Review

Clock usage was steady overall, though significant time was consumed on middle-game turns like turn 12 (291 seconds) and turn 16 (306 seconds). No mistakes were explicitly flagged as occurring under critical time trouble (under 3:00 remaining).

## Turn-by-Turn Coaching Notes

- **Turn 2 (`AEIPRSU` — Large (7.2%, -17.4 eq)):** Played `7C SPIRU(L)AE` (63) vs. Optimal `4H SPURIAE` (78). Played 7C SPIRU(L)AE for 63 points, missing the higher-scoring 4H SPURIAE which left an empty rack and superior equity.
- **Turn 4 (`DJOORTU` — Medium (5.8%, -13.3 eq) | Clock: 21:47):** Played `C3 JUDO(S)` (26) vs. Optimal `5K JOUR` (42). Played C3 JUDOS for 26 points, missing the cleaner 5K JOUR leave of DOT which retained better board balance.
- **Turn 6 (`AENORTV` — Small (1.5%, -4.7 eq) | Clock: 20:38):** Played `L4 OV(E)RNEAT` (74) vs. Optimal `M2 VENATOR` (79). Played L4 OVERNEAT for 74 points, a small inaccuracy compared to M2 VENATOR which maximized score and board control.
- **Turn 8 (`AFFMOSY` — Optimal | Clock: 19:01):** Played `K10 YAFF` (35) vs. Optimal `K10 YAFF` (35). Played K10 YAFF for 35 points, executing the optimal line and retaining an effective MOS leave.
- **Turn 10 (`DMOORSS` — Optimal):** Played `B4 DOM` (32) vs. Optimal `14J DSOMO` (38). Played B4 DOM for 32 points, a near-optimal choice that preserved flexibility in the middle game.
- **Turn 12 (`ORSSSTT` — Small (2.4%, -12.5 eq) | Clock: 14:10):** Played `J9 ORT` (16) vs. Optimal `14K SORTS` (24). Played J9 ORT for 16 points after heavy clock consumption, missing 14K SORTS which offered better scoring and structure.
- **Turn 14 (`CLRSSST` — Small (1.0%, -7.1 eq)):** Played `N6 CR(A)SS` (15) vs. Optimal `9C SCR(A)TS` (17). Played N6 CRASS for 15 points, slightly suboptimal compared to 9C SCRATS for better leave preservation.
- **Turn 16 (`BELLSTW` — Small (2.1%, -7.1 eq) | Clock: 9:04):** Played `A12 BETS` (37) vs. Optimal `12A W(i)LLET` (24). Played A12 BETS for 37 points after prolonged thinking time, missing the defensive coordinate interaction of 12A WILLET.
- **Turn 18 (`ACLLNVW` — Optimal):** Played `1L WALL` (38) vs. Optimal `1L WALL` (38). Played 1L WALL for 38 points, matching the engine top choice to secure steady scoring.
- **Turn 20 (`ACKNQTV` — Small (0.5%, -4.4 eq)):** Played `9E Q(A)T` (13) vs. Optimal `C12 TACK` (35). Played 9E QAT for 13 points, a minor loss in equity compared to C12 TACK which scored higher.
- **Turn 22 (`ACKNPTV` — Optimal):** Played `1F PAK` (50) vs. Optimal `H1 V(I)N` (18). Played 1F PAK for 50 points, correctly capitalizing on a high-scoring spot in the pre-endgame phase.
- **Turn 24 (`CENORTV` — Optimal):** Played `15I CONVERT` (108) vs. Optimal `15I CONVERT` (108). Played 15I CONVERT for 108 points, converting the board with the optimal bingo to lock down the win.
- **Turn 26 (`DU` — Medium (+9 pts)):** Played `M13 DU(E)` (8) vs. Optimal `N1 (L)UD` (17). Played M13 DUE for 8 points in the endgame, missing N1 LUD which yielded a higher point value.
