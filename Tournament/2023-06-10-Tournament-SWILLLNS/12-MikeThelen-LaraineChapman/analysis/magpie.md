# Scrabble Game Analysis: Mike Thelen vs. Laraine Chapman

- **Final Score:** Mike Thelen 318 – Laraine Chapman 345
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 15 | 4 | 6.1% | 2/2/4 | 5.40 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `EINNNOU` | `8H UNION` (12, lv `EN`) | `8H UNION` (12, lv `EN`) | 0.0% | - | 24:30 |
| 2 | MikeThelen | Early (76) | `AEEEENX` | `4J (D)EX` (22) | `L7 A(N)NEXE` (26, lv `EE`) | 4.1% | Medium | 21:56 |
| 3 | MikeThelen | Early (72) | `AEEEEGN` | `7F GANE(V)` (25, lv `EEE`) | `10D AGEE` (15, lv `EEN`) | 0.2% | None | 21:21 |
| 4 | MikeThelen | Early (65) | `AAEEEIL` | `(exch EEAAI)` (0) | `10E ALEE` (15, lv `AEI`) | 2.2% | Small | - |
| 5 | MikeThelen | Early (63) | `AAEELRS` | `9J (R)EAL` (9, lv `AERS`) | `10F AE` (13, lv `AELRS`) | 2.1% | Small | - |
| 6 | MikeThelen | Early (53) | `AEGHRST` | `10C GATHERS` (78) | `10C GATHERS` (78) | 0.0% | - | 14:48 |
| 7 | MikeThelen | Middle (42) | `EMNOOSV` | `1L MO(P)E` (33, lv `NOSV`) | `12D V(R)OOM` (26, lv `ENS`) | 0.1% | None | 12:19 |
| 8 | MikeThelen | Middle (35) | `KLNOOSV` | `O5 NOOK` (30) | `H1 VOLKS` (58, lv `NO`) | 13.8% | Large | - |
| 9 | MikeThelen | Middle (26) | `DLNOSUV` | `C12 (W)UD` (14) | `C3 VOD(O)UN` (22, lv `LS`) | 16.6% | Large | 7:48 |
| 10 | MikeThelen | Middle (20) | `ELNOSTV` | `E4 V(ET)` (6) | `N9 SOLVENT` (79) | 33.6% | Large | - |
| 11 | MikeThelen | Middle (14) | `AEILNOS` | `M9 (L)O(Y)AL` (16) | `M9 (L)A(Y)IN` (16, lv `ELOS`) | 5.9% | Medium | - |
| 12 | MikeThelen | EarlyPE (7) | `AEEINPS` | `C1 NIP` (29, lv `AEES`) | `C1 NIP` (29, lv `AEES`) | 0.0% | - | 3:02 |
| 13 | MikeThelen | PEG (1) | `ACEEIRS` | `15G CERISE*` (0, lv `ACEEIRS`) | `7B SEE` (29, lv `ACIR`) | 12.5% | Large | ⏱️ 1:03 |
| 13 | MikeThelen | Endgame (0) | `ACEEIRS` | `7B SEA` (29, lv `CEIR`) | `7B SEA` (29, lv `CEIR`) | 0.0% | - | - |
| 14 | MikeThelen | Endgame (0) | `CEIR` | `14E (I)CIER` (13) | `N12 RICE` (16) | +3 pts | None | - |

---

## High-Level Summary

MikeThelen lost to Laraine Chapman 318-345 in a game marked by multiple medium and large tactical errors and a mistake index of 5.4. Accuracy suffered from severe unforced valuation lapses in the middle game and a risky unchallenged phony played under time pressure. The performance reflected several avoidable equity losses despite solid openings and standard endgame technique.

## Key Mistake Patterns & Top Takeaways

1. Avoid hoarding power tiles and low-scoring consonant clusters like KLOSV when high-equity alternatives such as VOLKS are available.
2. Maintain strict board awareness in the pre-endgame to capitalize on scoring lanes instead of dropping low-value positional filler like V(ET).
3. Eliminate speculative spelling under time trouble, as attempting risky unchallenged phonies results in immediate loss of turn and equity.

## Clock & Time-Trouble Review

Clock management deteriorated significantly as the game progressed, culminating in time trouble on turn 13 with 1:03 remaining. The critical error on turn 13 directly coincided with this time pressure, showing that clock depletion induced a high-cost tactical miscalculation.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EINNNOU` — Optimal | Clock: 24:30):** Played `8H UNION` (12) vs. Optimal `8H UNION` (12). Played UNION for 12 points, establishing standard vowel-consonant balance with an EN leave.
- **Turn 2 (`AEEEENX` — Medium (4.1%) | Clock: 21:56):** Played `4J (D)EX` (22) vs. Optimal `L7 A(N)NEXE` (26). Played (D)EX for 22 points, missing the cleaner ANNEXE setup which preserved better board control.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>L7 A(N)NEXE</code> (26) | Rack: <code>AEEEENX</code></summary>

  ![Turn 2 Board: L7 A(N)NEXE](../boards/turn-02-L7-ANNEXE.svg)

  </details>

- **Turn 3 (`AEEEEGN` — Suboptimal (0.2%, -0.7 eq) | Clock: 21:21):** Played `7F GANE(V)` (25) vs. Optimal `10D AGEE` (15). Played GANE(V) for 25 points, accepting an awkward EEE leave to capitalize on immediate scoring.
- **Turn 4 (`AAEEEIL` — Small (2.2%)):** Played `(exch EEAAI)` (0) vs. Optimal `10E ALEE` (15). Exchanged EEAAI to shed excess vowels and correct an unbalanced rack.
- **Turn 5 (`AAEELRS` — Small (2.1%, -3.5 eq)):** Played `9J (R)EAL` (9) vs. Optimal `10F AE` (13). Played (R)EAL for 9 points, slightly undervaluing board placement compared to optimal AE plays.
- **Turn 6 (`AEGHRST` — Optimal | Clock: 14:48):** Played `10C GATHERS` (78) vs. Optimal `10C GATHERS` (78). Fired off GATHERS for 78 points, achieving optimal score and emptying the rack.
- **Turn 7 (`EMNOOSV` — Suboptimal (0.1%, +0.7 eq) | Clock: 12:19):** Played `1L MO(P)E` (33) vs. Optimal `12D V(R)OOM` (26). Played MO(P)E for 33 points, matching the engine top candidate while keeping a flexible NOSV leave.
- **Turn 8 (`KLNOOSV` — Large (13.8%)):** Played `O5 NOOK` (30) vs. Optimal `H1 VOLKS` (58). Played NOOK for 30 points, missing a large swing with VOLKS that yielded superior equity and score.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>H1 VOLKS</code> (58) | Rack: <code>KLNOOSV</code></summary>

  ![Turn 8 Board: H1 VOLKS](../boards/turn-08-H1-VOLKS.svg)

  </details>

- **Turn 9 (`DLNOSUV` — Large (16.6%) | Clock: 7:48):** Played `C12 (W)UD` (14) vs. Optimal `C3 VOD(O)UN` (22). Played (W)UD for 14 points, failing to leverage the board effectively compared to VOD(O)UN.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>C3 VOD(O)UN</code> (22) | Rack: <code>DLNOSUV</code></summary>

  ![Turn 9 Board: C3 VOD(O)UN](../boards/turn-09-C3-VODOUN.svg)

  </details>

- **Turn 10 (`ELNOSTV` — Large (33.6%)):** Played `E4 V(ET)` (6) vs. Optimal `N9 SOLVENT` (79). Played V(ET) for 6 points, missing a massive conversion with SOLVENT that cost substantial win probability.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>N9 SOLVENT</code> (79) | Rack: <code>ELNOSTV</code></summary>

  ![Turn 10 Board: N9 SOLVENT](../boards/turn-10-N9-SOLVENT.svg)

  </details>

- **Turn 11 (`AEILNOS` — Medium (5.9%)):** Played `M9 (L)O(Y)AL` (16) vs. Optimal `M9 (L)A(Y)IN` (16). Played (L)O(Y)AL for 16 points, failing to secure the optimal (L)A(Y)IN line.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>M9 (L)A(Y)IN</code> (16) | Rack: <code>AEILNOS</code></summary>

  ![Turn 11 Board: M9 (L)A(Y)IN](../boards/turn-11-M9-LAYIN.svg)

  </details>

- **Turn 12 (`AEEINPS` — Optimal | Clock: 3:02):** Played `C1 NIP` (29) vs. Optimal `C1 NIP` (29). Played NIP for 29 points in the early pre-endgame, holding a clean AEES leave.
- **Turn 13 (`ACEEIRS` — Large (12.5%) | Clock: 1:03 (Time Trouble)):** Played `15G CERISE*` (0) vs. Optimal `7B SEE` (29). Played CERISE* for 0 points under time trouble, a risky unchallenged phony that stayed on the board and cost the entire turn equity.

  <details>
  <summary>Board on Turn 13 — Optimal: <code>7B SEE</code> (29) | Rack: <code>ACEEIRS</code></summary>

  ![Turn 13 Board: 7B SEE](../boards/turn-13-7B-SEE.svg)

  </details>

- **Turn 13 (`ACEEIRS` — Optimal):** Played `7B SEA` (29) vs. Optimal `7B SEA` (29). Played SEA for 29 points in the endgame correction, securing optimal board position.

  <details>
  <summary>Board on Turn 13 — Optimal: <code>7B SEE</code> (29) | Rack: <code>ACEEIRS</code></summary>

  ![Turn 13 Board: 7B SEE](../boards/turn-13-7B-SEE.svg)

  </details>

- **Turn 14 (`CEIR` — Suboptimal (+3 pts, -3.0 eq)):** Played `14E (I)CIER` (13) vs. Optimal `N12 RICE` (16). Played (I)CIER for 13 points in the final endgame sequence, narrowly trailing the optimal RICE conversion.
