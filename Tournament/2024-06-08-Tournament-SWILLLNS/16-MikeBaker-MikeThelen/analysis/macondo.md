# Scrabble Game Analysis: Mike Baker vs. Mike Thelen

- **Final Score:** Mike Baker 524 – Mike Thelen 325
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 3 | 3.2% | 7/2/2 | 4.40 | 1624 | 1 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `BDIILST` | `8G DIB` (12, lv `ILST`) | `8G DIB` (12, lv `ILST`) | 0.0% | - | 24:11 |
| 2 | MikeThelen | Early (79) | `EEILNST` | `10D LENITES` (77) | `10H LISENTE` (77) | 1.0% | Small | 23:09 |
| 3 | MikeThelen | Early (67) | `DEFILMO` | `(Pass)` (0, lv `DEFILMO`) | `12H MELOID` (35, lv `F`) | 18.7% | Large | 22:59 |
| 4 | MikeThelen | Early (62) | `DEFILMO` | `12C LIFE` (26, lv `DMO`) | `12C LIFE` (26, lv `DMO`) | 0.0% | - | 21:43 |
| 5 | MikeThelen | Early (54) | `DEHMOOX` | `L4 OX` (33, lv `DEHMO`) | `L3 DOX` (37, lv `EHMO`) | 2.5% | Small | 20:28 |
| 6 | MikeThelen | Middle (49) | `DEHMOTU` | `2M MOD` (28, lv `EHTU`) | `2L MHO` (48, lv `DETU`) | 11.6% | Large | 18:02 |
| 7 | MikeThelen | Middle (43) | `CEEGHTU` | `7C CHUTE` (18, lv `EG`) | `C12 (L)UG` (8, lv `CEEHT`) | 2.6% | Small | 16:34 |
| 8 | MikeThelen | Middle (31) | `ACEGORU` | `15H ARGUE(R)` (24, lv `CO`) | `15H COUGA(R)` (30, lv `ER`) | 2.6% | Small | 14:30 |
| 9 | MikeThelen | Middle (19) | `CEILOQW` | `15A QI` (38, lv `CELOW`) | `15A QI` (38, lv `CELOW`) | 0.0% | - | - |
| 10 | MikeThelen | Middle (17) | `?CELOUW` | `D3 WELC(H)` (26, lv `?OU`) | `M5 OWL` (17, lv `?CEU`) | 0.9% | Small | - |
| 11 | MikeThelen | Middle (10) | `?IIORUV` | `5B V(AL)OR` (16, lv `?IIU`) | `M5 OUR` (14, lv `?IIV`) | 1.6% | Small | 7:22 |
| 12 | MikeThelen | EarlyPE (4) | `?IIIOTU` | `C11 I(LEA)` (4, lv `?IIOTU`) | `M5 OI` (12, lv `?IITU`) | 0.4% | Medium | 4:48 |
| 13 | MikeThelen | PEG (1) | `?IIOTUV` | `9M (M)I` (4, lv `?IOTUV`) | `N5 qIVIUT` (20, lv `O`) | 0.0% (+10) | Medium | ⏱️ 2:44 |
| 14 | MikeThelen | Endgame (0) | `?INOTUV` | `B1 lUV` (19) | `B3 Va(V)` (22) | +1 pts | Small | - |

---

## High-Level Summary

MikeThelen lost to Mike Baker 524-325 in a game featuring multiple severe execution errors and a mistake index of 4.40. The engine estimated an equivalent performance of 1624, driven by two large mistakes, two medium mistakes, and seven small inaccuracies. Costly turn choices, including an unnecessary pass and suboptimal leave management, compounded the deficit against a high-scoring opponent.

## Key Mistake Patterns & Top Takeaways

1. Avoid passing in the early phase when playable rack options exist, as a zero-point turn severely damages win equity and board tempo.
2. Prioritize optimal leaves and scoring balance on non-bingo turns to prevent accumulating equity losses in the midgame.
3. Maintain structured tile tracking and clean execution during pre-endgame transitions to avoid dropping crucial spread points.

## Clock & Time-Trouble Review

Clock management deteriorated in the latter half, leading to time trouble on turn 13 where decisions were rushed under 3:00 remaining. Heavy clock consumption earlier in the game contributed to subsequent precision errors.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`BDIILST` — Optimal | Clock: 24:11):** Played `8G DIB` (12) vs. Optimal `8G DIB` (12). Played 8G DIB for 12 points, retaining ILST for a balanced four-tile vowel-consonant structure.
- **Turn 2 (`EEILNST` — Small (1.0%, -2.0 eq) | Clock: 23:09):** Played `10D LENITES` (77) vs. Optimal `10H LISENTE` (77). Played 10D LENITES for 77 points, a small inaccuracy compared to the top line 10H LISENTE which marginally improved rack leave.
- **Turn 3 (`DEFILMO` — Large (18.7%, -39.8 eq) | Clock: 22:59):** Played `(Pass)` (0) vs. Optimal `12H MELOID` (35). Played a zero-point pass, a large mistake that sacrificed significant equity when 12H MELOID was available.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>12H MELOID</code> (35) | Rack: <code>DEFILMO</code></summary>

  ![Turn 3 Board: 12H MELOID](../boards/turn-03-12H-MELOID.svg)

  </details>

- **Turn 4 (`DEFILMO` — Optimal | Clock: 21:43):** Played `12C LIFE` (26) vs. Optimal `12C LIFE` (26). Played 12C LIFE for 26 points, executing an optimal follow-up after the previous turn's pass.
- **Turn 5 (`DEHMOOX` — Small (2.5%, -4.4 eq) | Clock: 20:28):** Played `L4 OX` (33) vs. Optimal `L3 DOX` (37). Played L4 OX for 33 points, a small error that held a slightly inferior leave compared to L3 DOX.
- **Turn 6 (`DEHMOTU` — Large (11.6%, -22.4 eq) | Clock: 18:02):** Played `2M MOD` (28) vs. Optimal `2L MHO` (48). Played 2M MOD for 28 points, a large mistake missing the higher-scoring and structurally superior 2L MHO.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>2L MHO</code> (48) | Rack: <code>DEHMOTU</code></summary>

  ![Turn 6 Board: 2L MHO](../boards/turn-06-2L-MHO.svg)

  </details>

- **Turn 7 (`CEEGHTU` — Small (2.6%, -4.2 eq) | Clock: 16:34):** Played `7C CHUTE` (18) vs. Optimal `C12 (L)UG` (8). Played 7C CHUTE for 18 points, a small inaccuracy in a low-scoring turn that conceded slight equity.
- **Turn 8 (`ACEGORU` — Small (2.6%, -9.3 eq) | Clock: 14:30):** Played `15H ARGUE(R)` (24) vs. Optimal `15H COUGA(R)` (30). Played 15H ARGUE(R) for 24 points, a small mistake failing to maximize both score and leave utilization seen in 15H COUGA(R).
- **Turn 9 (`CEILOQW` — Optimal):** Played `15A QI` (38) vs. Optimal `15A QI` (38). Played 15A QI for 38 points, matching the engine-optimal placement to handle the Q efficiently.
- **Turn 10 (`?CELOUW` — Small (0.9%, -7.8 eq)):** Played `D3 WELC(H)` (26) vs. Optimal `M5 OWL` (17). Played D3 WELC(H) for 26 points, a small inaccuracy that traded away better defensive prospects available at M5 OWL.
- **Turn 11 (`?IIORUV` — Small (1.6%, -9.1 eq) | Clock: 7:22):** Played `5B V(AL)OR` (16) vs. Optimal `M5 OUR` (14). Played 5B V(AL)OR for 16 points, a small mistake representing a suboptimal use of the V tile compared to M5 OUR.
- **Turn 12 (`?IIIOTU` — Medium (0.4%, -14.9 eq) | Clock: 4:48):** Played `C11 I(LEA)` (4) vs. Optimal `M5 OI` (12). Played C11 I(LEA) for 4 points, a medium mistake that failed to preserve optimal board control and score conversion.

  <details>
  <summary>Board on Turn 12 — Optimal: <code>M5 OI</code> (12) | Rack: <code>?IIIOTU</code></summary>

  ![Turn 12 Board: M5 OI](../boards/turn-12-M5-OI.svg)

  </details>

- **Turn 13 (`?IIOTUV` — Medium (0.0% (+10), -10.4 eq) | Clock: 2:44 (Time Trouble)):** Played `9M (M)I` (4) vs. Optimal `N5 qIVIUT` (20). Played 9M (M)I for 4 points under time trouble, a medium mistake that missed N5 qIVIUT and bled critical spread.

  <details>
  <summary>Board on Turn 13 — Optimal: <code>N5 qIVIUT</code> (20) | Rack: <code>?IIOTUV</code></summary>

  ![Turn 13 Board: N5 qIVIUT](../boards/turn-13-N5-qIVIUT.svg)

  </details>

- **Turn 14 (`?INOTUV` — Small (+1 pts)):** Played `B1 lUV` (19) vs. Optimal `B3 Va(V)` (22). Played B1 lUV for 19 points in the endgame, a small inaccuracy concluding the sequence behind the optimal B3 Va(V).
