# Scrabble Game Analysis: Mike Thelen vs. Wallace Schultz

- **Final Score:** Mike Thelen 469 – Wallace Schultz 440
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 8 | 4.6% | 1/1/3 | 3.70 | 1710 | 6 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `EIJRTYY` | `(exch JYY)` (0, lv `EIRT`) | `8E EYRY` (20, lv `IJT`) | 1.1% | Small | - |
| 3 | MikeThelen | Early (80) | `EGIIRST` | `6E GRI(M)IEST` (65) | `6E GRI(M)IEST` (65) | 0.0% | - | 21:22 |
| 5 | MikeThelen | Early (66) | `?DKNOOO` | `(Pass)` (0, lv `?DKNOOO`) | `8H (L)OOKDOwN` (92) | 20.2% | Large | 20:04 |
| 8 | MikeThelen | Early (61) | `?DKNOOO` | `1L (C)OOK` (30, lv `?DNO`) | `1F bOONDO(C)K` (92) | 13.8% | Large | - |
| 10 | MikeThelen | Early (51) | `?DDNORT` | `2F DOwNTR(O)D` (68) | `2F DOwNTR(O)D` (68) | 0.0% | - | 15:00 |
| 12 | MikeThelen | Middle (40) | `AAAESSW` | `F9 AWA` (33, lv `AESS`) | `F9 AWA` (33, lv `AESS`) | 0.0% | - | 13:59 |
| 14 | MikeThelen | Middle (35) | `ADEIOSS` | `1A ADIOSES` (82) | `1A ADIOSES` (82) | 0.0% | - | - |
| 16 | MikeThelen | Middle (26) | `AEEJNSU` | `G11 JEU` (21, lv `AENS`) | `B6 JE(H)U` (30, lv `AENS`) | 4.8% | Medium | - |
| 18 | MikeThelen | Middle (19) | `AAEILNS` | `A8 (C)ANALISE` (83) | `A8 (C)ANALISE` (83) | 0.0% | - | 7:32 |
| 20 | MikeThelen | Middle (10) | `ABEIINY` | `M11 BEY` (31, lv `AIIN`) | `8J B(R)AINY` (36, lv `EI`) | 10.6% | Large | 4:55 |
| 22 | MikeThelen | EarlyPE (3) | `AFGHIIN` | `I6 (I)F` (20, lv `AGHIIN`) | `I6 (I)F` (20, lv `AGHIIN`) | 0.0% | - | ⏱️ 1:16 |
| 24 | MikeThelen | Endgame (0) | `AEGHINV` | `3A HAV(E)N` (22) | `3A HAV(E)N` (22) | 0.0% | - | ⏱️ 0:14 |
| 26 | MikeThelen | Endgame (0) | `EG` | `8G G(L)E` (10) | `9K (B)EG` (8) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Wallace Schultz 469-440 in a match featuring multiple severe accuracy lapses. The engine evaluation notes an estimated ELO of 1710, driven by three large mistakes and one medium mistake across 13 turns. Costly errors included passing with a blank-heavy rack and missing high-scoring board opportunities.

## Key Mistake Patterns & Top Takeaways

1. Never pass with power tiles like a blank and heavy vowels when high-scoring plays like LOOKDOWN are available.
2. Prioritize rack leaves that maintain consonant-vowel balance rather than dropping into dead letters like JEU when superior scoring options exist.
3. Monitor clock usage closely to avoid compounding late-game pressure, as heavy time expenditure led to significant equity losses in the pre-endgame.

## Clock & Time-Trouble Review

The player entered serious time trouble near the end, dropping below three minutes by turn 22 and finishing with 14 seconds remaining. Heavy clock consumption earlier in the match contributed to execution pressure during the closing phase.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EIJRTYY` — Small (1.1%, -2.7 eq)):** Played `(exch JYY)` (0) vs. Optimal `8E EYRY` (20). Exchanging JYY dumps awkward duplicate consonants, though playing EYRY for 20 points was the engine preference.
- **Turn 3 (`EGIIRST` — Optimal | Clock: 21:22):** Played `6E GRI(M)IEST` (65) vs. Optimal `6E GRI(M)IEST` (65). GRIMIEST plays out cleanly for 65 points with a balanced leave.
- **Turn 5 (`?DKNOOO` — Large (20.2%, -41.4 eq) | Clock: 20:04):** Played `(Pass)` (0) vs. Optimal `8H (L)OOKDOwN` (92). Passing with ?DKNOOO is a severe error, forfeiting 92 points and the optimal LOOKDOWN placement.
- **Turn 8 (`?DKNOOO` — Large (13.8%, -28.4 eq)):** Played `1L (C)OOK` (30) vs. Optimal `1F bOONDO(C)K` (92). Playing COOK for 30 points leaves heavy unplayed power tiles on the board compared to the optimal BOONDOCK.
- **Turn 10 (`?DDNORT` — Optimal | Clock: 15:00):** Played `2F DOwNTR(O)D` (68) vs. Optimal `2F DOwNTR(O)D` (68). DOWNTROD executes accurately for 68 points, controlling the lane.
- **Turn 12 (`AAAESSW` — Optimal | Clock: 13:59):** Played `F9 AWA` (33) vs. Optimal `F9 AWA` (33). AWA plays standard for 33 points while keeping the AESS leave manageable.
- **Turn 14 (`ADEIOSS` — Optimal):** Played `1A ADIOSES` (82) vs. Optimal `1A ADIOSES` (82). ADIOSES utilizes the full rack for 82 points cleanly.
- **Turn 16 (`AEEJNSU` — Medium (4.8%, -6.1 eq)):** Played `G11 JEU` (21) vs. Optimal `B6 JE(H)U` (30). JEU scores 21, missing the slightly superior JEHU structure at B6.
- **Turn 18 (`AAEILNS` — Optimal | Clock: 7:32):** Played `A8 (C)ANALISE` (83) vs. Optimal `A8 (C)ANALISE` (83). CANALISE hooks smoothly for 83 points to stabilize the mid-game.
- **Turn 20 (`ABEIINY` — Large (10.6%, -6.9 eq) | Clock: 4:55):** Played `M11 BEY` (31) vs. Optimal `8J B(R)AINY` (36). BEY scores 31, dropping win equity compared to BRAINY.
- **Turn 22 (`AFGHIIN` — Optimal | Clock: 1:16 (Time Trouble)):** Played `I6 (I)F` (20) vs. Optimal `I6 (I)F` (20). IF secures 20 points under time pressure while retaining adequate endgame control.
- **Turn 24 (`AEGHINV` — Optimal | Clock: 0:14 (Time Trouble)):** Played `3A HAV(E)N` (22) vs. Optimal `3A HAV(E)N` (22). HAVEN plays out correctly for 22 points in the endgame.
- **Turn 26 (`EG` — Optimal):** Played `8G G(L)E` (10) vs. Optimal `9K (B)EG` (8). GLE closes out the game cleanly for 10 points.
