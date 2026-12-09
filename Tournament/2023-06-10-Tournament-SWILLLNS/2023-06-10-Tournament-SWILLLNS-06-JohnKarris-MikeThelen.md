# Scrabble Game Analysis: John Karris vs. Mike Thelen

- **Final Score:** John Karris 333 – Mike Thelen 364
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 5 | 4.8% | 4/3/1 | 3.30 | 1750 | 2 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (81) | `?ABDRRX` | `F6 DR(I)B` (11, lv `?ARX`) | `F7 B(I)RD` (11, lv `?ARX`) | 0.3% | Small | 23:31 |
| 4 | MikeThelen | Early (72) | `?AHIRSX` | `D4 HA` (24, lv `?IRSX`) | `4D H(O)AX` (28, lv `?IRS`) | 4.7% | Medium | 20:32 |
| 6 | MikeThelen | Early (64) | `?AIRSXY` | `G3 XI` (36, lv `?ARSY`) | `G3 XI` (36, lv `?ARSY`) | 0.0% | - | 19:28 |
| 8 | MikeThelen | Early (58) | `?AARSVY` | `A1 A(J)AR` (36, lv `?SVY`) | `A1 A(J)AR` (36, lv `?SVY`) | 0.0% | - | - |
| 10 | MikeThelen | Early (52) | `?GHRSVY` | `1C SH` (28, lv `?GRVY`) | `1C SH` (28, lv `?GRVY`) | 0.0% | - | 14:31 |
| 12 | MikeThelen | Middle (46) | `?CGNRVY` | `12D (E)NVY` (10, lv `?CGR`) | `10C V(A)C` (8, lv `?GNRY`) | 4.0% | Medium | - |
| 14 | MikeThelen | Middle (43) | `?CCGORZ` | `10B CZ(A)R` (21, lv `?CGO`) | `10B CZ(A)R` (21, lv `?CGO`) | 0.0% | - | - |
| 16 | MikeThelen | Middle (37) | `?CGIMOQ` | `B10 (C)OMIC` (22, lv `?GQ`) | `4J MOG` (21, lv `?CIQ`) | 5.7% | Medium | 9:43 |
| 18 | MikeThelen | Middle (30) | `?EGLOQS` | `13A Q(I)` (11, lv `?EGLOS`) | `13A Q(I)S` (24, lv `?EGLO`) | 1.7% | Small | 8:34 |
| 20 | MikeThelen | Middle (24) | `?EGGLOS` | `11G bOGGLES` (70) | `I8 SLOGGEd` (70) | 3.0% | Small | - |
| 22 | MikeThelen | Middle (11) | `ADEOPRU` | `14I POURED` (26, lv `A`) | `K8 POU(L)ARDE` (61) | 33.6% | Large | 4:02 |
| 24 | MikeThelen | Endgame (0) | `ADGISUW` | `N4 DAW` (33) | `15M WAG` (29) | +7 pts | Small | - |
| 26 | MikeThelen | Endgame (0) | `GISU` | `A13 (QI)S` (36) | `A13 (QI)S` (36) | 0.0% | - | ⏱️ 1:56 |

---

## High-Level Summary

MikeThelen defeated JohnKarris 364 to 333 in 13 turns using the NWL23 lexicon. The engine analysis recorded an estimated ELO of 1750, driven by 4 small mistakes, 3 medium mistakes, and 1 large mistake. Despite securing the win, multiple tactical inaccuracies throughout the middle game and pre-endgame negatively impacted equity and win probability.

## Key Mistake Patterns & Top Takeaways

1. Avoid dumping heavy power tiles or failing to capitalize on higher-scoring board spots, such as missing POULARDE on turn 22, which sacrificed 35 points and significant win equity.
2. Manage clock reserves more efficiently in complex middle-game spots to prevent late-stage unforced errors when transitioning into the endgame.
3. Balance rack leaves carefully when holding blank tiles, ensuring optimal vowel and consonant distributions remain rather than settling for sub-optimal scoring plays.

## Clock & Time-Trouble Review

The player maintained adequate time through most of the early and middle phases but burned significant chunks on turns 4, 10, 16, and 22. Entering time trouble on turn 26 (1:56 remaining) coincided with endgame execution under pressure, though no major time-trouble blunders were flagged on the final turn.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`?ABDRRX` — Small (0.3%, -0.7 eq) | Clock: 23:31):** Played `F6 DR(I)B` (11) vs. Optimal `F7 B(I)RD` (11). Played F6 DR(I)B for 11 points, missing F7 B(I)RD which preserved a cleaner ?ARX leave for a minor equity loss.
- **Turn 4 (`?AHIRSX` — Medium (4.7%, -9.7 eq) | Clock: 20:32):** Played `D4 HA` (24) vs. Optimal `4D H(O)AX` (28). Played D4 HA for 24 points, a medium mistake that missed 4D H(O)AX for 28 points while retaining a superior ?IRS leave.
- **Turn 6 (`?AIRSXY` — Optimal | Clock: 19:28):** Played `G3 XI` (36) vs. Optimal `G3 XI` (36). Played G3 XI for 36 points, executing the optimal move to capitalize on the board geometry while keeping a flexible ?ARSY leave.
- **Turn 8 (`?AARSVY` — Optimal):** Played `A1 A(J)AR` (36) vs. Optimal `A1 A(J)AR` (36). Played A1 A(J)AR for 36 points, matching the optimal line and retaining the ?SVY leave.
- **Turn 10 (`?GHRSVY` — Optimal | Clock: 14:31):** Played `1C SH` (28) vs. Optimal `1C SH` (28). Played 1C SH for 28 points, making the optimal choice to secure points while holding the ?GRVY leave.
- **Turn 12 (`?CGNRVY` — Medium (4.0%, -7.7 eq)):** Played `12D (E)NVY` (10) vs. Optimal `10C V(A)C` (8). Played 12D (E)NVY for 10 points, a medium mistake that sacrificed equity compared to 10C V(A)C.
- **Turn 14 (`?CCGORZ` — Optimal):** Played `10B CZ(A)R` (21) vs. Optimal `10B CZ(A)R` (21). Played 10B CZ(A)R for 21 points, executing the optimal play to make efficient use of the Z tile.
- **Turn 16 (`?CGIMOQ` — Medium (5.7%, -10.0 eq) | Clock: 9:43):** Played `B10 (C)OMIC` (22) vs. Optimal `4J MOG` (21). Played B10 (C)OMIC for 22 points, a medium mistake that overlooked 4J MOG for better positioning.
- **Turn 18 (`?EGLOQS` — Small (1.7%, -2.8 eq) | Clock: 8:34):** Played `13A Q(I)` (11) vs. Optimal `13A Q(I)S` (24). Played 13A Q(I) for 11 points, a small mistake that left the S on the rack instead of playing 13A Q(I)S for 24 points.
- **Turn 20 (`?EGGLOS` — Small (3.0%, -0.3 eq)):** Played `11G bOGGLES` (70) vs. Optimal `I8 SLOGGEd` (70). Played 11G bOGGLES for 70 points, a small mistake that missed slightly higher equity variations like I8 SLOGGEd.
- **Turn 22 (`ADEOPRU` — Large (33.6%, -50.9 eq) | Clock: 4:02):** Played `14I POURED` (26) vs. Optimal `K8 POU(L)ARDE` (61). Played 14I POURED for 26 points, a large mistake that badly missed K8 POU(L)ARDE for 61 points and severely dropped win equity.
- **Turn 24 (`ADGISUW` — Small (+7 pts)):** Played `N4 DAW` (33) vs. Optimal `15M WAG` (29). Played N4 DAW for 33 points during the endgame phase, marking a small adjustment in spread preservation.
- **Turn 26 (`GISU` — Optimal | Clock: 1:56 (Time Trouble)):** Played `A13 (QI)S` (36) vs. Optimal `A13 (QI)S` (36). Played A13 (QI)S for 36 points, executing the optimal endgame play under time trouble.
