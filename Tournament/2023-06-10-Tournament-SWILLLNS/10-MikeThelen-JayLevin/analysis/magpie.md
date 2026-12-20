# Scrabble Game Analysis: Mike Thelen vs. Jay Levin

- **Final Score:** Mike Thelen 387 – Jay Levin 409
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 16 | 3 | 3.1% | 5/3/2 | 4.50 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `EIINOTU` | `8F ETUI` (8) | `(exch IOU)` (0, lv `EINT`) | 3.0% | Medium | 24:15 |
| 2 | MikeThelen | Early (76) | `ADIMNOY` | `H1 MONY` (52, lv `ADI`) | `H1 DYNAMO` (52, lv `I`) | 0.6% | Small | - |
| 3 | MikeThelen | Early (70) | `ADIIKRV` | `7I KIR` (23) | `7I KIVA` (27, lv `DIR`) | 3.5% | Medium | - |
| 4 | MikeThelen | Early (64) | `AADIRVV` | `9I DIVA` (20, lv `ARV`) | `K2 VARI(ER)` (18, lv `ADV`) | 2.2% | Small | - |
| 5 | MikeThelen | Early (56) | `AAIRRSV` | `K3 RAV(ER)` (16, lv `AIRS`) | `10L VAR` (17, lv `AIRS`) | 1.4% | Small | 12:59 |
| 6 | MikeThelen | Early (51) | `AAFIRSW` | `K9 (V)AW` (18, lv `AFIRS`) | `10C WAIFS` (29, lv `AR`) | 0.7% | Small | 11:09 |
| 7 | MikeThelen | Middle (46) | `AAEFIRS` | `J9 (I)F` (26) | `4K (A)FAR` (26, lv `AEIS`) | 7.8% | Large | - |
| 8 | MikeThelen | Middle (38) | `AAEIRSS` | `H12 (H)AES` (21, lv `AIRS`) | `H12 (H)AES` (21, lv `AIRS`) | 0.0% | - | - |
| 9 | MikeThelen | Middle (31) | `AINPRSZ` | `N7 P(H)IZ` (38, lv `ANRS`) | `O12 SPAZ` (59, lv `INR`) | 5.8% | Medium | 6:31 |
| 10 | MikeThelen | Middle (24) | `AEINRSU` | `15A ANURESI(S)` (77) | `15A ANURESI(S)` (77) | 0.0% | - | 6:00 |
| 11 | MikeThelen | Middle (15) | `EEENPTU` | `M11 T(E)PEE` (14, lv `ENU`) | `L1 P(LI)E` (22, lv `EENTU`) | 1.5% | Small | 4:48 |
| 12 | MikeThelen | EarlyPE (6) | `ENOOOQU` | `D11 QUE(ER)` (28) | `4J N(A)E` (14, lv `OOOQU`) | 22.7% | Large | - |
| 13 | MikeThelen | Endgame (0) | `LNOOOST` | `4J L(A)T` (14, lv `NOOOS`) | `4J L(A)T` (14, lv `NOOOS`) | 0.0% | - | ⏱️ 1:31 |
| 13 | MikeThelen | Endgame (0) | `NOOOS` | `O5 NOO(N)` (8, lv `OS`) | `F10 OS` (20, lv `NOO`) | +7 pts | None | - |
| 14 | MikeThelen | Endgame (0) | `OS` | `1G O(MA)` (5, lv `S`) | `O1 OS` (14) | +12 pts | None | - |
| 15 | MikeThelen | Endgame (0) | `S` | `11D (Qi)S` (11) | `10J (FA)S` (12) | +1 pts | None | ⏱️ 0:10 |

---

## High-Level Summary

MikeThelen lost a close match to Jay Levin 409-387 across 16 turns. Engine metrics indicate a subpar performance with a mistake index of 4.5, featuring two large errors and three medium inaccuracies. Costly execution lapses in the middle game and pre-endgame squandered winning equity.

## Key Mistake Patterns & Top Takeaways

1. Prioritize exchanges over dumping awkward vowels like IOU on an unformed board, as seen on turn 1.
2. Manage pre-endgame tile tracking and power-tile retention carefully to avoid catastrophic win-prob drops like the Q-dump on turn 12.
3. Monitor clock pressure entering the endgame to prevent valuation errors during time trouble.

## Clock & Time-Trouble Review

Clock management deteriorated severely in the pre-endgame and endgame phases, culminating in time trouble below 1:31 remaining by turn 13 and dropping to 10 seconds on the final play. Heavy time expenditure earlier in the game directly contributed to endgame inaccuracy.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EIINOTU` — Medium (3.0%) | Clock: 24:15):** Played `8F ETUI` (8) vs. Optimal `(exch IOU)` (0). Playing 8F ETUI for 8 points wastes the EIINOTU rack when an immediate exchange of IOU preserves structural flexibility.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>(exch IOU)</code> (0) | Rack: <code>EIINOTU</code></summary>

  ![Turn 1 Board: (exch IOU)](../boards/turn-01-exch-IOU.svg)

  </details>

- **Turn 2 (`ADIMNOY` — Small (0.6%, -2.0 eq)):** Played `H1 MONY` (52) vs. Optimal `H1 DYNAMO` (52). H1 MONY scores 52 and retains ADI, though the engine preferred DYNAMO for board control and full use of the rack.
- **Turn 3 (`ADIIKRV` — Medium (3.5%)):** Played `7I KIR` (23) vs. Optimal `7I KIVA` (27). 7I KIR scores 23, but KIVA was superior by 4 points and maintained a better defensive leave.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>7I KIVA</code> (27) | Rack: <code>ADIIKRV</code></summary>

  ![Turn 3 Board: 7I KIVA](../boards/turn-03-7I-KIVA.svg)

  </details>

- **Turn 4 (`AADIRVV` — Small (2.2%, -4.8 eq)):** Played `9I DIVA` (20) vs. Optimal `K2 VARI(ER)` (18). 9I DIVA plays out a heavy duplication of V tiles for 20 points, missing the defensive posture of K2 VARI(ER).
- **Turn 5 (`AAIRRSV` — Small (1.4%, -3.2 eq) | Clock: 12:59):** Played `K3 RAV(ER)` (16) vs. Optimal `10L VAR` (17). K3 RAV(ER) trades minor scoring for a mediocre leave, burning substantial clock time (676 seconds) for a small accuracy loss.
- **Turn 6 (`AAFIRSW` — Small (0.7%, -1.5 eq) | Clock: 11:09):** Played `K9 (V)AW` (18) vs. Optimal `10C WAIFS` (29). K9 (V)AW secures 18 points while retaining AFIRS, though 10C WAIFS offered significantly more offensive output.
- **Turn 7 (`AAEFIRS` — Large (7.8%)):** Played `J9 (I)F` (26) vs. Optimal `4K (A)FAR` (26). J9 (I)F is a large strategic error costing 7.75% win equity by failing to utilize the board aggressively with 4K (A)FAR.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>4K (A)FAR</code> (26) | Rack: <code>AAEFIRS</code></summary>

  ![Turn 7 Board: 4K (A)FAR](../boards/turn-07-4K-AFAR.svg)

  </details>

- **Turn 8 (`AAEIRSS` — Optimal):** Played `H12 (H)AES` (21) vs. Optimal `H12 (H)AES` (21). H12 (H)AES correctly mirrors the optimal engine line, maintaining parity on a congested board.
- **Turn 9 (`AINPRSZ` — Medium (5.8%, -10.1 eq) | Clock: 6:31):** Played `N7 P(H)IZ` (38) vs. Optimal `O12 SPAZ` (59). N7 P(H)IZ scores 38 but misses the stronger O12 SPAZ line which maximizes scoring and board leverage.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>O12 SPAZ</code> (59) | Rack: <code>AINPRSZ</code></summary>

  ![Turn 9 Board: O12 SPAZ](../boards/turn-09-O12-SPAZ.svg)

  </details>

- **Turn 10 (`AEINRSU` — Optimal | Clock: 6:00):** Played `15A ANURESI(S)` (77) vs. Optimal `15A ANURESI(S)` (77). 15A ANURESI(S) is an optimal bingo execution yielding 77 points and clearing the rack entirely.
- **Turn 11 (`EEENPTU` — Small (1.5%, -10.9 eq) | Clock: 4:48):** Played `M11 T(E)PEE` (14) vs. Optimal `L1 P(LI)E` (22). M11 T(E)PEE scores 14 points, yielding ground to L1 P(LI)E which generated superior equity in the late-middle phase.
- **Turn 12 (`ENOOOQU` — Large (22.7%)):** Played `D11 QUE(ER)` (28) vs. Optimal `4J N(A)E` (14). D11 QUE(ER) represents a large 22.7% win-probability swing error, mishandling the Q versus conservative board alternatives.

  <details>
  <summary>Board on Turn 12 — Optimal: <code>4J N(A)E</code> (14) | Rack: <code>ENOOOQU</code></summary>

  ![Turn 12 Board: 4J N(A)E](../boards/turn-12-4J-NAE.svg)

  </details>

- **Turn 13 (`LNOOOST` — Optimal | Clock: 1:31 (Time Trouble)):** Played `4J L(A)T` (14) vs. Optimal `4J L(A)T` (14). 4J L(A)T correctly initiates the endgame sequence under mounting clock pressure.
- **Turn 13 (`NOOOS` — Suboptimal (+7 pts, -7.0 eq)):** Played `O5 NOO(N)` (8) vs. Optimal `F10 OS` (20). O5 NOO(N) drops 8 points in the endgame, foregoing the higher-scoring F10 OS conversion.
- **Turn 14 (`OS` — Suboptimal (+12 pts, -12.0 eq)):** Played `1G O(MA)` (5) vs. Optimal `O1 OS` (14). 1G O(MA) plays for 5 points, missing the tighter O1 OS endgame closure.
- **Turn 15 (`S` — Suboptimal (+1 pts, -1.0 eq) | Clock: 0:10 (Time Trouble)):** Played `11D (Qi)S` (11) vs. Optimal `10J (FA)S` (12). 11D (Qi)S concludes the match under severe time trouble (10 seconds remaining), matching optimal endgame valuation closely.
