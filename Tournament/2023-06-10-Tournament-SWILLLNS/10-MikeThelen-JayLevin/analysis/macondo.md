# Scrabble Game Analysis: Mike Thelen vs. Jay Levin

- **Final Score:** Mike Thelen 387 – Jay Levin 409
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 16 | 5 | 2.9% | 5/5/1 | 4.50 | 1612 | 1 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `EIINOTU` | `8F ETUI` (8, lv `INO`) | `(exch IOU)` (0, lv `EINT`) | 2.7% | Small | 24:15 |
| 2 | MikeThelen | Early (76) | `ADIMNOY` | `H1 MONY` (52, lv `ADI`) | `H1 MONY` (52, lv `ADI`) | 0.0% | - | - |
| 3 | MikeThelen | Early (70) | `ADIIKRV` | `7I KIR` (23, lv `ADIV`) | `7I KIVA` (27, lv `DIR`) | 3.8% | Medium | - |
| 4 | MikeThelen | Early (64) | `AADIRVV` | `9I DIVA` (20, lv `ARV`) | `K2 RAVI(ER)` (18, lv `ADV`) | 2.4% | Small | - |
| 5 | MikeThelen | Early (56) | `AAIRRSV` | `K3 RAV(ER)` (16, lv `AIRS`) | `10L VAR` (17, lv `AIRS`) | 0.9% | Small | 12:59 |
| 6 | MikeThelen | Early (51) | `AAFIRSW` | `K9 (V)AW` (18, lv `AFIRS`) | `K9 (V)AW` (18, lv `AFIRS`) | 0.0% | - | 11:09 |
| 7 | MikeThelen | Middle (46) | `AAEFIRS` | `J9 (I)F` (26) | `4K (A)FAR` (26, lv `AEIS`) | 6.5% | Medium | - |
| 8 | MikeThelen | Middle (38) | `AAEIRSS` | `H12 (H)AES` (21, lv `AIRS`) | `H12 (H)AES` (21, lv `AIRS`) | 0.0% | - | - |
| 9 | MikeThelen | Middle (31) | `AINPRSZ` | `N7 P(H)IZ` (38, lv `ANRS`) | `O12 SPAZ` (59, lv `INR`) | 4.7% | Medium | 6:31 |
| 10 | MikeThelen | Middle (24) | `AEINRSU` | `15A ANURESI(S)` (77) | `15A ANURESI(S)` (77) | 0.0% | - | 6:00 |
| 11 | MikeThelen | Middle (15) | `EEENPTU` | `M11 T(E)PEE` (14, lv `ENU`) | `L1 P(LI)E` (22, lv `EENTU`) | 4.3% | Medium | 4:48 |
| 12 | MikeThelen | EarlyPE (6) | `ENOOOQU` | `D11 QUE(ER)` (28, lv `NOOO`) | `4K (A)N` (10, lv `EOOOQU`) | 9.8% | Large | - |
| 13 | MikeThelen | Endgame (0) | `LNOOOST` | `4J L(A)T` (14) | `4J L(A)T` (14) | 0.0% | - | ⏱️ 1:31 |
| 14 | MikeThelen | Endgame (0) | `NOOOS` | `O5 NOO(N)` (8) | `F10 OS` (20) | +7 pts | Small | - |
| 15 | MikeThelen | Endgame (0) | `OS` | `1G O(MA)` (5) | `O1 OS` (14) | +12 pts | Medium | - |
| 16 | MikeThelen | Endgame (0) | `S` | `11D (Qi)S` (11) | `10J (FA)S` (12) | +1 pts | Small | ⏱️ 0:10 |

---

## High-Level Summary

MikeThelen lost a close match 387-409 to Jay Levin under NWL23 rules. The performance featured eleven total mistakes, including five medium errors and one large error, resulting in an estimated ELO of 1612. Key strategic setbacks involved suboptimal tile exchanges, awkward leave management, and endgame valuation inaccuracies.

## Key Mistake Patterns & Top Takeaways

1. Prioritize dynamic rack balance over immediate low-scoring plays, such as dumping vowels or handling power tiles like Q without adequate setup.
2. Maintain strict equity awareness in the pre-endgame phase; dumping awkward combinations like Q-tiles into poor board positions heavily erodes win probability.
3. Manage clock tempo effectively to avoid rushing complex endgame sequences under severe time pressure.

## Clock & Time-Trouble Review

The player entered time trouble near the endgame phase, dropping below the 3:00 threshold on turn 13 and finishing with only 10 seconds remaining on turn 16. Clock pressure contributed to sub-optimal precision during the critical closing turns.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EIINOTU` — Small (2.7%, -5.9 eq) | Clock: 24:15):** Played `8F ETUI` (8) vs. Optimal `(exch IOU)` (0). Turn 1: Played ETUI for 8 points while holding EIINOTU, missing the chance to exchange IOU and retain a superior EINT leave.
- **Turn 2 (`ADIMNOY` — Optimal):** Played `H1 MONY` (52) vs. Optimal `H1 MONY` (52). Turn 2: Found the optimal MONY play for 52 points, maintaining an efficient ADI leave.
- **Turn 3 (`ADIIKRV` — Medium (3.8%, -8.4 eq)):** Played `7I KIR` (23) vs. Optimal `7I KIVA` (27). Turn 3: Played KIR for 23 points, committing a medium mistake by bypassing KIVA for 27 points which offered a better DIR leave.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>7I KIVA</code> (27) | Rack: <code>ADIIKRV</code></summary>

  ![Turn 3 Board: 7I KIVA](../boards/turn-03-7I-KIVA.svg)

  </details>

- **Turn 4 (`AADIRVV` — Small (2.4%, -5.5 eq)):** Played `9I DIVA` (20) vs. Optimal `K2 RAVI(ER)` (18). Turn 4: Played DIVA for 20 points with AADIRVV, a small inaccuracy compared to setting up RAVIER.
- **Turn 5 (`AAIRRSV` — Small (0.9%, -2.3 eq) | Clock: 12:59):** Played `K3 RAV(ER)` (16) vs. Optimal `10L VAR` (17). Turn 5: Played RAVER for 16 points, a small inaccuracy compared to taking VAR on 10L to preserve a stronger AIRS leave.
- **Turn 6 (`AAFIRSW` — Optimal | Clock: 11:09):** Played `K9 (V)AW` (18) vs. Optimal `K9 (V)AW` (18). Turn 6: Executed the optimal VAW play for 18 points, keeping the AFIRS leave intact.
- **Turn 7 (`AAEFIRS` — Medium (6.5%)):** Played `J9 (I)F` (26) vs. Optimal `4K (A)FAR` (26). Turn 7: Played IF for 26 points, missing a medium-error opportunity to play AFAR for the same score with a superior AEIS leave.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>4K (A)FAR</code> (26) | Rack: <code>AAEFIRS</code></summary>

  ![Turn 7 Board: 4K (A)FAR](../boards/turn-07-4K-AFAR.svg)

  </details>

- **Turn 8 (`AAEIRSS` — Optimal):** Played `H12 (H)AES` (21) vs. Optimal `H12 (H)AES` (21). Turn 8: Played HAES for 21 points, matching the optimal move and retaining AIRS.
- **Turn 9 (`AINPRSZ` — Medium (4.7%, -8.9 eq) | Clock: 6:31):** Played `N7 P(H)IZ` (38) vs. Optimal `O12 SPAZ` (59). Turn 9: Played PHIZ for 38 points, a medium mistake that missed the higher-scoring SPAZ for 59 points.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>O12 SPAZ</code> (59) | Rack: <code>AINPRSZ</code></summary>

  ![Turn 9 Board: O12 SPAZ](../boards/turn-09-O12-SPAZ.svg)

  </details>

- **Turn 10 (`AEINRSU` — Optimal | Clock: 6:00):** Played `15A ANURESI(S)` (77) vs. Optimal `15A ANURESI(S)` (77). Turn 10: Played ANURESIS for 77 points, successfully converting the bingo.
- **Turn 11 (`EEENPTU` — Medium (4.3%, -6.2 eq) | Clock: 4:48):** Played `M11 T(E)PEE` (14) vs. Optimal `L1 P(LI)E` (22). Turn 11: Played TEPEE for 14 points, a medium error that sacrificed board equity compared to PLIE.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>L1 P(LI)E</code> (22) | Rack: <code>EEENPTU</code></summary>

  ![Turn 11 Board: L1 P(LI)E](../boards/turn-11-L1-PLIE.svg)

  </details>

- **Turn 12 (`ENOOOQU` — Large (9.8%, -8.5 eq)):** Played `D11 QUE(ER)` (28) vs. Optimal `4K (A)N` (10). Turn 12: Played QUEER for 28 points, representing a large mistake that severely damaged win equity with an awkward KNOOOQ rack.

  <details>
  <summary>Board on Turn 12 — Optimal: <code>4K (A)N</code> (10) | Rack: <code>ENOOOQU</code></summary>

  ![Turn 12 Board: 4K (A)N](../boards/turn-12-4K-AN.svg)

  </details>

- **Turn 13 (`LNOOOST` — Optimal | Clock: 1:31 (Time Trouble)):** Played `4J L(A)T` (14) vs. Optimal `4J L(A)T` (14). Turn 13: Executed the optimal LAT play for 14 points while managing the endgame rack under time pressure.
- **Turn 14 (`NOOOS` — Small (+7 pts)):** Played `O5 NOO(N)` (8) vs. Optimal `F10 OS` (20). Turn 14: Played NOON for 8 points, a small inaccuracy losing 7 spread points compared to OS.
- **Turn 15 (`OS` — Medium (+12 pts)):** Played `1G O(MA)` (5) vs. Optimal `O1 OS` (14). Turn 15: Played OMA for 5 points, a medium endgame error that cost 12 spread points against OS.

  <details>
  <summary>Board on Turn 15 — Optimal: <code>O1 OS</code> (14) | Rack: <code>OS</code></summary>

  ![Turn 15 Board: O1 OS](../boards/turn-15-O1-OS.svg)

  </details>

- **Turn 16 (`S` — Small (+1 pts) | Clock: 0:10 (Time Trouble)):** Played `11D (Qi)S` (11) vs. Optimal `10J (FA)S` (12). Turn 16: Played QIS for 11 points in deep time trouble, a small inaccuracy missing the optimal FAS placement.
