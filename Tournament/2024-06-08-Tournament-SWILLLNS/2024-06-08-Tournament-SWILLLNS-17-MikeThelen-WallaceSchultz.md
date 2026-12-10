# Scrabble Game Analysis: Mike Thelen vs. Wallace Schultz

- **Final Score:** Mike Thelen 434 – Wallace Schultz 421
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 4 | 4.3% | 4/3/2 | 4.30 | 1637 | 4 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `AESSTUW` | `(exch UW)` (0, lv `AESST`) | `8H AW` (10, lv `ESSTU`) | 1.2% | Small | - |
| 3 | MikeThelen | Early (81) | `AELSSTU` | `9B SALUTES` (68) | `4F SU(B)LATES` (70) | 2.9% | Small | - |
| 5 | MikeThelen | Early (68) | `BEEKLMU` | `8A LEK` (29, lv `BEMU`) | `8A LEKE` (38, lv `BMU`) | 4.8% | Medium | - |
| 7 | MikeThelen | Early (63) | `?BEFLMU` | `K3 FL(A)MBEaU` (64) | `A1 BLaMEFU(L)` (101) | 15.8% | Large | 17:58 |
| 9 | MikeThelen | Middle (49) | `AEOORTT` | `4D TO(R)` (11, lv `AEORT`) | `J5 (D)OAT` (20, lv `EORT`) | 6.5% | Medium | - |
| 11 | MikeThelen | Middle (44) | `AEHIORT` | `12H THIO(u)REA` (62) | `12H THIO(u)REA` (62) | 0.0% | - | 15:38 |
| 13 | MikeThelen | Middle (33) | `MNNORTV` | `H12 (T)ORN` (12, lv `MNTV`) | `13G NOM` (21, lv `NRTV`) | 8.3% | Large | 9:45 |
| 15 | MikeThelen | Middle (25) | `ADMNTUV` | `15M MUD` (31, lv `ANTV`) | `15M MUD` (31, lv `ANTV`) | 0.0% | - | 8:16 |
| 17 | MikeThelen | Middle (21) | `AEINSTV` | `M2 NATIVES` (75) | `M2 NATIVES` (75) | 0.0% | - | 7:27 |
| 19 | MikeThelen | Middle (13) | `DHIINYZ` | `F9 (T)IYIN` (10, lv `DHZ`) | `10E HID` (21, lv `INYZ`) | 1.3% | Small | - |
| 21 | MikeThelen | EarlyPE (2) | `CDHIIWZ` | `I3 ZI(N)` (26, lv `CDHIW`) | `15F DI(N)` (4, lv `CHIWZ`) | 6.2% | Medium | - |
| 23 | MikeThelen | Endgame (0) | `CDHIIOW` | `C12 WICH` (35) | `C12 WICH` (35) | 0.0% | - | - |
| 25 | MikeThelen | Endgame (0) | `DIO` | `15F DI(N)O` (5) | `B12 OD` (14) | +4 pts | Small | - |

---

## High-Level Summary

Mike Thelen defeated Wallace Schultz 434-421 in a tightly contested game of NWL23. The player recorded an estimated ELO of 1637 with a mistake index of 4.3, featuring four small mistakes, three medium mistakes, and two large mistakes. Inaccuracies on power tiles and conversion opportunities prevented a cleaner margin, though accurate midgame tracking secured the narrow win.

## Key Mistake Patterns & Top Takeaways

1. Prioritize heavy scoring opportunities with blank tiles, such as playing BLaMEFUL over FLAMBEAU on turn 7 to maximize equity and board control.
2. Manage power tiles and low-scoring dumps carefully in the pre-endgame; dumping Z for 26 points on turn 21 unnecessarily conceded optimal endgame structure.
3. Balance rack leaves effectively during the opening and early middle game to retain vowel-consonant equilibrium rather than relying on reactive exchanges.

## Clock & Time-Trouble Review

Clock usage was generally steady throughout the match, with sufficient time remaining in the mid-to-late phases. No moves were executed under strict time trouble conditions (<= 3:00 left), indicating that errors stemmed from tactical miscalculation rather than time pressure.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AESSTUW` — Small (1.2%, -2.7 eq)):** Played `(exch UW)` (0) vs. Optimal `8H AW` (10). Exchanging UW off AESSTUW is slightly inaccurate compared to opening with AW at 8H, as retaining the S for pairing potential holds higher immediate equity.
- **Turn 3 (`AELSSTU` — Small (2.9%, -6.5 eq)):** Played `9B SALUTES` (68) vs. Optimal `4F SU(B)LATES` (70). Playing 9B SALUTES for 68 is a solid scoring choice, though 4F SUBPLATES offers marginally superior board structure and equity.
- **Turn 5 (`BEEKLMU` — Medium (4.8%, -9.9 eq)):** Played `8A LEK` (29) vs. Optimal `8A LEKE` (38). Dropping to LEK instead of extending to LEKE misses critical board connectivity and scoring value with the K.
- **Turn 7 (`?BEFLMU` — Large (15.8%, -42.3 eq) | Clock: 17:58):** Played `K3 FL(A)MBEaU` (64) vs. Optimal `A1 BLaMEFU(L)` (101). Playing FLAMBEAU for 64 misses the optimal A1 BLaMEFUL bingo for 101, representing a large win probability loss on a blank-holding turn.
- **Turn 9 (`AEOORTT` — Medium (6.5%, -12.2 eq)):** Played `4D TO(R)` (11) vs. Optimal `J5 (D)OAT` (20). Dumping TO(R) for 11 leaves a sub-optimal scoring line compared to J5 DOAT, yielding unnecessary tempo to the opponent.
- **Turn 11 (`AEHIORT` — Optimal | Clock: 15:38):** Played `12H THIO(u)REA` (62) vs. Optimal `12H THIO(u)REA` (62). The engine-optimal THIOUREA conversion at 12H executes cleanly for 62 points with zero equity loss.
- **Turn 13 (`MNNORTV` — Large (8.3%, -12.3 eq) | Clock: 9:45):** Played `H12 (T)ORN` (12) vs. Optimal `13G NOM` (21). Playing TORN at H12 for 12 points gives up too much ground compared to 13G NOM, hurting pre-endgame flexibility.
- **Turn 15 (`ADMNTUV` — Optimal | Clock: 8:16):** Played `15M MUD` (31) vs. Optimal `15M MUD` (31). MUD at 15M is an accurate execution, perfectly matching the engine top choice for 31 points.
- **Turn 17 (`AEINSTV` — Optimal | Clock: 7:27):** Played `M2 NATIVES` (75) vs. Optimal `M2 NATIVES` (75). NATIVES at M2 is played precisely, capitalizing on open board geometry for 75 points and securing the win percentage.
- **Turn 19 (`DHIINYZ` — Small (1.3%, -12.2 eq)):** Played `F9 (T)IYIN` (10) vs. Optimal `10E HID` (21). TIYIN at F9 scores 10, slightly conceding equity relative to 10E HID in a restricted late-bag phase.
- **Turn 21 (`CDHIIWZ` — Medium (6.2%, --0.8 eq)):** Played `I3 ZI(N)` (26) vs. Optimal `15F DI(N)` (4). ZIN at I3 plays for 26 points, but retaining the Z for a better board position or scoring higher with WIZ at C12 was mathematically superior.
- **Turn 23 (`CDHIIOW` — Optimal):** Played `C12 WICH` (35) vs. Optimal `C12 WICH` (35). WICH at C12 is a forced optimal endgame play, locking down the remaining board space efficiently.
- **Turn 25 (`DIO` — Small (+4 pts)):** Played `15F DI(N)O` (5) vs. Optimal `B12 OD` (14). DINO at 15F concludes the game cleanly, picking up the remaining points despite missing the tighter OD play at B12.
