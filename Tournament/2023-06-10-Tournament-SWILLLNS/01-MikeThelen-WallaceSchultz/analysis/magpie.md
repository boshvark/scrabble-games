# Scrabble Game Analysis: Mike Thelen vs. Wallace Schultz

- **Final Score:** Mike Thelen 469 – Wallace Schultz 440
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 6 | 4.1% | 1/2/3 | 4.20 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `EIJRTYY` | `(exch JYY)` (0, lv `EIRT`) | `8E EYRY` (20, lv `IJT`) | 1.4% | Small | - |
| 2 | MikeThelen | Early (80) | `EGIIRST` | `6E GRI(M)IEST` (65) | `6E GRI(M)IEST` (65) | 0.0% | - | 21:22 |
| 3 | MikeThelen | Early (66) | `?DKNOOO` | `4D KNOt(W)OOD*` (0) | `8H (L)OOKDOwN` (92) | 20.7% | Large | 20:04 |
| 3 | MikeThelen | Early (61) | `?DKNOOO` | `1L (C)OOK` (30, lv `?DNO`) | `1F bOONDO(C)K` (92) | 13.6% | Large | - |
| 4 | MikeThelen | Early (51) | `?DDNORT` | `2F DOwNTR(O)D` (68) | `2F DOwNTR(O)D` (68) | 0.0% | - | - |
| 5 | MikeThelen | Middle (40) | `AAAESSW` | `F9 AWA` (33, lv `AESS`) | `F9 AWA` (33, lv `AESS`) | 0.0% | - | - |
| 6 | MikeThelen | Middle (35) | `ADEIOSS` | `1A ADIOSES` (82) | `1A ADIOSES` (82) | 0.0% | - | - |
| 7 | MikeThelen | Middle (26) | `AEEJNSU` | `G11 JEU` (21, lv `AENS`) | `B6 JE(H)U` (30, lv `AENS`) | 6.2% | Medium | - |
| 8 | MikeThelen | Middle (19) | `AAEILNS` | `A8 (C)ANALISE` (83) | `A8 (C)ANALISE` (83) | 0.0% | - | - |
| 9 | MikeThelen | Middle (10) | `ABEIINY` | `M11 BEY` (31, lv `AIIN`) | `8J B(R)AIN` (8, lv `EIY`) | 8.3% | Large | - |
| 10 | MikeThelen | EarlyPE (3) | `AFGHIIN` | `I8 IF` (20, lv `AGHIN`) | `8J F(R)IG` (9, lv `AHIN`) | 3.6% | Medium | - |
| 11 | MikeThelen | Endgame (0) | `AEGHINV` | `3A HAV(E)N` (22, lv `EGI`) | `8K (R)IVEN` (27, lv `AGH`) | +28 pts | None | - |
| 12 | MikeThelen | Endgame (0) | `EGI` | `N9 GIE` (10) | `N9 GIE` (10) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Wallace Schultz 469-440 in a high-scoring contest. The engine evaluation reveals multiple medium and large mistakes, including a risky unchallenged phony that cost win equity. Despite these inaccuracies, strong mid-game scoring preserved enough equity to secure the win.

## Key Mistake Patterns & Top Takeaways

1. Avoid playing speculative or high-risk phonies like KNOtWOOD* on turn 3 when high-scoring legal alternatives such as LOOKDOWN are available.
2. Manage tile distribution and leave retention carefully, especially when deciding whether to exchange awkward power tiles early in the game.
3. Pay close attention to endgame counting and optimal defensive placements to avoid unnecessary equity loss on closing turns.

## Clock & Time-Trouble Review

Clock times were recorded for early turns, showing steady pace without any time-trouble penalties under three remaining minutes.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EIJRTYY` — Small (1.4%, -3.5 eq)):** Played `(exch JYY)` (0) vs. Optimal `8E EYRY` (20). Exchanging JYY sheds heavy duplicates and corrects vowel-consonant imbalance, though keeping EYRY was a viable small-loss alternative.
- **Turn 2 (`EGIIRST` — Optimal | Clock: 21:22):** Played `6E GRI(M)IEST` (65) vs. Optimal `6E GRI(M)IEST` (65). Playing GRIMIEST cleanly utilizes the board geometry for a top-scoring bingo with an empty leave.
- **Turn 3 (`?DKNOOO` — Large (20.7%) | Clock: 20:04):** Played `4D KNOt(W)OOD*` (0) vs. Optimal `8H (L)OOKDOwN` (92). Playing KNOtWOOD* is a risky unchallenged phony that stays on the board for zero points, missing the optimal LOOKDOWN.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>1F bOONDO(C)K</code> (92) | Rack: <code>?DKNOOO</code></summary>

  ![Turn 3 Board: 1F bOONDO(C)K](../boards/turn-03-1F-bOONDOCK.svg)

  </details>

- **Turn 3 (`?DKNOOO` — Large (13.6%, -26.9 eq)):** Played `1L (C)OOK` (30) vs. Optimal `1F bOONDO(C)K` (92). Playing COOK after the previous turn error attempts recovery but sacrifices significant scoring equity compared to BOONDOCK.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>1F bOONDO(C)K</code> (92) | Rack: <code>?DKNOOO</code></summary>

  ![Turn 3 Board: 1F bOONDO(C)K](../boards/turn-03-1F-bOONDOCK.svg)

  </details>

- **Turn 4 (`?DDNORT` — Optimal):** Played `2F DOwNTR(O)D` (68) vs. Optimal `2F DOwNTR(O)D` (68). Executing DOWNTROD maximizes scoring and maintains tempo with an empty leave.
- **Turn 5 (`AAAESSW` — Optimal):** Played `F9 AWA` (33) vs. Optimal `F9 AWA` (33). Playing AWA correctly retains a flexible AESS leave while making use of available board access.
- **Turn 6 (`ADEIOSS` — Optimal):** Played `1A ADIOSES` (82) vs. Optimal `1A ADIOSES` (82). Playing ADIOSES secures a top-scoring bingo with an empty leave, keeping control of the board.
- **Turn 7 (`AEEJNSU` — Medium (6.2%, -9.0 eq)):** Played `G11 JEU` (21) vs. Optimal `B6 JE(H)U` (30). Playing JEU scores moderately, but missing the higher-equity JEHU at B6 represents a medium accuracy loss.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>B6 JE(H)U</code> (30) | Rack: <code>AEEJNSU</code></summary>

  ![Turn 7 Board: B6 JE(H)U](../boards/turn-07-B6-JEHU.svg)

  </details>

- **Turn 8 (`AAEILNS` — Optimal):** Played `A8 (C)ANALISE` (83) vs. Optimal `A8 (C)ANALISE` (83). Playing CANALISE executes the optimal scoring play and clears the rack cleanly.
- **Turn 9 (`ABEIINY` — Large (8.3%, -4.0 eq)):** Played `M11 BEY` (31) vs. Optimal `8J B(R)AIN` (8). Playing BEY scores 31, but letting go of optimal defensive lines like BRAIN incurs a large win-probability drop.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>8J B(R)AIN</code> (8) | Rack: <code>ABEIINY</code></summary>

  ![Turn 9 Board: 8J B(R)AIN](../boards/turn-09-8J-BRAIN.svg)

  </details>

- **Turn 10 (`AFGHIIN` — Medium (3.6%, +4.0 eq)):** Played `I8 IF` (20) vs. Optimal `8J F(R)IG` (9). Playing IF in the early pre-endgame is a medium error compared to the defensive FRIG line.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>8J F(R)IG</code> (9) | Rack: <code>AFGHIIN</code></summary>

  ![Turn 10 Board: 8J F(R)IG](../boards/turn-10-8J-FRIG.svg)

  </details>

- **Turn 11 (`AEGHINV` — Suboptimal (+28 pts, -28.0 eq)):** Played `3A HAV(E)N` (22) vs. Optimal `8K (R)IVEN` (27). Playing HAVEN secures the board in the endgame, though missing RIVEN costs minor equity.
- **Turn 12 (`EGI` — Optimal):** Played `N9 GIE` (10) vs. Optimal `N9 GIE` (10). Playing GIE correctly exhausts the final tiles to close out the game.
