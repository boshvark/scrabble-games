# Scrabble Game Analysis: Mike Thelen vs. Wallace Schultz

- **Final Score:** Mike Thelen 434 – Wallace Schultz 421
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 4 | 4.3% | 4/3/2 | 4.30 | 1637 | 4 |
| MAGPIE | MikeThelen | 13 | 5 | 4.3% | 1/4/2 | 4.20 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `AESSTUW` | `(exch UW)` (0, lv `AESST`) | 🟡 Small: `8H AW` (10, 1.2%) | 🟡 Small: `8G WAT` (12, 2.1%) | - |
| 2 | Early (81) | `AELSSTU` | `9B SALUTES` (68) | 🟡 Small: `4F SU(B)LATES` (70, 2.9%) | 🟠 Medium: `4F SU(B)LATES` (70, 3.0%) | - |
| 3 | Early (68) | `BEEKLMU` | `8A LEK` (29, lv `BEMU`) | 🟠 Medium: `8A LEKE` (38, 4.8%) | 🟠 Medium: `8A LEKE` (38, 5.3%) | - |
| 4 | Early (63) | `?BEFLMU` | `K3 FL(A)MBEaU` (64) | ❌ Large: `A1 BLaMEFU(L)` (101, 15.8%) | ❌ Large: `A1 BLaMEFU(L)` (101, 19.6%) | 17:58 |
| 5 | Middle (49) | `AEOORTT` | `4D TO(R)` (11, lv `AEORT`) | 🟠 Medium: `J5 (D)OAT` (20, 6.5%) | 🟠 Medium: `J5 (D)OAT` (20, 6.9%) | - |
| 6 | Middle (44) | `AEHIORT` | `12H THIO(u)REA` (62) | ✅ Optimal | ✅ Optimal | 15:38 |
| 7 | Middle (33) | `MNNORTV` | `H12 (T)ORN` (12, lv `MNTV`) | ❌ Large: `13G NOM` (21, 8.3%) | ❌ Large: `8J M(EL)TON` (24, 12.2%) | 9:45 |
| 8 | Middle (25) | `ADMNTUV` | `15M MUD` (31, lv `ANTV`) | ✅ Optimal | ✅ Optimal | 8:16 |
| 9 | Middle (21) | `AEINSTV` | `M2 NATIVES` (75) | ✅ Optimal | ✅ Optimal | 7:27 |
| 10 | Middle (13) | `DHIINYZ` | `F9 (T)IYIN` (10, lv `DHZ`) | 🟡 Small: `10E HID` (21, 1.3%) | 🟠 Medium: `N3 HID` (17, 6.3%) | - |
| 11 | EarlyPE (2) | `CDHIIWZ` | `I3 ZI(N)` (26, lv `CDHIW`) | 🟠 Medium: `15F DI(N)` (4, 6.2%) | ✅ Optimal (`13B HI(D)`, 14) | - |
| 12 | Endgame (0) | `CDHIIOW` | `C12 WICH` (35, lv `DIO`) | ✅ Optimal | ✅ Optimal | - |
| 13 | Endgame (0) | `DIO` | `15F DI(N)O` (5) | 🟡 Small: `B12 OD` (14, +4 pts) | 🟡 Suboptimal: `B12 OD` (14, +4 pts) | - |

---

## High-Level Summary

Mike Thelen defeated Wallace Schultz 434-421 in a closely contested 13-turn game. Both engines evaluated the player's performance at an average win loss of 4.3%, featuring multiple medium and large inaccuracies despite the narrow win. The game was shaped by heavy bingo exchanges and endgame precision, though early rack management and defensive oversights created unnecessary volatility.

## Key Mistake Patterns & Top Takeaways

1. Prioritize flexible leave preservation over speculative scoring, as seen on turn 4 where failing to execute the high-scoring bingo line cost substantial equity.
2. Maintain strict defensive awareness in the middle game to avoid giving up counter-scoring lanes, particularly when holding awkward consonant-heavy or power-tile combinations.
3. Execute endgame out-play calculations rigorously; missing minor point optimizations on closing turns can easily swing a tight match.

## Clock & Time-Trouble Review

Clock remaining times were recorded during the middle and pre-endgame phases, showing adequate time management above the critical three-minute threshold throughout. No time-trouble mistakes were flagged on the turns where clock data was present.

## Turn-by-Turn Coaching Notes

### Turn 1 (`AESSTUW` — Early, Bag: 86)

- **Played:** `(exch UW)` (0, lv `AESST`) — Macondo: 🟡 Small (1.2%, -2.7 eq) | MAGPIE: 🟡 Small (2.1%, -4.9 eq)
- **Optimal (Macondo):** `8H AW` (10, lv `ESSTU`)
- **Optimal (MAGPIE):** `8G WAT` (12, lv `ESSU`)
- **Coaching:** Exchanging UW with (exch UW) sheds dead weight from AESSTUW, though Macondo and MAGPIE slightly favor alternative low-scoring placements like 8H AW or 8G WAT to retain board tempo.

<details>
<summary>Boards on Turn 1 — Macondo: <code>8H AW</code> (10) | MAGPIE: <code>8G WAT</code> (12) | Rack: <code>AESSTUW</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

**Macondo Optimal:** `8H AW` (10)

![Turn 1 Board (Macondo): 8H AW](./boards/turn-01-8H-AW.svg)

**MAGPIE Optimal:** `8G WAT` (12)

![Turn 1 Board (MAGPIE): 8G WAT](./boards/turn-01-8G-WAT.svg)

</details>

### Turn 2 (`AELSSTU` — Early, Bag: 81)

- **Played:** `9B SALUTES` (68) — Macondo: 🟡 Small (2.9%, -6.5 eq) | MAGPIE: 🟠 Medium (3.0%, -8.2 eq)
- **Optimal:** `4F SU(B)LATES` (70)
- **Coaching:** Playing 9B SALUTES scores heavily, though MAGPIE flags it as a medium mistake compared to 4F SU(B)LATES due to board control and leave considerations.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>4F SU(B)LATES</code> (70) | Rack: <code>AELSSTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: 4F SU(B)LATES](./boards/turn-02-4F-SUBLATES.svg)

</details>

### Turn 3 (`BEEKLMU` — Early, Bag: 68)

- **Played:** `8A LEK` (29, lv `BEMU`) — Macondo: 🟠 Medium (4.8%, -9.9 eq) | MAGPIE: 🟠 Medium (5.3%)
- **Optimal:** `8A LEKE` (38, lv `BMU`)
- **Coaching:** Dropping 8A LEK leaves BEMU while missing the optimal 8A LEKE extension, registering as a medium mistake on both engines.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>8A LEKE</code> (38) | Rack: <code>BEEKLMU</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: 8A LEKE](./boards/turn-03-8A-LEKE.svg)

</details>

### Turn 4 (`?BEFLMU` — Early, Bag: 63 | Clock: 17:58)

- **Played:** `K3 FL(A)MBEaU` (64) — Macondo: ❌ Large (15.8%, -42.3 eq) | MAGPIE: ❌ Large (19.6%)
- **Optimal:** `A1 BLaMEFU(L)` (101)
- **Coaching:** Playing K3 FL(A)MBEaU misses the vastly superior A1 BLaMEFU(L) bingo, resulting in a large error that significantly impacts win equity.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>A1 BLaMEFU(L)</code> (101) | Rack: <code>?BEFLMU</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: A1 BLaMEFU(L)](./boards/turn-04-A1-BLaMEFUL.svg)

</details>

### Turn 5 (`AEOORTT` — Middle, Bag: 49)

- **Played:** `4D TO(R)` (11, lv `AEORT`) — Macondo: 🟠 Medium (6.5%, -12.2 eq) | MAGPIE: 🟠 Medium (6.9%)
- **Optimal:** `J5 (D)OAT` (20, lv `EORT`)
- **Coaching:** Dropping 4D TO(R) is deemed a medium mistake by both engines, which prefer J5 (D)OAT to preserve a better vowel balance.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>J5 (D)OAT</code> (20) | Rack: <code>AEOORTT</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: J5 (D)OAT](./boards/turn-05-J5-DOAT.svg)

</details>

### Turn 6 (`AEHIORT` — Middle, Bag: 44 | Clock: 15:38)

- **Played:** `12H THIO(u)REA` (62) — ✅ Optimal
- **Optimal:** `12H THIO(u)REA` (62)
- **Coaching:** Executing 12H THIO(u)REA is fully optimal, cleanly cashing in the rack for maximum value.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>12H THIO(u)REA</code> (62) | Rack: <code>AEHIORT</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: 12H THIO(u)REA](./boards/turn-06-12H-THIOuREA.svg)

</details>

### Turn 7 (`MNNORTV` — Middle, Bag: 33 | Clock: 9:45)

- **Played:** `H12 (T)ORN` (12, lv `MNTV`) — Macondo: ❌ Large (8.3%, -12.3 eq) | MAGPIE: ❌ Large (12.2%)
- **Optimal (Macondo):** `13G NOM` (21, lv `NRTV`)
- **Optimal (MAGPIE):** `8J M(EL)TON` (24, lv `NRV`)
- **Coaching:** Playing H12 (T)ORN is a large mistake according to both engines, with Macondo preferring 13G NOM and MAGPIE favoring 8J M(EL)TON.

<details>
<summary>Boards on Turn 7 — Macondo: <code>13G NOM</code> (21) | MAGPIE: <code>8J M(EL)TON</code> (24) | Rack: <code>MNNORTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

**Macondo Optimal:** `13G NOM` (21)

![Turn 7 Board (Macondo): 13G NOM](./boards/turn-07-13G-NOM.svg)

**MAGPIE Optimal:** `8J M(EL)TON` (24)

![Turn 7 Board (MAGPIE): 8J M(EL)TON](./boards/turn-07-8J-MELTON.svg)

</details>

### Turn 8 (`ADMNTUV` — Middle, Bag: 25 | Clock: 8:16)

- **Played:** `15M MUD` (31, lv `ANTV`) — ✅ Optimal
- **Optimal:** `15M MUD` (31, lv `ANTV`)
- **Coaching:** Locking in 15M MUD is an optimal move that correctly manages the ANTV leave.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>15M MUD</code> (31) | Rack: <code>ADMNTUV</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: 15M MUD](./boards/turn-08-15M-MUD.svg)

</details>

### Turn 9 (`AEINSTV` — Middle, Bag: 21 | Clock: 7:27)

- **Played:** `M2 NATIVES` (75) — ✅ Optimal
- **Optimal:** `M2 NATIVES` (75)
- **Coaching:** Playing M2 NATIVES is a clean, undisputed optimal bingo that maintains full control of the board.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>M2 NATIVES</code> (75) | Rack: <code>AEINSTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: M2 NATIVES](./boards/turn-09-M2-NATIVES.svg)

</details>

### Turn 10 (`DHIINYZ` — Middle, Bag: 13)

- **Played:** `F9 (T)IYIN` (10, lv `DHZ`) — Macondo: 🟡 Small (1.3%, -12.2 eq) | MAGPIE: 🟠 Medium (6.3%)
- **Optimal (Macondo):** `10E HID` (21, lv `INYZ`)
- **Optimal (MAGPIE):** `N3 HID` (17, lv `INYZ`)
- **Coaching:** Dropping F9 (T)IYIN is mildly suboptimal, with Macondo preferring 10E HID and MAGPIE favoring N3 HID for better scoring and leave equity.

<details>
<summary>Boards on Turn 10 — Macondo: <code>10E HID</code> (21) | MAGPIE: <code>N3 HID</code> (17) | Rack: <code>DHIINYZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `10E HID` (21)

![Turn 10 Board (Macondo): 10E HID](./boards/turn-10-10E-HID.svg)

**MAGPIE Optimal:** `N3 HID` (17)

![Turn 10 Board (MAGPIE): N3 HID](./boards/turn-10-N3-HID.svg)

</details>

### Turn 11 (`CDHIIWZ` — EarlyPE, Bag: 2)

- **Played:** `I3 ZI(N)` (26, lv `CDHIW`) — Macondo: 🟠 Medium (6.2%, +0.8 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `15F DI(N)` (4, lv `CHIWZ`)
- **Optimal (MAGPIE):** `13B HI(D)` (14, lv `CDIWZ`)
- **Coaching:** Playing I3 ZI(N) diverges between engines; MAGPIE rates it as optimal, whereas Macondo prefers 15F DI(N) to adjust equity.

<details>
<summary>Boards on Turn 11 — Macondo: <code>15F DI(N)</code> (4) | MAGPIE: <code>13B HI(D)</code> (14) | Rack: <code>CDHIIWZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `15F DI(N)` (4)

![Turn 11 Board (Macondo): 15F DI(N)](./boards/turn-11-15F-DIN.svg)

**MAGPIE Optimal:** `13B HI(D)` (14)

![Turn 11 Board (MAGPIE): 13B HI(D)](./boards/turn-11-13B-HID.svg)

</details>

### Turn 12 (`CDHIIOW` — Endgame, Bag: 0)

- **Played:** `C12 WICH` (35, lv `DIO`) — ✅ Optimal
- **Optimal:** `C12 WICH` (35, lv `DIO`)
- **Coaching:** Executing C12 WICH is the undisputed optimal endgame play to clear tiles efficiently.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>C12 WICH</code> (35) | Rack: <code>CDHIIOW</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: C12 WICH](./boards/turn-12-C12-WICH.svg)

</details>

### Turn 13 (`DIO` — Endgame, Bag: 0)

- **Played:** `15F DI(N)O` (5) — Macondo: 🟡 Small (+4 pts) | MAGPIE: 🟡 Suboptimal (+4 pts, -4.0 eq)
- **Optimal:** `B12 OD` (14, lv `I`)
- **Coaching:** Finishing with 15F DI(N)O is slightly suboptimal compared to B12 OD, leaving an unplayed tile and dropping minor points in the endgame.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>B12 OD</code> (14) | Rack: <code>DIO</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: B12 OD](./boards/turn-13-B12-OD.svg)

</details>
