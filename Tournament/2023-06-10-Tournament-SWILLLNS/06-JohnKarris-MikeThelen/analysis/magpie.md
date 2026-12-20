# Scrabble Game Analysis: John Karris vs. Mike Thelen

- **Final Score:** John Karris 333 – Mike Thelen 364
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 4 | 3.9% | 3/3/2 | 4.10 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (81) | `?ABDRRX` | `F6 DR(I)B` (11, lv `?ARX`) | `7E AX` (20, lv `?BDRR`) | 1.3% | Small | 23:31 |
| 2 | MikeThelen | Early (72) | `?AHIRSX` | `D4 HA` (24) | `F3 XI` (20, lv `?AHRS`) | 5.1% | Medium | 20:32 |
| 3 | MikeThelen | Early (64) | `?AIRSXY` | `G3 XI` (36, lv `?ARSY`) | `G3 XI` (36, lv `?ARSY`) | 0.0% | - | 19:28 |
| 4 | MikeThelen | Early (58) | `?AARSVY` | `A1 A(J)AR` (36, lv `?SVY`) | `A1 A(J)AR` (36, lv `?SVY`) | 0.0% | - | - |
| 5 | MikeThelen | Early (52) | `?GHRSVY` | `1C SH` (28, lv `?GRVY`) | `B1 H(A)G` (16, lv `?RSVY`) | 1.8% | Small | 14:31 |
| 6 | MikeThelen | Middle (46) | `?CGNRVY` | `12D (E)NVY` (10) | `10C V(A)C` (8, lv `?GNRY`) | 4.7% | Medium | - |
| 7 | MikeThelen | Middle (43) | `?CCGORZ` | `10B CZ(A)R` (21, lv `?CGO`) | `10B CZ(A)R` (21, lv `?CGO`) | 0.0% | - | - |
| 8 | MikeThelen | Middle (37) | `?CGIMOQ` | `B10 (C)OMIC` (22, lv `?GQ`) | `4J MOC` (23, lv `?GIQ`) | 6.2% | Medium | 9:43 |
| 9 | MikeThelen | Middle (30) | `?EGLOQS` | `13A Q(I)` (11, lv `?EGLOS`) | `13A Q(I)S` (24, lv `?EGLO`) | 1.1% | Small | 8:34 |
| 10 | MikeThelen | Middle (24) | `?EGGLOS` | `11G bOGGLES` (70) | `I8 SLOGGEd` (70) | 8.5% | Large | - |
| 11 | MikeThelen | Middle (11) | `ADEOPRU` | `14I POURED` (26, lv `A`) | `K8 POU(L)ARDE` (61) | 22.7% | Large | 4:02 |
| 12 | MikeThelen | Endgame (0) | `ADGISUW` | `N4 DAW` (33, lv `GISU`) | `15M WAG` (29, lv `DISU`) | +7 pts | None | - |
| 13 | MikeThelen | Endgame (0) | `GISU` | `A13 (QI)S` (36, lv `GIU`) | `A13 (QI)S` (36, lv `GIU`) | 0.0% | - | ⏱️ 1:56 |

---

## High-Level Summary

MikeThelen defeated John Karris 364 to 333 in NWL23, recording a mistake index of 4.1 across 13 turns. Despite securing the win, the player committed two large and three medium inaccuracies that eroded win equity significantly. Key strategic lapses involved sluggish board utilization and missing high-scoring bingos during the late-middle phase.

## Key Mistake Patterns & Top Takeaways

1. Prioritize bingo look-aheads in the late-middle phase; failing to spot optimal extensions like SLOGGEd or POU(L)ARDE costs massive win equity.
2. Manage time reserves more evenly to avoid deep calculations under 3:00, which contributed to sub-optimal endgame and pre-endgame sequencing.
3. Monitor rackleave dynamics when dumping power tiles, ensuring high-value letters like Q are paired with flexible components like S rather than leaving dead weight.

## Clock & Time-Trouble Review

Clock usage was uneven, featuring multiple heavy time investments exceeding 4 and 5 minutes total spent across turns 5, 8, and 11. This clock depletion forced the player into genuine time trouble on turn 13 with only 1:56 remaining, though subsequent moves were successfully executed.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`?ABDRRX` — Small (1.3%, -2.7 eq) | Clock: 23:31):** Played `F6 DR(I)B` (11) vs. Optimal `7E AX` (20). Played F6 DR(I)B for 11 points, retaining ?ARX. The optimal line 7E AX preserved better power-tile flexibility.
- **Turn 2 (`?AHIRSX` — Medium (5.1%) | Clock: 20:32):** Played `D4 HA` (24) vs. Optimal `F3 XI` (20). Played D4 HA for 24 points after heavy clock expenditure. 3C IX(O)RA offered higher equity by developing the board more actively.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>F3 XI</code> (20) | Rack: <code>?AHIRSX</code></summary>

  ![Turn 2 Board: F3 XI](../boards/turn-02-F3-XI.svg)

  </details>

- **Turn 3 (`?AIRSXY` — Optimal | Clock: 19:28):** Played `G3 XI` (36) vs. Optimal `G3 XI` (36). Played G3 XI for 36 points, matching the engine top-line and correctly leveraging the X for immediate scoring while holding a clean leave.
- **Turn 4 (`?AARSVY` — Optimal):** Played `A1 A(J)AR` (36) vs. Optimal `A1 A(J)AR` (36). Played A1 A(J)AR for 36 points with optimal execution, keeping ?SVY to maintain strong bingo potential.
- **Turn 5 (`?GHRSVY` — Small (1.8%, -2.8 eq) | Clock: 14:31):** Played `1C SH` (28) vs. Optimal `B1 H(A)G` (16). Played 1C SH for 28 points, representing a minor inaccuracy compared to B1 H(A)G which better managed consonant congestion.
- **Turn 6 (`?CGNRVY` — Medium (4.7%)):** Played `12D (E)NVY` (10) vs. Optimal `10C V(A)C` (8). Played 12D (E)NVY for 10 points. 10C V(A)C was preferred by the engine to preserve cleaner distribution.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>10C V(A)C</code> (8) | Rack: <code>?CGNRVY</code></summary>

  ![Turn 6 Board: 10C V(A)C](../boards/turn-06-10C-VAC.svg)

  </details>

- **Turn 7 (`?CCGORZ` — Optimal):** Played `10B CZ(A)R` (21) vs. Optimal `10B CZ(A)R` (21). Played 10B CZ(A)R for 21 points, matching the optimal line and utilizing the Z efficiently on a congested board.
- **Turn 8 (`?CGIMOQ` — Medium (6.2%, -10.7 eq) | Clock: 9:43):** Played `B10 (C)OMIC` (22) vs. Optimal `4J MOC` (23). Played B10 (C)OMIC for 22 points after a lengthy tank. 4J MOC was the cleaner tactical alternative for leave control.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>4J MOC</code> (23) | Rack: <code>?CGIMOQ</code></summary>

  ![Turn 8 Board: 4J MOC](../boards/turn-08-4J-MOC.svg)

  </details>

- **Turn 9 (`?EGLOQS` — Small (1.1%, -5.6 eq) | Clock: 8:34):** Played `13A Q(I)` (11) vs. Optimal `13A Q(I)S` (24). Played 13A Q(I) for 11 points, missing the optimal extension 13A Q(I)S which secures the S off the board while scoring higher.
- **Turn 10 (`?EGGLOS` — Large (8.5%)):** Played `11G bOGGLES` (70) vs. Optimal `I8 SLOGGEd` (70). Played 11G bOGGLES for 70 points, a large mistake that missed the superior I8 SLOGGEd or M1 dOGLEGS for maximum spread conversion.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>I8 SLOGGEd</code> (70) | Rack: <code>?EGGLOS</code></summary>

  ![Turn 10 Board: I8 SLOGGEd](../boards/turn-10-I8-SLOGGEd.svg)

  </details>

- **Turn 11 (`ADEOPRU` — Large (22.7%, -42.9 eq) | Clock: 4:02):** Played `14I POURED` (26) vs. Optimal `K8 POU(L)ARDE` (61). Played 14I POURED for 26 points, committing a large error by failing to play K8 POU(L)ARDE for 61 points and near-certain equity.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>K8 POU(L)ARDE</code> (61) | Rack: <code>ADEOPRU</code></summary>

  ![Turn 11 Board: K8 POU(L)ARDE](../boards/turn-11-K8-POULARDE.svg)

  </details>

- **Turn 12 (`ADGISUW` — Suboptimal (+7 pts, -7.0 eq)):** Played `N4 DAW` (33) vs. Optimal `15M WAG` (29). Played N4 DAW for 33 points in the endgame, securing a solid score and transitioning cleanly into the final sequence.
- **Turn 13 (`GISU` — Optimal | Clock: 1:56 (Time Trouble)):** Played `A13 (QI)S` (36) vs. Optimal `A13 (QI)S` (36). Played A13 (QI)S for 36 points under time trouble, executing the forced optimal endgame play to close out the match.
