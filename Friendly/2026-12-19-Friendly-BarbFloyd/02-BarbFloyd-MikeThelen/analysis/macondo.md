# Scrabble Game Analysis: Barb Floyd vs. Mike Thelen

- **Final Score:** Barb Floyd 338 – Mike Thelen 510
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v1.0.2-10-gdefa396b`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 4 | 2.6% | 6/2/1 | 3.20 | 1762 | 3 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| 1 | MikeThelen | Early (81) | `CIINUUV` | `F3 UNICU(M)` (16, lv `IV`) | `F6 CU(M)IN` (17, lv `IUV`) | 0.3% | Small |
| 2 | MikeThelen | Early (69) | `?EFIIVV` | `D2 VIV(E)` (20, lv `?EFI`) | `D8 (R)EVIVIFy` (82) | 14.3% | Large |
| 3 | MikeThelen | Early (65) | `?AEFILN` | `4H FINALEs` (89) | `4H FEALINg` (89) | 2.3% | Small |
| 4 | MikeThelen | Early (56) | `AAEOOOU` | `2J (Z)OAEA` (28, lv `OOU`) | `2J (Z)OOEA` (28, lv `AOU`) | 4.1% | Medium |
| 5 | MikeThelen | Early (50) | `DILLOOU` | `H1 LOO(FA)` (24, lv `DILU`) | `H1 LOO(FA)` (24, lv `DILU`) | 0.0% | - |
| 6 | MikeThelen | Middle (43) | `DIILORU` | `11D U(T)ILIDOR` (68) | `11D U(T)ILIDOR` (68) | 0.0% | - |
| 7 | MikeThelen | Middle (34) | `AAGPTTX` | `D10 T(U)X` (26, lv `AAGPT`) | `10H GAP` (28, lv `ATTX`) | 3.9% | Medium |
| 8 | MikeThelen | Middle (28) | `AAGJPTY` | `10J JAG` (54, lv `APTY`) | `10J JAGA` (55, lv `PTY`) | 1.0% | Small |
| 9 | MikeThelen | Middle (21) | `AOOPTWY` | `M10 AW(R)Y` (32, lv `OOPT`) | `N12 YOOP` (26, lv `ATW`) | 0.8% | Small |
| 10 | MikeThelen | Middle (13) | `AIOOPST` | `K1 P(O)T(A)S(H)` (42, lv `AIOO`) | `C12 OOP` (19, lv `AIST`) | 1.7% | Small |
| 11 | MikeThelen | EarlyPE (7) | `AFGIOOY` | `14B GOOFY` (60, lv `AI`) | `14B GOOFY` (60, lv `AI`) | 0.0% | - |
| 12 | MikeThelen | Endgame (0) | `?AEEEIK` | `3M KAE` (33) | `3M KAE` (33) | 0.0% | - |
| 13 | MikeThelen | Endgame (0) | `?EEI` | `7L EIdE` (10) | `13K aI(Y)EE` (12) | +2 pts | Small |

---

## High-Level Summary

Mike Thelen defeated Barb Floyd 510 to 338 with an estimated ELO of 1762 and a mistake index of 3.20. The game featured one large and two medium errors, though solid mid-game conversion secured a comfortable win. Precision dropped on rack management choices during the early and middle phases.

## Key Mistake Patterns & Top Takeaways

1. Retain power tiles for high-scoring windows rather than dumping them for low scores; missing REVIVIFY cost a major equity swing.
2. Balance vowel-heavy racks such as AAEOOOU carefully to avoid dead sequences and loss of board tempo.
3. Utilize endgame permutations accurately to maximize out-scores on the final turns.

## Clock & Time-Trouble Review

No clock times were recorded for this game, so time-trouble penalties cannot be evaluated.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`CIINUUV` — Small (0.3%, -0.7 eq)):** Played `F3 UNICU(M)` (16) vs. Optimal `F6 CU(M)IN` (17). Played F3 UNICUM for 16 points, missing the marginally superior F6 CUMIN leave.
- **Turn 2 (`?EFIIVV` — Large (14.3%, -32.1 eq)):** Played `D2 VIV(E)` (20) vs. Optimal `D8 (R)EVIVIFy` (82). Played D2 VIVE for 20 points, missing the massive parallel bingo REVIVIFY for 82 points and suffering a large equity drop.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>D8 (R)EVIVIFy</code> (82) | Rack: <code>?EFIIVV</code></summary>

  ![Turn 2 Board: D8 (R)EVIVIFy](../boards/turn-02-D8-REVIVIFy.svg)

  </details>

- **Turn 3 (`?AEFILN` — Small (2.3%, -4.2 eq)):** Played `4H FINALEs` (89) vs. Optimal `4H FEALINg` (89). Played 4H FINALES for 89 points, keeping pace with the optimal anagram FEALING.
- **Turn 4 (`AAEOOOU` — Medium (4.1%, -8.8 eq)):** Played `2J (Z)OAEA` (28) vs. Optimal `2J (Z)OOEA` (28). Played 2J ZOAEA for 28 points, making a medium error by leaving OOU instead of AOU.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>2J (Z)OOEA</code> (28) | Rack: <code>AAEOOOU</code></summary>

  ![Turn 4 Board: 2J (Z)OOEA](../boards/turn-04-2J-ZOOEA.svg)

  </details>

- **Turn 5 (`DILLOOU` — Optimal):** Played `H1 LOO(FA)` (24) vs. Optimal `H1 LOO(FA)` (24). Played H1 LOOFA for 24 points, matching the optimal conversion for this rack.
- **Turn 6 (`DIILORU` — Optimal):** Played `11D U(T)ILIDOR` (68) vs. Optimal `11D U(T)ILIDOR` (68). Played 11D UTILIDOR for 68 points, executing the optimal board hit to clear the rack.
- **Turn 7 (`AAGPTTX` — Medium (3.9%, -7.6 eq)):** Played `D10 T(U)X` (26) vs. Optimal `10H GAP` (28). Played D10 TUX for 26 points, committing a medium mistake when 10H GAP offered a cleaner continuation.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>10H GAP</code> (28) | Rack: <code>AAGPTTX</code></summary>

  ![Turn 7 Board: 10H GAP](../boards/turn-07-10H-GAP.svg)

  </details>

- **Turn 8 (`AAGJPTY` — Small (1.0%, -1.4 eq)):** Played `10J JAG` (54) vs. Optimal `10J JAGA` (55). Played 10J JAG for 54 points, narrowly trailing the optimal JAGA extension.
- **Turn 9 (`AOOPTWY` — Small (0.8%, -0.2 eq)):** Played `M10 AW(R)Y` (32) vs. Optimal `N12 YOOP` (26). Played M10 AWRY for 32 points, securing steady middle-board points.
- **Turn 10 (`AIOOPST` — Small (1.7%, -22.5 eq)):** Played `K1 P(O)T(A)S(H)` (42) vs. Optimal `C12 OOP` (19). Played K1 POTASH for 42 points, retaining control of the scoring lanes.
- **Turn 11 (`AFGIOOY` — Optimal):** Played `14B GOOFY` (60) vs. Optimal `14B GOOFY` (60). Played 14B GOOFY for 60 points, hitting the optimal top-scoring move to lock up the win.
- **Turn 12 (`?AEEEIK` — Optimal):** Played `3M KAE` (33) vs. Optimal `3M KAE` (33). Played 3M KAE for 33 points, executing the correct opening endgame play.
- **Turn 13 (`?EEI` — Small (+2 pts)):** Played `7L EIdE` (10) vs. Optimal `13K aI(Y)EE` (12). Played 7L EIDE for 10 points, losing 2 spread points by missing the optimal endgame out.
