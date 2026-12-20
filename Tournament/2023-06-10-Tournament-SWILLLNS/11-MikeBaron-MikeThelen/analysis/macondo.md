# Scrabble Game Analysis: Mike Baron vs. Mike Thelen

- **Final Score:** Mike Baron 387 – Mike Thelen 345
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 4 | 4.6% | 3/3/3 | 5.10 | 1537 | 3 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (80) | `CEIIOTU` | `E5 IOT(A)` (8, lv `CEIU`) | `D4 COUT(H)IE` (24, lv `I`) | 9.6% | Large | - |
| 2 | MikeThelen | Early (73) | `CEEINQU` | `D2 CINQ` (41, lv `EEU`) | `10A QUE(R)CINE` (73) | 19.9% | Large | 18:47 |
| 3 | MikeThelen | Early (65) | `DDEENUU` | `2B UN(C)UED` (22, lv `DE`) | `2B UN(C)UED` (22, lv `DE`) | 0.0% | - | 16:50 |
| 4 | MikeThelen | Early (54) | `ADEEIRW` | `K1 (A)REAWIDE` (74) | `K1 (A)REAWIDE` (74) | 0.0% | - | 15:42 |
| 5 | MikeThelen | Middle (43) | `ABFINOO` | `F6 FO(G)` (30, lv `ABINO`) | `F6 FO(G)` (30, lv `ABINO`) | 0.0% | - | 14:44 |
| 6 | MikeThelen | Middle (38) | `ABHINNO` | `7K (D)AH` (29, lv `BINNO`) | `L4 HON` (29, lv `ABIN`) | 5.6% | Medium | 14:19 |
| 7 | MikeThelen | Middle (33) | `ABINNOS` | `4J N(A)B` (10, lv `AINOS`) | `L4 BO` (21, lv `AINNS`) | 6.5% | Medium | - |
| 8 | MikeThelen | Middle (24) | `AIMNOSV` | `H3 VIM` (13, lv `ANOS`) | `10J VIS` (25, lv `AMNO`) | 2.8% | Small | - |
| 9 | MikeThelen | Middle (19) | `AALNOSV` | `10B VA(R)` (14, lv `ALNOS`) | `14A OVALS` (23, lv `AN`) | 2.0% | Small | 6:44 |
| 10 | MikeThelen | Middle (13) | `AGLNOSS` | `10N GO` (15, lv `ALNSS`) | `14E SLOGANS` (69) | 7.4% | Large | 5:22 |
| 11 | MikeThelen | EarlyPE (6) | `AAILNSS` | `1A A(J)I` (32, lv `ALNSS`) | `F10 ANSA` (26, lv `ILS`) | 1.1% | Small | 5:04 |
| 12 | MikeThelen | EarlyPE (2) | `AILNRSS` | `11I SNAILS` (17, lv `R`) | `10I SAIL` (31, lv `NRS`) | +14 pts | Medium | 3:10 |
| 13 | MikeThelen | Endgame (0) | `EPR` | `F10 REP` (24) | `F10 REP` (24) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen lost to Mike Baron 345 to 387, registering an estimated ELO of 1537 with nine total inaccuracies including three large mistakes. The player struggled with power tile management and missed multiple high-scoring opportunities, most notably failing to spot a 69-point bingo on turn 10. Accuracy dropped significantly in the middle and pre-endgame phases, resulting in a negative spread outcome.

## Key Mistake Patterns & Top Takeaways

1. Prioritize aggressive tracking and positioning for high-value power tiles like Q, as seen on turn 2 where failing to play QUERCINE forfeited substantial equity.
2. Verify potential bingo lines thoroughly in the late-middle game before dumping tiles for minimal scores, such as the missed SLOGANS on turn 10.
3. Optimize leave retention during pre-endgame transitions instead of making defensive, low-scoring blocks that surrender board control.

## Clock & Time-Trouble Review

Clock management was adequate overall, avoiding terminal time trouble with over three minutes remaining entering the final phase. However, heavy time investment on turn 9 preceded a large mistake on turn 10, indicating potential calculation fatigue.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`CEIIOTU` — Large (9.6%, -25.0 eq)):** Played `E5 IOT(A)` (8) vs. Optimal `D4 COUT(H)IE` (24). Playing E5 IOTA for 8 points dumps heavy vowel weight while missing COUTHIE for 24, severely mismanaging the opening rack.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>D4 COUT(H)IE</code> (24) | Rack: <code>CEIIOTU</code></summary>

  ![Turn 1 Board: D4 COUT(H)IE](../boards/turn-01-D4-COUTHIE.svg)

  </details>

- **Turn 2 (`CEEINQU` — Large (19.9%, -45.6 eq) | Clock: 18:47):** Played `D2 CINQ` (41) vs. Optimal `10A QUE(R)CINE` (73). Dropping D2 CINQ for 41 points avoids handling the Q awkwardly, but completely misses the optimal QUE(R)CINE bingo for 73.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>10A QUE(R)CINE</code> (73) | Rack: <code>CEEINQU</code></summary>

  ![Turn 2 Board: 10A QUE(R)CINE](../boards/turn-02-10A-QUERCINE.svg)

  </details>

- **Turn 3 (`DDEENUU` — Optimal | Clock: 16:50):** Played `2B UN(C)UED` (22) vs. Optimal `2B UN(C)UED` (22). Executing 2B UNCUED is a sound, matching optimal play that maintains a reasonable DE leave.
- **Turn 4 (`ADEEIRW` — Optimal | Clock: 15:42):** Played `K1 (A)REAWIDE` (74) vs. Optimal `K1 (A)REAWIDE` (74). Playing K1 AREAWIDE correctly unloads the bingo cleanly for 74 points and captures top equity.
- **Turn 5 (`ABFINOO` — Optimal | Clock: 14:44):** Played `F6 FO(G)` (30) vs. Optimal `F6 FO(G)` (30). F6 FOG secures 30 points as a standard, optimal middle-game linking play while retaining ABINO.
- **Turn 6 (`ABHINNO` — Medium (5.6%, -10.3 eq) | Clock: 14:19):** Played `7K (D)AH` (29) vs. Optimal `L4 HON` (29). Playing 7K DAH loses minor equity compared to L4 HON by mishandling consonant density on a crowded board.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>L4 HON</code> (29) | Rack: <code>ABHINNO</code></summary>

  ![Turn 6 Board: L4 HON](../boards/turn-06-L4-HON.svg)

  </details>

- **Turn 7 (`ABINNOS` — Medium (6.5%, -12.0 eq)):** Played `4J N(A)B` (10) vs. Optimal `L4 BO` (21). Dumping 4J NAB for 10 points is too defensive and fails to contest the board effectively relative to L4 BO.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>L4 BO</code> (21) | Rack: <code>ABINNOS</code></summary>

  ![Turn 7 Board: L4 BO](../boards/turn-07-L4-BO.svg)

  </details>

- **Turn 8 (`AIMNOSV` — Small (2.8%, -12.9 eq)):** Played `H3 VIM` (13) vs. Optimal `10J VIS` (25). H3 VIM scores 13 points, a slight sub-optimal choice compared to 10J VIS which captures more board territory.
- **Turn 9 (`AALNOSV` — Small (2.0%, -11.1 eq) | Clock: 6:44):** Played `10B VA(R)` (14) vs. Optimal `14A OVALS` (23). 10B VAR scores 14 points after extensive clock usage, missing the cleaner OVALS setup.
- **Turn 10 (`AGLNOSS` — Large (7.4%, -50.1 eq) | Clock: 5:22):** Played `10N GO` (15) vs. Optimal `14E SLOGANS` (69). Playing 10N GO for 15 points is a major error that misses the 69-point SLOGANS bingo, throwing away win equity.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>14E SLOGANS</code> (69) | Rack: <code>AGLNOSS</code></summary>

  ![Turn 10 Board: 14E SLOGANS](../boards/turn-10-14E-SLOGANS.svg)

  </details>

- **Turn 11 (`AAILNSS` — Small (1.1%, -12.0 eq) | Clock: 5:04):** Played `1A A(J)I` (32) vs. Optimal `F10 ANSA` (26). 1A AJI scores 32 points in the early pre-endgame, narrowly missing optimal scoring lines like F10 ANSA.
- **Turn 12 (`AILNRSS` — Medium (+14 pts, -14.3 eq) | Clock: 3:10):** Played `11I SNAILS` (17) vs. Optimal `10I SAIL` (31). 11I SNAILS scores 17 points, conceding board tempo compared to the higher-scoring 10I SAIL line.

  <details>
  <summary>Board on Turn 12 — Optimal: <code>10I SAIL</code> (31) | Rack: <code>AILNRSS</code></summary>

  ![Turn 12 Board: 10I SAIL](../boards/turn-12-10I-SAIL.svg)

  </details>

- **Turn 13 (`EPR` — Optimal):** Played `F10 REP` (24) vs. Optimal `F10 REP` (24). F10 REP is the standard, forced endgame-closing play to empty the rack.
