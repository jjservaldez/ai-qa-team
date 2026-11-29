#!/usr/bin/env node
// API-055: two identical bookings sent at the same time (AC10 under a race condition).
// Usage: ADMIN_PASSWORD=... node api/scripts/race.js   (or run it and type the password when asked)
// Needs Node 18+ (built-in fetch). Works against the local copy by default; set BASE_URL to change it.
// It creates bookings for room 2, D+390 to D+392, and deletes everything it created before exiting.
const readline = require('readline');

const BASE = process.env.BASE_URL || 'http://localhost:3003/api';

function day(n) {
  const now = new Date();
  const d = new Date(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate() + n));
  return d.toISOString().slice(0, 10);
}

function askPassword() {
  if (process.env.ADMIN_PASSWORD) return Promise.resolve(process.env.ADMIN_PASSWORD);
  return new Promise(resolve => {
    const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
    rl.stdoutMuted = true;
    rl._writeToOutput = s => { if (!rl.stdoutMuted) rl.output.write(s); };
    process.stdout.write('Admin password (not shown): ');
    rl.question('', answer => { rl.close(); process.stdout.write('\n'); resolve(answer); });
  });
}

async function main() {
  const ci = day(390), co = day(392);
  const body = JSON.stringify({ roomid: 2, firstname: 'Maria', lastname: 'Gonzalez', depositpaid: false,
    email: 'maria.gonzalez@example.com', phone: '01234567890', bookingdates: { checkin: ci, checkout: co } });

  const password = await askPassword();
  const login = await fetch(`${BASE}/auth/login`, { method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ username: 'admin', password }) });
  const token = (await login.json().catch(() => ({}))).token;
  if (!token) { console.log('Blocked: login failed, status', login.status); process.exit(2); }
  const cookie = { Cookie: `token=${token}` };

  const list = async () => ((await (await fetch(`${BASE}/booking?roomid=2`, { headers: cookie })).json()).bookings || [])
    .filter(b => b.bookingdates && b.bookingdates.checkin === ci && b.bookingdates.checkout === co);

  const before = await list();
  if (before.length) { console.log(`Blocked: ${before.length} booking(s) already exist for room 2, ${ci} to ${co}. Run 99 Cleanup first.`); process.exit(2); }

  const send = () => fetch(`${BASE}/booking`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body })
    .then(async r => ({ status: r.status, body: (await r.text()).slice(0, 200) }));
  const results = await Promise.all([send(), send()]);
  const stored = await list();

  const statuses = results.map(r => r.status).sort();
  console.log(`API-055 race · room 2 · ${ci} to ${co}`);
  results.forEach((r, i) => console.log(`  request ${i + 1}: ${r.status} ${r.body}`));
  console.log(`  bookings stored for those nights: ${stored.length}`);
  let verdict = 'Pass';
  if (stored.length !== 1) verdict = 'Fail';
  else if (!(statuses[0] === 201 && statuses[1] === 409)) verdict = 'Question';
  console.log(`  verdict: ${verdict} (AC10: exactly one booking stored; expected one 201 and one 409)`);

  for (const b of stored) await fetch(`${BASE}/booking/${b.bookingid}`, { method: 'DELETE', headers: cookie });
  console.log(`  cleanup: deleted ${stored.length} booking(s)`);
  process.exit(verdict === 'Fail' ? 1 : 0);
}

main().catch(e => { console.log('Blocked:', e.message); process.exit(2); });
