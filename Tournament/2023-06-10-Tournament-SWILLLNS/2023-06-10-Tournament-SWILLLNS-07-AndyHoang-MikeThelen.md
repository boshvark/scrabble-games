# Scrabble Game Analysis: Andy Hoang vs. Mike Thelen

- **Final Score:** Andy Hoang 391 – Mike Thelen 291
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 4 | 4.3% | 4/3/3 | 5.30 | 1512 | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (81) | `DOOPRRV` | `9F PROD` (20, lv `ORV`) | `F6 DR(O)OP` (18, lv `ORV`) | 0.9% | Small | 22:32 |
| 4 | MikeThelen | Early (74) | `EHORSVV` | `11E HOVER` (31, lv `SV`) | `11E HOVER` (31, lv `SV`) | 0.0% | - | 21:32 |
| 6 | MikeThelen | Early (62) | `AAESTVZ` | `O8 ZETAS` (55, lv `AV`) | `O8 ZETAS` (55, lv `AV`) | 0.0% | - | 19:09 |
| 8 | MikeThelen | Early (54) | `AGIIMVY` | `12C GAMY` (32, lv `IIV`) | `12A VIGIA` (31, lv `MY`) | 0.9% | Small | - |
| 10 | MikeThelen | Middle (46) | `IIIIRTV` | `(exch VIIIIT)` (0) | `(exch IIIITV)` (0, lv `R`) | 0.0% | - | - |
| 12 | MikeThelen | Middle (44) | `ABEEQRW` | `8K WARE(Z)` (18, lv `BEQ`) | `D5 WAQ(F)` (19, lv `BEER`) | 1.7% | Small | 14:07 |
| 14 | MikeThelen | Middle (37) | `BEKNQRW` | `6L BREW` (16, lv `KNQ`) | `7E EWK` (37, lv `BNQR`) | 6.8% | Medium | - |
| 16 | MikeThelen | Middle (31) | `AIKNQTU` | `4J QUAINT` (42, lv `K`) | `4J QUAINT` (42, lv `K`) | 0.0% | - | 9:39 |
| 18 | MikeThelen | Middle (23) | `EFIKNTT` | `D6 TI(F)F` (10, lv `EKNT`) | `7C KIEF` (31, lv `NTT`) | 10.2% | Large | 6:41 |
| 20 | MikeThelen | Middle (17) | `DEKNNST` | `6F DENT` (16, lv `KNS`) | `3K NEK` (31, lv `DNST`) | 5.7% | Medium | 5:23 |
| 22 | MikeThelen | Middle (12) | `BKNNSTV` | `(exch BKVN)` (0) | `(exch BNV)` (0, lv `KNST`) | 4.3% | Medium | - |
| 24 | MikeThelen | Middle (11) | `EILNSTT` | `H1 LISTE(N)` (21, lv `NT`) | `4F LIT` (8, lv `ENST`) | 2.7% | Small | 3:29 |
| 26 | MikeThelen | EarlyPE (5) | `CIIKNTV` | `2F KN(I)T` (20, lv `CIIV`) | `E2 CIV(E)` (9, lv `IKNT`) | 22.8% | Large | - |
| 28 | MikeThelen | Endgame (0) | `BCEIIJV` | `E3 JE(E)` (10) | `B7 JIVE` (26) | +26 pts | Large | ⏱️ 0:47 |

---

## High-Level Summary

MikeThelen lost to Andy Hoang 391-291 with an estimated ELO of 1512 and a mistake index of 5.3. The game featured multiple medium and large tactical errors, particularly in managing power tiles and endgame precision. Suboptimal rack balancing and point leaks compounded across the middle and late phases, dragging down win equity.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal tile exchanges over deadweight plays when stuck with heavy consonant clusters or duplicate low-equity tiles, such as the inefficient exchange on turn 22.
2. Pay closer attention to board geometry and high-scoring defensive intersections when holding power tiles like the Q or J in the pre-endgame and endgame phases.
3. Manage clock usage more efficiently to avoid compounding late-game pressure, which directly contributed to the large tactical error on turn 28.

## Clock & Time-Trouble Review

Clock management deteriorated severely in the second half of the game, culminating in entering time trouble (under 3:00) by turn 28. Heavy time consumption on earlier turns like turn 12 and 16 left insufficient reserves, directly resulting in a large endgame valuation mistake under the 47-second mark.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`DOOPRRV` — Small (0.9%, -1.8 eq) | Clock: 22:32):** Played `9F PROD` (20) vs. Optimal `F6 DR(O)OP` (18). Playing 9F PROD for 20 is a small inaccuracy compared to F6 DROOP; keeping ORV with a balanced board opening is standard, but coordinate selection mattered slightly.
- **Turn 4 (`EHORSVV` — Optimal | Clock: 21:32):** Played `11E HOVER` (31) vs. Optimal `11E HOVER` (31). 11E HOVER for 31 correctly preserves the SV leave while utilizing available board structure for a solid mid-bag score.
- **Turn 6 (`AAESTVZ` — Optimal | Clock: 19:09):** Played `O8 ZETAS` (55) vs. Optimal `O8 ZETAS` (55). O8 ZETAS is optimal, using the Z effectively for 55 points while leaving a workable AV.
- **Turn 8 (`AGIIMVY` — Small (0.9%, -3.0 eq)):** Played `12C GAMY` (32) vs. Optimal `12A VIGIA` (31). 12C GAMY scores 32 but leaves IIV, a slight downgrade in win equity compared to 12A VIGIA which manages vowel balance better.
- **Turn 10 (`IIIIRTV` — Optimal):** Played `(exch VIIIIT)` (0) vs. Optimal `(exch IIIITV)` (0). Exchanging IIIIRTV to retain R is a sound decision given the heavily flooded vowel rack.
- **Turn 12 (`ABEEQRW` — Small (1.7%, -2.0 eq) | Clock: 14:07):** Played `8K WARE(Z)` (18) vs. Optimal `D5 WAQ(F)` (19). 8K WAREZ scores 18 points after burning over five minutes of clock, missing the slightly superior D5 WAQF line.
- **Turn 14 (`BEKNQRW` — Medium (6.8%, -12.2 eq)):** Played `6L BREW` (16) vs. Optimal `7E EWK` (37). 6L BREW for 16 is a medium mistake, dropping equity significantly by failing to capitalize on 7E EWK.
- **Turn 16 (`AIKNQTU` — Optimal | Clock: 9:39):** Played `4J QUAINT` (42) vs. Optimal `4J QUAINT` (42). 4J QUAINT is the optimal use of the Q, scoring 42 and dumping the heavy combination cleanly while retaining K.
- **Turn 18 (`EFIKNTT` — Large (10.2%, -18.6 eq) | Clock: 6:41):** Played `D6 TI(F)F` (10) vs. Optimal `7C KIEF` (31). D6 TIFF for 10 is a large error (-10.17% win equity), completely missing the stronger 7C KIEF scoring 31.
- **Turn 20 (`DEKNNST` — Medium (5.7%, -7.7 eq) | Clock: 5:23):** Played `6F DENT` (16) vs. Optimal `3K NEK` (31). 6F DENT for 16 is a medium mistake; 3K NEK was available for 31 points and much better structural control.
- **Turn 22 (`BKNNSTV` — Medium (4.3%)):** Played `(exch BKVN)` (0) vs. Optimal `(exch BNV)` (0). Exchanging BKVN is a medium error; retaining a cleaner subset like BNV or BNNV is mathematically superior in a tight bag.
- **Turn 24 (`EILNSTT` — Small (2.7%, -6.0 eq) | Clock: 3:29):** Played `H1 LISTE(N)` (21) vs. Optimal `4F LIT` (8). H1 LISTEN scores 21, a small inaccuracy compared to lighter positional alternatives like 4F LIT.
- **Turn 26 (`CIIKNTV` — Large (22.8%, -18.3 eq)):** Played `2F KN(I)T` (20) vs. Optimal `E2 CIV(E)` (9). 2F KNIT for 20 is a large mistake, losing over 22% win equity when defensive alternatives like E2 CIVE preserved better board position.
- **Turn 28 (`BCEIIJV` — Large (+26 pts) | Clock: 0:47 (Time Trouble)):** Played `E3 JE(E)` (10) vs. Optimal `B7 JIVE` (26). Played E3 JEE for 10 under time trouble, missing B7 JIVE for 26 which cost a massive 26-point swing in the endgame.
