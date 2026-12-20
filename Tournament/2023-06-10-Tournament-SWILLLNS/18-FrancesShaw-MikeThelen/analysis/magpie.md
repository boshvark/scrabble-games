# Scrabble Game Analysis: Frances Shaw vs. Mike Thelen

- **Final Score:** Frances Shaw 328 – Mike Thelen 482
- **Lexicon:** `NWL23`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 15 | 6 | 3.3% | 4/4/1 | 3.80 | - | - |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (83) | `?BCEIOR` | `9I aEROBIC` (66) | `J2 CORBIEs` (80) | 6.5% | Medium | - |
| 2 | MikeThelen | Early (74) | `AGISTTU` | `G8 (J)UG` (12) | `10E GUTTA` (12, lv `IS`) | 5.6% | Medium | 18:50 |
| 3 | MikeThelen | Early (70) | `AEISTTW` | `K7 WA(R)TIEST` (72) | `K7 WA(R)TIEST` (72) | 0.0% | - | - |
| 4 | MikeThelen | Early (56) | `AADEFIN` | `12D FAD` (31, lv `AEIN`) | `12D FAD` (31, lv `AEIN`) | 0.0% | - | 14:49 |
| 5 | MikeThelen | Early (51) | `AAEINST` | `6E TAENIAS*` (0) | `13G ENTA(S)IAS` (85) | 21.2% | Large | 13:20 |
| 6 | MikeThelen | Middle (42) | `DIQTVYZ` | `5D TIZ` (39, lv `DQVY`) | `5D TIZ` (39, lv `DQVY`) | 0.0% | - | 11:09 |
| 7 | MikeThelen | Middle (36) | `DEHNQVY` | `I5 Q(I)` (11) | `N12 VEND` (20, lv `HQY`) | 5.8% | Medium | - |
| 8 | MikeThelen | Middle (32) | `ADEHNVY` | `2A YEH` (35) | `H11 (E)VADE` (39, lv `HNY`) | 4.1% | Medium | 7:58 |
| 9 | MikeThelen | Middle (28) | `ADLNORV` | `1A (O)RAD` (22, lv `LNOV`) | `1A (O)RAL` (20, lv `DNOV`) | 1.3% | Small | 6:01 |
| 10 | MikeThelen | Middle (23) | `?GLNOTV` | `N6 GO` (11, lv `?LNTV`) | `13A VOLT` (20, lv `?GN`) | 1.6% | Small | 5:02 |
| 11 | MikeThelen | Middle (18) | `?HLNTUV` | `13C NTH` (26) | `L3 LUV` (19, lv `?HNT`) | 1.3% | Small | 4:43 |
| 12 | MikeThelen | Middle (11) | `?LNUUVV` | `(exch LVVUU)` (0) | `(exch LUUV)` (0, lv `?NV`) | 1.4% | Small | 3:45 |
| 13 | MikeThelen | Middle (10) | `?AEILNO` | `10C ALON(G)` (32, lv `?EI`) | `10C ALON(G)` (32, lv `?EI`) | 0.0% | - | ⏱️ 2:06 |
| 14 | MikeThelen | EarlyPE (2) | `?AEISVV` | `1I SAVVIE(R)` (17) | `C9 V(AR)` (10, lv `?AEISV`) | 0.0% | - | - |
| 15 | MikeThelen | Endgame (0) | `?GT` | `7D TeG` (22) | `7D TeG` (22) | 0.0% | - | - |

---

## High-Level Summary

MikeThelen defeated Frances Shaw 482-328 with an average win probability loss of 3.26% and a mistake index of 3.8. The performance featured one severe unforced error via an unchallenged phony bingo, alongside four medium inaccuracies and four small ones. Despite these technical blemishes, solid mid-game management and board control maintained a decisive advantage.

## Key Mistake Patterns & Top Takeaways

1. Verify complex or borderline anagrams carefully before committing to bingo plays, as landing a risky unchallenged phony like TAENIAS* forfeits the entire turn and swings equity drastically.
2. Manage power tiles and low-scoring consonant clusters such as Q and V by actively searching for setup lanes or efficient dump spots rather than burning turns on low-point placements.
3. Monitor clock allocation closely during the mid-game transition to avoid entering time trouble late, which compresses decision windows during complex pre-endgame adjustments.

## Clock & Time-Trouble Review

Clock usage was generally adequate early on, but clock pressure mounted toward the end of the match. Time trouble (<= 3:00) was reached by turn 13, where 99 seconds were spent under pressure resulting in an optimal play.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`?BCEIOR` — Medium (6.5%, -13.5 eq)):** Played `9I aEROBIC` (66) vs. Optimal `J2 CORBIEs` (80). Playing 9I aEROBIC for 66 points missed the stronger J2 CORBIEs, which offered a superior score and better board position.

  <details>
  <summary>Board on Turn 1 — Optimal: <code>J2 CORBIEs</code> (80) | Rack: <code>?BCEIOR</code></summary>

  ![Turn 1 Board: J2 CORBIEs](../boards/turn-01-J2-CORBIEs.svg)

  </details>

- **Turn 2 (`AGISTTU` — Medium (5.6%) | Clock: 18:50):** Played `G8 (J)UG` (12) vs. Optimal `10E GUTTA` (12). G8 (J)UG scored 12 points, matching the top-line evaluation for this awkward rack.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>10E GUTTA</code> (12) | Rack: <code>AGISTTU</code></summary>

  ![Turn 2 Board: 10E GUTTA](../boards/turn-02-10E-GUTTA.svg)

  </details>

- **Turn 3 (`AEISTTW` — Optimal):** Played `K7 WA(R)TIEST` (72) vs. Optimal `K7 WA(R)TIEST` (72). K7 WA(R)TIEST was played accurately for 72 points, converting a powerful rack for maximal scoring.
- **Turn 4 (`AADEFIN` — Optimal | Clock: 14:49):** Played `12D FAD` (31) vs. Optimal `12D FAD` (31). 12D FAD secured 31 points while preserving a balanced leave of AEIN.
- **Turn 5 (`AAEINST` — Large (21.2%) | Clock: 13:20):** Played `6E TAENIAS*` (0) vs. Optimal `13G ENTA(S)IAS` (85). Playing 6E TAENIAS* resulted in a risky unchallenged phony that scored 0 points after being treated as challenged off, missing the optimal 13G ENTA(S)IAS bingo.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>13G ENTA(S)IAS</code> (85) | Rack: <code>AAEINST</code></summary>

  ![Turn 5 Board: 13G ENTA(S)IAS](../boards/turn-05-13G-ENTASIAS.svg)

  </details>

- **Turn 6 (`DIQTVYZ` — Optimal | Clock: 11:09):** Played `5D TIZ` (39) vs. Optimal `5D TIZ` (39). 5D TIZ played out the high-value Z efficiently for 39 points while dumping excess consonants.
- **Turn 7 (`DEHNQVY` — Medium (5.8%)):** Played `I5 Q(I)` (11) vs. Optimal `N12 VEND` (20). I5 Q(I) scored 11 points, but N12 VEND was the stronger alternative for board development and tile management.

  <details>
  <summary>Board on Turn 7 — Optimal: <code>N12 VEND</code> (20) | Rack: <code>DEHNQVY</code></summary>

  ![Turn 7 Board: N12 VEND](../boards/turn-07-N12-VEND.svg)

  </details>

- **Turn 8 (`ADEHNVY` — Medium (4.1%) | Clock: 7:58):** Played `2A YEH` (35) vs. Optimal `H11 (E)VADE` (39). 2A YEH scored 35 points, though H11 (E)VADE offered superior equity and positional control.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>H11 (E)VADE</code> (39) | Rack: <code>ADEHNVY</code></summary>

  ![Turn 8 Board: H11 (E)VADE](../boards/turn-08-H11-EVADE.svg)

  </details>

- **Turn 9 (`ADLNORV` — Small (1.3%, +2.1 eq) | Clock: 6:01):** Played `1A (O)RAD` (22) vs. Optimal `1A (O)RAL` (20). 1A (O)RAD scored 22 points as a minor inaccuracy compared to the optimal ORAL placement.
- **Turn 10 (`?GLNOTV` — Small (1.6%, -9.8 eq) | Clock: 5:02):** Played `N6 GO` (11) vs. Optimal `13A VOLT` (20). N6 GO scored 11 points, missing the chance to contest 13A VOLT for 20 points.
- **Turn 11 (`?HLNTUV` — Small (1.3%) | Clock: 4:43):** Played `13C NTH` (26) vs. Optimal `L3 LUV` (19). 13C NTH scored 26 points, a small inaccuracy compared to L3 LUV.
- **Turn 12 (`?LNUUVV` — Small (1.4%) | Clock: 3:45):** Played `(exch LVVUU)` (0) vs. Optimal `(exch LUUV)` (0). (exch LVVUU) cleared unwanted duplicate vowels and consonants effectively to fix the rack.
- **Turn 13 (`?AEILNO` — Optimal | Clock: 2:06 (Time Trouble)):** Played `10C ALON(G)` (32) vs. Optimal `10C ALON(G)` (32). 10C ALON(G) was played accurately for 32 points while operating under time trouble.
- **Turn 14 (`?AEISVV` — Optimal):** Played `1I SAVVIE(R)` (17) vs. Optimal `C9 V(AR)` (10). 1I SAVVIE(R) converted the pre-endgame rack effectively for 17 points.
- **Turn 15 (`?GT` — Optimal):** Played `7D TeG` (22) vs. Optimal `7D TeG` (22). 7D TeG closed out the board accurately for 22 points in the final endgame phase.
