# Scrabble Game Analysis: Mike Thelen vs. Laurie Cohen

- **Final Score:** Mike Thelen 475 – Laurie Cohen 463
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 11 | 4 | 4.4% | 3/2/2 | 3.60 | 1720 | 2 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `ADEFILS` | `8D FIELD` (26, lv `AS`) | `8H IF` (10, lv `ADELS`) | 2.1% | Small | 23:29 |
| 2 | MikeThelen | Early (78) | `ABEHIRS` | `11E BEARISH` (104) | `11E BEARISH` (104) | 0.0% | - | - |
| 3 | MikeThelen | Early (68) | `HINOOVV` | `H5 VOI(D)` (8, lv `HNOV`) | `H11 (R)HINO` (36, lv `OVV`) | 4.9% | Medium | 20:15 |
| 4 | MikeThelen | Early (58) | `DEHNOUV` | `H11 (R)OVEN` (27, lv `DHU`) | `C9 HUN(D)O` (26, lv `DEV`) | 2.0% | Small | 17:48 |
| 5 | MikeThelen | Middle (47) | `AAHOQUU` | `10I QUA` (34, lv `AHOU`) | `2F QUAHAU(G)` (42, lv `O`) | 9.5% | Large | 14:02 |
| 6 | MikeThelen | Middle (42) | `AHIINOU` | `C9 HOU(D)IN` (28, lv `AI`) | `C9 HOU(D)IN` (28, lv `AI`) | 0.0% | - | 11:11 |
| 7 | MikeThelen | Middle (30) | `ABIPSTT` | `B4 BAPTIST` (78) | `B4 BAPTIST` (78) | 0.0% | - | 9:59 |
| 8 | MikeThelen | Middle (20) | `ACEGUXY` | `A7 AX` (56, lv `CEGUY`) | `A7 EX` (56, lv `ACGUY`) | 5.7% | Medium | 9:06 |
| 9 | MikeThelen | Middle (11) | `ACEEGUY` | `A1 YUGA` (32, lv `CEE`) | `A1 YUCA` (35, lv `EEG`) | 1.7% | Small | 6:34 |
| 10 | MikeThelen | EarlyPE (5) | `CDEEJKP` | `2L (G)ECK` (22, lv `DEJP`) | `3C PECK` (30, lv `DEJ`) | 22.4% | Large | 4:12 |
| 11 | MikeThelen | PEG (1) | `DEEJPUZ` | `12L J(E)EZ` (60, lv `DEPU`) | `12L J(E)EZ` (60, lv `DEPU`) | 0.0% | - | 3:01 |

---

## High-Level Summary

Mike Thelen defeated Laurie Cohen 475-463 in an 11-turn game featuring frequent sub-optimal tile choices and notable equity swings. The player recorded an estimated ELO of 1720 with a mistake index of 3.6, committing two medium and two large errors. Costly inaccuracies on turns 5, 8, and 10 unnecessarily compromised win probability despite a narrow final victory.

## Key Mistake Patterns & Top Takeaways

1. Prioritize deep leave optimization over immediate board position when handling volatile vowels and power tiles, such as retaining proper support for Q-plays rather than dumping letters carelessly.
2. Verify pre-endgame tile tracking and hook availability carefully; playing GECK instead of PECK on turn 10 squandered a massive equity advantage.
3. Monitor letter distribution closely when shedding duplicate vowels or low-scoring consonants to avoid locking suboptimal leaves into the pre-endgame phase.

## Clock & Time-Trouble Review

Clock management remained controlled throughout, with all turns executed outside of formal time trouble (staying above the 3:00 threshold). However, heavy time investments on turns 3 and 5 did not prevent subsequent inaccuracies.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ADEFILS` — Small (2.1%, -4.9 eq) | Clock: 23:29):** Played `8D FIELD` (26) vs. Optimal `8H IF` (10). Played 8D FIELD for 26 points leaving S, which incurred a small equity loss compared to opening conservatively with IF or exchanging F to preserve better vowel balance.
- **Turn 2 (`ABEHIRS` — Optimal):** Played `11E BEARISH` (104) vs. Optimal `11E BEARISH` (104). Played 11E BEARISH for 104 points with an empty leave, matching the engine's optimal top-scoring bingo perfectly.
- **Turn 3 (`HINOOVV` — Medium (4.9%, -19.2 eq) | Clock: 20:15):** Played `H5 VOI(D)` (8) vs. Optimal `H11 (R)HINO` (36). Played H5 VOI(D) for 8 points, dropping medium equity by dumping heavy V-heavy structure instead of taking the higher-scoring (R)HINO play.

  <details>
  <summary>Board on Turn 3 — Optimal: <code>H11 (R)HINO</code> (36) | Rack: <code>HINOOVV</code></summary>

  ![Turn 3 Board: H11 (R)HINO](../boards/turn-03-H11-RHINO.svg)

  </details>

- **Turn 4 (`DEHNOUV` — Small (2.0%, -4.5 eq) | Clock: 17:48):** Played `H11 (R)OVEN` (27) vs. Optimal `C9 HUN(D)O` (26). Played H11 (R)OVEN for 27 points, a small inaccuracy that lagged slightly behind alternative development options like HUN(D)O.
- **Turn 5 (`AAHOQUU` — Large (9.5%, -17.7 eq) | Clock: 14:02):** Played `10I QUA` (34) vs. Optimal `2F QUAHAU(G)` (42). Played 10I QUA for 34 points, a large mistake that lost significant win equity by failing to extend through QUAHAU(G).

  <details>
  <summary>Board on Turn 5 — Optimal: <code>2F QUAHAU(G)</code> (42) | Rack: <code>AAHOQUU</code></summary>

  ![Turn 5 Board: 2F QUAHAU(G)](../boards/turn-05-2F-QUAHAUG.svg)

  </details>

- **Turn 6 (`AHIINOU` — Optimal | Clock: 11:11):** Played `C9 HOU(D)IN` (28) vs. Optimal `C9 HOU(D)IN` (28). Played C9 HOU(D)IN for 28 points, matching the optimal line and stabilizing the rack with an AI leave.
- **Turn 7 (`ABIPSTT` — Optimal | Clock: 9:59):** Played `B4 BAPTIST` (78) vs. Optimal `B4 BAPTIST` (78). Played B4 BAPTIST for 78 points, correctly capitalizing on the prime bingo spot for a zero-equity-loss optimal turn.
- **Turn 8 (`ACEGUXY` — Medium (5.7%, -7.1 eq) | Clock: 9:06):** Played `A7 AX` (56) vs. Optimal `A7 EX` (56). Played A7 AX for 56 points, committing a medium mistake by retaining the inferior CEGUY leave instead of playing EX.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>A7 EX</code> (56) | Rack: <code>ACEGUXY</code></summary>

  ![Turn 8 Board: A7 EX](../boards/turn-08-A7-EX.svg)

  </details>

- **Turn 9 (`ACEEGUY` — Small (1.7%, +0.6 eq) | Clock: 6:34):** Played `A1 YUGA` (32) vs. Optimal `A1 YUCA` (35). Played A1 YUGA for 32 points, a minor error that left CEE instead of taking the slightly more robust YUCA line.
- **Turn 10 (`CDEEJKP` — Large (22.4%, -23.2 eq) | Clock: 4:12):** Played `2L (G)ECK` (22) vs. Optimal `3C PECK` (30). Played 2L (G)ECK for 22 points, a large mistake that plummeted win probability by missing the superior PECK placement.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>3C PECK</code> (30) | Rack: <code>CDEEJKP</code></summary>

  ![Turn 10 Board: 3C PECK](../boards/turn-10-3C-PECK.svg)

  </details>

- **Turn 11 (`DEEJPUZ` — Optimal | Clock: 3:01):** Played `12L J(E)EZ` (60) vs. Optimal `12L J(E)EZ` (60). Played 12L J(E)EZ for 60 points in the pre-endgame phase, executing the optimal scoring line to close out the game.
