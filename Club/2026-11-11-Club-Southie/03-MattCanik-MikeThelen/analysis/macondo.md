# Scrabble Game Analysis: Matt Canik vs. Mike Thelen

- **Final Score:** Matt Canik 408 – Mike Thelen 453
- **Lexicon:** `WOW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 7 | 3.2% | 3/1/2 | 3.10 | 1775 | 2 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (81) | `DEEFLNT` | `I5 FLEET` (22, lv `DN`) | `I3 LEFT` (19, lv `DEN`) | 0.9% | Small | - |
| 2 | MikeThelen | Early (69) | `ADNORSX` | `15H AX(E)D` (36, lv `NORS`) | `I11 DOX` (41, lv `ANRS`) | 2.8% | Small | - |
| 3 | MikeThelen | Early (63) | `?ELNORS` | `11E bORNE(O)LS` (78) | `11E bORNE(O)LS` (78) | 0.0% | - | 18:00 |
| 4 | MikeThelen | Early (52) | `AABEGOY` | `N10 BO(O)GEY` (36, lv `AA`) | `N10 BO(O)GEY` (36, lv `AA`) | 0.0% | - | 16:00 |
| 5 | MikeThelen | Middle (44) | `AAAEHSU` | `10E AHA` (30, lv `AESU`) | `10E AHA` (30, lv `AESU`) | 0.0% | - | 15:00 |
| 6 | MikeThelen | Middle (34) | `AEEPSUY` | `F13 AY` (28, lv `EEPSU`) | `F13 AY` (28, lv `EEPSU`) | 0.0% | - | - |
| 7 | MikeThelen | Middle (29) | `AEEIPSU` | `N4 EAU` (13, lv `EIPS`) | `J6 PI` (24, lv `AEESU`) | 1.8% | Small | 12:00 |
| 8 | MikeThelen | Middle (22) | `EIPRSTT` | `M2 TIP` (15, lv `ERST`) | `J3 PIT` (11, lv `ERST`) | 5.6% | Medium | 6:00 |
| 9 | MikeThelen | Middle (15) | `AEEKRST` | `G3 KA` (15, lv `EERST`) | `I13 KE(X)` (32, lv `AERST`) | 14.9% | Large | 4:20 |
| 10 | MikeThelen | Middle (11) | `EENRSTV` | `2A VENTERS` (81) | `2A VENTERS` (81) | 0.0% | - | 3:52 |
| 11 | MikeThelen | EarlyPE (3) | `CGILOST` | `F8 C(OHO)` (9, lv `GILOST`) | `6G G(AL)` (4, lv `CILOST`) | 9.5% | Large | ⏱️ 2:30 |
| 12 | MikeThelen | Endgame (0) | `GILOSTV` | `12A VLOGS` (36) | `12A VLOGS` (36) | 0.0% | - | - |
| 13 | MikeThelen | Endgame (0) | `IT` | `O1 IT` (42) | `O1 IT` (42) | 0.0% | - | - |

---

## High-Level Summary

Mike Thelen defeated Matt Canik 453-408 in a 13-turn match using the WOW24 lexicon. The player achieved an estimated ELO of 1775 with a mistake index of 3.1, committing three small, one medium, and two large errors. Despite securing the win, the game featured notable inaccuracies in the middle phase and pre-endgame that eroded win equity.

## Key Mistake Patterns & Top Takeaways

1. Prioritize capitalizing on high-value position plays, such as using the X on turn 9 with KE(X), rather than settling for low-scoring defensive drops like KA.
2. Manage time reserves more evenly to prevent critical errors like the large mistake on turn 11 when dropping into time trouble (<= 3:00 remaining).
3. Maintain strict board awareness in the pre-endgame phase to avoid missing optimal scoring lines, as seen on turn 8 where TIP squandered equity compared to PIT.

## Clock & Time-Trouble Review

Clock management deteriorated severely in the second half, culminating in time trouble by turn 11 with only 2:30 remaining. The large mistake on turn 11 occurred directly under this time pressure after burning significant clock on previous turns.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`DEEFLNT` — Small (0.9%, -1.7 eq)):** Played `I5 FLEET` (22) vs. Optimal `I3 LEFT` (19). Played I5 FLEET for 22 points, registering a small mistake compared to the optimal I3 LEFT by leaving a slightly worse balance.
- **Turn 2 (`ADNORSX` — Small (2.8%, -5.9 eq)):** Played `15H AX(E)D` (36) vs. Optimal `I11 DOX` (41). Played 15H AX(E)D for 36 points, missing the slightly higher-scoring I11 DOX which offered superior leave retention.
- **Turn 3 (`?ELNORS` — Optimal | Clock: 18:00):** Played `11E bORNE(O)LS` (78) vs. Optimal `11E bORNE(O)LS` (78). Played 11E bORNE(O)LS for 78 points, perfectly converting the blank-containing rack into an optimal bingo with 18:00 remaining on the clock.
- **Turn 4 (`AABEGOY` — Optimal | Clock: 16:00):** Played `N10 BO(O)GEY` (36) vs. Optimal `N10 BO(O)GEY` (36). Played N10 BO(O)GEY for 36 points, finding the optimal move while retaining double A's in 120 seconds of thinking time.
- **Turn 5 (`AAAEHSU` — Optimal | Clock: 15:00):** Played `10E AHA` (30) vs. Optimal `10E AHA` (30). Played 10E AHA for 30 points, executing the optimal defensive tap in 60 seconds.
- **Turn 6 (`AEEPSUY` — Optimal):** Played `F13 AY` (28) vs. Optimal `F13 AY` (28). Played F13 AY for 28 points, matching the engine top candidate to preserve the heavy scoring potential of EEPISU.
- **Turn 7 (`AEEIPSU` — Small (1.8%, -3.4 eq) | Clock: 12:00):** Played `N4 EAU` (13) vs. Optimal `J6 PI` (24). Played N4 EAU for 13 points, incurring a small mistake by failing to contest J6 PI for 24 points after spending 180 seconds on the clock.
- **Turn 8 (`EIPRSTT` — Medium (5.6%, -9.1 eq) | Clock: 6:00):** Played `M2 TIP` (15) vs. Optimal `J3 PIT` (11). Played M2 TIP for 15 points, a medium mistake that sacrificed equity compared to playing J3 PIT for 11 points after burning 360 seconds.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>J3 PIT</code> (11) | Rack: <code>EIPRSTT</code></summary>

  ![Turn 8 Board: J3 PIT](../boards/turn-08-J3-PIT.svg)

  </details>

- **Turn 9 (`AEEKRST` — Large (14.9%, -17.8 eq) | Clock: 4:20):** Played `G3 KA` (15) vs. Optimal `I13 KE(X)` (32). Played G3 KA for 15 points, a large mistake missing the powerful I13 KE(X) for 32 points which would have maximized board control.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>I13 KE(X)</code> (32) | Rack: <code>AEEKRST</code></summary>

  ![Turn 9 Board: I13 KE(X)](../boards/turn-09-I13-KEX.svg)

  </details>

- **Turn 10 (`EENRSTV` — Optimal | Clock: 3:52):** Played `2A VENTERS` (81) vs. Optimal `2A VENTERS` (81). Played 2A VENTERS for 81 points, executing the optimal bingo cleanly and quickly in 28 seconds.
- **Turn 11 (`CGILOST` — Large (9.5%, -12.8 eq) | Clock: 2:30 (Time Trouble)):** Played `F8 C(OHO)` (9) vs. Optimal `6G G(AL)` (4). Played F8 C(OHO) for 9 points under time trouble with 2:30 left, committing a large mistake by failing to secure the board with 6G G(AL).

  <details>
  <summary>Board on Turn 11 — Optimal: <code>6G G(AL)</code> (4) | Rack: <code>CGILOST</code></summary>

  ![Turn 11 Board: 6G G(AL)](../boards/turn-11-6G-GAL.svg)

  </details>

- **Turn 12 (`GILOSTV` — Optimal):** Played `12A VLOGS` (36) vs. Optimal `12A VLOGS` (36). Played 12A VLOGS for 36 points, executing the optimal endgame transition with zero tiles remaining in the bag.
- **Turn 13 (`IT` — Optimal):** Played `O1 IT` (42) vs. Optimal `O1 IT` (42). Played O1 IT for 42 points to cleanly close out the game and secure the 453-408 victory.
