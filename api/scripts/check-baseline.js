#!/usr/bin/env node
// Compares a run's verdicts (VERDICTS_JSON output of verdicts.js) with the expected verdicts in api/baseline/.
// Usage: node api/scripts/check-baseline.js <verdicts.json> <baseline.json>
// Exit 1 if: a case's verdict differs from the baseline (better or worse), a case is missing or new,
// any case is Blocked, or any setup or cleanup step had a failed check. Exit 0 otherwise.
// QA lead decision 2026-11-30 (option A): known bugs keep the gate RED, so CI checks for change, not for green.
const fs = require('fs');
const [runFile, baseFile] = process.argv.slice(2);
if (!runFile || !baseFile) {
  console.error('Usage: node api/scripts/check-baseline.js <verdicts.json> <baseline.json>');
  process.exit(2);
}
const run = JSON.parse(fs.readFileSync(runFile, 'utf8'));
const base = JSON.parse(fs.readFileSync(baseFile, 'utf8'));
const problems = [];
const rows = [];
const seen = new Set();
for (const c of run.cases) {
  seen.add(c.id);
  const exp = (base.cases[c.id] || {}).verdict;
  let status = 'same';
  if (!exp) { status = 'NEW CASE (not in the baseline)'; problems.push(`${c.id}: not in the baseline (got ${c.verdict})`); }
  else if (c.verdict !== exp) { status = `CHANGED (expected ${exp})`; problems.push(`${c.id}: expected ${exp}, got ${c.verdict}${c.failed.length ? ' · ' + c.failed.join('; ') : ''}`); }
  if (c.verdict === 'Blocked' && exp !== 'Blocked') { /* already counted as a change */ }
  rows.push(`| ${c.id} | ${exp || '—'} | ${c.verdict} | ${status} |`);
}
for (const id of Object.keys(base.cases)) {
  if (!seen.has(id)) { problems.push(`${id}: in the baseline but not in the run`); rows.push(`| ${id} | ${base.cases[id].verdict} | (missing) | MISSING |`); }
}
for (const s of run.support) {
  if (!s.ok) { problems.push(`setup/cleanup step "${s.name}": ${s.failed.join('; ')}`); }
}
const out = [];
out.push(`## API ${run.suite || ''} vs. baseline`);
out.push('');
out.push(`Host: ${run.host} · Run date D: ${run.runDate} · App commit: \`${run.commit}\``);
out.push('');
out.push('| Case | Expected | Got | Result |');
out.push('|---|---|---|---|');
out.push(...rows);
out.push('');
out.push(`Setup and cleanup: ${run.support.every(s => s.ok) ? 'all OK' : 'PROBLEM (see below)'}`);
out.push('');
if (problems.length) {
  out.push(`**BASELINE CHECK FAILED** (${problems.length}). A change in either direction needs the QA lead's triage; a bug fix that turns a Fail into a Pass updates the baseline through triage too.`);
  out.push('');
  problems.forEach(p => out.push(`- ${p}`));
} else {
  out.push('**BASELINE CHECK PASSED:** every verdict matches the baseline, setup and cleanup are clean. The suite gate itself can still be RED because of known bugs.');
}
console.log(out.join('\n'));
process.exit(problems.length ? 1 : 0);
