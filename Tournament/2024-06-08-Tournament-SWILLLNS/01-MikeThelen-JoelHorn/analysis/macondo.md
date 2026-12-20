# Scrabble Game Analysis: Mike Thelen vs. Joel Horn

- **Final Score:** Mike Thelen 412 – Joel Horn 508
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 4 | 2.0% | 4/4/1 | 3.80 | 1700 | 2 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `CFLRRTW` | `(exch CFLRRTW)` (0) | `(exch FLRW)` (0, lv `CRT`) | 1.9% | Small | 24:32 |
| 2 | MikeThelen | Early (79) | `AAEORRR` | `C7 R(O)AR` (6, lv `AEOR`) | `D8 (V)ARROA` (18, lv `ER`) | 3.6% | Medium | 22:36 |
| 3 | MikeThelen | Early (73) | `AAEEORT` | `9G AERO` (14, lv `AET`) | `D3 TOEA` (15, lv `AER`) | 2.3% | Small | - |
| 4 | MikeThelen | Early (63) | `ACDEEKT` | `O8 (R)ACKETED` (98) | `O8 (R)ETACKED` (104) | 2.8% | Small | 20:00 |
| 5 | MikeThelen | Early (53) | `ADEEPSU` | `L10 (Y)UP` (16, lv `ADEES`) | `N12 DUPE` (30, lv `AES`) | 4.8% | Medium | - |
| 6 | MikeThelen | Middle (44) | `?ADEEGS` | `15H DEGASsE(D)` (83) | `15H DEGASsE(D)` (83) | 0.0% | - | 15:28 |
| 7 | MikeThelen | Middle (34) | `DEENOTU` | `11K D(U)E` (14, lv `ENOTU`) | `M3 DUE` (20, lv `ENOT`) | 4.1% | Medium | 12:35 |
| 8 | MikeThelen | Middle (29) | `AENOQTU` | `10F QUA` (41, lv `ENOT`) | `D1 QUOTE` (53, lv `AN`) | 2.9% | Small | 10:52 |
| 9 | MikeThelen | Middle (20) | `AENOOT` | `10A AE(R)O` (6, lv `NOT`) | `E10 ATONE` (23, lv `O`) | 0.2% | Medium | 7:40 |
| 10 | MikeThelen | Middle (16) | `CEINOTZ` | `H1 ZINC(O)` (57, lv `EOT`) | `H1 ZINC(O)` (57, lv `EOT`) | 0.0% | - | 7:28 |
| 11 | MikeThelen | Middle (9) | `AEIOTUX` | `11D XU` (27, lv `AEIOT`) | `11D XU` (27, lv `AEIOT`) | 0.0% | - | - |
| 12 | MikeThelen | Endgame (0) | `AEHILOT` | `12C LOTA` (32) | `12A HELOT` (46) | +17 pts | Large | - |
| 13 | MikeThelen | Endgame (0) | `EHI` | `J1 HIE` (17) | `D3 HIE` (17) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen lost to Joel Horn 412-508 with an estimated ELO of 1700 and a mistake index of 3.8. The game featured four medium errors and one large error across thirteen turns. Suboptimal tile exchanges, inefficient scoring plays, and a critical endgame miscalculation contributed to the deficit.

## Key Mistake Patterns & Top Takeaways

1. Manage awkward consonant clusters by prioritizing balanced exchanges over passive clearing when board options are weak.
2. Calculate endgame point totals and Out-plays rigorously to prevent leaving high-value scoring options on the board.
3. Avoid dumping heavy vowels or low-scoring defensive plays into open lanes when higher-equity extensions are available.

## Clock & Time-Trouble Review

Clock usage was generally steady, with time remaining at 7:28 by turn 10 and no moves executed under strict time trouble (<= 3:00). Errors stemmed from calculation and tactical choices rather than time pressure.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`CFLRRTW` — Small (1.9%, -4.5 eq) | Clock: 24:32):** Played `(exch CFLRRTW)` (0) vs. Optimal `(exch FLRW)` (0). Exchanging CFLRRTW for FLRW was slightly sub-optimal compared to keeping CRT, though both maintain heavy consonant weighting.
- **Turn 2 (`AAEORRR` — Medium (3.6%, -12.7 eq) | Clock: 22:36):** Played `C7 R(O)AR` (6) vs. Optimal `D8 (V)ARROA` (18). Playing C7 ROAR for 6 points missed the significantly stronger D8 VARROA for 18, sacrificing board presence and score.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>D8 (V)ARROA</code> (18) | Rack: <code>AAEORRR</code></summary>

  ![Turn 2 Board: D8 (V)ARROA](../boards/turn-02-D8-VARROA.svg)

  </details>

- **Turn 3 (`AAEEORT` — Small (2.3%, -9.6 eq)):** Played `9G AERO` (14) vs. Optimal `D3 TOEA` (15). Placing 9G AERO for 14 points yielded slightly less equity than D3 TOEA, missing optimal vowel management.
- **Turn 4 (`ACDEEKT` — Small (2.8%, -6.9 eq) | Clock: 20:00):** Played `O8 (R)ACKETED` (98) vs. Optimal `O8 (R)ETACKED` (104). Playing O8 RACKETED for 98 missed the higher-scoring RETACKED for 104, leaving minor points unclaimed on the triple.
- **Turn 5 (`ADEEPSU` — Medium (4.8%, -10.3 eq)):** Played `L10 (Y)UP` (16) vs. Optimal `N12 DUPE` (30). Dropping L10 YUP for 16 points failed to capitalize on N12 DUPE for 30, which also maintained a better AE leave.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>N12 DUPE</code> (30) | Rack: <code>ADEEPSU</code></summary>

  ![Turn 5 Board: N12 DUPE](../boards/turn-05-N12-DUPE.svg)

  </details>

- **Turn 6 (`?ADEEGS` — Optimal | Clock: 15:28):** Played `15H DEGASsE(D)` (83) vs. Optimal `15H DEGASsE(D)` (83). Played the optimal DEGASSED for 83 points, clearing the blank cleanly and maximizing scoring potential.
- **Turn 7 (`DEENOTU` — Medium (4.1%, -13.9 eq) | Clock: 12:35):** Played `11K D(U)E` (14) vs. Optimal `M3 DUE` (20). Executing 11K DUE for 14 points scored below M3 DUE for 20, missing efficient board position.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>M3 DUE</code> (20) | Rack: <code>DEENOTU</code></summary>

  ![Turn 7 Board: M3 DUE](../boards/turn-07-M3-DUE.svg)

  </details>

- **Turn 8 (`AENOQTU` — Small (2.9%, -10.7 eq) | Clock: 10:52):** Played `10F QUA` (41) vs. Optimal `D1 QUOTE` (53). Dropping 10F QUA for 41 points avoided heavy penalty but missed D1 QUOTE for 53 and superior leave retention.
- **Turn 9 (`AENOOT` — Medium (0.2%, -23.9 eq) | Clock: 7:40):** Played `10A AE(R)O` (6) vs. Optimal `E10 ATONE` (23). Playing 10A AERO for 6 points sacrificed massive equity compared to E10 ATONE for 23, heavily impacting the spread.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>E10 ATONE</code> (23) | Rack: <code>AENOOT</code></summary>

  ![Turn 9 Board: E10 ATONE](../boards/turn-09-E10-ATONE.svg)

  </details>

- **Turn 10 (`CEINOTZ` — Optimal | Clock: 7:28):** Played `H1 ZINC(O)` (57) vs. Optimal `H1 ZINC(O)` (57). Executed the optimal H1 ZINCO for 57 points, capitalizing on the power tile with strong parallel coverage.
- **Turn 11 (`AEIOTUX` — Optimal):** Played `11D XU` (27) vs. Optimal `11D XU` (27). Played 11D XU for 27 points, matching the engine top line to retain a flexible AEIOT leave.
- **Turn 12 (`AEHILOT` — Large (+17 pts)):** Played `12C LOTA` (32) vs. Optimal `12A HELOT` (46). Playing 12C LOTA for 32 points in the endgame missed 12A HELOT for 46, dropping 17 points of critical spread.

  <details>
  <summary>Board on Turn 12 — Optimal: <code>12A HELOT</code> (46) | Rack: <code>AEHILOT</code></summary>

  ![Turn 12 Board: 12A HELOT](../boards/turn-12-12A-HELOT.svg)

  </details>

- **Turn 13 (`EHI` — Optimal):** Played `J1 HIE` (17) vs. Optimal `D3 HIE` (17). Closing out with J1 HIE matched the optimal score of 17 to exhaust the final rack.
