var L = {
  d: function (n) {
    var b = new Date(pm.collectionVariables.get('runDate') + 'T00:00:00Z');
    b.setUTCDate(b.getUTCDate() + n);
    return b.toISOString().slice(0, 10);
  },
  body: function (room, ci, co, over) {
    var b = { roomid: room, firstname: 'Maria', lastname: 'Gonzalez', depositpaid: false,
      email: 'maria.gonzalez@example.com', phone: '01234567890',
      bookingdates: { checkin: L.d(ci), checkout: L.d(co) } };
    if (over) { Object.keys(over).forEach(function (k) { if (over[k] === undefined) { delete b[k]; } else { b[k] = over[k]; } }); }
    return b;
  },
  setBody: function (obj) {
    pm.variables.set('reqBody', JSON.stringify(obj));
    // Guest names this run sent, so cleanup deletes only this run's inbox messages.
    if (obj && (obj.firstname !== undefined || obj.lastname !== undefined)) {
      var names = JSON.parse(pm.collectionVariables.get('runNames') || '[]');
      var n = String(obj.firstname || '') + ' ' + String(obj.lastname || '');
      if (names.indexOf(n) < 0) { names.push(n); pm.collectionVariables.set('runNames', JSON.stringify(names)); }
    }
  },
  url: function (p) { return pm.environment.get('baseUrl') + p; },
  auth: function () { return 'token=' + pm.collectionVariables.get('token'); },
  list: function (room, cb) {
    pm.sendRequest({ url: L.url('/booking?roomid=' + room), method: 'GET', header: { Cookie: L.auth() } }, function (err, res) {
      var arr = [];
      try { arr = res.json().bookings || []; } catch (e) { arr = []; }
      cb(err, arr, res);
    });
  },
  match: function (b, ci, co) { var bd = b.bookingdates || {}; return bd.checkin === L.d(ci) && bd.checkout === L.d(co); },
  inWindow: function (b, from, to) {
    var bd = b.bookingdates || {}, lo = L.d(from), hi = L.d(to);
    return (bd.checkin >= lo && bd.checkin <= hi) || (bd.checkout >= lo && bd.checkout <= hi);
  },
  del: function (id, cb) {
    pm.sendRequest({ url: L.url('/booking/' + id), method: 'DELETE', header: { Cookie: L.auth() } }, function (e, r) { if (cb) { cb(e, r); } });
  },
  count: function (room, ci, co, cb) {
    L.list(room, function (e, arr) { cb(arr.filter(function (b) { return L.match(b, ci, co); }).length, arr); });
  },
  purge: function (room, ci, co, cb) {
    L.list(room, function (e, arr) {
      var t = arr.filter(function (b) { return L.match(b, ci, co); });
      if (!t.length) { if (cb) { cb(0); } return; }
      var k = 0;
      t.forEach(function (b) { L.del(b.bookingid, function () { k += 1; if (k === t.length && cb) { cb(t.length); } }); });
    });
  },
  cleanup: function (rooms, cb) {
    var pending = rooms.length, removed = 0;
    if (!pending) { cb(0); return; }
    rooms.forEach(function (room) {
      L.list(room, function (e, arr) {
        var t = arr.filter(function (b) { return L.inWindow(b, -15, -1) || L.inWindow(b, 290, 450); });
        var n = t.length;
        if (!n) { pending -= 1; if (!pending) { cb(removed); } return; }
        t.forEach(function (b) {
          L.del(b.bookingid, function (e2, r2) {
            pm.test('[Blocked] cleanup: DELETE booking ' + b.bookingid + ' returned 202', function () { pm.expect(r2 && r2.code).to.eql(202); });
            removed += 1; n -= 1; if (!n) { pending -= 1; if (!pending) { cb(removed); } }
          });
        });
      });
    });
  },
  rooms: function () { var r = JSON.parse(pm.collectionVariables.get('roomIds') || '[1,2,3]'); [0, 999].forEach(function (x) { if (r.indexOf(x) < 0) { r.push(x); } }); return r; },
  // Snapshot of every booking id in every room (plus 0 and 999), for "nothing stored" checks that don't depend on dates.
  snapshot: function (key, cb) {
    var rooms = L.rooms(), pending = rooms.length, all = [];
    rooms.forEach(function (room) {
      L.list(room, function (e, arr, res) {
        console.log('snapshot ' + (key || 'after') + ' · room ' + room + ': status ' + (res ? res.code : 'none') + ', ids [' + arr.map(function (b) { return b.bookingid; }).join(',') + ']');
        arr.forEach(function (b) { all.push({ id: b.bookingid, room: b.roomid, bd: b.bookingdates || {}, b: b }); });
        pending -= 1;
        if (!pending) { if (key) { pm.collectionVariables.set(key, JSON.stringify(all.map(function (x) { return x.id; }))); } if (cb) { cb(all); } }
      });
    });
  },
  // New bookings since the pre-request snapshot.
  created: function (cb) {
    var before = JSON.parse(pm.collectionVariables.get('snapBefore') || '[]');
    L.snapshot(null, function (all) {
      var news = all.filter(function (x) { return before.indexOf(x.id) < 0; });
      L.note('new booking ids after the request: [' + news.map(function (x) { return x.id; }).join(',') + ']');
      cb(news);
    });
  },
  known: function (id, room) {
    var k = JSON.parse(pm.collectionVariables.get('knownIds') || '[]');
    if (!k.some(function (x) { return x.id === id; })) { k.push({ id: id, room: room }); }
    pm.collectionVariables.set('knownIds', JSON.stringify(k));
  },
  note: function (msg) {
    var n = JSON.parse(pm.collectionVariables.get('notes') || '[]');
    n.push(pm.info.requestName + ': ' + msg);
    pm.collectionVariables.set('notes', JSON.stringify(n));
    console.log('NOTE ' + pm.info.requestName + ': ' + msg);
  },
  timing: function () { if (pm.response.responseTime > 2000) { L.note('response time ' + pm.response.responseTime + ' ms (over 2 s; reported, not a verdict)'); } },
  json: function () { try { return pm.response.json(); } catch (e) { return null; } },
  no5xx: function () { pm.test('[Fail] no 5xx for client input', function () { pm.expect(pm.response.code).to.be.below(500); }); },
  errorsText: function () {
    var j = L.json();
    if (!j) { return ''; }
    if (Array.isArray(j.errors)) { return j.errors.join(' | '); }
    if (j.error) { return String(j.error); }
    return JSON.stringify(j);
  },
  record: function () {
    var sent = '';
    if (['POST', 'PUT'].indexOf(pm.request.method) >= 0) {
      sent = pm.variables.get('reqBody') || '';
      if (/password/i.test(sent)) { sent = '[not logged]'; }
      if (sent.length > 400) { sent = sent.slice(0, 400) + '...(' + sent.length + ' chars)'; }
    }
    var authSent = pm.request.headers.has('Cookie') || pm.request.headers.has('Authorization');
    L.note((sent ? 'sent ' + sent + ' · ' : '') + 'auth header ' + (authSent ? 'present' : 'absent') + ' · status ' + pm.response.code + ', body ' + pm.response.text().slice(0, 1000));
  },
  messages: function (cb) {
    pm.sendRequest({ url: L.url('/message'), method: 'GET', header: { Cookie: L.auth() } }, function (e, r) {
      var list = []; try { list = r.json().messages || []; } catch (x) { list = []; }
      cb(list);
    });
  },
  // Booking messages created since Setup recorded the highest message id (S4).
  newBookingMessages: function (cb) {
    var base = Number(pm.collectionVariables.get('msgBaseline') || '0');
    L.messages(function (list) { cb(list.filter(function (m) { return m.id > base && /new booking/i.test(m.subject || ''); })); });
  },
  // New booking messages whose guest name this run sent (setBody records the names).
  runMessages: function (cb) {
    var names = JSON.parse(pm.collectionVariables.get('runNames') || '[]');
    L.newBookingMessages(function (list) { cb(list.filter(function (m) { return names.indexOf(m.name) >= 0; }), list); });
  },
  cleanMessages: function (cb) {
    L.runMessages(function (list, allNew) {
      var others = allNew.filter(function (m) { return list.indexOf(m) < 0; });
      if (others.length) { console.log('new booking messages NOT from this run, listed and kept: ids [' + others.map(function (m) { return m.id; }).join(',') + ']'); }
      list.forEach(function (m) { console.log('deleting message ' + m.id + ' (guest ' + m.name + ', from this run)'); });
      if (!list.length) { cb(0); return; }
      var k = 0;
      list.forEach(function (m) {
        pm.sendRequest({ url: L.url('/message/' + m.id), method: 'DELETE', header: { Cookie: L.auth() } }, function (e2, r2) {
          pm.test('[Blocked] cleanup: DELETE message ' + m.id + ' returned 202', function () { pm.expect(r2 && r2.code).to.eql(202); });
          k += 1; if (k === list.length) { cb(list.length); }
        });
      });
    });
  },
  errorsList: function () { var j = L.json(); return (j && Array.isArray(j.errors)) ? j.errors : null; }
};
