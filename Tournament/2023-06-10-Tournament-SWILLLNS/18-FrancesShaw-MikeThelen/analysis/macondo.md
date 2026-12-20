# Scrabble Game Analysis: Frances Shaw vs. Mike Thelen

- **Final Score:** Frances Shaw 328 – Mike Thelen 482
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 15 | 5 | 1.9% | 6/2/2 | 4.20 | 1650 | 3 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (83) | `?BCEIOR` | `9I aEROBIC` (66) | `J2 CORBIEs` (80) | 9.2% | Large | - |
| 2 | MikeThelen | Early (74) | `AGISTTU` | `G8 (J)UG` (12, lv `AISTT`) | `L7 AG(O)UTI` (18, lv `ST`) | 1.9% | Small | 18:50 |
| 3 | MikeThelen | Early (70) | `AEISTTW` | `K7 WA(R)TIEST` (72) | `K7 WA(R)TIEST` (72) | 0.0% | - | - |
| 4 | MikeThelen | Early (56) | `AADEFIN` | `12D FAD` (31, lv `AEIN`) | `12A FAENA` (34, lv `DI`) | 1.0% | Small | 14:49 |
| 5 | MikeThelen | Early (51) | `AAEINST` | `6E TAENIAS` (73) | `13G ENTA(S)IAS` (85) | 6.7% | Medium | 13:20 |
| 6 | MikeThelen | Middle (42) | `DIQTVYZ` | `5D TIZ` (39, lv `DQVY`) | `5D TIZ` (39, lv `DQVY`) | 0.0% | - | 11:09 |
| 7 | MikeThelen | Middle (36) | `DEHNQVY` | `I5 Q(I)` (11, lv `DEHNVY`) | `N12 VEND` (20, lv `HQY`) | 2.8% | Small | - |
| 8 | MikeThelen | Middle (32) | `ADEHNVY` | `2A YEH` (35, lv `ADNV`) | `13E NAVY` (23, lv `DEH`) | 3.2% | Medium | 7:58 |
| 9 | MikeThelen | Middle (28) | `ADLNORV` | `1A (O)RAD` (22, lv `LNOV`) | `1A (O)RAL` (20, lv `DNOV`) | 0.4% | Small | 6:01 |
| 10 | MikeThelen | Middle (23) | `?GLNOTV` | `N6 GO` (11, lv `?LNTV`) | `N6 GON(IF)` (19, lv `?LTV`) | 0.7% | Small | 5:02 |
| 11 | MikeThelen | Middle (18) | `?HLNTUV` | `13C NTH` (26, lv `?LUV`) | `13C NTH` (26, lv `?LUV`) | 0.0% | - | 4:43 |
| 12 | MikeThelen | Middle (11) | `?LNUUVV` | `(exch LVVUU)` (0) | `3G ULVa` (12, lv `NUV`) | 0.4% | Small | 3:45 |
| 13 | MikeThelen | Middle (10) | `?AEILNO` | `10C ALON(G)` (32, lv `?EI`) | `10C ALON(G)` (32, lv `?EI`) | 0.0% | - | ⏱️ 2:06 |
| 14 | MikeThelen | EarlyPE (2) | `?AEISVV` | `1I SAVVIE(R)` (17, lv `?`) | `C9 V(AR)` (10, lv `?AEISV`) | +53 pts | Large | - |
| 15 | MikeThelen | Endgame (0) | `?GT` | `7D TeG` (22) | `7D TeG` (22) | 0.0% | - | - |

---

## High-Level Summary

Mike Thelen defeated Frances Shaw 482 to 328 in a game featuring multiple high-cost inaccuracies. The engine detected two large mistakes, two medium mistakes, and six small mistakes, yielding an estimated Elo of 1650 and a mistake index of 4.2. Despite converting the win, the player missed critical defensive and scoring opportunities throughout the match.

## Key Mistake Patterns & Top Takeaways

1. Prioritize high-scoring board openings like CORBIES over superficial anagram plays when power tiles are available on the opening rack.
2. Manage power tiles carefully in the pre-endgame; dumping duplicate low-value consonants or heavy clusters via exchange is often superior to awkward high-risk extensions.
3. Monitor clock pressure entering the late middle game to avoid costly endgame translation errors caused by rushed tile tracking.

## Clock & Time-Trouble Review

Clock management deteriorated severely in the late game, with the player dropping into time trouble (under three minutes) by turn 13 and burning heavy time on turns 4 and 8. Rushing decisions in the pre-endgame directly contributed to inaccurate tile handling.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`?BCEIOR` — Large (9.2%, -22.6 eq)):** Played `9I aEROBIC` (66) vs. Optimal `J2 CORBIEs` (80). Played 9I aEROBIC for 66 points, missing the higher-scoring and board-opening J2 CORBIES which yielded superior equity.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>J2 CORBIEs</code> (80) | Rack: <code>?BCEIOR</code></summary>

  ![Turn 1 Board: J2 CORBIEs](../boards/turn-01-J2-CORBIEs.svg)

  </details>

- **Turn 2 (`AGISTTU` — Small (1.9%, -3.8 eq) | Clock: 18:50):** Played `G8 (J)UG` (12) vs. Optimal `L7 AG(O)UTI` (18). Dropped G8 (J)UG for 12 points, a minor inaccuracy compared to L7 AGOUTI which balanced the rack leave more effectively.
- **Turn 3 (`AEISTTW` — Optimal):** Played `K7 WA(R)TIEST` (72) vs. Optimal `K7 WA(R)TIEST` (72). Played K7 WATRIEST for 72 points, perfectly matching the optimal engine line to maintain total board control.
- **Turn 4 (`AADEFIN` — Small (1.0%, -1.8 eq) | Clock: 14:49):** Played `12D FAD` (31) vs. Optimal `12A FAENA` (34). Fell into a small inaccuracy by playing 12D FAD for 31 points instead of 12A FAENA, burning over four minutes of clock time.
- **Turn 5 (`AAEINST` — Medium (6.7%, -21.6 eq) | Clock: 13:20):** Played `6E TAENIAS` (73) vs. Optimal `13G ENTA(S)IAS` (85). Executed 6E TAENIAS for 73 points, missing the top-equity 13G ENTASIAS bingo that maximized score and positional dominance.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>13G ENTA(S)IAS</code> (85) | Rack: <code>AAEINST</code></summary>

  ![Turn 5 Board: 13G ENTA(S)IAS](../boards/turn-05-13G-ENTASIAS.svg)

  </details>

- **Turn 6 (`DIQTVYZ` — Optimal | Clock: 11:09):** Played `5D TIZ` (39) vs. Optimal `5D TIZ` (39). Played 5D TIZ for 39 points, correctly identifying the top engine candidate to handle the awkward Q-leave.
- **Turn 7 (`DEHNQVY` — Small (2.8%, -9.7 eq)):** Played `I5 Q(I)` (11) vs. Optimal `N12 VEND` (20). Dropped I5 QI for 11 points, a slight sub-optimal play compared to N12 VEND which better preserved spread.
- **Turn 8 (`ADEHNVY` — Medium (3.2%, -5.8 eq) | Clock: 7:58):** Played `2A YEH` (35) vs. Optimal `13E NAVY` (23). Played 2A YEH for 35 points after heavy clock consumption, missing the defensive and structural advantages of 13E NAVY.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>13E NAVY</code> (23) | Rack: <code>ADEHNVY</code></summary>

  ![Turn 8 Board: 13E NAVY](../boards/turn-08-13E-NAVY.svg)

  </details>

- **Turn 9 (`ADLNORV` — Small (0.4%, -1.1 eq) | Clock: 6:01):** Played `1A (O)RAD` (22) vs. Optimal `1A (O)RAL` (20). Selected 1A ORAD for 22 points, a small loss in equity compared to the slightly cleaner leave offered by 1A ORAL.
- **Turn 10 (`?GLNOTV` — Small (0.7%, -11.7 eq) | Clock: 5:02):** Played `N6 GO` (11) vs. Optimal `N6 GON(IF)` (19). Played N6 GO for 11 points, missing the extension GONIF which capitalized on the board geometry.
- **Turn 11 (`?HLNTUV` — Optimal | Clock: 4:43):** Played `13C NTH` (26) vs. Optimal `13C NTH` (26). Played 13C NTH for 26 points, matching the engine top choice to clear awkward consonants cleanly.
- **Turn 12 (`?LNUUVV` — Small (0.4%) | Clock: 3:45):** Played `(exch LVVUU)` (0) vs. Optimal `3G ULVa` (12). Exchanged LVVUU to dump heavy duplicate vowels and consonants, a reasonable defensive setup entering the late bag.
- **Turn 13 (`?AEILNO` — Optimal | Clock: 2:06 (Time Trouble)):** Played `10C ALON(G)` (32) vs. Optimal `10C ALON(G)` (32). Executed 10C ALONG for 32 points under active time trouble, matching the optimal play to secure the board.
- **Turn 14 (`?AEISVV` — Large (+53 pts, -52.6 eq)):** Played `1I SAVVIE(R)` (17) vs. Optimal `C9 V(AR)` (10). Committed a large pre-endgame error by playing 1I SAVVIER for 17 points, misevaluating the board state compared to C9 VAR.

  <details>
  <summary>Board on Turn 14 — Optimal: <code>C9 V(AR)</code> (10) | Rack: <code>?AEISVV</code></summary>

  ![Turn 14 Board: C9 V(AR)](../boards/turn-14-C9-VAR.svg)

  </details>

- **Turn 15 (`?GT` — Optimal):** Played `7D TeG` (22) vs. Optimal `7D TeG` (22). Closed out the match cleanly with 7D TeG for 22 points to empty the final rack.
