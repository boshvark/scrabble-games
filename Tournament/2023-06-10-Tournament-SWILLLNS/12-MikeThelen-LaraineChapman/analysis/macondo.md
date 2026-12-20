# Scrabble Game Analysis: Mike Thelen vs. Laraine Chapman

- **Final Score:** Mike Thelen 318 – Laraine Chapman 345
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 15 | 5 | 6.8% | 4/2/4 | 5.80 | 1450 | 2 |

## Final Board

![Final Board](../boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `EINNNOU` | `8H UNION` (12, lv `EN`) | `8H UNION` (12, lv `EN`) | 0.0% | - | 24:30 |
| 2 | MikeThelen | Early (76) | `AEEEENX` | `4J (D)EX` (22, lv `AEEEN`) | `9I E(R)NE` (12, lv `AEEX`) | 3.5% | Medium | 21:56 |
| 3 | MikeThelen | Early (72) | `AEEEEGN` | `7F GANE(V)` (25, lv `EEE`) | `7F GANE(V)` (25, lv `EEE`) | 0.0% | - | 21:21 |
| 4 | MikeThelen | Early (65) | `AAEEEIL` | `(exch EEAAI)` (0) | `10E ALEE` (15, lv `AEI`) | 1.6% | Small | - |
| 5 | MikeThelen | Early (63) | `AAEELRS` | `9J (R)EAL` (9, lv `AERS`) | `10F AE` (13, lv `AELRS`) | 4.3% | Medium | - |
| 6 | MikeThelen | Early (53) | `AEGHRST` | `10C GATHERS` (78) | `10C GATHERS` (78) | 0.0% | - | 14:48 |
| 7 | MikeThelen | Middle (42) | `EMNOOSV` | `1L MO(P)E` (33, lv `NOSV`) | `12D V(R)OOM` (26, lv `ENS`) | 2.0% | Small | 12:19 |
| 8 | MikeThelen | Middle (35) | `KLNOOSV` | `O5 NOOK` (30, lv `LSV`) | `H1 VOLKS` (58, lv `NO`) | 11.3% | Large | - |
| 9 | MikeThelen | Middle (26) | `DLNOSUV` | `C12 (W)UD` (14, lv `LNOSV`) | `C2 VOUD(O)N` (22, lv `LS`) | 13.4% | Large | 7:48 |
| 10 | MikeThelen | Middle (20) | `ELNOSTV` | `E4 V(ET)` (6, lv `ELNOST`) | `N9 SOLVENT` (79) | 38.2% | Large | - |
| 11 | MikeThelen | Middle (14) | `AEILNOS` | `M9 (L)O(Y)AL` (16, lv `EINS`) | `7A LION` (17, lv `AES`) | 2.0% | Small | - |
| 12 | MikeThelen | EarlyPE (7) | `AEEINPS` | `C1 NIP` (29, lv `AEES`) | `C1 NIP` (29, lv `AEES`) | 0.0% | - | 3:02 |
| 13 | MikeThelen | PEG (1) | `ACEEIRS` | `(Pass)` (0, lv `ACEEIRS`) | `H1 RICES` (31, lv `AE`) | 12.5% | Large | ⏱️ 1:03 |
| 14 | MikeThelen | Endgame (0) | `ACEEIRS` | `7B SEA` (29) | `7B SEA` (29) | 0.0% | - | - |
| 15 | MikeThelen | Endgame (0) | `CEIR` | `14E (I)CIER` (13) | `N12 RICE` (16) | +3 pts | Small | - |

---

## High-Level Summary

MikeThelen lost to Laraine Chapman 318-345 in a game featuring multiple severe inaccuracies and an estimated ELO of 1450. The player accumulated four large and two medium mistakes, contributing to a high mistake index of 5.80. Key errors in the middle and pre-endgame phases, including a missed 79-point play and an unforced pass, degraded win equity significantly.

## Key Mistake Patterns & Top Takeaways

1. Prioritize board vision in the mid-game to spot high-scoring defensive and offensive plays like SOLVENT instead of burying power tiles for minimal gain.
2. Manage the clock efficiently to avoid entering the pre-endgame under severe time pressure, which directly caused a zero-point pass on turn 13.
3. Monitor tile tracking closely during the late middle game to ensure power tiles such as V and K are deployed for maximum scoring potential rather than dumped awkwardly.

## Clock & Time-Trouble Review

Clock management deteriorated severely as the game progressed, culminating in time trouble (under 3:00 remaining) by turn 12. Heavy time usage on earlier turns forced a rushed, suboptimal pass on turn 13 with 1:03 remaining.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EINNNOU` — Optimal | Clock: 24:30):** Played `8H UNION` (12) vs. Optimal `8H UNION` (12). Played UNION for 12 points, matching the optimal opening move and maintaining an EN leave.
- **Turn 2 (`AEEEENX` — Medium (3.5%, -8.1 eq) | Clock: 21:56):** Played `4J (D)EX` (22) vs. Optimal `9I E(R)NE` (12). Played (D)EX for 22 points, missing a better exchange or positioning option and costing 3.48% win probability.

  <details>
  <summary>Board on Turn 2 — Optimal: <code>9I E(R)NE</code> (12) | Rack: <code>AEEEENX</code></summary>

  ![Turn 2 Board: 9I E(R)NE](../boards/turn-02-9I-ERNE.svg)

  </details>

- **Turn 3 (`AEEEEGN` — Optimal | Clock: 21:21):** Played `7F GANE(V)` (25) vs. Optimal `7F GANE(V)` (25). Played GANE(V) for 25 points, tying the optimal line and burning off the V while keeping an EEE leave.
- **Turn 4 (`AAEEEIL` — Small (1.6%)):** Played `(exch EEAAI)` (0) vs. Optimal `10E ALEE` (15). Exchanged EEAAI for 0 points, a small inaccuracy compared to playing ALEE for 15 points.
- **Turn 5 (`AAEELRS` — Medium (4.3%, -9.0 eq)):** Played `9J (R)EAL` (9) vs. Optimal `10F AE` (13). Played (R)EAL for 9 points, missing the higher-scoring AE play and losing 4.34% win equity.

  <details>
  <summary>Board on Turn 5 — Optimal: <code>10F AE</code> (13) | Rack: <code>AAEELRS</code></summary>

  ![Turn 5 Board: 10F AE](../boards/turn-05-10F-AE.svg)

  </details>

- **Turn 6 (`AEGHRST` — Optimal | Clock: 14:48):** Played `10C GATHERS` (78) vs. Optimal `10C GATHERS` (78). Played GATHERS for 78 points, executing the optimal bingo cleanly.
- **Turn 7 (`EMNOOSV` — Small (2.0%, -2.6 eq) | Clock: 12:19):** Played `1L MO(P)E` (33) vs. Optimal `12D V(R)OOM` (26). Played MO(P)E for 33 points, a minor deviation from V(R)OOM that cost 2.02% win probability.
- **Turn 8 (`KLNOOSV` — Large (11.3%, -20.9 eq)):** Played `O5 NOOK` (30) vs. Optimal `H1 VOLKS` (58). Played NOOK for 30 points, a large error that missed VOLKS for 58 points and dropped win equity by 11.29%.

  <details>
  <summary>Board on Turn 8 — Optimal: <code>H1 VOLKS</code> (58) | Rack: <code>KLNOOSV</code></summary>

  ![Turn 8 Board: H1 VOLKS](../boards/turn-08-H1-VOLKS.svg)

  </details>

- **Turn 9 (`DLNOSUV` — Large (13.4%, -19.1 eq) | Clock: 7:48):** Played `C12 (W)UD` (14) vs. Optimal `C2 VOUD(O)N` (22). Played (W)UD for 14 points, failing to capitalize on better rack development options like VOUD(O)N.

  <details>
  <summary>Board on Turn 9 — Optimal: <code>C2 VOUD(O)N</code> (22) | Rack: <code>DLNOSUV</code></summary>

  ![Turn 9 Board: C2 VOUD(O)N](../boards/turn-09-C2-VOUDON.svg)

  </details>

- **Turn 10 (`ELNOSTV` — Large (38.2%, -57.5 eq)):** Played `E4 V(ET)` (6) vs. Optimal `N9 SOLVENT` (79). Played V(ET) for 6 points, a severe oversight missing SOLVENT for 79 points that cost 38.22% in win probability.

  <details>
  <summary>Board on Turn 10 — Optimal: <code>N9 SOLVENT</code> (79) | Rack: <code>ELNOSTV</code></summary>

  ![Turn 10 Board: N9 SOLVENT](../boards/turn-10-N9-SOLVENT.svg)

  </details>

- **Turn 11 (`AEILNOS` — Small (2.0%, -5.5 eq)):** Played `M9 (L)O(Y)AL` (16) vs. Optimal `7A LION` (17). Played (L)O(Y)AL for 16 points, a small inaccuracy compared to LION.
- **Turn 12 (`AEEINPS` — Optimal | Clock: 3:02):** Played `C1 NIP` (29) vs. Optimal `C1 NIP` (29). Played NIP for 29 points, matching the optimal pre-endgame move with 3:02 left on the clock.
- **Turn 13 (`ACEEIRS` — Large (12.5%) | Clock: 1:03 (Time Trouble)):** Played `(Pass)` (0) vs. Optimal `H1 RICES` (31). Passed with ACEEIRS under time trouble (1:03 remaining), sacrificing 31 points of equity from RICES.

  <details>
  <summary>Board on Turn 13 — Optimal: <code>H1 RICES</code> (31) | Rack: <code>ACEEIRS</code></summary>

  ![Turn 13 Board: H1 RICES](../boards/turn-13-H1-RICES.svg)

  </details>

- **Turn 14 (`ACEEIRS` — Optimal):** Played `7B SEA` (29) vs. Optimal `7B SEA` (29). Played SEA for 29 points, executing the optimal endgame scoring line.
- **Turn 15 (`CEIR` — Small (+3 pts)):** Played `14E (I)CIER` (13) vs. Optimal `N12 RICE` (16). Played (I)CIER for 13 points, slightly sub-optimal compared to RICE for 16 points.
