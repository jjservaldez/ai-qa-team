# API-055 race · 2026-11-30T00:04:55.865Z · 20 rounds · http://localhost:3003/api
Run date D = 2026-11-29 (local date, same rule as the collection). Command: node api/scripts/race.js 20 2026-11-29
Counting: snapshot of every booking id in rooms 0, 1, 2, 3 and 999 before and after each round; "New ids" = ids that appeared in any room.

| Round | Nights | Req 1 status, start-end (ms) | Req 2 status, start-end (ms) | Overlap | New ids (room) | Verdict |
|---|---|---|---|---|---|---|
| 1 | 2027-12-24..2027-12-26 | 201, 42-52 | 409, 42-52 | yes | 104 (2) | Pass |
| 2 | 2027-12-27..2027-12-29 | 201, 130-139 | 409, 130-135 | yes | 105 (2) | Pass |
| 3 | 2027-12-30..2028-01-01 | 201, 212-222 | 409, 213-218 | yes | 106 (2) | Pass |
| 4 | 2028-01-02..2028-01-04 | 201, 294-303 | 409, 294-299 | yes | 107 (2) | Pass |
| 5 | 2028-01-05..2028-01-07 | 201, 373-383 | 409, 373-378 | yes | 108 (2) | Pass |
| 6 | 2028-01-08..2028-01-10 | 201, 461-470 | 409, 461-466 | yes | 109 (2) | Pass |
| 7 | 2028-01-11..2028-01-13 | 409, 547-559 | 201, 547-558 | yes | 110 (2) | Pass |
| 8 | 2028-01-14..2028-01-16 | 201, 631-640 | 409, 631-637 | yes | 111 (2) | Pass |
| 9 | 2028-01-17..2028-01-19 | 201, 714-723 | 409, 714-719 | yes | 112 (2) | Pass |
| 10 | 2028-01-20..2028-01-22 | 201, 798-808 | 409, 798-804 | yes | 113 (2) | Pass |
| 11 | 2028-01-23..2028-01-25 | 201, 880-890 | 409, 880-886 | yes | 114 (2) | Pass |
| 12 | 2028-01-26..2028-01-28 | 201, 969-977 | 409, 969-974 | yes | 115 (2) | Pass |
| 13 | 2028-01-29..2028-01-31 | 201, 1051-1069 | 409, 1051-1065 | yes | 116 (2) | Pass |
| 14 | 2028-02-01..2028-02-03 | 201, 1140-1149 | 409, 1141-1146 | yes | 117 (2) | Pass |
| 15 | 2028-02-04..2028-02-06 | 201, 1221-1233 | 409, 1221-1228 | yes | 118 (2) | Pass |
| 16 | 2028-02-07..2028-02-09 | 201, 1312-1323 | 409, 1312-1322 | yes | 119 (2) | Pass |
| 17 | 2028-02-10..2028-02-12 | 201, 1410-1420 | 409, 1410-1416 | yes | 120 (2) | Pass |
| 18 | 2028-02-13..2028-02-15 | 201, 1498-1508 | 409, 1499-1504 | yes | 121 (2) | Pass |
| 19 | 2028-02-16..2028-02-18 | 201, 1589-1597 | 409, 1589-1594 | yes | 122 (2) | Pass |
| 20 | 2028-02-19..2028-02-21 | 409, 1683-1689 | 201, 1683-1694 | yes | 123 (2) | Pass |

Body sent in every round (dates change per round): {"roomid":2,"firstname":"Maria","lastname":"Gonzalez","depositpaid":false,"email":"maria.gonzalez@example.com","phone":"01234567890","bookingdates":{"checkin":"D+390+3i","checkout":"D+392+3i"}}
Rounds where the two requests overlapped in time (client clock): 20 of 20.
Left behind: 0 booking(s) in the race window, 0 booking message(s) after the inbox baseline (id 1).
Verdict: **Pass** (AC10: exactly one new booking in every round; expected one 201 and one 409).
