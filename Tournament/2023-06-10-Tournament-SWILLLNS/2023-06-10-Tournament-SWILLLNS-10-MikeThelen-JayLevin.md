# Scrabble Game Analysis: Mike Thelen vs. Jay Levin

- **Final Score:** Mike Thelen 387 – Jay Levin 409
- **Lexicon:** `NWL23`
- **Engine:** Macondo `v0.15.0-rc.3-241-gb2e9826c`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 16 | 5 | 2.9% | 5/5/1 | 4.50 | 1612 | 1 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (86) | `EIINOTU` | `8F ETUI` (8, lv `INO`) | `(exch IOU)` (0, lv `EINT`) | 2.7% | Small | 24:15 |
| 3 | MikeThelen | Early (76) | `ADIMNOY` | `H1 MONY` (52, lv `ADI`) | `H1 MONY` (52, lv `ADI`) | 0.0% | - | - |
| 5 | MikeThelen | Early (70) | `ADIIKRV` | `7I KIR` (23, lv `ADIV`) | `7I KIVA` (27, lv `DIR`) | 3.8% | Medium | - |
| 7 | MikeThelen | Early (64) | `AADIRVV` | `9I DIVA` (20, lv `ARV`) | `K2 RAVI(ER)` (18, lv `ADV`) | 2.4% | Small | - |
| 9 | MikeThelen | Early (56) | `AAIRRSV` | `K3 RAV(ER)` (16, lv `AIRS`) | `10L VAR` (17, lv `AIRS`) | 0.9% | Small | 12:59 |
| 11 | MikeThelen | Early (51) | `AAFIRSW` | `K9 (V)AW` (18, lv `AFIRS`) | `K9 (V)AW` (18, lv `AFIRS`) | 0.0% | - | 11:09 |
| 13 | MikeThelen | Middle (46) | `AAEFIRS` | `J9 (I)F` (26) | `4K (A)FAR` (26, lv `AEIS`) | 6.5% | Medium | - |
| 15 | MikeThelen | Middle (38) | `AAEIRSS` | `H12 (H)AES` (21, lv `AIRS`) | `H12 (H)AES` (21, lv `AIRS`) | 0.0% | - | - |
| 17 | MikeThelen | Middle (31) | `AINPRSZ` | `N7 P(H)IZ` (38, lv `ANRS`) | `O12 SPAZ` (59, lv `INR`) | 4.7% | Medium | 6:31 |
| 19 | MikeThelen | Middle (24) | `AEINRSU` | `15A ANURESI(S)` (77) | `15A ANURESI(S)` (77) | 0.0% | - | 6:00 |
| 21 | MikeThelen | Middle (15) | `EEENPTU` | `M11 T(E)PEE` (14, lv `ENU`) | `L1 P(LI)E` (22, lv `EENTU`) | 4.3% | Medium | 4:48 |
| 23 | MikeThelen | EarlyPE (6) | `ENOOOQU` | `D11 QUE(ER)` (28, lv `NOOO`) | `4K (A)N` (10, lv `EOOOQU`) | 9.8% | Large | - |
| 25 | MikeThelen | Endgame (0) | `LNOOOST` | `4J L(A)T` (14) | `4J L(A)T` (14) | 0.0% | - | ⏱️ 1:31 |
| 27 | MikeThelen | Endgame (0) | `NOOOS` | `O5 NOO(N)` (8) | `F10 OS` (20) | +7 pts | Small | - |
| 29 | MikeThelen | Endgame (0) | `OS` | `1G O(MA)` (5) | `O1 OS` (14) | +12 pts | Medium | - |
| 31 | MikeThelen | Endgame (0) | `S` | `11D (Qi)S` (11) | `10J (FA)S` (12) | +1 pts | Small | ⏱️ 0:10 |

---

## High-Level Summary

MikeThelen lost a close 409-387 match against Jay Levin under NWL23 lexicons, registering an estimated Elo of 1612. The player accumulated 5 small, 5 medium, and 1 large mistakes, yielding a 4.5 mistake index and multiple costly inaccuracies. Critical errors in the pre-endgame and endgame phases, including unforced high-tile retention and suboptimal board placements, undermined win probability.

## Key Mistake Patterns & Top Takeaways

1. Manage power tiles and low-probability letter combinations strictly in the pre-endgame, avoiding awkward dumps like dumping raw Q-combinations without tracking exact closing counts.
2. Prioritize board geometry and scoring optimizations in the endgame, as missing small points on short leaves directly surrenders critical spread.
3. Monitor clock allocation closely to prevent rushing terminal endgame decisions, avoiding severe time pressure where precise count-outs are required.

## Clock & Time-Trouble Review

Clock management deteriorated late, culminating in extreme time trouble below three minutes on turns 25 and 31. This forced hurried endgame tracking and contributed directly to sub-optimal terminal placements.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`EIINOTU` — Small (2.7%, -5.9 eq) | Clock: 24:15):** Played `8F ETUI` (8) vs. Optimal `(exch IOU)` (0). Exchanging IOU leaves a balanced EINT leave, making the played light score minor ETUI play a small inaccuracy.
- **Turn 3 (`ADIMNOY` — Optimal):** Played `H1 MONY` (52) vs. Optimal `H1 MONY` (52). MONY correctly balances scoring with a flexible ADI leave.
- **Turn 5 (`ADIIKRV` — Medium (3.8%, -8.4 eq)):** Played `7I KIR` (23) vs. Optimal `7I KIVA` (27). Playing KIR misses the higher-scoring KIVA, dropping equity by failing to secure the optimal tile placement.
- **Turn 7 (`AADIRVV` — Small (2.4%, -5.5 eq)):** Played `9I DIVA` (20) vs. Optimal `K2 RAVI(ER)` (18). DIVA scores decently while managing a heavy vowel-consonant split, though RAVIER was slightly preferred.
- **Turn 9 (`AAIRRSV` — Small (0.9%, -2.3 eq) | Clock: 12:59):** Played `K3 RAV(ER)` (16) vs. Optimal `10L VAR` (17). RAVER repeats similar board positioning choices with a minor equity loss compared to opening a wider line with VAR.
- **Turn 11 (`AAFIRSW` — Optimal | Clock: 11:09):** Played `K9 (V)AW` (18) vs. Optimal `K9 (V)AW` (18). VAW efficiently uses the floating consonant while holding a functional AFIRS leave.
- **Turn 13 (`AAEFIRS` — Medium (6.5%)):** Played `J9 (I)F` (26) vs. Optimal `4K (A)FAR` (26). Playing IF drops win probability compared to AFAR by failing to optimize the vowel-heavy AEIS leave.
- **Turn 15 (`AAEIRSS` — Optimal):** Played `H12 (H)AES` (21) vs. Optimal `H12 (H)AES` (21). HAES cleanly routes through the available hook with a standard tracking leave.
- **Turn 17 (`AINPRSZ` — Medium (4.7%, -8.9 eq) | Clock: 6:31):** Played `N7 P(H)IZ` (38) vs. Optimal `O12 SPAZ` (59). PHIZ scores moderately, but SPAZ extracts significantly more equity and board pressure.
- **Turn 19 (`AEINRSU` — Optimal | Clock: 6:00):** Played `15A ANURESI(S)` (77) vs. Optimal `15A ANURESI(S)` (77). ANURESIS executes the top-engine bingo cleanly, emptying the rack for maximum scoring output.
- **Turn 21 (`EEENPTU` — Medium (4.3%, -6.2 eq) | Clock: 4:48):** Played `M11 T(E)PEE` (14) vs. Optimal `L1 P(LI)E` (22). TEPEE clutters the rack with duplicates; PLIE offers a superior board configuration and score.
- **Turn 23 (`ENOOOQU` — Large (9.8%, -8.5 eq)):** Played `D11 QUE(ER)` (28) vs. Optimal `4K (A)N` (10). Dumping QUEER into a closing bag constitutes a large mistake, mishandling the power tile and bleeding win equity.
- **Turn 25 (`LNOOOST` — Optimal | Clock: 1:31 (Time Trouble)):** Played `4J L(A)T` (14) vs. Optimal `4J L(A)T` (14). LAT forms a baseline endgame shuffle under severe time pressure with 91 seconds remaining.
- **Turn 27 (`NOOOS` — Small (+7 pts)):** Played `O5 NOO(N)` (8) vs. Optimal `F10 OS` (20). NOON misses the defensive block offered by OS, leaking unforced spread.
- **Turn 29 (`OS` — Medium (+12 pts)):** Played `1G O(MA)` (5) vs. Optimal `O1 OS` (14). OMA loses optimal endgame counting equity compared to playing the pure OS placement.
- **Turn 31 (`S` — Small (+1 pts) | Clock: 0:10 (Time Trouble)):** Played `11D (Qi)S` (11) vs. Optimal `10J (FA)S` (12). Playing QiS under ten seconds of remaining clock time marks a scramble finish that concedes final spread.
