# Scrabble Game Analysis: Mike Thelen vs. Laraine Chapman

- **Final Score:** Mike Thelen 318 – Laraine Chapman 345
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 15 | 4 | 8.8% | 0/5/6 | 8.50 | 1112 | 2 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `EINNNOU` | `8H UNION` (12, lv `EN`) | `8H UNION` (12, lv `EN`) | 0.0% | - | 24:30 |
| 3 | MikeThelen | Early (76) | `AEEEENX` | `4J (D)EX` (22, lv `AEEEN`) | `6F EXEE(M)` (16, lv `AEN`) | 3.3% | Medium | 21:56 |
| 5 | MikeThelen | Early (72) | `AEEEEGN` | `7F GANE(V)` (25, lv `EEE`) | `7F GANE(V)` (25, lv `EEE`) | 0.0% | - | 21:21 |
| 7 | MikeThelen | Early (65) | `AAEEEIL` | `(exch EEAAI)` (0) | `5I A(U)E` (18, lv `AEEIL`) | 5.5% | Medium | - |
| 9 | MikeThelen | Early (63) | `AAEELRS` | `9J (R)EAL` (9, lv `AERS`) | `10F AE` (13, lv `AELRS`) | 4.3% | Medium | - |
| 11 | MikeThelen | Early (53) | `AEGHRST` | `10C GATHERS` (78) | `10C GATHERS` (78) | 0.0% | - | 14:48 |
| 13 | MikeThelen | Middle (42) | `EMNOOSV` | `1L MO(P)E` (33, lv `NOSV`) | `D12 OMOV` (36, lv `ENS`) | 8.5% | Large | 12:19 |
| 15 | MikeThelen | Middle (35) | `KLNOOSV` | `O5 NOOK` (30, lv `LSV`) | `H1 VOLKS` (58, lv `NO`) | 12.6% | Large | - |
| 17 | MikeThelen | Middle (26) | `DLNOSUV` | `C12 (W)UD` (14, lv `LNOSV`) | `H1 VULNS` (34, lv `DO`) | 14.1% | Large | 7:48 |
| 19 | MikeThelen | Middle (20) | `ELNOSTV` | `E4 V(ET)` (6, lv `ELNOST`) | `N9 SOLVENT` (79) | 32.5% | Large | - |
| 21 | MikeThelen | Middle (14) | `AEILNOS` | `M9 (L)O(Y)AL` (16, lv `EINS`) | `7A LION` (17, lv `AES`) | 3.6% | Medium | - |
| 23 | MikeThelen | EarlyPE (7) | `AEEINPS` | `C1 NIP` (29, lv `AEES`) | `C1 PIN` (25, lv `AEES`) | 5.2% | Medium | 3:02 |
| 25 | MikeThelen | PEG (1) | `ACEEIRS` | `(Pass)` (0, lv `ACEEIRS`) | `15J CERISE` (44, lv `A`) | 25.0% | Large | ⏱️ 1:03 |
| 28 | MikeThelen | Endgame (0) | `ACEEIRS` | `7B SEA` (29) | `7B SEA` (29) | 0.0% | - | - |
| 30 | MikeThelen | Endgame (0) | `CEIR` | `14E (I)CIER` (13) | `15H RICE` (35) | +22 pts | Large | - |

---

## High-Level Summary

Mike Thelen lost to Laraine Chapman 318-345 in a CSW24 game featuring multiple heavy errors. The engine recorded 5 medium mistakes and 6 large mistakes, yielding a high mistake index of 8.5 and an estimated ELO of 1112. Poor scoring plays, missed bingos, and unforced passing in the pre-endgame severely damaged win equity and cost the match.

## Key Mistake Patterns & Top Takeaways

1. Prioritize board geometry and open scoring lanes over stagnant low-scoring placements; failing to capitalize on power tiles and available extensions like SOLVENT or VOLKS surrenders decisive tempo.
2. Manage pre-endgame transitions meticulously by avoiding unnecessary passes or weak dumps when full racks allow high-scoring outplays like CERISE.
3. Monitor clock allocation closely to prevent rushing complex endgame evaluations or passing blindly in time pressure.

## Clock & Time-Trouble Review

Clock data indicates severe time pressure toward the end of the match, culminating in time trouble (<= 3:00 remaining) by turn 25 where a pass was played with 1:03 left. Earlier turns also exhibited heavy time consumption, leading to rushed, inaccurate decisions down the stretch.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EINNNOU` — Optimal | Clock: 24:30):** Played `8H UNION` (12) vs. Optimal `8H UNION` (12). Turn 1 opened standard with UNION for 12, leaving EN.
- **Turn 3 (`AEEEENX` — Medium (3.3%, -7.7 eq) | Clock: 21:56):** Played `4J (D)EX` (22) vs. Optimal `6F EXEE(M)` (16). Turn 3 played DEX for 22, missing a superior leave-management line and registering a medium mistake.
- **Turn 5 (`AEEEEGN` — Optimal | Clock: 21:21):** Played `7F GANE(V)` (25) vs. Optimal `7F GANE(V)` (25). Turn 5 played GANEV for 25 with an optimal leave of EEE.
- **Turn 7 (`AAEEEIL` — Medium (5.5%)):** Played `(exch EEAAI)` (0) vs. Optimal `5I A(U)E` (18). Turn 7 exchanged EEAAI, a medium mistake that discarded equity rather than finding a constructive board spot.
- **Turn 9 (`AAEELRS` — Medium (4.3%, -9.3 eq)):** Played `9J (R)EAL` (9) vs. Optimal `10F AE` (13). Turn 9 played REAL for 9, which was a medium mistake in score and leave compared to AE.
- **Turn 11 (`AEGHRST` — Optimal | Clock: 14:48):** Played `10C GATHERS` (78) vs. Optimal `10C GATHERS` (78). Turn 11 successfully hit the bingo GATHERS for 78 points, emptying the rack cleanly.
- **Turn 13 (`EMNOOSV` — Large (8.5%, -14.8 eq) | Clock: 12:19):** Played `1L MO(P)E` (33) vs. Optimal `D12 OMOV` (36). Turn 13 played MOPE for 33, a large mistake that missed OMOV for 36 and stronger overall equity.
- **Turn 15 (`KLNOOSV` — Large (12.6%, -21.6 eq)):** Played `O5 NOOK` (30) vs. Optimal `H1 VOLKS` (58). Turn 15 played NOOK for 30, representing a large mistake by failing to play VOLKS for 58.
- **Turn 17 (`DLNOSUV` — Large (14.1%, -20.4 eq) | Clock: 7:48):** Played `C12 (W)UD` (14) vs. Optimal `H1 VULNS` (34). Turn 17 played WUD for 14, incurring a large mistake by leaving better scoring and board control on the table.
- **Turn 19 (`ELNOSTV` — Large (32.5%, -48.1 eq)):** Played `E4 V(ET)` (6) vs. Optimal `N9 SOLVENT` (79). Turn 19 played VET for 6, a major large mistake that completely missed the bingo SOLVENT for 79 points.
- **Turn 21 (`AEILNOS` — Medium (3.6%, -7.1 eq)):** Played `M9 (L)O(Y)AL` (16) vs. Optimal `7A LION` (17). Turn 21 played LOYAL for 16, registering a medium mistake against LION.
- **Turn 23 (`AEEINPS` — Medium (5.2%, -0.5 eq) | Clock: 3:02):** Played `C1 NIP` (29) vs. Optimal `C1 PIN` (25). Turn 23 played NIP for 29, a medium mistake over PIN.
- **Turn 25 (`ACEEIRS` — Large (25.0%) | Clock: 1:03 (Time Trouble)):** Played `(Pass)` (0) vs. Optimal `15J CERISE` (44). Turn 25 was a pass in time trouble with 1:03 remaining, resulting in a large mistake by missing CERISE for 44.
- **Turn 28 (`ACEEIRS` — Optimal):** Played `7B SEA` (29) vs. Optimal `7B SEA` (29). Turn 28 played SEA for 29 cleanly in the endgame.
- **Turn 30 (`CEIR` — Large (+22 pts)):** Played `14E (I)CIER` (13) vs. Optimal `15H RICE` (35). Turn 30 played ICIER for 13, a large endgame mistake missing RICE for 35.
