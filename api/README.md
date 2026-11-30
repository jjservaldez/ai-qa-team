# API tests (Postman + Newman)

API tests for the booking flow of the local copy of restful-booker-platform (commit `efe2deb`), at the layer the browser uses: `http://localhost:3003/api`.

| File | What it is |
|---|---|
| [endpoint-map.md](endpoint-map.md) | The endpoints, the two layers (BFF and services), and hypotheses H-1 to H-6 from reading the code |
| [test-cases.md](test-cases.md) | The test design (v2, after peer review and triage) |
| [shady-meadows-api.postman_collection.json](shady-meadows-api.postman_collection.json) | The Postman collection. Folders: 00 Setup, 10 Smoke, 20 Regression, 30 Layer isolation, 99 Cleanup |
| [local.postman_environment.json](local.postman_environment.json) | The `local` environment. `adminPassword` is empty on purpose |
| [generator/gen.py](generator/gen.py) + [generator/lib.js](generator/lib.js) | Writes the collection and the environment from the design: `python3 api/generator/gen.py`. Edit these, never the JSON by hand |
| [scripts/verdicts.js](scripts/verdicts.js) | Turns a Newman JSON report into a verdict table |
| [scripts/race.js](scripts/race.js) | API-055: two identical bookings at the same time, 20 rounds with timings |
| [scripts/check-baseline.js](scripts/check-baseline.js) + [baseline/smoke.json](baseline/smoke.json) | CI: compares a run's verdicts with the expected ones (fails only on a change) |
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

**The QA lead runs Newman and `race.js`, in their own terminal.** Claude Code's permission system blocks an agent from running a command that carries the password (2026-11-29), and that is the right call. The API Tester agent does the checks before the run and writes the report afterwards from the `.md` and `-cli.txt` files (never the JSON).

1. Start the app with `bash run_locally.sh` in `~/Projects/restful-booker-platform` and wait for APPLICATION READY.
2. Type the admin password once. It is not shown, and it isn't saved anywhere:
   ```bash
   read -s ADMIN_PASSWORD && export ADMIN_PASSWORD
   ```
3. Set the run prefix once. Every output gets it, so earlier runs are never overwritten:
   ```bash
   set -o pipefail -o noclobber
   PREFIX="$(date +%Y-%m-%d-%H%M)"; RUN_DATE="$(date +%Y-%m-%d)"
   ls runs/api/$PREFIX-* 2>/dev/null && echo "prefix already used: wait a minute and set it again"
   ```
4. Run Smoke. The first command writes the run header (command, run date, app commit, collection hash) at the top of the CLI log; the password variable is written as its name, never its value:
   ```bash
   { echo "Command: npx -y newman@6 run api/shady-meadows-api.postman_collection.json -e api/local.postman_environment.json --env-var adminPassword=\"\$ADMIN_PASSWORD\" --folder \"00 Setup\" --folder \"10 Smoke\" --folder \"99 Cleanup\""
     echo "Run date D: $RUN_DATE · App commit (git, now): $(git -C ~/Projects/restful-booker-platform rev-parse HEAD) · Host: http://localhost:3003/api · Collection sha256: $(shasum -a 256 api/shady-meadows-api.postman_collection.json | cut -d' ' -f1)"
   } > runs/api/$PREFIX-smoke-cli.txt
   npx -y newman@6 run api/shady-meadows-api.postman_collection.json -e api/local.postman_environment.json \
     --env-var adminPassword="$ADMIN_PASSWORD" \
     --folder "00 Setup" --folder "10 Smoke" --folder "99 Cleanup" \
     -r cli,json --reporter-json-export runs/api/$PREFIX-smoke.json | tee -a runs/api/$PREFIX-smoke-cli.txt; echo "newman exit: $?"
   node api/scripts/verdicts.js runs/api/$PREFIX-smoke.json Smoke "$RUN_DATE" > runs/api/$PREFIX-smoke.md
   echo $PREFIX
   ```
5. Run Regression (then the race, with the same run date):
   ```bash
   { echo "Command: npx -y newman@6 run api/shady-meadows-api.postman_collection.json -e api/local.postman_environment.json --env-var adminPassword=\"\$ADMIN_PASSWORD\" --folder \"00 Setup\" --folder \"20 Regression\" --folder \"30 Layer isolation\" --folder \"99 Cleanup\""
     echo "Run date D: $RUN_DATE · App commit (git, now): $(git -C ~/Projects/restful-booker-platform rev-parse HEAD) · Host: http://localhost:3003/api · Collection sha256: $(shasum -a 256 api/shady-meadows-api.postman_collection.json | cut -d' ' -f1)"
   } > runs/api/$PREFIX-regression-cli.txt
   npx -y newman@6 run api/shady-meadows-api.postman_collection.json -e api/local.postman_environment.json \
     --env-var adminPassword="$ADMIN_PASSWORD" \
     --folder "00 Setup" --folder "20 Regression" --folder "30 Layer isolation" --folder "99 Cleanup" \
     -r cli,json --reporter-json-export runs/api/$PREFIX-regression.json | tee -a runs/api/$PREFIX-regression-cli.txt; echo "newman exit: $?"
   node api/scripts/verdicts.js runs/api/$PREFIX-regression.json Regression "$RUN_DATE" > runs/api/$PREFIX-regression.md
   node api/scripts/race.js 20 "$RUN_DATE" > runs/api/$PREFIX-race.md
   echo $PREFIX
   ```
   `noclobber` makes `>` stop if the file already exists. `tee -a` and Newman's JSON export don't follow it, which is why step 3 checks that the prefix is new. With `pipefail`, the exit line is Newman's code, not `tee`'s.
6. Give the API Tester the prefix and the exit code. It writes `runs/api/<prefix>-notes.md`.

**Order of a run:** ask the API Tester for its pre-run checks first and wait for "ready to run"; then run steps 3 to 5; then step 6.

**Searching a log for the password:** search case-sensitively for the exact value. Since v3.4 no request name contains it, so a match means a real leak. (The environment variable is called `adminPassword`, and the login body's field name is part of the API; neither is ever logged.)

In the Postman app, set `adminPassword` (type secret) in the `local` environment, then run the same folders with the Collection Runner, in the same order.

## In CI (GitHub Actions)

`.github/workflows/api-smoke.yml` runs the Smoke suite on every pull request and push to `main` that touches `api/`, and on demand (Actions → API Smoke → Run workflow). It builds restful-booker-platform at the pinned commit with Java 26 and Maven 3.9.14, starts it with `run_locally.sh` (no E2E), runs the health check, then the same Newman command as step 4.

**What makes the job fail (QA lead decision, 2026-11-30, option A):** a verdict that differs from [`baseline/smoke.json`](baseline/smoke.json), in either direction; a case missing or new; or a setup or cleanup step with a failed check. Known bugs keep the suite gate RED (API-011 Question for BUG-01, API-020 Fail for BUG-05), and that is expected. When a bug is fixed, its case turns Pass, the job fails on purpose, and the baseline changes in the triage that confirms the fix.

**The password** comes from the repository secret `ADMIN_PASSWORD` (Settings → Secrets and variables → Actions). The job checks that the run files don't contain it before uploading them, and never uploads the Newman JSON.

**Results:** the verdict table and the baseline check are in the job's summary; the table, the CLI log and the baseline check are attached as the `api-smoke-<run>` artifact for 30 days.

## Dry run

Before the first real run, the collection was run against a small stand-in server written from the code reading. That run only proved that the scripts work: setup, cleanup by query, immediate deletion of bookings a defect creates, the verdict table, and the race script. It is **not** evidence about the app. The first real results come from the local copy.
