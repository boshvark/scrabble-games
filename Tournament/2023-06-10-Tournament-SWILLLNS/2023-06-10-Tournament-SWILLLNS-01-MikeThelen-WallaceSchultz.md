# Scrabble Game Analysis: Mike Thelen vs. Wallace Schultz

- **Final Score:** Mike Thelen 469 – Wallace Schultz 440
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 7 | 4.6% | 1/1/4 | 4.70 | 1587 | 6 |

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
| 22 | MikeThelen | EarlyPE (3) | `AFGHIIN` | `I8 IF` (20, lv `AGHIN`) | `13C FA(Y)` (18, lv `GHIIN`) | 0.0% | - | ⏱️ 1:16 |
| 24 | MikeThelen | Endgame (0) | `AEGHINV` | `3A HAV(E)N` (22) | `8K (R)IVEN` (27) | +28 pts | Large | ⏱️ 0:14 |
| 26 | MikeThelen | Endgame (0) | `EGI` | `N9 GIE` (10) | `N9 GIE` (10) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Wallace Schultz 469-440 in a high-scoring contest featuring four large mistakes and a mistake index of 4.7. Despite several severe technical errors including a missed bingo and an unpunished pass, the player's overall equity management and conversion in the middle game preserved the victory. The engine estimates an equivalent playing strength of 1587 based on 7 optimal moves out of 13 turns.

## Key Mistake Patterns & Top Takeaways

1. Passing with a power-tile rack containing a blank (?DKNOOO) on turn 5 proved disastrous, missing a 92-point play and incurring a massive 41.36 equity loss.
2. Careless board vision on turn 8 allowed a second consecutive large error by failing to capitalize on the same heavy-scoring opportunity with the duplicate power tile leave.
3. Endgame execution suffered from severe time trouble under 3 minutes, leading to spread loss on turn 24 due to failing to spot the optimal out.

## Clock & Time-Trouble Review

Clock management deteriorated severely in the second half, with the player consuming heavy chunks of time before entering strict time trouble (<= 3:00) around turn 22. This time pressure directly caused endgame inaccuracy on turn 24, where only 14 seconds remained.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EIJRTYY` — Small (1.1%, -2.7 eq)):** Played `(exch JYY)` (0) vs. Optimal `8E EYRY` (20). Exchanging JYY rather than playing EYRY for 20 points was a small inaccuracy that kept an inferior leave (EIRT).
- **Turn 3 (`EGIIRST` — Optimal | Clock: 21:22):** Played `6E GRI(M)IEST` (65) vs. Optimal `6E GRI(M)IEST` (65). G RIMIEST for 65 points correctly emptied the rack and maintained optimal board tempo without error.
- **Turn 5 (`?DKNOOO` — Large (20.2%, -41.4 eq) | Clock: 20:04):** Played `(Pass)` (0) vs. Optimal `8H (L)OOKDOwN` (92). Passing with ?DKNOOO was a massive error, forfeiting a 92-point LOOKDOWN opportunity and tanking win equity by over 20%.
- **Turn 8 (`?DKNOOO` — Large (13.8%, -28.4 eq)):** Played `1L (C)OOK` (30) vs. Optimal `1F bOONDO(C)K` (92). Playing 1L COOK for 30 points repeated the previous turn's omission, failing to execute the 92-point BOONDOCK line.
- **Turn 10 (`?DDNORT` — Optimal | Clock: 15:00):** Played `2F DOwNTR(O)D` (68) vs. Optimal `2F DOwNTR(O)D` (68). DOWNTROD executed cleanly for 68 points, finding the optimal scoring path with the heavy double-D rack.
- **Turn 12 (`AAAESSW` — Optimal | Clock: 13:59):** Played `F9 AWA` (33) vs. Optimal `F9 AWA` (33). F9 AWA secured 33 points while properly retaining the heavy AESS vowel-consonant balance.
- **Turn 14 (`ADEIOSS` — Optimal):** Played `1A ADIOSES` (82) vs. Optimal `1A ADIOSES` (82). 1A ADIOSES capitalized on a clean 82-point bingo line without yielding unnecessary counter-play.
- **Turn 16 (`AEEJNSU` — Medium (4.8%, -6.1 eq)):** Played `G11 JEU` (21) vs. Optimal `B6 JE(H)U` (30). G11 JEU scored 21 points but missed the slightly superior B6 JEHU line which yielded better board position.
- **Turn 18 (`AAEILNS` — Optimal | Clock: 7:32):** Played `A8 (C)ANALISE` (83) vs. Optimal `A8 (C)ANALISE` (83). A8 CANALISE dropped an 83-point bingo accurately after burning significant clock time.
- **Turn 20 (`ABEIINY` — Large (10.6%, -6.9 eq) | Clock: 4:55):** Played `M11 BEY` (31) vs. Optimal `8J B(R)AINY` (36). M11 BEY for 31 points missed the optimal 8J BRAINY play, costing over 10% in win probability in the late phase.
- **Turn 22 (`AFGHIIN` — Optimal | Clock: 1:16 (Time Trouble)):** Played `I8 IF` (20) vs. Optimal `13C FA(Y)` (18). I8 IF for 20 points was played under time trouble (1:16 remaining) but matched optimal equity tolerances.
- **Turn 24 (`AEGHINV` — Large (+28 pts) | Clock: 0:14 (Time Trouble)):** Played `3A HAV(E)N` (22) vs. Optimal `8K (R)IVEN` (27). 3A HAVEN for 22 points lost 28 spread points compared to the optimal 8K RIVEN line due to severe time pressure (14 seconds remaining).
- **Turn 26 (`EGI` — Optimal):** Played `N9 GIE` (10) vs. Optimal `N9 GIE` (10). N9 GIE closed out the game cleanly with the final 3-tile rack.
