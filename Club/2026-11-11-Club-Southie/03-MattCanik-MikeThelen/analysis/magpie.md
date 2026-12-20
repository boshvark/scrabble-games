# Scrabble Game Analysis: Matt Canik vs. Mike Thelen

- **Final Score:** Matt Canik 408 – Mike Thelen 453
- **Lexicon:** `WOW24`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 6 | 4.7% | 1/3/2 | 3.70 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (81) | `DEEFLNT` | `I5 FLEET` (22, lv `DN`) | `I3 LEFT` (19, lv `DEN`) | 0.1% | None | - |
| 2 | MikeThelen | Early (69) | `ADNORSX` | `15H AX(E)D` (36, lv `NORS`) | `I11 DOX` (41, lv `ANRS`) | 3.5% | Medium | - |
| 3 | MikeThelen | Early (63) | `?ELNORS` | `11E bORNE(O)LS` (78) | `11E bORNE(O)LS` (78) | 0.0% | - | 18:00 |
| 4 | MikeThelen | Early (52) | `AABEGOY` | `N10 BO(O)GEY` (36, lv `AA`) | `F10 G(O)OEY` (36, lv `AAB`) | 1.0% | Small | 16:00 |
| 5 | MikeThelen | Middle (44) | `AAAEHSU` | `10E AHA` (30, lv `AESU`) | `10E AHA` (30, lv `AESU`) | 0.0% | - | 15:00 |
| 6 | MikeThelen | Middle (34) | `AEEPSUY` | `F13 AY` (28, lv `EEPSU`) | `F13 AY` (28, lv `EEPSU`) | 0.0% | - | - |
| 7 | MikeThelen | Middle (29) | `AEEIPSU` | `N4 EAU` (13, lv `EIPS`) | `J6 PI` (24, lv `AEESU`) | 4.1% | Medium | 12:00 |
| 8 | MikeThelen | Middle (22) | `EIPRSTT` | `M2 TIP` (15) | `K7 P(H)T` (11, lv `EIRST`) | 9.6% | Large | 6:00 |
| 9 | MikeThelen | Middle (15) | `AEEKRST` | `G3 KA` (15, lv `EERST`) | `I13 KE(X)` (32, lv `AERST`) | 6.9% | Medium | 4:20 |
| 10 | MikeThelen | Middle (11) | `EENRSTV` | `2A VENTERS` (81) | `2A VENTERS` (81) | 0.0% | - | 3:52 |
| 11 | MikeThelen | EarlyPE (3) | `CGILOST` | `F8 C(OHO)` (9) | `F4 COL` (14, lv `GIST`) | 35.3% | Large | ⏱️ 2:30 |
| 12 | MikeThelen | Endgame (0) | `GILOSTV` | `12A VLOGS` (36, lv `IT`) | `12A VLOGS` (36, lv `IT`) | 0.0% | - | - |
| 13 | MikeThelen | Endgame (0) | `IT` | `O1 IT` (42) | `O1 IT` (42) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Matt Canik 453-408 in a 13-turn match under the WOW24 lexicon. Engine evaluation indicates sub-optimal accuracy, featuring three medium inaccuracies and two large mistakes that lowered win probability. Despite these costly structural and tactical errors, strong tile-drawing phases and high-scoring plays preserved enough equity to secure the win.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal board positioning and leave preservation over minor score boosts, especially on power-tile turns like the missed DOX opportunity.
2. Manage clock usage effectively during pre-endgame transitions to avoid severe equity drops under time pressure, such as the large mistake on turn 11.
3. Maintain disciplined rack management in the midgame to prevent inefficient consonant or vowel dumps that surrender win percentage.

## Clock & Time-Trouble Review

Time management was generally controlled early on, with clock remaining dropping steadily from 18:00 down to 4:20 by turn 9. However, time trouble (<= 3:00 remaining) was hit on turn 11, where a large mistake occurred after spending 82 seconds.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`DEEFLNT` — Suboptimal (0.1%, -0.2 eq)):** Played `I5 FLEET` (22) vs. Optimal `I3 LEFT` (19). Turn 1: Played I5 FLEET for 22 points, leaving DN, which closely matches the equity of the top-ranked I3 LEFT leave DEN.
- **Turn 2 (`ADNORSX` — Medium (3.5%, -8.1 eq)):** Played `15H AX(E)D` (36) vs. Optimal `I11 DOX` (41). Turn 2: Played 15H AXED for 36 points, registering a medium mistake by missing I11 DOX for 41 points with a superior ANRS leave.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>I11 DOX</code> (41) | Rack: <code>ADNORSX</code></summary>

  ![Turn 2 Board: I11 DOX](../boards/turn-02-I11-DOX.svg)

  </details>

- **Turn 3 (`?ELNORS` — Optimal | Clock: 18:00):** Played `11E bORNE(O)LS` (78) vs. Optimal `11E bORNE(O)LS` (78). Turn 3: Executed the optimal 11E BORNEOLS for 78 points, emptying the rack cleanly to seize the lead with zero equity loss.
- **Turn 4 (`AABEGOY` — Small (1.0%, -1.5 eq) | Clock: 16:00):** Played `N10 BO(O)GEY` (36) vs. Optimal `F10 G(O)OEY` (36). Turn 4: Played N10 BOOGEY for 36 points, a small mistake compared to F10 GOOEY which held a better win probability.
- **Turn 5 (`AAAEHSU` — Optimal | Clock: 15:00):** Played `10E AHA` (30) vs. Optimal `10E AHA` (30). Turn 5: Played the optimal 10E AHA for 30 points, maintaining the AESU leave with zero win probability loss.
- **Turn 6 (`AEEPSUY` — Optimal):** Played `F13 AY` (28) vs. Optimal `F13 AY` (28). Turn 6: Played F13 AY for 28 points, matching the optimal engine line while keeping EEPSU.
- **Turn 7 (`AEEIPSU` — Medium (4.1%, -7.0 eq) | Clock: 12:00):** Played `N4 EAU` (13) vs. Optimal `J6 PI` (24). Turn 7: Played N4 EAU for 13 points, incurring a medium mistake and dropping 4.08% win equity compared to J6 PI.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>J6 PI</code> (24) | Rack: <code>AEEIPSU</code></summary>

  ![Turn 7 Board: J6 PI](../boards/turn-07-J6-PI.svg)

  </details>

- **Turn 8 (`EIPRSTT` — Large (9.6%) | Clock: 6:00):** Played `M2 TIP` (15) vs. Optimal `K7 P(H)T` (11). Turn 8: Played M2 TIP for 15 points, representing a large mistake that sacrificed 9.59% win probability over K7 PT.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>K7 P(H)T</code> (11) | Rack: <code>EIPRSTT</code></summary>

  ![Turn 8 Board: K7 P(H)T](../boards/turn-08-K7-PHT.svg)

  </details>

- **Turn 9 (`AEEKRST` — Medium (6.9%, -9.9 eq) | Clock: 4:20):** Played `G3 KA` (15) vs. Optimal `I13 KE(X)` (32). Turn 9: Played G3 KA for 15 points, a medium mistake that missed the stronger I13 KEX line worth 32 points.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>I13 KE(X)</code> (32) | Rack: <code>AEEKRST</code></summary>

  ![Turn 9 Board: I13 KE(X)](../boards/turn-09-I13-KEX.svg)

  </details>

- **Turn 10 (`EENRSTV` — Optimal | Clock: 3:52):** Played `2A VENTERS` (81) vs. Optimal `2A VENTERS` (81). Turn 10: Executed the optimal 2A VENTERS for 81 points, fully clearing the rack and recovering win equity.
- **Turn 11 (`CGILOST` — Large (35.3%) | Clock: 2:30 (Time Trouble)):** Played `F8 C(OHO)` (9) vs. Optimal `F4 COL` (14). Turn 11: Played F8 COHO for 9 points under time trouble, a large mistake costing 35.27% win equity compared to F4 COL.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>F4 COL</code> (14) | Rack: <code>CGILOST</code></summary>

  ![Turn 11 Board: F4 COL](../boards/turn-11-F4-COL.svg)

  </details>

- **Turn 12 (`GILOSTV` — Optimal):** Played `12A VLOGS` (36) vs. Optimal `12A VLOGS` (36). Turn 12: Executed the optimal 12A VLOGS for 36 points in the endgame, locking down the win.
- **Turn 13 (`IT` — Optimal):** Played `O1 IT` (42) vs. Optimal `O1 IT` (42). Turn 13: Played O1 IT for 42 points to close out the game cleanly with zero equity loss.
