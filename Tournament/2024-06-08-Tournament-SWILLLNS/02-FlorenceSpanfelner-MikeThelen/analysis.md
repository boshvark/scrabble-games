# Scrabble Game Analysis: Florence Spanfelner vs. Mike Thelen

- **Final Score:** Florence Spanfelner 394 – Mike Thelen 460
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 12 | 5 | 3.8% | 3/0/4 | 4.60 | 1600 | 1 |
| MAGPIE | MikeThelen | 12 | 4 | 6.7% | 1/1/5 | 5.70 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (82) | `EHLOSTV` | `J6 VO(E)` (14, lv `EHLST`) | 🟡 Small: `7F VOLE` (19, 1.7%) | ✅ Optimal | 23:28 |
| 2 | Early (75) | `EHLOSTW` | `8A THOW` (56, lv `ELS`) | ✅ Optimal | ❌ Large: `8A THEW` (56, 23.3%) | 21:59 |
| 3 | Early (64) | `ACEILSV` | `D1 CALVE(D)` (30, lv `IS`) | 🟡 Small: `D4 VI(D)` (14, 2.7%) | 🟠 Medium: `10G CLAVI` (25, 4.5%) | 18:45 |
| 4 | Early (56) | `DEEISXY` | `1B EX(C)ISED` (51, lv `Y`) | ✅ Optimal (`1B EX(C)IDES`, 51) | 🟡 Small: `1B EX(C)IDES` (51, 0.6%) | 17:50 |
| 5 | Middle (47) | `ABEORSY` | `10G ROSEBAY` (69) | ✅ Optimal | ✅ Optimal | - |
| 6 | Middle (33) | `AAJORTU` | `B10 J(U)RAT` (56, lv `AOU`) | ✅ Optimal | ✅ Optimal | 13:44 |
| 7 | Middle (26) | `AEFIMOU` | `4K MA(Z)E` (39, lv `FIOU`) | ❌ Large: `11J MIAOU` (33, 7.8%) | ❌ Large: `11J MIAOU` (33, 11.5%) | - |
| 8 | Middle (16) | `FIILORU` | `5B LI(E)F` (24, lv `IORU`) | ❌ Large: `11J FILO` (34, 9.8%) | ❌ Large: `11J FILO` (34, 12.8%) | 9:04 |
| 9 | Middle (10) | `EGIORRU` | `11J ROGER` (30, lv `IU`) | ❌ Large: `11J RIGOR` (30, 12.3%) | ❌ Large: `11J RIGOR` (30, 18.7%) | 7:38 |
| 10 | EarlyPE (3) | `?AIIQUW` | `13A (KA)I(N)` (16, lv `?AIQUW`) | ❌ Large: `9M WI(N)` (23, 7.0%) | ❌ Large: `9M WI(N)` (23, 9.4%) | - |
| 11 | PEG (1) | `?AIPQUW` | `12H QUA(Y)s` (61, lv `IPW`) | ✅ Optimal | ✅ Optimal | ⏱️ 1:22 |
| 12 | Endgame (0) | `IPRW` | `8L WIP(E)` (13, lv `R`) | 🟡 Small: `9M PW(N)` (22, +7 pts) | 🟡 Suboptimal: `9M PW(N)` (22, +7 pts) | - |

---

## High-Level Summary

Mike Thelen lost to Florence Spanfelner 460-394 in a NWL23 game characterized by multiple costly inaccuracies across both engines. Macondo estimated an Elo of 1600 with a 4.60 mistake index and three large errors, while MAGPIE recorded a 5.70 mistake index with five large mistakes. The outcome was heavily impacted by an unchallenged phony and several suboptimal middle-game leave and endgame transitions.

## Key Mistake Patterns & Top Takeaways

1. Verify spelling and lexical validity strictly before committing high-scoring plays to avoid catastrophic zero-score penalties from unchallenged phonies.
2. Prioritize optimal leave management in the middle game by avoiding heavy consonant-vowel imbalances like retaining IORU or FIOU when better board configurations exist.
3. Maintain precise tile tracking and efficient clock management entering the pre-endgame phase to execute clean out-plays rather than leaking equity on minor scores.

## Clock & Time-Trouble Review

Clock times were recorded down to 1:22 remaining, indicating comfortable time usage for the majority of the match. However, the player entered time trouble on turn 11 with 1:22 left, though no specific time-trouble mistakes were flagged on that particular optimal play.

## Turn-by-Turn Coaching Notes

### Turn 1 (`EHLOSTV` — Early, Bag: 82 | Clock: 23:28)

- **Played:** `J6 VO(E)` (14, lv `EHLST`) — Macondo: 🟡 Small (1.7%, -3.9 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `7F VOLE` (19, lv `HST`)
- **Optimal (MAGPIE):** `J6 VO(E)` (14, lv `EHLST`)
- **Coaching:** Macondo prefers 7F VOLE for 19 points and a better leave, while MAGPIE rates J6 VO(E) as optimal; the small difference in equity reflects minor opening tempo choices.

<details>
<summary>Boards on Turn 1 — Macondo: <code>7F VOLE</code> (19) | MAGPIE: <code>J6 VO(E)</code> (14) | Rack: <code>EHLOSTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

**Macondo Optimal:** `7F VOLE` (19)

![Turn 1 Board (Macondo): 7F VOLE](./boards/turn-01-7F-VOLE.svg)

**MAGPIE Optimal:** `J6 VO(E)` (14)

![Turn 1 Board (MAGPIE): J6 VO(E)](./boards/turn-01-J6-VOE.svg)

</details>

### Turn 2 (`EHLOSTW` — Early, Bag: 75 | Clock: 21:59)

- **Played:** `8A THOW` (56, lv `ELS`) — Macondo: ✅ Optimal | MAGPIE: ❌ Large (23.3%)
- **Optimal (Macondo):** `8A THOW` (56, lv `ELS`)
- **Optimal (MAGPIE):** `8A THEW` (56, lv `LOS`)
- **Coaching:** MAGPIE flags 8A THOW as an unchallenged phony scoring 0 points, whereas Macondo scores it at face value; this discrepancy heavily penalizes the move as a large mistake due to the lost score.

<details>
<summary>Boards on Turn 2 — Macondo: <code>8A THOW</code> (56) | MAGPIE: <code>8A THEW</code> (56) | Rack: <code>EHLOSTW</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `8A THOW` (56)

![Turn 2 Board (Macondo): 8A THOW](./boards/turn-02-8A-THOW.svg)

**MAGPIE Optimal:** `8A THEW` (56)

![Turn 2 Board (MAGPIE): 8A THEW](./boards/turn-02-8A-THEW.svg)

</details>

### Turn 3 (`ACEILSV` — Early, Bag: 64 | Clock: 18:45)

- **Played:** `D1 CALVE(D)` (30, lv `IS`) — Macondo: 🟡 Small (2.7%, -5.7 eq) | MAGPIE: 🟠 Medium (4.5%)
- **Optimal (Macondo):** `D4 VI(D)` (14, lv `ACELS`)
- **Optimal (MAGPIE):** `10G CLAVI` (25, lv `ES`)
- **Coaching:** D1 CALVE(D) is played for 30 points, with MAGPIE preferring 10G CLAVI and Macondo suggesting D4 VI(D) for different leave and board structure equities.

<details>
<summary>Boards on Turn 3 — Macondo: <code>D4 VI(D)</code> (14) | MAGPIE: <code>10G CLAVI</code> (25) | Rack: <code>ACEILSV</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

**Macondo Optimal:** `D4 VI(D)` (14)

![Turn 3 Board (Macondo): D4 VI(D)](./boards/turn-03-D4-VID.svg)

**MAGPIE Optimal:** `10G CLAVI` (25)

![Turn 3 Board (MAGPIE): 10G CLAVI](./boards/turn-03-10G-CLAVI.svg)

</details>

### Turn 4 (`DEEISXY` — Early, Bag: 56 | Clock: 17:50)

- **Played:** `1B EX(C)ISED` (51, lv `Y`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (0.6%, -1.2 eq)
- **Optimal:** `1B EX(C)IDES` (51, lv `Y`)
- **Coaching:** Both engines agree that 1B EX(C)ISED is virtually identical to the optimal 1B EX(C)IDES, successfully cashing in the X tile while keeping the Y.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>1B EX(C)IDES</code> (51) | Rack: <code>DEEISXY</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: 1B EX(C)IDES](./boards/turn-04-1B-EXCIDES.svg)

</details>

### Turn 5 (`ABEORSY` — Middle, Bag: 47)

- **Played:** `10G ROSEBAY` (69) — ✅ Optimal
- **Optimal:** `10G ROSEBAY` (69)
- **Coaching:** 10G ROSEBAY is unanimously evaluated as optimal, efficiently dumping the entire rack for 69 points.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>10G ROSEBAY</code> (69) | Rack: <code>ABEORSY</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: 10G ROSEBAY](./boards/turn-05-10G-ROSEBAY.svg)

</details>

### Turn 6 (`AAJORTU` — Middle, Bag: 33 | Clock: 13:44)

- **Played:** `B10 J(U)RAT` (56, lv `AOU`) — ✅ Optimal
- **Optimal:** `B10 J(U)RAT` (56, lv `AOU`)
- **Coaching:** B10 J(U)RAT is fully agreed upon by both engines as the optimal use of the J tile, retaining AOU.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>B10 J(U)RAT</code> (56) | Rack: <code>AAJORTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: B10 J(U)RAT](./boards/turn-06-B10-JURAT.svg)

</details>

### Turn 7 (`AEFIMOU` — Middle, Bag: 26)

- **Played:** `4K MA(Z)E` (39, lv `FIOU`) — Macondo: ❌ Large (7.8%, -15.8 eq) | MAGPIE: ❌ Large (11.5%)
- **Optimal:** `11J MIAOU` (33, lv `EF`)
- **Coaching:** 4K MA(Z)E is flagged by both engines as a large mistake compared to the optimal 11J MIAOU, severely damaging win probability and leave equity.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>11J MIAOU</code> (33) | Rack: <code>AEFIMOU</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: 11J MIAOU](./boards/turn-07-11J-MIAOU.svg)

</details>

### Turn 8 (`FIILORU` — Middle, Bag: 16 | Clock: 9:04)

- **Played:** `5B LI(E)F` (24, lv `IORU`) — Macondo: ❌ Large (9.8%, -14.7 eq) | MAGPIE: ❌ Large (12.8%)
- **Optimal:** `11J FILO` (34, lv `IRU`)
- **Coaching:** Both engines penalize 5B LI(E)F as a large mistake, agreeing that 11J FILO preserves a superior leave.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>11J FILO</code> (34) | Rack: <code>FIILORU</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: 11J FILO](./boards/turn-08-11J-FILO.svg)

</details>

### Turn 9 (`EGIORRU` — Middle, Bag: 10 | Clock: 7:38)

- **Played:** `11J ROGER` (30, lv `IU`) — Macondo: ❌ Large (12.3%, -14.0 eq) | MAGPIE: ❌ Large (18.7%, -12.8 eq)
- **Optimal:** `11J RIGOR` (30, lv `EU`)
- **Coaching:** 11J ROGER is rated as a large mistake by both engines, which prefer 11J RIGOR for better leave equity.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>11J RIGOR</code> (30) | Rack: <code>EGIORRU</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: 11J RIGOR](./boards/turn-09-11J-RIGOR.svg)

</details>

### Turn 10 (`?AIIQUW` — EarlyPE, Bag: 3)

- **Played:** `13A (KA)I(N)` (16, lv `?AIQUW`) — Macondo: ❌ Large (7.0%, -29.2 eq) | MAGPIE: ❌ Large (9.4%)
- **Optimal:** `9M WI(N)` (23, lv `?AIQU`)
- **Coaching:** Both engines agree that 13A (KA)I(N) is a large mistake compared to the optimal 9M WI(N), dropping significant equity in the pre-endgame.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>9M WI(N)</code> (23) | Rack: <code>?AIIQUW</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: 9M WI(N)](./boards/turn-10-9M-WIN.svg)

</details>

### Turn 11 (`?AIPQUW` — PEG, Bag: 1 | Clock: ⏱️ 1:22)

- **Played:** `12H QUA(Y)s` (61, lv `IPW`) — ✅ Optimal
- **Optimal:** `12H QUA(Y)s` (61, lv `IPW`)
- **Coaching:** Both engines validate 12H QUA(Y)s as the optimal play for 61 points, efficiently utilizing the blank and power tiles under time pressure.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>12H QUA(Y)s</code> (61) | Rack: <code>?AIPQUW</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: 12H QUA(Y)s](./boards/turn-11-12H-QUAYs.svg)

</details>

### Turn 12 (`IPRW` — Endgame, Bag: 0)

- **Played:** `8L WIP(E)` (13, lv `R`) — Macondo: 🟡 Small (+7 pts) | MAGPIE: 🟡 Suboptimal (+7 pts, -7.0 eq)
- **Optimal:** `9M PW(N)` (22, lv `IR`)
- **Coaching:** Both engines note that 8L WIP(E) is suboptimal compared to 9M PW(N), leaking minor points and leaving suboptimal tiles in the final endgame transition.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>9M PW(N)</code> (22) | Rack: <code>IPRW</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: 9M PW(N)](./boards/turn-12-9M-PWN.svg)

</details>
