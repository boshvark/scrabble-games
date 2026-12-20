# Scrabble Game Analysis: Andy Hoang vs. Mike Thelen

- **Final Score:** Andy Hoang 391 – Mike Thelen 291
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 14 | 5 | 4.6% | 3/0/3 | 3.60 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (81) | `DOOPRRV` | `9F PROD` (20, lv `ORV`) | `9F PROD` (20, lv `ORV`) | 0.0% | - | 22:32 |
| 2 | MikeThelen | Early (74) | `EHORSVV` | `11E HOVER` (31, lv `SV`) | `11E HOVER` (31, lv `SV`) | 0.0% | - | 21:32 |
| 3 | MikeThelen | Early (62) | `AAESTVZ` | `O8 ZETAS` (55, lv `AV`) | `O8 ZETAS` (55, lv `AV`) | 0.0% | - | 19:09 |
| 4 | MikeThelen | Early (54) | `AGIIMVY` | `12C GAMY` (32, lv `IIV`) | `12A VIGIA` (31, lv `MY`) | 1.0% | Small | - |
| 5 | MikeThelen | Middle (46) | `IIIIRTV` | `(exch VIIIIT)` (0) | `(exch IIIIV)` (0, lv `RT`) | 0.0% | None | - |
| 6 | MikeThelen | Middle (44) | `ABEEQRW` | `8K WARE(Z)` (18, lv `BEQ`) | `M6 WEBER` (15, lv `AQ`) | 0.4% | None | 14:07 |
| 7 | MikeThelen | Middle (37) | `BEKNQRW` | `6L BREW` (16, lv `KNQ`) | `K5 BR(OW)N` (20, lv `EKQW`) | 1.7% | Small | - |
| 8 | MikeThelen | Middle (31) | `AIKNQTU` | `4J QUAINT` (42, lv `K`) | `4J QUAINT` (42, lv `K`) | 0.0% | - | 9:39 |
| 9 | MikeThelen | Middle (23) | `EFIKNTT` | `D6 TI(F)F` (10) | `7C KIEF` (31, lv `NTT`) | 14.6% | Large | 6:41 |
| 10 | MikeThelen | Middle (17) | `DEKNNST` | `6F DENT` (16, lv `KNS`) | `F3 KN(I)T` (10, lv `DENS`) | 2.3% | Small | 5:23 |
| 11 | MikeThelen | Middle (12) | `BKNNSTV` | `(exch BKVN)` (0) | `(exch BKNV)` (0, lv `NST`) | 0.0% | - | - |
| 12 | MikeThelen | Middle (11) | `EILNSTT` | `H1 LISTE(N)` (21) | `H4 IN(N)` (4, lv `ELSTT`) | 19.8% | Large | 3:29 |
| 13 | MikeThelen | EarlyPE (5) | `CIIKNTV` | `2F KN(I)T` (20) | `2G N(I)CK` (22, lv `IITV`) | 24.1% | Large | - |
| 14 | MikeThelen | Endgame (0) | `BCEIIJV` | `E3 JE(E)` (10, lv `BCIIV`) | `10M J(ET)` (10, lv `BCEIIV`) | +74 pts | None | ⏱️ 0:47 |

---

## High-Level Summary

Mike Thelen lost to Andy Hoang 391-291 with an engine-evaluated mistake index of 3.6, featuring three large mistakes and three small mistakes. The gameplay suffered from multiple suboptimal tile exchanges and inaccuracies during the pre-endgame phase that severely damaged win equity. Time management deteriorated toward the end, culminating in time trouble on turn 14.

## Key Mistake Patterns & Top Takeaways

1. Manage heavy consonant or vowel clusters by executing clean partial exchanges rather than holding dead weight into the middle game.
2. Monitor board geometry and scoring lanes closely during pre-endgame phases to avoid plays that open up high-value counters or forfeit optimal defensive board control.
3. Preserve clock reserves earlier in the match to prevent severe time trouble during critical endgame tile counting and pathing decisions.

## Clock & Time-Trouble Review

Clock usage was steady through the early and middle phases, with ample time remaining above 5 minutes until turn 12. Heavy clock consumption on turns 6, 8, and 14 drained the reserve, leading directly to time trouble with 47 seconds remaining on turn 14.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`DOOPRRV` — Optimal | Clock: 22:32):** Played `9F PROD` (20) vs. Optimal `9F PROD` (20). Turn 1: Played 9F PROD for 20 points, leaving ORV, perfectly matching the optimal engine move and maintaining correct vowel-consonant balance.
- **Turn 2 (`EHORSVV` — Optimal | Clock: 21:32):** Played `11E HOVER` (31) vs. Optimal `11E HOVER` (31). Turn 2: Played 11E HOVER for 31 points, leaving SV, finding the top engine line while shedding heavy duplicate vowels and consonants cleanly.
- **Turn 3 (`AAESTVZ` — Optimal | Clock: 19:09):** Played `O8 ZETAS` (55) vs. Optimal `O8 ZETAS` (55). Turn 3: Played O8 ZETAS for 55 points, leaving AV, securing the optimal high-scoring placement with the premium letter Z.
- **Turn 4 (`AGIIMVY` — Small (1.0%, -3.9 eq)):** Played `12C GAMY` (32) vs. Optimal `12A VIGIA` (31). Turn 4: Played 12C GAMY for 32 points, leaving IIV, marking a small mistake that lost 1.0% win equity compared to the preferred 12A VIGIA.
- **Turn 5 (`IIIIRTV` — Suboptimal (0.0%)):** Played `(exch VIIIIT)` (0) vs. Optimal `(exch IIIIV)` (0). Turn 5: Executed an exchange of VIIIIT for 0 points, leaving RT, which closely matched the optimal IIIIV exchange to clear quad-I stagnation.
- **Turn 6 (`ABEEQRW` — Suboptimal (0.4%, -2.5 eq) | Clock: 14:07):** Played `8K WARE(Z)` (18) vs. Optimal `M6 WEBER` (15). Turn 6: Played 8K WARE(Z) for 18 points, leaving BEQ, representing a minor inaccuracy (0.43% equity loss) compared to M6 WEBER.
- **Turn 7 (`BEKNQRW` — Small (1.7%, -4.0 eq)):** Played `6L BREW` (16) vs. Optimal `K5 BR(OW)N` (20). Turn 7: Played 6L BREW for 16 points, leaving KNQ, which incurred a small 1.7% win probability loss by missing the superior K5 BR(OW)N line.
- **Turn 8 (`AIKNQTU` — Optimal | Clock: 9:39):** Played `4J QUAINT` (42) vs. Optimal `4J QUAINT` (42). Turn 8: Played 4J QUAINT for 42 points, leaving K, successfully executing the optimal Q play and clearing the letter cleanly.
- **Turn 9 (`EFIKNTT` — Large (14.6%) | Clock: 6:41):** Played `D6 TI(F)F` (10) vs. Optimal `7C KIEF` (31). Turn 9: Played D6 TI(F)F for 10 points, committing a large mistake with a 14.6% win probability loss by passing up 7C KIEF.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>7C KIEF</code> (31) | Rack: <code>EFIKNTT</code></summary>

  ![Turn 9 Board: 7C KIEF](../boards/turn-09-7C-KIEF.svg)

  </details>

- **Turn 10 (`DEKNNST` — Small (2.3%, -1.4 eq) | Clock: 5:23):** Played `6F DENT` (16) vs. Optimal `F3 KN(I)T` (10). Turn 10: Played 6F DENT for 16 points, leaving Kns, resulting in a small 2.33% equity drop versus the defensive F3 KN(I)T line.
- **Turn 11 (`BKNNSTV` — Optimal):** Played `(exch BKVN)` (0) vs. Optimal `(exch BKNV)` (0). Turn 11: Executed an exchange of BKVN for 0 points, leaving NST, finding an optimal disposal of awkward consonants into a light bag.
- **Turn 12 (`EILNSTT` — Large (19.8%) | Clock: 3:29):** Played `H1 LISTE(N)` (21) vs. Optimal `H4 IN(N)` (4). Turn 12: Played H1 LISTE(N) for 21 points, committing a large mistake with a 19.76% win probability loss by failing to restrict scoring lanes via H4 IN(N).

  <details>
  <summary>Board on Turn 12 — Optimal: <code>H4 IN(N)</code> (4) | Rack: <code>EILNSTT</code></summary>

  ![Turn 12 Board: H4 IN(N)](../boards/turn-12-H4-INN.svg)

  </details>

- **Turn 13 (`CIIKNTV` — Large (24.1%)):** Played `2F KN(I)T` (20) vs. Optimal `2G N(I)CK` (22). Turn 13: Played 2F KN(I)T for 20 points, executing a large mistake that dropped win equity by 24.1% relative to the stronger 2G N(I)CK.

  <details>
  <summary>Board on Turn 13 — Optimal: <code>2G N(I)CK</code> (22) | Rack: <code>CIIKNTV</code></summary>

  ![Turn 13 Board: 2G N(I)CK](../boards/turn-13-2G-NICK.svg)

  </details>

- **Turn 14 (`BCEIIJV` — Suboptimal (+74 pts, -74.0 eq) | Clock: 0:47 (Time Trouble)):** Played `E3 JE(E)` (10) vs. Optimal `10M J(ET)` (10). Turn 14: Played E3 JE(E) for 10 points under time trouble (47 seconds remaining), matching the optimal endgame move despite a decisive spread deficit.
