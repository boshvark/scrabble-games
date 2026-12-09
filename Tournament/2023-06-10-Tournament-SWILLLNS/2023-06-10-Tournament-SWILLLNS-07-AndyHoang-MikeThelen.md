# Scrabble Game Analysis: Andy Hoang vs. Mike Thelen

- **Final Score:** Andy Hoang 391 – Mike Thelen 291
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 5 | 3.8% | 4/1/4 | 5.30 | 1512 | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (81) | `DOOPRRV` | `9F PROD` (20, lv `ORV`) | `9F PROD` (20, lv `ORV`) | 0.0% | - | 22:32 |
| 4 | MikeThelen | Early (74) | `EHORSVV` | `11E HOVER` (31, lv `SV`) | `11E HOVER` (31, lv `SV`) | 0.0% | - | 21:32 |
| 6 | MikeThelen | Early (62) | `AAESTVZ` | `O8 ZETAS` (55, lv `AV`) | `O8 ZETAS` (55, lv `AV`) | 0.0% | - | 19:09 |
| 8 | MikeThelen | Early (54) | `AGIIMVY` | `12C GAMY` (32, lv `IIV`) | `12A VIGIA` (31, lv `MY`) | 1.2% | Small | - |
| 10 | MikeThelen | Middle (46) | `IIIIRTV` | `(exch VIIIIT)` (0) | `(exch IIIV)` (0, lv `IRT`) | 0.0% | - | - |
| 12 | MikeThelen | Middle (44) | `ABEEQRW` | `8K WARE(Z)` (18, lv `BEQ`) | `M7 BREW` (19, lv `AEQ`) | 1.3% | Small | 14:07 |
| 14 | MikeThelen | Middle (37) | `BEKNQRW` | `6L BREW` (16, lv `KNQ`) | `K5 BR(OW)N` (20, lv `EKQW`) | 1.7% | Small | - |
| 16 | MikeThelen | Middle (31) | `AIKNQTU` | `4J QUAINT` (42, lv `K`) | `4J QUAINT` (42, lv `K`) | 0.0% | - | 9:39 |
| 18 | MikeThelen | Middle (23) | `EFIKNTT` | `D6 TI(F)F` (10, lv `EKNT`) | `7C KIEF` (31, lv `NTT`) | 14.0% | Large | 6:41 |
| 20 | MikeThelen | Middle (17) | `DEKNNST` | `6F DENT` (16, lv `KNS`) | `F4 N(I)T` (5, lv `DEKNS`) | 0.3% | Small | 5:23 |
| 22 | MikeThelen | Middle (12) | `BKNNSTV` | `(exch BKVN)` (0) | `(exch BNNTV)` (0, lv `KS`) | 5.0% | Medium | - |
| 24 | MikeThelen | Middle (11) | `EILNSTT` | `H1 LISTE(N)` (21, lv `NT`) | `K3 T(UN)` (3, lv `EILNST`) | 7.2% | Large | 3:29 |
| 26 | MikeThelen | EarlyPE (5) | `CIIKNTV` | `2F KN(I)T` (20, lv `CIIV`) | `2E VIN(I)C` (14, lv `IKT`) | 18.4% | Large | - |
| 28 | MikeThelen | Endgame (0) | `BCEIIJV` | `E3 JE(E)` (10) | `10M J(ET)` (10) | +74 pts | Large | ⏱️ 0:47 |

---

## High-Level Summary

MikeThelen lost to Andy Hoang 291-391 in a 14-turn game featuring heavy inaccuracies. The engine evaluates the performance at an estimated 1512 ELO, marked by a high mistake index of 5.3 across four large and one medium error. Costly sub-optimal exchanges, tactical oversights, and endgame miscalculations drove the final spread deficit.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal tile exchanges in congested late-bag phases; dumping unbalanced power tiles without strict leave preservation hurts win equity.
2. Monitor tile tracking closely in the pre-endgame to avoid missing defensive blocks or superior scoring lines, such as failing to convert key leaves on turns 18 and 26.
3. Manage clock reserves more evenly to prevent critical errors in time trouble, as seen in the severe spread loss on the final endgame turn.

## Clock & Time-Trouble Review

The player burned substantial clock early, dropping into severe time trouble (under 3 minutes) by turn 28 where a large 74-point spread loss occurred. Time management deteriorated in the middle and late phases, directly contributing to unforced tactical inaccuracies.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`DOOPRRV` — Optimal | Clock: 22:32):** Played `9F PROD` (20) vs. Optimal `9F PROD` (20). Played PROD for 20 points, correctly retaining an ORV leave with no equity loss.
- **Turn 4 (`EHORSVV` — Optimal | Clock: 21:32):** Played `11E HOVER` (31) vs. Optimal `11E HOVER` (31). Executed HOVER for 31 points cleanly, maintaining a strong SV leave.
- **Turn 6 (`AAESTVZ` — Optimal | Clock: 19:09):** Played `O8 ZETAS` (55) vs. Optimal `O8 ZETAS` (55). Capitalized on the Z tile with ZETAS for 55 points, holding an AV leave.
- **Turn 8 (`AGIIMVY` — Small (1.2%, -3.2 eq)):** Played `12C GAMY` (32) vs. Optimal `12A VIGIA` (31). Opted for GAMY over VIGIA, incurring a small equity loss by keeping an awkward IIV leave.
- **Turn 10 (`IIIIRTV` — Optimal):** Played `(exch VIIIIT)` (0) vs. Optimal `(exch IIIV)` (0). Exchanged IIIITV to dump excessive vowels and low-equity duplicates, finding a reasonable sub-optimal leave.
- **Turn 12 (`ABEEQRW` — Small (1.3%, -2.6 eq) | Clock: 14:07):** Played `8K WARE(Z)` (18) vs. Optimal `M7 BREW` (19). Played WARE(Z) for a small loss, missing the slightly cleaner BREW line.
- **Turn 14 (`BEKNQRW` — Small (1.7%, -3.7 eq)):** Played `6L BREW` (16) vs. Optimal `K5 BR(OW)N` (20). Dropped BREW for 16 points, missing the optimal K5 BR(OW)N line which offered better equity.
- **Turn 16 (`AIKNQTU` — Optimal | Clock: 9:39):** Played `4J QUAINT` (42) vs. Optimal `4J QUAINT` (42). Played QUAINT cleanly for 42 points, capturing the optimal top-candidate line and keeping a single K.
- **Turn 18 (`EFIKNTT` — Large (14.0%, -25.3 eq) | Clock: 6:41):** Played `D6 TI(F)F` (10) vs. Optimal `7C KIEF` (31). Committed a large mistake by playing TI(F)F for 10 points, forfeiting significant equity compared to KIEF.
- **Turn 20 (`DEKNNST` — Small (0.3%, --1.7 eq) | Clock: 5:23):** Played `6F DENT` (16) vs. Optimal `F4 N(I)T` (5). Played DENT for 16 points in a tight bag phase, yielding a minor equity drop against defensive options.
- **Turn 22 (`BKNNSTV` — Medium (5.0%)):** Played `(exch BKVN)` (0) vs. Optimal `(exch BNNTV)` (0). Executed a medium-mistake exchange of BKVN, failing to maximize the optimal BNNTV pool structure.
- **Turn 24 (`EILNSTT` — Large (7.2%, -10.9 eq) | Clock: 3:29):** Played `H1 LISTE(N)` (21) vs. Optimal `K3 T(UN)` (3). Played LISTEN for 21 points, representing a large mistake that sacrificed board tempo and equity.
- **Turn 26 (`CIIKNTV` — Large (18.4%, -16.0 eq)):** Played `2F KN(I)T` (20) vs. Optimal `2E VIN(I)C` (14). Played KNIT for 20 points, missing the superior VIN(I)C positioning in the pre-endgame.
- **Turn 28 (`BCEIIJV` — Large (+74 pts) | Clock: 0:47 (Time Trouble)):** Played `E3 JE(E)` (10) vs. Optimal `10M J(ET)` (10). Operating in time trouble with 47 seconds remaining, played JE(E) which resulted in a massive 74-point spread loss in the endgame.
