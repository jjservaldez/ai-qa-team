#!/usr/bin/env node
// API-055: identical bookings sent at the same time (AC10 under a race condition).
// Usage: node api/scripts/race.js [rounds]   (default 20; reads ADMIN_PASSWORD or asks for it)
// Needs Node 18+ (built-in fetch). Set BASE_URL to change the target (default: the local copy).
// Each round books room 2 for its own two nights (from D+390 on), sends two identical POSTs at once,
// records when each request started and ended, counts what was stored, and deletes it.
const readline = require('readline');

const BASE = process.env.BASE_URL || 'http://localhost:3003/api';
const ROUNDS = Number(process.argv[2] || 20);

function day(n) {
  const now = new Date();
  return new Date(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate() + n)).toISOString().slice(0, 10);
}

function askPassword() {
  if (process.env.ADMIN_PASSWORD) return Promise.resolve(process.env.ADMIN_PASSWORD);
  return new Promise(resolve => {
    const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
    rl._writeToOutput = () => {};
    process.stdout.write('Admin password (not shown): ');
    rl.question('', answer => { rl.close(); process.stdout.write('\n'); resolve(answer); });
  });
}

async function main() {
  const started = new Date();
  console.log(`# API-055 race · ${started.toISOString()} · ${ROUNDS} rounds · ${BASE}`);
  console.log(`Run date D = ${day(0)}. Command: node api/scripts/race.js ${ROUNDS}`);
  const password = await askPassword();
  const login = await fetch(`${BASE}/auth/login`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ username: 'admin', password }) });
  const token = (await login.json().catch(() => ({}))).token;
  if (!token) { console.log('Blocked: login failed, status', login.status); process.exit(2); }
  const cookie = { Cookie: `token=${token}` };
  const list = async () => ((await (await fetch(`${BASE}/booking?roomid=2`, { headers: cookie })).json()).bookings || []);

  const t0 = process.hrtime.bigint();
  const ms = t => Number((t - t0) / 1000000n);
  let fails = 0, questions = 0, overlapped = 0;
  console.log('\n| Round | Nights | Statuses | Req 1 start-end (ms) | Req 2 start-end (ms) | Overlap | Stored | Verdict |');
  console.log('|---|---|---|---|---|---|---|---|');
  for (let i = 0; i < ROUNDS; i++) {
    const ci = day(390 + i * 3), co = day(392 + i * 3);
    const mine = b => b.bookingdates && b.bookingdates.checkin === ci && b.bookingdates.checkout === co;
    if ((await list()).some(mine)) { console.log(`| ${i + 1} | ${ci}..${co} | Blocked: dates already booked; run 99 Cleanup first | | | | | Blocked |`); continue; }
    const body = JSON.stringify({ roomid: 2, firstname: 'Maria', lastname: 'Gonzalez', depositpaid: false, email: 'maria.gonzalez@example.com', phone: '01234567890', bookingdates: { checkin: ci, checkout: co } });
    const send = async () => {
      const s = process.hrtime.bigint();
      const r = await fetch(`${BASE}/booking`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body });
      await r.text();
      return { status: r.status, s, e: process.hrtime.bigint() };
    };
    const [a, b] = await Promise.all([send(), send()]);
    const overlap = a.s < b.e && b.s < a.e;
    if (overlap) overlapped += 1;
    const stored = (await list()).filter(mine);
    const st = [a.status, b.status].sort().join(' + ');
    let verdict = 'Pass';
    if (stored.length !== 1) { verdict = 'Fail'; fails += 1; } else if (st !== '201 + 409') { verdict = 'Question'; questions += 1; }
    console.log(`| ${i + 1} | ${ci}..${co} | ${st} | ${ms(a.s)}-${ms(a.e)} | ${ms(b.s)}-${ms(b.e)} | ${overlap ? 'yes' : 'no'} | ${stored.length} | ${verdict} |`);
    for (const x of stored) await fetch(`${BASE}/booking/${x.bookingid}`, { method: 'DELETE', headers: cookie });
  }
  const verdict = fails ? 'Fail' : (questions ? 'Question' : 'Pass');
  console.log(`\nRounds where the two requests overlapped in time: ${overlapped} of ${ROUNDS}.`);
  console.log(`Verdict: **${verdict}** (AC10: exactly one booking stored in every round; expected one 201 and one 409). Everything created was deleted.`);
  process.exit(verdict === 'Fail' ? 1 : 0);
}

main().catch(e => { console.log('Blocked:', e.message); process.exit(2); });
