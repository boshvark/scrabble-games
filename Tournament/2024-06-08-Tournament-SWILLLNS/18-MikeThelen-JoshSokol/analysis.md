# Scrabble Game Analysis: Mike Thelen vs. Josh Sokol

- **Final Score:** Mike Thelen 333 – Josh Sokol 432
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 14 | 5 | 5.7% | 1/5/3 | 5.70 | 1462 | 1 |
| MAGPIE | MikeThelen | 14 | 3 | 6.5% | 1/3/6 | 7.70 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `AIINRTT` | `8G TI` (4, lv `AINRT`) | ✅ Optimal | 🟠 Medium: `(exch IT)` (0, 6.8%) | 24:15 |
| 2 | Early (81) | `ACGINRT` | `9E CRATING` (69) | ✅ Optimal | ✅ Optimal | 23:42 |
| 3 | Early (67) | `AAENORR` | `8K ARENA` (21, lv `OR`) | 🟠 Medium: `D11 OAR` (17, 3.7%) | 🟠 Medium: `D12 OAR` (16, 3.6%) | 22:06 |
| 4 | Early (59) | `DLNORTZ` | `13C D(WE)LT` (20, lv `NORZ`) | 🟠 Medium: `C12 DOLT` (28, 5.9%) | ❌ Large: `C12 DOLT` (28, 9.9%) | 20:29 |
| 5 | Early (53) | `DENORVZ` | `8A DOZE(N)` (48, lv `NRV`) | ✅ Optimal (`N4 EVZO(NE)`, 38) | 🟠 Medium: `N4 EVZO(NE)` (38, 3.1%) | 19:26 |
| 6 | Middle (45) | `AMNORTV` | `K7 V(AG)RANT` (22, lv `MO`) | ❌ Large: `K4 MART(AG)ON` (44, 8.6%) | ❌ Large: `12A VRO(OM)` (18, 10.2%) | - |
| 7 | Middle (38) | `AEEIMOS` | `7M MOS` (32, lv `AEEI`) | 🟠 Medium: `C8 (Z)OEA` (19, 3.9%) | ❌ Large: `C8 (Z)OEA` (19, 9.0%) | 15:21 |
| 8 | Middle (30) | `AEEIIOU` | `(exch EIIOU)` (0, lv `AE`) | 🟡 Small: `13I OU(T)IE` (12, 2.0%) | 🟡 Small: `(exch AEEIIOU)` (0, 1.2%) | 13:26 |
| 9 | Middle (26) | `?AELOPY` | `D4 PYA` (18, lv `?ELO`) | ❌ Large: `12H OPE(N)LY` (39, 18.5%) | ❌ Large: `12H OPE(N)LY` (39, 12.4%) | 11:33 |
| 10 | Middle (18) | `?EFJLOU` | `C2 JEU` (24, lv `?FLO`) | ✅ Optimal | ✅ Optimal | 9:15 |
| 11 | Middle (8) | `?FLOORW` | `1G OF` (32, lv `?LORW`) | 🟠 Medium: `J13 (N)OW` (8, 6.6%) | ❌ Large: `J13 (N)OW` (8, 18.6%) | - |
| 12 | EarlyPE (3) | `?ELORUW` | `M13 (E)W` (5, lv `?ELORU`) | ❌ Large: `L13 (A)WL` (7, 18.6%) | ❌ Large: `L11 WE(A)L` (23, 15.6%) | 3:02 |
| 13 | Endgame (0) | `?ELORUU` | `M1 U(T)E` (14, lv `?LORU`) | 🟠 Medium: `14G EUROs` (25, +12 pts) | 🟡 Suboptimal: `14G EUROs` (25, +12 pts) | - |
| 14 | Endgame (0) | `?LORU` | `5I LOU(V)Re` (16) | ✅ Optimal (`5I LOU(V)eR`, 16) | ✅ Optimal | - |

---

## High-Level Summary

Mike Thelen lost to Josh Sokol 333-432 in a game featuring multiple costly inaccuracies across both engines. Macondo recorded a 5.70 mistake index with an estimated 1462 ELO, while MAGPIE flagged an even higher mistake index of 7.70. Suboptimal rack management in the middle game and missed opportunities to clear heavy tiles or convert endgame scoring options contributed significantly to the deficit.

## Key Mistake Patterns & Top Takeaways

1. Prioritize flexible leave retention over low-scoring dump plays, as seen on turn 4 when playing 13C D(WE)LT instead of C12 DOLT left a worse consonant structure.
2. Evaluate high-value board placements and scoring potential before dumping power tiles, particularly on turn 9 where playing 4 PYA missed a major opening with 12H OPE(N)LY.
3. Execute precise endgame sequencing by emptying racks cleanly rather than holding dead vowels or high-point tiles, as demonstrated by missing the optimal 14G EUROs on turn 13.

## Clock & Time-Trouble Review

Clock management remained stable through most of the match, with remaining time dropping to 3:02 by turn 12. No critical mistakes were explicitly attributed to severe time trouble under the three-minute mark.

## Turn-by-Turn Coaching Notes

### Turn 1 (`AIINRTT` — Early, Bag: 86 | Clock: 24:15)

- **Played:** `8G TI` (4, lv `AINRT`) — Macondo: ✅ Optimal | MAGPIE: 🟠 Medium (6.8%)
- **Optimal (Macondo):** `8G TI` (4, lv `AINRT`)
- **Optimal (MAGPIE):** `(exch IT)` (0, lv `AINRT`)
- **Coaching:** Macondo rates 8G TI as optimal for retaining a strong AINRT leave, while MAGPIE prefers an exchange of IT.

<details>
<summary>Boards on Turn 1 — Macondo: <code>8G TI</code> (4) | MAGPIE: <code>(exch IT)</code> (0) | Rack: <code>AIINRTT</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

**Macondo Optimal:** `8G TI` (4)

![Turn 1 Board (Macondo): 8G TI](./boards/turn-01-8G-TI.svg)

**MAGPIE Optimal:** `(exch IT)` (0)

![Turn 1 Board (MAGPIE): (exch IT)](./boards/turn-01-exch-IT.svg)

</details>

### Turn 2 (`ACGINRT` — Early, Bag: 81 | Clock: 23:42)

- **Played:** `9E CRATING` (69) — ✅ Optimal
- **Optimal:** `9E CRATING` (69)
- **Coaching:** Both engines agree that 9E CRATING is the mandatory top-line play for maximum scoring and a clean rack.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>9E CRATING</code> (69) | Rack: <code>ACGINRT</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: 9E CRATING](./boards/turn-02-9E-CRATING.svg)

</details>

### Turn 3 (`AAENORR` — Early, Bag: 67 | Clock: 22:06)

- **Played:** `8K ARENA` (21, lv `OR`) — Macondo: 🟠 Medium (3.7%, -7.5 eq) | MAGPIE: 🟠 Medium (3.6%)
- **Optimal (Macondo):** `D11 OAR` (17, lv `AENR`)
- **Optimal (MAGPIE):** `D12 OAR` (16, lv `AENR`)
- **Coaching:** Both engines flag 8K ARENA as a medium mistake, preferring an OAR placement to preserve a better AENR leave.

<details>
<summary>Boards on Turn 3 — Macondo: <code>D11 OAR</code> (17) | MAGPIE: <code>D12 OAR</code> (16) | Rack: <code>AAENORR</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

**Macondo Optimal:** `D11 OAR` (17)

![Turn 3 Board (Macondo): D11 OAR](./boards/turn-03-D11-OAR.svg)

**MAGPIE Optimal:** `D12 OAR` (16)

![Turn 3 Board (MAGPIE): D12 OAR](./boards/turn-03-D12-OAR.svg)

</details>

### Turn 4 (`DLNORTZ` — Early, Bag: 59 | Clock: 20:29)

- **Played:** `13C D(WE)LT` (20, lv `NORZ`) — Macondo: 🟠 Medium (5.9%, -10.9 eq) | MAGPIE: ❌ Large (9.9%, -21.0 eq)
- **Optimal:** `C12 DOLT` (28, lv `NRZ`)
- **Coaching:** Both engines penalize 13C D(WE)LT for leaving a heavy NRZ configuration compared to the superior C12 DOLT line.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>C12 DOLT</code> (28) | Rack: <code>DLNORTZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: C12 DOLT](./boards/turn-04-C12-DOLT.svg)

</details>

### Turn 5 (`DENORVZ` — Early, Bag: 53 | Clock: 19:26)

- **Played:** `8A DOZE(N)` (48, lv `NRV`) — Macondo: ✅ Optimal | MAGPIE: 🟠 Medium (3.1%, -6.6 eq)
- **Optimal:** `N4 EVZO(NE)` (38, lv `DNR`)
- **Coaching:** Both engines evaluate 8A DOZE(N) similarly, though Macondo considers it optimal while MAGPIE slightly prefers N4 EVZO(NE).

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>N4 EVZO(NE)</code> (38) | Rack: <code>DENORVZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: N4 EVZO(NE)](./boards/turn-05-N4-EVZONE.svg)

</details>

### Turn 6 (`AMNORTV` — Middle, Bag: 45)

- **Played:** `K7 V(AG)RANT` (22, lv `MO`) — Macondo: ❌ Large (8.6%, -17.1 eq) | MAGPIE: ❌ Large (10.2%)
- **Optimal (Macondo):** `K4 MART(AG)ON` (44, lv `V`)
- **Optimal (MAGPIE):** `12A VRO(OM)` (18, lv `AMNT`)
- **Coaching:** Both engines record K7 V(AG)RANT as a large mistake, with Macondo preferring K4 MART(AG)ON and MAGPIE suggesting 12A VRO(OM).

<details>
<summary>Boards on Turn 6 — Macondo: <code>K4 MART(AG)ON</code> (44) | MAGPIE: <code>12A VRO(OM)</code> (18) | Rack: <code>AMNORTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

**Macondo Optimal:** `K4 MART(AG)ON` (44)

![Turn 6 Board (Macondo): K4 MART(AG)ON](./boards/turn-06-K4-MARTAGON.svg)

**MAGPIE Optimal:** `12A VRO(OM)` (18)

![Turn 6 Board (MAGPIE): 12A VRO(OM)](./boards/turn-06-12A-VROOM.svg)

</details>

### Turn 7 (`AEEIMOS` — Middle, Bag: 38 | Clock: 15:21)

- **Played:** `7M MOS` (32, lv `AEEI`) — Macondo: 🟠 Medium (3.9%, -7.8 eq) | MAGPIE: ❌ Large (9.0%)
- **Optimal:** `C8 (Z)OEA` (19, lv `EIMS`)
- **Coaching:** Both engines classify 7M MOS as a notable error, preferring C8 (Z)OEA to establish better board control and tile management.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>C8 (Z)OEA</code> (19) | Rack: <code>AEEIMOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: C8 (Z)OEA](./boards/turn-07-C8-ZOEA.svg)

</details>

### Turn 8 (`AEEIIOU` — Middle, Bag: 30 | Clock: 13:26)

- **Played:** `(exch EIIOU)` (0, lv `AE`) — Macondo: 🟡 Small (2.0%, -7.8 eq) | MAGPIE: 🟡 Small (1.2%, -1.2 eq)
- **Optimal (Macondo):** `13I OU(T)IE` (12, lv `AEI`)
- **Optimal (MAGPIE):** `(exch AEEIIOU)` (0)
- **Coaching:** Both engines agree on dumping the heavy vowel load via exchange, with minor differences in whether to swap five or all seven tiles.

<details>
<summary>Boards on Turn 8 — Macondo: <code>13I OU(T)IE</code> (12) | MAGPIE: <code>(exch AEEIIOU)</code> (0) | Rack: <code>AEEIIOU</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

**Macondo Optimal:** `13I OU(T)IE` (12)

![Turn 8 Board (Macondo): 13I OU(T)IE](./boards/turn-08-13I-OUTIE.svg)

**MAGPIE Optimal:** `(exch AEEIIOU)` (0)

![Turn 8 Board (MAGPIE): (exch AEEIIOU)](./boards/turn-08-exch-AEEIIOU.svg)

</details>

### Turn 9 (`?AELOPY` — Middle, Bag: 26 | Clock: 11:33)

- **Played:** `D4 PYA` (18, lv `?ELO`) — Macondo: ❌ Large (18.5%, -22.4 eq) | MAGPIE: ❌ Large (12.4%)
- **Optimal:** `12H OPE(N)LY` (39, lv `?A`)
- **Coaching:** Both engines heavily penalize D4 PYA for missing 12H OPE(N)LY, which would have capitalized on the blank and scored significantly more.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>12H OPE(N)LY</code> (39) | Rack: <code>?AELOPY</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: 12H OPE(N)LY](./boards/turn-09-12H-OPENLY.svg)

</details>

### Turn 10 (`?EFJLOU` — Middle, Bag: 18 | Clock: 9:15)

- **Played:** `C2 JEU` (24, lv `?FLO`) — ✅ Optimal
- **Optimal:** `C2 JEU` (24, lv `?FLO`)
- **Coaching:** Both engines agree that C2 JEU is the optimal placement for scoring while keeping the blank and flexible consonants.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>C2 JEU</code> (24) | Rack: <code>?EFJLOU</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: C2 JEU](./boards/turn-10-C2-JEU.svg)

</details>

### Turn 11 (`?FLOORW` — Middle, Bag: 8)

- **Played:** `1G OF` (32, lv `?LORW`) — Macondo: 🟠 Medium (6.6%, +5.1 eq) | MAGPIE: ❌ Large (18.6%, -12.6 eq)
- **Optimal:** `J13 (N)OW` (8, lv `?FLOR`)
- **Coaching:** Both engines penalize 1G OF, noting that J13 (N)OW preserves a vastly superior leave entering the pre-endgame.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>J13 (N)OW</code> (8) | Rack: <code>?FLOORW</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: J13 (N)OW](./boards/turn-11-J13-NOW.svg)

</details>

### Turn 12 (`?ELORUW` — EarlyPE, Bag: 3 | Clock: 3:02)

- **Played:** `M13 (E)W` (5, lv `?ELORU`) — Macondo: ❌ Large (18.6%, -0.8 eq) | MAGPIE: ❌ Large (15.6%)
- **Optimal (Macondo):** `L13 (A)WL` (7, lv `?EORU`)
- **Optimal (MAGPIE):** `L11 WE(A)L` (23, lv `?ORU`)
- **Coaching:** Both engines flag M13 (E)W as a large mistake, with MAGPIE preferring L11 WE(A)L for a much stronger score.

<details>
<summary>Boards on Turn 12 — Macondo: <code>L13 (A)WL</code> (7) | MAGPIE: <code>L11 WE(A)L</code> (23) | Rack: <code>?ELORUW</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

**Macondo Optimal:** `L13 (A)WL` (7)

![Turn 12 Board (Macondo): L13 (A)WL](./boards/turn-12-L13-AWL.svg)

**MAGPIE Optimal:** `L11 WE(A)L` (23)

![Turn 12 Board (MAGPIE): L11 WE(A)L](./boards/turn-12-L11-WEAL.svg)

</details>

### Turn 13 (`?ELORUU` — Endgame, Bag: 0)

- **Played:** `M1 U(T)E` (14, lv `?LORU`) — Macondo: 🟠 Medium (+12 pts) | MAGPIE: 🟡 Suboptimal (+12 pts, -12.0 eq)
- **Optimal:** `14G EUROs` (25, lv `LU`)
- **Coaching:** Both engines agree that M1 U(T)E is suboptimal and misses the higher-scoring 14G EUROs conversion.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>14G EUROs</code> (25) | Rack: <code>?ELORUU</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: 14G EUROs](./boards/turn-13-14G-EUROs.svg)

</details>

### Turn 14 (`?LORU` — Endgame, Bag: 0)

- **Played:** `5I LOU(V)Re` (16) — ✅ Optimal
- **Optimal (Macondo):** `5I LOU(V)eR` (16)
- **Optimal (MAGPIE):** `5I LOU(V)Re` (16)
- **Coaching:** Both engines evaluate the final endgame placement of 5I LOU(V)Re identically to clear the remaining tiles.

<details>
<summary>Boards on Turn 14 — Macondo: <code>5I LOU(V)eR</code> (16) | MAGPIE: <code>5I LOU(V)Re</code> (16) | Rack: <code>?LORU</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

**Macondo Optimal:** `5I LOU(V)eR` (16)

![Turn 14 Board (Macondo): 5I LOU(V)eR](./boards/turn-14-5I-LOUVeR.svg)

**MAGPIE Optimal:** `5I LOU(V)Re` (16)

![Turn 14 Board (MAGPIE): 5I LOU(V)Re](./boards/turn-14-5I-LOUVRe.svg)

</details>
