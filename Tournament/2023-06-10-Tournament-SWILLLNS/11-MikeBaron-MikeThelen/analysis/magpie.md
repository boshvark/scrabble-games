# Scrabble Game Analysis: Mike Baron vs. Mike Thelen

- **Final Score:** Mike Baron 387 – Mike Thelen 345
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 4 | 7.0% | 2/2/5 | 6.40 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (80) | `CEIIOTU` | `E5 IOT(A)` (8) | `D4 COUT(H)IE` (24, lv `I`) | 9.7% | Large | - |
| 2 | MikeThelen | Early (73) | `CEEINQU` | `D2 CINQ` (41) | `10A QUE(R)CINE` (73) | 20.6% | Large | 18:47 |
| 3 | MikeThelen | Early (65) | `DDEENUU` | `2B UN(C)UED*` (0) | `2B DU(C)E` (14, lv `DENU`) | 15.2% | Large | 16:50 |
| 4 | MikeThelen | Early (54) | `ADEEIRW` | `K1 (A)REAWIDE*` (0) | `11A WAI(T)ERED` (74) | 22.3% | Large | 15:42 |
| 5 | MikeThelen | Middle (43) | `ABFINOO` | `F6 FO(G)` (30, lv `ABINO`) | `F6 FO(G)` (30, lv `ABINO`) | 0.0% | - | 14:44 |
| 6 | MikeThelen | Middle (38) | `ABHINNO` | `7K (D)AH` (29) | `L4 HON` (29, lv `ABIN`) | 6.7% | Medium | 14:19 |
| 7 | MikeThelen | Middle (33) | `ABINNOS` | `4J N(A)B` (10) | `10N BA` (21, lv `INNOS`) | 5.1% | Medium | - |
| 8 | MikeThelen | Middle (24) | `AIMNOSV` | `H3 VIM` (13) | `10J VIS` (25, lv `AMNO`) | 2.0% | Small | - |
| 9 | MikeThelen | Middle (19) | `AALNOSV` | `10B VA(R)` (14) | `14B AVOS` (21, lv `ALN`) | 2.1% | Small | 6:44 |
| 10 | MikeThelen | Middle (13) | `AGLNOSS` | `10N GO` (15, lv `ALNSS`) | `14E SLOGANS` (69) | 7.6% | Large | 5:22 |
| 11 | MikeThelen | EarlyPE (6) | `AAILNSS` | `1A A(J)I` (32) | `11H SALINAS` (69) | 0.0% | - | 5:04 |
| 12 | MikeThelen | EarlyPE (2) | `AILNRSS` | `11I SNAILS` (17) | `L6 S(AXE)S` (14, lv `AILNR`) | 0.0% | - | 3:10 |
| 13 | MikeThelen | Endgame (0) | `EPR` | `F10 REP` (24) | `F10 REP` (24) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen lost to Mike Baron 345 to 387, recording a high mistake index of 6.4 with multiple large errors and two risky unchallenged phonies. The performance suffered from failing to convert major board opportunities, missing multiple high-scoring bingos, and sacrificing significant equity in the middle game. Despite strong execution in the late pre-endgame, the cumulative tactical lapses proved decisive.

## Key Mistake Patterns & Top Takeaways

1. Prioritize candidate moves that maximize board control and scoring potential, as missing open triple lanes like WAI(T)ERED on turn 4 and SLOGANS on turn 10 immediately drains win equity.
2. Avoid playing risky unchallenged phonies such as UN(C)UED* on turn 3 and (A)REAWIDE* on turn 4, which resulted in lost turns and severe equity drops when evaluated as successfully challenged off.
3. Manage tile tracking and rack management carefully in the pre-endgame to ensure bingos like SALINAS on turn 11 are identified rather than settling for defensive low-scoring plays.

## Clock & Time-Trouble Review

Clock usage was steady overall, with ample time remaining through most of the middle game, dropping to 3:10 by turn 12. No moves were made under formal time trouble (<= 3:00 left), indicating that inaccuracies stemmed from calculation errors rather than severe clock pressure.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`CEIIOTU` — Large (9.7%)):** Played `E5 IOT(A)` (8) vs. Optimal `D4 COUT(H)IE` (24). Played E5 IOT(A) for 8 points instead of the far superior D4 COUT(H)IE for 24, missing an opportunity to utilize the board and retain better rack flexibility.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>D4 COUT(H)IE</code> (24) | Rack: <code>CEIIOTU</code></summary>

  ![Turn 1 Board: D4 COUT(H)IE](../boards/turn-01-D4-COUTHIE.svg)

  </details>

- **Turn 2 (`CEEINQU` — Large (20.6%) | Clock: 18:47):** Played `D2 CINQ` (41) vs. Optimal `10A QUE(R)CINE` (73). Opted for D2 CINQ for 41 points over the optimal 10A QUE(R)CINE for 73, missing a high-scoring bingo and leaving a heavy Q-holding unpunished.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>10A QUE(R)CINE</code> (73) | Rack: <code>CEEINQU</code></summary>

  ![Turn 2 Board: 10A QUE(R)CINE](../boards/turn-02-10A-QUERCINE.svg)

  </details>

- **Turn 3 (`DDEENUU` — Large (15.2%) | Clock: 16:50):** Played `2B UN(C)UED*` (0) vs. Optimal `2B DU(C)E` (14). Played 2B UN(C)UED* for 0 points, a risky unchallenged phony that stayed on the board and was treated as challenged off by MAGPIE.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>2B DU(C)E</code> (14) | Rack: <code>DDEENUU</code></summary>

  ![Turn 3 Board: 2B DU(C)E](../boards/turn-03-2B-DUCE.svg)

  </details>

- **Turn 4 (`ADEEIRW` — Large (22.3%) | Clock: 15:42):** Played `K1 (A)REAWIDE*` (0) vs. Optimal `11A WAI(T)ERED` (74). Played K1 (A)REAWIDE* for 0 points, another risky unchallenged phony instead of taking 11A WAI(T)ERED for 74 points.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>11A WAI(T)ERED</code> (74) | Rack: <code>ADEEIRW</code></summary>

  ![Turn 4 Board: 11A WAI(T)ERED](../boards/turn-04-11A-WAITERED.svg)

  </details>

- **Turn 5 (`ABFINOO` — Optimal | Clock: 14:44):** Played `F6 FO(G)` (30) vs. Optimal `F6 FO(G)` (30). Played F6 FO(G) for 30 points, matching the optimal move to shed duplicates while maintaining a balanced ABINO leave.
- **Turn 6 (`ABHINNO` — Medium (6.7%) | Clock: 14:19):** Played `7K (D)AH` (29) vs. Optimal `L4 HON` (29). Played 7K (D)AH for 29 points, a medium mistake compared to L4 HON which offered superior board positioning and leave structure.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>L4 HON</code> (29) | Rack: <code>ABHINNO</code></summary>

  ![Turn 6 Board: L4 HON](../boards/turn-06-L4-HON.svg)

  </details>

- **Turn 7 (`ABINNOS` — Medium (5.1%)):** Played `4J N(A)B` (10) vs. Optimal `10N BA` (21). Played 4J N(A)B for 10 points, missing the chance to play 10N BA or 14B BONSAI for better scoring and board leverage.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>10N BA</code> (21) | Rack: <code>ABINNOS</code></summary>

  ![Turn 7 Board: 10N BA](../boards/turn-07-10N-BA.svg)

  </details>

- **Turn 8 (`AIMNOSV` — Small (2.0%)):** Played `H3 VIM` (13) vs. Optimal `10J VIS` (25). Played H3 VIM for 13 points, a small inaccuracy compared to 10J VIS for 25 points that better preserved the AMNO leave.
- **Turn 9 (`AALNOSV` — Small (2.1%) | Clock: 6:44):** Played `10B VA(R)` (14) vs. Optimal `14B AVOS` (21). Played 10B VA(R) for 14 points, a minor deviation from 14B AVOS for 21 points which managed the ALN leave more effectively.
- **Turn 10 (`AGLNOSS` — Large (7.6%, -47.3 eq) | Clock: 5:22):** Played `10N GO` (15) vs. Optimal `14E SLOGANS` (69). Played 10N GO for 15 points, missing a massive bingo opportunity with 14E SLOGANS for 69 points.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>14E SLOGANS</code> (69) | Rack: <code>AGLNOSS</code></summary>

  ![Turn 10 Board: 14E SLOGANS](../boards/turn-10-14E-SLOGANS.svg)

  </details>

- **Turn 11 (`AAILNSS` — Optimal | Clock: 5:04):** Played `1A A(J)I` (32) vs. Optimal `11H SALINAS` (69). Played 1A A(J)I for 32 points, securing a solid score in the pre-endgame phase while avoiding the optimal 11H SALINAS bingo.
- **Turn 12 (`AILNRSS` — Optimal | Clock: 3:10):** Played `11I SNAILS` (17) vs. Optimal `L6 S(AXE)S` (14). Played 11I SNAILS for 17 points, an optimal tight pre-endgame placement that maintained board control.
- **Turn 13 (`EPR` — Optimal):** Played `F10 REP` (24) vs. Optimal `F10 REP` (24). Played F10 REP for 24 points, cleanly closing out the endgame with the exact optimal move.
