# Scrabble Game Analysis: John Hopkins vs. Mike Thelen

- **Final Score:** John Hopkins 393 – Mike Thelen 386
- **Lexicon:** `WOW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 4 | 4.7% | 3/2/3 | 4.60 | 1600 | 2 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 2 | MikeThelen | Early (81) | `ACEEMNT` | `E5 CEM.NTA` (44, lv `E`) | `7A CEMENTA` (77) | 11.2% | Large | 23:00 |
| 4 | MikeThelen | Early (71) | `EIIJOPT` | `D6 .O.IE` (17, lv `IJPT`) | `I7 JOE` (29, lv `IIPT`) | 4.5% | Medium | 20:00 |
| 6 | MikeThelen | Early (65) | `BIJNPST` | `C10 BINT` (21, lv `JPS`) | `I3 JIBS` (30, lv `NPT`) | 1.9% | Small | 20:00 |
| 8 | MikeThelen | Early (54) | `AIJPRSV` | `1G JA.` (39, lv `IPRSV`) | `1G JA.` (39, lv `IPRSV`) | 0.0% | - | 18:00 |
| 10 | MikeThelen | Middle (46) | `AIIPRSV` | `12A VI.A` (22, lv `IPRS`) | `12A VI.A` (22, lv `IPRS`) | 0.0% | - | 16:00 |
| 12 | MikeThelen | Middle (40) | `?GIPRRS` | `K1 PRI.GeRS` (72) | `K1 PRI.GeRS` (72) | 0.0% | - | 15:00 |
| 14 | MikeThelen | Middle (30) | `DEEEFIQ` | `3D FEE` (12, lv `DEIQ`) | `2K .EFED` (18, lv `EIQ`) | 0.4% | Small | - |
| 16 | MikeThelen | Middle (23) | `ADEIOQX` | `K10 AX` (47, lv `DEIOQ`) | `K10 AXED` (53, lv `IOQ`) | 4.9% | Medium | 11:00 |
| 18 | MikeThelen | Middle (17) | `DEIMOQT` | `A1 TEM.O` (27, lv `DIQ`) | `A4 .ODITE` (27, lv `MQ`) | 0.8% | Small | 9:00 |
| 20 | MikeThelen | Middle (9) | `DINOOQU` | `11B Q.` (22, lv `DINOOU`) | `(exch OOQU)` (0, lv `DIN`) | 9.2% | Large | 6:00 |
| 22 | MikeThelen | EarlyPE (5) | `DHINOOU` | `B1 OHI.` (30, lv `DNOU`) | `N1 .ODOU` (18, lv `HIN`) | 18.7% | Large | 3:53 |
| 24 | MikeThelen | Endgame (0) | `DEENOSU` | `O4 DONEES` (35) | `O4 DONEES` (35) | 0.0% | - | ⏱️ 0:30 |

---

## High-Level Summary

MikeThelen played a tight, competitive game against John Hopkins, ultimately falling short 393-386 in a closely contested battle. Throughout the match, Mike capitalized on several key scoring opportunities in the middle game and played well in the endgame, though high-magnitude miscues on power-tile handling and tracking late-game leaves cost critical win probability. Despite maintaining healthy clock management for the majority of the match, late-game pressure contributed to sub-optimal decisions under strict time constraints.

## Key Mistake Patterns & Top Takeaways

1. Prioritize bingo conversions and opening lines over conservative dumps; missing CEMENTA on turn 2 surrendered crucial early equity and win probability.
2. Handle power tiles and unplayable clusters ruthlessly by exercising exchange options rather than dumping low-value letters onto the board for meager scores, as seen on turn 20 with OOQU.
3. Monitor pre-endgame tile tracking closely to optimize leave quality and avoid leaving unplayable duplicate vowels in tight, late-game bag states.

## Clock & Time-Trouble Review

Mike managed clock time effectively through the early and middle game, frequently retaining over 15 minutes past turn 12. However, heavy expenditure of time in the late-game phase led directly to severe time trouble (under 3:00 remaining) by turn 24, amplifying pressure during the critical endgame phase.

## Turn-by-Turn Coaching Notes

- **Turn 2 (`ACEEMNT` — Large (11.2%, -23.7 eq) | Clock: 23:00):** Played `E5 CEM.NTA` (44) vs. Optimal `7A CEMENTA` (77). Played E5 CEM.NTA for 44 points, missing the optimal 7A CEMENTA bingo which cost 23.73 equity and 11.25% win probability.
- **Turn 4 (`EIIJOPT` — Medium (4.5%, -9.6 eq) | Clock: 20:00):** Played `D6 .O.IE` (17) vs. Optimal `I7 JOE` (29). Played D6 .O.IE for 17 points, a medium mistake compared to the higher-scoring I7 JOE alternative.
- **Turn 6 (`BIJNPST` — Small (1.9%, -3.8 eq) | Clock: 20:00):** Played `C10 BINT` (21) vs. Optimal `I3 JIBS` (30). Played C10 BINT for 21 points, a small inaccuracy compared to I3 JIBS for 30.
- **Turn 8 (`AIJPRSV` — Optimal | Clock: 18:00):** Played `1G JA.` (39) vs. Optimal `1G JA.` (39). Played 1G JA. for 39 points, executing the top-rated candidate perfectly with zero equity loss.
- **Turn 10 (`AIIPRSV` — Optimal | Clock: 16:00):** Played `12A VI.A` (22) vs. Optimal `12A VI.A` (22). Played 12A VI.A for 22 points, correctly identifying the optimal move on the board.
- **Turn 12 (`?GIPRRS` — Optimal | Clock: 15:00):** Played `K1 PRI.GeRS` (72) vs. Optimal `K1 PRI.GeRS` (72). Played K1 PRI.GeRS for 72 points, capturing the optimal high-scoring continuation to swing back equity.
- **Turn 14 (`DEEEFIQ` — Small (0.4%, -0.4 eq)):** Played `3D FEE` (12) vs. Optimal `2K .EFED` (18). Played 3D FEE for 12 points, a minor deviation from 2K .EFED.
- **Turn 16 (`ADEIOQX` — Medium (4.9%, -8.0 eq) | Clock: 11:00):** Played `K10 AX` (47) vs. Optimal `K10 AXED` (53). Played K10 AX for 47 points, missing out on K10 AXED which yielded higher equity and score.
- **Turn 18 (`DEIMOQT` — Small (0.8%, -1.2 eq) | Clock: 9:00):** Played `A1 TEM.O` (27) vs. Optimal `A4 .ODITE` (27). Played A1 TEM.O for 27 points, a small slip behind the optimal A4 .ODITE.
- **Turn 20 (`DINOOQU` — Large (9.2%, -13.5 eq) | Clock: 6:00):** Played `11B Q.` (22) vs. Optimal `(exch OOQU)` (0). Played 11B Q. for 22 points, committing a large mistake by failing to exchange the clunky OOQU rack.
- **Turn 22 (`DHINOOU` — Large (18.7%, -11.6 eq) | Clock: 3:53):** Played `B1 OHI.` (30) vs. Optimal `N1 .ODOU` (18). Played B1 OHI. for 30 points, a large-magnitude error that dropped win probability significantly compared to N1 .ODOU.
- **Turn 24 (`DEENOSU` — Optimal | Clock: 0:30 (Time Trouble)):** Played `O4 DONEES` (35) vs. Optimal `O4 DONEES` (35). Played O4 DONEES for 35 points under time trouble, executing the exact optimal endgame play.
