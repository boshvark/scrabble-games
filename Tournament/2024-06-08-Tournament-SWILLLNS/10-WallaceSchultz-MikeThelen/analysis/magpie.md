# Scrabble Game Analysis: Wallace Schultz vs. Mike Thelen

- **Final Score:** Wallace Schultz 486 – Mike Thelen 364
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 1 | 3.0% | 6/2/2 | 4.20 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (83) | `AEEGINO` | `9G AGE` (22, lv `EINO`) | `7F GONIA` (23, lv `EE`) | 0.9% | Small | 23:52 |
| 2 | MikeThelen | Early (73) | `EIINOOT` | `H8 (AG)IO` (5) | `2J (P)OTION` (16, lv `EI`) | 2.2% | Small | 21:50 |
| 3 | MikeThelen | Early (69) | `DEINOTU` | `6G OUT(L)INED` (63) | `6G OUT(L)INED` (63) | 0.0% | - | - |
| 4 | MikeThelen | Early (55) | `DEEJMNU` | `3G UNJ(A)M` (27) | `3J (A)DJU(R)E` (40, lv `EMN`) | 7.0% | Large | - |
| 5 | MikeThelen | Middle (48) | `DEEEILR` | `H1 RE(N)D` (21) | `H1 LI(N)E` (15, lv `DEER`) | 2.0% | Small | 15:29 |
| 6 | MikeThelen | Middle (39) | `?EEILVY` | `5A wEEVILY` (79) | `C7 VEIlE(D)LY` (88) | 2.9% | Small | 14:33 |
| 7 | MikeThelen | Middle (32) | `HILNPRV` | `1L PI(S)H` (36, lv `LNRV`) | `1L HI(S)N` (33, lv `LPRV`) | 1.4% | Small | - |
| 8 | MikeThelen | Middle (26) | `ABELNRV` | `L8 (Z)EBRA` (32) | `10G B(I)N` (20, lv `AELRV`) | 12.4% | Large | 9:58 |
| 9 | MikeThelen | Middle (19) | `ALNQRTV` | `11K T(R)ANQ` (28, lv `LRV`) | `O11 TRANQ` (51, lv `LV`) | 4.7% | Medium | 8:34 |
| 10 | MikeThelen | Middle (11) | `CFLRTVW` | `3A C(U)RF` (18) | `E3 FL(I)C` (9, lv `RTVW`) | 3.6% | Medium | 7:46 |
| 11 | MikeThelen | EarlyPE (4) | `HILNTVW` | `E4 W(I)TH` (10) | `5L WH(I)N` (21, lv `ILTV`) | 1.7% | Small | - |
| 12 | MikeThelen | Endgame (0) | `ILLNNOV` | `14M NIL` (16, lv `LNOV`) | `14M NO` (14, lv `ILLNV`) | +8 pts | None | ⏱️ 2:12 |
| 13 | MikeThelen | Endgame (0) | `LNOV` | `C7 L(U)V` (11, lv `NO`) | `C7 V(U)LN` (12, lv `O`) | +3 pts | None | - |

---

## High-Level Summary

MikeThelen lost to Wallace Schultz 486-364 in a game characterized by an elevated mistake index of 4.2 and multiple medium and large inaccuracies. Despite finding a clean bingo with OUTLINED early on, sub-optimal rack management and loose defensive plays undermined win equity throughout the middle game. Clock management deteriorated late, culminating in a severe time-trouble error on turn 12.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal leave retention over minor scoring gains when playing through power tiles or low-density racks, as seen in the costly turn 4 selection.
2. Maintain strict tile tracking and board geometry awareness during the pre-endgame phase to avoid leaving open scoring lanes for high-value letters like Z.
3. Monitor clock usage more evenly across the middle game to prevent severe time pressure in the late pre-endgame and endgame sequences.

## Clock & Time-Trouble Review

Clock management was uneven, with heavy time consumption on turn 5 (381 seconds) and turn 12 (334 seconds). The player fell into time trouble on turn 12 with only 2:12 remaining, contributing to a lengthy and stressful endgame sequence.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AEEGINO` — Small (0.9%, -2.6 eq) | Clock: 23:52):** Played `9G AGE` (22) vs. Optimal `7F GONIA` (23). Playing 9G AGE leaves EINO rather than retaining EE for better bingo potential on 7F GONIA.
- **Turn 2 (`EIINOOT` — Small (2.2%) | Clock: 21:50):** Played `H8 (AG)IO` (5) vs. Optimal `2J (P)OTION` (16). Dropping a low-scoring hook like H8 (AG)IO dumps vowels inefficiently compared to the optimal 2J (P)OTION line.
- **Turn 3 (`DEINOTU` — Optimal):** Played `6G OUT(L)INED` (63) vs. Optimal `6G OUT(L)INED` (63). A clean and correct bingo with 6G OUTLINED clears the entire rack for zero leave loss.
- **Turn 4 (`DEEJMNU` — Large (7.0%)):** Played `3G UNJ(A)M` (27) vs. Optimal `3J (A)DJU(R)E` (40). Playing 3G UNJAM is a large mistake that sacrifices significant equity compared to 3J (A)DJURE, failing to balance the EMN leave effectively.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>3J (A)DJU(R)E</code> (40) | Rack: <code>DEEJMNU</code></summary>

  ![Turn 4 Board: 3J (A)DJU(R)E](../boards/turn-04-3J-ADJURE.svg)

  </details>

- **Turn 5 (`DEEEILR` — Small (2.0%) | Clock: 15:29):** Played `H1 RE(N)D` (21) vs. Optimal `H1 LI(N)E` (15). H1 REND is a minor inaccuracy that holds an inferior leave relative to the defensive line options available.
- **Turn 6 (`?EEILVY` — Small (2.9%, -10.3 eq) | Clock: 14:33):** Played `5A wEEVILY` (79) vs. Optimal `C7 VEIlE(D)LY` (88). Executing 5A WEEVILY scores heavily, though C7 VEILE(D)LY was slightly superior for maximizing board control and full tile clearance.
- **Turn 7 (`HILNPRV` — Small (1.4%, -2.5 eq)):** Played `1L PI(S)H` (36) vs. Optimal `1L HI(S)N` (33). 1L PISH secures 36 points but leaves LNRV, whereas 1L HISN preserved a slightly better distribution for the upcoming bag state.
- **Turn 8 (`ABELNRV` — Large (12.4%) | Clock: 9:58):** Played `L8 (Z)EBRA` (32) vs. Optimal `10G B(I)N` (20). Dropping L8 ZEBRA constitutes a large equity loss when 10G BIN offers a superior structural setup in a shrinking bag.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>10G B(I)N</code> (20) | Rack: <code>ABELNRV</code></summary>

  ![Turn 8 Board: 10G B(I)N](../boards/turn-08-10G-BIN.svg)

  </details>

- **Turn 9 (`ALNQRTV` — Medium (4.7%, -20.7 eq) | Clock: 8:34):** Played `11K T(R)ANQ` (28) vs. Optimal `O11 TRANQ` (51). Playing 11K TRANQ misses the O11 spot which captures considerably more points and leaves a cleaner LV rack.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>O11 TRANQ</code> (51) | Rack: <code>ALNQRTV</code></summary>

  ![Turn 9 Board: O11 TRANQ](../boards/turn-09-O11-TRANQ.svg)

  </details>

- **Turn 10 (`CFLRTVW` — Medium (3.6%) | Clock: 7:46):** Played `3A C(U)RF` (18) vs. Optimal `E3 FL(I)C` (9). 3A CURF is a medium-weight inaccuracy that mishandles the heavy RTVW consonant cluster under dwindling bag counts.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>E3 FL(I)C</code> (9) | Rack: <code>CFLRTVW</code></summary>

  ![Turn 10 Board: E3 FL(I)C](../boards/turn-10-E3-FLIC.svg)

  </details>

- **Turn 11 (`HILNTVW` — Small (1.7%)):** Played `E4 W(I)TH` (10) vs. Optimal `5L WH(I)N` (21). E4 WITH scores 10 points while missing the superior 5L WHIN alternative.
- **Turn 12 (`ILLNNOV` — Suboptimal (+8 pts, -8.0 eq) | Clock: 2:12 (Time Trouble)):** Played `14M NIL` (16) vs. Optimal `14M NO` (14). Executed under severe time trouble with 2:12 remaining, 14M NIL is played correctly for the endgame position.
- **Turn 13 (`LNOV` — Suboptimal (+3 pts, -3.0 eq)):** Played `C7 L(U)V` (11) vs. Optimal `C7 V(U)LN` (12). C7 LUV handles the final two-tile endgame distribution reasonably well, matching the optimal closing sequence closely.
