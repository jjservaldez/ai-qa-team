# API endpoint map

Source: the app's code at commit `efe2deb8ce02db541adbf9d3a6604caf5fbdaae6` (restful-booker-platform), read on 2026-11-29. **Updated the same day with what the first run observed** (`runs/api/`). Where the run contradicted the code reading, the observed behavior is stated and marked "observed".

## Two layers

The browser never calls the Java services directly. It calls `http://localhost:3003/api/...`, which is a Next.js layer (a "backend for frontend", BFF). For most paths the BFF has its own route handler that calls the service and **reshapes the response**:

| BFF path (port 3003) | Service it calls | Service port and path | What the BFF changes |
|---|---|---|---|
| `GET /api/room` (`?checkin&checkout`) | room | 3001 `/room/` | Returns `[]` with 500 if the service call fails |
| `GET /api/room/{id}` | room | 3001 `/room/{id}` | Parses the error body as JSON; an empty error body makes the handler fall through to 500 `[]` |
| `POST /api/booking` | booking | 3000 `/booking/` | On error, three shapes (observed): `{ "errors": [field messages] }` for validation errors; `{ "error": "Failed to create booking" }` when the service's error body is empty (409); `{ "errors": ["Failed to create booking"] }` for unparseable input and for a 500. On success: returns `booking`, which **does include `bookingid`** (observed; the code reading said it didn't) |
| `GET /api/booking?roomid` | booking | 3000 `/booking/?roomid` | Needs the `token` cookie; 401 without it; 400 without `roomid` |
| `GET/PUT/DELETE /api/booking/{id}` | booking | 3000 `/booking/{id}` | Need the `token` cookie |
| `GET /api/booking/summary?roomid` | booking | 3000 `/booking/summary?roomid` | Public; booked date ranges for the calendar |
| `POST /api/auth/login`, `/logout`, `/validate` | auth | 3004 `/auth/...` | Login returns `{ "token": ... }` in the body (no cookie); wrong credentials give 401 at the BFF (the service gives 403) |
| `GET /api/report/room/{id}` | report | 3005 `/report/room/{id}` | Public; calendar data |
| `GET /api/report` | report | 3005 `/report/` | Needs the `token` cookie |

Swagger UI (dev profile): `http://localhost:3001/room/swagger-ui/index.html`, `http://localhost:3000/booking/swagger-ui/index.html`, `http://localhost:3004/auth/swagger-ui/index.html`.

## Rules the code enforces (booking service)

- `roomid` ≥ 1. No check that the room exists.
- `firstname`: not blank, 3–18 characters. `lastname`: not blank, 3–30 characters.
- `email` and `phone` are **optional**. If present: email format; phone 11–21 characters.
- Validation errors return 400 with `fieldErrors`, a list of messages. Only the "not blank" messages name the field; size and format messages use the framework default (for example "size must be between 3 and 18").
- Dates: Check In and Check Out must both be present and Check In must be before Check Out; otherwise **409** with an empty body.
- Conflict: an overlapping booking for the same room returns **409** with an empty body.
- Delete returns 202. Login with wrong credentials returns 403 at the service; the BFF answers 401.
- The database reset timer (`dbRefresh`) is off unless that environment variable is set, so the local copy keeps its data until restarted.
- **Email and phone are not stored with the booking.** The bookings table has no columns for them (`db.sql`, `InsertSql`). The run agrees: the admin list never returns them. When both are present, the booking service sends a message to the message service ("You have a new booking!"), with the guest's name, email and phone.
- The message service's list (`GET /message/`) has no token check in the code; the BFF route `GET /api/message` doesn't ask for one either. Reading or deleting a single message needs the token at the BFF.

## Hypotheses from reading the code, and what the 2026-11-29 run showed

| ID | Hypothesis | Where it comes from | Result (2026-11-29, local) |
|---|---|---|---|
| H-1 | A room that doesn't exist is 404 in the room service, but the BFF turns it into 500 (CAND-14). | `RoomService.getSpecificRoom` returns NOT_FOUND with no body; the BFF parses that body as JSON | **Refuted.** The room service itself answers 500 for room 999 (API-040); the BFF passes it through. CAND-14 is in the room service. |
| H-2 | Availability ignores partial overlaps: a room booked for part of the searched range is still listed as available. | `BookingDB.queryByDate` only finds bookings entirely inside the searched range | **Confirmed** for a search that overlaps the end of a booking (API-007): the room is listed. CAND-18. |
| H-3 | A booking that ends on the day another booking starts is rejected as a conflict, while one that starts on the day another ends is accepted. | `SELECT_DATE_CONFLICTS` uses inclusive `BETWEEN` with Check In + 1 day | **Confirmed.** Starting on another stay's Check Out day: 201 (API-013). Ending on another stay's Check In day: 409 (API-014). PO-8. |
| H-4 | A booking without `bookingdates` returns 500 instead of a validation error. | `DateCheckValidator` reads the dates of a null object | **Confirmed:** 500 after 31 s at the BFF (API-017); the booking service itself answers 500 in 7 ms (API-043). The slowness is added at the BFF; retries are the likely cause (its fetch helper retries), not yet shown from logs. CAND-19. |
| H-5 | The API accepts a booking with no email and no phone, although the UI requires both (AC6, AC7). | `Optional<...>` fields in `Booking` | **Confirmed:** 201 with no email and no phone (API-025). CAND-20. |
| H-6 | The API accepts a booking for a room that doesn't exist. | No room lookup before insert | **Confirmed:** 201 for room 999 (API-027). CAND-21. |
| H-7 | The admin inbox list (`GET /api/message`) can be read without a token, which exposes guest names. | No token check in the BFF route or the service | **Confirmed:** without a token, `GET /api/message` answered 200 with 61 messages and guest names (API-057, final run). CAND-22. |
