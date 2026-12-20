# Scrabble Game Analysis: Mike Thelen vs. Wallace Schultz

- **Final Score:** Mike Thelen 469 – Wallace Schultz 440
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 7 | 4.6% | 1/1/4 | 4.70 | 1587 | 6 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `EIJRTYY` | `(exch JYY)` (0, lv `EIRT`) | `8E EYRY` (20, lv `IJT`) | 1.1% | Small | - |
| 2 | MikeThelen | Early (80) | `EGIIRST` | `6E GRI(M)IEST` (65) | `6E GRI(M)IEST` (65) | 0.0% | - | 21:22 |
| 3 | MikeThelen | Early (66) | `?DKNOOO` | `(Pass)` (0, lv `?DKNOOO`) | `8H (L)OOKDOwN` (92) | 20.2% | Large | 20:04 |
| 4 | MikeThelen | Early (61) | `?DKNOOO` | `1L (C)OOK` (30, lv `?DNO`) | `1F bOONDO(C)K` (92) | 13.8% | Large | - |
| 5 | MikeThelen | Early (51) | `?DDNORT` | `2F DOwNTR(O)D` (68) | `2F DOwNTR(O)D` (68) | 0.0% | - | 15:00 |
| 6 | MikeThelen | Middle (40) | `AAAESSW` | `F9 AWA` (33, lv `AESS`) | `F9 AWA` (33, lv `AESS`) | 0.0% | - | 13:59 |
| 7 | MikeThelen | Middle (35) | `ADEIOSS` | `1A ADIOSES` (82) | `1A ADIOSES` (82) | 0.0% | - | - |
| 8 | MikeThelen | Middle (26) | `AEEJNSU` | `G11 JEU` (21, lv `AENS`) | `B6 JE(H)U` (30, lv `AENS`) | 4.8% | Medium | - |
| 9 | MikeThelen | Middle (19) | `AAEILNS` | `A8 (C)ANALISE` (83) | `A8 (C)ANALISE` (83) | 0.0% | - | 7:32 |
| 10 | MikeThelen | Middle (10) | `ABEIINY` | `M11 BEY` (31, lv `AIIN`) | `8J B(R)AINY` (36, lv `EI`) | 10.6% | Large | 4:55 |
| 11 | MikeThelen | EarlyPE (3) | `AFGHIIN` | `I8 IF` (20, lv `AGHIN`) | `13C FA(Y)` (18, lv `GHIIN`) | 0.0% | - | ⏱️ 1:16 |
| 12 | MikeThelen | Endgame (0) | `AEGHINV` | `3A HAV(E)N` (22) | `8K (R)IVEN` (27) | +28 pts | Large | ⏱️ 0:14 |
| 13 | MikeThelen | Endgame (0) | `EGI` | `N9 GIE` (10) | `N9 GIE` (10) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Wallace Schultz 469-440 in a game featuring multiple severe execution errors, yielding an estimated ELO of 1587 and an engine mistake index of 4.7. The player logged one small mistake, one medium mistake, and four large mistakes across 13 turns, missing major scoring opportunities like a pass and a missed bingo lane. Despite these inaccuracies, strong mid-game conversions and tile tracking preserved the win.

## Key Mistake Patterns & Top Takeaways

1. Avoid passing or heavy exchanges when high-scoring hook lines or bingo layouts (such as LOOKDOWN) are available on the board.
2. Prioritize board control and tempo in the pre-endgame phase by converting consonant-heavy racks into maximum-scoring parallel plays rather than dumping power tiles inefficiently.
3. Manage clock reserves more evenly across the middle game to prevent severe time trouble (under three minutes) from degrading accuracy on complex endgame positioning.

## Clock & Time-Trouble Review

The player burned significant time during the middle game, dropping into time trouble by turn 11 with 1:16 remaining and reaching 14 seconds by turn 12. Time pressure directly contributed to inaccuracies in the pre-endgame and endgame transitions.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EIJRTYY` — Small (1.1%, -2.7 eq)):** Played `(exch JYY)` (0) vs. Optimal `8E EYRY` (20). Exchanging JYY was a small inaccuracy (-1.14% win prob) compared to playing EYRY for 20 points, though it successfully managed a poor vowel-consonant balance.
- **Turn 2 (`EGIIRST` — Optimal | Clock: 21:22):** Played `6E GRI(M)IEST` (65) vs. Optimal `6E GRI(M)IEST` (65). Played GRI(M)IEST for 65 points, executing the optimal continuation and maintaining solid board control with 21:22 remaining on the clock.
- **Turn 3 (`?DKNOOO` — Large (20.2%, -41.4 eq) | Clock: 20:04):** Played `(Pass)` (0) vs. Optimal `8H (L)OOKDOwN` (92). Passing with ?DKNOOO was a large error (-20.19% win prob) that missed the 92-point LOOKDOWN bingo entirely, wasting a prime power tile.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>8H (L)OOKDOwN</code> (92) | Rack: <code>?DKNOOO</code></summary>

  ![Turn 3 Board: 8H (L)OOKDOwN](../boards/turn-03-8H-LOOKDOwN.svg)

  </details>

- **Turn 4 (`?DKNOOO` — Large (13.8%, -28.4 eq)):** Played `1L (C)OOK` (30) vs. Optimal `1F bOONDO(C)K` (92). Played 1L (C)OOK for 30 points, committing a large second consecutive error (-13.83% win prob) by failing to capitalize on the 92-point BOONDOCK opening.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>1F bOONDO(C)K</code> (92) | Rack: <code>?DKNOOO</code></summary>

  ![Turn 4 Board: 1F bOONDO(C)K](../boards/turn-04-1F-bOONDOCK.svg)

  </details>

- **Turn 5 (`?DDNORT` — Optimal | Clock: 15:00):** Played `2F DOwNTR(O)D` (68) vs. Optimal `2F DOwNTR(O)D` (68). Executed the optimal 2F DOwNTR(O)D for 68 points, correctly utilizing the blank and heavy consonants while burning 304 seconds of clock time.
- **Turn 6 (`AAAESSW` — Optimal | Clock: 13:59):** Played `F9 AWA` (33) vs. Optimal `F9 AWA` (33). Played F9 AWA for 33 points, a standard optimal conversion that sheds duplicate A tiles while retaining the S for future scoring hooks.
- **Turn 7 (`ADEIOSS` — Optimal):** Played `1A ADIOSES` (82) vs. Optimal `1A ADIOSES` (82). Played 1A ADIOSES for 82 points, executing the clear optimal line to clear a heavy vowel-consonant rack with maximum scoring return.
- **Turn 8 (`AEEJNSU` — Medium (4.8%, -6.1 eq)):** Played `G11 JEU` (21) vs. Optimal `B6 JE(H)U` (30). Played G11 JEU for 21 points, representing a medium mistake (-4.79% win prob) by failing to find the tighter B6 JE(H)U line for 30 points.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>B6 JE(H)U</code> (30) | Rack: <code>AEEJNSU</code></summary>

  ![Turn 8 Board: B6 JE(H)U](../boards/turn-08-B6-JEHU.svg)

  </details>

- **Turn 9 (`AAEILNS` — Optimal | Clock: 7:32):** Played `A8 (C)ANALISE` (83) vs. Optimal `A8 (C)ANALISE` (83). Played A8 (C)ANALISE for 83 points, correctly identifying the top-equity bingo to seize control of the board.
- **Turn 10 (`ABEIINY` — Large (10.6%, -6.9 eq) | Clock: 4:55):** Played `M11 BEY` (31) vs. Optimal `8J B(R)AINY` (36). Played M11 BEY for 31 points, registering a large mistake (-10.62% win prob) by missing 8J B(R)AINY for 36 points and a superior leave.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>8J B(R)AINY</code> (36) | Rack: <code>ABEIINY</code></summary>

  ![Turn 10 Board: 8J B(R)AINY](../boards/turn-10-8J-BRAINY.svg)

  </details>

- **Turn 11 (`AFGHIIN` — Optimal | Clock: 1:16 (Time Trouble)):** Played `I8 IF` (20) vs. Optimal `13C FA(Y)` (18). Played I8 IF for 20 points under time trouble (1:16 remaining), maintaining parity with the optimal line while navigating a restricted board.
- **Turn 12 (`AEGHINV` — Large (+28 pts) | Clock: 0:14 (Time Trouble)):** Played `3A HAV(E)N` (22) vs. Optimal `8K (R)IVEN` (27). Played 3A HAV(E)N for 22 points in severe time trouble (14 seconds left), yielding a large spread loss of 28.0 points compared to the 8K RIVEN line.

  <details>
  <summary>Board on Turn 12 — Optimal: <code>8K (R)IVEN</code> (27) | Rack: <code>AEGHINV</code></summary>

  ![Turn 12 Board: 8K (R)IVEN](../boards/turn-12-8K-RIVEN.svg)

  </details>

- **Turn 13 (`EGI` — Optimal):** Played `N9 GIE` (10) vs. Optimal `N9 GIE` (10). Played N9 GIE for 10 points, cleanly closing out the game with the optimal final tile placement.
