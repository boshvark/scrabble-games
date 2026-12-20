# Scrabble Game Analysis: Andy Hoang vs. Mike Thelen

- **Final Score:** Andy Hoang 391 – Mike Thelen 291
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 5 | 3.8% | 4/1/4 | 5.30 | 1512 | 0 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (81) | `DOOPRRV` | `9F PROD` (20, lv `ORV`) | `9F PROD` (20, lv `ORV`) | 0.0% | - | 22:32 |
| 2 | MikeThelen | Early (74) | `EHORSVV` | `11E HOVER` (31, lv `SV`) | `11E HOVER` (31, lv `SV`) | 0.0% | - | 21:32 |
| 3 | MikeThelen | Early (62) | `AAESTVZ` | `O8 ZETAS` (55, lv `AV`) | `O8 ZETAS` (55, lv `AV`) | 0.0% | - | 19:09 |
| 4 | MikeThelen | Early (54) | `AGIIMVY` | `12C GAMY` (32, lv `IIV`) | `12A VIGIA` (31, lv `MY`) | 1.2% | Small | - |
| 5 | MikeThelen | Middle (46) | `IIIIRTV` | `(exch VIIIIT)` (0) | `(exch IIIV)` (0, lv `IRT`) | 0.0% | - | - |
| 6 | MikeThelen | Middle (44) | `ABEEQRW` | `8K WARE(Z)` (18, lv `BEQ`) | `M7 BREW` (19, lv `AEQ`) | 1.3% | Small | 14:07 |
| 7 | MikeThelen | Middle (37) | `BEKNQRW` | `6L BREW` (16, lv `KNQ`) | `K5 BR(OW)N` (20, lv `EKQW`) | 1.7% | Small | - |
| 8 | MikeThelen | Middle (31) | `AIKNQTU` | `4J QUAINT` (42, lv `K`) | `4J QUAINT` (42, lv `K`) | 0.0% | - | 9:39 |
| 9 | MikeThelen | Middle (23) | `EFIKNTT` | `D6 TI(F)F` (10, lv `EKNT`) | `7C KIEF` (31, lv `NTT`) | 14.0% | Large | 6:41 |
| 10 | MikeThelen | Middle (17) | `DEKNNST` | `6F DENT` (16, lv `KNS`) | `F4 N(I)T` (5, lv `DEKNS`) | 0.3% | Small | 5:23 |
| 11 | MikeThelen | Middle (12) | `BKNNSTV` | `(exch BKVN)` (0) | `(exch BNNTV)` (0, lv `KS`) | 5.0% | Medium | - |
| 12 | MikeThelen | Middle (11) | `EILNSTT` | `H1 LISTE(N)` (21, lv `NT`) | `K3 T(UN)` (3, lv `EILNST`) | 7.2% | Large | 3:29 |
| 13 | MikeThelen | EarlyPE (5) | `CIIKNTV` | `2F KN(I)T` (20, lv `CIIV`) | `2E VIN(I)C` (14, lv `IKT`) | 18.4% | Large | - |
| 14 | MikeThelen | Endgame (0) | `BCEIIJV` | `E3 JE(E)` (10) | `10M J(ET)` (10) | +74 pts | Large | ⏱️ 0:47 |

---

## High-Level Summary

MikeThelen lost to Andy Hoang 391-291 in a game characterized by severe technical inaccuracies, resulting in an estimated ELO of 1512 and a high mistake index of 5.3. The player accumulated four large mistakes and one medium mistake, struggling significantly with tile tracking, pre-endgame leave management, and endgame precision. Despite maintaining adequate time on the clock for the majority of the match, execution faltered notably as the bag emptied.

## Key Mistake Patterns & Top Takeaways

1. Prioritize leaving flexible high-equity structures rather than dumping consonants blindly; failing to manage awkward consonant clusters like IIIITV or BKVN severely damages win probability.
2. Execute proper tile tracking and endgame math instead of dumping scoring tiles passively into dead areas when precise count-outs dictate holding specific defensive blocks.
3. Monitor pre-endgame transitions closely to avoid playing heavy scoring lines that ruin upcoming leaves when board geography restricts options.

## Clock & Time-Trouble Review

The player managed the clock reasonably well through the early and middle game, but burned 162 seconds on the final turn, ultimately entering time trouble with 0:47 remaining. No critical clock-related mistakes were explicitly linked to time pressure prior to the final endgame phase.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`DOOPRRV` — Optimal | Clock: 22:32):** Played `9F PROD` (20) vs. Optimal `9F PROD` (20). Played 9F PROD for 20 points leaving ORV, matching the optimal top-candidate move with zero equity loss.
- **Turn 2 (`EHORSVV` — Optimal | Clock: 21:32):** Played `11E HOVER` (31) vs. Optimal `11E HOVER` (31). Played 11E HOVER for 31 points leaving SV, correctly identifying the optimal play to maintain balanced board pressure.
- **Turn 3 (`AAESTVZ` — Optimal | Clock: 19:09):** Played `O8 ZETAS` (55) vs. Optimal `O8 ZETAS` (55). Played O8 ZETAS for 55 points leaving AV, executing the optimal scoring placement to capitalize on the Z tile.
- **Turn 4 (`AGIIMVY` — Small (1.2%, -3.2 eq)):** Played `12C GAMY` (32) vs. Optimal `12A VIGIA` (31). Played 12C GAMY for 32 points leaving IIV, incurring a small mistake of 1.19% win probability loss compared to 12A VIGIA.
- **Turn 5 (`IIIIRTV` — Optimal):** Played `(exch VIIIIT)` (0) vs. Optimal `(exch IIIV)` (0). Exchanged (exch IIIITV) for a leave of R, executing a sound multi-tile vowel dump that closely matched the optimal exchange.
- **Turn 6 (`ABEEQRW` — Small (1.3%, -2.6 eq) | Clock: 14:07):** Played `8K WARE(Z)` (18) vs. Optimal `M7 BREW` (19). Played 8K WARE(Z) for 18 points leaving BEQ, registering a small mistake of 1.3% win probability loss against M7 BREW.
- **Turn 7 (`BEKNQRW` — Small (1.7%, -3.7 eq)):** Played `6L BREW` (16) vs. Optimal `K5 BR(OW)N` (20). Played 6L BREW for 16 points leaving KNQ, making a small mistake that lost 1.69% win probability compared to K5 BR(OW)N.
- **Turn 8 (`AIKNQTU` — Optimal | Clock: 9:39):** Played `4J QUAINT` (42) vs. Optimal `4J QUAINT` (42). Played 4J QUAINT for 42 points leaving K, matching the optimal move cleanly with zero equity loss.
- **Turn 9 (`EFIKNTT` — Large (14.0%, -25.3 eq) | Clock: 6:41):** Played `D6 TI(F)F` (10) vs. Optimal `7C KIEF` (31). Played D6 TI(F)F for 10 points, committing a large mistake with a 14.03% win probability loss by failing to play 7C KIEF.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>7C KIEF</code> (31) | Rack: <code>EFIKNTT</code></summary>

  ![Turn 9 Board: 7C KIEF](../boards/turn-09-7C-KIEF.svg)

  </details>

- **Turn 10 (`DEKNNST` — Small (0.3%, +1.7 eq) | Clock: 5:23):** Played `6F DENT` (16) vs. Optimal `F4 N(I)T` (5). Played 6F DENT for 16 points leaving KNS, resulting in a minor 0.32% win probability drop versus the defensive F4 N(I)T line.
- **Turn 11 (`BKNNSTV` — Medium (5.0%)):** Played `(exch BKVN)` (0) vs. Optimal `(exch BNNTV)` (0). Exchanged (exch BKVN) leaving an awkward structure, resulting in a medium mistake with a 4.97% win probability loss.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>(exch BNNTV)</code> (0) | Rack: <code>BKNNSTV</code></summary>

  ![Turn 11 Board: (exch BNNTV)](../boards/turn-11-exch-BNNTV.svg)

  </details>

- **Turn 12 (`EILNSTT` — Large (7.2%, -10.9 eq) | Clock: 3:29):** Played `H1 LISTE(N)` (21) vs. Optimal `K3 T(UN)` (3). Played H1 LISTE(N) for 21 points, committing a large mistake that dropped win probability by 7.21% compared to K3 T(UN).

  <details>
  <summary>Board on Turn 12 — Optimal: <code>K3 T(UN)</code> (3) | Rack: <code>EILNSTT</code></summary>

  ![Turn 12 Board: K3 T(UN)](../boards/turn-12-K3-TUN.svg)

  </details>

- **Turn 13 (`CIIKNTV` — Large (18.4%, -16.0 eq)):** Played `2F KN(I)T` (20) vs. Optimal `2E VIN(I)C` (14). Played 2F KN(I)T for 20 points, executing a large mistake with an 18.4% win probability loss instead of 2E VIN(I)C.

  <details>
  <summary>Board on Turn 13 — Optimal: <code>2E VIN(I)C</code> (14) | Rack: <code>CIIKNTV</code></summary>

  ![Turn 13 Board: 2E VIN(I)C](../boards/turn-13-2E-VINIC.svg)

  </details>

- **Turn 14 (`BCEIIJV` — Large (+74 pts) | Clock: 0:47 (Time Trouble)):** Played `E3 JE(E)` (10) vs. Optimal `10M J(ET)` (10). Played E3 JE(E) for 10 points in the endgame under time trouble, incurring a large spread loss of 74 points.

  <details>
  <summary>Board on Turn 14 — Optimal: <code>10M J(ET)</code> (10) | Rack: <code>BCEIIJV</code></summary>

  ![Turn 14 Board: 10M J(ET)](../boards/turn-14-10M-JET.svg)

  </details>

