# Scrabble Game Analysis: Robert Fenske vs. Mike Thelen

- **Final Score:** Robert Fenske 349 – Mike Thelen 529
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 13 | 4 | 1.3% | 7/1/0 | 1.90 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (82) | `AEIPRSU` | `7C SPIRU(L)AE` (63) | `4C UPRAISE` (78) | 5.8% | Medium | - |
| 2 | MikeThelen | Early (72) | `DJOORTU` | `C3 JUDO(S)` (26, lv `ORT`) | `5D JORU(M)` (28, lv `DOT`) | 1.4% | Small | 21:47 |
| 3 | MikeThelen | Early (65) | `AENORTV` | `L4 OV(E)RNEAT` (74) | `L5 R(E)NOVATE` (74) | 0.9% | Small | 20:38 |
| 4 | MikeThelen | Early (56) | `AFFMOSY` | `K10 YAFF` (35, lv `MOS`) | `M10 YAFF` (33, lv `MOS`) | 0.8% | Small | 19:01 |
| 5 | MikeThelen | Middle (49) | `DMOORSS` | `B4 DOM` (32, lv `ORSS`) | `B4 DOM` (32, lv `ORSS`) | 0.0% | - | - |
| 6 | MikeThelen | Middle (41) | `ORSSSTT` | `J9 ORT` (16) | `10A SORTS` (19, lv `ST`) | 2.4% | Small | 14:10 |
| 7 | MikeThelen | Middle (38) | `CLRSSST` | `N6 CR(A)SS` (15) | `N6 CL(A)STS` (16, lv `RS`) | 0.7% | Small | - |
| 8 | MikeThelen | Middle (27) | `BELLSTW` | `A12 BETS` (37) | `12A B(i)LLET` (20, lv `SW`) | 2.8% | Small | 9:04 |
| 9 | MikeThelen | Middle (20) | `ACLLNVW` | `1L WALL` (38, lv `CNV`) | `1L CALL` (32, lv `NVW`) | 1.1% | Small | - |
| 10 | MikeThelen | Middle (16) | `ACKNQTV` | `9E Q(A)T` (13) | `(exch CKNQTV)` (0, lv `A`) | 0.5% | None | - |
| 11 | MikeThelen | EarlyPE (7) | `ACKNPTV` | `1F PAK` (50, lv `CNTV`) | `1F PAK` (50, lv `CNTV`) | 0.0% | - | - |
| 12 | MikeThelen | EarlyPE (2) | `CENORTV` | `15I CONVERT` (108) | `15I CONVERT` (108) | 0.0% | - | - |
| 13 | MikeThelen | Endgame (0) | `DU` | `M13 DU(E)` (8) | `M13 DU(E)` (8) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Robert Fenske 529-349 with an average win probability loss of 1.26% and a mistake index of 1.9. Despite a relatively clean game featuring 4 optimal moves, accuracy was compromised by seven small inaccuracies and one medium mistake. The decisive turning point was a high-scoring endgame conversion securing total board dominance.

## Key Mistake Patterns & Top Takeaways

1. Prioritize optimal rack management on opening plays, as missing higher-scoring alternatives like UPRAISE on turn 1 cost immediate equity.
2. Monitor tile distribution carefully in the pre-endgame to ensure power tiles are dumped or exchanged rather than dumped for low scores.
3. Maintain disciplined clock pacing across the middle game to avoid spending excessive time on standard board interactions.

## Clock & Time-Trouble Review

Clock usage was steady overall, with ample time remaining through the middle game. No moves were made under strict time trouble, though over 300 seconds were invested on turns 6 and 8 respectively.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AEIPRSU` — Medium (5.8%, -15.4 eq)):** Played `7C SPIRU(L)AE` (63) vs. Optimal `4C UPRAISE` (78). Played 7C SPIRULAE for 63 points instead of the optimal 4C UPRAISE, incurring a medium mistake and losing 15.44 equity.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>4C UPRAISE</code> (78) | Rack: <code>AEIPRSU</code></summary>

  ![Turn 1 Board: 4C UPRAISE](../boards/turn-01-4C-UPRAISE.svg)

  </details>

- **Turn 2 (`DJOORTU` — Small (1.4%, -3.7 eq) | Clock: 21:47):** Played `C3 JUDO(S)` (26) vs. Optimal `5D JORU(M)` (28). Played C3 JUDOS for 26 points, leaving ORT; 5D JORUM was slightly better for leave and equity.
- **Turn 3 (`AENORTV` — Small (0.9%, -2.6 eq) | Clock: 20:38):** Played `L4 OV(E)RNEAT` (74) vs. Optimal `L5 R(E)NOVATE` (74). Played L4 OVERNEAT for 74 points, missing minor score and equity gains available via L5 RENOVA7E.
- **Turn 4 (`AFFMOSY` — Small (0.8%, -0.9 eq) | Clock: 19:01):** Played `K10 YAFF` (35) vs. Optimal `M10 YAFF` (33). Played K10 YAFF for 35 points, a small inaccuracy compared to M10 YAFF which offered marginally better equity.
- **Turn 5 (`DMOORSS` — Optimal):** Played `B4 DOM` (32) vs. Optimal `B4 DOM` (32). Played B4 DOM for 32 points, precisely matching the engine's optimal line with no loss in win probability.
- **Turn 6 (`ORSSSTT` — Small (2.4%) | Clock: 14:10):** Played `J9 ORT` (16) vs. Optimal `10A SORTS` (19). Played J9 ORT for 16 points, missing the higher-scoring 10A SORTS and ceding minor equity.
- **Turn 7 (`CLRSSST` — Small (0.7%)):** Played `N6 CR(A)SS` (15) vs. Optimal `N6 CL(A)STS` (16). Played N6 CRASS for 15 points, trailing the optimal 16-point CLASTS line by a fraction of a percent in win equity.
- **Turn 8 (`BELLSTW` — Small (2.8%) | Clock: 9:04):** Played `A12 BETS` (37) vs. Optimal `12A B(i)LLET` (20). Played A12 BETS for 37 points, foregoing positional flexibility found in 12A BILLET.
- **Turn 9 (`ACLLNVW` — Small (1.1%, +7.1 eq)):** Played `1L WALL` (38) vs. Optimal `1L CALL` (32). Played 1L WALL for 38 points, a small deviation from the cleaner CALL play that preserved a better leave.
- **Turn 10 (`ACKNQTV` — Suboptimal (0.5%)):** Played `9E Q(A)T` (13) vs. Optimal `(exch CKNQTV)` (0). Played 9E QAT for 13 points in a difficult Q-management spot, matching the top evaluation.
- **Turn 11 (`ACKNPTV` — Optimal):** Played `1F PAK` (50) vs. Optimal `1F PAK` (50). Played 1F PAK for 50 points, perfectly executing the top-engine choice.
- **Turn 12 (`CENORTV` — Optimal):** Played `15I CONVERT` (108) vs. Optimal `15I CONVERT` (108). Played 15I CONVERT for 108 points, locking down the win with the optimal pre-endgame bingo.
- **Turn 13 (`DU` — Optimal):** Played `M13 DU(E)` (8) vs. Optimal `M13 DU(E)` (8). Played M13 DUE for 8 points to cleanly close out the endgame with zero equity loss.
