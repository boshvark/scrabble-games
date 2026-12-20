# Scrabble Game Analysis: Mike Thelen vs. Barb Floyd

- **Final Score:** Mike Thelen 501 – Barb Floyd 296
- **Lexicon:** `CSW24`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 15 | 7 | 1.5% | 2/2/1 | 2.40 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ABKLOOQ` | `8G KOB` (18) | `8H BLOOK` (32, lv `AQ`) | 6.8% | Medium |
| 2 | MikeThelen | Early (79) | `ADGLOOQ` | `7F LOGO(E)D` (25, lv `AQ`) | `7F LOGO(E)D` (25, lv `AQ`) | 0.0% | - |
| 3 | MikeThelen | Early (71) | `AINQTUZ` | `L1 QUINA` (52, lv `TZ`) | `4H QUAINT` (58, lv `Z`) | 7.1% | Large |
| 4 | MikeThelen | Early (63) | `DFIJSTZ` | `3K J(I)Z` (38, lv `DFIST`) | `3K J(I)Z` (38, lv `DFIST`) | 0.0% | - |
| 5 | MikeThelen | Early (59) | `DFISTUV` | `N4 DIV` (25, lv `FSTU`) | `9H VI(N)T` (29, lv `DFSU`) | 1.1% | Small |
| 6 | MikeThelen | Early (52) | `AFPSSTU` | `8A STUPA` (33, lv `FS`) | `10D FAPS` (36, lv `STU`) | 6.5% | Medium |
| 7 | MikeThelen | Middle (45) | `?EFNRRS` | `B2 REFRoN(T)S` (70) | `B2 REFRoN(T)S` (70) | 0.0% | - |
| 8 | MikeThelen | Middle (34) | `EGILNRV` | `E2 V(Y)ING` (24, lv `ELR`) | `E1 VL(Y)` (9, lv `EGINR`) | 1.3% | Small |
| 9 | MikeThelen | Middle (28) | `?AEELRR` | `2N RE` (10, lv `?AELR`) | `2N RE` (10, lv `?AELR`) | 0.0% | - |
| 10 | MikeThelen | Middle (25) | `?AEILRS` | `11A AIRLESs` (78) | `A8 (S)ALlIERS` (80) | 0.1% | None |
| 11 | MikeThelen | Middle (14) | `EFIRTUX` | `D11 (L)UREX` (40) | `N4 (DIV)I` (8, lv `EFRTUX`) | 0.0% | - |
| 12 | MikeThelen | Middle (8) | `AFHIIIT` | `B13 FA` (23, lv `HIIIT`) | `B13 HI` (23, lv `AFIIT`) | 0.0% | - |
| 13 | MikeThelen | Endgame (0) | `CEHIIIT` | `H13 (W)IT` (18, lv `CEHII`) | `15C (EX)CITE` (45, lv `HII`) | +20 pts | None |
| 14 | MikeThelen | Endgame (0) | `CEHII` | `11I ICE` (25, lv `HI`) | `13L HIC` (21, lv `EI`) | +2 pts | None |
| 15 | MikeThelen | Endgame (0) | `HI` | `14N HI` (20) | `14N HI` (20) | 0.0% | - |

---

## High-Level Summary

Mike Thelen defeated Barb Floyd 501-296 in a game featuring a mistake index of 2.4 across 15 turns. The performance included two medium and one large inaccuracy, reflecting costly errors despite the wide final margin. Decision-making faltered notably during the early and middle phases before stabilizing in the endgame.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal rack management and power tile placement early, such as playing 4H QUAINT over L1 QUINA on turn 3 to maximize score and leave.
2. Avoid dumping heavy leaves prematurely when superior scoring and leave-balancing alternatives exist, as seen on turn 1 where 8H BLOOK was missed.
3. Calculate precise endgame valuations to ensure optimal tile out plays, avoiding unnecessary equity losses during the final bag-empty phase.

## Clock & Time-Trouble Review

No clock times were recorded in the game data, so time management cannot be evaluated.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ABKLOOQ` — Medium (6.8%)):** Played `8G KOB` (18) vs. Optimal `8H BLOOK` (32). Playing 8G KOB for 18 left an AQ leave while missing the superior 8H BLOOK for 32, failing to optimize the initial vowel-consonant balance.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>8H BLOOK</code> (32) | Rack: <code>ABKLOOQ</code></summary>

  ![Turn 1 Board: 8H BLOOK](../boards/turn-01-8H-BLOOK.svg)

  </details>

- **Turn 2 (`ADGLOOQ` — Optimal):** Played `7F LOGO(E)D` (25) vs. Optimal `7F LOGO(E)D` (25). Played 7F LOGO(E)D for 25 points, retaining the optimal AQ leave without losing equity compared to available exchanges.
- **Turn 3 (`AINQTUZ` — Large (7.1%, -16.8 eq)):** Played `L1 QUINA` (52) vs. Optimal `4H QUAINT` (58). Played L1 QUINA for 52 points, missing the larger 4H QUAINT which scored 58 and left only Z instead of TZ.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>4H QUAINT</code> (58) | Rack: <code>AINQTUZ</code></summary>

  ![Turn 3 Board: 4H QUAINT](../boards/turn-03-4H-QUAINT.svg)

  </details>

- **Turn 4 (`DFIJSTZ` — Optimal):** Played `3K J(I)Z` (38) vs. Optimal `3K J(I)Z` (38). Executed 3K J(I)Z for 38 points cleanly, maintaining the best available equity among all candidates.
- **Turn 5 (`DFISTUV` — Small (1.1%, -3.7 eq)):** Played `N4 DIV` (25) vs. Optimal `9H VI(N)T` (29). Played N4 DIV for 25 points, a small inaccuracy compared to 9H VI(N)T which offered better board position and higher equity.
- **Turn 6 (`AFPSSTU` — Medium (6.5%, -13.3 eq)):** Played `8A STUPA` (33) vs. Optimal `10D FAPS` (36). Played 8A STUPA for 33 points, a medium mistake that sacrificed equity compared to the optimal 10D FAPS.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>10D FAPS</code> (36) | Rack: <code>AFPSSTU</code></summary>

  ![Turn 6 Board: 10D FAPS](../boards/turn-06-10D-FAPS.svg)

  </details>

- **Turn 7 (`?EFNRRS` — Optimal):** Played `B2 REFRoN(T)S` (70) vs. Optimal `B2 REFRoN(T)S` (70). Played B2 REFRoN(T)S for a strong 70 points, perfectly matching the optimal engine line and clearing the rack.
- **Turn 8 (`EGILNRV` — Small (1.3%, -7.6 eq)):** Played `E2 V(Y)ING` (24) vs. Optimal `E1 VL(Y)` (9). Played E2 V(Y)ING for 24 points, a minor inaccuracy that underperformed the positional and equity metrics of E1 VL(Y).
- **Turn 9 (`?AEELRR` — Optimal):** Played `2N RE` (10) vs. Optimal `2N RE` (10). Played 2N RE for 10 points, a standard, accurate placement that preserved the high-value wildcard and strong leave.
- **Turn 10 (`?AEILRS` — Suboptimal (0.1%, -5.6 eq)):** Played `11A AIRLESs` (78) vs. Optimal `A8 (S)ALlIERS` (80). Played 11A AIRLESs for 78 points, achieving near-optimal output matching the top candidate lines.
- **Turn 11 (`EFIRTUX` — Optimal):** Played `D11 (L)UREX` (40) vs. Optimal `N4 (DIV)I` (8). Played D11 (L)UREX for 40 points, securing a high-scoring play without surrendering win equity.
- **Turn 12 (`AFHIIIT` — Optimal):** Played `B13 FA` (23) vs. Optimal `B13 HI` (23). Played B13 FA for 23 points, matching the optimal score while managing the dense letter distribution.
- **Turn 13 (`CEHIIIT` — Suboptimal (+20 pts, -20.0 eq)):** Played `H13 (W)IT` (18) vs. Optimal `15C (EX)CITE` (45). Played H13 (W)IT for 18 points during the pre-endgame/endgame transition, missing the higher-scoring 15C (EX)CITE.
- **Turn 14 (`CEHII` — Suboptimal (+2 pts, -2.0 eq)):** Played `11I ICE` (25) vs. Optimal `13L HIC` (21). Played 11I ICE for 25 points in the endgame, securing a solid score and maintaining conversion control.
- **Turn 15 (`HI` — Optimal):** Played `14N HI` (20) vs. Optimal `14N HI` (20). Played 14N HI for 20 points, cleanly emptying the rack to close out the game.
