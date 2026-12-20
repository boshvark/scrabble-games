# Scrabble Game Analysis: Lauren Fitch vs. Mike Thelen

- **Final Score:** Lauren Fitch 367 – Mike Thelen 511
- **Lexicon:** `WOW24`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 7 | 0.4% | 1/3/1 | 2.70 | 1833 | 3 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (79) | `ABCINNS` | `C7 C(A)NNABIS` (82) | `C7 C(A)NNABIS` (82) | 0.0% | - | - |
| 2 | MikeThelen | Early (66) | `BDIITUY` | `10F YID` (31, lv `BITU`) | `10F YID` (31, lv `BITU`) | 0.0% | - | - |
| 3 | MikeThelen | Early (62) | `ABEIOTU` | `A7 BOEU(F)` (30, lv `AIT`) | `A7 BOEU(F)` (30, lv `AIT`) | 0.0% | - | 19:00 |
| 4 | MikeThelen | Early (53) | `AAEIRST` | `12F ASTERIA` (76) | `12F ASTERIA` (76) | 0.0% | - | 18:00 |
| 5 | MikeThelen | Middle (43) | `EEILTUZ` | `J12 (R)EZ` (32, lv `EILTU`) | `14B I(S)TLE` (36, lv `EUZ`) | 3.6% | Medium | 16:00 |
| 6 | MikeThelen | Middle (34) | `EILOPTU` | `K3 U(n)POLITE` (68) | `K3 U(n)POLITE` (68) | 0.0% | - | 15:00 |
| 7 | MikeThelen | Middle (24) | `OORSTWW` | `M9 WORST` (32, lv `OW`) | `7E WOW` (39, lv `ORST`) | 0.0% | - | 12:00 |
| 8 | MikeThelen | Middle (17) | `EGIOSWX` | `7E GOX` (51, lv `EISW`) | `14A WI(S)` (34, lv `EGOSX`) | 0.1% | Medium | - |
| 9 | MikeThelen | Middle (12) | `AAEEISW` | `N9 EWE` (34, lv `AAIS`) | `14A AI(S)` (28, lv `AEESW`) | 0.1% | Large | - |
| 10 | MikeThelen | EarlyPE (5) | `AADHIIS` | `O7 HID` (28, lv `AAIS`) | `O11 DASHI` (34, lv `AI`) | +8 pts | Medium | - |
| 11 | MikeThelen | Endgame (0) | `AAIMSTY` | `N14 MA` (19) | `N14 YA` (23) | +1 pts | Small | - |
| 12 | MikeThelen | Endgame (0) | `AISTY` | `D10 A(N)Y` (28) | `D10 A(N)Y` (28) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Lauren Fitch 511-367 in WOW24. The player achieved an estimated ELO of 1833 with 7 optimal moves out of 12 turns. However, the game featured several inaccuracies, including three medium mistakes and one large mistake that degraded equity and spread.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal leave selection over raw scoring when transitioning into the midgame, as seen in turn 5 where settling for REZ cost significant equity compared to ISTLE.
2. Maintain strict tile tracking and endgame arithmetic in the pre-endgame phase to avoid giving up unnecessary spread, illustrated by the large equity drop on turn 9.
3. Pay attention to board geometry and defense in the middle game, ensuring that plays like GOX on turn 8 do not concede optimal defensive lines.

## Clock & Time-Trouble Review

Clock management was generally steady, with the player using 60 to 180 seconds per turn and retaining 12:00 remaining by turn 7. No time-trouble flags were triggered during the recorded turns.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ABCINNS` — Optimal):** Played `C7 C(A)NNABIS` (82) vs. Optimal `C7 C(A)NNABIS` (82). Played C7 CANNABIS for 82 points, finding the optimal opening-adjacent play with an empty leave and maximizing immediate scoring.
- **Turn 2 (`BDIITUY` — Optimal):** Played `10F YID` (31) vs. Optimal `10F YID` (31). Played 10F YID for 31 points, securing an optimal continuation while retaining a flexible BITU leave.
- **Turn 3 (`ABEIOTU` — Optimal | Clock: 19:00):** Played `A7 BOEU(F)` (30) vs. Optimal `A7 BOEU(F)` (30). Played A7 BOEUF for 30 points with 19:00 remaining on the clock, executing the top-ranked line with an AIT leave.
- **Turn 4 (`AAEIRST` — Optimal | Clock: 18:00):** Played `12F ASTERIA` (76) vs. Optimal `12F ASTERIA` (76). Played 12F ASTERIA for 76 points after 60 seconds of thought, executing the top bingo option cleanly.
- **Turn 5 (`EEILTUZ` — Medium (3.6%, -10.6 eq) | Clock: 16:00):** Played `J12 (R)EZ` (32) vs. Optimal `14B I(S)TLE` (36). Played J12 REZ for 32 points after 120 seconds, committing a medium mistake by missing 14B ISTLE for 36 points and a superior EUZ leave.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>14B I(S)TLE</code> (36) | Rack: <code>EEILTUZ</code></summary>

  ![Turn 5 Board: 14B I(S)TLE](../boards/turn-05-14B-ISTLE.svg)

  </details>

- **Turn 6 (`EILOPTU` — Optimal | Clock: 15:00):** Played `K3 U(n)POLITE` (68) vs. Optimal `K3 U(n)POLITE` (68). Played K3 UNPOLITE for 68 points after 60 seconds, converting the optimal bingo to capitalize on the board.
- **Turn 7 (`OORSTWW` — Optimal | Clock: 12:00):** Played `M9 WORST` (32) vs. Optimal `7E WOW` (39). Played M9 WORST for 32 points after spending 180 seconds, narrowly missing the optimal 7E WOW line but retaining a playable OW leave.
- **Turn 8 (`EGIOSWX` — Medium (0.1%, -19.8 eq)):** Played `7E GOX` (51) vs. Optimal `14A WI(S)` (34). Played 7E GOX for 51 points, registering a medium mistake that lost equity compared to defensive options like 14A WIS.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>14A WI(S)</code> (34) | Rack: <code>EGIOSWX</code></summary>

  ![Turn 8 Board: 14A WI(S)](../boards/turn-08-14A-WIS.svg)

  </details>

- **Turn 9 (`AAEEISW` — Large (0.1%, -32.4 eq)):** Played `N9 EWE` (34) vs. Optimal `14A AI(S)` (28). Played N9 EWE for 34 points, a large mistake that sacrificed equity relative to 14A AIS.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>14A AI(S)</code> (28) | Rack: <code>AAEEISW</code></summary>

  ![Turn 9 Board: 14A AI(S)](../boards/turn-09-14A-AIS.svg)

  </details>

- **Turn 10 (`AADHIIS` — Medium (+8 pts, -8.3 eq)):** Played `O7 HID` (28) vs. Optimal `O11 DASHI` (34). Played O7 HID for 28 points, constituting a medium mistake that missed the optimal O11 DASHI for 34 points.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>O11 DASHI</code> (34) | Rack: <code>AADHIIS</code></summary>

  ![Turn 10 Board: O11 DASHI](../boards/turn-10-O11-DASHI.svg)

  </details>

- **Turn 11 (`AAIMSTY` — Small (+1 pts)):** Played `N14 MA` (19) vs. Optimal `N14 YA` (23). Played N14 MA for 19 points in the endgame, a small mistake that slightly underperformed the optimal N14 YA continuation.
- **Turn 12 (`AISTY` — Optimal):** Played `D10 A(N)Y` (28) vs. Optimal `D10 A(N)Y` (28). Played D10 ANY for 28 points, executing the optimal endgame line to close out the match.
