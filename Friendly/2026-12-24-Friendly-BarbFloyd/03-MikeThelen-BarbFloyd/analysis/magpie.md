# Scrabble Game Analysis: Mike Thelen vs. Barb Floyd

- **Final Score:** Mike Thelen 379 – Barb Floyd 371
- **Lexicon:** `CSW24`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 3 | 8.0% | 3/5/3 | 6.10 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| 1 | MikeThelen | Early (86) | `GILRTVV` | `8G VIRL` (14) | `(exch GLVV)` (0, lv `IRT`) | 2.3% | Small |
| 2 | MikeThelen | Early (79) | `BGLOOTV` | `K4 GLOB` (27, lv `OTV`) | `K4 GLOB` (27, lv `OTV`) | 0.0% | - |
| 3 | MikeThelen | Early (73) | `ILORTVX` | `L3 VIOL` (32, lv `RTX`) | `L3 VIOL` (32, lv `RTX`) | 0.0% | - |
| 4 | MikeThelen | Early (66) | `BOQRSTX` | `H7 Q(I)` (11, lv `BORSTX`) | `H7 B(I)RO` (12, lv `QSTX`) | 1.0% | Small |
| 5 | MikeThelen | Early (63) | `?BORSTX` | `M4 (PRE)X` (21, lv `?BORST`) | `12D BOSTRyX` (87) | 16.5% | Large |
| 6 | MikeThelen | Early (61) | `?BHORST` | `12F BORScHT` (80) | `12D BROTHaS` (85) | 5.2% | Medium |
| 7 | MikeThelen | Early (51) | `AEIIORU` | `11K EUOI` (20, lv `AIR`) | `11K EUOI` (20, lv `AIR`) | 0.0% | - |
| 8 | MikeThelen | Middle (43) | `AAAEIKR` | `10N KA` (32, lv `AAEIR`) | `F9 AKE(B)IA` (24, lv `AR`) | 3.4% | Medium |
| 9 | MikeThelen | Middle (38) | `AAEEIIR` | `13B AERIE` (14) | `15H (T)AIRA` (6, lv `EEI`) | 3.6% | Medium |
| 10 | MikeThelen | Middle (31) | `ADEEEIN` | `A7 AEDINE` (28, lv `E`) | `15F DE(T)AINEE` (60) | 15.8% | Large |
| 11 | MikeThelen | Middle (21) | `EEORTUU` | `14D UTE` (18) | `14H (F)EU` (8, lv `EORTU`) | 6.3% | Medium |
| 12 | MikeThelen | Middle (16) | `ACEORUY` | `B6 CERO` (19, lv `AUY`) | `B5 OCREA` (20, lv `UY`) | 5.0% | Medium |
| 13 | MikeThelen | Middle (8) | `AETUUYZ` | `5E YUZU` (44) | `14N YU` (20, lv `AETUZ`) | 2.6% | Small |
| 14 | MikeThelen | PEG (1) | `AEEIITW` | `G3 WI(Z)` (19, lv `AEEIT`) | `3F TWI(G)` (12, lv `AEEI`) | 50.0% | Large |

---

## High-Level Summary

MikeThelen secured a narrow 379-371 victory in CSW24 against Barb Floyd, but did so with significant structural inaccuracies. Engine metrics reflect a high mistake index of 6.1 with multiple medium and large errors, indicating sub-optimal board management and missed high-scoring opportunities. The game turned on several conversion failures where superior board finds and bingo opportunities were bypassed for lower-yielding plays.

## Key Mistake Patterns & Top Takeaways

1. Prioritize clearing high-probability bingo racks; failing to capitalize on setups like BOSTRyX on turn 5 squandered massive equity.
2. Maintain discipline with tracking power tiles and board access rather than dumping vital letters onto low-scoring defensive spots.
3. Pay strict attention to endgame board geometry and defensive blockages to avoid catastrophic win-probability swings in the pre-endgame.

## Clock & Time-Trouble Review

No clock times were recorded in the game data, so time management efficiency cannot be explicitly evaluated against standard time trouble thresholds.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`GILRTVV` — Small (2.3%)):** Played `8G VIRL` (14) vs. Optimal `(exch GLVV)` (0). On turn 1, playing 8G VIRL for 14 points was a small mistake compared to exchanging (exch GLVV) to balance the heavy consonant-vowel distribution.
- **Turn 2 (`BGLOOTV` — Optimal):** Played `K4 GLOB` (27) vs. Optimal `K4 GLOB` (27). On turn 2, K4 GLOB for 27 points was an optimal continuation, maintaining a clean OTV leave while developing nicely.
- **Turn 3 (`ILORTVX` — Optimal):** Played `L3 VIOL` (32) vs. Optimal `L3 VIOL` (32). On turn 3, L3 VIOL for 32 points correctly secured the optimal play, leaving a flexible RTX combination.
- **Turn 4 (`BOQRSTX` — Small (1.0%, -2.3 eq)):** Played `H7 Q(I)` (11) vs. Optimal `H7 B(I)RO` (12). On turn 4, playing H7 Q(I) for 11 points was a small inaccuracy, whereas H7 B(I)RO offered superior board connectivity and tile retention.
- **Turn 5 (`?BORSTX` — Large (16.5%, -37.8 eq)):** Played `M4 (PRE)X` (21) vs. Optimal `12D BOSTRyX` (87). On turn 5, M4 (PRE)X for 21 points was a large mistake, completely missing the available 12D BOSTRyX bingo worth 87 points.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>12D BOSTRyX</code> (87) | Rack: <code>?BORSTX</code></summary>

  ![Turn 5 Board: 12D BOSTRyX](../boards/turn-05-12D-BOSTRyX.svg)

  </details>

- **Turn 6 (`?BHORST` — Medium (5.2%)):** Played `12F BORScHT` (80) vs. Optimal `12D BROTHaS` (85). On turn 6, 12F BORScHT for 80 points represented a medium error by missing the cleaner 12D BROTHaS bingo for 85 points.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>12D BROTHaS</code> (85) | Rack: <code>?BHORST</code></summary>

  ![Turn 6 Board: 12D BROTHaS](../boards/turn-06-12D-BROTHaS.svg)

  </details>

- **Turn 7 (`AEIIORU` — Optimal):** Played `11K EUOI` (20) vs. Optimal `11K EUOI` (20). On turn 7, 11K EUOI for 20 points correctly executed the top-engine choice while holding a compact AIR leave.
- **Turn 8 (`AAAEIKR` — Medium (3.4%, -4.9 eq)):** Played `10N KA` (32) vs. Optimal `F9 AKE(B)IA` (24). On turn 8, 10N KA for 32 points was a medium mistake, drifting away from the positional control offered by F9 AKE(B)IA.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>F9 AKE(B)IA</code> (24) | Rack: <code>AAAEIKR</code></summary>

  ![Turn 8 Board: F9 AKE(B)IA](../boards/turn-08-F9-AKEBIA.svg)

  </details>

- **Turn 9 (`AAEEIIR` — Medium (3.6%)):** Played `13B AERIE` (14) vs. Optimal `15H (T)AIRA` (6). On turn 9, 13B AERIE for 14 points registered as a medium mistake when 15H (T)AIRA better preserved endgame flexibility.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>15H (T)AIRA</code> (6) | Rack: <code>AAEEIIR</code></summary>

  ![Turn 9 Board: 15H (T)AIRA](../boards/turn-09-15H-TAIRA.svg)

  </details>

- **Turn 10 (`ADEEEIN` — Large (15.8%, -44.9 eq)):** Played `A7 AEDINE` (28) vs. Optimal `15F DE(T)AINEE` (60). On turn 10, A7 AEDINE for 28 points incurred a large error by failing to spot the board-clearing 15F DE(T)AINEE bingo for 60 points.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>15F DE(T)AINEE</code> (60) | Rack: <code>ADEEEIN</code></summary>

  ![Turn 10 Board: 15F DE(T)AINEE](../boards/turn-10-15F-DETAINEE.svg)

  </details>

- **Turn 11 (`EEORTUU` — Medium (6.3%)):** Played `14D UTE` (18) vs. Optimal `14H (F)EU` (8). On turn 11, 14D UTE for 18 points was a medium mistake, straying from the defensive 14H (F)EU line.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>14H (F)EU</code> (8) | Rack: <code>EEORTUU</code></summary>

  ![Turn 11 Board: 14H (F)EU](../boards/turn-11-14H-FEU.svg)

  </details>

- **Turn 12 (`ACEORUY` — Medium (5.0%, -5.9 eq)):** Played `B6 CERO` (19) vs. Optimal `B5 OCREA` (20). On turn 12, B6 CERO for 19 points marked a medium error compared to playing B5 OCREA for 20 points and retaining a strong UY leave.

  <details>
  <summary>Board on Turn 12 — Optimal: <code>B5 OCREA</code> (20) | Rack: <code>ACEORUY</code></summary>

  ![Turn 12 Board: B5 OCREA](../boards/turn-12-B5-OCREA.svg)

  </details>

- **Turn 13 (`AETUUYZ` — Small (2.6%)):** Played `5E YUZU` (44) vs. Optimal `14N YU` (20). On turn 13, 5E YUZU for 44 points was a small inaccuracy relative to 14N YU which better protected winning chances in the tight spread.
- **Turn 14 (`AEEIITW` — Large (50.0%)):** Played `G3 WI(Z)` (19) vs. Optimal `3F TWI(G)` (12). On turn 14, G3 WI(Z) for 19 points was a large blunder that halved the win probability, whereas 3F TWI(G) maintained a secure 100 percent win rate.

  <details>
  <summary>Board on Turn 14 — Optimal: <code>3F TWI(G)</code> (12) | Rack: <code>AEEIITW</code></summary>

  ![Turn 14 Board: 3F TWI(G)](../boards/turn-14-3F-TWIG.svg)

  </details>

