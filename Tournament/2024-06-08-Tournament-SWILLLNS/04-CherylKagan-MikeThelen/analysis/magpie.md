# Scrabble Game Analysis: Cheryl Kagan vs. Mike Thelen

- **Final Score:** Cheryl Kagan 393 – Mike Thelen 401
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 3 | 3.9% | 3/2/3 | 4.60 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (81) | `?ADORWX` | `10H (T)AX` (26, lv `?DORW`) | `I12 AX` (22, lv `?DORW`) | 2.9% | Small | 23:13 |
| 2 | MikeThelen | Early (73) | `?DEHORW` | `K2 HEaDWOR(D)` (80) | `K2 HEaDWOR(D)` (80) | 0.0% | - | 21:04 |
| 3 | MikeThelen | Early (60) | `GINSSUV` | `8K (R)UNGS` (21) | `4J V(a)U` (10, lv `GINSS`) | 8.8% | Large | 16:50 |
| 4 | MikeThelen | Early (53) | `ABIJSTU` | `D10 (F)UJI` (28) | `2J B(H)AJI` (46, lv `STU`) | 7.2% | Large | - |
| 5 | MikeThelen | Middle (47) | `ABEOSTU` | `5F BOUTA(D)ES` (61) | `5F BOUTA(D)ES` (61) | 0.0% | - | 14:09 |
| 6 | MikeThelen | Middle (40) | `CEFLNOO` | `4J F(a)NO` (23, lv `CELO`) | `B6 FO(O)` (21, lv `CELNO`) | 1.3% | Small | 12:05 |
| 7 | MikeThelen | Middle (33) | `CEEILNO` | `2J C(H)IEL` (32, lv `ENO`) | `O1 CINEOLE(S)` (83) | 22.0% | Large | 10:15 |
| 8 | MikeThelen | Middle (25) | `AAENNNO` | `1M NAN` (13) | `13A EON(I)AN` (12, lv `AN`) | 5.9% | Medium | 8:50 |
| 9 | MikeThelen | Middle (20) | `AAAEENO` | `9A ANA` (16) | `4C ANOA` (12, lv `AEE`) | 4.6% | Medium | 7:41 |
| 10 | MikeThelen | Middle (14) | `AEEELOU` | `14G OLEA` (23, lv `EEU`) | `12J (C)OULEE` (18, lv `AE`) | 1.3% | Small | 6:31 |
| 11 | MikeThelen | EarlyPE (6) | `EELRSUY` | `6F YE` (30, lv `ELRSU`) | `15J SURELY` (46, lv `E`) | 0.4% | None | 5:45 |
| 12 | MikeThelen | PEG (1) | `ELLRSTU` | `14B L(I)S` (25, lv `ELRTU`) | `15J SUTLER` (37, lv `L`) | 0.0% | - | ⏱️ 2:19 |
| 13 | MikeThelen | Endgame (0) | `ELRTTU` | `12D (J)UTT(Y)` (15, lv `ELR`) | `3C TUTEL(A)R` (18) | +28 pts | None | - |
| 14 | MikeThelen | Endgame (0) | `ELR` | `3F RE(A)L` (6) | `A8 (HA)LER` (9) | +3 pts | None | - |

---

## High-Level Summary

MikeThelen secured a narrow 401-393 victory over Cheryl Kagan in NWL23 with an average win probability loss of 0.039 per turn and a mistake index of 4.6. Despite finding only 3 optimal plays across 14 turns, the player committed 3 large and 2 medium inaccuracies that heavily damaged equity during the middle game. Accurate tracking and endgame execution ultimately preserved the narrow winning spread.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-scoring power tile development over defensive low-scoring blocks when superior board options exist, as seen on turn 4 with FUJI versus BHAJI.
2. Calculate multi-tile dumps and defensive leaves carefully in the midgame to avoid severe equity losses like the 55.7 point swing missed on turn 7.
3. Manage clock usage more efficiently during the transition into pre-endgame and endgame phases to avoid entering time trouble and missing optimal boardouts.

## Clock & Time-Trouble Review

Clock management was uneven, with heavy time expenditures in the early and middle phases culminating in time trouble on turn 12 with 2:19 remaining. The player burned 206 seconds on turn 12 before stabilizing into the final endgame moves.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`?ADORWX` — Small (2.9%, -7.6 eq) | Clock: 23:13):** Played `10H (T)AX` (26) vs. Optimal `I12 AX` (22). Played 10H (T)AX for 26 points with leave ?DORW, taking a small inaccuracy compared to I12 AX.
- **Turn 2 (`?DEHORW` — Optimal | Clock: 21:04):** Played `K2 HEaDWOR(D)` (80) vs. Optimal `K2 HEaDWOR(D)` (80). Played K2 HEaDWOR(D) for 80 points with an empty leave, executing the optimal board hit.
- **Turn 3 (`GINSSUV` — Large (8.8%) | Clock: 16:50):** Played `8K (R)UNGS` (21) vs. Optimal `4J V(a)U` (10). Played 8K (R)UNGS for 21 points, committing a large mistake by failing to balance the GINSSUV rack properly.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>4J V(a)U</code> (10) | Rack: <code>GINSSUV</code></summary>

  ![Turn 3 Board: 4J V(a)U](../boards/turn-03-4J-VaU.svg)

  </details>

- **Turn 4 (`ABIJSTU` — Large (7.2%)):** Played `D10 (F)UJI` (28) vs. Optimal `2J B(H)AJI` (46). Played D10 (F)UJI for 28 points, representing a large mistake that sacrificed significant equity compared to 2J B(H)AJI.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>2J B(H)AJI</code> (46) | Rack: <code>ABIJSTU</code></summary>

  ![Turn 4 Board: 2J B(H)AJI](../boards/turn-04-2J-BHAJI.svg)

  </details>

- **Turn 5 (`ABEOSTU` — Optimal | Clock: 14:09):** Played `5F BOUTA(D)ES` (61) vs. Optimal `5F BOUTA(D)ES` (61). Played 5F BOUTA(D)ES for 61 points with an empty leave, finding the optimal bingo.
- **Turn 6 (`CEFLNOO` — Small (1.3%, -0.9 eq) | Clock: 12:05):** Played `4J F(a)NO` (23) vs. Optimal `B6 FO(O)` (21). Played 4J F(a)NO for 23 points, a small inaccuracy compared to B6 FO(O).
- **Turn 7 (`CEEILNO` — Large (22.0%, -55.7 eq) | Clock: 10:15):** Played `2J C(H)IEL` (32) vs. Optimal `O1 CINEOLE(S)` (83). Played 2J C(H)IEL for 32 points, committing a large mistake by missing the O1 CINEOLE(S) bingo.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>O1 CINEOLE(S)</code> (83) | Rack: <code>CEEILNO</code></summary>

  ![Turn 7 Board: O1 CINEOLE(S)](../boards/turn-07-O1-CINEOLES.svg)

  </details>

- **Turn 8 (`AAENNNO` — Medium (5.9%) | Clock: 8:50):** Played `1M NAN` (13) vs. Optimal `13A EON(I)AN` (12). Played 1M NAN for 13 points, constituting a medium mistake by mishandling the AAENNNO rack.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>13A EON(I)AN</code> (12) | Rack: <code>AAENNNO</code></summary>

  ![Turn 8 Board: 13A EON(I)AN](../boards/turn-08-13A-EONIAN.svg)

  </details>

- **Turn 9 (`AAAEENO` — Medium (4.6%) | Clock: 7:41):** Played `9A ANA` (16) vs. Optimal `4C ANOA` (12). Played 9A ANA for 16 points, representing a medium mistake that failed to optimize the AAAEENO rack.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>4C ANOA</code> (12) | Rack: <code>AAAEENO</code></summary>

  ![Turn 9 Board: 4C ANOA](../boards/turn-09-4C-ANOA.svg)

  </details>

- **Turn 10 (`AEEELOU` — Small (1.3%, -11.7 eq) | Clock: 6:31):** Played `14G OLEA` (23) vs. Optimal `12J (C)OULEE` (18). Played 14G OLEA for 23 points, a small inaccuracy compared to 12J (C)OULEE.
- **Turn 11 (`EELRSUY` — Suboptimal (0.4%, +1.8 eq) | Clock: 5:45):** Played `6F YE` (30) vs. Optimal `15J SURELY` (46). Played 6F YE for 30 points with leave ELRSU, making an acceptable pre-endgame scoring choice.
- **Turn 12 (`ELLRSTU` — Optimal | Clock: 2:19 (Time Trouble)):** Played `14B L(I)S` (25) vs. Optimal `15J SUTLER` (37). Played 14B L(I)S for 25 points while under time trouble with 2:19 left on the clock.
- **Turn 13 (`ELRTTU` — Suboptimal (+28 pts, -28.0 eq)):** Played `12D (J)UTT(Y)` (15) vs. Optimal `3C TUTEL(A)R` (18). Played 12D (J)UTT(Y) for 15 points in the endgame, securing a valid scoring option.
- **Turn 14 (`ELR` — Suboptimal (+3 pts, -3.0 eq)):** Played `3F RE(A)L` (6) vs. Optimal `A8 (HA)LER` (9). Played 3F RE(A)L for 6 points to close out the final board position cleanly.
