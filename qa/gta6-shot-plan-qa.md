# GTA 6 - shot-plan QA (code only, real timing)

103 shots, story 449.0 s, end screen 449.0-459.0 s (7.65 min).

| Check | Result | Detail |
|---|---|---|
| Every script line has a shot | PASS | 101 lines, 103 shots |
| Opening: no shot over ~6 s before 0:20, new element every 1-1.5 s in the first 6 s | PASS | ok |
| A3 no two identical transitions in a row (cuts: max 2 in a row) | PASS | ok |
| A3 at least half the transitions seamless (match / through / whip / flash / dissolve) | PASS | 67% |
| A5 no stretch > 4.5 s without a new beat (the camera also moves in every shot) | PASS | ok |
| Every shot lists its beat times | PASS | ok |

## Shots
| Shot | Start | Length | In | Place | Beats |
|---|---|---|---|---|---|
| n001a | 0.0s | 3.0s | cut | STORE_FRONT | 0.4, 2.7 |
| n001b | 3.0s | 3.9s | match | STORE | 3.4, 4.2, 5.3 |
| n002 | 6.9s | 4.1s | through | STORE -> MIAMI_NIGHT | 7.2, 8.3, 9.0 |
| n003 | 11.0s | 3.3s | dissolve | MIAMI window -> LIVING | 11.7, 12.4, 14.0 |
| n004a | 14.3s | 3.0s | match | STORE box pyramid | 15.2, 16.6 |
| n004b | 17.3s | 3.4s | whip | STORE register | 18.0, 19.9 |
| n005 | 20.7s | 1.2s | cut | STORE display (typed card) | 21.0 |
| n006 | 21.9s | 3.9s | whip | CINEMA | 22.5, 24.2, 25.1 |
| n007 | 25.8s | 4.0s | through | WAREHOUSE | 25.9, 27.3, 29.3 |
| n008 | 29.8s | 3.5s | dissolve | desk: press release | 30.5, 31.1 |
| n009 | 33.2s | 5.0s | match | STORE receipt (title card) | 35.5, 33.4, 37.5 |
| n010 | 38.2s | 2.9s | flash | STORE2013 calendar | 39.9 |
| n011 | 41.2s | 3.6s | cut | STORE2013 | 41.2, 43.2 |
| n012 | 44.8s | 6.7s | match | BUDGET ledger | 48.0, 45.6, 51.2 |
| n013 | 51.5s | 2.6s | dissolve | STORE2013 box | 52.8 |
| n014 | 54.0s | 3.9s | cut | STORE2013 CRT | 54.4, 56.1 |
| n015 | 58.0s | 6.9s | dissolve | STORE2013 counter + certificate | 58.1, 59.7, 60.4, 61.2 |
| n016 | 64.9s | 3.0s | through | STORE2013 CRT -> sales screen | 65.7, 67.3 |
| n017 | 67.8s | 5.2s | whip | CONSOLES | 68.6, 70.9, 72.5 |
| n018 | 73.1s | 3.0s | cut | CONSOLES receipts | 73.8, 74.7 |
| n019 | 76.1s | 3.2s | through | LIVING TV | 76.7, 78.6 |
| n020 | 79.2s | 5.2s | cut | LIVING TV (shop) | 80.0, 81.8, 82.7, 83.6 |
| n021 | 84.4s | 0.9s | cut | LIVING TV (jam) | 85.0 |
| n022 | 85.4s | 7.4s | dissolve | KITCHEN newspaper | 85.5, 89.3, 90.9 |
| n023 | 92.8s | 2.4s | cut | CALENDAR | 94.0 |
| n024 | 95.2s | 4.3s | whip | BOX_MOUNTAIN | 97.3, 98.8 |
| n025 | 99.5s | 3.0s | dissolve | US map | 101.0 |
| n026 | 102.5s | 2.6s | cut | BOX_MOUNTAIN top (typed card) | 102.6, 104.5 |
| n027 | 105.1s | 4.0s | match | BOX_MOUNTAIN pull out | 106.9, 108.1 |
| n028 | 109.1s | 3.6s | dissolve | ARENA | 109.6, 112.3 |
| n029 | 112.7s | 4.9s | cut | ARENA jumbotron row 1 | 113.8, 115.7 |
| n030 | 117.6s | 1.7s | match | ARENA row 2 | 118.9 |
| n031 | 119.4s | 7.7s | cut | ARENA row 3 + hat | 120.8, 121.8, 123.2, 125.2 |
| n032 | 127.1s | 3.2s | dissolve | ARENA Rockstar rows | 127.1, 129.6 |
| n033 | 130.3s | 3.2s | cut | ARENA slide down | 130.9, 132.5 |
| n034 | 133.5s | 4.9s | match | ARENA row 4 | 133.6, 135.6, 137.4 |
| n035 | 138.4s | 3.6s | whip | ARENA floor stacks | 138.9, 140.8 |
| n036 | 142.0s | 10.6s | through | DUNDEE 1997 (flashback) | 145.3, 147.1, 149.3, 150.5 |
| n037 | 152.7s | 6.3s | dissolve | LOFT 1998 (flashback) | 154.0, 157.0, 158.2 |
| n038 | 158.9s | 6.5s | through | CITY_MODEL | 160.9, 163.1, 164.0 |
| n039 | 165.4s | 3.7s | cut | CITY_MODEL grows | 166.9, 168.3 |
| n040 | 169.1s | 6.0s | flash | STORE2008 (flashback) | 169.2, 171.1, 174.3 |
| n041 | 175.1s | 4.6s | match | RELEASE_ROW | 176.5, 178.6 |
| n042 | 179.7s | 3.5s | cut | RELEASE_ROW slot | 179.9, 182.1 |
| n043 | 183.2s | 3.0s | through | RELEASE_ROW cover -> MIAMI_SUNSET | 184.2, 185.8 |
| n044 | 186.2s | 8.0s | match | BILLBOARDS | 186.8, 187.9, 191.0 |
| n045 | 194.2s | 2.3s | cut | BILLBOARDS record | 194.5 |
| n046 | 196.5s | 4.8s | dissolve | BILLBOARDS leak + clock | 197.2, 200.4 |
| n047 | 201.3s | 6.4s | cut | BILLBOARDS all screens | 203.4, 207.3 |
| n048 | 207.7s | 4.4s | through | ARENA jumbotron GTA VI ? | 209.5, 211.4 |
| n049 | 212.1s | 3.4s | dissolve | BUDGET cabinet | 212.9, 214.6 |
| n050 | 215.6s | 5.6s | cut | BUDGET tags | 216.8, 219.5 |
| n051 | 221.2s | 3.4s | match | BUDGET ledger + cabinet | 222.3 |
| n052 | 224.6s | 3.2s | whip | STUDIO hacked | 225.2, 227.3 |
| n053 | 227.8s | 5.6s | cut | STUDIO server room | 228.4, 231.0 |
| n054 | 233.4s | 6.2s | through | COURTROOM | 234.7, 236.3, 239.1 |
| n055 | 239.6s | 1.2s | dissolve | CALENDAR wait | 240.5 |
| n056 | 240.8s | 2.9s | cut | CALENDAR fall 2025 | 242.5 |
| n057 | 243.7s | 2.1s | match | CALENDAR May 2026 | 244.4 |
| n058 | 245.8s | 5.7s | cut | CALENDAR Nov 19 2026 | 246.4, 249.4, 250.6 |
| n059 | 251.5s | 3.3s | through | KITCHEN phone stock | 253.3, 253.6 |
| n060 | 254.8s | 6.7s | cut | KITCHEN 401(k) | 256.1, 258.2, 260.8 |
| n061 | 261.5s | 3.3s | whip | STUDIO_FIRED | 262.9, 263.8 |
| n062 | 264.8s | 5.0s | dissolve | desk: two statements | 264.9, 266.9, 269.4 |
| n063 | 269.9s | 4.2s | cut | STUDIO payroll vs empty shelf | 271.6, 272.6 |
| n064 | 274.1s | 4.0s | whip | STORE midnight again | 274.5, 276.7, 277.7 |
| n065 | 278.1s | 2.4s | dissolve | STORE receipt close | 278.9 |
| n066 | 280.5s | 3.6s | cut | shelf close-up: price strip | 280.8 |
| n067 | 284.1s | 7.2s | match | shelf close-up: the $80 games | 284.2, 286.3, 288.4, 289.6 |
| n068 | 291.3s | 1.8s | dissolve | STORE receipt push | 292.6 |
| n069 | 293.0s | 3.7s | cut | receipt (typed card) | 293.8, 294.6 |
| n070 | 296.7s | 3.4s | match | STORE display callback | 298.1, 299.2 |
| n071 | 300.1s | 7.4s | whip | desk: research report | 301.3, 303.7, 306.0 |
| n072 | 307.5s | 6.4s | through | LIVING TV editions | 309.3, 311.0, 312.3 |
| n073 | 313.9s | 4.7s | cut | LIVING TV stand | 315.9, 317.0, 317.9 |
| n074 | 318.6s | 6.5s | match | LIVING TV checkout | 320.5, 324.5 |
| n075 | 325.1s | 5.3s | dissolve | STORE receipt 30% slice | 326.9, 328.1 |
| n076 | 330.4s | 3.4s | whip | GTA VI box opens | 332.2, 333.3 |
| n077 | 333.8s | 5.1s | through | box code card -> LIVING TV | 336.6, 338.3 |
| n078 | 338.9s | 4.0s | dissolve | INVESTOR handout pie | 339.5, 341.6 |
| n079 | 342.9s | 4.6s | cut | STORE used bin | 343.9, 344.6 |
| n080 | 347.5s | 4.9s | dissolve | counter: code cards + ticket | 349.7, 351.7, 352.0 |
| n081 | 352.5s | 2.9s | cut | STORE receipt store slice | 352.8, 355.1 |
| n082 | 355.3s | 3.1s | through | HACKER handle | 356.0, 357.1 |
| n083 | 358.5s | 5.0s | cut | HACKER leaks | 359.9, 362.7 |
| n084 | 363.5s | 4.6s | match | HACKER ransom | 366.1, 367.0 |
| n085 | 368.0s | 6.4s | cut | HACKER phone crypto | 370.6, 373.2 |
| n086 | 374.4s | 6.9s | dissolve | HACKER crypto crash | 374.8, 375.8, 378.9 |
| n087 | 381.3s | 5.4s | whip | HACKER download | 382.1, 384.7 |
| n088 | 386.7s | 7.0s | cut | HACKER cannot run / malware | 386.8, 388.0, 388.6, 390.1, 392.7 |
| n089 | 393.8s | 5.4s | flash | STORE display callback | 394.5, 396.9 |
| n090 | 399.2s | 8.1s | cut | receipt slices -> BUDGET cabinet | 399.6, 403.4, 405.6 |
| n091 | 407.2s | 5.2s | dissolve | BUDGET drawer overflows | 407.6, 411.1, 411.9 |
| n092 | 412.4s | 7.2s | whip | INVESTOR screen | 412.8, 414.6, 415.2, 418.0 |
| n093 | 419.6s | 2.3s | dissolve | TAKE-TWO TOWER | 420.4 |
| n094 | 421.9s | 4.9s | flash | STORE split receipt | 422.1, 426.5 |
| n095 | 426.8s | 1.5s | cut | receipt rolls back | 427.2 |
| n096 | 428.3s | 3.2s | through | BOX_MOUNTAIN callback | 429.1 |
| n097 | 431.5s | 1.9s | cut | ARENA GTA VI top row | 432.1 |
| n098 | 433.4s | 4.4s | dissolve | montage: hack / delays / no disc / 13 years | 434.1, 435.1, 436.7 |
| n099 | 437.8s | 3.7s | cut | MIAMI_NIGHT all windows | 438.2, 440.7 |
| n100 | 441.5s | 1.4s | through | STORE printer (typed card) | 441.8 |
| n101 | 442.9s | 6.1s | cut | display + sales line climbing | 444.3, 446.0 |
