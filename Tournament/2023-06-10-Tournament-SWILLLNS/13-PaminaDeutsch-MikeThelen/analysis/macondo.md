# Scrabble Game Analysis: Pamina Deutsch vs. Mike Thelen

- **Final Score:** Pamina Deutsch 316 – Mike Thelen 440
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 5 | 1.9% | 3/3/1 | 3.10 | 1775 | 4 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (81) | `AABEIOR` | `7B AEROBIA` (63) | `9B AEROBIA` (63) | 0.4% | Small | 23:52 |
| 2 | MikeThelen | Early (69) | `AEILOOS` | `L4 LOOI(E)` (10, lv `AES`) | `L4 LOOI(E)` (10, lv `AES`) | 0.0% | - | 21:53 |
| 3 | MikeThelen | Early (62) | `AAEEOOS` | `J7 O(D)EA` (7, lv `AEOS`) | `(exch AEOO)` (0, lv `AES`) | 0.3% | Small | 21:06 |
| 4 | MikeThelen | Early (56) | `ACEHORS` | `5D CHOREAS` (80) | `A8 (T)HORACES` (92) | 5.5% | Medium | 20:28 |
| 5 | MikeThelen | Middle (49) | `ACIRRUY` | `J2 CUR(S)` (12, lv `AIRY`) | `H1 CURI(E)` (24, lv `ARY`) | 7.3% | Large | 14:13 |
| 6 | MikeThelen | Middle (39) | `AGILRUY` | `2L YAG` (20, lv `ILRU`) | `H1 GUIL(E)` (21, lv `ARY`) | 4.1% | Medium | 11:26 |
| 7 | MikeThelen | Middle (33) | `GILRRUU` | `K10 GURU` (13, lv `ILR`) | `H1 GUIL(E)` (21, lv `RRU`) | 1.4% | Small | 11:04 |
| 8 | MikeThelen | Middle (29) | `EFILORV` | `12D FRIVOLE(R)` (80) | `12D FRIVOLE(R)` (80) | 0.0% | - | 10:50 |
| 9 | MikeThelen | Middle (18) | `EGMNNRT` | `H1 TENG(E)` (24, lv `MNR`) | `H1 TENG(E)` (24, lv `MNR`) | 0.0% | - | - |
| 10 | MikeThelen | Middle (8) | `AEIMNNR` | `A8 (T)RAINMEN` (83) | `A8 (T)RAINMEN` (83) | 0.0% | - | - |
| 11 | MikeThelen | Endgame (0) | `DHOQSTZ` | `10A (A)ZOTH` (37) | `10A (A)ZO` (32) | +15 pts | Medium | 3:38 |
| 12 | MikeThelen | Endgame (0) | `DQS` | `F1 Q(i)S` (11) | `F1 Q(i)S` (11) | 0.0% | - | 3:25 |

---

## High-Level Summary

MikeThelen defeated Pamina Deutsch 440-316 with 5 optimal moves across 12 turns. Engine metrics indicate a 1775 estimated ELO with a mistake index of 3.1, featuring one large and three medium errors. The game was largely decided by capitalized scoring opportunities in the mid-to-late game despite several inaccurate rack management choices.

## Key Mistake Patterns & Top Takeaways

1. Prioritize clearing heavy vowel racks or awkward duplicates via exchange rather than committing to low-scoring defensive drops, as seen on turn 3.
2. Calculate bingo lines thoroughly on open boards; failing to spot optimal extensions like THORACES on turn 4 sacrifices critical win equity.
3. Manage time effectively during complex middle-game transitions to avoid heavy time expenditure and subsequent inaccuracies under pressure.

## Clock & Time-Trouble Review

Clock management was generally stable early, but turn 11 required 432 seconds of heavy thought leading down to 3:38 remaining, though technically remaining outside the strict three-minute time trouble threshold. Earlier, turn 5 also burned 375 seconds of clock time before a large mistake.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`AABEIOR` — Small (0.4%, -0.9 eq) | Clock: 23:52):** Played `7B AEROBIA` (63) vs. Optimal `9B AEROBIA` (63). Played 7B AEROBIA for 63 points, which closely matched the top line at 9B while maintaining identical score equity.
- **Turn 2 (`AEILOOS` — Optimal | Clock: 21:53):** Played `L4 LOOI(E)` (10) vs. Optimal `L4 LOOI(E)` (10). Played L4 LOOIE for 10 points to preserve flexible scoring potential with an AES leave.
- **Turn 3 (`AAEEOOS` — Small (0.3%, -0.0 eq) | Clock: 21:06):** Played `J7 O(D)EA` (7) vs. Optimal `(exch AEOO)` (0). Played J7 ODEA for 7 points, missing an opportunity to exchange AEOO and improve the heavy vowel-heavy balance.
- **Turn 4 (`ACEHORS` — Medium (5.5%, -12.3 eq) | Clock: 20:28):** Played `5D CHOREAS` (80) vs. Optimal `A8 (T)HORACES` (92). Played 5D CHOREAS for 80 points, missing the higher-scoring A8 THORACES line by 12 points and losing significant win equity.

  <details>
  <summary>Board on Turn 4 — Optimal: <code>A8 (T)HORACES</code> (92) | Rack: <code>ACEHORS</code></summary>

  ![Turn 4 Board: A8 (T)HORACES](../boards/turn-04-A8-THORACES.svg)

  </details>

- **Turn 5 (`ACIRRUY` — Large (7.3%, -16.3 eq) | Clock: 14:13):** Played `J2 CUR(S)` (12) vs. Optimal `H1 CURI(E)` (24). Played J2 CURS for 12 points after burning 375 seconds on the clock, resulting in a large error compared to H1 CURIE.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>H1 CURI(E)</code> (24) | Rack: <code>ACIRRUY</code></summary>

  ![Turn 5 Board: H1 CURI(E)](../boards/turn-05-H1-CURIE.svg)

  </details>

- **Turn 6 (`AGILRUY` — Medium (4.1%, -8.4 eq) | Clock: 11:26):** Played `2L YAG` (20) vs. Optimal `H1 GUIL(E)` (21). Played 2L YAG for 20 points, failing to contest H1 GUIL(E) which cost measurable win probability.

  <details>
  <summary>Board on Turn 6 — Optimal: <code>H1 GUIL(E)</code> (21) | Rack: <code>AGILRUY</code></summary>

  ![Turn 6 Board: H1 GUIL(E)](../boards/turn-06-H1-GUILE.svg)

  </details>

- **Turn 7 (`GILRRUU` — Small (1.4%, -3.6 eq) | Clock: 11:04):** Played `K10 GURU` (13) vs. Optimal `H1 GUIL(E)` (21). Played K10 GURU for 13 points, a minor deviation from H1 GUILE that preserved duplicate R tiles.
- **Turn 8 (`EFILORV` — Optimal | Clock: 10:50):** Played `12D FRIVOLE(R)` (80) vs. Optimal `12D FRIVOLE(R)` (80). Played 12D FRIVOLER for 80 points, capturing the optimal bingo and cleanly emptying the rack.
- **Turn 9 (`EGMNNRT` — Optimal):** Played `H1 TENG(E)` (24) vs. Optimal `H1 TENG(E)` (24). Played H1 TENGE for 24 points, matching the engine top choice to maintain control.
- **Turn 10 (`AEIMNNR` — Optimal):** Played `A8 (T)RAINMEN` (83) vs. Optimal `A8 (T)RAINMEN` (83). Played A8 (T)RAINMEN for 83 points, executing the clear optimal bingo to seal a dominant win percentage.
- **Turn 11 (`DHOQSTZ` — Medium (+15 pts) | Clock: 3:38):** Played `10A (A)ZOTH` (37) vs. Optimal `10A (A)ZO` (32). Played 10A AZOTH for 37 points after using 432 seconds on the clock, yielding a minor spread loss in the endgame.

  <details>
  <summary>Board on Turn 11 — Optimal: <code>10A (A)ZO</code> (32) | Rack: <code>DHOQSTZ</code></summary>

  ![Turn 11 Board: 10A (A)ZO](../boards/turn-11-10A-AZO.svg)

  </details>

- **Turn 12 (`DQS` — Optimal | Clock: 3:25):** Played `F1 Q(i)S` (11) vs. Optimal `F1 Q(i)S` (11). Played F1 QIS for 11 points, precisely executing the optimal endgame conclusion.
