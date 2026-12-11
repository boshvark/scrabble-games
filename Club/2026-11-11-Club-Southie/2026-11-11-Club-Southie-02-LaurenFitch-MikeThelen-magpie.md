# Scrabble Game Analysis: Lauren Fitch vs. Mike Thelen

- **Final Score:** Lauren Fitch 367 – Mike Thelen 511
- **Lexicon:** `WOW24`
- **Engine:** `MAGPIE`

## Engine Summary

| Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MikeThelen | 12 | 10 | 0.3% | 0/1/0 | 0.50 | - | 0 |

## Turn-by-Turn Engine Breakdown

| Turn | Player | Phase (Bag) | Rack | Played | Optimal | Loss | Mistake | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | MikeThelen | Early (79) | `ABCINNS` | `C7 C(A)NNABIS` (82) | `C7 C(A)NNABIS` (82) | 0.0% | - | - |
| 2 | MikeThelen | Early (66) | `BDIITUY` | `10F YID` (31, lv `BITU`) | `10F YID` (31, lv `BITU`) | 0.0% | - | - |
| 3 | MikeThelen | Early (62) | `ABEIOTU` | `A7 BOEU(F)` (30, lv `AIT`) | `A7 BOEU(F)` (30, lv `AIT`) | 0.0% | - | 19:00 |
| 4 | MikeThelen | Early (53) | `AAEIRST` | `12F ASTERIA` (76) | `12F ASTERIA` (76) | 0.0% | - | 18:00 |
| 5 | MikeThelen | Middle (43) | `EEILTUZ` | `J12 (R)EZ` (32, lv `EILTU`) | `14A LI(S)TEE` (38, lv `UZ`) | 3.2% | Medium | 16:00 |
| 6 | MikeThelen | Middle (34) | `EILOPTU` | `K3 U(n)POLITE` (68) | `K3 U(n)POLITE` (68) | 0.0% | - | 15:00 |
| 7 | MikeThelen | Middle (24) | `OORSTWW` | `M9 WORST` (32, lv `OW`) | `7E WOW` (39, lv `ORST`) | 0.3% | None | 12:00 |
| 8 | MikeThelen | Middle (17) | `EGIOSWX` | `7E GOX` (51) | `14A WI(S)` (34, lv `EGOSX`) | 0.0% | - | - |
| 9 | MikeThelen | Middle (12) | `AAEEISW` | `N9 EWE` (34) | `14A WI(S)` (34, lv `AAEES`) | 0.0% | - | - |
| 10 | MikeThelen | EarlyPE (5) | `AADHIIS` | `O7 HID` (28, lv `AAIS`) | `O11 DASHI` (34, lv `AI`) | 0.0% | - | - |
| 11 | MikeThelen | Endgame (0) | `AAIMSTY` | `N14 MA` (19, lv `AISTY`) | `N14 YA` (23, lv `AIMST`) | 0.0% | - | - |
| 12 | MikeThelen | Endgame (0) | `AISTY` | `D10 A(N)Y` (28, lv `IST`) | `D10 A(N)Y` (28, lv `IST`) | 0.0% | - | - |

---

## High-Level Summary

Mike Thelen defeated Lauren Fitch 511 to 367 in a game featuring 10 optimal moves out of 12 turns. Engine metrics indicate an average win probability loss of 0.002925 and a mistake index of 0.5, driven by one medium error on turn 5. Overall execution maintained a high standard of board control and conversion.

## Key Mistake Patterns & Top Takeaways

1. Prioritize candidate plays that dump awkward power tiles or strict leaves over immediate scoring when board positioning allows, as seen on turn 5 where playing LI(S)TEE was superior to REZ.
2. Maintain strict endgame tile tracking to ensure maximum scoring conversion on terminal plays, such as evaluating YA over MA on turn 11.
3. Manage clock reserves efficiently across the middle phase to avoid compounding pressure during critical pre-endgame transitions.

## Clock & Time-Trouble Review

Clock usage was steady through the early and middle phases with no recorded instances of time trouble below the 3:00 threshold. Time spent peaked at 180 seconds on turn 7 without inducing major errors.

## Turn-by-Turn Coaching Notes

- **Turn 1 (`ABCINNS` — Optimal):** Played `C7 C(A)NNABIS` (82) vs. Optimal `C7 C(A)NNABIS` (82). Played C7 C(A)NNABIS for 82 points, instantly establishing dominance with a heavy scoring opening play that left an empty rack.
- **Turn 2 (`BDIITUY` — Optimal):** Played `10F YID` (31) vs. Optimal `10F YID` (31). Played 10F YID for 31 points, dumping the redundant vowel/consonant mix while retaining BITU for structural flexibility.
- **Turn 3 (`ABEIOTU` — Optimal | Clock: 19:00):** Played `A7 BOEU(F)` (30) vs. Optimal `A7 BOEU(F)` (30). Played A7 BOEU(F) for 30 points, dumping off-center weight while keeping AIT to fish for letters.
- **Turn 4 (`AAEIRST` — Optimal | Clock: 18:00):** Played `12F ASTERIA` (76) vs. Optimal `12F ASTERIA` (76). Played 12F ASTERIA for 76 points, executing the clear top-engine bingo candidate and emptying the rack cleanly.
- **Turn 5 (`EEILTUZ` — Medium (3.2%, -8.1 eq) | Clock: 16:00):** Played `J12 (R)EZ` (32) vs. Optimal `14A LI(S)TEE` (38). Played J12 (R)EZ for 32 points, which was a medium mistake; the engine favored 14A LI(S)TEE for 38 points to manage the UZ leave better.
- **Turn 6 (`EILOPTU` — Optimal | Clock: 15:00):** Played `K3 U(n)POLITE` (68) vs. Optimal `K3 U(n)POLITE` (68). Played K3 U(n)POLITE for 68 points, correctly executing the optimal bingo to capitalize on an open board lane.
- **Turn 7 (`OORSTWW` — None (0.3%, -7.8 eq) | Clock: 12:00):** Played `M9 WORST` (32) vs. Optimal `7E WOW` (39). Played M9 WORST for 32 points, securing safe scoring while retaining OW over the slightly superior 7E WOW.
- **Turn 8 (`EGIOSWX` — Optimal):** Played `7E GOX` (51) vs. Optimal `14A WI(S)` (34). Played 7E GOX for 51 points, capturing a solid intersection score with a compact leave.
- **Turn 9 (`AAEEISW` — Optimal):** Played `N9 EWE` (34) vs. Optimal `14A WI(S)` (34). Played N9 EWE for 34 points, maintaining position and sorting the heavy vowel-heavy rack.
- **Turn 10 (`AADHIIS` — Optimal):** Played `O7 HID` (28) vs. Optimal `O11 DASHI` (34). Played O7 HID for 28 points as the pre-endgame phase tightened the available scoring zones.
- **Turn 11 (`AAIMSTY` — Optimal):** Played `N14 MA` (19) vs. Optimal `N14 YA` (23). Played N14 MA for 19 points in the endgame, foregoing the optimal YA for 23 points which cost a small margin of spread.
- **Turn 12 (`AISTY` — Optimal):** Played `D10 A(N)Y` (28) vs. Optimal `D10 A(N)Y` (28). Played D10 A(N)Y for 28 points, executing the precise closing move to finalize the board.
