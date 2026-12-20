# Scrabble Game Analysis: Pamina Deutsch vs. Mike Thelen

- **Final Score:** Pamina Deutsch 316 – Mike Thelen 440
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 3 | 1.8% | 6/2/0 | 2.20 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (81) | `AABEIOR` | `7B AEROBIA` (63) | `9B AEROBIA` (63) | 0.9% | Small | 23:52 |
| 2 | MikeThelen | Early (69) | `AEILOOS` | `L4 LOOI(E)` (10, lv `AES`) | `M3 LOOIES` (21, lv `A`) | 1.2% | Small | 21:53 |
| 3 | MikeThelen | Early (62) | `AAEEOOS` | `J7 O(D)EA` (7, lv `AEOS`) | `(exch AAEO)` (0, lv `EOS`) | 1.4% | Small | 21:06 |
| 4 | MikeThelen | Early (56) | `ACEHORS` | `5D CHOREAS` (80) | `N1 CHOREAS` (88) | 4.8% | Medium | 20:28 |
| 5 | MikeThelen | Middle (49) | `ACIRRUY` | `J2 CUR(S)` (12) | `H1 CURI(E)` (24, lv `ARY`) | 6.3% | Medium | 14:13 |
| 6 | MikeThelen | Middle (39) | `AGILRUY` | `2L YAG` (20) | `M10 UGLY` (18, lv `AIR`) | 3.0% | Small | 11:26 |
| 7 | MikeThelen | Middle (33) | `GILRRUU` | `K10 GURU` (13) | `H1 GUIL(E)` (21, lv `RRU`) | 2.7% | Small | 11:04 |
| 8 | MikeThelen | Middle (29) | `EFILORV` | `12D FRIVOLE(R)` (80) | `12D FRIVOLE(R)` (80) | 0.0% | - | 10:50 |
| 9 | MikeThelen | Middle (18) | `EGMNNRT` | `H1 TENG(E)` (24, lv `MNR`) | `H1 MERG(E)` (30, lv `NNT`) | 1.0% | Small | - |
| 10 | MikeThelen | Middle (8) | `AEIMNNR` | `A8 (T)RAINMEN` (83) | `A8 (T)RAINMEN` (83) | 0.0% | - | - |
| 11 | MikeThelen | Endgame (0) | `DHOQSTZ` | `10A (A)ZOTH` (37, lv `DQS`) | `10A (A)ZO` (32, lv `DHQST`) | +13 pts | None | 3:38 |
| 12 | MikeThelen | Endgame (0) | `DQS` | `F1 Q(i)S` (11, lv `D`) | `F1 Q(i)S` (11, lv `D`) | 0.0% | - | 3:25 |

---

## High-Level Summary

MikeThelen defeated Pamina Deutsch 440-316 in a twelve-turn match using NWL23. The performance featured an average win probability loss of 1.78% per turn, punctuated by six small mistakes and two medium mistakes. Despite these inaccuracies, solid board control and efficient scoring runs secured the win.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal bingo placements over local scoring options, as missing N1 CHOREAS on turn four surrendered 8 points of immediate value.
2. Manage clock usage effectively during complex middle-game spots to avoid sinking over six minutes on a single turn like the 375 seconds spent on turn five.
3. Evaluate high-scoring defensive lines versus development plays carefully, ensuring accurate tile tracking in the pre-endgame phase.

## Clock & Time-Trouble Review

Clock management was generally sound, with the player avoiding strict time trouble below three minutes remaining. However, a major time sink of 375 seconds on turn five heavily drained the clock reserves.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AABEIOR` — Small (0.9%, -2.3 eq) | Clock: 23:52):** Played `7B AEROBIA` (63) vs. Optimal `9B AEROBIA` (63). Played 7B AEROBIA for 63 points, which was a small inaccuracy compared to the top-engine candidate 9B AEROBIA.
- **Turn 2 (`AEILOOS` — Small (1.2%, -3.8 eq) | Clock: 21:53):** Played `L4 LOOI(E)` (10) vs. Optimal `M3 LOOIES` (21). Played L4 LOOIE for 10 points instead of extending to M3 LOOIES for 21 points, missing a chance to improve both score and leave.
- **Turn 3 (`AAEEOOS` — Small (1.4%, -0.8 eq) | Clock: 21:06):** Played `J7 O(D)EA` (7) vs. Optimal `(exch AAEO)` (0). Played J7 ODEA for 7 points while holding AAEEOOS, failing to exchange heavy vowels to clean up the rack.
- **Turn 4 (`ACEHORS` — Medium (4.8%, -11.4 eq) | Clock: 20:28):** Played `5D CHOREAS` (80) vs. Optimal `N1 CHOREAS` (88). Played 5D CHOREAS for 80 points, missing the higher-scoring N1 CHOREAS for 88 points and the associated board control.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>N1 CHOREAS</code> (88) | Rack: <code>ACEHORS</code></summary>

  ![Turn 4 Board: N1 CHOREAS](../boards/turn-04-N1-CHOREAS.svg)

  </details>

- **Turn 5 (`ACIRRUY` — Medium (6.3%) | Clock: 14:13):** Played `J2 CUR(S)` (12) vs. Optimal `H1 CURI(E)` (24). Played J2 CURS for 12 points after burning 375 seconds of clock, missing H1 CURIE for 24 points.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>H1 CURI(E)</code> (24) | Rack: <code>ACIRRUY</code></summary>

  ![Turn 5 Board: H1 CURI(E)](../boards/turn-05-H1-CURIE.svg)

  </details>

- **Turn 6 (`AGILRUY` — Small (3.0%) | Clock: 11:26):** Played `2L YAG` (20) vs. Optimal `M10 UGLY` (18). Played 2L YAG for 20 points, a small inaccuracy compared to exploring alternative rack preservation moves like M10 UGLY.
- **Turn 7 (`GILRRUU` — Small (2.7%) | Clock: 11:04):** Played `K10 GURU` (13) vs. Optimal `H1 GUIL(E)` (21). Played K10 GURU for 13 points, retaining a heavy duplicate-R rack leave instead of taking H1 GUILE.
- **Turn 8 (`EFILORV` — Optimal | Clock: 10:50):** Played `12D FRIVOLE(R)` (80) vs. Optimal `12D FRIVOLE(R)` (80). Played 12D FRIVOLER for 80 points, matching the engine top choice perfectly to clear the rack.
- **Turn 9 (`EGMNNRT` — Small (1.0%, +2.5 eq)):** Played `H1 TENG(E)` (24) vs. Optimal `H1 MERG(E)` (30). Played H1 TENGE for 24 points, slightly sub-optimal compared to H1 MERGE for 30 points.
- **Turn 10 (`AEIMNNR` — Optimal):** Played `A8 (T)RAINMEN` (83) vs. Optimal `A8 (T)RAINMEN` (83). Played A8 TRAINMEN for 83 points, executing the exact optimal line to capitalize on the late-board setup.
- **Turn 11 (`DHOQSTZ` — Suboptimal (+13 pts, -13.0 eq) | Clock: 3:38):** Played `10A (A)ZOTH` (37) vs. Optimal `10A (A)ZO` (32). Played 10A AZOTH for 37 points, choosing the higher score over the engine preference of 10A AZO while managing the endgame timer.
- **Turn 12 (`DQS` — Optimal | Clock: 3:25):** Played `F1 Q(i)S` (11) vs. Optimal `F1 Q(i)S` (11). Played F1 QIS for 11 points in the final turn, matching the exact optimal endgame disposal.
