#!/usr/bin/env node
// One-time cleanup of the admin inbox on the local copy: deletes the "You have a new booking!" messages that
// earlier API runs left behind (before the collection cleaned up its own messages). It only deletes messages whose
// name matches this suite's test guests; other messages (for example the app's seed messages) are kept.
// Usage: node api/scripts/clean-inbox.js [--dry-run]   (reads ADMIN_PASSWORD or asks for it)
const readline = require('readline');
const BASE = process.env.BASE_URL || 'http://localhost:3003/api';
const DRY = process.argv.includes('--dry-run');
const SUITE_NAMES = /^(Maria |Contact Inbox|José |Ana Gonzalez$|Abcdefghijklmnopqr Gonzalez$)|( Gonzalez| O'Brien| Lee| Abcdefghijklmnopqrstuvwxyzabcd)$/;

function askPassword() {
  if (process.env.ADMIN_PASSWORD) return Promise.resolve(process.env.ADMIN_PASSWORD);
  return new Promise(resolve => {
    const rl = readline.createInterface({ input: process.stdin, output: process.stderr });
    rl._writeToOutput = () => {};
    process.stderr.write('Admin password (not shown): ');
    rl.question('', a => { rl.close(); process.stderr.write('\n'); resolve(a); });
  });
}

(async () => {
  const password = await askPassword();
  const login = await fetch(`${BASE}/auth/login`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ username: 'admin', password }) });
  const token = (await login.json().catch(() => ({}))).token;
  if (!token) { console.log('Login failed, status', login.status); process.exit(2); }
  const cookie = { Cookie: `token=${token}` };
  const list = ((await (await fetch(`${BASE}/message`, { headers: cookie })).json()).messages || []);
  const targets = list.filter(m => /new booking/i.test(m.subject || '') && SUITE_NAMES.test(m.name || ''));
  console.log(`${list.length} messages in the inbox; ${targets.length} are booking messages from the test suite.`);
  for (const m of targets) {
    if (!DRY) await fetch(`${BASE}/message/${m.id}`, { method: 'DELETE', headers: cookie });
  }
  const kept = list.filter(m => !targets.includes(m)).map(m => `${m.id} ${m.name} (${m.subject})`);
  console.log(DRY ? 'Dry run: nothing deleted.' : `Deleted ${targets.length}.`);
  console.log(`Kept ${kept.length}: ${kept.join('; ')}`);
})();
