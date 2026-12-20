# Scrabble Game Analysis: Mike Thelen vs. Barb Floyd

- **Final Score:** Mike Thelen 501 – Barb Floyd 296
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v1.0.2-10-gdefa396b`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 15 | 5 | 2.1% | 5/3/2 | 4.50 | 1612 | 2 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ABKLOOQ` | `8G KOB` (18, lv `ALOQ`) | `8H BLOOK` (32, lv `AQ`) | 7.4% | Large |
| 2 | MikeThelen | Early (79) | `ADGLOOQ` | `7F LOGO(E)D` (25, lv `AQ`) | `7F LOGO(E)D` (25, lv `AQ`) | 0.0% | - |
| 3 | MikeThelen | Early (71) | `AINQTUZ` | `L1 QUINA` (52, lv `TZ`) | `4H QUAINT` (58, lv `Z`) | 6.3% | Medium |
| 4 | MikeThelen | Early (63) | `DFIJSTZ` | `3K J(I)Z` (38, lv `DFIST`) | `3K J(I)Z` (38, lv `DFIST`) | 0.0% | - |
| 5 | MikeThelen | Early (59) | `DFISTUV` | `N4 DIV` (25, lv `FSTU`) | `9H VI(N)T` (29, lv `DFSU`) | 4.7% | Medium |
| 6 | MikeThelen | Early (52) | `AFPSSTU` | `8A STUPA` (33, lv `FS`) | `10D FAPS` (36, lv `STU`) | 5.9% | Medium |
| 7 | MikeThelen | Middle (45) | `?EFNRRS` | `B2 REFRoN(T)S` (70) | `B2 REFRoN(T)S` (70) | 0.0% | - |
| 8 | MikeThelen | Middle (34) | `EGILNRV` | `E2 V(Y)ING` (24, lv `ELR`) | `E1 VL(Y)` (9, lv `EGINR`) | 0.3% | Small |
| 9 | MikeThelen | Middle (28) | `?AEELRR` | `2N RE` (10, lv `?AELR`) | `2N RE` (10, lv `?AELR`) | 0.0% | - |
| 10 | MikeThelen | Middle (25) | `?AEILRS` | `11A AIRLESs` (78) | `A8 (S)ALtIERS` (80) | 0.1% | Small |
| 11 | MikeThelen | Middle (14) | `EFIRTUX` | `D11 (L)UREX` (40, lv `FIT`) | `N4 (DIV)I` (8, lv `EFRTUX`) | -0.0% | Small |
| 12 | MikeThelen | Middle (8) | `AFHIIIT` | `B13 FA` (23, lv `HIIIT`) | `B13 HI` (23, lv `AFIIT`) | 0.0% | Small |
| 13 | MikeThelen | Endgame (0) | `CEHIIIT` | `H13 (W)IT` (18) | `15C (EX)CITE` (45) | +20 pts | Large |
| 14 | MikeThelen | Endgame (0) | `CEHII` | `11I ICE` (25) | `13L HIC` (21) | +2 pts | Small |
| 15 | MikeThelen | Endgame (0) | `HI` | `14N HI` (20) | `14N HI` (20) | 0.0% | - |

---

## High-Level Summary

MikeThelen defeated Barb Floyd 501-296 with an estimated ELO performance of 1612. The player made 5 small, 3 medium, and 2 large mistakes across 15 turns, achieving an average win probability loss of 2.05%. Despite securing a comfortable win, several suboptimal tile management and endgame valuation choices reduced overall precision.

## Key Mistake Patterns & Top Takeaways

1. Prioritize cleaner vowel-consonant balance and leave retention on opening plays rather than dumping power tiles inefficiently, as seen on turn 1.
2. Evaluate high-scoring hook and bingo setups carefully in the pre-endgame to maximize conversion rates on flexible racks.
3. Calculate precise endgame point variations to avoid undervaluing high-scoring out plays, such as missing the optimal line on turn 13.

## Clock & Time-Trouble Review

No clock times were recorded for this game, so time management and potential time-trouble correlations cannot be evaluated.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ABKLOOQ` — Large (7.4%, -17.7 eq)):** Played `8G KOB` (18) vs. Optimal `8H BLOOK` (32). Played 8G KOB for 18 points, missing the optimal 8H BLOOK for 32 points which maintained a superior AQ leave.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>8H BLOOK</code> (32) | Rack: <code>ABKLOOQ</code></summary>

  ![Turn 1 Board: 8H BLOOK](../boards/turn-01-8H-BLOOK.svg)

  </details>

- **Turn 2 (`ADGLOOQ` — Optimal):** Played `7F LOGO(E)D` (25) vs. Optimal `7F LOGO(E)D` (25). Played 7F LOGO(E)D for 25 points, finding the optimal continuation to clear heavy duplicates while keeping the AQ leave.
- **Turn 3 (`AINQTUZ` — Medium (6.3%, -14.1 eq)):** Played `L1 QUINA` (52) vs. Optimal `4H QUAINT` (58). Played L1 QUINA for 52 points, leaving TZ; 4H QUAINT for 58 points leaving Z was strictly superior for equity and board control.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>4H QUAINT</code> (58) | Rack: <code>AINQTUZ</code></summary>

  ![Turn 3 Board: 4H QUAINT](../boards/turn-03-4H-QUAINT.svg)

  </details>

- **Turn 4 (`DFIJSTZ` — Optimal):** Played `3K J(I)Z` (38) vs. Optimal `3K J(I)Z` (38). Played 3K J(I)Z for 38 points, correctly executing the top-scoring defensive placement with DFIST remaining.
- **Turn 5 (`DFISTUV` — Medium (4.7%, -10.9 eq)):** Played `N4 DIV` (25) vs. Optimal `9H VI(N)T` (29). Played N4 DIV for 25 points, missing 9H VI(N)T for 29 points which offered better board development.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>9H VI(N)T</code> (29) | Rack: <code>DFISTUV</code></summary>

  ![Turn 5 Board: 9H VI(N)T](../boards/turn-05-9H-VINT.svg)

  </details>

- **Turn 6 (`AFPSSTU` — Medium (5.9%, -11.7 eq)):** Played `8A STUPA` (33) vs. Optimal `10D FAPS` (36). Played 8A STUPA for 33 points; 10D FAPS for 36 points with a STU leave was the engine's preferred candidate.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>10D FAPS</code> (36) | Rack: <code>AFPSSTU</code></summary>

  ![Turn 6 Board: 10D FAPS](../boards/turn-06-10D-FAPS.svg)

  </details>

- **Turn 7 (`?EFNRRS` — Optimal):** Played `B2 REFRoN(T)S` (70) vs. Optimal `B2 REFRoN(T)S` (70). Played B2 REFRoN(T)S for 70 points, executing the top-scoring bingo cleanly.
- **Turn 8 (`EGILNRV` — Small (0.3%, -5.5 eq)):** Played `E2 V(Y)ING` (24) vs. Optimal `E1 VL(Y)` (9). Played E2 V(Y)ING for 24 points, a slight equity loss compared to the conservative E1 VL(Y) structure.
- **Turn 9 (`?AEELRR` — Optimal):** Played `2N RE` (10) vs. Optimal `2N RE` (10). Played 2N RE for 10 points, matching the optimal unblocking move while preserving the blank.
- **Turn 10 (`?AEILRS` — Small (0.1%, -4.4 eq)):** Played `11A AIRLESs` (78) vs. Optimal `A8 (S)ALtIERS` (80). Played 11A AIRLESs for 78 points, narrowly missing the highest-equity A8 (S)ALtIERS conversion for 80 points.
- **Turn 11 (`EFIRTUX` — Small (-0.0%, -14.0 eq)):** Played `D11 (L)UREX` (40) vs. Optimal `N4 (DIV)I` (8). Played D11 (L)UREX for 40 points, executing a high-scoring play in the late-bag phase.
- **Turn 12 (`AFHIIIT` — Small (0.0%, -12.2 eq)):** Played `B13 FA` (23) vs. Optimal `B13 HI` (23). Played B13 FA for 23 points, registering a minor equity drop against B13 HI.
- **Turn 13 (`CEHIIIT` — Large (+20 pts)):** Played `H13 (W)IT` (18) vs. Optimal `15C (EX)CITE` (45). Played H13 (W)IT for 18 points in the endgame, missing 15C (EX)CITE for 45 points which cost significant spread.

  <details>
  <summary>Board on Turn 13 — Optimal: <code>15C (EX)CITE</code> (45) | Rack: <code>CEHIIIT</code></summary>

  ![Turn 13 Board: 15C (EX)CITE](../boards/turn-13-15C-EXCITE.svg)

  </details>

- **Turn 14 (`CEHII` — Small (+2 pts)):** Played `11I ICE` (25) vs. Optimal `13L HIC` (21). Played 11I ICE for 25 points, securing a solid intermediate endgame score.
- **Turn 15 (`HI` — Optimal):** Played `14N HI` (20) vs. Optimal `14N HI` (20). Played 14N HI for 20 points, correctly executing the final out play to close the game.
