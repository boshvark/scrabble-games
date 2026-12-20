# Scrabble Game Analysis: Mike Thelen vs. Wallace Schultz

- **Final Score:** Mike Thelen 434 – Wallace Schultz 421
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 5 | 4.3% | 1/4/2 | 4.20 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `AESSTUW` | `(exch UW)` (0, lv `AESST`) | `8G WAT` (12, lv `ESSU`) | 2.1% | Small | - |
| 2 | MikeThelen | Early (81) | `AELSSTU` | `9B SALUTES` (68) | `4F SU(B)LATES` (70) | 3.0% | Medium | - |
| 3 | MikeThelen | Early (68) | `BEEKLMU` | `8A LEK` (29) | `8A LEKE` (38, lv `BMU`) | 5.3% | Medium | - |
| 4 | MikeThelen | Early (63) | `?BEFLMU` | `K3 FL(A)MBEaU` (64) | `A1 BLaMEFU(L)` (101) | 19.6% | Large | 17:58 |
| 5 | MikeThelen | Middle (49) | `AEOORTT` | `4D TO(R)` (11) | `J5 (D)OAT` (20, lv `EORT`) | 6.9% | Medium | - |
| 6 | MikeThelen | Middle (44) | `AEHIORT` | `12H THIO(u)REA` (62) | `12H THIO(u)REA` (62) | 0.0% | - | 15:38 |
| 7 | MikeThelen | Middle (33) | `MNNORTV` | `H12 (T)ORN` (12) | `8J M(EL)TON` (24, lv `NRV`) | 12.2% | Large | 9:45 |
| 8 | MikeThelen | Middle (25) | `ADMNTUV` | `15M MUD` (31, lv `ANTV`) | `15M MUD` (31, lv `ANTV`) | 0.0% | - | 8:16 |
| 9 | MikeThelen | Middle (21) | `AEINSTV` | `M2 NATIVES` (75) | `M2 NATIVES` (75) | 0.0% | - | 7:27 |
| 10 | MikeThelen | Middle (13) | `DHIINYZ` | `F9 (T)IYIN` (10) | `N3 HID` (17, lv `INYZ`) | 6.3% | Medium | - |
| 11 | MikeThelen | EarlyPE (2) | `CDHIIWZ` | `I3 ZI(N)` (26, lv `CDHIW`) | `13B HI(D)` (14, lv `CDIWZ`) | 0.0% | - | - |
| 12 | MikeThelen | Endgame (0) | `CDHIIOW` | `C12 WICH` (35, lv `DIO`) | `C12 WICH` (35, lv `DIO`) | 0.0% | - | - |
| 13 | MikeThelen | Endgame (0) | `DIO` | `15F DI(N)O` (5) | `B12 OD` (14, lv `I`) | +4 pts | None | - |

---

## High-Level Summary

MikeThelen defeated Wallace Schultz 434-421 in a closely contested match under NWL23 rules. The performance featured a high mistake index of 4.2 with five optimal plays, four medium mistakes, and two large mistakes. Inaccuracies regarding rack management, bingo capitalization, and endgame tracking allowed the opponent to stay close until the final turn.

## Key Mistake Patterns & Top Takeaways

1. Prioritize flexible leave retention over immediate minor scoring; failing to capitalize on high-scoring bingo options on turns four and seven significantly degraded win probability.
2. Monitor tile distributions closely during the mid-game and pre-endgame to ensure power tiles and low-equity consonants are deployed efficiently.
3. Maintain disciplined tracking during the endgame to secure optimal point maximization and prevent unnecessary spread leakage.

## Clock & Time-Trouble Review

Clock usage was managed relatively well through the middle phase, with significant time expended on complex structural turns like turn seven. No time-trouble mistakes (<= 3:00 left) were recorded.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AESSTUW` — Small (2.1%, -4.9 eq)):** Played `(exch UW)` (0) vs. Optimal `8G WAT` (12). Exchanging UW on turn one discards the W prematurely and yields a minor win probability loss compared to playing WAT for 12 points while retaining ESSU.
- **Turn 2 (`AELSSTU` — Medium (3.0%, -8.2 eq)):** Played `9B SALUTES` (68) vs. Optimal `4F SU(B)LATES` (70). Playing 9B SALUTES for 68 points is a solid scoring play, though the engine preferred 4F SUBLATES for two more points and a slightly cleaner leave.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>4F SU(B)LATES</code> (70) | Rack: <code>AELSSTU</code></summary>

  ![Turn 2 Board: 4F SU(B)LATES](../boards/turn-02-4F-SUBLATES.svg)

  </details>

- **Turn 3 (`BEEKLMU` — Medium (5.3%)):** Played `8A LEK` (29) vs. Optimal `8A LEKE` (38). Dropping 8A LEK for 29 points misses the opportunity to extend with 8A LEKE for 38 points while preserving a better mix of vowels and consonants.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>8A LEKE</code> (38) | Rack: <code>BEEKLMU</code></summary>

  ![Turn 3 Board: 8A LEKE](../boards/turn-03-8A-LEKE.svg)

  </details>

- **Turn 4 (`?BEFLMU` — Large (19.6%) | Clock: 17:58):** Played `K3 FL(A)MBEaU` (64) vs. Optimal `A1 BLaMEFU(L)` (101). Playing K3 FLAMBEAU for 64 points is a major accuracy drop when A1 BLAMEFUL was available on the board for 101 points and a massive equity gain.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>A1 BLaMEFU(L)</code> (101) | Rack: <code>?BEFLMU</code></summary>

  ![Turn 4 Board: A1 BLaMEFU(L)](../boards/turn-04-A1-BLaMEFUL.svg)

  </details>

- **Turn 5 (`AEOORTT` — Medium (6.9%)):** Played `4D TO(R)` (11) vs. Optimal `J5 (D)OAT` (20). Opting for 4D TOR for 11 points surrenders board tempo compared to J5 DOAT for 20 points, resulting in a medium-sized win percentage drop.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>J5 (D)OAT</code> (20) | Rack: <code>AEOORTT</code></summary>

  ![Turn 5 Board: J5 (D)OAT](../boards/turn-05-J5-DOAT.svg)

  </details>

- **Turn 6 (`AEHIORT` — Optimal | Clock: 15:38):** Played `12H THIO(u)REA` (62) vs. Optimal `12H THIO(u)REA` (62). Executing 12H THIOUREA for 62 points is fully optimal, correctly balancing the score with tile dump efficiency in the mid-game.
- **Turn 7 (`MNNORTV` — Large (12.2%) | Clock: 9:45):** Played `H12 (T)ORN` (12) vs. Optimal `8J M(EL)TON` (24). Dropping H12 TORN for 12 points is a large mistake that squanders the MNNORTV rack; 8J MELTON for 24 points was far superior.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>8J M(EL)TON</code> (24) | Rack: <code>MNNORTV</code></summary>

  ![Turn 7 Board: 8J M(EL)TON](../boards/turn-07-8J-MELTON.svg)

  </details>

- **Turn 8 (`ADMNTUV` — Optimal | Clock: 8:16):** Played `15M MUD` (31) vs. Optimal `15M MUD` (31). Playing 15M MUD for 31 points is the optimal move to balance the ADMNTUV rack while scoring efficiently in the corner.
- **Turn 9 (`AEINSTV` — Optimal | Clock: 7:27):** Played `M2 NATIVES` (75) vs. Optimal `M2 NATIVES` (75). Spelling M2 NATIVES for 75 points is an optimal, high-scoring continuation that seizes control of the board.
- **Turn 10 (`DHIINYZ` — Medium (6.3%)):** Played `F9 (T)IYIN` (10) vs. Optimal `N3 HID` (17). Playing F9 TIYIN for 10 points is a medium mistake that mishandle the DHIINYZ rack; N3 HID for 17 points was the preferred alternative.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>N3 HID</code> (17) | Rack: <code>DHIINYZ</code></summary>

  ![Turn 10 Board: N3 HID](../boards/turn-10-N3-HID.svg)

  </details>

- **Turn 11 (`CDHIIWZ` — Optimal):** Played `I3 ZI(N)` (26) vs. Optimal `13B HI(D)` (14). Dropping I3 ZIN for 26 points maintains winning equities effectively in the pre-endgame transition.
- **Turn 12 (`CDHIIOW` — Optimal):** Played `C12 WICH` (35) vs. Optimal `C12 WICH` (35). Playing C12 WICH for 35 points is the correct optimal endgame play to clear the remaining heavy tiles.
- **Turn 13 (`DIO` — Suboptimal (+4 pts, -4.0 eq)):** Played `15F DI(N)O` (5) vs. Optimal `B12 OD` (14). Finishing with 15F DINO for 5 points secures the win, though B12 OD for 14 points was technically optimal to maximize final spread.
