# Scrabble Game Analysis: Barb Floyd vs. Mike Thelen

- **Final Score:** Barb Floyd 361 – Mike Thelen 495
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v1.0.2-10-gdefa396b`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 8 | 1.0% | 4/1/0 | 1.30 | 2083 | 3 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| 1 | MikeThelen | Early (83) | `AABEEIO` | `J5 OBIA` (25, lv `AEE`) | `J5 OBIA` (25, lv `AEE`) | 0.0% | - |
| 2 | MikeThelen | Early (75) | `ACEENRW` | `K5 WEN` (28, lv `ACER`) | `K5 WEN` (28, lv `ACER`) | 0.0% | - |
| 3 | MikeThelen | Early (69) | `ACEIRRV` | `3I CRAVE` (33, lv `IR`) | `3I CRAVE` (33, lv `IR`) | 0.0% | - |
| 4 | MikeThelen | Early (61) | `IINORSU` | `L10 NOIR` (16, lv `ISU`) | `N2 UNI` (17, lv `IORS`) | 1.7% | Small |
| 5 | MikeThelen | Early (55) | `DEEIPSU` | `F6 UP` (16, lv `DEEIS`) | `N2 PSEUD` (35, lv `EI`) | 1.2% | Small |
| 6 | MikeThelen | Early (50) | `ADEEIRS` | `14F DEARIES` (69) | `N3 READIES` (73) | 5.5% | Medium |
| 7 | MikeThelen | Middle (40) | `?ENNNTT` | `10E TENT` (12, lv `?NN`) | `N3 NETT` (17, lv `?NN`) | 2.0% | Small |
| 8 | MikeThelen | Middle (33) | `?EMNNTU` | `A2 UNMEaNT` (95) | `A2 UNMEaNT` (95) | 0.0% | - |
| 9 | MikeThelen | Middle (24) | `EGRSTUY` | `B2 GUY` (29, lv `ERST`) | `B2 GUY` (29, lv `ERST`) | 0.0% | - |
| 10 | MikeThelen | Middle (16) | `AENORST` | `N2 TREASON` (79) | `N2 TREASON` (79) | 0.0% | - |
| 11 | MikeThelen | EarlyPE (5) | `DFJLORW` | `8L FO(N)D` (36, lv `JLRW`) | `O7 WOF` (38, lv `DJLR`) | +1 pts | Small |
| 12 | MikeThelen | Endgame (0) | `IJLORRW` | `7M J(O)` (34) | `7M J(O)` (34) | 0.0% | - |
| 13 | MikeThelen | Endgame (0) | `ILORRW` | `13E LOW(E)` (23) | `13E LOW(E)` (23) | 0.0% | - |

---

## High-Level Summary

MikeThelen defeated Barb Floyd 495 to 361 with an estimated ELO of 2083 and a mistake index of 1.3. The player maintained solid control throughout the game, registering four small mistakes and one medium mistake. The outcome was secured through effective bingo conversions and clean endgame technique.

## Key Mistake Patterns & Top Takeaways

1. Prioritize top-equity bingo placements over partial containment when holding full anagrams, as seen on turn 6 where playing READIES over DEARIES was missed.
2. Manage awkward consonant/vowel distributions by tracking bag density and avoiding low-scoring defensive drops that sacrifice board presence.
3. Execute endgame tile-out sequences precisely by utilizing high-scoring terminal plays like J(O) and LOW(E) to clear heavy power tiles.

## Clock & Time-Trouble Review

No clock times or remaining time stamps were recorded in the match data, precluding any specific analysis of time management or time-pressure errors.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AABEEIO` — Optimal):** Played `J5 OBIA` (25) vs. Optimal `J5 OBIA` (25). Played J5 OBIA for 25 points, retaining AEE to maintain flexibility on a neutral opening board.
- **Turn 2 (`ACEENRW` — Optimal):** Played `K5 WEN` (28) vs. Optimal `K5 WEN` (28). Played K5 WEN for 28 points, keeping ACER for a balanced mix of vowels and common consonants.
- **Turn 3 (`ACEIRRV` — Optimal):** Played `3I CRAVE` (33) vs. Optimal `3I CRAVE` (33). Played 3I CRAVE for 33 points, dumping heavy surplus to leave IR.
- **Turn 4 (`IINORSU` — Small (1.7%, -3.4 eq)):** Played `L10 NOIR` (16) vs. Optimal `N2 UNI` (17). Played L10 NOIR for 16 points, making a small mistake by missing N2 UNI for 17 points and a better leave.
- **Turn 5 (`DEEIPSU` — Small (1.2%, -2.1 eq)):** Played `F6 UP` (16) vs. Optimal `N2 PSEUD` (35). Played F6 UP for 16 points, committing a small mistake by failing to find N2 PSEUD for 35 points.
- **Turn 6 (`ADEEIRS` — Medium (5.5%, -12.2 eq)):** Played `14F DEARIES` (69) vs. Optimal `N3 READIES` (73). Played 14F DEARIES for 69 points, making a medium mistake by missing the top-scoring N3 READIES for 73 points and an empty leave.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>N3 READIES</code> (73) | Rack: <code>ADEEIRS</code></summary>

  ![Turn 6 Board: N3 READIES](../boards/turn-06-N3-READIES.svg)

  </details>

- **Turn 7 (`?ENNNTT` — Small (2.0%, -3.3 eq)):** Played `10E TENT` (12) vs. Optimal `N3 NETT` (17). Played 10E TENT for 12 points, a small inaccuracy compared to N3 NETT which preserved superior equity with ?NN.
- **Turn 8 (`?EMNNTU` — Optimal):** Played `A2 UNMEaNT` (95) vs. Optimal `A2 UNMEaNT` (95). Played A2 UNMEaNT for 95 points, executing the optimal bingo to empty the rack and dominate the score.
- **Turn 9 (`EGRSTUY` — Optimal):** Played `B2 GUY` (29) vs. Optimal `B2 GUY` (29). Played B2 GUY for 29 points, keeping ERST to maintain strong scoring potential.
- **Turn 10 (`AENORST` — Optimal):** Played `N2 TREASON` (79) vs. Optimal `N2 TREASON` (79). Played N2 TREASON for 79 points, securing the optimal bingo and clearing the rack cleanly.
- **Turn 11 (`DFJLORW` — Small (+1 pts, -1.0 eq)):** Played `8L FO(N)D` (36) vs. Optimal `O7 WOF` (38). Played 8L FO(N)D for 36 points, a small inaccuracy where O7 WOF scored slightly higher at 38.
- **Turn 12 (`IJLORRW` — Optimal):** Played `7M J(O)` (34) vs. Optimal `7M J(O)` (34). Played 7M J(O) for 34 points, executing the precise endgame line to manage awkward high-value tiles.
- **Turn 13 (`ILORRW` — Optimal):** Played `13E LOW(E)` (23) vs. Optimal `13E LOW(E)` (23). Played 13E LOW(E) for 23 points, cleanly closing out the board in the final endgame phase.
