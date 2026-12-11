# Scrabble Game Analysis: Robert Fenske vs. Mike Thelen

- **Final Score:** Robert Fenske 349 – Mike Thelen 529
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 6 | 1.1% | 4/1/1 | 2.30 | - | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (82) | `AEIPRSU` | `7C SPIRU(L)AE` (63) | `4C UPRAISE` (78) | 7.0% | Large | - |
| 2 | MikeThelen | Early (72) | `DJOORTU` | `C3 JUDO(S)` (26, lv `ORT`) | `5K DOJO` (32, lv `RTU`) | 0.2% | None | 21:47 |
| 3 | MikeThelen | Early (65) | `AENORTV` | `L4 OV(E)RNEAT` (74) | `L4 OV(E)RNEAT` (74) | 0.0% | - | 20:38 |
| 4 | MikeThelen | Early (56) | `AFFMOSY` | `K10 YAFF` (35, lv `MOS`) | `K10 YAFF` (35, lv `MOS`) | 0.0% | - | 19:01 |
| 5 | MikeThelen | Middle (49) | `DMOORSS` | `B4 DOM` (32, lv `ORSS`) | `B4 DOM` (32, lv `ORSS`) | 0.0% | - | - |
| 6 | MikeThelen | Middle (41) | `ORSSSTT` | `J9 ORT` (16) | `M10 STOTS` (19, lv `RS`) | 1.8% | Small | 14:10 |
| 7 | MikeThelen | Middle (38) | `CLRSSST` | `N6 CR(A)SS` (15, lv `LST`) | `9E L(A)CS` (16, lv `RSST`) | 0.8% | Small | - |
| 8 | MikeThelen | Middle (27) | `BELLSTW` | `A12 BETS` (37, lv `LLW`) | `12A W(i)LLET` (24, lv `BS`) | 3.2% | Medium | 9:04 |
| 9 | MikeThelen | Middle (20) | `ACLLNVW` | `1L WALL` (38, lv `CNV`) | `1L CALL` (32, lv `NVW`) | 1.2% | Small | - |
| 10 | MikeThelen | Middle (16) | `ACKNQTV` | `9E Q(A)T` (13) | `9E N(A)V` (10, lv `ACKQT`) | 0.7% | Small | - |
| 11 | MikeThelen | EarlyPE (7) | `ACKNPTV` | `1F PAK` (50, lv `CNTV`) | `1F PAK` (50, lv `CNTV`) | 0.0% | - | - |
| 12 | MikeThelen | EarlyPE (2) | `CENORTV` | `15I CONVERT` (108) | `15I CONVERT` (108) | 0.0% | - | - |
| 13 | MikeThelen | Endgame (0) | `DU` | `M13 DU(E)` (8) | `M13 DU(E)` (8) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Robert Fenske 529 to 349 in a match featuring six suboptimal plays, including one large and one medium mistake. Despite several inaccuracies in tile management and board control, the large margin of victory was secured by dominant mid-to-late game scoring, highlighted by a conversion bingo on turn 12. Engine metrics indicate an average win probability loss of 1.15% per turn with a mistake index of 2.3.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal opening extensions and board development over minor score concessions; missing UPRAISE on turn 1 cost 18.65 equity points.
2. Manage power tiles and defensive leaves more carefully in the pre-endgame, avoiding awkward letter dumps like Q(A)T when cleaner exchanges or positional plays exist.
3. Monitor clock allocation during complex middle-game sequences to prevent unforced positional errors resulting from excessive time expenditure.

## Clock & Time-Trouble Review

Clock usage was generally adequate, though heavy time investments on turns 6 and 8 preceded inaccuracies. No moves crossed the 3-minute threshold into formal time trouble.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AEIPRSU` — Large (7.0%, -18.7 eq)):** Played `7C SPIRU(L)AE` (63) vs. Optimal `4C UPRAISE` (78). Played 7C SPIRULAE for 63 points instead of the cleaner 4C UPRAISE, surrendering a large equity advantage right out of the gate.
- **Turn 2 (`DJOORTU` — None (0.2%, -0.7 eq) | Clock: 21:47):** Played `C3 JUDO(S)` (26) vs. Optimal `5K DOJO` (32). Opted for C3 JUDOS for 26 points over 5K DOJO, yielding a minimal equity loss while maintaining an acceptable scoring tempo.
- **Turn 3 (`AENORTV` — Optimal | Clock: 20:38):** Played `L4 OV(E)RNEAT` (74) vs. Optimal `L4 OV(E)RNEAT` (74). Executed the optimal L4 OVERNEAT for 74 points, solidifying board control with a balanced zero-tile leave.
- **Turn 4 (`AFFMOSY` — Optimal | Clock: 19:01):** Played `K10 YAFF` (35) vs. Optimal `K10 YAFF` (35). Played K10 YAFF for 35 points, correctly identifying the top-engine line to dump awkward high-value consonants while retaining MOS.
- **Turn 5 (`DMOORSS` — Optimal):** Played `B4 DOM` (32) vs. Optimal `B4 DOM` (32). Retained the double-S through B4 DOM for 32 points, maintaining optimal win equity in a closed middle-game board state.
- **Turn 6 (`ORSSSTT` — Small (1.8%) | Clock: 14:10):** Played `J9 ORT` (16) vs. Optimal `M10 STOTS` (19). Played J9 ORT for 16 points after a heavy time expenditure, missing the slightly superior M10 STOTS structure.
- **Turn 7 (`CLRSSST` — Small (0.8%, -7.6 eq)):** Played `N6 CR(A)SS` (15) vs. Optimal `9E L(A)CS` (16). Slotted N6 CRASS for 15 points, a minor sub-optimal deviation from 9E LACS that cost fractional win equity.
- **Turn 8 (`BELLSTW` — Medium (3.2%, -14.1 eq) | Clock: 9:04):** Played `A12 BETS` (37) vs. Optimal `12A W(i)LLET` (24). Played A12 BETS for 37 points, incurring a medium mistake by failing to contest or utilize the 12A WILLETT line for better board geometry.
- **Turn 9 (`ACLLNVW` — Small (1.2%, --7.1 eq)):** Played `1L WALL` (38) vs. Optimal `1L CALL` (32). Chose 1L WALL for 38 points over 1L CALL, taking immediate points at the expense of a slightly inferior letter balance.
- **Turn 10 (`ACKNQTV` — Small (0.7%)):** Played `9E Q(A)T` (13) vs. Optimal `9E N(A)V` (10). Played 9E QAT for 13 points to dump the Q, keeping the board tight while converting a small equity loss.
- **Turn 11 (`ACKNPTV` — Optimal):** Played `1F PAK` (50) vs. Optimal `1F PAK` (50). Executed 1F PAK for 50 points cleanly, matching the engine top choice in the pre-endgame phase.
- **Turn 12 (`CENORTV` — Optimal):** Played `15I CONVERT` (108) vs. Optimal `15I CONVERT` (108). Played 15I CONVERT for 108 points, successfully capitalizing on the late bingo opportunity to seal the match outcome.
- **Turn 13 (`DU` — Optimal):** Played `M13 DU(E)` (8) vs. Optimal `M13 DU(E)` (8). Closed out the board with M13 DUE for 8 points to efficiently empty the rack in the final endgame sequence.
