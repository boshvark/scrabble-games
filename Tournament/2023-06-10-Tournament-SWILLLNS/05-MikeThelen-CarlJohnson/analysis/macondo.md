# Scrabble Game Analysis: Mike Thelen vs. Carl Johnson

- **Final Score:** Mike Thelen 364 – Carl Johnson 431
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 6 | 3.9% | 2/3/3 | 4.90 | 1562 | 1 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `CDEERVZ` | `8G ZED` (26, lv `CERV`) | `8G ZED` (26, lv `CERV`) | 0.0% | - | 24:02 |
| 2 | MikeThelen | Early (79) | `ACEIRRV` | `9F VAR` (21, lv `CEIR`) | `9D VICAR` (25, lv `ER`) | 0.6% | Small | 22:47 |
| 3 | MikeThelen | Early (69) | `BCEIORX` | `G8 (ZA)X` (19, lv `BCEIOR`) | `J4 BOX(HAUL)` (35, lv `CEIR`) | 6.2% | Medium | - |
| 4 | MikeThelen | Early (63) | `BCEIOPR` | `4L PROB` (32, lv `CEI`) | `4L PROB` (32, lv `CEI`) | 0.0% | - | 15:15 |
| 5 | MikeThelen | Early (56) | `CEEIINR` | `F9 (V)EIN` (20, lv `CEIR`) | `5E REC(L)INE` (36, lv `I`) | 5.0% | Medium | 13:05 |
| 6 | MikeThelen | Middle (48) | `CEEIIRS` | `12B EIRE(N)ICS` (76) | `12B EIRE(N)ICS` (76) | 0.0% | - | 12:06 |
| 7 | MikeThelen | Middle (37) | `BEEKRSS` | `(Pass)` (0, lv `BEEKRSS`) | `E10 SK(E)E` (38, lv `BERS`) | 18.9% | Large | 10:25 |
| 8 | MikeThelen | Middle (34) | `BEEKRSS` | `E10 SK(E)E` (38, lv `BERS`) | `E10 SK(E)E` (38, lv `BERS`) | 0.0% | - | - |
| 9 | MikeThelen | Middle (24) | `BDEEORS` | `L8 BORED` (37, lv `ES`) | `L8 BORED` (37, lv `ES`) | 0.0% | - | 7:19 |
| 10 | MikeThelen | Middle (16) | `DEFISUY` | `15K (D)EIFY` (39, lv `DSU`) | `15K (D)EIFY` (39, lv `DSU`) | 0.0% | - | - |
| 11 | MikeThelen | Middle (9) | `AADEOSU` | `J13 AD` (16, lv `AEOSU`) | `14C SODA` (25, lv `AEU`) | 4.4% | Medium | 4:10 |
| 12 | MikeThelen | EarlyPE (4) | `AEOORSU` | `7H (F)O(H)` (14, lv `AEORSU`) | `9B O(C)A` (5, lv `EORSU`) | 2.7% | Small | ⏱️ 2:25 |
| 13 | MikeThelen | PEG (1) | `AEIORSU` | `1A ARIOSE` (26, lv `U`) | `9B O(C)A` (5, lv `EIRSU`) | 12.5% | Large | ⏱️ 1:34 |
| 14 | MikeThelen | Endgame (0) | `UY` | `(Pass)` (0) | `D12 (R)YU` (12) | +37 pts | Large | - |

---

## High-Level Summary

Mike Thelen lost to Carl Johnson 364-431 with an estimated ELO of 1562 and a mistake index of 4.9. The player recorded three medium and three large mistakes, indicating frequent inaccuracies across rack management and board control. Key swings included failing to capitalize on power tiles early and passing with heavy tiles late in the pre-endgame.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-scoring power tile development like BOX(HAUL) over defensive low-scoring drops when holding an active board context.
2. Monitor tile tracking and bag counts meticulously to avoid unnecessary passes that forfeit crucial tempo during the pre-endgame phase.
3. Manage time allocations more evenly across middle-game turns to prevent cascading errors under time pressure near the endgame.

## Clock & Time-Trouble Review

Clock management deteriorated severely in the latter half of the game, culminating in time trouble below three minutes by turn 12. Time pressure directly contributed to suboptimal valuation choices and passing errors in the pre-endgame.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`CDEERVZ` — Optimal | Clock: 24:02):** Played `8G ZED` (26) vs. Optimal `8G ZED` (26). Played 8G ZED for 26 points, matching the top engine candidate while correctly retaining CERV.
- **Turn 2 (`ACEIRRV` — Small (0.6%, -1.2 eq) | Clock: 22:47):** Played `9F VAR` (21) vs. Optimal `9D VICAR` (25). Played 9F VAR for 21 points, committing a small mistake by missing the more productive 9D VICAR.
- **Turn 3 (`BCEIORX` — Medium (6.2%, -16.7 eq)):** Played `G8 (ZA)X` (19) vs. Optimal `J4 BOX(HAUL)` (35). Played G8 ZA(X) for 19 points, marking a medium mistake by failing to leverage J4 BOX(HAUL) for a 35-point gain.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>J4 BOX(HAUL)</code> (35) | Rack: <code>BCEIORX</code></summary>

  ![Turn 3 Board: J4 BOX(HAUL)](../boards/turn-03-J4-BOXHAUL.svg)

  </details>

- **Turn 4 (`BCEIOPR` — Optimal | Clock: 15:15):** Played `4L PROB` (32) vs. Optimal `4L PROB` (32). Played 4L PROB for 32 points, executing the optimal line while keeping a clean CEI leave.
- **Turn 5 (`CEEIINR` — Medium (5.0%, -13.7 eq) | Clock: 13:05):** Played `F9 (V)EIN` (20) vs. Optimal `5E REC(L)INE` (36). Played F9 VEIN for 20 points, missing the optimal 5E RECLINE line for a medium equity loss.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>5E REC(L)INE</code> (36) | Rack: <code>CEEIINR</code></summary>

  ![Turn 5 Board: 5E REC(L)INE](../boards/turn-05-5E-RECLINE.svg)

  </details>

- **Turn 6 (`CEEIIRS` — Optimal | Clock: 12:06):** Played `12B EIRE(N)ICS` (76) vs. Optimal `12B EIRE(N)ICS` (76). Played 12B EIRE(N)ICS for 76 points, executing the clear top-engine bingo.
- **Turn 7 (`BEEKRSS` — Large (18.9%, -32.8 eq) | Clock: 10:25):** Played `(Pass)` (0) vs. Optimal `E10 SK(E)E` (38). Passed with BEEKRSS, a large mistake that sacrificed a massive equity advantage when E10 SKEE was available.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>E10 SK(E)E</code> (38) | Rack: <code>BEEKRSS</code></summary>

  ![Turn 7 Board: E10 SK(E)E](../boards/turn-07-E10-SKEE.svg)

  </details>

- **Turn 8 (`BEEKRSS` — Optimal):** Played `E10 SK(E)E` (38) vs. Optimal `E10 SK(E)E` (38). Played E10 SK(E)E for 38 points, correcting the previous turn's omission by taking the optimal scoring line.
- **Turn 9 (`BDEEORS` — Optimal | Clock: 7:19):** Played `L8 BORED` (37) vs. Optimal `L8 BORED` (37). Played L8 BORED for 37 points, successfully executing the optimal play and retaining ES.
- **Turn 10 (`DEFISUY` — Optimal):** Played `15K (D)EIFY` (39) vs. Optimal `15K (D)EIFY` (39). Played 15K DEIFY for 39 points, securing the optimal placement with DSU remaining.
- **Turn 11 (`AADEOSU` — Medium (4.4%, -16.8 eq) | Clock: 4:10):** Played `J13 AD` (16) vs. Optimal `14C SODA` (25). Played J13 AD for 16 points, a medium mistake that missed the higher-scoring 14C SODA.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>14C SODA</code> (25) | Rack: <code>AADEOSU</code></summary>

  ![Turn 11 Board: 14C SODA](../boards/turn-11-14C-SODA.svg)

  </details>

- **Turn 12 (`AEOORSU` — Small (2.7%, +20.3 eq) | Clock: 2:25 (Time Trouble)):** Played `7H (F)O(H)` (14) vs. Optimal `9B O(C)A` (5). Played 7H FOH for 14 points under time trouble, registering a small mistake against optimal defensive blocking.
- **Turn 13 (`AEIORSU` — Large (12.5%) | Clock: 1:34 (Time Trouble)):** Played `1A ARIOSE` (26) vs. Optimal `9B O(C)A` (5). Played 1A ARIOSE for 26 points in time trouble, a large mistake that ignored defensive blocking considerations.

  <details>
  <summary>Board on Turn 13 — Optimal: <code>9B O(C)A</code> (5) | Rack: <code>AEIORSU</code></summary>

  ![Turn 13 Board: 9B O(C)A](../boards/turn-13-9B-OCA.svg)

  </details>

- **Turn 14 (`UY` — Large (+37 pts)):** Played `(Pass)` (0) vs. Optimal `D12 (R)YU` (12). Passed with UY in the endgame, a large mistake resulting in a 37-point spread loss by missing D12 RYU.

  <details>
  <summary>Board on Turn 14 — Optimal: <code>D12 (R)YU</code> (12) | Rack: <code>UY</code></summary>

  ![Turn 14 Board: D12 (R)YU](../boards/turn-14-D12-RYU.svg)

  </details>

