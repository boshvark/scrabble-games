# Scrabble Game Analysis: Mike Thelen vs. Wallace Schultz

- **Final Score:** Mike Thelen 434 – Wallace Schultz 421
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 4 | 4.3% | 4/3/2 | 4.30 | 1637 | 4 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `AESSTUW` | `(exch UW)` (0, lv `AESST`) | `8H AW` (10, lv `ESSTU`) | 1.2% | Small | - |
| 2 | MikeThelen | Early (81) | `AELSSTU` | `9B SALUTES` (68) | `4F SU(B)LATES` (70) | 2.9% | Small | - |
| 3 | MikeThelen | Early (68) | `BEEKLMU` | `8A LEK` (29, lv `BEMU`) | `8A LEKE` (38, lv `BMU`) | 4.8% | Medium | - |
| 4 | MikeThelen | Early (63) | `?BEFLMU` | `K3 FL(A)MBEaU` (64) | `A1 BLaMEFU(L)` (101) | 15.8% | Large | 17:58 |
| 5 | MikeThelen | Middle (49) | `AEOORTT` | `4D TO(R)` (11, lv `AEORT`) | `J5 (D)OAT` (20, lv `EORT`) | 6.5% | Medium | - |
| 6 | MikeThelen | Middle (44) | `AEHIORT` | `12H THIO(u)REA` (62) | `12H THIO(u)REA` (62) | 0.0% | - | 15:38 |
| 7 | MikeThelen | Middle (33) | `MNNORTV` | `H12 (T)ORN` (12, lv `MNTV`) | `13G NOM` (21, lv `NRTV`) | 8.3% | Large | 9:45 |
| 8 | MikeThelen | Middle (25) | `ADMNTUV` | `15M MUD` (31, lv `ANTV`) | `15M MUD` (31, lv `ANTV`) | 0.0% | - | 8:16 |
| 9 | MikeThelen | Middle (21) | `AEINSTV` | `M2 NATIVES` (75) | `M2 NATIVES` (75) | 0.0% | - | 7:27 |
| 10 | MikeThelen | Middle (13) | `DHIINYZ` | `F9 (T)IYIN` (10, lv `DHZ`) | `10E HID` (21, lv `INYZ`) | 1.3% | Small | - |
| 11 | MikeThelen | EarlyPE (2) | `CDHIIWZ` | `I3 ZI(N)` (26, lv `CDHIW`) | `15F DI(N)` (4, lv `CHIWZ`) | 6.2% | Medium | - |
| 12 | MikeThelen | Endgame (0) | `CDHIIOW` | `C12 WICH` (35) | `C12 WICH` (35) | 0.0% | - | - |
| 13 | MikeThelen | Endgame (0) | `DIO` | `15F DI(N)O` (5) | `B12 OD` (14) | +4 pts | Small | - |

---

## High-Level Summary

Mike Thelen defeated Wallace Schultz 434-421 in a game featuring nine sub-optimal turns, yielding a mistake index of 4.3 and an estimated ELO of 1637. The performance included two large mistakes and three medium errors that repeatedly surrendered equity and win probability despite a narrow final victory. Key inaccuracies stemmed from missing major bingo opportunities and failing to optimize rack leaves during the early and middle game phases.

## Key Mistake Patterns & Top Takeaways

1. Prioritize deep board vision for high-scoring bingo lines, as missing a play like BLaMEFUL on turn 4 cost over 15% in win equity.
2. Manage power tiles and low-scoring dumps carefully; turn 7's low-scoring play with MNNORTV failed to leverage board geometry or clear awkward consonant clusters effectively.
3. Evaluate defensive versus aggressive scoring plays in the late middle game to avoid yielding unearned tempo or board access to the opponent.

## Clock & Time-Trouble Review

Clock times were recorded from turn 4 onwards, showing adequate overall time management with over seven minutes remaining entering the late stages. No moves were executed under strict time trouble (<= 3:00), indicating that errors were tactical or analytical rather than time-pressure induced.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AESSTUW` — Small (1.2%, -2.7 eq)):** Played `(exch UW)` (0) vs. Optimal `8H AW` (10). Exchanging UW off AESSTUW is a small inaccuracy compared to playing AW, retaining an ESSTU leave that slightly underperforms the top candidates.
- **Turn 2 (`AELSSTU` — Small (2.9%, -6.5 eq)):** Played `9B SALUTES` (68) vs. Optimal `4F SU(B)LATES` (70). Playing SALUTES for 68 is a minor deviation from the optimal SUBRELATES line, missing two points of score while maintaining a completely cleared rack.
- **Turn 3 (`BEEKLMU` — Medium (4.8%, -9.9 eq)):** Played `8A LEK` (29) vs. Optimal `8A LEKE` (38). Dropping LEK instead of LEKE costs 9 equity points by failing to maximize the hook and leaving an inferior vowel-consonant balance.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>8A LEKE</code> (38) | Rack: <code>BEEKLMU</code></summary>

  ![Turn 3 Board: 8A LEKE](../boards/turn-03-8A-LEKE.svg)

  </details>

- **Turn 4 (`?BEFLMU` — Large (15.8%, -42.3 eq) | Clock: 17:58):** Played `K3 FL(A)MBEaU` (64) vs. Optimal `A1 BLaMEFU(L)` (101). Missing the bingo BLaMEFUL for 101 is a large 42-equity error that severely damages win probability compared to the played FLAMBEAU.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>A1 BLaMEFU(L)</code> (101) | Rack: <code>?BEFLMU</code></summary>

  ![Turn 4 Board: A1 BLaMEFU(L)](../boards/turn-04-A1-BLaMEFUL.svg)

  </details>

- **Turn 5 (`AEOORTT` — Medium (6.5%, -12.2 eq)):** Played `4D TO(R)` (11) vs. Optimal `J5 (D)OAT` (20). Scoring 11 with TO(R) is a medium mistake that dumps high-equity letters poorly; DOAT offered better board position and scoring value.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>J5 (D)OAT</code> (20) | Rack: <code>AEOORTT</code></summary>

  ![Turn 5 Board: J5 (D)OAT](../boards/turn-05-J5-DOAT.svg)

  </details>

- **Turn 6 (`AEHIORT` — Optimal | Clock: 15:38):** Played `12H THIO(u)REA` (62) vs. Optimal `12H THIO(u)REA` (62). Executing the optimal THIOUREA bingo for 62 points accurately capitalizes on the AEHIORT rack without losing equity.
- **Turn 7 (`MNNORTV` — Large (8.3%, -12.3 eq) | Clock: 9:45):** Played `H12 (T)ORN` (12) vs. Optimal `13G NOM` (21). Playing TORN for 12 is a large error on a 33-bag board, yielding 12 equity points compared to better developmental alternatives like NOM.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>13G NOM</code> (21) | Rack: <code>MNNORTV</code></summary>

  ![Turn 7 Board: 13G NOM](../boards/turn-07-13G-NOM.svg)

  </details>

- **Turn 8 (`ADMNTUV` — Optimal | Clock: 8:16):** Played `15M MUD` (31) vs. Optimal `15M MUD` (31). Playing MUD for 31 matches the engine top choice, correctly retaining ANTV for subsequent board development.
- **Turn 9 (`AEINSTV` — Optimal | Clock: 7:27):** Played `M2 NATIVES` (75) vs. Optimal `M2 NATIVES` (75). Placing NATIVES for 75 points is fully optimal, maximizing score and clearing the AEINSTV rack efficiently.
- **Turn 10 (`DHIINYZ` — Small (1.3%, -12.2 eq)):** Played `F9 (T)IYIN` (10) vs. Optimal `10E HID` (21). Playing TIYIN for 10 is a small inaccuracy; HID offered superior board control and scoring output.
- **Turn 11 (`CDHIIWZ` — Medium (6.2%, +0.8 eq)):** Played `I3 ZI(N)` (26) vs. Optimal `15F DI(N)` (4). Dropping ZIN for 26 is a medium error in the pre-endgame phase where defensive tile retention and accurate tracking outweigh immediate scoring.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>15F DI(N)</code> (4) | Rack: <code>CDHIIWZ</code></summary>

  ![Turn 11 Board: 15F DI(N)](../boards/turn-11-15F-DIN.svg)

  </details>

- **Turn 12 (`CDHIIOW` — Optimal):** Played `C12 WICH` (35) vs. Optimal `C12 WICH` (35). Playing WICH for 35 matches the optimal endgame line and correctly transitions into the final two tiles.
- **Turn 13 (`DIO` — Small (+4 pts)):** Played `15F DI(N)O` (5) vs. Optimal `B12 OD` (14). Exiting with DINO for 5 is a small endgame inaccuracy that costs 4 spread points compared to the optimal OD placement.
