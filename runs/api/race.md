API-055 race · room 2 · 2027-12-24 to 2027-12-26
  request 1: 201 {"bookingdates":{"checkin":"2027-12-24","checkout":"2027-12-26"},"bookingid":19,"depositpaid":false,"firstname":"Maria","lastname":"Gonzalez","roomid":2}
  request 2: 409 {"error":"Failed to create booking"}
  bookings stored for those nights: 1
  verdict: Pass (AC10: exactly one booking stored; expected one 201 and one 409)
  cleanup: deleted 1 booking(s)
