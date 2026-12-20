# Scrabble Game Analysis: Lauren Fitch vs. Mike Thelen

- **Final Score:** Lauren Fitch 367 – Mike Thelen 511
- **Lexicon:** `WOW24`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 12 | 7 | 0.4% | 1/3/1 | 2.70 | 1833 | 3 |
| MAGPIE | MikeThelen | 12 | 9 | 0.6% | 1/1/0 | 0.70 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (79) | `ABCINNS` | `C7 C(A)NNABIS` (82) | ✅ Optimal | ✅ Optimal | - |
| 2 | Early (66) | `BDIITUY` | `10F YID` (31, lv `BITU`) | ✅ Optimal | 🟡 Small: `D11 (N)ITID` (28, 2.4%) | - |
| 3 | Early (62) | `ABEIOTU` | `A7 BOEU(F)` (30, lv `AIT`) | ✅ Optimal | ✅ Optimal | 19:00 |
| 4 | Early (53) | `AAEIRST` | `12F ASTERIA` (76) | ✅ Optimal | ✅ Optimal | 18:00 |
| 5 | Middle (43) | `EEILTUZ` | `J12 (R)EZ` (32, lv `EILTU`) | 🟠 Medium: `14B I(S)TLE` (36, 3.6%) | 🟠 Medium: `14A LI(S)TEE` (38, 4.4%) | 16:00 |
| 6 | Middle (34) | `EILOPTU` | `K3 U(n)POLITE` (68) | ✅ Optimal | ✅ Optimal | 15:00 |
| 7 | Middle (24) | `OORSTWW` | `M9 WORST` (32, lv `OW`) | ✅ Optimal (`7E WOW`, 39) | ✅ Optimal | 12:00 |
| 8 | Middle (17) | `EGIOSWX` | `7E GOX` (51, lv `EISW`) | 🟠 Medium: `14A WI(S)` (34, 0.1%) | ✅ Optimal (`14A WI(S)`, 34) | - |
| 9 | Middle (12) | `AAEEISW` | `N9 EWE` (34, lv `AAIS`) | ❌ Large: `14A AI(S)` (28, 0.1%) | ✅ Optimal (`14A WI(S)`, 34) | - |
| 10 | EarlyPE (5) | `AADHIIS` | `O7 HID` (28, lv `AAIS`) | 🟠 Medium: `O11 DASHI` (34, +8 pts) | ✅ Optimal (`O11 DASHI`, 34) | - |
| 11 | Endgame (0) | `AAIMSTY` | `N14 MA` (19, lv `AISTY`) | 🟡 Small: `N14 YA` (23, +1 pts) | 🟡 Suboptimal: `N14 YA` (23, +1 pts) | - |
| 12 | Endgame (0) | `AISTY` | `D10 A(N)Y` (28, lv `IST`) | ✅ Optimal | ✅ Optimal | - |

---

## High-Level Summary

Mike Thelen lost this game 367 to 511 against Lauren Fitch in the WOW24 lexicon. Macondo flagged multiple medium and large mistakes with a mistake index of 2.70, highlighting several costly strategic inaccuracies. Despite converting a few high-scoring plays and bingos, sub-optimal tile management and endgame sequencing eroded win equity.

## Key Mistake Patterns & Top Takeaways

1. Prioritize leaving balanced vowel-consonant combinations during the middle game rather than dumping power tiles inefficiently.
2. Monitor pre-endgame tile counts carefully to ensure endgame outplays maximize score and leave optimal residues.
3. Utilize engine-backed equity calculations on board openings to prevent large equity swings in tight board states.

## Clock & Time-Trouble Review

Clock times were recorded down to 12:00 remaining, indicating that no moves were made under severe time pressure of three minutes or less. Time management was generally steady throughout the match.

## Turn-by-Turn Coaching Notes

### Turn 1 (`ABCINNS` — Early, Bag: 79)

- **Played:** `C7 C(A)NNABIS` (82) — ✅ Optimal
- **Optimal:** `C7 C(A)NNABIS` (82)
- **Coaching:** Played 7 C(A)NNABIS for 82 points, which both engines agree is optimal.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>C7 C(A)NNABIS</code> (82) | Rack: <code>ABCINNS</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: C7 C(A)NNABIS](./boards/turn-01-C7-CANNABIS.svg)

</details>

### Turn 2 (`BDIITUY` — Early, Bag: 66)

- **Played:** `10F YID` (31, lv `BITU`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (2.4%, -5.9 eq)
- **Optimal (Macondo):** `10F YID` (31, lv `BITU`)
- **Optimal (MAGPIE):** `D11 (N)ITID` (28, lv `BUY`)
- **Coaching:** Played 10F YID for 31 points; Macondo rates this optimal while MAGPIE prefers D11 (N)ITID as a small equity loss.

<details>
<summary>Boards on Turn 2 — Macondo: <code>10F YID</code> (31) | MAGPIE: <code>D11 (N)ITID</code> (28) | Rack: <code>BDIITUY</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `10F YID` (31)

![Turn 2 Board (Macondo): 10F YID](./boards/turn-02-10F-YID.svg)

**MAGPIE Optimal:** `D11 (N)ITID` (28)

![Turn 2 Board (MAGPIE): D11 (N)ITID](./boards/turn-02-D11-NITID.svg)

</details>

### Turn 3 (`ABEIOTU` — Early, Bag: 62 | Clock: 19:00)

- **Played:** `A7 BOEU(F)` (30, lv `AIT`) — ✅ Optimal
- **Optimal:** `A7 BOEU(F)` (30, lv `AIT`)
- **Coaching:** Played A7 BOEU(F) for 30 points with 19:00 remaining, capturing optimal valuation from both engines.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>A7 BOEU(F)</code> (30) | Rack: <code>ABEIOTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: A7 BOEU(F)](./boards/turn-03-A7-BOEUF.svg)

</details>

### Turn 4 (`AAEIRST` — Early, Bag: 53 | Clock: 18:00)

- **Played:** `12F ASTERIA` (76) — ✅ Optimal
- **Optimal:** `12F ASTERIA` (76)
- **Coaching:** Played 12F ASTERIA for 76 points with 18:00 remaining, converting an optimal bingo.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>12F ASTERIA</code> (76) | Rack: <code>AAEIRST</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: 12F ASTERIA](./boards/turn-04-12F-ASTERIA.svg)

</details>

### Turn 5 (`EEILTUZ` — Middle, Bag: 43 | Clock: 16:00)

- **Played:** `J12 (R)EZ` (32, lv `EILTU`) — Macondo: 🟠 Medium (3.6%, -10.6 eq) | MAGPIE: 🟠 Medium (4.4%)
- **Optimal (Macondo):** `14B I(S)TLE` (36, lv `EUZ`)
- **Optimal (MAGPIE):** `14A LI(S)TEE` (38, lv `UZ`)
- **Coaching:** Played J12 (R)EZ for 32 points with 16:00 remaining, flagged as a medium mistake by both engines for failing to secure better leave equity.

<details>
<summary>Boards on Turn 5 — Macondo: <code>14B I(S)TLE</code> (36) | MAGPIE: <code>14A LI(S)TEE</code> (38) | Rack: <code>EEILTUZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

**Macondo Optimal:** `14B I(S)TLE` (36)

![Turn 5 Board (Macondo): 14B I(S)TLE](./boards/turn-05-14B-ISTLE.svg)

**MAGPIE Optimal:** `14A LI(S)TEE` (38)

![Turn 5 Board (MAGPIE): 14A LI(S)TEE](./boards/turn-05-14A-LISTEE.svg)

</details>

### Turn 6 (`EILOPTU` — Middle, Bag: 34 | Clock: 15:00)

- **Played:** `K3 U(n)POLITE` (68) — ✅ Optimal
- **Optimal:** `K3 U(n)POLITE` (68)
- **Coaching:** Played K3 U(n)POLITE for 68 points with 15:00 remaining, achieving an optimal bingo drop.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>K3 U(n)POLITE</code> (68) | Rack: <code>EILOPTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: K3 U(n)POLITE](./boards/turn-06-K3-UnPOLITE.svg)

</details>

### Turn 7 (`OORSTWW` — Middle, Bag: 24 | Clock: 12:00)

- **Played:** `M9 WORST` (32, lv `OW`) — ✅ Optimal
- **Optimal (Macondo):** `7E WOW` (39, lv `ORST`)
- **Optimal (MAGPIE):** `M9 WORST` (32, lv `OW`)
- **Coaching:** Played M9 WORST for 32 points with 12:00 remaining; Macondo preferred 7E WOW for higher scoring, while MAGPIE matched the played line.

<details>
<summary>Boards on Turn 7 — Macondo: <code>7E WOW</code> (39) | MAGPIE: <code>M9 WORST</code> (32) | Rack: <code>OORSTWW</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

**Macondo Optimal:** `7E WOW` (39)

![Turn 7 Board (Macondo): 7E WOW](./boards/turn-07-7E-WOW.svg)

**MAGPIE Optimal:** `M9 WORST` (32)

![Turn 7 Board (MAGPIE): M9 WORST](./boards/turn-07-M9-WORST.svg)

</details>

### Turn 8 (`EGIOSWX` — Middle, Bag: 17)

- **Played:** `7E GOX` (51, lv `EISW`) — Macondo: 🟠 Medium (0.1%, -19.8 eq) | MAGPIE: ✅ Optimal
- **Optimal:** `14A WI(S)` (34, lv `EGOSX`)
- **Coaching:** Played 7E GOX for 51 points, which Macondo flags with a medium equity drop while MAGPIE scores it as optimal.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>14A WI(S)</code> (34) | Rack: <code>EGIOSWX</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: 14A WI(S)](./boards/turn-08-14A-WIS.svg)

</details>

### Turn 9 (`AAEEISW` — Middle, Bag: 12)

- **Played:** `N9 EWE` (34, lv `AAIS`) — Macondo: ❌ Large (0.1%, -32.4 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `14A AI(S)` (28, lv `AEESW`)
- **Optimal (MAGPIE):** `14A WI(S)` (34, lv `AAEES`)
- **Coaching:** Played N9 EWE for 34 points, flagged by Macondo as a large mistake in equity compared to defensive tracking options.

<details>
<summary>Boards on Turn 9 — Macondo: <code>14A AI(S)</code> (28) | MAGPIE: <code>14A WI(S)</code> (34) | Rack: <code>AAEEISW</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `14A AI(S)` (28)

![Turn 9 Board (Macondo): 14A AI(S)](./boards/turn-09-14A-AIS.svg)

**MAGPIE Optimal:** `14A WI(S)` (34)

![Turn 9 Board (MAGPIE): 14A WI(S)](./boards/turn-09-14A-WIS.svg)

</details>

### Turn 10 (`AADHIIS` — EarlyPE, Bag: 5)

- **Played:** `O7 HID` (28, lv `AAIS`) — Macondo: 🟠 Medium (+8 pts, -8.3 eq) | MAGPIE: ✅ Optimal
- **Optimal:** `O11 DASHI` (34, lv `AI`)
- **Coaching:** Played O7 HID for 28 points, which Macondo classifies as a medium error compared to O11 DASHI.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>O11 DASHI</code> (34) | Rack: <code>AADHIIS</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: O11 DASHI](./boards/turn-10-O11-DASHI.svg)

</details>

### Turn 11 (`AAIMSTY` — Endgame, Bag: 0)

- **Played:** `N14 MA` (19, lv `AISTY`) — Macondo: 🟡 Small (+1 pts) | MAGPIE: 🟡 Suboptimal (+1 pts, -1.0 eq)
- **Optimal:** `N14 YA` (23, lv `AIMST`)
- **Coaching:** Played N14 MA for 19 points in the endgame, which both engines evaluate as slightly suboptimal compared to N14 YA.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>N14 YA</code> (23) | Rack: <code>AAIMSTY</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: N14 YA](./boards/turn-11-N14-YA.svg)

</details>

### Turn 12 (`AISTY` — Endgame, Bag: 0)

- **Played:** `D10 A(N)Y` (28, lv `IST`) — ✅ Optimal
- **Optimal:** `D10 A(N)Y` (28, lv `IST`)
- **Coaching:** Played D10 A(N)Y for 28 points to close out the endgame optimally according to both engines.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>D10 A(N)Y</code> (28) | Rack: <code>AISTY</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: D10 A(N)Y](./boards/turn-12-D10-ANY.svg)

</details>
