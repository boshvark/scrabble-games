# Scrabble Game Analysis: Mike Thelen vs. Barb Floyd

- **Final Score:** Mike Thelen 379 – Barb Floyd 371
- **Lexicon:** `CSW24`
- **Engine:** Macondo `v1.0.2-10-gdefa396b`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 4 | 6.7% | 5/2/3 | 5.00 | 1550 | 3 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| 1 | MikeThelen | Early (86) | `GILRTVV` | `8G VIRL` (14, lv `GTV`) | `(exch GLVV)` (0, lv `IRT`) | 2.3% | Small |
| 2 | MikeThelen | Early (79) | `BGLOOTV` | `K4 GLOB` (27, lv `OTV`) | `K5 GOB` (25, lv `LOTV`) | 0.0% | - |
| 3 | MikeThelen | Early (73) | `ILORTVX` | `L3 VIOL` (32, lv `RTX`) | `L3 VIOL` (32, lv `RTX`) | 0.0% | - |
| 4 | MikeThelen | Early (66) | `BOQRSTX` | `H7 Q(I)` (11, lv `BORSTX`) | `H7 Q(I)` (11, lv `BORSTX`) | 0.0% | - |
| 5 | MikeThelen | Early (63) | `?BORSTX` | `M4 (PRE)X` (21, lv `?BORST`) | `12D BOSTRyX` (87) | 14.8% | Large |
| 6 | MikeThelen | Early (61) | `?BHORST` | `12F BORScHT` (80) | `12D BROTHaS` (85) | 2.7% | Small |
| 7 | MikeThelen | Early (51) | `AEIIORU` | `11K EUOI` (20, lv `AIR`) | `11K EUOI` (20, lv `AIR`) | 0.0% | - |
| 8 | MikeThelen | Middle (43) | `AAAEIKR` | `10N KA` (32, lv `AAEIR`) | `F9 AKE(B)IA` (24, lv `AR`) | 2.5% | Small |
| 9 | MikeThelen | Middle (38) | `AAEEIIR` | `13B AERIE` (14, lv `AI`) | `I14 AI` (9, lv `AEEIR`) | 3.1% | Medium |
| 10 | MikeThelen | Middle (31) | `ADEEEIN` | `A7 AEDINE` (28, lv `E`) | `15F DE(T)AINEE` (60) | 11.0% | Large |
| 11 | MikeThelen | Middle (21) | `EEORTUU` | `14D UTE` (18, lv `EORU`) | `(exch EOUU)` (0, lv `ERT`) | 1.6% | Small |
| 12 | MikeThelen | Middle (16) | `ACEORUY` | `B6 CERO` (19, lv `AUY`) | `B4 COYER` (22, lv `AU`) | 3.8% | Medium |
| 13 | MikeThelen | Middle (8) | `AETUUYZ` | `5E YUZU` (44, lv `AET`) | `5E ZETA` (50, lv `UUY`) | 1.6% | Small |
| 14 | MikeThelen | PEG (1) | `AEEIITW` | `G3 WI(Z)` (19, lv `AEEIT`) | `G3 WA(Z)` (19, lv `EEIIT`) | 50.0% | Large |

---

## High-Level Summary

MikeThelen narrowly defeated BarbFloyd 379-371 in a game marked by heavy inaccuracies, logging a mistake index of 5.0 across ten sub-optimal plays, including three large errors. Missed bingo opportunities on turns 5 and 10 severely depressed win equity and allowed the opponent to stay competitive. Despite these significant conversion errors, accurate tile management in the pre-endgame preserved a razor-thin winning margin.

## Key Mistake Patterns & Top Takeaways

1. Prioritize finding available bingo extensions when holding a blank and high-probability letter combinations, such as missing the 87-point 12D BOSTRyX on turn 5.
2. Calculate scoring potential alongside leave management in the midgame to avoid dumping heavy point plays like 15F DE(T)AINEE on turn 10.
3. Monitor endgame letter tracking carefully to avoid costly tactical spelling slips, such as playing G3 WI(Z) instead of G3 WA(Z) on turn 14.

## Clock & Time-Trouble Review

No clock times were recorded for this match, so time-trouble correlation cannot be definitively assessed.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`GILRTVV` — Small (2.3%, -4.9 eq)):** Played `8G VIRL` (14) vs. Optimal `(exch GLVV)` (0). Playing 8G VIRL for 14 points retains a poor leave; exchanging (exch GLVV) was technically superior to purge duplicate vowels and consonants.
- **Turn 2 (`BGLOOTV` — Optimal):** Played `K4 GLOB` (27) vs. Optimal `K5 GOB` (25). K4 GLOB for 27 points is a sound development play, closely matching the equity of K5 GOB while improving the score.
- **Turn 3 (`ILORTVX` — Optimal):** Played `L3 VIOL` (32) vs. Optimal `L3 VIOL` (32). L3 VIOL perfectly ties the optimal move, balancing scoring with a reasonable RTX leave.
- **Turn 4 (`BOQRSTX` — Optimal):** Played `H7 Q(I)` (11) vs. Optimal `H7 Q(I)` (11). Dropping H7 Q(I) correctly manages the awkward Q without access to a U, holding onto BORSTX.
- **Turn 5 (`?BORSTX` — Large (14.8%, -34.3 eq)):** Played `M4 (PRE)X` (21) vs. Optimal `12D BOSTRyX` (87). Missing 12D BOSTRyX for 87 points is a massive conversion error; playing M4 (PRE)X for 21 points leaves a massive amount of equity on the board.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>12D BOSTRyX</code> (87) | Rack: <code>?BORSTX</code></summary>

  ![Turn 5 Board: 12D BOSTRyX](../boards/turn-05-12D-BOSTRyX.svg)

  </details>

- **Turn 6 (`?BHORST` — Small (2.7%, -6.7 eq)):** Played `12F BORScHT` (80) vs. Optimal `12D BROTHaS` (85). 12F BORScHT scores 80 points using the blank, closely trailing the optimal 12D BROTHaS while securing a strong board position.
- **Turn 7 (`AEIIORU` — Optimal):** Played `11K EUOI` (20) vs. Optimal `11K EUOI` (20). 11K EUOI matches the optimal line, dumping heavy vowels for 20 points while retaining an AIR leave.
- **Turn 8 (`AAAEIKR` — Small (2.5%, -5.5 eq)):** Played `10N KA` (32) vs. Optimal `F9 AKE(B)IA` (24). 10N KA scores 32 points, slightly out-scoring F9 AKE(B)IA while maintaining a functional AAEIR leave.
- **Turn 9 (`AAEEIIR` — Medium (3.1%, -3.4 eq)):** Played `13B AERIE` (14) vs. Optimal `I14 AI` (9). 13B AERIE scores 14 points, but I14 AI was preferred by the engine to preserve better rack synergy.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>I14 AI</code> (9) | Rack: <code>AAEEIIR</code></summary>

  ![Turn 9 Board: I14 AI](../boards/turn-09-I14-AI.svg)

  </details>

- **Turn 10 (`ADEEEIN` — Large (11.0%, -36.3 eq)):** Played `A7 AEDINE` (28) vs. Optimal `15F DE(T)AINEE` (60). Playing A7 AEDINE for 28 points misses the game-shaping bingo 15F DE(T)AINEE for 60 points, squandering a major win-probability spike.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>15F DE(T)AINEE</code> (60) | Rack: <code>ADEEEIN</code></summary>

  ![Turn 10 Board: 15F DE(T)AINEE](../boards/turn-10-15F-DEAINEE.svg)

  </details>

- **Turn 11 (`EEORTUU` — Small (1.6%, -0.7 eq)):** Played `14D UTE` (18) vs. Optimal `(exch EOUU)` (0). 14D UTE scores 18 points, though exchanging (exch EOUU) was slightly preferred to clear stagnant vowel clutter.
- **Turn 12 (`ACEORUY` — Medium (3.8%, -13.2 eq)):** Played `B6 CERO` (19) vs. Optimal `B4 COYER` (22). B6 CERO scores 19 points, but B4 COYER was more optimal by capturing superior board geometry and higher equity.

  <details>
  <summary>Board on Turn 12 — Optimal: <code>B4 COYER</code> (22) | Rack: <code>ACEORUY</code></summary>

  ![Turn 12 Board: B4 COYER](../boards/turn-12-B4-COYER.svg)

  </details>

- **Turn 13 (`AETUUYZ` — Small (1.6%, +18.7 eq)):** Played `5E YUZU` (44) vs. Optimal `5E ZETA` (50). 5E YUZU scores 44 points and maintains a high win percentage, though 5E ZETA was slightly better on raw score and equity.
- **Turn 14 (`AEEIITW` — Large (50.0%)):** Played `G3 WI(Z)` (19) vs. Optimal `G3 WA(Z)` (19). G3 WI(Z) scores 19 points in the pre-endgame phase, but G3 WA(Z) was the correct lexical choice to secure a higher average spread.

  <details>
  <summary>Board on Turn 14 — Optimal: <code>G3 WA(Z)</code> (19) | Rack: <code>AEEIITW</code></summary>

  ![Turn 14 Board: G3 WA(Z)](../boards/turn-14-G3-WA.svg)

  </details>

