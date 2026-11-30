# API tests (Postman + Newman)

API tests for the booking flow of the local copy of restful-booker-platform (commit `efe2deb`), at the layer the browser uses: `http://localhost:3003/api`.

| File | What it is |
|---|---|
| [endpoint-map.md](endpoint-map.md) | The endpoints, the two layers (BFF and services), and hypotheses H-1 to H-6 from reading the code |
| [test-cases.md](test-cases.md) | The test design (v2, after peer review and triage) |
| [shady-meadows-api.postman_collection.json](shady-meadows-api.postman_collection.json) | The Postman collection. Folders: 00 Setup, 10 Smoke, 20 Regression, 30 Layer isolation, 99 Cleanup |
| [local.postman_environment.json](local.postman_environment.json) | The `local` environment. `adminPassword` is empty on purpose |
| [scripts/verdicts.js](scripts/verdicts.js) | Turns a Newman JSON report into a verdict table |
| [scripts/race.js](scripts/race.js) | API-055: two identical bookings at the same time, 20 rounds with timings |
| [scripts/clean-inbox.js](scripts/clean-inbox.js) | One-time removal of booking messages that earlier runs left in the admin inbox |

## How a test name says what a failure means

Every check starts with the verdict a failure produces:
- `[Fail]`: an AC is broken, or the server answered client input with a 5xx.
- `[Question]`: an assumption or an HTTP convention isn't met; it goes to the PO or the devs.
- `[Blocked]`: a precondition is missing, so the case couldn't really be tested.
- `[Info]`: diagnostic only.

`verdicts.js` applies this rule to every case and prints the gate (green only if every case is Pass) and the app commit, read from `~/Projects/restful-booker-platform` with git. A collection-level check, `[Status]`, records each request's own status and time.

The JSON reports store every request body, including the login, so `runs/api/*.json` is in `.gitignore`. The console logs (`*-cli.txt`) and the tables (`.md`) are committed; the scripts never write the password into a note.

## Run it (Mac, from the repo root)

1. Start the app with `bash run_locally.sh` in `~/Projects/restful-booker-platform` and wait for APPLICATION READY.
2. Type the admin password once. It is not shown, and it isn't saved anywhere:
   ```bash
   read -s ADMIN_PASSWORD && export ADMIN_PASSWORD
   ```
3. Run Smoke:
   ```bash
   npx -y newman@6 run api/shady-meadows-api.postman_collection.json -e api/local.postman_environment.json \
     --env-var adminPassword="$ADMIN_PASSWORD" \
     --folder "00 Setup" --folder "10 Smoke" --folder "99 Cleanup" \
     -r cli,json --reporter-json-export runs/api/smoke.json | tee runs/api/smoke-cli.txt
   node api/scripts/verdicts.js runs/api/smoke.json Smoke > runs/api/smoke.md
   ```
4. Run Regression:
   ```bash
   npx -y newman@6 run api/shady-meadows-api.postman_collection.json -e api/local.postman_environment.json \
     --env-var adminPassword="$ADMIN_PASSWORD" \
     --folder "00 Setup" --folder "20 Regression" --folder "30 Layer isolation" --folder "99 Cleanup" \
     -r cli,json --reporter-json-export runs/api/regression.json | tee runs/api/regression-cli.txt
   node api/scripts/verdicts.js runs/api/regression.json Regression > runs/api/regression.md
   node api/scripts/race.js > runs/api/race.md
   ```

In the Postman app, set `adminPassword` (type secret) in the `local` environment, then run the same folders with the Collection Runner, in the same order.

## Dry run

Before the first real run, the collection was run against a small stand-in server written from the code reading. That run only proved that the scripts work: setup, cleanup by query, immediate deletion of bookings a defect creates, the verdict table, and the race script. It is **not** evidence about the app. The first real results come from the local copy.
