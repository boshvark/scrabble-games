# Scrabble Game Analysis: John Karris vs. Mike Thelen

- **Final Score:** John Karris 333 – Mike Thelen 364
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 5 | 4.8% | 4/3/1 | 3.30 | 1750 | 2 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (81) | `?ABDRRX` | `F6 DR(I)B` (11, lv `?ARX`) | `F7 B(I)RD` (11, lv `?ARX`) | 0.3% | Small | 23:31 |
| 2 | MikeThelen | Early (72) | `?AHIRSX` | `D4 HA` (24, lv `?IRSX`) | `4D H(O)AX` (28, lv `?IRS`) | 4.7% | Medium | 20:32 |
| 3 | MikeThelen | Early (64) | `?AIRSXY` | `G3 XI` (36, lv `?ARSY`) | `G3 XI` (36, lv `?ARSY`) | 0.0% | - | 19:28 |
| 4 | MikeThelen | Early (58) | `?AARSVY` | `A1 A(J)AR` (36, lv `?SVY`) | `A1 A(J)AR` (36, lv `?SVY`) | 0.0% | - | - |
| 5 | MikeThelen | Early (52) | `?GHRSVY` | `1C SH` (28, lv `?GRVY`) | `1C SH` (28, lv `?GRVY`) | 0.0% | - | 14:31 |
| 6 | MikeThelen | Middle (46) | `?CGNRVY` | `12D (E)NVY` (10, lv `?CGR`) | `10C V(A)C` (8, lv `?GNRY`) | 4.0% | Medium | - |
| 7 | MikeThelen | Middle (43) | `?CCGORZ` | `10B CZ(A)R` (21, lv `?CGO`) | `10B CZ(A)R` (21, lv `?CGO`) | 0.0% | - | - |
| 8 | MikeThelen | Middle (37) | `?CGIMOQ` | `B10 (C)OMIC` (22, lv `?GQ`) | `4J MOG` (21, lv `?CIQ`) | 5.7% | Medium | 9:43 |
| 9 | MikeThelen | Middle (30) | `?EGLOQS` | `13A Q(I)` (11, lv `?EGLOS`) | `13A Q(I)S` (24, lv `?EGLO`) | 1.7% | Small | 8:34 |
| 10 | MikeThelen | Middle (24) | `?EGGLOS` | `11G bOGGLES` (70) | `I8 SLOGGEd` (70) | 3.0% | Small | - |
| 11 | MikeThelen | Middle (11) | `ADEOPRU` | `14I POURED` (26, lv `A`) | `K8 POU(L)ARDE` (61) | 33.6% | Large | 4:02 |
| 12 | MikeThelen | Endgame (0) | `ADGISUW` | `N4 DAW` (33) | `15M WAG` (29) | +7 pts | Small | - |
| 13 | MikeThelen | Endgame (0) | `GISU` | `A13 (QI)S` (36) | `A13 (QI)S` (36) | 0.0% | - | ⏱️ 1:56 |

---

## High-Level Summary

MikeThelen defeated John Karris 364 to 333 in a game marred by multiple unforced inaccuracies. The engine recorded an estimated ELO of 1750, driven by one large error, three medium mistakes, and four small mistakes yielding a mistake index of 3.3. Major conversion issues down the stretch—particularly missing a heavy scoring board opportunity in the pre-endgame phase—prevented a cleaner win.

## Key Mistake Patterns & Top Takeaways

1. Prioritize deep tactical board vision in pre-endgame phases; missing high-scoring extensions like POU(L)ARDE wastes critical equity when tiles are scarce.
2. Manage power tiles and low-scoring dumps more efficiently, avoiding weak partial plays like Q(I) without an immediate follow-up plan for remaining awkward letter combinations.
3. Conserve clock time during complex middle-game transitions to avoid entering critical decision nodes with depleted time reserves.

## Clock & Time-Trouble Review

Clock management deteriorated significantly as the game progressed, culminating in time trouble by turn 13 with 1:56 remaining. Heavy time expenditure on turns 2, 5, 8, and 11 preceded downstream accuracy drops.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`?ABDRRX` — Small (0.3%, -0.7 eq) | Clock: 23:31):** Played `F6 DR(I)B` (11) vs. Optimal `F7 B(I)RD` (11). Played F6 DR(I)B for 11 points, missing a slightly more flexible leave candidate on F7 B(I)RD.
- **Turn 2 (`?AHIRSX` — Medium (4.7%, -9.7 eq) | Clock: 20:32):** Played `D4 HA` (24) vs. Optimal `4D H(O)AX` (28). Played D4 HA for 24 points, missing the higher equity 4D H(O)AX and burning 179 seconds of clock time.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>4D H(O)AX</code> (28) | Rack: <code>?AHIRSX</code></summary>

  ![Turn 2 Board: 4D H(O)AX](../boards/turn-02-4D-HOAX.svg)

  </details>

- **Turn 3 (`?AIRSXY` — Optimal | Clock: 19:28):** Played `G3 XI` (36) vs. Optimal `G3 XI` (36). Played G3 XI for 36 points, executing the optimal continuation to secure balanced rack equity.
- **Turn 4 (`?AARSVY` — Optimal):** Played `A1 A(J)AR` (36) vs. Optimal `A1 A(J)AR` (36). Played A1 A(J)AR for 36 points, properly capturing the best score and leave combination on the board.
- **Turn 5 (`?GHRSVY` — Optimal | Clock: 14:31):** Played `1C SH` (28) vs. Optimal `1C SH` (28). Played 1C SH for 28 points, matching the top-engine line after spending nearly five minutes on the clock.
- **Turn 6 (`?CGNRVY` — Medium (4.0%, -7.7 eq)):** Played `12D (E)NVY` (10) vs. Optimal `10C V(A)C` (8). Played 12D (E)NVY for 10 points, a medium mistake that mishandled the vowel-heavy awkward consonant mix.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>10C V(A)C</code> (8) | Rack: <code>?CGNRVY</code></summary>

  ![Turn 6 Board: 10C V(A)C](../boards/turn-06-10C-VAC.svg)

  </details>

- **Turn 7 (`?CCGORZ` — Optimal):** Played `10B CZ(A)R` (21) vs. Optimal `10B CZ(A)R` (21). Played 10B CZ(A)R for 21 points, finding the optimal deployment for the high-risk Z tile.
- **Turn 8 (`?CGIMOQ` — Medium (5.7%, -10.0 eq) | Clock: 9:43):** Played `B10 (C)OMIC` (22) vs. Optimal `4J MOG` (21). Played B10 (C)OMIC for 22 points, committing a medium mistake by failing to maximize the Q-rack options available at 4J.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>4J MOG</code> (21) | Rack: <code>?CGIMOQ</code></summary>

  ![Turn 8 Board: 4J MOG](../boards/turn-08-4J-MOG.svg)

  </details>

- **Turn 9 (`?EGLOQS` — Small (1.7%, -2.8 eq) | Clock: 8:34):** Played `13A Q(I)` (11) vs. Optimal `13A Q(I)S` (24). Played 13A Q(I) for 11 points, retaining a redundant S instead of playing out the full Q(I)S extension for 24 points.
- **Turn 10 (`?EGGLOS` — Small (3.0%, -0.3 eq)):** Played `11G bOGGLES` (70) vs. Optimal `I8 SLOGGEd` (70). Played 11G bOGGLES for 70 points, a small loss compared to superior placement variations like I8 SLOGGEd.
- **Turn 11 (`ADEOPRU` — Large (33.6%, -50.9 eq) | Clock: 4:02):** Played `14I POURED` (26) vs. Optimal `K8 POU(L)ARDE` (61). Played 14I POURED for 26 points, a large, costly error missing K8 POU(L)ARDE for 61 points that cost over 33 percentage points of win equity.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>K8 POU(L)ARDE</code> (61) | Rack: <code>ADEOPRU</code></summary>

  ![Turn 11 Board: K8 POU(L)ARDE](../boards/turn-11-K8-POULARDE.svg)

  </details>

- **Turn 12 (`ADGISUW` — Small (+7 pts)):** Played `N4 DAW` (33) vs. Optimal `15M WAG` (29). Played N4 DAW for 33 points, entering the endgame phase with standard tile out processing.
- **Turn 13 (`GISU` — Optimal | Clock: 1:56 (Time Trouble)):** Played `A13 (QI)S` (36) vs. Optimal `A13 (QI)S` (36). Played A13 (QI)S for 36 points under time trouble, executing the forced optimal endgame layout.
