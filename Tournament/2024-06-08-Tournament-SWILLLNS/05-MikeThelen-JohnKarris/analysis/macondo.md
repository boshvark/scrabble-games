# Scrabble Game Analysis: Mike Thelen vs. John Karris

- **Final Score:** Mike Thelen 657 – John Karris 327
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 5 | 0.0% | 6/2/0 | 2.20 | 1912 | 5 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ACIKOOR` | `8D KAROO` (28, lv `CI`) | `8D KAROO` (28, lv `CI`) | 0.0% | - | - |
| 2 | MikeThelen | Early (77) | `?ACEIPW` | `D5 WIC(K)APEs` (86) | `D5 WIC(K)APEs` (86) | 0.0% | - | 23:36 |
| 3 | MikeThelen | Early (66) | `AAIORTV` | `A8 AVI(G)ATOR` (167) | `A8 AVI(G)ATOR` (167) | 0.0% | - | 22:00 |
| 4 | MikeThelen | Early (59) | `ADEINRY` | `B13 AY` (22, lv `DEINR`) | `9F (O)Y` (18, lv `ADEINR`) | 0.1% | Small | 18:32 |
| 5 | MikeThelen | Early (52) | `?ADEINR` | `I8 sANDIER` (68) | `15A (R)EoRDAIN` (83) | 0.0% | Medium | - |
| 6 | MikeThelen | Middle (38) | `FHILRTT` | `O6 LIFT(E)R` (27, lv `HT`) | `O8 TH(E)FT` (36, lv `ILR`) | 0.0% | Small | 12:16 |
| 7 | MikeThelen | Middle (30) | `DEHILTT` | `9K HIT` (17, lv `DELT`) | `M9 H(I)LTED` (28, lv `IT`) | 0.0% | Small | 10:12 |
| 8 | MikeThelen | Middle (24) | `DDEEELT` | `B2 DELETED` (75) | `B2 DELETED` (75) | 0.0% | - | 8:58 |
| 9 | MikeThelen | Middle (17) | `BEEGHMW` | `A1 HEW` (35, lv `BEGM`) | `L7 WH(IN)GE` (34, lv `BEM`) | 0.0% | Small | 7:42 |
| 10 | MikeThelen | Middle (12) | `ABEGMOS` | `L8 B(IN)GO` (22, lv `AEMS`) | `K5 OBEA(HI)SM` (60, lv `G`) | 0.0% | Medium | 5:10 |
| 11 | MikeThelen | EarlyPE (6) | `AAEIMNS` | `2E ANEMIAS` (67) | `2E AMNESIA` (71) | +3 pts | Small | 3:13 |
| 12 | MikeThelen | Endgame (0) | `GLMNOU` | `5I NO(E)L` (4) | `J5 NUG` (12) | +4 pts | Small | - |
| 13 | MikeThelen | Endgame (0) | `GMU` | `1G MUG` (37) | `1G MUG` (37) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated John Karris 657-327 with an estimated ELO of 1912. The player registered six small mistakes and two medium mistakes, indicating several tactical leaks despite the lopsided final spread. The performance featured several strong scoring plays but suffered from occasional suboptimal rack management and missed higher-scoring continuations.

## Key Mistake Patterns & Top Takeaways

1. Prioritize top-equity bingo placements and leave optimization over immediate, inferior spot choices, such as missing the higher-scoring 15A (R)EoRDAIN on turn 5.
2. Pay closer attention to board geometry and extension vectors in the midgame to avoid sacrificing significant equity on low-scoring plays like turn 10's B(IN)GO.
3. Maintain disciplined time management entering the latter phases of the game to prevent accuracy drop-offs under diminishing clock pressure.

## Clock & Time-Trouble Review

Clock times were recorded throughout the match, showing a steady depletion of time down to 3:13 remaining by turn 11. Although the player did not cross into severe time trouble (<= 3:00) until late, the pace of play on complex turns led to several minor inaccuracies.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ACIKOOR` — Optimal):** Played `8D KAROO` (28) vs. Optimal `8D KAROO` (28). Played 8D KAROO for 28 points, matching the optimal move and securing a clean CI leave.
- **Turn 2 (`?ACEIPW` — Optimal | Clock: 23:36):** Played `D5 WIC(K)APEs` (86) vs. Optimal `D5 WIC(K)APEs` (86). Played D5 WIC(K)APEs for 86 points, clearing the rack perfectly with optimal equity.
- **Turn 3 (`AAIORTV` — Optimal | Clock: 22:00):** Played `A8 AVI(G)ATOR` (167) vs. Optimal `A8 AVI(G)ATOR` (167). Played A8 AVI(G)ATOR for 167 points, executing the clear top-engine bingo.
- **Turn 4 (`ADEINRY` — Small (0.1%, -6.6 eq) | Clock: 18:32):** Played `B13 AY` (22) vs. Optimal `9F (O)Y` (18). Played B13 AY for 22 points, a small mistake losing 6.61 equity compared to 9F (O)Y.
- **Turn 5 (`?ADEINR` — Medium (0.0%, -18.3 eq)):** Played `I8 sANDIER` (68) vs. Optimal `15A (R)EoRDAIN` (83). Played I8 sANDIER for 68 points, a medium mistake that missed the stronger 15A (R)EoRDAIN line.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>15A (R)EoRDAIN</code> (83) | Rack: <code>?ADEINR</code></summary>

  ![Turn 5 Board: 15A (R)EoRDAIN](../boards/turn-05-15A-REoRDAIN.svg)

  </details>

- **Turn 6 (`FHILRTT` — Small (0.0%, -8.1 eq) | Clock: 12:16):** Played `O6 LIFT(E)R` (27) vs. Optimal `O8 TH(E)FT` (36). Played O6 LIFT(E)R for 27 points, conceding small equity relative to O8 TH(E)FT.
- **Turn 7 (`DEHILTT` — Small (0.0%, -11.5 eq) | Clock: 10:12):** Played `9K HIT` (17) vs. Optimal `M9 H(I)LTED` (28). Played 9K HIT for 17 points, missing the higher-scoring M9 H(I)LTED option.
- **Turn 8 (`DDEEELT` — Optimal | Clock: 8:58):** Played `B2 DELETED` (75) vs. Optimal `B2 DELETED` (75). Played B2 DELETED for 75 points, correctly identifying the optimal full-clear play.
- **Turn 9 (`BEEGHMW` — Small (0.0%, -7.9 eq) | Clock: 7:42):** Played `A1 HEW` (35) vs. Optimal `L7 WH(IN)GE` (34). Played A1 HEW for 35 points, a minor inaccuracy compared to L7 WH(IN)GE.
- **Turn 10 (`ABEGMOS` — Medium (0.0%, -18.8 eq) | Clock: 5:10):** Played `L8 B(IN)GO` (22) vs. Optimal `K5 OBEA(HI)SM` (60). Played L8 B(IN)GO for 22 points, a medium mistake that failed to capitalize on K5 OBEA(HI)SM.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>K5 OBEA(HI)SM</code> (60) | Rack: <code>ABEGMOS</code></summary>

  ![Turn 10 Board: K5 OBEA(HI)SM](../boards/turn-10-K5-OBEAHISM.svg)

  </details>

- **Turn 11 (`AAEIMNS` — Small (+3 pts, -2.6 eq) | Clock: 3:13):** Played `2E ANEMIAS` (67) vs. Optimal `2E AMNESIA` (71). Played 2E ANEMIAS for 67 points, slightly suboptimal compared to the top-scoring 2E AMNESIA anagram.
- **Turn 12 (`GLMNOU` — Small (+4 pts)):** Played `5I NO(E)L` (4) vs. Optimal `J5 NUG` (12). Played 5I NO(E)L for 4 points in the endgame, losing minor spread compared to J5 NUG.
- **Turn 13 (`GMU` — Optimal):** Played `1G MUG` (37) vs. Optimal `1G MUG` (37). Played 1G MUG for 37 points, successfully closing out the game with the optimal final move.
