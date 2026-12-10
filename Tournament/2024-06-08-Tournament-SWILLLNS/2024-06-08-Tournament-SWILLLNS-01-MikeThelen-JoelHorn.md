# Scrabble Game Analysis: Mike Thelen vs. Joel Horn

- **Final Score:** Mike Thelen 412 – Joel Horn 508
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 4 | 2.0% | 4/4/1 | 3.80 | 1700 | 2 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `CFLRRTW` | `(exch CFLRRTW)` (0) | `(exch FLRW)` (0, lv `CRT`) | 1.9% | Small | 24:32 |
| 3 | MikeThelen | Early (79) | `AAEORRR` | `C7 R(O)AR` (6, lv `AEOR`) | `D8 (V)ARROA` (18, lv `ER`) | 3.6% | Medium | 22:36 |
| 5 | MikeThelen | Early (73) | `AAEEORT` | `9G AERO` (14, lv `AET`) | `D3 TOEA` (15, lv `AER`) | 2.3% | Small | - |
| 7 | MikeThelen | Early (63) | `ACDEEKT` | `O8 (R)ACKETED` (98) | `O8 (R)ETACKED` (104) | 2.8% | Small | 20:00 |
| 9 | MikeThelen | Early (53) | `ADEEPSU` | `L10 (Y)UP` (16, lv `ADEES`) | `N12 DUPE` (30, lv `AES`) | 4.8% | Medium | - |
| 11 | MikeThelen | Middle (44) | `?ADEEGS` | `15H DEGASsE(D)` (83) | `15H DEGASsE(D)` (83) | 0.0% | - | 15:28 |
| 13 | MikeThelen | Middle (34) | `DEENOTU` | `11K D(U)E` (14, lv `ENOTU`) | `M3 DUE` (20, lv `ENOT`) | 4.1% | Medium | 12:35 |
| 15 | MikeThelen | Middle (29) | `AENOQTU` | `10F QUA` (41, lv `ENOT`) | `D1 QUOTE` (53, lv `AN`) | 2.9% | Small | 10:52 |
| 17 | MikeThelen | Middle (20) | `AENOOT` | `10A AE(R)O` (6, lv `NOT`) | `E10 ATONE` (23, lv `O`) | 0.2% | Medium | 7:40 |
| 19 | MikeThelen | Middle (16) | `CEINOTZ` | `H1 ZINC(O)` (57, lv `EOT`) | `H1 ZINC(O)` (57, lv `EOT`) | 0.0% | - | 7:28 |
| 21 | MikeThelen | Middle (9) | `AEIOTUX` | `11D XU` (27, lv `AEIOT`) | `11D XU` (27, lv `AEIOT`) | 0.0% | - | - |
| 23 | MikeThelen | Endgame (0) | `AEHILOT` | `12C LOTA` (32) | `12A HELOT` (46) | +17 pts | Large | - |
| 25 | MikeThelen | Endgame (0) | `EHI` | `J1 HIE` (17) | `D3 HIE` (17) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen lost to Joel Horn 412-508 with an estimated ELO of 1700 and a mistake index of 3.8 across 13 turns. The performance featured four medium mistakes and one large mistake, reflecting multiple costly scoring and leave inaccuracies. Play was consistently marked by suboptimal rack management in the early and pre-endgame phases.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal leave retention over minor scoring gains, such as balancing vowel-heavy racks on turn 3 rather than dumping isolated letters for low points.
2. Calculate endgame variations thoroughly to avoid large spread losses, as seen on turn 23 where failing to find the top scoring line cost 14 points.
3. Utilize power tiles efficiently in the pre-endgame; playing QUA without establishing a proper hook or blending with better leaves on turn 15 conceded equity to the opponent.

## Clock & Time-Trouble Review

Clock management remained stable with no moves executed in time trouble, though several turns consumed over two minutes of thinking time without yielding optimal candidate selection.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`CFLRRTW` — Small (1.9%, -4.5 eq) | Clock: 24:32):** Played `(exch CFLRRTW)` (0) vs. Optimal `(exch FLRW)` (0). Exchanging CFLRRTW for FLRW was slightly preferred over the played exchange to better manage consonant density.
- **Turn 3 (`AAEORRR` — Medium (3.6%, -12.7 eq) | Clock: 22:36):** Played `C7 R(O)AR` (6) vs. Optimal `D8 (V)ARROA` (18). Playing C7 R(O)AR for 6 points sacrificed too much equity compared to D8 VARROA, failing to balance the AAEORRR rack properly.
- **Turn 5 (`AAEEORT` — Small (2.3%, -9.6 eq)):** Played `9G AERO` (14) vs. Optimal `D3 TOEA` (15). Dropping 9G AERO scored 14 points, while D3 TOEA offered a slightly better leave structure.
- **Turn 7 (`ACDEEKT` — Small (2.8%, -6.9 eq) | Clock: 20:00):** Played `O8 (R)ACKETED` (98) vs. Optimal `O8 (R)ETACKED` (104). O8 RACKETED scored 98 points, narrowly missing the optimal RETACKED for 104 due to rack tracking precision.
- **Turn 9 (`ADEEPSU` — Medium (4.8%, -10.3 eq)):** Played `L10 (Y)UP` (16) vs. Optimal `N12 DUPE` (30). L10 YUP scored 16, whereas N12 DUPE utilized the board geometry better for 30 points and a stronger leave.
- **Turn 11 (`?ADEEGS` — Optimal | Clock: 15:28):** Played `15H DEGASsE(D)` (83) vs. Optimal `15H DEGASsE(D)` (83). 15H DEGASsED executed the optimal play for 83 points, keeping the board closed while emptying the rack.
- **Turn 13 (`DEENOTU` — Medium (4.1%, -13.9 eq) | Clock: 12:35):** Played `11K D(U)E` (14) vs. Optimal `M3 DUE` (20). 11K DUE scored 14 points, failing to match the scoring and positioning efficiency of M3 DUE for 20 points.
- **Turn 15 (`AENOQTU` — Small (2.9%, -10.7 eq) | Clock: 10:52):** Played `10F QUA` (41) vs. Optimal `D1 QUOTE` (53). 10F QUA scored 41 points, but D1 QUOTE was the superior option for maximizing both score and leave value.
- **Turn 17 (`AENOOT` — Medium (0.2%, -23.9 eq) | Clock: 7:40):** Played `10A AE(R)O` (6) vs. Optimal `E10 ATONE` (23). 10A AERO scored 6 points, dropping equity significantly compared to E10 ATONE which utilized the board more effectively.
- **Turn 19 (`CEINOTZ` — Optimal | Clock: 7:28):** Played `H1 ZINC(O)` (57) vs. Optimal `H1 ZINC(O)` (57). H1 ZINCO capitalized on the power tile cleanly, matching the engine top choice for 57 points.
- **Turn 21 (`AEIOTUX` — Optimal):** Played `11D XU` (27) vs. Optimal `11D XU` (27). 11D XU played out the X cleanly for 27 points as the engine-approved choice.
- **Turn 23 (`AEHILOT` — Large (+17 pts)):** Played `12C LOTA` (32) vs. Optimal `12A HELOT` (46). 12C LOTA scored 32 points in the endgame, missing the higher-scoring 12A HELOT line for 46 points.
- **Turn 25 (`EHI` — Optimal):** Played `J1 HIE` (17) vs. Optimal `D3 HIE` (17). J1 HIE concluded the game matching the optimal play for 17 points.
