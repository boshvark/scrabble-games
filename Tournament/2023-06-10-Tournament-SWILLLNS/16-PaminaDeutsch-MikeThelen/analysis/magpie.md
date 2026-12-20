# Scrabble Game Analysis: Pamina Deutsch vs. Mike Thelen

- **Final Score:** Pamina Deutsch 338 – Mike Thelen 414
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 17 | 7 | 2.0% | 3/2/2 | 3.60 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (80) | `?BCCDEJ` | `(exch BCCJ)` (0) | `8A BED(WARMER)` (51, lv `?CCJ`) | 11.8% | Large | - |
| 2 | MikeThelen | Early (77) | `?DEEEEE` | `10B DEE` (19, lv `?EEE`) | `(exch EEEE)` (0, lv `?DE`) | 0.0% | None | - |
| 3 | MikeThelen | Early (70) | `?CEEEIY` | `12C EYE` (40, lv `?CEI`) | `H1 EYEpIEC(E)` (86) | 2.2% | Small | 20:56 |
| 4 | MikeThelen | Early (62) | `?CDEIIQ` | `13G Q(A)ID` (25, lv `?CEI`) | `13G Q(A)ID` (25, lv `?CEI`) | 0.0% | - | - |
| 5 | MikeThelen | Early (55) | `?ACEEIO` | `15E COA(T)I` (7) | `14E COI(R)` (19, lv `?AEE`) | 5.9% | Medium | - |
| 6 | MikeThelen | Middle (46) | `?AAAEET` | `L4 EAT` (19, lv `?AAE`) | `L4 AA` (15, lv `?AEET`) | 1.7% | Small | - |
| 7 | MikeThelen | Middle (41) | `?AAEILO` | `3F AEOLIAn` (61) | `3F AEOLIAn` (61) | 0.0% | - | 11:58 |
| 8 | MikeThelen | Middle (34) | `AABENOU` | `H1 AE(O)N` (15) | `2F BANE` (28, lv `AOU`) | 7.5% | Large | - |
| 9 | MikeThelen | Middle (29) | `?ABEJOU` | `J6 JO` (53, lv `?ABEU`) | `J6 JO` (53, lv `?ABEU`) | 0.0% | - | 8:25 |
| 10 | MikeThelen | Middle (25) | `?ABEHUW` | `2J HA` (28) | `4D HUB` (24, lv `?AEW`) | 3.3% | Medium | - |
| 11 | MikeThelen | Middle (23) | `?BEEUWX` | `13B EX` (36) | `1K BEaUX` (47, lv `EW`) | 0.9% | Small | - |
| 12 | MikeThelen | Middle (17) | `?BENSUW` | `B13 (E)W` (20, lv `?BENSU`) | `14A (A)W` (20, lv `?BENSU`) | 0.0% | - | 3:56 |
| 13 | MikeThelen | Middle (12) | `?BENSUY` | `M12 YE` (23) | `F2 (FAN)NY` (19, lv `?BESU`) | 0.0% | - | ⏱️ 2:43 |
| 14 | MikeThelen | EarlyPE (6) | `?BGNRSU` | `1K BURGS` (32, lv `?N`) | `1K BURGS` (32, lv `?N`) | 0.0% | - | - |
| 15 | MikeThelen | Endgame (0) | `?DGNOTV` | `14K DONG` (18, lv `?TV`) | `14K DONG` (18, lv `?TV`) | 0.0% | - | - |
| 16 | MikeThelen | Endgame (0) | `?TV` | `H7 V(E)T` (6, lv `?`) | `O13 VaT` (21) | +14 pts | None | - |
| 17 | MikeThelen | Endgame (0) | `?` | `6J (JET)e` (10) | `5K (ZA)g` (11) | +1 pts | None | - |

---

## High-Level Summary

MikeThelen defeated Pamina Deutsch 414-338 in a game featuring a mistake index of 3.6 across 17 turns. Despite accurate endgame execution, the performance contained multiple medium and large inaccuracies. Opening-rack handling and mid-game tile choices created unnecessary equity swings before securing the win.

## Key Mistake Patterns & Top Takeaways

1. Avoid heavy exchanges like (exch BCCJ) on turn one when strong scoring and setup plays like 8A BEDWARMER are available to utilize power tiles effectively.
2. Prioritize board control and rack leave quality over minor scoring, as seen on turn 8 where playing H1 AEN sacrificed crucial equity compared to 2F BANE.
3. Manage clock reserves more evenly to prevent time trouble late in the middle game, ensuring optimal candidate evaluation under pressure.

## Clock & Time-Trouble Review

Clock management showed heavy consumption early, dropping into time trouble (under 3:00) by turn 13 with 2:43 remaining. Time pressure around turn 13 did not result in immediate blunders due to a forced optimal exchange or simple placement, but earlier turns required substantial think time.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`?BCCDEJ` — Large (11.8%)):** Played `(exch BCCJ)` (0) vs. Optimal `8A BED(WARMER)` (51). Exchanging BCCJ on the opening turn dumps heavy consonants and the C-pair while holding a blank, missing BEDWARMER at 8A for 51 points.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>8A BED(WARMER)</code> (51) | Rack: <code>?BCCDEJ</code></summary>

  ![Turn 1 Board: 8A BED(WARMER)](../boards/turn-01-8A-BEDWARMER.svg)

  </details>

- **Turn 2 (`?DEEEEE` — Suboptimal (0.0%, +0.6 eq)):** Played `10B DEE` (19) vs. Optimal `(exch EEEE)` (0). Playing 10B DEE offloads surplus E tiles for 19 points while preserving the blank, avoiding an unnecessary full E-rack exchange.
- **Turn 3 (`?CEEEIY` — Small (2.2%, -5.5 eq) | Clock: 20:56):** Played `12C EYE` (40) vs. Optimal `H1 EYEpIEC(E)` (86). Dropping 12C EYE for 40 points scores decently, though H1 EYEPLECE yields a much larger 86-point return with an empty leave.
- **Turn 4 (`?CDEIIQ` — Optimal):** Played `13G Q(A)ID` (25) vs. Optimal `13G Q(A)ID` (25). The optimal Q-play 13G QAID correctly develops the board while retaining the blank and a flexible C-I combination.
- **Turn 5 (`?ACEEIO` — Medium (5.9%)):** Played `15E COA(T)I` (7) vs. Optimal `14E COI(R)` (19). Playing 15E COATI for a meager 7 points is a medium mistake that surrenders board tempo compared to 14E COIR.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>14E COI(R)</code> (19) | Rack: <code>?ACEEIO</code></summary>

  ![Turn 5 Board: 14E COI(R)](../boards/turn-05-14E-COIR.svg)

  </details>

- **Turn 6 (`?AAAEET` — Small (1.7%, -3.5 eq)):** Played `L4 EAT` (19) vs. Optimal `L4 AA` (15). L4 EAT scores 19 points and maintains a balanced vowel distribution, capturing a small equity gain over stagnant AA placements.
- **Turn 7 (`?AAEILO` — Optimal | Clock: 11:58):** Played `3F AEOLIAn` (61) vs. Optimal `3F AEOLIAn` (61). The bingo 3F AEOLIAN executes flawlessly for 61 points, clearing the entire rack and stabilizing the score.
- **Turn 8 (`AABENOU` — Large (7.5%)):** Played `H1 AE(O)N` (15) vs. Optimal `2F BANE` (28). Dropping H1 AEN for 15 points is a large equity error that discards strong developmental options like 2F BANE.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>2F BANE</code> (28) | Rack: <code>AABENOU</code></summary>

  ![Turn 8 Board: 2F BANE](../boards/turn-08-2F-BANE.svg)

  </details>

- **Turn 9 (`?ABEJOU` — Optimal | Clock: 8:25):** Played `J6 JO` (53) vs. Optimal `J6 JO` (53). J6 JO scores 53 points efficiently, leveraging the J tile into a scoring slot while retaining the blank and core vowel-consonant balance.
- **Turn 10 (`?ABEHUW` — Medium (3.3%)):** Played `2J HA` (28) vs. Optimal `4D HUB` (24). The 28-point placement 2J HA secures a solid score, though 4D HUB was preferred by the engine for better overall rack leave equity.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>4D HUB</code> (24) | Rack: <code>?ABEHUW</code></summary>

  ![Turn 10 Board: 4D HUB](../boards/turn-10-4D-HUB.svg)

  </details>

- **Turn 11 (`?BEEUWX` — Small (0.9%)):** Played `13B EX` (36) vs. Optimal `1K BEaUX` (47). 13B EX scores 36 points using the X effectively, though 1K BEAUX offered a stronger 47-point alternative.
- **Turn 12 (`?BENSUW` — Optimal | Clock: 3:56):** Played `B13 (E)W` (20) vs. Optimal `14A (A)W` (20). B13 EW matches the top engine evaluation, securing 20 points while keeping a clean BENSU leave for pre-endgame transition.
- **Turn 13 (`?BENSUY` — Optimal | Clock: 2:43 (Time Trouble)):** Played `M12 YE` (23) vs. Optimal `F2 (FAN)NY` (19). Playing M12 YE for 23 points navigates time trouble cleanly while maintaining a strong pre-endgame leave.
- **Turn 14 (`?BGNRSU` — Optimal):** Played `1K BURGS` (32) vs. Optimal `1K BURGS` (32). 1K BURGS plays out the optimal pre-endgame bingo for 32 points, leaving only the blank.
- **Turn 15 (`?DGNOTV` — Optimal):** Played `14K DONG` (18) vs. Optimal `14K DONG` (18). 14K DONG executes the precise endgame scoring play for 18 points, retaining the T and V.
- **Turn 16 (`?TV` — Suboptimal (+14 pts, -14.0 eq)):** Played `H7 V(E)T` (6) vs. Optimal `O13 VaT` (21). H7 VT scores 6 points in the endgame, holding onto the blank for a minor conversion.
- **Turn 17 (`?` — Suboptimal (+1 pts, -1.0 eq)):** Played `6J (JET)e` (10) vs. Optimal `5K (ZA)g` (11). Closing the game with 6J JETe for 10 points secures the final board position accurately.
