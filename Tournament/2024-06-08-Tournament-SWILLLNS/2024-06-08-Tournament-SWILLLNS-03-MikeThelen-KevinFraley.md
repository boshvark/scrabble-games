# Scrabble Game Analysis: Mike Thelen vs. Kevin Fraley

- **Final Score:** Mike Thelen 548 – Kevin Fraley 339
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 5 | 2.1% | 6/0/2 | 3.20 | 1762 | 3 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `BDEHJNT` | `8G NTH` (12, lv `BDEJ`) | `8F NTH` (12, lv `BDEJ`) | 0.3% | Small | 24:26 |
| 3 | MikeThelen | Early (80) | `BDDEIJT` | `(exch BDJEDIT)` (0) | `10E DEBT` (24, lv `DIJ`) | 10.4% | Large | 22:59 |
| 5 | MikeThelen | Early (73) | `?AAISTU` | `L4 AmAUTIS` (74) | `L4 yAUTIAS` (74) | 0.0% | - | 20:58 |
| 7 | MikeThelen | Early (64) | `AFINSTV` | `9K V(I)N` (20, lv `AFIST`) | `6K F(A)VA` (12, lv `INST`) | 1.7% | Small | 20:07 |
| 9 | MikeThelen | Early (59) | `AFFIOST` | `8L (T)IFF` (32, lv `AOST`) | `8L (T)OFF` (32, lv `AIST`) | 2.5% | Small | 19:16 |
| 11 | MikeThelen | Early (56) | `AELOSTW` | `9J O(VIN)E` (16, lv `ALSTW`) | `N8 (F)OWL` (25, lv `AEST`) | 7.4% | Large | 17:46 |
| 13 | MikeThelen | Middle (49) | `AELSTTW` | `15H WATTLES` (95) | `15H WATTLES` (95) | 0.0% | - | 16:13 |
| 15 | MikeThelen | Middle (40) | `BEGIJNQ` | `E10 (C)INQ` (30, lv `BEGJ`) | `13K NIQ(A)B` (32, lv `EGJ`) | 2.3% | Small | 15:10 |
| 17 | MikeThelen | Middle (35) | `ABEGGJR` | `5D JAGGER` (39, lv `B`) | `5D JAGGER` (39, lv `B`) | 0.0% | - | 14:45 |
| 19 | MikeThelen | Middle (25) | `ABEILRV` | `E1 VARI(A)BLE` (63) | `E1 VARI(A)BLE` (63) | 0.0% | - | 14:04 |
| 21 | MikeThelen | Middle (14) | `EIMOOPR` | `B2 MEROPI(A)` (34, lv `O`) | `C8 (Z)OOMER` (36, lv `IP`) | 0.1% | Small | 9:40 |
| 23 | MikeThelen | EarlyPE (4) | `?BDEEOO` | `A8 (R)EBOOtED` (83) | `6E (B)O` (11, lv `?BDEEO`) | +7 pts | Small | 7:32 |
| 25 | MikeThelen | Endgame (0) | `ALMP` | `K4 PALM` (34) | `K4 PALM` (34) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Kevin Fraley 548-339 in NWL23 with an estimated ELO performance of 1762. Despite the large final spread, the engine identified two large mistakes and six small mistakes, yielding a mistake index of 3.2. Costly inaccuracies occurred primarily through sub-optimal tile exchanges and failing to secure superior board positions in the early and middle phases.

## Key Mistake Patterns & Top Takeaways

1. Avoid dumping heavy power tiles or cluttering racks via panic exchanges like Turn 3 (exch BDJEDIT) when productive scoring plays such as 10E DEBT are available.
2. Prioritize board control and open lane management over passive lowercase plays, as seen in Turn 11 where N8 FOWL was missed for O(VIN)E.
3. Maintain disciplined pre-endgame tempo by verifying optimal outplay equity rather than routinely dumping raw score potential if it worsens leave structure.

## Clock & Time-Trouble Review

Time management was generally sound, with ample clock remaining across all turns and no moves executed in time trouble (<= 3:00). However, heavy clock-burning instances, such as 264 seconds spent on Turn 21, indicate that complex board states occasionally caused bottlenecks.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`BDEHJNT` — Small (0.3%, -0.8 eq) | Clock: 24:26):** Played `8G NTH` (12) vs. Optimal `8F NTH` (12). Played 8G NTH for 12 points, a small inaccuracy compared to 8F NTH, though both leaves preserve BDEJ similarly.
- **Turn 3 (`BDDEIJT` — Large (10.4%) | Clock: 22:59):** Played `(exch BDJEDIT)` (0) vs. Optimal `10E DEBT` (24). Executed a large mistake by exchanging BDJEDIT instead of playing 10E DEBT for 24 points, unnecessarily dumping core scoring potential and equity.
- **Turn 5 (`?AAISTU` — Optimal | Clock: 20:58):** Played `L4 AmAUTIS` (74) vs. Optimal `L4 yAUTIAS` (74). Correctly played L4 AmAUTIS for 74 points using the blank, matching the top engine candidate.
- **Turn 7 (`AFINSTV` — Small (1.7%, -3.5 eq) | Clock: 20:07):** Played `9K V(I)N` (20) vs. Optimal `6K F(A)VA` (12). Played 9K V(I)N for 20 points, a small mistake that slightly degraded equity compared to 6K F(A)VA.
- **Turn 9 (`AFFIOST` — Small (2.5%, -4.7 eq) | Clock: 19:16):** Played `8L (T)IFF` (32) vs. Optimal `8L (T)OFF` (32). Played 8L (T)IFF for 32 points, a minor error that kept AOST instead of the slightly superior AIST leave via TOFF.
- **Turn 11 (`AELOSTW` — Large (7.4%, -14.5 eq) | Clock: 17:46):** Played `9J O(VIN)E` (16) vs. Optimal `N8 (F)OWL` (25). Committed a large mistake by playing 9J O(VIN)E for 16 points instead of N8 (F)OWL, losing significant equity and control of the board.
- **Turn 13 (`AELSTTW` — Optimal | Clock: 16:13):** Played `15H WATTLES` (95) vs. Optimal `15H WATTLES` (95). Executed the optimal middle-game bingo with 15H WATTLES for 95 points, clearing the rack entirely.
- **Turn 15 (`BEGIJNQ` — Small (2.3%, -9.4 eq) | Clock: 15:10):** Played `E10 (C)INQ` (30) vs. Optimal `13K NIQ(A)B` (32). Played E10 (C)INQ for 30 points, a small mistake that left BEGJ while missing the higher-equity 13K NIQ(A)B.
- **Turn 17 (`ABEGGJR` — Optimal | Clock: 14:45):** Played `5D JAGGER` (39) vs. Optimal `5D JAGGER` (39). Played the optimal 5D JAGGER for 39 points, correctly retaining the single B leave.
- **Turn 19 (`ABEILRV` — Optimal | Clock: 14:04):** Played `E1 VARI(A)BLE` (63) vs. Optimal `E1 VARI(A)BLE` (63). Played the optimal E1 VARI(A)BLE for 63 points, cleanly emptying the rack with maximum equity.
- **Turn 21 (`EIMOOPR` — Small (0.1%, -4.5 eq) | Clock: 9:40):** Played `B2 MEROPI(A)` (34) vs. Optimal `C8 (Z)OOMER` (36). Played B2 MEROPI(A) for 34 points after heavy time consumption, a small mistake compared to the tighter C8 (Z)OOMER.
- **Turn 23 (`?BDEEOO` — Small (+7 pts, -6.7 eq) | Clock: 7:32):** Played `A8 (R)EBOOtED` (83) vs. Optimal `6E (B)O` (11). Played A8 (R)EBOOtED for 83 points in the pre-endgame, a small equity loss compared to defensive blocking via 6E BO.
- **Turn 25 (`ALMP` — Optimal):** Played `K4 PALM` (34) vs. Optimal `K4 PALM` (34). Executed the final endgame outplay with K4 PALM for 34 points.
