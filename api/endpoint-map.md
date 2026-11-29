# API endpoint map

Source: the app's code at commit `efe2deb8ce02db541adbf9d3a6604caf5fbdaae6` (restful-booker-platform), read on 2026-11-29. Nothing here has been confirmed by running a request yet.

## Two layers

The browser never calls the Java services directly. It calls `http://localhost:3003/api/...`, which is a Next.js layer (a "backend for frontend", BFF). For most paths the BFF has its own route handler that calls the service and **reshapes the response**:

| BFF path (port 3003) | Service it calls | Service port and path | What the BFF changes |
|---|---|---|---|
| `GET /api/room` (`?checkin&checkout`) | room | 3001 `/room/` | Returns `[]` with 500 if the service call fails |
| `GET /api/room/{id}` | room | 3001 `/room/{id}` | Parses the error body as JSON; an empty error body makes the handler fall through to 500 `[]` |
| `POST /api/booking` | booking | 3000 `/booking/` | On error: `{ "errors": fieldErrors }`, or `{ "error": "Failed to create booking" }` when the error body is empty. On success: returns only `booking`, **without `bookingid`** |
| `GET /api/booking?roomid` | booking | 3000 `/booking/?roomid` | Needs the `token` cookie; 401 without it; 400 without `roomid` |
| `GET/PUT/DELETE /api/booking/{id}` | booking | 3000 `/booking/{id}` | Need the `token` cookie |
| `GET /api/booking/summary?roomid` | booking | 3000 `/booking/summary?roomid` | Public; booked date ranges for the calendar |
| `POST /api/auth/login`, `/logout`, `/validate` | auth | 3004 `/auth/...` | Login sets the `token` cookie |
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
- Delete returns 202. Login with wrong credentials returns 403.
- The database reset timer (`dbRefresh`) is off unless that environment variable is set, so the local copy keeps its data until restarted.

## Hypotheses from reading the code (to confirm by running)

| ID | Hypothesis | Where it comes from |
|---|---|---|
| H-1 | A room that doesn't exist is 404 in the room service, but the BFF turns it into 500 (CAND-14). | `RoomService.getSpecificRoom` returns NOT_FOUND with no body; the BFF parses that body as JSON |
| H-2 | Availability ignores partial overlaps: a room booked for part of the searched range is still listed as available. | `BookingDB.queryByDate` only finds bookings entirely inside the searched range |
| H-3 | A booking that ends on the day another booking starts is rejected as a conflict, while one that starts on the day another ends is accepted. | `SELECT_DATE_CONFLICTS` uses inclusive `BETWEEN` with Check In + 1 day |
| H-4 | A booking without `bookingdates` returns 500 instead of a validation error. | `DateCheckValidator` reads the dates of a null object |
| H-5 | The API accepts a booking with no email and no phone, although the UI requires both (AC6, AC7). | `Optional<...>` fields in `Booking` |
| H-6 | The API accepts a booking for a room that doesn't exist. | No room lookup before insert |
