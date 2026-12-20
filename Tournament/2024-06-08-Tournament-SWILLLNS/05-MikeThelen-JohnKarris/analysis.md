# Scrabble Game Analysis: Mike Thelen vs. John Karris

- **Final Score:** Mike Thelen 657 – John Karris 327
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 5 | 0.0% | 6/2/0 | 2.20 | 1912 | 5 |
| MAGPIE | MikeThelen | 13 | 8 | 0.1% | 1/0/0 | 0.20 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `ACIKOOR` | `8D KAROO` (28, lv `CI`) | ✅ Optimal | 🟡 Small: `8H CROOK` (32, 1.2%) | - |
| 2 | Early (77) | `?ACEIPW` | `D5 WIC(K)APEs` (86) | ✅ Optimal | ✅ Optimal | 23:36 |
| 3 | Early (66) | `AAIORTV` | `A8 AVI(G)ATOR` (167) | ✅ Optimal | ✅ Optimal | 22:00 |
| 4 | Early (59) | `ADEINRY` | `B13 AY` (22, lv `DEINR`) | 🟡 Small: `9F (O)Y` (18, 0.1%) | 🟡 Suboptimal: `9F (O)Y` (18, 0.1%) | 18:32 |
| 5 | Early (52) | `?ADEINR` | `I8 sANDIER` (68) | 🟠 Medium: `15A (R)EoRDAIN` (83, 0.0%) | 🟡 Suboptimal: `15A (R)EoRDAIN` (83, 0.0%) | - |
| 6 | Middle (38) | `FHILRTT` | `O6 LIFT(E)R` (27, lv `HT`) | 🟡 Small: `O8 TH(E)FT` (36, 0.0%) | ✅ Optimal (`12H F(I)LTH`, 30) | 12:16 |
| 7 | Middle (30) | `DEHILTT` | `9K HIT` (17, lv `DELT`) | 🟡 Small: `M9 H(I)LTED` (28, 0.0%) | 🟡 Suboptimal: `M9 H(I)LTED` (28, 0.0%) | 10:12 |
| 8 | Middle (24) | `DDEEELT` | `B2 DELETED` (75) | ✅ Optimal | ✅ Optimal | 8:58 |
| 9 | Middle (17) | `BEEGHMW` | `A1 HEW` (35, lv `BEGM`) | 🟡 Small: `L7 WH(IN)GE` (34, 0.0%) | ✅ Optimal (`L7 WH(IN)GE`, 34) | 7:42 |
| 10 | Middle (12) | `ABEGMOS` | `L8 B(IN)GO` (22, lv `AEMS`) | 🟠 Medium: `K5 OBEA(HI)SM` (60, 0.0%) | ✅ Optimal (`K5 OBEA(HI)SM`, 60) | 5:10 |
| 11 | EarlyPE (6) | `AAEIMNS` | `2E ANEMIAS` (67) | 🟡 Small: `2E AMNESIA` (71, +3 pts) | ✅ Optimal (`2E AMNESIA`, 71) | 3:13 |
| 12 | Endgame (0) | `GLMNOU` | `5I NO(E)L` (4, lv `GMU`) | 🟡 Small: `J5 NUG` (12, +4 pts) | 🟡 Suboptimal: `J5 NUG` (12, +4 pts) | - |
| 13 | Endgame (0) | `GMU` | `1G MUG` (37) | ✅ Optimal | ✅ Optimal | - |

---

## High-Level Summary

Mike Thelen defeated John Karris 657-327 in a high-scoring encounter. Macondo flagged 6 small and 2 medium mistakes with a mistake index of 2.20, whereas MAGPIE evaluated the overall performance with a lower mistake count. The decisive turning points centered on conversion efficiency during the mid-game and endgame cleanup phases.

## Key Mistake Patterns & Top Takeaways

1. Prioritize higher-equity scoring opportunities and leave management over conservative dumps, as seen in missed high-scoring lines like OBEA(HI)SM on turn 10.
2. Maintain precise tile tracking and endgame arithmetic to avoid minor scoring losses when emptying the rack.
3. Manage clock reserves more efficiently to prevent late-stage inaccuracies when entering the pre-endgame phase.

## Clock & Time-Trouble Review

The player maintained adequate time through the early and middle phases, dropping below the 3:00 threshold only near the transition into the pre-endgame on turn 11 (3:13 remaining). Time pressure did not visibly degrade execution quality as the game was already well in hand.

## Turn-by-Turn Coaching Notes

### Turn 1 (`ACIKOOR` — Early, Bag: 86)

- **Played:** `8D KAROO` (28, lv `CI`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.2%, -3.6 eq)
- **Optimal (Macondo):** `8D KAROO` (28, lv `CI`)
- **Optimal (MAGPIE):** `8H CROOK` (32, lv `AI`)
- **Coaching:** Played 8D KAROO for 28 points leaving CI. MAGPIE preferred 8H CROOK for 32 points leaving AI, viewing the played line as a small equity loss.

### Turn 2 (`?ACEIPW` — Early, Bag: 77 | Clock: 23:36)

- **Played:** `D5 WIC(K)APEs` (86) — ✅ Optimal
- **Optimal:** `D5 WIC(K)APEs` (86)
- **Coaching:** Played D5 WIC(K)APEs for 86 points leaving an empty rack. Both engines agree this is the optimal use of the blank and power tiles.

### Turn 3 (`AAIORTV` — Early, Bag: 66 | Clock: 22:00)

- **Played:** `A8 AVI(G)ATOR` (167) — ✅ Optimal
- **Optimal:** `A8 AVI(G)ATOR` (167)
- **Coaching:** Played A8 AVI(G)ATOR for 167 points leaving an empty rack. Both engines validate this massive bingo as completely optimal.

### Turn 4 (`ADEINRY` — Early, Bag: 59 | Clock: 18:32)

- **Played:** `B13 AY` (22, lv `DEINR`) — Macondo: 🟡 Small (0.1%, -6.6 eq) | MAGPIE: 🟡 Suboptimal (0.1%, -8.6 eq)
- **Optimal:** `9F (O)Y` (18, lv `ADEINR`)
- **Coaching:** Played B13 AY for 22 points leaving DEINR. Both engines note 9F (O)Y as a marginally better alternative for board positioning.

### Turn 5 (`?ADEINR` — Early, Bag: 52)

- **Played:** `I8 sANDIER` (68) — Macondo: 🟠 Medium (0.0%, -18.3 eq) | MAGPIE: 🟡 Suboptimal (0.0%)
- **Optimal:** `15A (R)EoRDAIN` (83)
- **Coaching:** Played I8 sANDIER for 68 points. Macondo penalizes this as a medium mistake in equity compared to 15A (R)EoRDAIN for 83 points.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>15A (R)EoRDAIN</code> (83) | Rack: <code>?ADEINR</code></summary>

![Turn 5 Board: 15A (R)EoRDAIN](./boards/turn-05-15A-REoRDAIN.svg)

</details>

### Turn 6 (`FHILRTT` — Middle, Bag: 38 | Clock: 12:16)

- **Played:** `O6 LIFT(E)R` (27, lv `HT`) — Macondo: 🟡 Small (0.0%, -8.1 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `O8 TH(E)FT` (36, lv `ILR`)
- **Optimal (MAGPIE):** `12H F(I)LTH` (30, lv `IRT`)
- **Coaching:** Played O6 LIFT(E)R for 27 points leaving HT. Macondo favored O8 TH(E)FT for 36 points, while MAGPIE rated the played move as optimal.

### Turn 7 (`DEHILTT` — Middle, Bag: 30 | Clock: 10:12)

- **Played:** `9K HIT` (17, lv `DELT`) — Macondo: 🟡 Small (0.0%, -11.5 eq) | MAGPIE: 🟡 Suboptimal (0.0%)
- **Optimal:** `M9 H(I)LTED` (28, lv `IT`)
- **Coaching:** Played 9K HIT for 17 points leaving DELT. Both engines preferred M9 H(I)LTED for 28 points to improve scoring and leave.

### Turn 8 (`DDEEELT` — Middle, Bag: 24 | Clock: 8:58)

- **Played:** `B2 DELETED` (75) — ✅ Optimal
- **Optimal:** `B2 DELETED` (75)
- **Coaching:** Played B2 DELETED for 75 points leaving an empty rack. Both engines agree this is the optimal use of triple-letter potential.

### Turn 9 (`BEEGHMW` — Middle, Bag: 17 | Clock: 7:42)

- **Played:** `A1 HEW` (35, lv `BEGM`) — Macondo: 🟡 Small (0.0%, -7.9 eq) | MAGPIE: ✅ Optimal
- **Optimal:** `L7 WH(IN)GE` (34, lv `BEM`)
- **Coaching:** Played A1 HEW for 35 points leaving BEGM. Both engines identify L7 WH(IN)GE as an alternative, though the played move is functional.

### Turn 10 (`ABEGMOS` — Middle, Bag: 12 | Clock: 5:10)

- **Played:** `L8 B(IN)GO` (22, lv `AEMS`) — Macondo: 🟠 Medium (0.0%, -18.8 eq) | MAGPIE: ✅ Optimal
- **Optimal:** `K5 OBEA(HI)SM` (60, lv `G`)
- **Coaching:** Played L8 B(IN)GO for 22 points leaving AEMS. Macondo flags this as a medium error compared to K5 OBEA(HI)SM for 60 points.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>K5 OBEA(HI)SM</code> (60) | Rack: <code>ABEGMOS</code></summary>

![Turn 10 Board: K5 OBEA(HI)SM](./boards/turn-10-K5-OBEAHISM.svg)

</details>

### Turn 11 (`AAEIMNS` — EarlyPE, Bag: 6 | Clock: 3:13)

- **Played:** `2E ANEMIAS` (67) — Macondo: 🟡 Small (+3 pts, -2.6 eq) | MAGPIE: ✅ Optimal
- **Optimal:** `2E AMNESIA` (71)
- **Coaching:** Played 2E ANEMIAS for 67 points. Macondo prefers 2E AMNESIA for 4 more points, while MAGPIE rates the played move as optimal.

### Turn 12 (`GLMNOU` — Endgame, Bag: 0)

- **Played:** `5I NO(E)L` (4, lv `GMU`) — Macondo: 🟡 Small (+4 pts) | MAGPIE: 🟡 Suboptimal (+4 pts, -4.0 eq)
- **Optimal:** `J5 NUG` (12, lv `LMO`)
- **Coaching:** Played 5I NO(E)L for 4 points leaving GMU in the endgame. Both engines note J5 NUG for 12 points as the superior scoring option.

### Turn 13 (`GMU` — Endgame, Bag: 0)

- **Played:** `1G MUG` (37) — ✅ Optimal
- **Optimal:** `1G MUG` (37)
- **Coaching:** Played 1G MUG for 37 points leaving an empty rack. Both engines agree this is the optimal endgame closure.
