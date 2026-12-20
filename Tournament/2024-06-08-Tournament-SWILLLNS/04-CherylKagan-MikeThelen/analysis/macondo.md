# Scrabble Game Analysis: Cheryl Kagan vs. Mike Thelen

- **Final Score:** Cheryl Kagan 393 – Mike Thelen 401
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 4 | 5.3% | 3/1/6 | 7.10 | 1287 | 3 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (81) | `?ADORWX` | `10H (T)AX` (26, lv `?DORW`) | `I12 OX` (22, lv `?ADRW`) | 0.4% | Small | 23:13 |
| 2 | MikeThelen | Early (73) | `?DEHORW` | `K2 HEaDWOR(D)` (80) | `K2 HEaDWOR(D)` (80) | 0.0% | - | 21:04 |
| 3 | MikeThelen | Early (60) | `GINSSUV` | `8K (R)UNGS` (21, lv `ISV`) | `L1 VINS` (31, lv `GSU`) | 7.7% | Large | 16:50 |
| 4 | MikeThelen | Early (53) | `ABIJSTU` | `D10 (F)UJI` (28, lv `ABST`) | `2J B(H)AJI` (46, lv `STU`) | 10.4% | Large | - |
| 5 | MikeThelen | Middle (47) | `ABEOSTU` | `5F BOUTA(D)ES` (61) | `5F BOUTA(D)ES` (61) | 0.0% | - | 14:09 |
| 6 | MikeThelen | Middle (40) | `CEFLNOO` | `4J F(a)NO` (23, lv `CELO`) | `4J F(a)NO` (23, lv `CELO`) | 0.0% | - | 12:05 |
| 7 | MikeThelen | Middle (33) | `CEEILNO` | `2J C(H)IEL` (32, lv `ENO`) | `O1 CINEOLE(S)` (83) | 23.8% | Large | 10:15 |
| 8 | MikeThelen | Middle (25) | `AAENNNO` | `1M NAN` (13, lv `AENO`) | `4A ANNONA` (18, lv `E`) | 6.2% | Medium | 8:50 |
| 9 | MikeThelen | Middle (20) | `AAAEENO` | `9A ANA` (16, lv `AEEO`) | `4C ANOA` (12, lv `AEE`) | 0.7% | Small | 7:41 |
| 10 | MikeThelen | Middle (14) | `AEEELOU` | `14G OLEA` (23, lv `EEU`) | `12J (C)OULEE` (18, lv `AE`) | 14.7% | Large | 6:31 |
| 11 | MikeThelen | EarlyPE (6) | `EELRSUY` | `6F YE` (30, lv `ELRSU`) | `6F YE` (30, lv `ELRSU`) | 0.0% | - | 5:45 |
| 12 | MikeThelen | PEG (1) | `ELLRSTU` | `14B L(I)S` (25, lv `ELRTU`) | `15J SUTLER` (37, lv `L`) | 0.0% (+16) | Large | ⏱️ 2:19 |
| 13 | MikeThelen | Endgame (0) | `ELRTTU` | `12D (J)UTT(Y)` (15) | `3C TUTEL(A)R` (18) | +28 pts | Large | - |
| 14 | MikeThelen | Endgame (0) | `ELR` | `3F RE(A)L` (6) | `A8 (HA)LER` (9) | +3 pts | Small | - |

---

## High-Level Summary

MikeThelen defeated Cheryl Kagan 401-393 in a game characterized by severe technical inaccuracies, registering 6 large mistakes, 1 medium mistake, and an estimated ELO of 1287. Despite holding a winning position through strong mid-game control, poor tile management in the pre-endgame and endgame severely compressed the win probability. The player accumulated a mistake index of 7.1, indicating persistent conversion errors across multiple phases of the match.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-scoring leave preservation over defensive dumps, as seen on turn 3 when playing RUNGS instead of VINS, which severely degraded equity.
2. Calculate board-wide bingo potential fully before committing to low-scoring defensive maneuvers; missing CINEOLE(S) on turn 7 surrendered a massive equity lead.
3. Manage the clock effectively to avoid unforced tactical errors in the pre-endgame, where spending 206 seconds on turn 12 led to playing L(I)S instead of SUTLER.

## Clock & Time-Trouble Review

The player burned significant clock time on complex turns earlier in the match, leaving only 2:19 remaining by turn 12 and entering time trouble. This time pressure directly contributed to the heavy endgame conversion errors on turns 12 and 13.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`?ADORWX` — Small (0.4%, -1.3 eq) | Clock: 23:13):** Played `10H (T)AX` (26) vs. Optimal `I12 OX` (22). Played 10H (T)AX for 26 leaving ?DORW instead of the slightly better I12 OX, a minor inaccuracy in tile valuation.
- **Turn 2 (`?DEHORW` — Optimal | Clock: 21:04):** Played `K2 HEaDWOR(D)` (80) vs. Optimal `K2 HEaDWOR(D)` (80). Played K2 HEaDWOR(D) for 80 with an optimal bingo conversion, emptying the rack cleanly.
- **Turn 3 (`GINSSUV` — Large (7.7%, -14.8 eq) | Clock: 16:50):** Played `8K (R)UNGS` (21) vs. Optimal `L1 VINS` (31). Played 8K (R)UNGS for 21, a large mistake that lost 7.71% win equity compared to L1 Vins by failing to balance the rack effectively.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>L1 VINS</code> (31) | Rack: <code>GINSSUV</code></summary>

  ![Turn 3 Board: L1 VINS](../boards/turn-03-L1-VINS.svg)

  </details>

- **Turn 4 (`ABIJSTU` — Large (10.4%, -21.3 eq)):** Played `D10 (F)UJI` (28) vs. Optimal `2J B(H)AJI` (46). Played D10 (F)UJI for 28, dropping 10.39% equity by ignoring the higher-scoring 2J B(H)AJI setup.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>2J B(H)AJI</code> (46) | Rack: <code>ABIJSTU</code></summary>

  ![Turn 4 Board: 2J B(H)AJI](../boards/turn-04-2J-BHAJI.svg)

  </details>

- **Turn 5 (`ABEOSTU` — Optimal | Clock: 14:09):** Played `5F BOUTA(D)ES` (61) vs. Optimal `5F BOUTA(D)ES` (61). Played 5F BOUTA(D)ES for 61, an optimal bingo that correctly utilized the board to empty the rack.
- **Turn 6 (`CEFLNOO` — Optimal | Clock: 12:05):** Played `4J F(a)NO` (23) vs. Optimal `4J F(a)NO` (23). Played 4J F(a)NO for 23, preserving a workable CELO leave in a standard exchange-or-play spot.
- **Turn 7 (`CEEILNO` — Large (23.8%, -59.8 eq) | Clock: 10:15):** Played `2J C(H)IEL` (32) vs. Optimal `O1 CINEOLE(S)` (83). Played 2J C(H)IEL for 32, a large error costing 23.78% win equity by missing the O1 CINEOLE(S) bingo.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>O1 CINEOLE(S)</code> (83) | Rack: <code>CEEILNO</code></summary>

  ![Turn 7 Board: O1 CINEOLE(S)](../boards/turn-07-O1-CINEOLES.svg)

  </details>

- **Turn 8 (`AAENNNO` — Medium (6.2%, -9.5 eq) | Clock: 8:50):** Played `1M NAN` (13) vs. Optimal `4A ANNONA` (18). Played 1M NAN for 13, a medium mistake that failed to optimize the ANNONA line for maximum score and leave control.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>4A ANNONA</code> (18) | Rack: <code>AAENNNO</code></summary>

  ![Turn 8 Board: 4A ANNONA](../boards/turn-08-4A-ANNONA.svg)

  </details>

- **Turn 9 (`AAAEENO` — Small (0.7%, -3.0 eq) | Clock: 7:41):** Played `9A ANA` (16) vs. Optimal `4C ANOA` (12). Played 9A ANA for 16, a minor scoring inaccuracy compared to 4C ANOA.
- **Turn 10 (`AEEELOU` — Large (14.7%, -23.3 eq) | Clock: 6:31):** Played `14G OLEA` (23) vs. Optimal `12J (C)OULEE` (18). Played 14G OLEA for 23, a large mistake dropping 14.75% equity by missing the defensive block 12J (C)OULEE.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>12J (C)OULEE</code> (18) | Rack: <code>AEEELOU</code></summary>

  ![Turn 10 Board: 12J (C)OULEE](../boards/turn-10-12J-COULEE.svg)

  </details>

- **Turn 11 (`EELRSUY` — Optimal | Clock: 5:45):** Played `6F YE` (30) vs. Optimal `6F YE` (30). Played 6F YE for 30, maintaining a strong win probability and retaining flexibility for the transition.
- **Turn 12 (`ELLRSTU` — Large (0.0% (+16), -15.9 eq) | Clock: 2:19 (Time Trouble)):** Played `14B L(I)S` (25) vs. Optimal `15J SUTLER` (37). Played 14B L(I)S for 25 under time trouble, missing 15.88 equity by failing to play the pre-endgame SUTLER.

  <details>
  <summary>Board on Turn 12 — Optimal: <code>15J SUTLER</code> (37) | Rack: <code>ELLRSTU</code></summary>

  ![Turn 12 Board: 15J SUTLER](../boards/turn-12-15J-SUTLER.svg)

  </details>

- **Turn 13 (`ELRTTU` — Large (+28 pts)):** Played `12D (J)UTT(Y)` (15) vs. Optimal `3C TUTEL(A)R` (18). Played 12D (J)UTT(Y) for 15 in the endgame, bleeding 28 spread compared to the optimal TUTEL(A)R line.

  <details>
  <summary>Board on Turn 13 — Optimal: <code>3C TUTEL(A)R</code> (18) | Rack: <code>ELRTTU</code></summary>

  ![Turn 13 Board: 3C TUTEL(A)R](../boards/turn-13-3C-TUTELAR.svg)

  </details>

- **Turn 14 (`ELR` — Small (+3 pts)):** Played `3F RE(A)L` (6) vs. Optimal `A8 (HA)LER` (9). Played 3F RE(A)L for 6 to close out the board, conceding a minor 3-spread loss against the optimal endgame continuation.
