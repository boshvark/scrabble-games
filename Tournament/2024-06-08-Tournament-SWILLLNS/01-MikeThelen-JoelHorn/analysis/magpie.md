# Scrabble Game Analysis: Mike Thelen vs. Joel Horn

- **Final Score:** Mike Thelen 412 – Joel Horn 508
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 1 | 2.1% | 4/6/0 | 3.80 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `CFLRRTW` | `(exch CFLRRTW)` (0) | `(exch FLRW)` (0, lv `CRT`) | 1.9% | Small | 24:32 |
| 2 | MikeThelen | Early (79) | `AAEORRR` | `C7 R(O)AR` (6) | `D8 (V)ARROA` (18, lv `ER`) | 5.2% | Medium | 22:36 |
| 3 | MikeThelen | Early (73) | `AAEEORT` | `9G AERO` (14) | `B5 AEO(N)` (8, lv `AERT`) | 3.1% | Medium | - |
| 4 | MikeThelen | Early (63) | `ACDEEKT` | `O8 (R)ACKETED` (98) | `O8 (R)ETACKED` (104) | 3.0% | Medium | 20:00 |
| 5 | MikeThelen | Early (53) | `ADEEPSU` | `L10 (Y)UP` (16, lv `ADEES`) | `N12 DUPE` (30, lv `AES`) | 4.0% | Medium | - |
| 6 | MikeThelen | Middle (44) | `?ADEEGS` | `15H DEGASsE(D)` (83) | `4A DEGASEs` (80) | 1.3% | Small | 15:28 |
| 7 | MikeThelen | Middle (34) | `DEENOTU` | `11K D(U)E` (14) | `M3 DUE` (20, lv `ENOT`) | 3.5% | Medium | 12:35 |
| 8 | MikeThelen | Middle (29) | `AENOQTU` | `10F QUA` (41, lv `ENOT`) | `D1 QUOTE` (53, lv `AN`) | 0.6% | Small | 10:52 |
| 9 | MikeThelen | Middle (20) | `AENOOT` | `10A AE(R)O` (6) | `6J ON` (12, lv `AEOT`) | 1.4% | Small | 7:40 |
| 10 | MikeThelen | Middle (16) | `CEINOTZ` | `H1 ZINC(O)` (57, lv `EOT`) | `A10 (A)ZONIC` (54, lv `ET`) | 0.5% | None | 7:28 |
| 11 | MikeThelen | Middle (9) | `AEIOTUX` | `11D XU` (27, lv `AEIOT`) | `11D EXIT` (39, lv `AOU`) | 3.1% | Medium | - |
| 12 | MikeThelen | Endgame (0) | `AEHILOT` | `12C LOTA` (32, lv `EHI`) | `12A HELOT` (46, lv `AI`) | +17 pts | None | - |
| 13 | MikeThelen | Endgame (0) | `EHI` | `J1 HIE` (17) | `J1 HIE` (17) | 0.0% | - | - |

---

## High-Level Summary

Mike Thelen lost to Joel Horn 412-508 in a game featuring six medium mistakes and a mistake index of 3.8. The player struggled with rack management and board geometry in the early and middle phases, yielding a low win probability throughout. Despite securing some high-scoring plays, recurring inaccuracies in tile selection and positioning allowed the opponent to pull away.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal bingo layouts and higher-scoring leaves, such as playing RETACKED over RACKETED on turn 4 to retain superior equity.
2. Manage power tiles and low-scoring positioning more effectively, avoiding weak dumps like turn 7's D(U)E when better scoring and leave combinations exist.
3. Calculate endgame variations and count remaining tiles rigorously to avoid missing higher-scoring plays like HELOT over LOTA on turn 12.

## Clock & Time-Trouble Review

Clock management was generally steady, with time remaining above three minutes on all recorded turns, meaning no mistakes occurred in time trouble. However, heavy clock consumption on turns like turn 6 (272 seconds) and turn 9 (192 seconds) preceded inaccuracies.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`CFLRRTW` — Small (1.9%) | Clock: 24:32):** Played `(exch CFLRRTW)` (0) vs. Optimal `(exch FLRW)` (0). Exchanging CFLRRTW for FLRW leaves CRT, which is a slightly better defensive and vowel-balanced option than the played exchange.
- **Turn 2 (`AAEORRR` — Medium (5.2%) | Clock: 22:36):** Played `C7 R(O)AR` (6) vs. Optimal `D8 (V)ARROA` (18). Playing C7 ROAR for 6 points is too defensive; D8 VARROA generates significantly better board position and scoring.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>D8 (V)ARROA</code> (18) | Rack: <code>AAEORRR</code></summary>

  ![Turn 2 Board: D8 (V)ARROA](../boards/turn-02-D8-VARROA.svg)

  </details>

- **Turn 3 (`AAEEORT` — Medium (3.1%)):** Played `9G AERO` (14) vs. Optimal `B5 AEO(N)` (8). 9G AERO scores 14 but B5 AEN leaves a better combination while developing the board more effectively.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>B5 AEO(N)</code> (8) | Rack: <code>AAEEORT</code></summary>

  ![Turn 3 Board: B5 AEO(N)](../boards/turn-03-B5-AEON.svg)

  </details>

- **Turn 4 (`ACDEEKT` — Medium (3.0%, -6.6 eq) | Clock: 20:00):** Played `O8 (R)ACKETED` (98) vs. Optimal `O8 (R)ETACKED` (104). O8 RACKETED scores 98, but the optimal O8 RETACKED yields 104 points and leaves the board cleaner.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>O8 (R)ETACKED</code> (104) | Rack: <code>ACDEEKT</code></summary>

  ![Turn 4 Board: O8 (R)ETACKED](../boards/turn-04-O8-RETACKED.svg)

  </details>

- **Turn 5 (`ADEEPSU` — Medium (4.0%, -8.3 eq)):** Played `L10 (Y)UP` (16) vs. Optimal `N12 DUPE` (30). L10 YUP scores 16; N12 DUPE scores 30 and maintains better rack structure for the following turn.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>N12 DUPE</code> (30) | Rack: <code>ADEEPSU</code></summary>

  ![Turn 5 Board: N12 DUPE](../boards/turn-05-N12-DUPE.svg)

  </details>

- **Turn 6 (`?ADEEGS` — Small (1.3%, -2.7 eq) | Clock: 15:28):** Played `15H DEGASsE(D)` (83) vs. Optimal `4A DEGASEs` (80). 15H DEGASSED is a small inaccuracy compared to 4A DEGASES, which handles the blank efficiently while retaining better board control.
- **Turn 7 (`DEENOTU` — Medium (3.5%) | Clock: 12:35):** Played `11K D(U)E` (14) vs. Optimal `M3 DUE` (20). 11K DUE scores only 14 points; M3 DUE scores 20 and keeps a more flexible ENOT leave.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>M3 DUE</code> (20) | Rack: <code>DEENOTU</code></summary>

  ![Turn 7 Board: M3 DUE](../boards/turn-07-M3-DUE.svg)

  </details>

- **Turn 8 (`AENOQTU` — Small (0.6%, -9.0 eq) | Clock: 10:52):** Played `10F QUA` (41) vs. Optimal `D1 QUOTE` (53). 10F QUA scores 41, but D1 QUOTE utilizes the Q much more efficiently for 53 points and an AN leave.
- **Turn 9 (`AENOOT` — Small (1.4%) | Clock: 7:40):** Played `10A AE(R)O` (6) vs. Optimal `6J ON` (12). 10A AERO scores 6 points, whereas 6J ON keeps the tempo and avoids dumping heavy vowels.
- **Turn 10 (`CEINOTZ` — Suboptimal (0.5%, +2.5 eq) | Clock: 7:28):** Played `H1 ZINC(O)` (57) vs. Optimal `A10 (A)ZONIC` (54). H1 ZINCO is an optimal, highly productive use of the Z, scoring 57 points and maintaining strong equity.
- **Turn 11 (`AEIOTUX` — Medium (3.1%, -8.1 eq)):** Played `11D XU` (27) vs. Optimal `11D EXIT` (39). 11D XU scores 27, but 11D EXIT scores 39 and clears out the awkward high-value tiles.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>11D EXIT</code> (39) | Rack: <code>AEIOTUX</code></summary>

  ![Turn 11 Board: 11D EXIT](../boards/turn-11-11D-EXIT.svg)

  </details>

- **Turn 12 (`AEHILOT` — Suboptimal (+17 pts, -17.0 eq)):** Played `12C LOTA` (32) vs. Optimal `12A HELOT` (46). 12C LOTA scores 32 during the endgame, missing the superior 12A HELOT which scores 46 points.
- **Turn 13 (`EHI` — Optimal):** Played `J1 HIE` (17) vs. Optimal `J1 HIE` (17). J1 HIE empties the rack cleanly for 17 points to conclude the game.
