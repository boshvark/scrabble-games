# Scrabble Game Analysis: Mike Baker vs. Mike Thelen

- **Final Score:** Mike Baker 291 – Mike Thelen 495
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 5 | 2.8% | 4/1/2 | 3.30 | 1750 | 3 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (80) | `?CDEEFM` | `I8 FEM` (17, lv `?CDE`) | `5G F(R)EMD` (22, lv `?CE`) | 0.0% | - | 23:37 |
| 4 | MikeThelen | Early (74) | `?CDEGOS` | `11D SOCaGED` (79) | `11E CODGErS` (99) | 10.0% | Large | 21:47 |
| 6 | MikeThelen | Early (64) | `AAGRSTY` | `10I (M)AG` (13, lv `ARSTY`) | `13B SAGY` (41, lv `ART`) | 8.8% | Large | - |
| 8 | MikeThelen | Early (58) | `AEORSTY` | `13B TYRO` (41, lv `AES`) | `13B OATY` (38, lv `ERS`) | 3.0% | Small | 16:58 |
| 10 | MikeThelen | Early (50) | `AELORSU` | `H11 (G)ULAR` (21, lv `EOS`) | `6J (J)OUAL` (14, lv `ERS`) | 5.2% | Medium | 14:23 |
| 12 | MikeThelen | Middle (42) | `BDEEIOS` | `15H (R)EBODIES` (89) | `15H (R)EBODIES` (89) | 0.0% | - | 13:57 |
| 14 | MikeThelen | Middle (31) | `EKORUWW` | `14N WO` (22, lv `EKRUW`) | `L4 WOW` (35, lv `EKRU`) | 0.0% | - | - |
| 16 | MikeThelen | Middle (25) | `?EKORUW` | `C3 WRE(C)K` (38, lv `?OU`) | `1L WOKE` (57, lv `?RU`) | 1.5% | Small | 10:10 |
| 18 | MikeThelen | Middle (17) | `?FOOPUU` | `1M OOF` (23, lv `?PUU`) | `(exch FOOUU)` (0, lv `?P`) | 0.3% | Small | 9:10 |
| 20 | MikeThelen | Middle (11) | `?AAIPUU` | `M5 PIU` (13, lv `?AAU`) | `(exch AAIUU)` (0, lv `?P`) | 2.3% | Small | - |
| 22 | MikeThelen | EarlyPE (5) | `?AAHNTU` | `4F HA(B)U` (19, lv `?ANT`) | `4F HA(B)U` (19, lv `?ANT`) | 0.0% | - | 5:15 |
| 24 | MikeThelen | Endgame (0) | `?AENSTZ` | `A1 ZANiEST` (106) | `A1 ZANiEST` (106) | 0.0% | - | - |

---

## High-Level Summary

Mike Thelen defeated Mike Baker 495-291 in a 12-turn game, registering a mistake index of 3.30 and an estimated Elo of 1750. The performance included four small mistakes, one medium error, and two large errors across the match. Despite the inaccuracies, strong conversions in the middle game and endgame secured the win.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal bingo extensions like 11E CODGErS over sub-optimal anagram placements to maximize immediate scoring and leave control.
2. Avoid leaving heavy consonant dumps or unplayable duplicates on the rack when superior opening or mid-board scoring spots exist, as seen on turn 6.
3. Manage the pre-endgame tile pool carefully by executing exchanges on dead vowel-heavy racks rather than dumping power tiles for low scores.

## Clock & Time-Trouble Review

Clock usage remained steady throughout the match, with remaining time never dipping into time trouble (<= 3:00). All decisions were made with adequate time buffers, indicating that inaccuracies stemmed from tactical miscalculations rather than time pressure.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`?CDEEFM` — Optimal | Clock: 23:37):** Played `I8 FEM` (17) vs. Optimal `5G F(R)EMD` (22). Played I8 FEM for 17 points, leaving ?CDE. The alternative 5G FREMD offered a slightly better leave of ?CE for 22 points.
- **Turn 4 (`?CDEGOS` — Large (10.0%, -21.4 eq) | Clock: 21:47):** Played `11D SOCaGED` (79) vs. Optimal `11E CODGErS` (99). Played 11D SOCaGED for 79 points, a large error that missed the optimal 11E CODGErS for 99 points with an empty leave.
- **Turn 6 (`AAGRSTY` — Large (8.8%, -18.3 eq)):** Played `10I (M)AG` (13) vs. Optimal `13B SAGY` (41). Played 10I MAG for 13 points, incurring a large penalty by failing to play 13B SAGY for 41 points and a superior ART leave.
- **Turn 8 (`AEORSTY` — Small (3.0%, -5.9 eq) | Clock: 16:58):** Played `13B TYRO` (41) vs. Optimal `13B OATY` (38). Played 13B TYRO for 41 points with an AES leave, representing a minor inaccuracy compared to 13B OATY.
- **Turn 10 (`AELORSU` — Medium (5.2%, -9.5 eq) | Clock: 14:23):** Played `H11 (G)ULAR` (21) vs. Optimal `6J (J)OUAL` (14). Played H11 GULAR for 21 points, a medium mistake that missed the defensive 6J JOUAL line.
- **Turn 12 (`BDEEIOS` — Optimal | Clock: 13:57):** Played `15H (R)EBODIES` (89) vs. Optimal `15H (R)EBODIES` (89). Played 15H REBODIES for 89 points, executing the optimal scoring line with an empty leave.
- **Turn 14 (`EKORUWW` — Optimal):** Played `14N WO` (22) vs. Optimal `L4 WOW` (35). Played 14N WO for 22 points, a near-optimal alternative to L4 WOW which offered 35 points.
- **Turn 16 (`?EKORUW` — Small (1.5%, -27.9 eq) | Clock: 10:10):** Played `C3 WRE(C)K` (38) vs. Optimal `1L WOKE` (57). Played C3 WRECK for 38 points, a small error that sacrificed board position compared to 1L WOKE for 57 points.
- **Turn 18 (`?FOOPUU` — Small (0.3%, -0.6 eq) | Clock: 9:10):** Played `1M OOF` (23) vs. Optimal `(exch FOOUU)` (0). Played 1M OOF for 23 points instead of exchanging FOOUU to clear dead duplicate vowels.
- **Turn 20 (`?AAIPUU` — Small (2.3%, -16.8 eq)):** Played `M5 PIU` (13) vs. Optimal `(exch AAIUU)` (0). Played M5 PIU for 13 points, a minor sub-optimal play compared to an AAIUU tile exchange.
- **Turn 22 (`?AAHNTU` — Optimal | Clock: 5:15):** Played `4F HA(B)U` (19) vs. Optimal `4F HA(B)U` (19). Played 4F HABU for 19 points, matching the optimal move and retaining a strong ?ANT leave.
- **Turn 24 (`?AENSTZ` — Optimal):** Played `A1 ZANiEST` (106) vs. Optimal `A1 ZANiEST` (106). Played A1 ZANiEST for 106 points, cleanly executing the optimal endgame out.
