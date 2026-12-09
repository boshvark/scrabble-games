# Scrabble Game Analysis: Mike Thelen vs. Carl Johnson

- **Final Score:** Mike Thelen 364 – Carl Johnson 431
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 2 | 7.0% | 3/3/6 | 8.10 | 1162 | 2 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `CDEERVZ` | `8G ZED` (26, lv `CERV`) | `8D CEZVE` (44, lv `DR`) | 9.2% | Large | 24:02 |
| 3 | MikeThelen | Early (79) | `ACEIRRV` | `9F VAR` (21, lv `CEIR`) | `9D VICAR` (25, lv `ER`) | 0.5% | Small | 22:47 |
| 5 | MikeThelen | Early (69) | `BCEIORX` | `G8 (ZA)X` (19, lv `BCEIOR`) | `J4 BOX(HAUL)` (35, lv `CEIR`) | 8.1% | Large | - |
| 7 | MikeThelen | Early (63) | `BCEIOPR` | `4L PROB` (32, lv `CEI`) | `4L BOEP` (32, lv `CIR`) | 1.1% | Small | 15:15 |
| 9 | MikeThelen | Early (56) | `CEEIINR` | `F9 (V)EIN` (20, lv `CEIR`) | `5E REC(L)INE` (36, lv `I`) | 5.3% | Medium | 13:05 |
| 11 | MikeThelen | Middle (48) | `CEEIIRS` | `12B EIRE(N)ICS` (76) | `12B EIRE(N)ICS` (76) | 0.0% | - | 12:06 |
| 13 | MikeThelen | Middle (37) | `BEEKRSS` | `(Pass)` (0, lv `BEEKRSS`) | `E10 SK(E)E` (38, lv `BERS`) | 24.0% | Large | 10:25 |
| 15 | MikeThelen | Middle (34) | `BEEKRSS` | `E10 SK(E)E` (38, lv `BERS`) | `E10 SK(E)E` (38, lv `BERS`) | 0.0% | - | - |
| 17 | MikeThelen | Middle (24) | `BDEEORS` | `L8 BORED` (37, lv `ES`) | `2C REDBO(N)ES` (75) | 18.4% | Large | 7:19 |
| 19 | MikeThelen | Middle (16) | `DEFISUY` | `15K (D)EIFY` (39, lv `DSU`) | `14J F(E)UED` (34, lv `ISY`) | 2.3% | Small | - |
| 21 | MikeThelen | Middle (9) | `AADEOSU` | `J13 AD` (16, lv `AEOSU`) | `6N OU` (9, lv `AADES`) | 4.4% | Medium | 4:10 |
| 23 | MikeThelen | EarlyPE (4) | `AEOORSU` | `7H (F)O(H)` (14, lv `AEORSU`) | `6N OO` (9, lv `AERSU`) | 5.6% | Medium | ⏱️ 2:25 |
| 25 | MikeThelen | PEG (1) | `AEIORSU` | `1A ARIOSE` (26, lv `U`) | `9B O(C)A` (5, lv `EIRSU`) | 12.5% | Large | ⏱️ 1:34 |
| 27 | MikeThelen | Endgame (0) | `UY` | `(Pass)` (0) | `6N YU` (27) | +52 pts | Large | - |

---

## High-Level Summary

Mike Thelen lost to Carl Johnson 364-431 with an estimated ELO of 1162 and a mistake index of 8.1. The game featured multiple large and medium inaccuracies, including a costly turn 13 pass and missed opportunities to contest the board. Overall accuracy suffered from suboptimal rack management and endgame conversion errors.

## Key Mistake Patterns & Top Takeaways

1. Prioritize playing out heavy tiles or low-scoring hooks rather than passing, as seen on turn 13 where passing resulted in a massive equity loss.
2. Evaluate defensive and offensive board geometries more thoroughly to avoid missing high-scoring placements like REDBONES on turn 17.
3. Manage time reserves more evenly to prevent compounding errors during late-game time trouble phases.

## Clock & Time-Trouble Review

Clock times were recorded, showing the player entered time trouble near the end of the game with under three minutes remaining. Several late turns reflect decreased deliberation time leading to sub-optimal positional choices.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`CDEERVZ` — Large (9.2%, -21.7 eq) | Clock: 24:02):** Played `8G ZED` (26) vs. Optimal `8D CEZVE` (44). Played 8G ZED for 26 points, missing the higher-scoring 8D CEZVE which left a stronger DR rack.
- **Turn 3 (`ACEIRRV` — Small (0.5%, -1.2 eq) | Clock: 22:47):** Played `9F VAR` (21) vs. Optimal `9D VICAR` (25). Played 9F VAR for 21 points; a small accuracy loss compared to 9D VICAR.
- **Turn 5 (`BCEIORX` — Large (8.1%, -22.2 eq)):** Played `G8 (ZA)X` (19) vs. Optimal `J4 BOX(HAUL)` (35). Played G8 ZA(X) for 19 points, missing the much stronger J4 BOXHAUL which capitalized better on board structure.
- **Turn 7 (`BCEIOPR` — Small (1.1%, -2.3 eq) | Clock: 15:15):** Played `4L PROB` (32) vs. Optimal `4L BOEP` (32). Played 4L PROB for 32 points, a minor deviation from the slightly better CEI leave with BOEP.
- **Turn 9 (`CEEIINR` — Medium (5.3%, -13.6 eq) | Clock: 13:05):** Played `F9 (V)EIN` (20) vs. Optimal `5E REC(L)INE` (36). Played F9 VEIN for 20 points, missing the positional strength and scoring of 5E RECLINE.
- **Turn 11 (`CEEIIRS` — Optimal | Clock: 12:06):** Played `12B EIRE(N)ICS` (76) vs. Optimal `12B EIRE(N)ICS` (76). Played 12B EIREPACS for 76 points, executing the optimal bingo cleanly.
- **Turn 13 (`BEEKRSS` — Large (24.0%, -40.4 eq) | Clock: 10:25):** Played `(Pass)` (0) vs. Optimal `E10 SK(E)E` (38). Passed with BEEKRSS, incurring a large penalty when E10 SKEE was available to clear tiles and maintain win equity.
- **Turn 15 (`BEEKRSS` — Optimal):** Played `E10 SK(E)E` (38) vs. Optimal `E10 SK(E)E` (38). Played E10 SKEE for 38 points, matching the optimal move to salvage the rack after the previous pass.
- **Turn 17 (`BDEEORS` — Large (18.4%, -23.9 eq) | Clock: 7:19):** Played `L8 BORED` (37) vs. Optimal `2C REDBO(N)ES` (75). Played L8 BORED for 37 points, missing the high-scoring conversion 2C REDBONES.
- **Turn 19 (`DEFISUY` — Small (2.3%, -1.2 eq)):** Played `15K (D)EIFY` (39) vs. Optimal `14J F(E)UED` (34). Played 15K DEIFY for 39 points, a slight preference over 14J FEUED.
- **Turn 21 (`AADEOSU` — Medium (4.4%, -5.7 eq) | Clock: 4:10):** Played `J13 AD` (16) vs. Optimal `6N OU` (9). Played J13 AD for 16 points, a medium mistake in tile preservation compared to 6N OU.
- **Turn 23 (`AEOORSU` — Medium (5.6%, -11.2 eq) | Clock: 2:25 (Time Trouble)):** Played `7H (F)O(H)` (14) vs. Optimal `6N OO` (9). Played 7H FO(H) for 14 points under time trouble, missing 6N OO.
- **Turn 25 (`AEIORSU` — Large (12.5%) | Clock: 1:34 (Time Trouble)):** Played `1A ARIOSE` (26) vs. Optimal `9B O(C)A` (5). Played 1A ARIOSE for 26 points in time trouble, a large error in endgame spread management.
- **Turn 27 (`UY` — Large (+52 pts)):** Played `(Pass)` (0) vs. Optimal `6N YU` (27). Passed with UY in the endgame, failing to play 6N YU for 27 points and dropping critical spread.
