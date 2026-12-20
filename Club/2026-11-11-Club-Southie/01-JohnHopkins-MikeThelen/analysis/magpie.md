# Scrabble Game Analysis: John Hopkins vs. Mike Thelen

- **Final Score:** John Hopkins 393 – Mike Thelen 386
- **Lexicon:** `WOW24`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 3 | 6.2% | 3/2/4 | 5.60 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (81) | `ACEEMNT` | `E5 CEM(E)NTA` (44, lv `E`) | `7A CEMENTA` (77) | 10.2% | Large | 23:00 |
| 2 | MikeThelen | Early (71) | `EIIJOPT` | `D6 (D)O(W)IE` (17) | `I7 JOE` (29, lv `IIPT`) | 5.6% | Medium | 20:00 |
| 3 | MikeThelen | Early (65) | `BIJNPST` | `C10 BINT` (21, lv `JPS`) | `I3 JIBS` (30, lv `NPT`) | 1.1% | Small | 20:00 |
| 4 | MikeThelen | Early (54) | `AIJPRSV` | `1G JA(W)` (39, lv `IPRSV`) | `1G JA(W)` (39, lv `IPRSV`) | 0.0% | - | 18:00 |
| 5 | MikeThelen | Middle (46) | `AIIPRSV` | `12A VI(N)A` (22, lv `IPRS`) | `3E VIA` (12, lv `IPRS`) | 1.5% | Small | 16:00 |
| 6 | MikeThelen | Middle (40) | `?GIPRRS` | `K1 PRI(G)GeRS*` (0) | `7B PR(OM)` (9, lv `?GIRS`) | 18.1% | Large | 15:00 |
| 7 | MikeThelen | Middle (30) | `DEEEFIQ` | `3D FEE` (12, lv `DEIQ`) | `2K (R)EFED` (18, lv `EIQ`) | 2.2% | Small | - |
| 8 | MikeThelen | Middle (23) | `ADEIOQX` | `K10 AX` (47, lv `DEIOQ`) | `1K (P)OXED` (48, lv `AIQ`) | 6.6% | Medium | 11:00 |
| 9 | MikeThelen | Middle (17) | `DEIMOQT` | `A1 TEM(P)O` (27, lv `DIQ`) | `A1 TEM(P)O` (27, lv `DIQ`) | 0.0% | - | 9:00 |
| 10 | MikeThelen | Middle (9) | `DINOOQU` | `11B Q(I)` (22) | `(exch OOQU)` (0, lv `DIN`) | 16.9% | Large | 6:00 |
| 11 | MikeThelen | EarlyPE (5) | `DHINOOU` | `B1 OHI(A)` (30, lv `DNOU`) | `N1 (V)ODOU` (18, lv `HIN`) | 11.8% | Large | 3:53 |
| 12 | MikeThelen | Endgame (0) | `DEENOSU` | `O4 DONEES` (35, lv `U`) | `O4 DONEES` (35, lv `U`) | 0.0% | - | ⏱️ 0:30 |

---

## High-Level Summary

MikeThelen lost a narrow 393-386 decision to John Hopkins in WOW24. Accuracy suffered from multiple large and medium inaccuracies, notably a costly risky unchallenged phony on turn 6 and poor handling of the Q on turn 10. Time management deteriorated late, leading to heavy clock consumption and time trouble by the endgame.

## Key Mistake Patterns & Top Takeaways

1. Avoid launching speculative or high-risk phony plays like PRIGGERZ on boards where structural board control and tile preservation dictate tempo.
2. Manage awkward heavy-consonant or unplayable power-tile combinations by dumping dead weight via exchange rather than forcing low-scoring moves that strand letters like Q.
3. Monitor the clock more evenly across the midgame to prevent entering the endgame phase under critical time constraints.

## Clock & Time-Trouble Review

Clock management was steady early on, but heavy deliberation on turns 8 and 12 drained the pool. Time trouble arrived by turn 12 with only 30 seconds remaining, forcing rushed calculation in the endgame.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ACEEMNT` — Large (10.2%, -24.8 eq) | Clock: 23:00):** Played `E5 CEM(E)NTA` (44) vs. Optimal `7A CEMENTA` (77). Playing CEMENTA through E5 instead of the top-line CEMENTA at 7A surrendered 33 points and critical board position in the opening exchange.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>7A CEMENTA</code> (77) | Rack: <code>ACEEMNT</code></summary>

  ![Turn 1 Board: 7A CEMENTA](../boards/turn-01-7A-CEMENTA.svg)

  </details>

- **Turn 2 (`EIIJOPT` — Medium (5.6%) | Clock: 20:00):** Played `D6 (D)O(W)IE` (17) vs. Optimal `I7 JOE` (29). The play DOWIE scored 17 points, missing the cleaner scoring line of JOE at 29 points while retaining better distribution.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>I7 JOE</code> (29) | Rack: <code>EIIJOPT</code></summary>

  ![Turn 2 Board: I7 JOE](../boards/turn-02-I7-JOE.svg)

  </details>

- **Turn 3 (`BIJNPST` — Small (1.1%, -1.6 eq) | Clock: 20:00):** Played `C10 BINT` (21) vs. Optimal `I3 JIBS` (30). Dropping BINT at C10 for 21 points was a small inaccuracy compared to accessing better scoring lanes with JIBS.
- **Turn 4 (`AIJPRSV` — Optimal | Clock: 18:00):** Played `1G JA(W)` (39) vs. Optimal `1G JA(W)` (39). JAW at 1G was an optimal execution, maximizing score while managing the awkward IPRSV leave.
- **Turn 5 (`AIIPRSV` — Small (1.5%, -3.6 eq) | Clock: 16:00):** Played `12A VI(N)A` (22) vs. Optimal `3E VIA` (12). VINA at 12A secured 22 points, a slight sub-optimal choice relative to leaner alternatives but acceptable for scoring tempo.
- **Turn 6 (`?GIPRRS` — Large (18.1%) | Clock: 15:00):** Played `K1 PRI(G)GeRS*` (0) vs. Optimal `7B PR(OM)` (9). Playing PRI(G)GeRS* resulted in an unchallenged phony staying on the board for zero points, causing a massive win probability loss.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>7B PR(OM)</code> (9) | Rack: <code>?GIPRRS</code></summary>

  ![Turn 6 Board: 7B PR(OM)](../boards/turn-06-7B-PROM.svg)

  </details>

- **Turn 7 (`DEEEFIQ` — Small (2.2%, -2.4 eq)):** Played `3D FEE` (12) vs. Optimal `2K (R)EFED` (18). FEE at 3D yielded 12 points, conceding slight equity compared to the REFED line at 2K.
- **Turn 8 (`ADEIOQX` — Medium (6.6%, -16.8 eq) | Clock: 11:00):** Played `K10 AX` (47) vs. Optimal `1K (P)OXED` (48). AX at K10 scored 47 points, though POXED at 1K offered superior leave management and board equity.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>1K (P)OXED</code> (48) | Rack: <code>ADEIOQX</code></summary>

  ![Turn 8 Board: 1K (P)OXED](../boards/turn-08-1K-POXED.svg)

  </details>

- **Turn 9 (`DEIMOQT` — Optimal | Clock: 9:00):** Played `A1 TEM(P)O` (27) vs. Optimal `A1 TEM(P)O` (27). TEMPO at A1 matched the engine top choice precisely, executing an optimal score and leave.
- **Turn 10 (`DINOOQU` — Large (16.9%) | Clock: 6:00):** Played `11B Q(I)` (22) vs. Optimal `(exch OOQU)` (0). Retaining the unplayable Q with Q(I) at 11B instead of dumping dead weight via an exchange of OOQU was a major structural error.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>(exch OOQU)</code> (0) | Rack: <code>DINOOQU</code></summary>

  ![Turn 10 Board: (exch OOQU)](../boards/turn-10-exch-OOQU.svg)

  </details>

- **Turn 11 (`DHINOOU` — Large (11.8%, -9.1 eq) | Clock: 3:53):** Played `B1 OHI(A)` (30) vs. Optimal `N1 (V)ODOU` (18). OHIA at B1 scored 30 points in the pre-endgame phase, missing the defensive block at N1.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>N1 (V)ODOU</code> (18) | Rack: <code>DHINOOU</code></summary>

  ![Turn 11 Board: N1 (V)ODOU](../boards/turn-11-N1-VODOU.svg)

  </details>

- **Turn 12 (`DEENOSU` — Optimal | Clock: 0:30 (Time Trouble)):** Played `O4 DONEES` (35) vs. Optimal `O4 DONEES` (35). DONEES at O4 played out cleanly as the optimal endgame closure while operating under severe time trouble with 30 seconds remaining.
