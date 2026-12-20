# Scrabble Game Analysis: Mike Thelen vs. Kevin Fraley

- **Final Score:** Mike Thelen 548 – Kevin Fraley 339
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 7 | 2.3% | 3/1/2 | 3.10 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `BDEHJNT` | `8G NTH` (12, lv `BDEJ`) | `8F NTH` (12, lv `BDEJ`) | 0.8% | Small | 24:26 |
| 2 | MikeThelen | Early (80) | `BDDEIJT` | `(exch BDJEDIT)` (0) | `10E DEBT` (24, lv `DIJ`) | 10.6% | Large | 22:59 |
| 3 | MikeThelen | Early (73) | `?AAISTU` | `L4 AmAUTIS` (74) | `L4 AmAUTIS` (74) | 0.0% | - | 20:58 |
| 4 | MikeThelen | Early (64) | `AFINSTV` | `9K V(I)N` (20, lv `AFIST`) | `9K F(I)N` (20, lv `AISTV`) | 1.2% | Small | 20:07 |
| 5 | MikeThelen | Early (59) | `AFFIOST` | `8L (T)IFF` (32, lv `AOST`) | `8L (T)OFF` (32, lv `AIST`) | 2.6% | Small | 19:16 |
| 6 | MikeThelen | Early (56) | `AELOSTW` | `9J O(VIN)E` (16) | `N8 (F)OWL` (25, lv `AEST`) | 9.9% | Large | 17:46 |
| 7 | MikeThelen | Middle (49) | `AELSTTW` | `15H WATTLES` (95) | `15H WATTLES` (95) | 0.0% | - | 16:13 |
| 8 | MikeThelen | Middle (40) | `BEGIJNQ` | `E10 (C)INQ` (30, lv `BEGJ`) | `13K NIQ(A)B` (32, lv `EGJ`) | 4.3% | Medium | 15:10 |
| 9 | MikeThelen | Middle (35) | `ABEGGJR` | `5D JAGGER` (39, lv `B`) | `5D JAGGER` (39, lv `B`) | 0.0% | - | 14:45 |
| 10 | MikeThelen | Middle (25) | `ABEILRV` | `E1 VARI(A)BLE` (63) | `E1 VARI(A)BLE` (63) | 0.0% | - | 14:04 |
| 10 | MikeThelen | Middle (14) | `EIMOOPR` | `B2 MEROPI(A)` (34, lv `O`) | `L12 MOO(L)` (26, lv `EIPR`) | 0.0% | - | 9:40 |
| 11 | MikeThelen | EarlyPE (4) | `?BDEEOO` | `A8 (R)EBOOtED` (83) | `A8 (R)EBOOtED` (83) | 0.0% | - | 7:32 |
| 12 | MikeThelen | Endgame (0) | `ALMP` | `K4 PALM` (34) | `K4 PALM` (34) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Kevin Fraley 548-339 with an average win probability loss of 2.27% across 13 turns. Despite a low mistake index of 3.1 and several optimal plays, the game featured two large errors that eroded equity in the early-to-middle phases. Clean conversions on subsequent bingos and endgame execution secured the final spread.

## Key Mistake Patterns & Top Takeaways

1. Avoid dumping heavy power tiles via total exchanges like (exch BDJEDIT) on turn 2 when flexible scoring options like 10E DEBT preserve defensive utility.
2. Prioritize board control and tile development over passive tracking plays, as missed opportunities like N8 (F)OWL on turn 6 concede valuable opening triple-word lanes.
3. Manage clock allocations efficiently on complex middle-game formations to prevent heavy time expenditure before critical pre-endgame transitions.

## Clock & Time-Trouble Review

Clock management was generally sound, with ample time remaining throughout the early and middle phases. A heavy expenditure of 264 seconds on turn 10 reduced the clock significantly before the pre-endgame, but no moves were made under direct time trouble.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`BDEHJNT` — Small (0.8%, -2.0 eq) | Clock: 24:26):** Played `8G NTH` (12) vs. Optimal `8F NTH` (12). Played 8G NTH for 12 points, retaining BDEJ. The minor equity loss stems from preferring 8F NTH to secure better structural placement.
- **Turn 2 (`BDDEIJT` — Large (10.6%) | Clock: 22:59):** Played `(exch BDJEDIT)` (0) vs. Optimal `10E DEBT` (24). Exchanged 7 tiles as (exch BDJEDIT), registering a large mistake. Playing 10E DEBT for 24 points maintains board presence and keeps the point spread tighter.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>10E DEBT</code> (24) | Rack: <code>BDDEIJT</code></summary>

  ![Turn 2 Board: 10E DEBT](../boards/turn-02-10E-DEBT.svg)

  </details>

- **Turn 3 (`?AAISTU` — Optimal | Clock: 20:58):** Played `L4 AmAUTIS` (74) vs. Optimal `L4 AmAUTIS` (74). Played L4 AmAUTIS for 74 points using the blank. This was an optimal bingo conversion that capitalized on the scoring window.
- **Turn 4 (`AFINSTV` — Small (1.2%, -2.6 eq) | Clock: 20:07):** Played `9K V(I)N` (20) vs. Optimal `9K F(I)N` (20). Played 9K V(I)N for 20 points, leaving AFIST. The alternative 9K F(I)N slightly improves vowel-consonant balance on the rack.
- **Turn 5 (`AFFIOST` — Small (2.6%, -5.9 eq) | Clock: 19:16):** Played `8L (T)IFF` (32) vs. Optimal `8L (T)OFF` (32). Played 8L (T)IFF for 32 points, leaving AOST. The optimal alternative 8L (T)OFF yields a stronger AIST leave for subsequent scoring.
- **Turn 6 (`AELOSTW` — Large (9.9%) | Clock: 17:46):** Played `9J O(VIN)E` (16) vs. Optimal `N8 (F)OWL` (25). Played 9J O(VIN)E for 16 points, missing a large opportunity. Playing N8 (F)OWL for 25 points blocks counterplay and preserves a superior AEST leave.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>N8 (F)OWL</code> (25) | Rack: <code>AELOSTW</code></summary>

  ![Turn 6 Board: N8 (F)OWL](../boards/turn-06-N8-FOWL.svg)

  </details>

- **Turn 7 (`AELSTTW` — Optimal | Clock: 16:13):** Played `15H WATTLES` (95) vs. Optimal `15H WATTLES` (95). Played 15H WATTLES for 95 points, executing the optimal scoring play to clear the rack completely.
- **Turn 8 (`BEGIJNQ` — Medium (4.3%, -10.9 eq) | Clock: 15:10):** Played `E10 (C)INQ` (30) vs. Optimal `13K NIQ(A)B` (32). Played E10 (C)INQ for 30 points, leaving BEGJ. The medium mistake missed 13K NIQ(A)B for 32 points, which offered a cleaner EGJ leave.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>13K NIQ(A)B</code> (32) | Rack: <code>BEGIJNQ</code></summary>

  ![Turn 8 Board: 13K NIQ(A)B](../boards/turn-08-13K-NIQAB.svg)

  </details>

- **Turn 9 (`ABEGGJR` — Optimal | Clock: 14:45):** Played `5D JAGGER` (39) vs. Optimal `5D JAGGER` (39). Played 5D JAGGER for 39 points, executing the optimal continuation to capitalize on the board layout.
- **Turn 10 (`ABEILRV` — Optimal | Clock: 14:04):** Played `E1 VARI(A)BLE` (63) vs. Optimal `E1 VARI(A)BLE` (63). Played E1 VARI(A)BLE for 63 points, cleanly executing the top-engine bingo to extend the lead.
- **Turn 10 (`EIMOOPR` — Optimal | Clock: 9:40):** Played `B2 MEROPI(A)` (34) vs. Optimal `L12 MOO(L)` (26). Played B2 MEROPI(A) for 34 points, retaining an 'O'. This was an optimal choice given the available alternatives in the pre-endgame phase.
- **Turn 11 (`?BDEEOO` — Optimal | Clock: 7:32):** Played `A8 (R)EBOOtED` (83) vs. Optimal `A8 (R)EBOOtED` (83). Played A8 (R)EBOOtED for 83 points, sealing the win with an optimal late-game bingo using the blank.
- **Turn 12 (`ALMP` — Optimal):** Played `K4 PALM` (34) vs. Optimal `K4 PALM` (34). Played K4 PALM for 34 points, executing the forced optimal endgame out to close out the match.
