# Scrabble Game Analysis: Barb Floyd vs. Mike Thelen

- **Final Score:** Barb Floyd 361 – Mike Thelen 495
- **Lexicon:** `CSW24`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 8 | 1.2% | 1/2/1 | 2.20 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| 1 | MikeThelen | Early (83) | `AABEEIO` | `J5 OBIA` (25, lv `AEE`) | `J5 OBIA` (25, lv `AEE`) | 0.0% | - |
| 2 | MikeThelen | Early (75) | `ACEENRW` | `K5 WEN` (28, lv `ACER`) | `K3 REWAN` (32, lv `CE`) | 0.5% | None |
| 3 | MikeThelen | Early (69) | `ACEIRRV` | `3I CRAVE` (33, lv `IR`) | `3I CRAVE` (33, lv `IR`) | 0.0% | - |
| 4 | MikeThelen | Early (61) | `IINORSU` | `L10 NOIR` (16, lv `ISU`) | `N2 UNI` (17, lv `IORS`) | 1.6% | Small |
| 5 | MikeThelen | Early (55) | `DEEIPSU` | `F6 UP` (16, lv `DEEIS`) | `N1 UPSIDE` (33, lv `E`) | 3.0% | Medium |
| 6 | MikeThelen | Early (50) | `ADEEIRS` | `14F DEARIES` (69) | `N3 DEARIES` (72) | 7.1% | Large |
| 7 | MikeThelen | Middle (40) | `?ENNNTT` | `10E TENT` (12, lv `?NN`) | `N1 TENT` (19, lv `?NN`) | 3.0% | Medium |
| 8 | MikeThelen | Middle (33) | `?EMNNTU` | `A2 UNMEaNT` (95) | `A2 UNMEaNT` (95) | 0.0% | - |
| 9 | MikeThelen | Middle (24) | `EGRSTUY` | `B2 GUY` (29, lv `ERST`) | `B2 GUY` (29, lv `ERST`) | 0.0% | - |
| 10 | MikeThelen | Middle (16) | `AENORST` | `N2 TREASON` (79) | `D8 ROS(I)NATE` (75) | 0.0% | - |
| 11 | MikeThelen | EarlyPE (5) | `DFJLORW` | `8L FO(N)D` (36) | `C11 (P)ROW` (18, lv `DFJL`) | 0.0% | - |
| 12 | MikeThelen | Endgame (0) | `IJLORRW` | `7M J(O)` (34, lv `ILORRW`) | `7M J(O)` (34, lv `ILORRW`) | 0.0% | - |
| 13 | MikeThelen | Endgame (0) | `ILORRW` | `13E LOW(E)` (23, lv `IRR`) | `13E LOW(E)` (23, lv `IRR`) | 0.0% | - |

---

## High-Level Summary

MikeThelen defeated Barb Floyd 495 to 361 in a CSW24 match with an overall mistake index of 2.2 across 13 turns. The player recorded one large mistake and two medium mistakes, offset by strong mid-game conversions and correct endgame tracking. Accuracy remained high outside of a few tactical positioning lapses in the early and middle phases.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal bingo placements on structural board squares over lower-scoring variations to maximize equity and maintain board control.
2. Evaluate scoring versus rack leave dynamics accurately when balancing leaves with blank tiles in the pre-endgame.
3. Maintain disciplined tempo management when navigating complex board geometries in the mid-game to avoid medium-to-large valuation swings.

## Clock & Time-Trouble Review

No clock times or timestamps were recorded in the dataset for this game, so time management efficiency cannot be directly evaluated.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AABEEIO` — Optimal):** Played `J5 OBIA` (25) vs. Optimal `J5 OBIA` (25). Played J5 OBIA for 25 points, matching the optimal move and retaining an AEE leave to balance the early vowels.
- **Turn 2 (`ACEENRW` — Suboptimal (0.5%, -1.0 eq)):** Played `K5 WEN` (28) vs. Optimal `K3 REWAN` (32). Played K5 WEN for 28 points, slightly trailing the optimal K3 REWAN equity by retaining ACER instead of a tighter CE leave.
- **Turn 3 (`ACEIRRV` — Optimal):** Played `3I CRAVE` (33) vs. Optimal `3I CRAVE` (33). Played 3I CRAVE for 33 points, executing the top-engine line and keeping an IR leave.
- **Turn 4 (`IINORSU` — Small (1.6%, -2.6 eq)):** Played `L10 NOIR` (16) vs. Optimal `N2 UNI` (17). Played L10 NOIR for 16 points, incurring a small mistake by missing the N2 UNI alternative that better managed the ISU leave.
- **Turn 5 (`DEEIPSU` — Medium (3.0%, -6.2 eq)):** Played `F6 UP` (16) vs. Optimal `N1 UPSIDE` (33). Played F6 UP for 16 points, a medium mistake that missed the higher-scoring N1 UPSIDE line which offered superior board integration.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>N1 UPSIDE</code> (33) | Rack: <code>DEEIPSU</code></summary>

  ![Turn 5 Board: N1 UPSIDE](../boards/turn-05-N1-UPSIDE.svg)

  </details>

- **Turn 6 (`ADEEIRS` — Large (7.1%, -14.8 eq)):** Played `14F DEARIES` (69) vs. Optimal `N3 DEARIES` (72). Played 14F DEARIES for 69 points, registering a large mistake by failing to play N3 DEARIES for 72 points and a cleaner empty leave.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>N3 DEARIES</code> (72) | Rack: <code>ADEEIRS</code></summary>

  ![Turn 6 Board: N3 DEARIES](../boards/turn-06-N3-DEARIES.svg)

  </details>

- **Turn 7 (`?ENNNTT` — Medium (3.0%, -7.0 eq)):** Played `10E TENT` (12) vs. Optimal `N1 TENT` (19). Played 10E TENT for 12 points, a medium mistake that missed the N1 TENT optimal placement for 19 points while preserving the ?NN leave.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>N1 TENT</code> (19) | Rack: <code>?ENNNTT</code></summary>

  ![Turn 7 Board: N1 TENT](../boards/turn-07-N1-TENT.svg)

  </details>

- **Turn 8 (`?EMNNTU` — Optimal):** Played `A2 UNMEaNT` (95) vs. Optimal `A2 UNMEaNT` (95). Played A2 UNMEaNT for 95 points, executing the optimal bingo cleanly and clearing the rack.
- **Turn 9 (`EGRSTUY` — Optimal):** Played `B2 GUY` (29) vs. Optimal `B2 GUY` (29). Played B2 GUY for 29 points, matching the optimal candidate and keeping ERST.
- **Turn 10 (`AENORST` — Optimal):** Played `N2 TREASON` (79) vs. Optimal `D8 ROS(I)NATE` (75). Played N2 TREASON for 79 points, securing the board advantage with an optimal-tier play.
- **Turn 11 (`DFJLORW` — Optimal):** Played `8L FO(N)D` (36) vs. Optimal `C11 (P)ROW` (18). Played 8L FO(N)D for 36 points, navigating the early pre-endgame with a solid scoring play.
- **Turn 12 (`IJLORRW` — Optimal):** Played `7M J(O)` (34) vs. Optimal `7M J(O)` (34). Played 7M J(O) for 34 points in the endgame, matching the exact optimal continuation.
- **Turn 13 (`ILORRW` — Optimal):** Played `13E LOW(E)` (23) vs. Optimal `13E LOW(E)` (23). Played 13E LOW(E) for 23 points, correctly closing out the final moves of the endgame.
