# Scrabble Game Analysis: Carla Cree vs. Mike Thelen

- **Final Score:** Carla Cree 424 – Mike Thelen 285
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 14 | 2 | 3.2% | 5/5/2 | 5.50 | 1487 | 1 |
| MAGPIE | MikeThelen | 14 | 3 | 2.9% | 3/3/2 | 4.10 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (79) | `AEIIIOT` | `J6 OI(D)IA` (10, lv `EIT`) | ✅ Optimal | ✅ Optimal | - |
| 2 | Early (75) | `AEIIIOT` | `F7 I(N)IA` (6, lv `EIOT`) | 🟡 Small: `(exch IIIO)` (0, 0.5%) | ✅ Optimal | 23:24 |
| 3 | Early (68) | `?EIOPTU` | `L4 PITEOUs` (70) | 🟠 Medium: `14H wIPEOUT` (84, 6.3%) | ❌ Large: `14H wIPEOUT` (84, 7.8%) | 21:38 |
| 4 | Early (54) | `AACFNRY` | `M3 CANARY` (40, lv `F`) | ✅ Optimal | 🟡 Suboptimal: `H11 F(O)RAY` (33, 0.4%) | 19:13 |
| 5 | Middle (43) | `FJLNPQS` | `(Pass)` (0, lv `FJLNPQS`) | ❌ Large: `(exch FLNPQ)` (0, 12.8%) | ❌ Large: `M11 P(E)LF` (18, 12.8%) | - |
| 6 | Middle (41) | `FJLNPQS` | `6L (TA)J` (26, lv `FLNPQS`) | 🟡 Small: `(exch FLNPQ)` (0, 2.8%) | 🟡 Small: `7I F(I)L(ER)` (21, 1.3%) | 18:25 |
| 7 | Middle (36) | `EFLNPQS` | `M11 P(E)LF` (18, lv `ENQS`) | 🟠 Medium: `14J PELFS` (38, 3.5%) | 🟠 Medium: `14J PELFS` (38, 5.5%) | 16:19 |
| 8 | Middle (32) | `ENQSSTY` | `15M STY` (28, lv `ENQS`) | 🟡 Small: `14C STEY` (27, 1.4%) | 🟡 Small: `14C STEY` (27, 2.8%) | 14:35 |
| 9 | Middle (25) | `EENOQSU` | `I2 QUEEN` (17, lv `OS`) | 🟠 Medium: `O12 QUE(Y)` (26, 5.5%) | 🟠 Medium: `O12 QUE(Y)` (26, 5.7%) | 10:30 |
| 10 | Middle (18) | `DDLLMOS` | `13B L(AN)D` (5, lv `DLMOS`) | 🟠 Medium: `4H D(E)` (5, 4.8%) | 🟠 Medium: `14H (E)MOS` (23, 3.6%) | - |
| 11 | Middle (10) | `DELMOSW` | `10F (A)W` (5, lv `DELMOS`) | 🟡 Small: `H3 MOW` (21, 0.6%) | 🟡 Small: `H3 MOW` (21, 0.8%) | - |
| 12 | EarlyPE (6) | `DEHLMOS` | `14A SOL` (23, lv `DEHM`) | 🟠 Medium: `14A SOH` (32, 0.4%) | ✅ Optimal (`N9 MHOS`, 29) | - |
| 13 | Endgame (0) | `DEHIMRW` | `J1 HID` (28, lv `EMRW`) | ❌ Large: `J1 MID` (27, +20 pts) | 🟡 Suboptimal: `J1 MID` (27, +20 pts) | - |
| 14 | Endgame (0) | `EMRW` | `O1 (T)ERM` (9, lv `W`) | 🟡 Small: `B9 WE` (16, +7 pts) | 🟡 Suboptimal: `B9 WE` (16, +7 pts) | - |

---

## High-Level Summary

Mike Thelen defeated Carla Cree 424 to 285 in a 14-turn game, but engine metrics indicate multiple costly inaccuracies. Macondo assessed a 5.50 mistake index with an estimated ELO of 1487, featuring 5 small, 5 medium, and 2 large mistakes, while MAGPIE recorded 3 small, 3 medium, and 2 large mistakes. The outcome was heavily influenced by midgame structural errors and inefficient tile management rather than high-level tactical execution.

## Key Mistake Patterns & Top Takeaways

1. Prioritize bingo conversions and high-scoring lines over defensive dumps, as missed opportunities like failing to play wIPEOUT cost significant equity.
2. Avoid dead-tile passes or passive development; exchanging poor combinations such as FLNPQ is mandatory to maintain win probability.
3. Manage pre-endgame tracking and scoring tightly to avoid leaving crucial points on the board during endgame transitions.

## Clock & Time-Trouble Review

Clock times were recorded down to 10:30 remaining before stopping for the final turns, showing adequate time management throughout the early and middle phases. No time-trouble mistakes occurred under the 3:00 threshold.

## Turn-by-Turn Coaching Notes

### Turn 1 (`AEIIIOT` — Early, Bag: 79)

- **Played:** `J6 OI(D)IA` (10, lv `EIT`) — ✅ Optimal
- **Optimal:** `J6 OI(D)IA` (10, lv `EIT`)
- **Coaching:** Both engines agree that playing J6 OI(D)IA for 10 points with an EIT leave is optimal.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>J6 OI(D)IA</code> (10) | Rack: <code>AEIIIOT</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: J6 OI(D)IA](./boards/turn-01-J6-OIDIA.svg)

</details>

### Turn 2 (`AEIIIOT` — Early, Bag: 75 | Clock: 23:24)

- **Played:** `F7 I(N)IA` (6, lv `EIOT`) — Macondo: 🟡 Small (0.5%, -0.2 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `(exch IIIO)` (0, lv `AET`)
- **Optimal (MAGPIE):** `F7 I(N)IA` (6, lv `EIOT`)
- **Coaching:** Macondo prefers exchanging IIIO to improve the AET leave, penalizing F7 I(N)IA as a small mistake, while MAGPIE ranks it as optimal.

<details>
<summary>Boards on Turn 2 — Macondo: <code>(exch IIIO)</code> (0) | MAGPIE: <code>F7 I(N)IA</code> (6) | Rack: <code>AEIIIOT</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `(exch IIIO)` (0)

![Turn 2 Board (Macondo): (exch IIIO)](./boards/turn-02-exch-IIIO.svg)

**MAGPIE Optimal:** `F7 I(N)IA` (6)

![Turn 2 Board (MAGPIE): F7 I(N)IA](./boards/turn-02-F7-INIA.svg)

</details>

### Turn 3 (`?EIOPTU` — Early, Bag: 68 | Clock: 21:38)

- **Played:** `L4 PITEOUs` (70) — Macondo: 🟠 Medium (6.3%, -12.5 eq) | MAGPIE: ❌ Large (7.8%)
- **Optimal:** `14H wIPEOUT` (84)
- **Coaching:** Both engines flag L4 PITEOUs as a major error, missing the superior 14H wIPEOUT bingo.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>14H wIPEOUT</code> (84) | Rack: <code>?EIOPTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: 14H wIPEOUT](./boards/turn-03-14H-wIPEOUT.svg)

</details>

### Turn 4 (`AACFNRY` — Early, Bag: 54 | Clock: 19:13)

- **Played:** `M3 CANARY` (40, lv `F`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.4%, +1.7 eq)
- **Optimal (Macondo):** `M3 CANARY` (40, lv `F`)
- **Optimal (MAGPIE):** `H11 F(O)RAY` (33, lv `ACN`)
- **Coaching:** Macondo rates M3 CANARY as optimal, while MAGPIE prefers H11 F(O)RAY by a narrow margin.

<details>
<summary>Boards on Turn 4 — Macondo: <code>M3 CANARY</code> (40) | MAGPIE: <code>H11 F(O)RAY</code> (33) | Rack: <code>AACFNRY</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Macondo Optimal:** `M3 CANARY` (40)

![Turn 4 Board (Macondo): M3 CANARY](./boards/turn-04-M3-CANARY.svg)

**MAGPIE Optimal:** `H11 F(O)RAY` (33)

![Turn 4 Board (MAGPIE): H11 F(O)RAY](./boards/turn-04-H11-FORAY.svg)

</details>

### Turn 5 (`FJLNPQS` — Middle, Bag: 43)

- **Played:** `(Pass)` (0, lv `FJLNPQS`) — Macondo: ❌ Large (12.8%, -41.1 eq) | MAGPIE: ❌ Large (12.8%)
- **Optimal (Macondo):** `(exch FLNPQ)` (0, lv `JS`)
- **Optimal (MAGPIE):** `M11 P(E)LF` (18, lv `JNQS`)
- **Coaching:** Both engines penalize (Pass) as a severe large mistake, noting that exchanging FLNPQ or playing M11 P(E)LF was necessary.

<details>
<summary>Boards on Turn 5 — Macondo: <code>(exch FLNPQ)</code> (0) | MAGPIE: <code>M11 P(E)LF</code> (18) | Rack: <code>FJLNPQS</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

**Macondo Optimal:** `(exch FLNPQ)` (0)

![Turn 5 Board (Macondo): (exch FLNPQ)](./boards/turn-05-exch-FLNPQ.svg)

**MAGPIE Optimal:** `M11 P(E)LF` (18)

![Turn 5 Board (MAGPIE): M11 P(E)LF](./boards/turn-05-M11-PELF.svg)

</details>

### Turn 6 (`FJLNPQS` — Middle, Bag: 41 | Clock: 18:25)

- **Played:** `6L (TA)J` (26, lv `FLNPQS`) — Macondo: 🟡 Small (2.8%, -5.7 eq) | MAGPIE: 🟡 Small (1.3%)
- **Optimal (Macondo):** `(exch FLNPQ)` (0, lv `JS`)
- **Optimal (MAGPIE):** `7I F(I)L(ER)` (21, lv `JNPQS`)
- **Coaching:** Playing 6L (TA)J retains the heavy FLNPQS rack, which Macondo and MAGPIE both rate as suboptimal compared to an exchange.

<details>
<summary>Boards on Turn 6 — Macondo: <code>(exch FLNPQ)</code> (0) | MAGPIE: <code>7I F(I)L(ER)</code> (21) | Rack: <code>FJLNPQS</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

**Macondo Optimal:** `(exch FLNPQ)` (0)

![Turn 6 Board (Macondo): (exch FLNPQ)](./boards/turn-06-exch-FLNPQ.svg)

**MAGPIE Optimal:** `7I F(I)L(ER)` (21)

![Turn 6 Board (MAGPIE): 7I F(I)L(ER)](./boards/turn-06-7I-FILER.svg)

</details>

### Turn 7 (`EFLNPQS` — Middle, Bag: 36 | Clock: 16:19)

- **Played:** `M11 P(E)LF` (18, lv `ENQS`) — Macondo: 🟠 Medium (3.5%, -9.7 eq) | MAGPIE: 🟠 Medium (5.5%, -15.0 eq)
- **Optimal:** `14J PELFS` (38, lv `NQ`)
- **Coaching:** Both engines agree that M11 P(E)LF is a medium mistake, preferring 14J PELFS for higher scoring and a better NQ leave.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>14J PELFS</code> (38) | Rack: <code>EFLNPQS</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: 14J PELFS](./boards/turn-07-14J-PELFS.svg)

</details>

### Turn 8 (`ENQSSTY` — Middle, Bag: 32 | Clock: 14:35)

- **Played:** `15M STY` (28, lv `ENQS`) — Macondo: 🟡 Small (1.4%, -5.9 eq) | MAGPIE: 🟡 Small (2.8%)
- **Optimal:** `14C STEY` (27, lv `NQS`)
- **Coaching:** Both engines evaluate 15M STY as a small inaccuracy, preferring 14C STEY.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>14C STEY</code> (27) | Rack: <code>ENQSSTY</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: 14C STEY](./boards/turn-08-14C-STEY.svg)

</details>

### Turn 9 (`EENOQSU` — Middle, Bag: 25 | Clock: 10:30)

- **Played:** `I2 QUEEN` (17, lv `OS`) — Macondo: 🟠 Medium (5.5%, -9.3 eq) | MAGPIE: 🟠 Medium (5.7%, -6.3 eq)
- **Optimal:** `O12 QUE(Y)` (26, lv `ENOS`)
- **Coaching:** Both engines agree that I2 QUEEN is a medium mistake, missing O12 QUE(Y) for better scoring and structure.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>O12 QUE(Y)</code> (26) | Rack: <code>EENOQSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: O12 QUE(Y)](./boards/turn-09-O12-QUEY.svg)

</details>

### Turn 10 (`DDLLMOS` — Middle, Bag: 18)

- **Played:** `13B L(AN)D` (5, lv `DLMOS`) — Macondo: 🟠 Medium (4.8%, -18.1 eq) | MAGPIE: 🟠 Medium (3.6%)
- **Optimal (Macondo):** `4H D(E)` (5, lv `DLLMOS`)
- **Optimal (MAGPIE):** `14H (E)MOS` (23, lv `DDLL`)
- **Coaching:** Macondo prefers 4H D(E) while MAGPIE favors 14H (E)MOS; both engines classify 13B L(AN)D as a medium mistake.

<details>
<summary>Boards on Turn 10 — Macondo: <code>4H D(E)</code> (5) | MAGPIE: <code>14H (E)MOS</code> (23) | Rack: <code>DDLLMOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `4H D(E)` (5)

![Turn 10 Board (Macondo): 4H D(E)](./boards/turn-10-4H-DE.svg)

**MAGPIE Optimal:** `14H (E)MOS` (23)

![Turn 10 Board (MAGPIE): 14H (E)MOS](./boards/turn-10-14H-EMOS.svg)

</details>

### Turn 11 (`DELMOSW` — Middle, Bag: 10)

- **Played:** `10F (A)W` (5, lv `DELMOS`) — Macondo: 🟡 Small (0.6%, -13.0 eq) | MAGPIE: 🟡 Small (0.8%)
- **Optimal:** `H3 MOW` (21, lv `DELS`)
- **Coaching:** Both engines agree that 10F (A)W is a small mistake, preferring H3 MOW for better scoring.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>H3 MOW</code> (21) | Rack: <code>DELMOSW</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: H3 MOW](./boards/turn-11-H3-MOW.svg)

</details>

### Turn 12 (`DEHLMOS` — EarlyPE, Bag: 6)

- **Played:** `14A SOL` (23, lv `DEHM`) — Macondo: 🟠 Medium (0.4%, -8.1 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `14A SOH` (32, lv `DELM`)
- **Optimal (MAGPIE):** `N9 MHOS` (29, lv `DEL`)
- **Coaching:** Macondo flags 14A SOL as a medium mistake in favor of 14A SOH, while MAGPIE rates it as optimal over N9 MHOS.

<details>
<summary>Boards on Turn 12 — Macondo: <code>14A SOH</code> (32) | MAGPIE: <code>N9 MHOS</code> (29) | Rack: <code>DEHLMOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

**Macondo Optimal:** `14A SOH` (32)

![Turn 12 Board (Macondo): 14A SOH](./boards/turn-12-14A-SOH.svg)

**MAGPIE Optimal:** `N9 MHOS` (29)

![Turn 12 Board (MAGPIE): N9 MHOS](./boards/turn-12-N9-MHOS.svg)

</details>

### Turn 13 (`DEHIMRW` — Endgame, Bag: 0)

- **Played:** `J1 HID` (28, lv `EMRW`) — Macondo: ❌ Large (+20 pts) | MAGPIE: 🟡 Suboptimal (+20 pts, -20.0 eq)
- **Optimal:** `J1 MID` (27, lv `EHRW`)
- **Coaching:** Both engines note that J1 HID is slightly suboptimal compared to J1 MID.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>J1 MID</code> (27) | Rack: <code>DEHIMRW</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: J1 MID](./boards/turn-13-J1-MID.svg)

</details>

### Turn 14 (`EMRW` — Endgame, Bag: 0)

- **Played:** `O1 (T)ERM` (9, lv `W`) — Macondo: 🟡 Small (+7 pts) | MAGPIE: 🟡 Suboptimal (+7 pts, -7.0 eq)
- **Optimal:** `B9 WE` (16, lv `MR`)
- **Coaching:** Both engines indicate that O1 (T)ERM misses the better endgame placement at B9 WE.

<details>
<summary>Board on Turn 14 — Optimal (Macondo & MAGPIE): <code>B9 WE</code> (16) | Rack: <code>EMRW</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

![Turn 14 Board: B9 WE](./boards/turn-14-B9-WE.svg)

</details>
