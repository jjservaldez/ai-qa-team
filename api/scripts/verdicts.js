#!/usr/bin/env node
// Turns a Newman JSON report into a per-case verdict table (Markdown).
// Usage: node api/scripts/verdicts.js <newman-report.json> [suite name] [run date D, YYYY-MM-DD]
// Verdict rule (api/test-cases.md): a failed [Blocked] check -> Blocked; else a failed [Fail] check -> Fail;
// else a failed [Question] check -> Question; [Info] cases -> Info; otherwise Pass.
// A case where no check besides [Status] ran is Blocked ("no checks ran").
// Setup and cleanup steps (and the API-031 login) are listed separately.
const fs = require('fs');
const os = require('os');
const { execSync } = require('child_process');

const file = process.argv[2];
const suite = process.argv[3] || '';
const runDate = process.argv[4] || '';
if (!file) {
  console.error('Usage: node api/scripts/verdicts.js <newman-report.json> [suite name]');
  process.exit(1);
}
const report = JSON.parse(fs.readFileSync(file, 'utf8'));
const run = report.run;

// Newman lists every pm.sendRequest made by a script as another execution of the same item.
// The first execution of an item is its own request; checks are collected from all of them.
// Ticket per case, from each request's description ("Ticket: ...") in the collection the report embeds.
const tickets = {};
(function walk(items) {
  for (const it of items || []) {
    if (it.item) walk(it.item);
    const d = it.request && it.request.description;
    const text = typeof d === 'string' ? d : (d && d.content) || '';
    const m = text.match(/Ticket:\s*(.+)/);
    if (m) tickets[it.id] = m[1].trim();
  }
})((report.collection || {}).item);
const groups = new Map();
for (const ex of run.executions) {
  const id = ex.item.id || ex.item.name;
  if (!groups.has(id)) groups.set(id, []);
  groups.get(id).push(ex);
}
const finalRows = [];
const support = [];
for (const list of groups.values()) {
  const main = list[0];
  const name = main.item.name;
  const assertions = list.flatMap(ex => ex.assertions || []);
  const failed = [...new Set(assertions.filter(a => a.error).map(a => a.assertion))];
  const statusCheck = assertions.map(a => a.assertion).find(a => a.startsWith('[Status] ')) || '';
  const [, code = '', ms = ''] = statusCheck.match(/^\[Status\] (\d+) · (\d+) ms/) || [];
  const scriptErrors = (run.failures || []).filter(f => f.source && f.source.name === name && f.error && f.error.name !== 'AssertionError');
  let verdict = 'Pass';
  if (assertions.some(a => a.assertion.startsWith('[Info]'))) verdict = 'Info';
  if (failed.some(a => a.startsWith('[Question]'))) verdict = 'Question';
  if (failed.some(a => a.startsWith('[Fail]'))) verdict = 'Fail';
  if (failed.some(a => a.startsWith('[Blocked]')) || scriptErrors.length) verdict = 'Blocked';
  // A case where no check besides [Status] ran is never a Pass (no evidence): Blocked.
  const ranChecks = assertions.filter(a => !a.assertion.startsWith('[Status] '));
  const noChecks = /^API-/.test(name) && ranChecks.length === 0;
  if (noChecks) verdict = 'Blocked';
  const row = {
    name,
    ticket: tickets[main.item.id] || '',
    verdict,
    status: code || (main.requestError ? 'no response' : ''),
    ms,
    failed: failed.concat(scriptErrors.map(e => `script error: ${e.error.message}`), noChecks ? ['no checks ran'] : []),
  };
  if (/^API-/.test(name) && name !== 'API-031 Login') finalRows.push(row); else support.push(row);
}
let host = 'not known';
try { const u = run.executions[0].request.url; host = `${u.protocol}://${u.host.join('.')}${u.port ? ':' + u.port : ''}`; } catch (e) { /* no executions */ }
const count = v => finalRows.filter(r => r.verdict === v).length;

const out = [];
out.push(`# API run${suite ? ` (${suite})` : ''}`);
out.push('');
let commit = 'commit not known';
try { commit = execSync(`git -C ${process.env.APP_DIR || os.homedir() + '/Projects/restful-booker-platform'} rev-parse HEAD`, { stdio: ['ignore', 'pipe', 'ignore'] }).toString().trim(); } catch (e) { /* not on the Mac with the app */ }
out.push(`Report: \`${file}\` · Host: ${host} · Run date D: ${runDate || 'not given'} (local date of the machine that ran Newman) · Started: ${new Date(run.timings.started).toISOString()} (UTC) · Duration: ${Math.round((run.timings.completed - run.timings.started) / 1000)} s`);
out.push('');
out.push(`Environment: local copy of restful-booker-platform at \`${commit}\` (read with git when this table was generated), started with \`run_locally.sh\` (development build). Results apply only to this copy.`);
out.push('');
out.push(`| Pass | Fail | Question | Blocked | Info |`);
out.push(`|---|---|---|---|---|`);
out.push(`| ${count('Pass')} | ${count('Fail')} | ${count('Question')} | ${count('Blocked')} | ${count('Info')} |`);
out.push('');
const gated = finalRows.filter(r => r.verdict !== 'Info');
out.push(`**Gate: ${gated.every(r => r.verdict === 'Pass') ? 'GREEN' : 'RED'}** (green only if every case is Pass; QA lead decision 2026-11-29).`);
out.push('');
out.push('| Case | Verdict | Ticket | Status | Time (ms) | Failed checks |');
out.push('|---|---|---|---|---|---|');
for (const r of finalRows) {
  out.push(`| ${r.name} | ${r.verdict} | ${r.ticket || '—'} | ${r.status} | ${r.ms} | ${r.failed.join('<br>').replace(/\|/g, '\\|') || '—'} |`);
}
out.push('');
out.push('## Setup and cleanup');
out.push('');
out.push('| Step | Result | Failed checks |');
out.push('|---|---|---|');
for (const r of support) {
  out.push(`| ${r.name} | ${r.failed.length ? 'Problem' : 'OK'} | ${r.failed.join('<br>').replace(/\|/g, '\\|') || '—'} |`);
}
console.log(out.join('\n'));
// Machine-readable copy for the CI baseline check (api/scripts/check-baseline.js).
if (process.env.VERDICTS_JSON) {
  fs.writeFileSync(process.env.VERDICTS_JSON, JSON.stringify({
    suite, runDate, host, commit,
    cases: finalRows.map(r => ({ id: r.name.split(' ')[0], name: r.name, verdict: r.verdict, ticket: r.ticket || '', failed: r.failed })),
    support: support.map(r => ({ name: r.name, ok: r.failed.length === 0, failed: r.failed })),
  }, null, 2));
}
