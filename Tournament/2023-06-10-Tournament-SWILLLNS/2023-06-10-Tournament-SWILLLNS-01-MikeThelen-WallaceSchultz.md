# Scrabble Game Analysis: Mike Thelen vs. Wallace Schultz

- **Final Score:** Mike Thelen 469 – Wallace Schultz 440
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 9 | 5.6% | 0/0/4 | 4.00 | 1675 | 6 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `EIJRTYY` | `(exch JYY)` (0, lv `EIRT`) | `(exch JYY)` (0, lv `EIRT`) | 0.0% | - | - |
| 3 | MikeThelen | Early (80) | `EGIIRST` | `6E GRI(M)IEST` (65) | `6E GRI(M)IEST` (65) | 0.0% | - | 21:22 |
| 5 | MikeThelen | Early (66) | `?DKNOOO` | `(Pass)` (0, lv `?DKNOOO`) | `8H (L)OOKDOwN` (92) | 23.9% | Large | 20:04 |
| 8 | MikeThelen | Early (61) | `?DKNOOO` | `1L (C)OOK` (30, lv `?DNO`) | `1F bOONDO(C)K` (92) | 14.5% | Large | - |
| 10 | MikeThelen | Early (51) | `?DDNORT` | `2F DOwNTR(O)D` (68) | `2F DOwNTR(O)D` (68) | 0.0% | - | 15:00 |
| 12 | MikeThelen | Middle (40) | `AAAESSW` | `F9 AWA` (33, lv `AESS`) | `F9 AWA` (33, lv `AESS`) | 0.0% | - | 13:59 |
| 14 | MikeThelen | Middle (35) | `ADEIOSS` | `1A ADIOSES` (82) | `1A ADIOSES` (82) | 0.0% | - | - |
| 16 | MikeThelen | Middle (26) | `AEEJNSU` | `G11 JEU` (21, lv `AENS`) | `B6 JE(H)U` (30, lv `AENS`) | 10.8% | Large | - |
| 18 | MikeThelen | Middle (19) | `AAEILNS` | `A8 (C)ANALISE` (83) | `A8 (C)ANALISE` (83) | 0.0% | - | 7:32 |
| 20 | MikeThelen | Middle (10) | `ABEIINY` | `M11 BEY` (31, lv `AIIN`) | `8J B(R)AINY` (36, lv `EI`) | 12.7% | Large | 4:55 |
| 22 | MikeThelen | EarlyPE (3) | `AFGHIIN` | `I6 (I)F` (20, lv `AGHIIN`) | `I6 (I)F` (20, lv `AGHIIN`) | 0.0% | - | ⏱️ 1:16 |
| 24 | MikeThelen | Endgame (0) | `AEGHINV` | `3A HAV(E)N` (22) | `3A HAV(E)N` (22) | 0.0% | - | ⏱️ 0:14 |
| 26 | MikeThelen | Endgame (0) | `EG` | `8G G(L)E` (10) | `9K (B)EG` (8) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Wallace Schultz 469-440 across 13 recorded turns. The engine evaluation reflects an estimated 1675 ELO performance characterized by four large mistakes and a mistake index of 4.0. Despite multiple severe conversion errors in the midgame, correct high-equity plays in the opening and endgame preserved the winning margin.

## Key Mistake Patterns & Top Takeaways

1. Verify all bingo options thoroughly before resorting to passing or dumping power tiles, as demonstrated by the costly pass on turn 5 with ?DKNOOO.
2. Prioritize board control and defensive blocking over minimal scoring plays when holding matching high-value letters late in the game.
3. Manage the clock effectively to avoid entering severe time trouble, which contributed to calculation errors down the stretch.

## Clock & Time-Trouble Review

The player burned significant clock time on complex midgame turns, leaving only 1:16 on turn 22 and 14 seconds on turn 24. These time-trouble situations (<= 3:00 remaining) degraded decision-making accuracy in the pre-endgame phase.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EIJRTYY` — Optimal):** Played `(exch JYY)` (0) vs. Optimal `(exch JYY)` (0). Exchanging the dead JYY duplicate combination immediately is correct to fix the vowel/consonant imbalance.
- **Turn 3 (`EGIIRST` — Optimal | Clock: 21:22):** Played `6E GRI(M)IEST` (65) vs. Optimal `6E GRI(M)IEST` (65). Playing GRI(M)IEST utilizes the blank-containing rack for a high-scoring bingo that clears the entire rack.
- **Turn 5 (`?DKNOOO` — Large (23.9%, -49.1 eq) | Clock: 20:04):** Played `(Pass)` (0) vs. Optimal `8H (L)OOKDOwN` (92). Passing with ?DKNOOO is a massive error (-49.13 equity) when LOOKDOWN was available for 92 points.
- **Turn 8 (`?DKNOOO` — Large (14.5%, -30.7 eq)):** Played `1L (C)OOK` (30) vs. Optimal `1F bOONDO(C)K` (92). Failing to play BOONDOCK for 92 points compounds the earlier missed bingo conversion error.
- **Turn 10 (`?DDNORT` — Optimal | Clock: 15:00):** Played `2F DOwNTR(O)D` (68) vs. Optimal `2F DOwNTR(O)D` (68). DOWNTR(O)D scores well and stabilizes the rack without leaving awkward residues.
- **Turn 12 (`AAAESSW` — Optimal | Clock: 13:59):** Played `F9 AWA` (33) vs. Optimal `F9 AWA` (33). AWA is a standard light dump to manage AAAESSW while retaining scoring flexibility.
- **Turn 14 (`ADEIOSS` — Optimal):** Played `1A ADIOSES` (82) vs. Optimal `1A ADIOSES` (82). ADIOSES plays out cleanly for 82 points to clear a heavy scoring rack.
- **Turn 16 (`AEEJNSU` — Large (10.8%, -15.7 eq)):** Played `G11 JEU` (21) vs. Optimal `B6 JE(H)U` (30). JEU is a sub-optimal placement compared to JE(H)U, dropping equity in a tight board state.
- **Turn 18 (`AAEILNS` — Optimal | Clock: 7:32):** Played `A8 (C)ANALISE` (83) vs. Optimal `A8 (C)ANALISE` (83). (C)ANALISE hooks cleanly for 83 points, executing the optimal scoring line.
- **Turn 20 (`ABEIINY` — Large (12.7%, -9.9 eq) | Clock: 4:55):** Played `M11 BEY` (31) vs. Optimal `8J B(R)AINY` (36). BEY misses the higher-equity B(R)AINY line, leaking win equity in the late phase.
- **Turn 22 (`AFGHIIN` — Optimal | Clock: 1:16 (Time Trouble)):** Played `I6 (I)F` (20) vs. Optimal `I6 (I)F` (20). (I)F makes a defensive hook under time pressure with 1:16 left on the clock.
- **Turn 24 (`AEGHINV` — Optimal | Clock: 0:14 (Time Trouble)):** Played `3A HAV(E)N` (22) vs. Optimal `3A HAV(E)N` (22). HAV(E)N plays out correctly in the endgame with 14 seconds remaining on the clock.
- **Turn 26 (`EG` — Optimal):** Played `8G G(L)E` (10) vs. Optimal `9K (B)EG` (8). G(L)E empties the final rack efficiently to close out the win.
