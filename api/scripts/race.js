#!/usr/bin/env node
// API-055: identical bookings sent at the same time (AC10 under a race condition).
// Usage: node api/scripts/race.js [rounds] [runDate YYYY-MM-DD]
//   rounds defaults to 20; runDate defaults to today's local date, the same rule the collection's Setup uses.
//   Reads ADMIN_PASSWORD, or asks for it. Needs Node 18+. BASE_URL changes the target (default: the local copy).
// Each round books room 2 for its own two nights (D+390+3i to D+392+3i), sends two identical POSTs at once,
// records each request's start and end, counts new bookings in every room (snapshot of all ids before and after),
// deletes them, and finally checks that no booking and no booking message from this script is left.
const readline = require('readline');

const BASE = process.env.BASE_URL || 'http://localhost:3003/api';
const ROUNDS = Number(process.argv[2] || 20);
const pad = n => String(n).padStart(2, '0');
const today = new Date();
const RUN_DATE = process.argv[3] || `${today.getFullYear()}-${pad(today.getMonth() + 1)}-${pad(today.getDate())}`;

function day(n) {
  const d = new Date(RUN_DATE + 'T00:00:00Z');
  d.setUTCDate(d.getUTCDate() + n);
  return d.toISOString().slice(0, 10);
}

function askPassword() {
  if (process.env.ADMIN_PASSWORD) return Promise.resolve(process.env.ADMIN_PASSWORD);
  return new Promise(resolve => {
    const rl = readline.createInterface({ input: process.stdin, output: process.stderr });
    rl._writeToOutput = () => {};
    process.stderr.write('Admin password (not shown): ');
    rl.question('', answer => { rl.close(); process.stderr.write('\n'); resolve(answer); });
  });
}

async function main() {
  console.log(`# API-055 race · ${new Date().toISOString()} · ${ROUNDS} rounds · ${BASE}`);
  console.log(`Run date D = ${RUN_DATE} (local date, same rule as the collection). Command: node api/scripts/race.js ${ROUNDS} ${RUN_DATE}`);
  console.log('Counting: snapshot of every booking id in rooms 0, 1, 2, 3 and 999 before and after each round; "New ids" = ids that appeared in any room.');
  const password = await askPassword();
  const login = await fetch(`${BASE}/auth/login`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ username: 'admin', password }) });
  const token = (await login.json().catch(() => ({}))).token;
  if (!token) { console.log('Blocked: login failed, status', login.status); process.exit(2); }
  const cookie = { Cookie: `token=${token}` };
  const get = async path => (await fetch(`${BASE}${path}`, { headers: cookie })).json().catch(() => ({}));

  const ROOMS = [0, 1, 2, 3, 999];
  const snapshot = async () => {
    const all = [];
    for (const r of ROOMS) for (const b of ((await get(`/booking?roomid=${r}`)).bookings || [])) all.push(b);
    return all;
  };
  const msgs = async () => ((await get('/message')).messages || []);
  const msgBaseline = (await msgs()).reduce((m, x) => Math.max(m, x.id), 0);

  const t0 = process.hrtime.bigint();
  const ms = t => Number((t - t0) / 1000000n);
  let fails = 0, questions = 0, overlapped = 0;
  console.log('\n| Round | Nights | Req 1 status, start-end (ms) | Req 2 status, start-end (ms) | Overlap | New ids (room) | Verdict |');
  console.log('|---|---|---|---|---|---|---|');
  for (let i = 0; i < ROUNDS; i++) {
    const ci = day(390 + i * 3), co = day(392 + i * 3);
    const before = await snapshot();
    if (before.some(b => b.roomid === 2 && b.bookingdates && b.bookingdates.checkin === ci)) { console.log(`| ${i + 1} | ${ci}..${co} | | | | | Blocked (dates already booked; run 99 Cleanup) |`); continue; }
    const beforeIds = new Set(before.map(b => b.bookingid));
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
    const fresh = (await snapshot()).filter(x => !beforeIds.has(x.bookingid));
    const st = [a.status, b.status].sort().join(' + ');
    let verdict = 'Pass';
    if (fresh.length !== 1) { verdict = 'Fail'; fails += 1; } else if (st !== '201 + 409') { verdict = 'Question'; questions += 1; }
    console.log(`| ${i + 1} | ${ci}..${co} | ${a.status}, ${ms(a.s)}-${ms(a.e)} | ${b.status}, ${ms(b.s)}-${ms(b.e)} | ${overlap ? 'yes' : 'no'} | ${fresh.map(x => `${x.bookingid} (${x.roomid})`).join(', ') || 'none'} | ${verdict} |`);
    for (const x of fresh) await fetch(`${BASE}/booking/${x.bookingid}`, { method: 'DELETE', headers: cookie });
  }
  console.log(`\nBody sent in every round (dates change per round): ${JSON.stringify({ roomid: 2, firstname: 'Maria', lastname: 'Gonzalez', depositpaid: false, email: 'maria.gonzalez@example.com', phone: '01234567890', bookingdates: { checkin: 'D+390+3i', checkout: 'D+392+3i' } })}`);
  for (const m of (await msgs()).filter(m => m.id > msgBaseline && /new booking/i.test(m.subject || ''))) {
    await fetch(`${BASE}/message/${m.id}`, { method: 'DELETE', headers: cookie });
  }
  const leftBookings = (await snapshot()).filter(b => b.roomid === 2 && b.bookingdates && b.bookingdates.checkin >= day(390) && b.bookingdates.checkin <= day(390 + ROUNDS * 3)).length;
  const leftMsgs = (await msgs()).filter(m => m.id > msgBaseline && /new booking/i.test(m.subject || '')).length;
  const verdict = fails ? 'Fail' : (questions ? 'Question' : 'Pass');
  console.log(`Rounds where the two requests overlapped in time (client clock): ${overlapped} of ${ROUNDS}.`);
  console.log(`Left behind: ${leftBookings} booking(s) in the race window, ${leftMsgs} booking message(s) after the inbox baseline (id ${msgBaseline}).`);
  console.log(`Verdict: **${verdict}** (AC10: exactly one new booking in every round; expected one 201 and one 409).`);
  process.exit(verdict === 'Fail' || leftBookings || leftMsgs ? 1 : 0);
}

main().catch(e => { console.log('Blocked:', e.message); process.exit(2); });
