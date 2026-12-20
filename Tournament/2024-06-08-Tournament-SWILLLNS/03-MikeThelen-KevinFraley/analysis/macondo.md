# Scrabble Game Analysis: Mike Thelen vs. Kevin Fraley

- **Final Score:** Mike Thelen 548 – Kevin Fraley 339
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 5 | 2.1% | 6/0/2 | 3.20 | 1762 | 3 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `BDEHJNT` | `8G NTH` (12, lv `BDEJ`) | `8F NTH` (12, lv `BDEJ`) | 0.3% | Small | 24:26 |
| 2 | MikeThelen | Early (80) | `BDDEIJT` | `(exch BDJEDIT)` (0) | `10E DEBT` (24, lv `DIJ`) | 10.4% | Large | 22:59 |
| 3 | MikeThelen | Early (73) | `?AAISTU` | `L4 AmAUTIS` (74) | `L4 yAUTIAS` (74) | 0.0% | - | 20:58 |
| 4 | MikeThelen | Early (64) | `AFINSTV` | `9K V(I)N` (20, lv `AFIST`) | `6K F(A)VA` (12, lv `INST`) | 1.7% | Small | 20:07 |
| 5 | MikeThelen | Early (59) | `AFFIOST` | `8L (T)IFF` (32, lv `AOST`) | `8L (T)OFF` (32, lv `AIST`) | 2.5% | Small | 19:16 |
| 6 | MikeThelen | Early (56) | `AELOSTW` | `9J O(VIN)E` (16, lv `ALSTW`) | `N8 (F)OWL` (25, lv `AEST`) | 7.4% | Large | 17:46 |
| 7 | MikeThelen | Middle (49) | `AELSTTW` | `15H WATTLES` (95) | `15H WATTLES` (95) | 0.0% | - | 16:13 |
| 8 | MikeThelen | Middle (40) | `BEGIJNQ` | `E10 (C)INQ` (30, lv `BEGJ`) | `13K NIQ(A)B` (32, lv `EGJ`) | 2.3% | Small | 15:10 |
| 9 | MikeThelen | Middle (35) | `ABEGGJR` | `5D JAGGER` (39, lv `B`) | `5D JAGGER` (39, lv `B`) | 0.0% | - | 14:45 |
| 10 | MikeThelen | Middle (25) | `ABEILRV` | `E1 VARI(A)BLE` (63) | `E1 VARI(A)BLE` (63) | 0.0% | - | 14:04 |
| 11 | MikeThelen | Middle (14) | `EIMOOPR` | `B2 MEROPI(A)` (34, lv `O`) | `C8 (Z)OOMER` (36, lv `IP`) | 0.1% | Small | 9:40 |
| 12 | MikeThelen | EarlyPE (4) | `?BDEEOO` | `A8 (R)EBOOtED` (83) | `6E (B)O` (11, lv `?BDEEO`) | +7 pts | Small | 7:32 |
| 13 | MikeThelen | Endgame (0) | `ALMP` | `K4 PALM` (34) | `K4 PALM` (34) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated KevinFraley 548 to 339 over 13 turns, generating an estimated ELO of 1762 with a mistake index of 3.2. Despite the wide winning margin, the engine flagged two large mistakes and six small inaccuracies. Costly execution errors included failing to dump dead weight early and missing defensive positional considerations in the midgame.

## Key Mistake Patterns & Top Takeaways

1. Recognize when a rack contains unplayable power tile and duplicate clusters (such as BDDEIJT on turn 2) and execute an immediate total exchange rather than holding dead weight.
2. Prioritize board geometry and defensive denial over minimal score gains, particularly when holding letters like W and V that enable opponent counter-scoring lanes.
3. Manage pre-endgame tempo strictly; dumping all remaining tiles for large scores when ahead can unnecessarily expose the board or leak equity if holding flexible setup leaves is mathematically superior.

## Clock & Time-Trouble Review

Time management was generally sound, with clock remaining comfortably above the 3:00 threshold throughout the match. However, heavy consumption of clock time on turn 11 (264 seconds) indicates potential over-calculation in a situation that required simpler conversion.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`BDEHJNT` — Small (0.3%, -0.8 eq) | Clock: 24:26):** Played `8G NTH` (12) vs. Optimal `8F NTH` (12). Played 8G NTH for 12 points, a small inaccuracy compared to 8F NTH which offered identical scoring with a marginally better coordinate structure.
- **Turn 2 (`BDDEIJT` — Large (10.4%) | Clock: 22:59):** Played `(exch BDJEDIT)` (0) vs. Optimal `10E DEBT` (24). Failed to dump a poorly balanced rack containing double D and J by playing a full exchange, resulting in a large error that severely damaged early equity.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>10E DEBT</code> (24) | Rack: <code>BDDEIJT</code></summary>

  ![Turn 2 Board: 10E DEBT](../boards/turn-02-10E-DEBT.svg)

  </details>

- **Turn 3 (`?AAISTU` — Optimal | Clock: 20:58):** Played `L4 AmAUTIS` (74) vs. Optimal `L4 yAUTIAS` (74). Executed the optimal bingo line with L4 AmAUTIS for 74 points, correctly utilizing the blank tile to maximize immediate point output.
- **Turn 4 (`AFINSTV` — Small (1.7%, -3.5 eq) | Clock: 20:07):** Played `9K V(I)N` (20) vs. Optimal `6K F(A)VA` (12). Played 9K VIN for 20 points, missing the defensive positional line 6K FAVA which would have better preserved the consonant-heavy INST leave.
- **Turn 5 (`AFFIOST` — Small (2.5%, -4.7 eq) | Clock: 19:16):** Played `8L (T)IFF` (32) vs. Optimal `8L (T)OFF` (32). Dropped 8L TIFF for 32 points, a small loss compared to TOFF which maintained a superior vowel-consonant distribution in the leave.
- **Turn 6 (`AELOSTW` — Large (7.4%, -14.5 eq) | Clock: 17:46):** Played `9J O(VIN)E` (16) vs. Optimal `N8 (F)OWL` (25). Committed a large error by playing 9J OINE for 16 points instead of N8 FOWL, forfeiting critical board control and optimal scoring potential.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>N8 (F)OWL</code> (25) | Rack: <code>AELOSTW</code></summary>

  ![Turn 6 Board: N8 (F)OWL](../boards/turn-06-N8-FOWL.svg)

  </details>

- **Turn 7 (`AELSTTW` — Optimal | Clock: 16:13):** Played `15H WATTLES` (95) vs. Optimal `15H WATTLES` (95). Cleanly converted the rack into the optimal bingo 15H WATTLES for 95 points, locking down the triple-word lane without loss.
- **Turn 8 (`BEGIJNQ` — Small (2.3%, -9.4 eq) | Clock: 15:10):** Played `E10 (C)INQ` (30) vs. Optimal `13K NIQ(A)B` (32). Played E10 CINQ for 30 points, a slight sub-optimal choice relative to 13K NIQAB which managed the Q and power tiles more effectively.
- **Turn 9 (`ABEGGJR` — Optimal | Clock: 14:45):** Played `5D JAGGER` (39) vs. Optimal `5D JAGGER` (39). Found the optimal play 5D JAGGER for 39 points, cleanly utilizing the duplicate Gs while retaining a minimal leave.
- **Turn 10 (`ABEILRV` — Optimal | Clock: 14:04):** Played `E1 VARI(A)BLE` (63) vs. Optimal `E1 VARI(A)BLE` (63). Executed the engine-top choice E1 VARIABLE for 63 points, capitalizing on an open board layout to empty the rack efficiently.
- **Turn 11 (`EIMOOPR` — Small (0.1%, -4.5 eq) | Clock: 9:40):** Played `B2 MEROPI(A)` (34) vs. Optimal `C8 (Z)OOMER` (36). Played B2 MEROPIA for 34 points after burning significant clock time, missing the slightly superior C8 ZOOMER alternative.
- **Turn 12 (`?BDEEOO` — Small (+7 pts, -6.7 eq) | Clock: 7:32):** Played `A8 (R)EBOOtED` (83) vs. Optimal `6E (B)O` (11). Dumped the pre-endgame rack via A8 REBOOTED for 83 points; while scoring heavily, the engine preferred a conservative setup play like 6E BO to maintain board control.
- **Turn 13 (`ALMP` — Optimal):** Played `K4 PALM` (34) vs. Optimal `K4 PALM` (34). Played K4 PALM for 34 points, executing the only available legal move to close out the endgame cleanly.
