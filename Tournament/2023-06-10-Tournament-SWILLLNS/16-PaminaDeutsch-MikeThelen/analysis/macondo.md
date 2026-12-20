# Scrabble Game Analysis: Pamina Deutsch vs. Mike Thelen

- **Final Score:** Pamina Deutsch 338 – Mike Thelen 414
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 17 | 7 | 2.7% | 4/4/2 | 4.80 | 1575 | 2 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (80) | `?BCCDEJ` | `(exch BCCJ)` (0, lv `?DE`) | `8A BED(WARMER)` (51, lv `?CCJ`) | 10.6% | Large | - |
| 2 | MikeThelen | Early (77) | `?DEEEEE` | `10B DEE` (19, lv `?EEE`) | `10B DEE` (19, lv `?EEE`) | 0.0% | - | - |
| 3 | MikeThelen | Early (70) | `?CEEEIY` | `12C EYE` (40, lv `?CEI`) | `H1 EYEpIEC(E)` (86) | 5.7% | Medium | 20:56 |
| 4 | MikeThelen | Early (62) | `?CDEIIQ` | `13G Q(A)ID` (25, lv `?CEI`) | `13G Q(A)ID` (25, lv `?CEI`) | 0.0% | - | - |
| 5 | MikeThelen | Early (55) | `?ACEEIO` | `15E COA(T)I` (7, lv `?EE`) | `14E COI(R)` (19, lv `?AEE`) | 6.3% | Medium | - |
| 6 | MikeThelen | Middle (46) | `?AAAEET` | `L4 EAT` (19, lv `?AAE`) | `L4 AA` (15, lv `?AEET`) | 0.8% | Small | - |
| 7 | MikeThelen | Middle (41) | `?AAEILO` | `3F AEOLIAn` (61) | `3F AEOLIAn` (61) | 0.0% | - | 11:58 |
| 8 | MikeThelen | Middle (34) | `AABENOU` | `H1 AE(O)N` (15, lv `ABOU`) | `2F BANE` (28, lv `AOU`) | 8.4% | Large | - |
| 9 | MikeThelen | Middle (29) | `?ABEJOU` | `J6 JO` (53, lv `?ABEU`) | `J6 JO` (53, lv `?ABEU`) | 0.0% | - | 8:25 |
| 10 | MikeThelen | Middle (25) | `?ABEHUW` | `2J HA` (28, lv `?BEUW`) | `4D HUB` (24, lv `?AEW`) | 3.7% | Medium | - |
| 11 | MikeThelen | Middle (23) | `?BEEUWX` | `13B EX` (36, lv `?BEUW`) | `4D WEB` (24, lv `?EUX`) | 1.4% | Small | - |
| 12 | MikeThelen | Middle (17) | `?BENSUW` | `B13 (E)W` (20) | `14A (A)W` (20, lv `?BENSU`) | 0.0% | - | 3:56 |
| 13 | MikeThelen | Middle (12) | `?BENSUY` | `M12 YE` (23, lv `?BNSU`) | `F2 (FAN)NY` (19, lv `?BESU`) | 0.2% | Small | ⏱️ 2:43 |
| 14 | MikeThelen | EarlyPE (6) | `?BGNRSU` | `1K BURGS` (32, lv `?N`) | `1K BRUNG` (32, lv `?S`) | 0.0% | - | - |
| 15 | MikeThelen | Endgame (0) | `?DGNOTV` | `14K DONG` (18) | `14K DONG` (18) | 0.0% | - | - |
| 16 | MikeThelen | Endgame (0) | `?TV` | `H7 V(E)T` (6) | `O13 TaV` (21) | +14 pts | Medium | - |
| 17 | MikeThelen | Endgame (0) | `?` | `6J (JET)e` (10) | `5K (ZA)g` (11) | +1 pts | Small | - |

---

## High-Level Summary

Mike Thelen defeated Pamina Deutsch 414-338 in a 17-turn match using the NWL23 lexicon. The engine evaluation recorded an estimated ELO of 1575 with a mistake index of 4.8, comprising four small mistakes, four medium mistakes, and two large mistakes. Despite several costly inaccuracies throughout the middle game, the player maintained winning equity through favorable board control and endgame positioning.

## Key Mistake Patterns & Top Takeaways

1. Avoid unnecessary exchanges of power tiles and balanced racks, such as dumping BCCJ on turn 1 instead of playing WARMER for 51 points.
2. Pay closer attention to defensive board geometry to prevent opponents from accessing heavy scoring lanes, as seen on turn 8.
3. Monitor clock usage during the pre-endgame phase to avoid unforced tactical errors under time pressure.

## Clock & Time-Trouble Review

Clock data indicates time trouble was entered around turn 13 with 2:43 remaining, leading to a minor inaccuracy on that turn. Earlier turns featured heavy time expenditure, notably 538 seconds spent prior to turn 7.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`?BCCDEJ` — Large (10.6%, -23.8 eq)):** Played `(exch BCCJ)` (0) vs. Optimal `8A BED(WARMER)` (51). Exchanging BCCJ is a large mistake that discards a prime bingo starter rack; 8A BED(WARMER) was optimal for 51 points.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>8A BED(WARMER)</code> (51) | Rack: <code>?BCCDEJ</code></summary>

  ![Turn 1 Board: 8A BED(WARMER)](../boards/turn-01-8A-BEDWARMER.svg)

  </details>

- **Turn 2 (`?DEEEEE` — Optimal):** Played `10B DEE` (19) vs. Optimal `10B DEE` (19). Playing 10B DEE is optimal, preserving the blank while shedding excess vowels.
- **Turn 3 (`?CEEEIY` — Medium (5.7%, -11.4 eq) | Clock: 20:56):** Played `12C EYE` (40) vs. Optimal `H1 EYEpIEC(E)` (86). Playing 12C EYE for 40 points is a medium mistake; H1 EYEpIEC(E) was available for 86 points.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>H1 EYEpIEC(E)</code> (86) | Rack: <code>?CEEEIY</code></summary>

  ![Turn 3 Board: H1 EYEpIEC(E)](../boards/turn-03-H1-EYEpIECE.svg)

  </details>

- **Turn 4 (`?CDEIIQ` — Optimal):** Played `13G Q(A)ID` (25) vs. Optimal `13G Q(A)ID` (25). Playing 13G Q(A)ID correctly dumps the Q while retaining a playable leave.
- **Turn 5 (`?ACEEIO` — Medium (6.3%, -11.3 eq)):** Played `15E COA(T)I` (7) vs. Optimal `14E COI(R)` (19). Playing 15E COA(T)I for 7 points is a medium mistake, missing 14E COI(R) for 19.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>14E COI(R)</code> (19) | Rack: <code>?ACEEIO</code></summary>

  ![Turn 5 Board: 14E COI(R)](../boards/turn-05-14E-COIR.svg)

  </details>

- **Turn 6 (`?AAAEET` — Small (0.8%, -1.5 eq)):** Played `L4 EAT` (19) vs. Optimal `L4 AA` (15). Playing L4 EAT is a small mistake that slightly mistunes the vowel balance compared to playing L4 AA.
- **Turn 7 (`?AAEILO` — Optimal | Clock: 11:58):** Played `3F AEOLIAn` (61) vs. Optimal `3F AEOLIAn` (61). Playing 3F AEOLIAn for 61 points is optimal and fully utilizes the blank.
- **Turn 8 (`AABENOU` — Large (8.4%, -13.4 eq)):** Played `H1 AE(O)N` (15) vs. Optimal `2F BANE` (28). Playing H1 AE(O)N is a large mistake, failing to contest the board properly while 2F BANE scored 28.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>2F BANE</code> (28) | Rack: <code>AABENOU</code></summary>

  ![Turn 8 Board: 2F BANE](../boards/turn-08-2F-BANE.svg)

  </details>

- **Turn 9 (`?ABEJOU` — Optimal | Clock: 8:25):** Played `J6 JO` (53) vs. Optimal `J6 JO` (53). Playing J6 JO for 53 points is optimal, capitalizing on the scoring opportunity.
- **Turn 10 (`?ABEHUW` — Medium (3.7%, -11.2 eq)):** Played `2J HA` (28) vs. Optimal `4D HUB` (24). Playing 2J HA for 28 points is a medium mistake; 4D HUB was preferred by the engine.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>4D HUB</code> (24) | Rack: <code>?ABEHUW</code></summary>

  ![Turn 10 Board: 4D HUB](../boards/turn-10-4D-HUB.svg)

  </details>

- **Turn 11 (`?BEEUWX` — Small (1.4%, -17.6 eq)):** Played `13B EX` (36) vs. Optimal `4D WEB` (24). Playing 13B EX for 36 points is a small mistake, whereas 4D WEB was cleaner.
- **Turn 12 (`?BENSUW` — Optimal | Clock: 3:56):** Played `B13 (E)W` (20) vs. Optimal `14A (A)W` (20). Playing B13 (E)W matches the equity of the optimal 14A (A)W.
- **Turn 13 (`?BENSUY` — Small (0.2%, -10.5 eq) | Clock: 2:43 (Time Trouble)):** Played `M12 YE` (23) vs. Optimal `F2 (FAN)NY` (19). Playing M12 YE is a small mistake made in time trouble, leaving better options like F2 (FAN)NY.
- **Turn 14 (`?BGNRSU` — Optimal):** Played `1K BURGS` (32) vs. Optimal `1K BRUNG` (32). Playing 1K BURGS is nearly identical in equity to the optimal 1K BRUNG.
- **Turn 15 (`?DGNOTV` — Optimal):** Played `14K DONG` (18) vs. Optimal `14K DONG` (18). Playing 14K DONG is optimal as the board transitions into the endgame.
- **Turn 16 (`?TV` — Medium (+14 pts)):** Played `H7 V(E)T` (6) vs. Optimal `O13 TaV` (21). Playing H7 V(E)T is a medium endgame mistake that loses spread compared to O13 TaV.

  <details>
  <summary>Board on Turn 16 — Optimal: <code>O13 TaV</code> (21) | Rack: <code>?TV</code></summary>

  ![Turn 16 Board: O13 TaV](../boards/turn-16-O13-TaV.svg)

  </details>

- **Turn 17 (`?` — Small (+1 pts)):** Played `6J (JET)e` (10) vs. Optimal `5K (ZA)g` (11). Playing 6J (JET)e is a small endgame inaccuracy, while 5K (ZA)g was optimal.
