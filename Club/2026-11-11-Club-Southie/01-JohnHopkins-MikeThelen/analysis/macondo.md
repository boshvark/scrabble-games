# Scrabble Game Analysis: John Hopkins vs. Mike Thelen

- **Final Score:** John Hopkins 393 – Mike Thelen 386
- **Lexicon:** `WOW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 4 | 4.7% | 3/2/3 | 4.60 | 1600 | 2 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (81) | `ACEEMNT` | `E5 CEM(E)NTA` (44, lv `E`) | `7A CEMENTA` (77) | 11.2% | Large | 23:00 |
| 2 | MikeThelen | Early (71) | `EIIJOPT` | `D6 (D)O(W)IE` (17, lv `IJPT`) | `I7 JOE` (29, lv `IIPT`) | 4.5% | Medium | 20:00 |
| 3 | MikeThelen | Early (65) | `BIJNPST` | `C10 BINT` (21, lv `JPS`) | `I3 JIBS` (30, lv `NPT`) | 1.9% | Small | 20:00 |
| 4 | MikeThelen | Early (54) | `AIJPRSV` | `1G JA(W)` (39, lv `IPRSV`) | `1G JA(W)` (39, lv `IPRSV`) | 0.0% | - | 18:00 |
| 5 | MikeThelen | Middle (46) | `AIIPRSV` | `12A VI(N)A` (22, lv `IPRS`) | `12A VI(N)A` (22, lv `IPRS`) | 0.0% | - | 16:00 |
| 6 | MikeThelen | Middle (40) | `?GIPRRS` | `K1 PRI(G)GeRS` (72) | `K1 PRI(G)GeRS` (72) | 0.0% | - | 15:00 |
| 7 | MikeThelen | Middle (30) | `DEEEFIQ` | `3D FEE` (12, lv `DEIQ`) | `2K (R)EFED` (18, lv `EIQ`) | 0.4% | Small | - |
| 8 | MikeThelen | Middle (23) | `ADEIOQX` | `K10 AX` (47, lv `DEIOQ`) | `K10 AXED` (53, lv `IOQ`) | 4.9% | Medium | 11:00 |
| 9 | MikeThelen | Middle (17) | `DEIMOQT` | `A1 TEM(P)O` (27, lv `DIQ`) | `A4 (P)ODITE` (27, lv `MQ`) | 0.8% | Small | 9:00 |
| 10 | MikeThelen | Middle (9) | `DINOOQU` | `11B Q(I)` (22, lv `DINOOU`) | `(exch OOQU)` (0, lv `DIN`) | 9.2% | Large | 6:00 |
| 11 | MikeThelen | EarlyPE (5) | `DHINOOU` | `B1 OHI(A)` (30, lv `DNOU`) | `N1 (V)ODOU` (18, lv `HIN`) | 18.7% | Large | 3:53 |
| 12 | MikeThelen | Endgame (0) | `DEENOSU` | `O4 DONEES` (35) | `O4 DONEES` (35) | 0.0% | - | ⏱️ 0:30 |

---

## High-Level Summary

MikeThelen lost a close 393-386 game while registering a mistake index of 4.6 across three large errors, three medium errors, and three small errors. Performance was hindered by multiple unforced inaccuracies with power tiles and sub-optimal rack management in the mid-game and pre-endgame phases. Time management deteriorated late, culminating in a critical endgame clock crunch with 30 seconds remaining.

## Key Mistake Patterns & Top Takeaways

1. Prioritize top-line opening placements like CEMENTA over defensive or truncated sub-optimal scoring lines to maximize early equity and board control.
2. Recognize unplayable awkward clusters like DINOOQU and execute an immediate tile exchange rather than dumping power tiles for low scores.
3. Preserve correct endgame subtraction math and track out-tiles rigorously to avoid win-percentage bleed when entering the final phase under strict time limits.

## Clock & Time-Trouble Review

Clock usage was steady through the early and middle phases, but heavy time consumption on turn 8 and turn 12 led to severe time trouble. Entering the final turn with only 30 seconds remaining forced an anxious endgame sequence.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ACEEMNT` — Large (11.2%, -23.7 eq) | Clock: 23:00):** Played `E5 CEM(E)NTA` (44) vs. Optimal `7A CEMENTA` (77). Playing CEMENTA at E5 for 44 missed the optimal 7A CEMENTA for 77, sacrificing 23.73 equity and over 11 percentage points of win probability.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>7A CEMENTA</code> (77) | Rack: <code>ACEEMNT</code></summary>

  ![Turn 1 Board: 7A CEMENTA](../boards/turn-01-7A-CEMENTA.svg)

  </details>

- **Turn 2 (`EIIJOPT` — Medium (4.5%, -9.6 eq) | Clock: 20:00):** Played `D6 (D)O(W)IE` (17) vs. Optimal `I7 JOE` (29). DOWIE at D6 scored 17 points, whereas JOE at I7 was the engine choice to improve the IIPT leave and secure better board position.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>I7 JOE</code> (29) | Rack: <code>EIIJOPT</code></summary>

  ![Turn 2 Board: I7 JOE](../boards/turn-02-I7-JOE.svg)

  </details>

- **Turn 3 (`BIJNPST` — Small (1.9%, -3.8 eq) | Clock: 20:00):** Played `C10 BINT` (21) vs. Optimal `I3 JIBS` (30). BINT at C10 kept a JPS leave for 21 points, missing the slightly superior JIBS at I3 which left NPT.
- **Turn 4 (`AIJPRSV` — Optimal | Clock: 18:00):** Played `1G JA(W)` (39) vs. Optimal `1G JA(W)` (39). JAW at 1G was an optimal play, retaining a solid IPRSV leave on a difficult rack.
- **Turn 5 (`AIIPRSV` — Optimal | Clock: 16:00):** Played `12A VI(N)A` (22) vs. Optimal `12A VI(N)A` (22). VINA at 12A correctly matched the engine top choice, keeping the IPRS leave intact.
- **Turn 6 (`?GIPRRS` — Optimal | Clock: 15:00):** Played `K1 PRI(G)GeRS` (72) vs. Optimal `K1 PRI(G)GeRS` (72). PRIGGeRS at K1 capitalized on the blank tile for 72 points, executing the clear engine-recommended line.
- **Turn 7 (`DEEEFIQ` — Small (0.4%, -0.4 eq)):** Played `3D FEE` (12) vs. Optimal `2K (R)EFED` (18). FEE at 3D yielded 12 points with a DEIQ leave, falling slightly short of REFED at 2K which offered better scoring and leave equity.
- **Turn 8 (`ADEIOQX` — Medium (4.9%, -8.0 eq) | Clock: 11:00):** Played `K10 AX` (47) vs. Optimal `K10 AXED` (53). AX at K10 scored 47 points but missed AXED at 53, dropping equity by 8.03 points.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>K10 AXED</code> (53) | Rack: <code>ADEIOQX</code></summary>

  ![Turn 8 Board: K10 AXED](../boards/turn-08-K10-AXED.svg)

  </details>

- **Turn 9 (`DEIMOQT` — Small (0.8%, -1.2 eq) | Clock: 9:00):** Played `A1 TEM(P)O` (27) vs. Optimal `A4 (P)ODITE` (27). TEMPO at A1 scored 27 points, trailing the PODITE alternative at A4 which maintained a cleaner MQ leave.
- **Turn 10 (`DINOOQU` — Large (9.2%, -13.5 eq) | Clock: 6:00):** Played `11B Q(I)` (22) vs. Optimal `(exch OOQU)` (0). Playing QI at 11B dumped the Q into a poor spot for 22 points instead of executing an OOQU exchange to salvage rack balance.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>(exch OOQU)</code> (0) | Rack: <code>DINOOQU</code></summary>

  ![Turn 10 Board: (exch OOQU)](../boards/turn-10-exch-OOQU.svg)

  </details>

- **Turn 11 (`DHINOOU` — Large (18.7%, -11.6 eq) | Clock: 3:53):** Played `B1 OHI(A)` (30) vs. Optimal `N1 (V)ODOU` (18). OHIA at B1 scored 30 points on a pre-endgame board, but VODOU at N1 was the superior play for win probability and tactical leave.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>N1 (V)ODOU</code> (18) | Rack: <code>DHINOOU</code></summary>

  ![Turn 11 Board: N1 (V)ODOU](../boards/turn-11-N1-VODOU.svg)

  </details>

- **Turn 12 (`DEENOSU` — Optimal | Clock: 0:30 (Time Trouble)):** Played `O4 DONEES` (35) vs. Optimal `O4 DONEES` (35). DONEES at O4 for 35 points was played under heavy time trouble with only 30 seconds remaining, successfully executing the optimal endgame move.
