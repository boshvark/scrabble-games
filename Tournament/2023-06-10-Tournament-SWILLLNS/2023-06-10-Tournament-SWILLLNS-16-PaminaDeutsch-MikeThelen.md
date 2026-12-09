# Scrabble Game Analysis: Pamina Deutsch vs. Mike Thelen

- **Final Score:** Pamina Deutsch 338 – Mike Thelen 414
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 17 | 5 | 4.8% | 3/5/4 | 7.10 | 1287 | 4 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (80) | `?BCCDEJ` | `(exch BCCJ)` (0, lv `?DE`) | `8A BED(WARMER)` (51, lv `?CCJ`) | 13.6% | Large | - |
| 4 | MikeThelen | Early (77) | `?DEEEEE` | `10B DEE` (19, lv `?EEE`) | `9G EE` (10, lv `?DEEE`) | 1.9% | Small | - |
| 6 | MikeThelen | Early (70) | `?CEEEIY` | `12C EYE` (40, lv `?CEI`) | `H1 EYEpIEC(E)` (86) | 2.5% | Small | 20:56 |
| 8 | MikeThelen | Early (62) | `?CDEIIQ` | `13G Q(A)ID` (25, lv `?CEI`) | `13G Q(A)ID` (25, lv `?CEI`) | 0.0% | - | - |
| 10 | MikeThelen | Early (55) | `?ACEEIO` | `15E COA(T)I` (7, lv `?EE`) | `15B ACOEmE(T)I` (60) | 14.7% | Large | - |
| 12 | MikeThelen | Middle (46) | `?AAAEET` | `L4 EAT` (19, lv `?AAE`) | `L4 EAT` (19, lv `?AAE`) | 0.0% | - | - |
| 14 | MikeThelen | Middle (41) | `?AAEILO` | `3F AEOLIAn` (61) | `A5 OLEArIA` (73) | 8.2% | Large | 11:58 |
| 16 | MikeThelen | Middle (34) | `AABENOU` | `H1 AE(O)N` (15, lv `ABOU`) | `2F BONA` (28, lv `AEU`) | 12.5% | Large | - |
| 18 | MikeThelen | Middle (29) | `?ABEJOU` | `J6 JO` (53, lv `?ABEU`) | `2C BOUJE(E)` (58, lv `?A`) | 4.1% | Medium | 8:25 |
| 20 | MikeThelen | Middle (25) | `?ABEHUW` | `2J HA` (28, lv `?BEUW`) | `13A HAW` (28, lv `?BEU`) | 6.8% | Medium | - |
| 22 | MikeThelen | Middle (23) | `?BEEUWX` | `13B EX` (36, lv `?BEUW`) | `13A WEX` (44, lv `?BEU`) | 3.2% | Medium | - |
| 24 | MikeThelen | Middle (17) | `?BENSUW` | `B13 (E)W` (20) | `14A (A)W` (20, lv `?BENSU`) | 0.0% | - | 3:56 |
| 26 | MikeThelen | Middle (12) | `?BENSUY` | `M12 YE` (23, lv `?BNSU`) | `M7 BUNgEYS` (93) | 0.3% | Medium | ⏱️ 2:43 |
| 28 | MikeThelen | EarlyPE (6) | `?BGNRSU` | `1K BURGS` (32, lv `?N`) | `1K BURGS` (32, lv `?N`) | 0.0% | - | - |
| 30 | MikeThelen | Endgame (0) | `?DGNOTV` | `14K DONG` (18) | `F6 Ve(R)T` (21) | 0.0% | - | - |
| 32 | MikeThelen | Endgame (0) | `?TV` | `H7 V(E)T` (6) | `F6 Ve(R)T` (21) | +10 pts | Medium | - |
| 34 | MikeThelen | Endgame (0) | `?` | `6J (JET)e` (10) | `12H (T)h(ICKY)` (15) | +5 pts | Small | - |

---

## High-Level Summary

MikeThelen secured a 414-338 victory over Pamina Deutsch in CSW24. Engine metrics indicate an estimated ELO of 1287 with a mistake index of 7.10, featuring 3 small, 5 medium, and 4 large mistakes across 17 turns. Despite the win, multiple heavy equity losses highlight significant inaccuracies in tile management and board execution.

## Key Mistake Patterns & Top Takeaways

1. Prioritize exchanging stagnant power tiles or awkward high-consonant duplicates early rather than dumping them for low scores, as seen on turn 2.
2. Calculate bingo extensions thoroughly in the midgame to avoid dumping flexible racks for minimal points, such as missing the 73-point play on turn 14.
3. Monitor the clock actively to prevent panic-driven low-scoring plays in the pre-endgame, maintaining focus on spread preservation and maximum out-plays.

## Clock & Time-Trouble Review

Clock tracking shows typical time allocation through the midgame, but time trouble emerged by turn 26 with 2:43 remaining. The resulting pressure contributed to an inaccurate low-scoring out-play rather than maximizing available spread.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`?BCCDEJ` — Large (13.6%, -31.0 eq)):** Played `(exch BCCJ)` (0) vs. Optimal `8A BED(WARMER)` (51). Exchanging BCCJ is correct given the awkward duplicate Cs and low-scoring alternative leaves, though the engine preferred WARMER.
- **Turn 4 (`?DEEEEE` — Small (1.9%, -4.5 eq)):** Played `10B DEE` (19) vs. Optimal `9G EE` (10). Playing DEE for 19 points sheds minor weight from a heavily duplicated E rack, keeping the blank.
- **Turn 6 (`?CEEEIY` — Small (2.5%, -5.7 eq) | Clock: 20:56):** Played `12C EYE` (40) vs. Optimal `H1 EYEpIEC(E)` (86). EYE scores 40 points, but missing the higher-scoring hook EYEpIEC(E) costs equity in the early phase.
- **Turn 8 (`?CDEIIQ` — Optimal):** Played `13G Q(A)ID` (25) vs. Optimal `13G Q(A)ID` (25). Playing QID using the blank manages the Q effectively without wasting power tiles.
- **Turn 10 (`?ACEEIO` — Large (14.7%, -28.5 eq)):** Played `15E COA(T)I` (7) vs. Optimal `15B ACOEmE(T)I` (60). Dropping COATI for 7 points misses a much larger scoring and board-control opportunity at 15B.
- **Turn 12 (`?AAAEET` — Optimal):** Played `L4 EAT` (19) vs. Optimal `L4 EAT` (19). EAT is a standard low-impact scoring move that preserves the blank and balanced vowel distribution.
- **Turn 14 (`?AAEILO` — Large (8.2%, -14.5 eq) | Clock: 11:58):** Played `3F AEOLIAn` (61) vs. Optimal `A5 OLEArIA` (73). Playing AEOLIAn for 61 points scores reasonably, but misses the optimal 73-point OLEArIA bingo.
- **Turn 16 (`AABENOU` — Large (12.5%, -20.2 eq)):** Played `H1 AE(O)N` (15) vs. Optimal `2F BONA` (28). AEN on H1 scores only 15 points, failing to capitalize on better anagram and scoring options like BONA.
- **Turn 18 (`?ABEJOU` — Medium (4.1%, -9.6 eq) | Clock: 8:25):** Played `J6 JO` (53) vs. Optimal `2C BOUJE(E)` (58). JO scores 53 points efficiently, though BOUJEE offered superior board development and point equity.
- **Turn 20 (`?ABEHUW` — Medium (6.8%, -14.5 eq)):** Played `2J HA` (28) vs. Optimal `13A HAW` (28). HA scores 28 points, matching the top score while holding onto useful scoring flexibility.
- **Turn 22 (`?BEEUWX` — Medium (3.2%, -28.4 eq)):** Played `13B EX` (36) vs. Optimal `13A WEX` (44). EX scores 36 points, but WEX at 13A provides a stronger score and board utilization.
- **Turn 24 (`?BENSUW` — Optimal | Clock: 3:56):** Played `B13 (E)W` (20) vs. Optimal `14A (A)W` (20). EW plays accurately for 20 points, matching the optimal line while retaining the blank.
- **Turn 26 (`?BENSUY` — Medium (0.3%, -25.4 eq) | Clock: 2:43 (Time Trouble)):** Played `M12 YE` (23) vs. Optimal `M7 BUNgEYS` (93). YE scores 23 points under time trouble, missing a massive 93-point bingo with BUNgEYS that would have secured the spread.
- **Turn 28 (`?BGNRSU` — Optimal):** Played `1K BURGS` (32) vs. Optimal `1K BURGS` (32). BURGS is the optimal 32-point play, tightly locking down the board in the pre-endgame.
- **Turn 30 (`?DGNOTV` — Optimal):** Played `14K DONG` (18) vs. Optimal `F6 Ve(R)T` (21). DONG plays out 18 points accurately as the board enters the strict endgame phase.
- **Turn 32 (`?TV` — Medium (+10 pts)):** Played `H7 V(E)T` (6) vs. Optimal `F6 Ve(R)T` (21). VT scores 6 points, missing a slightly higher-yielding defensive placement.
- **Turn 34 (`?` — Small (+5 pts)):** Played `6J (JET)e` (10) vs. Optimal `12H (T)h(ICKY)` (15). Closing out with (JET)e for 10 points secures the win, though minor point maximization was left on the table.
