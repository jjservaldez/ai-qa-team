import json, uuid, textwrap

import os
HERE = os.path.dirname(os.path.abspath(__file__))
API = os.path.dirname(HERE)
LIB = open(os.path.join(HERE, 'lib.js'), encoding='utf-8').read()
EVAL = "eval(pm.collectionVariables.get('lib'));\n"


def lines(s):
    return textwrap.dedent(s).strip('\n').split('\n')


def ev(listen, src):
    return {"listen": listen, "script": {"type": "text/javascript", "exec": lines(EVAL + textwrap.dedent(src))}}


def req(name, method, path, pre=None, test=None, body=False, auth=False, base='{{baseUrl}}', desc=''):
    headers = []
    if body:
        headers.append({"key": "Content-Type", "value": "application/json"})
    if auth:
        headers.append({"key": "Cookie", "value": "token={{token}}"})
    item = {
        "name": name,
        "request": {
            "method": method,
            "header": headers,
            "url": base + path,
            "description": desc,
        },
        "event": [],
    }
    if body:
        item["request"]["body"] = {"mode": "raw", "raw": "{{reqBody}}", "options": {"raw": {"language": "json"}}}
    if pre:
        item["event"].append(ev("prerequest", pre))
    if test:
        item["event"].append(ev("test", test))
    return item


def folder(name, items, desc=''):
    return {"name": name, "description": desc, "item": items}


# ---------- booking helpers ----------
SNAP_PRE = "L.snapshot('snapBefore');\n"


def reject_tail(tag='[Fail]', label='nothing stored'):
    return f"""
    L.created(function (news) {{
      pm.test('{tag} {label} (no new booking in any room)', function () {{ pm.expect(news.length, 'new ids ' + news.map(function (x) {{ return x.id; }})).to.eql(0); }});
      if (news.length) {{
        news.forEach(function (x) {{ L.del(x.id); }});
        L.note('a defect created ' + news.length + ' booking(s) (ids ' + news.map(function (x) {{ return x.id; }}) + '); deleted right away');
      }}
    }});
    """


ACCEPT_TAIL = """
    var sent = JSON.parse(pm.variables.get('reqBody'));
    L.created(function (news) {
      pm.test('STORE_TAG exactly one new booking stored', function () { pm.expect(news.length).to.eql(1); });
      var b = (news[0] || {}).b;
      if (b) {
        L.known(b.bookingid, b.roomid);
        pm.test('[Fail] AC1: stored room, names and dates match what was sent', function () {
          pm.expect(b.roomid).to.eql(sent.roomid);
          pm.expect(b.firstname).to.eql(sent.firstname);
          pm.expect(b.lastname).to.eql(sent.lastname);
          pm.expect((b.bookingdates || {}).checkin).to.eql(sent.bookingdates.checkin);
          pm.expect((b.bookingdates || {}).checkout).to.eql(sent.bookingdates.checkout);
        });
      }
    });
    """


def post_booking(name, room, ci, co, over_js='null', expect='reject', checks='', tag='[Fail]', desc='', accept_tag='[Fail]', store_tag='[Fail]'):
    pre = f"""
    L.setBody(L.body({room}, {ci}, {co}, {over_js}));
    """ + SNAP_PRE
    if expect == 'reject':
        rejected = f"pm.test('{tag} rejected (not 2xx)', function () {{ pm.expect(pm.response.code).to.not.be.within(200, 299); }});\n" if tag == '[Fail]' else ''
        test = """
        L.timing(); L.record(); L.no5xx();
        """ + rejected + checks + reject_tail(tag)
    else:
        test = """
        L.timing(); L.record(); L.no5xx();
        pm.test('ACCEPT_TAG accepted (2xx; AC9)', function () { pm.expect(pm.response.code).to.be.within(200, 299); });
        pm.test('[Question] exactly 201', function () { pm.expect(pm.response.code).to.eql(201); });
        """.replace('ACCEPT_TAG', accept_tag) + checks + ACCEPT_TAIL.replace('STORE_TAG', store_tag)
    return req(name, 'POST', '/booking', pre=pre, test=test, body=True, desc=desc)


def one_message_naming(field_words, tag='[Fail]'):
    words = json.dumps(field_words)
    return f"""
    var errs = L.errorsList() || [];
    var txt = errs.join(' | ').toLowerCase();
    pm.test('[Question] status 400', function () {{ pm.expect(pm.response.code).to.eql(400); }});
    pm.test('{tag} AC8: exactly one message', function () {{ pm.expect(errs.length, 'messages: ' + txt).to.eql(1); }});
    pm.test('{tag} AC8: the message names the field ({field_words[0]})', function () {{
      pm.expect({words}.some(function (w) {{ return txt.indexOf(w) >= 0; }}), 'messages: ' + txt).to.eql(true);
    }});
    """


def dates_msg(status_label):
    return f"""
    var txt = L.errorsText().toLowerCase();
    pm.test('[Question] {status_label}', function () {{ pm.expect(pm.response.code).to.eql(400); }});
    pm.test('[Fail] AC8: exactly one message', function () {{ pm.expect((L.errorsList() || []).length, 'messages: ' + txt).to.eql(1); }});
    pm.test('[Fail] AC8: the message names Check In or Check Out', function () {{
      pm.expect(/check ?in|check ?out|checkin|checkout|date/.test(txt), 'messages: ' + txt).to.eql(true);
    }});
    """


# ---------- 00 Setup ----------
setup = folder('00 Setup', [
    req('S1 Start run: date, credential check', 'GET', '/room', pre="""
    var now = new Date();
    var pad = function (x) { return (x < 10 ? '0' : '') + x; };
    pm.collectionVariables.set('runDate', now.getFullYear() + '-' + pad(now.getMonth() + 1) + '-' + pad(now.getDate()));
    pm.collectionVariables.set('runNames', '[]');
    pm.collectionVariables.set('notes', '[]');
    if (!pm.environment.get('adminPassword')) {
      console.log('STOP: adminPassword is empty. Set it (type secret) in the local environment.');
      postman.setNextRequest(null);
    }
    """, test="""
    pm.test('[Blocked] adminPassword is set', function () { pm.expect(pm.environment.get('adminPassword')).to.be.ok; });
    pm.test('[Blocked] app reachable (200)', function () { pm.response.to.have.status(200); });
    console.log('runDate = ' + pm.collectionVariables.get('runDate') + '; window D+290 = ' + L.d(290) + ' to D+450 = ' + L.d(450));
    """, desc='Computes the run date D once and stops the run if adminPassword is empty.'),
    req('API-031 Login', 'POST', '/auth/login', pre="""
    pm.variables.set('reqBody', JSON.stringify({ username: 'admin', password: pm.environment.get('adminPassword') }));
    """, test="""
    L.timing();
    var j = L.json() || {};
    pm.test('[Blocked] login 200 with a token', function () { pm.response.to.have.status(200); pm.expect(j.token).to.be.a('string'); });
    if (j.token) { pm.collectionVariables.set('token', j.token); } else { postman.setNextRequest(null); }
    pm.variables.unset('reqBody');
    pm.collectionVariables.set('knownIds', '[]');
    """, body=True, desc='The BFF returns the token in the body ({"token": ...}); later requests send it as the token cookie.'),
    req('S2 Rooms 1-3 exist', 'GET', '/room', test="""
    var j = L.json() || {};
    var ids = (j.rooms || []).map(function (r) { return r.roomid; });
    pm.collectionVariables.set('roomIds', JSON.stringify(ids));
    pm.test('[Blocked] rooms 1, 2 and 3 exist', function () { pm.expect(ids).to.include.members([1, 2, 3]); });
    """),
    req('S3 Cleanup by query (before)', 'GET', '/room', test="""
    L.cleanup(L.rooms(), function (n) {
      console.log('cleanup before the run removed ' + n + ' booking(s) in D-15..D-1 and D+290..D+450 (rooms ' + L.rooms() + ')');
      if (n > 0) { L.note('leftovers from an earlier run removed: ' + n); }
    });
    """, desc='Deletes every booking in D+290..D+450 for every room plus 999.'),
    req('S4 Record the inbox baseline', 'GET', '/message', auth=True, test="""
    var list = ((L.json() || {}).messages || []);
    var max = list.reduce(function (m, x) { return Math.max(m, x.id); }, 0);
    pm.collectionVariables.set('msgBaseline', String(max));
    pm.test('[Blocked] inbox baseline stored as a number', function () { pm.expect(Number(pm.collectionVariables.get('msgBaseline'))).to.be.a('number').and.not.NaN; pm.expect(pm.response.code).to.eql(200); });
    console.log('inbox baseline: highest message id ' + max + ' (' + list.length + ' messages)');
    """),
], 'Runs before every suite.')

# ---------- 10 Smoke ----------
smoke = folder('10 Smoke', [
    req('API-001 GET rooms', 'GET', '/room', test="""
    L.timing(); L.record(); L.no5xx();
    pm.test('[Question] 200', function () { pm.response.to.have.status(200); });
    var j = L.json() || {};
    var rooms = j.rooms || [];
    pm.test('[Question] rooms 1, 2 and 3 listed with id, name, type and price > 0', function () {
      [1, 2, 3].forEach(function (id) {
        var r = rooms.filter(function (x) { return x.roomid === id; })[0];
        pm.expect(r, 'room ' + id).to.be.ok;
        pm.expect(r.roomName).to.be.a('string');
        pm.expect(r.type).to.be.a('string');
        pm.expect(r.roomPrice).to.be.a('number').and.above(0);
      });
    });
    var r1 = rooms.filter(function (x) { return x.roomid === 1; })[0];
    if (r1) { pm.collectionVariables.set('room1Name', r1.roomName); pm.collectionVariables.set('room1Price', String(r1.roomPrice)); }
    L.note('fields of room 1: ' + (r1 ? Object.keys(r1).join(', ') : 'none'));
    """),
    req('API-002 GET room 1', 'GET', '/room/1', test="""
    L.timing(); L.record(); L.no5xx();
    pm.test('[Question] 200', function () { pm.response.to.have.status(200); });
    var j = L.json() || {};
    var name = pm.collectionVariables.get('room1Name'), price = pm.collectionVariables.get('room1Price');
    pm.test('[Question] same name and price as API-001', function () {
      pm.expect(name, 'API-001 values missing').to.be.ok;
      pm.expect(j.roomid).to.eql(1);
      pm.expect(j.roomName).to.eql(name);
      pm.expect(String(j.roomPrice)).to.eql(price);
    });
    """),
    post_booking('API-010 Create booking A (room 1, D+300-302)', 1, 300, 302, expect='accept', checks="""
    var j = L.json() || {};
    var s0 = JSON.parse(pm.variables.get('reqBody'));
    pm.test('[Fail] AC1: the body echoes room, names and dates as sent', function () {
      pm.expect(j.roomid).to.eql(s0.roomid);
      pm.expect(j.firstname).to.eql(s0.firstname);
      pm.expect(j.lastname).to.eql(s0.lastname);
      pm.expect((j.bookingdates || {}).checkin).to.eql(s0.bookingdates.checkin);
      pm.expect((j.bookingdates || {}).checkout).to.eql(s0.bookingdates.checkout);
    });
    L.note('bookingid in body: ' + (j.bookingid !== undefined));
    """),
    req('API-011 Duplicate booking A', 'POST', '/booking', pre="""
    L.setBody(L.body(1, 300, 302, null));
    L.snapshot('snapBefore');
    L.list(1, function (e, arr) {
      var a = arr.filter(function (b) { return L.match(b, 300, 302); });
      pm.collectionVariables.set('anchorPresent', String(a.length === 1));
      pm.collectionVariables.set('anchorId', a.length === 1 ? String(a[0].bookingid) : '');
    });
    """, test="""
    L.timing(); L.record(); L.no5xx();
    pm.test('[Blocked] anchor A exists (created by API-010)', function () { pm.expect(pm.collectionVariables.get('anchorPresent')).to.eql('true'); });
    L.note('anchor A id compared: ' + (pm.collectionVariables.get('anchorId') || 'none'));
    pm.test('[Fail] AC10: rejected (not 2xx)', function () { pm.expect(pm.response.code).to.not.be.within(200, 299); });
    L.list(1, function (e, arr) {
      var a = arr.filter(function (b) { return L.match(b, 300, 302); });
      pm.test('[Fail] AC10: room 1 still has exactly one booking for D+300 to D+302, and it is A', function () {
        pm.expect(a.length).to.eql(1);
        pm.expect(String(a[0].bookingid)).to.eql(pm.collectionVariables.get('anchorId'));
      });
    });
    pm.test('[Question] 409', function () { pm.expect(pm.response.code).to.eql(409); });
    var j = L.json() || {};
    pm.test('[Question] body uses the errors array (BUG-01)', function () { pm.expect(j.errors).to.be.an('array'); });
    """ + reject_tail('[Fail]', 'AC10: no second booking'), body=True),
    post_booking('API-020 Firstname too short (Al)', 3, 340, 341, over_js="{ firstname: 'Al' }",
                 checks=one_message_naming(['firstname', 'first name'])),
], 'Smoke: API-001, 002, 010, 011, 020. Run as 00 Setup -> 10 Smoke -> 99 Cleanup. The gate is green only if every case is Pass.')

# ---------- 20 Regression ----------
reg = []
reg.append(post_booking('R00 Create anchor A (room 1, D+300-302)', 1, 300, 302, expect='accept'))
reg.append(req('R01 Anchor A is the only booking in room 1', 'GET', '/room', test="""
L.list(1, function (e, arr) {
  var inWin = arr.filter(function (b) { return L.inWindow(b, 290, 450); });
  pm.test('[Blocked] only anchor A in room 1 for D+290..D+450', function () {
    pm.expect(inWin.length).to.eql(1);
    pm.expect(L.match(inWin[0], 300, 302)).to.eql(true);
  });
  if (inWin[0]) { pm.collectionVariables.set('anchorId', String(inWin[0].bookingid)); }
});
"""))
reg.append(req('API-003 GET room 999', 'GET', '/room/999', test="""
L.timing(); L.record(); L.no5xx();
pm.test('[Question] 404', function () { pm.expect(pm.response.code).to.eql(404); });
"""))
avail = lambda n, ci, co, tests: req(n, 'GET', '/room?checkin={{ci}}&checkout={{co}}', pre=f"""
pm.variables.set('ci', L.d({ci})); pm.variables.set('co', L.d({co}));
""", test=tests)
reg.append(avail('API-005 Availability, free window', 380, 382, """
L.timing();
pm.test('[Question] 200', function () { pm.response.to.have.status(200); });
var ids = ((L.json() || {}).rooms || []).map(function (r) { return r.roomid; });
var all = JSON.parse(pm.collectionVariables.get('roomIds') || '[]');
L.note('expected rooms (from S2) ' + all + '; listed ' + ids);
pm.test('[Question] every room from S2 listed', function () { pm.expect(ids).to.include.members(all); });
"""))
reg.append(avail('API-006 Availability, A fully inside', 299, 303, """
L.timing();
var ids = ((L.json() || {}).rooms || []).map(function (r) { return r.roomid; });
L.note('listed ' + ids);
pm.test('[Question] room 1 not listed (assumption based on AC10)', function () { pm.expect(ids).to.not.include(1); });
pm.test('[Question] rooms 2 and 3 listed', function () { pm.expect(ids).to.include.members([2, 3]); });
"""))
reg.append(avail('API-007 Availability, partial overlap with A', 301, 304, """
L.timing();
var ids = ((L.json() || {}).rooms || []).map(function (r) { return r.roomid; });
L.note('listed ' + ids);
pm.test('[Question] room 1 not listed (assumption based on AC10; H-2, CAND-18)', function () { pm.expect(ids).to.not.include(1); });
"""))
reg.append(avail('API-009 Availability, overlap with the start of A', 298, 301, """
L.timing();
var ids = ((L.json() || {}).rooms || []).map(function (r) { return r.roomid; });
L.note('listed ' + ids);
pm.test('[Question] room 1 not listed (assumption based on AC10; H-2, CAND-18)', function () { pm.expect(ids).to.not.include(1); });
"""))
reg.append(avail('API-008 Availability, reversed range over A (D+302 to D+299)', 302, 299, """
L.timing(); L.record(); L.no5xx();
var code = pm.response.code;
var ids = ((L.json() || {}).rooms || []).map(function (r) { return r.roomid; });
L.note('listed ' + ids + ' (if room 1 is missing, the range was swapped; if all rooms are listed, it was ignored)');
pm.test('[Question] a 4xx, or a 200 with no rooms listed (assumption based on AC11)', function () {
  pm.expect((code >= 400 && code < 500) || (code === 200 && ids.length === 0), 'status ' + code + ', rooms ' + ids).to.eql(true);
});
"""))
dup_checks = "pm.test('[Question] 409', function () { pm.expect(pm.response.code).to.eql(409); });"
reg.append(post_booking('API-012 Partial overlap (room 1, D+301-303)', 1, 301, 303, checks=dup_checks))
reg.append(post_booking('API-018 Encloses A (room 1, D+299-303)', 1, 299, 303, checks=dup_checks))
b2b_pre = """
L.list(1, function (e, arr) {
  pm.collectionVariables.set('anchorPresent', String(arr.some(function (b) { return L.match(b, 300, 302); })));
});
"""
for name, ci, co, h in [('API-013 Back-to-back after A (D+302-304)', 302, 304, ''), ('API-014 Back-to-back before A (D+298-300)', 298, 300, '; H-3, PO-8')]:
    reg.append(req(name, 'POST', '/booking', pre=f"""
    L.setBody(L.body(1, {ci}, {co}, null));
    L.snapshot('snapBefore');
    {b2b_pre}
    """, test=f"""
    L.timing(); L.record(); L.no5xx();
    pm.test('[Blocked] anchor A exists', function () {{ pm.expect(pm.collectionVariables.get('anchorPresent')).to.eql('true'); }});
    pm.test('[Question] 201, back-to-back allowed (assumption{h})', function () {{ pm.expect(pm.response.code).to.eql(201); }});
    var code = pm.response.code;
    var sent = JSON.parse(pm.variables.get('reqBody'));
    L.created(function (news) {{
      pm.test('[Question] new bookings match the status (1 if 201, 0 otherwise)', function () {{ pm.expect(news.length).to.eql(code === 201 ? 1 : 0); }});
      news.forEach(function (x) {{ L.known(x.id, x.room); }});
      if (news.length === 1) {{
        var b = news[0].b;
        pm.test('[Fail] AC1: stored room, names and dates match what was sent', function () {{
          pm.expect(b.roomid).to.eql(sent.roomid);
          pm.expect(b.firstname).to.eql(sent.firstname);
          pm.expect(b.lastname).to.eql(sent.lastname);
          pm.expect((b.bookingdates || {{}}).checkin).to.eql(sent.bookingdates.checkin);
          pm.expect((b.bookingdates || {{}}).checkout).to.eql(sent.bookingdates.checkout);
        }});
      }}
    }});
    """, body=True))
reg.append(post_booking('API-015 Reversed dates (room 2, D+311 to D+309)', 2, 311, 309, checks=dates_msg('status 400 (409 is a Question, PO-7)')))
reg.append(post_booking('API-016 Same day, 0 nights (room 2, D+313)', 2, 313, 313, checks=dates_msg('status 400 (409 is a Question, PO-7)')))
reg.append(req('API-017 No bookingdates (room 2)', 'POST', '/booking', pre="""
var b = L.body(2, 308, 309, null); delete b.bookingdates; L.setBody(b);
L.snapshot('snapBefore');
""", test="""
L.timing(); L.record(); L.no5xx();
""" + dates_msg('status 400 (409 is a Question)') + reject_tail(), body=True))
for name, over, ci, co in [('API-019a Invalid date 2026-13-45', "{ bookingdates: { checkin: '2026-13-45', checkout: L.d(316) } }", 315, 316),
                           ('API-019b Invalid date abc', "{ bookingdates: { checkin: 'abc', checkout: L.d(318) } }", 317, 318)]:
    reg.append(req(name, 'POST', '/booking', pre=f"""
    L.setBody(L.body(2, {ci}, {co}, {over}));
    L.snapshot('snapBefore');
    """, test="""
    L.timing(); L.record(); L.no5xx();
    """ + dates_msg('400') + reject_tail(), body=True))
reg.append(post_booking('API-019c Past dates (room 2, D-10 to D-8)', 2, -10, -8, tag='[Question]', checks="""
pm.test('[Question] rejected (no AC covers past dates; CAND-08, PO-2)', function () { pm.expect(pm.response.code).to.be.within(400, 499); });
"""))
val = [
    ('API-021 Firstname 19 chars', 342, 343, "{ firstname: 'Abcdefghijklmnopqrs' }", ['firstname', 'first name']),
    ('API-022 Lastname 31 chars', 344, 345, "{ lastname: 'Abcdefghijklmnopqrstuvwxyzabcde' }", ['lastname', 'last name']),
    ('API-023 Email test.com', 346, 347, "{ email: 'test.com' }", ['email']),
    ('API-024 Phone 10 chars', 348, 349, "{ phone: '0123456789' }", ['phone']),
    ('API-050 Firstname blank', 354, 355, "{ firstname: '   ' }", ['firstname', 'first name']),
    ('API-051 Firstname 10,000 chars', 356, 357, "{ firstname: new Array(10001).join('a') }", ['firstname', 'first name']),
]
for name, ci, co, over, words in val:
    reg.append(post_booking(name, 3, ci, co, over_js=over, checks=one_message_naming(words)))
reg.append(post_booking('API-025 No email and no phone', 3, 350, 351, over_js="{ email: undefined, phone: undefined }", checks="""
var txt = (L.errorsList() || []).join(' | ').toLowerCase();
pm.test('[Fail] AC6/AC7: rejected (email and phone are required; CAND-20)', function () { pm.expect(pm.response.code).to.be.within(400, 499); });
pm.test('[Fail] AC8: the error messages name Email and Phone', function () { pm.expect(txt).to.include('email'); pm.expect(txt).to.include('phone'); });
"""))
reg.append(req('API-026 Empty body', 'POST', '/booking', pre="""
pm.variables.set('reqBody', '{}');
L.snapshot('snapBefore');
""", test="""
L.timing(); L.record(); L.no5xx();
var txt = (L.errorsList() || []).join(' | ').toLowerCase();
pm.test('[Question] 400 (409 is a Question)', function () { pm.expect(pm.response.code).to.eql(400); });
pm.test('[Fail] AC8: messages name Firstname, Lastname, Email and Phone', function () {
  ['first', 'last', 'email', 'phone'].forEach(function (w) { pm.expect(txt, 'messages: ' + txt).to.include(w); });
});
""" + reject_tail(), body=True))
reg.append(post_booking('API-027 Room 999 does not exist', 999, 352, 353, tag='[Question]', checks="""
pm.test('[Question] rejected with a 4xx (assumption; H-6, CAND-21)', function () { pm.expect(pm.response.code).to.be.within(400, 499); });
"""))
for name, ci, co, over in [("API-052a Lastname O'Brien", 358, 359, "{ lastname: \"O'Brien\" }"),
                           ('API-052b Firstname José', 360, 361, "{ firstname: 'José' }")]:
    reg.append(post_booking(name, 3, ci, co, over_js=over, expect='accept', accept_tag='[Question]', store_tag='[Question]'))
for name, rid in [('API-053a roomid 0', '0'), ('API-053b roomid "abc"', "'abc'")]:
    reg.append(req(name, 'POST', '/booking', pre=f"""
    L.setBody(L.body(3, 378, 379, {{ roomid: {rid} }}));
    L.snapshot('snapBefore');
    """, test="""
    L.timing(); L.record(); L.no5xx();
    pm.test('[Question] 400', function () { pm.expect(pm.response.code).to.eql(400); });
    """ + reject_tail(), body=True))
for sub, ci, co, over in [('a firstname 3', 362, 363, "{ firstname: 'Ana' }"),
                          ('b firstname 18', 365, 366, "{ firstname: 'Abcdefghijklmnopqr' }"),
                          ('c lastname 3', 368, 369, "{ lastname: 'Lee' }"),
                          ('d lastname 30', 371, 372, "{ lastname: 'Abcdefghijklmnopqrstuvwxyzabcd' }"),
                          ('e phone 21', 374, 375, "{ phone: '012345678901234567890' }")]:
    reg.append(post_booking(f'API-028{sub}', 3, ci, co, over_js=over, expect='accept'))
reg.append(req('API-030 Admin list without token', 'GET', '/booking?roomid=1', test="""
L.timing(); L.record();
pm.test('[Question] 401 or 403', function () { pm.expect(pm.response.code).to.be.oneOf([401, 403]); });
pm.test('[Question] security: no booking data in the body', function () { pm.expect(pm.response.text()).to.not.include('bookingid'); });
"""))
reg.append(req('API-032 Login with a wrong credential', 'POST', '/auth/login', pre="""
pm.variables.set('reqBody', JSON.stringify({ username: 'admin', password: 'wrong-password-' + Date.now() }));
""", test="""
L.timing(); L.record();
pm.test('[Question] 401 or 403', function () { pm.expect(pm.response.code).to.be.oneOf([401, 403]); });
pm.test('[Question] security: no token in the body', function () { pm.expect((L.json() || {}).token).to.not.be.ok; });
var sc = pm.response.headers.all().filter(function (h) { return /^set-cookie$/i.test(h.key); }).map(function (h) { return h.value; });
L.note('Set-Cookie headers: ' + (sc.length ? sc.map(function (v) { return v.split('=')[0]; }).join(', ') : 'none'));
pm.test('[Question] security: no token cookie set', function () { pm.expect(sc.some(function (v) { return /^token=/i.test(v); })).to.eql(false); });
pm.variables.unset('reqBody');
""", body=True))
reg.append(req('API-033 Admin list with token (room 1)', 'GET', '/booking?roomid=1', auth=True, test="""
L.timing();
pm.test('[Fail] 200', function () { pm.response.to.have.status(200); });
var arr = (L.json() || {}).bookings || [];
var ids = arr.map(function (b) { return b.bookingid; });
var expected = JSON.parse(pm.collectionVariables.get('knownIds') || '[]').filter(function (x) { return x.room === 1; }).map(function (x) { return x.id; });
L.note('room 1 ids listed ' + ids + '; room-1 bookings this run created ' + expected);
pm.test('[Fail] AC1: A listed with the dates sent', function () { pm.expect(arr.some(function (b) { return L.match(b, 300, 302); })).to.eql(true); });
pm.test('[Fail] every room-1 booking this run created is listed', function () { pm.expect(ids).to.include.members(expected); });
"""))
reg.append(req('API-054a GET booking A without token', 'GET', '/booking/{{anchorId}}', test="""
L.timing(); L.record();
pm.test('[Question] 401 or 403', function () { pm.expect(pm.response.code).to.be.oneOf([401, 403]); });
pm.test('[Question] security: no booking data in the body', function () { pm.expect(pm.response.text()).to.not.include('Gonzalez'); });
"""))
reg.append(req('API-054b PUT booking A without token', 'PUT', '/booking/{{anchorId}}', pre="""
L.setBody(L.body(1, 300, 302, { lastname: 'Changed' }));
""", test="""
L.timing(); L.record();
pm.test('[Question] 401 or 403', function () { pm.expect(pm.response.code).to.be.oneOf([401, 403]); });
L.list(1, function (e, arr) {
  var a = arr.filter(function (b) { return L.match(b, 300, 302); })[0] || {};
  pm.test('[Question] security: A unchanged (lastname still Gonzalez)', function () { pm.expect(a.lastname).to.eql('Gonzalez'); });
});
""", body=True))
reg.append(req('API-035 DELETE booking A without token', 'DELETE', '/booking/{{anchorId}}', test="""
L.timing(); L.record();
pm.test('[Question] 401 or 403', function () { pm.expect(pm.response.code).to.be.oneOf([401, 403]); });
L.count(1, 300, 302, function (n) { pm.test('[Question] security: A still listed', function () { pm.expect(n).to.eql(1); }); });
"""))
reg.append(req('API-056 Contact details reach the admin inbox', 'POST', '/booking', pre="""
var letters = 'abcdefghijklmnopqrstuvwxyz', tag = '';
for (var i = 0; i < 6; i++) { tag += letters[Math.floor(Math.random() * 26)]; }
var last = 'Inbox' + tag;
pm.collectionVariables.set('inboxName', 'Contact ' + last);
L.setBody(L.body(2, 320, 321, { firstname: 'Contact', lastname: last, email: 'contact.' + tag + '@example.com', phone: '0198765432' + '1' }));
L.snapshot('snapBefore');
""", test="""
L.timing(); L.record(); L.no5xx();
pm.test('[Fail] accepted (2xx; AC9)', function () { pm.expect(pm.response.code).to.be.within(200, 299); });
pm.test('[Question] exactly 201', function () { pm.expect(pm.response.code).to.eql(201); });
var sent = JSON.parse(pm.variables.get('reqBody'));
L.created(function (news) {
  pm.test('[Fail] exactly one new booking stored', function () { pm.expect(news.length).to.eql(1); });
  var b = (news[0] || {}).b;
  if (b) {
    L.known(b.bookingid, b.roomid);
    pm.test('[Fail] AC1: stored room, names and dates match what was sent', function () {
      pm.expect(b.roomid).to.eql(sent.roomid); pm.expect(b.firstname).to.eql(sent.firstname); pm.expect(b.lastname).to.eql(sent.lastname);
      pm.expect((b.bookingdates || {}).checkin).to.eql(sent.bookingdates.checkin); pm.expect((b.bookingdates || {}).checkout).to.eql(sent.bookingdates.checkout);
    });
  }
});
var name = pm.collectionVariables.get('inboxName');
pm.sendRequest({ url: L.url('/message'), method: 'GET', header: { Cookie: L.auth() } }, function (e, res) {
  var list = []; try { list = res.json().messages || []; } catch (x) { list = []; }
  var m = list.filter(function (x) { return x.name === name; })[0];
  pm.test('[Question] a message for this booking is in the admin inbox (PO-9)', function () { pm.expect(m, 'name ' + name).to.be.ok; });
  if (!m) { return; }
  pm.sendRequest({ url: L.url('/message/' + m.id), method: 'GET', header: { Cookie: L.auth() } }, function (e2, r2) {
    var msg = {}; try { msg = r2.json(); } catch (x) { msg = {}; }
    L.note('inbox message ' + m.id + ': email ' + msg.email + ', phone ' + msg.phone + ', subject ' + msg.subject);
    pm.test('[Question] the message carries the email and phone that were sent (PO-9)', function () {
      pm.expect(msg.email).to.eql(sent.email);
      pm.expect(msg.phone).to.eql(sent.phone);
    });
    pm.sendRequest({ url: L.url('/message/' + m.id), method: 'DELETE', header: { Cookie: L.auth() } }, function () {});
  });
});
""", body=True))
reg.append(req('API-057 Admin inbox list without token', 'GET', '/message', test="""
L.timing(); L.record();
var list = ((L.json() || {}).messages || []);
L.note('messages listed without a token: ' + list.length + (list.length ? ' (first name field: ' + list[0].name + ')' : ''));
pm.test('[Question] 401 or 403 (assumption: the admin inbox is private; H-7)', function () { pm.expect(pm.response.code).to.be.oneOf([401, 403]); });
"""))
reg.append(req('API-036 Report for room 1', 'GET', '/report/room/1', test="""
L.timing();
pm.test('[Question] 200', function () { pm.response.to.have.status(200); });
var rep = (L.json() || {}).report || [];
L.note('report entries ' + JSON.stringify(rep).slice(0, 500));
pm.test("[Question] an entry with start D+300 and end D+302 exactly (A's stay)", function () {
  pm.expect(rep.some(function (r) { return r.start === L.d(300) && r.end === L.d(302); })).to.eql(true);
});
"""))
regression = folder('20 Regression', reg, 'Run as 00 Setup -> 20 Regression -> 30 Layer isolation -> 99 Cleanup, then scripts/race.js.')

# ---------- 30 Layer isolation ----------
info_ok = "pm.test('[Info] recorded', function () { pm.expect(true).to.eql(true); });"
iso = folder('30 Layer isolation', [
    req('API-040 Room service: GET room 999', 'GET', '/room/999', base='{{roomServiceUrl}}', test="""
    L.record();
    L.note('Info: room service answered ' + pm.response.code + ' with body ' + pm.response.text().slice(0, 1000) + ' (404 here and 500 at the BFF: the BFF converts; 500 here: the defect is in the room service)');
    """ + info_ok),
    req('API-041a Booking service: first POST (room 1, D+384-386)', 'POST', '/booking/', base='{{bookingServiceUrl}}', pre="""
    L.setBody(L.body(1, 384, 386, null));
    """, test="""
    L.record();
    L.note('Info: first POST ' + pm.response.code);
    """ + info_ok, body=True),
    req('API-041b Booking service: duplicate POST, then delete', 'POST', '/booking/', base='{{bookingServiceUrl}}', pre="""
    L.setBody(L.body(1, 384, 386, null));
    """, test="""
    L.record();
    L.note('Info: duplicate POST ' + pm.response.code + ', body "' + pm.response.text().slice(0, 1000) + '" (empty: the BFF invents its error body)');
    L.list(1, function (e, arr) { arr.filter(function (b) { return L.match(b, 384, 386); }).forEach(function (b) { L.del(b.bookingid); }); });
    """ + info_ok, body=True),
    req('API-042 Booking service: firstname Al (room 3, D+398-399)', 'POST', '/booking/', base='{{bookingServiceUrl}}', pre="""
    L.setBody(L.body(3, 398, 399, { firstname: 'Al' }));
    """, test="""
    L.record();
    var j = L.json() || {};
    L.note('Info: service validation ' + pm.response.code + ', fieldErrors ' + JSON.stringify(j.fieldErrors) + ', error ' + j.error);
    """ + info_ok, body=True),
    req('API-043 Booking service: no bookingdates (room 2)', 'POST', '/booking/', base='{{bookingServiceUrl}}', pre="""
    var b = L.body(2, 308, 309, null); delete b.bookingdates; L.setBody(b);
    """, test="""
    L.record();
    L.note('Info: service without dates ' + pm.response.code + ' in ' + pm.response.responseTime + ' ms, body ' + pm.response.text().slice(0, 500) + ' (compare with API-017 at the BFF)');
    """ + info_ok, body=True),
], 'Diagnostic. Verdict Info. Needs ports 3000 and 3001.')

# ---------- 99 Cleanup ----------
cleanup = folder('99 Cleanup', [
    req('C1 Cleanup by query (after)', 'GET', '/room', test="""
    L.cleanup(L.rooms(), function (n) { console.log('cleanup after the run removed ' + n + ' booking(s)'); });
    L.cleanMessages(function (n) { console.log('cleanup removed ' + n + ' booking message(s) this run created in the admin inbox (matched by guest name)'); });
    """),
    req('C2 Nothing left in the window', 'GET', '/room', test="""
    var rooms = L.rooms(), left = 0, pending = rooms.length;
    rooms.forEach(function (room) {
      L.list(room, function (e, arr) {
        left += arr.filter(function (b) { return L.inWindow(b, -15, -1) || L.inWindow(b, 290, 450); }).length;
        pending -= 1;
        if (!pending) {
          pm.test('[Fail] no bookings left in D-15..D-1 or D+290..D+450', function () { pm.expect(left).to.eql(0); });
          console.log('NOTES ' + pm.collectionVariables.get('notes'));
          L.runMessages(function (msgs) {
            pm.test('[Fail] no booking messages from this run left in the inbox', function () { pm.expect(msgs.length).to.eql(0); });
          });
        }
      });
    });
    """),
], 'Runs after every suite.')

collection = {
    "info": {
        "_postman_id": str(uuid.uuid5(uuid.NAMESPACE_URL, 'ai-qa-team/shady-meadows-api')),
        "name": "Shady Meadows API",
        "description": "API tests for the booking flow of restful-booker-platform (local copy, commit efe2deb), part of the ai-qa-team portfolio. Test design: api/test-cases.md (v3.5). Test names start with the verdict a failure means: [Fail], [Question], [Blocked] or [Info]. Run with Newman: see api/README.md.",
        "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json",
    },
    "item": [setup, smoke, regression, iso, cleanup],
    "event": [{"listen": "test", "script": {"type": "text/javascript", "exec": [
        "// Runs after every request (not after pm.sendRequest calls): records the request's own status and time.",
        "pm.test('[Status] ' + pm.response.code + ' · ' + pm.response.responseTime + ' ms', function () {});"
    ]}}],
    "variable": [
        {"key": "lib", "value": LIB},
        {"key": "runDate", "value": ""},
        {"key": "token", "value": ""},
        {"key": "notes", "value": "[]"},
        {"key": "roomIds", "value": "[1,2,3]"},
        {"key": "anchorId", "value": ""},
        {"key": "runNames", "value": "[]"},
    ],
}
env = {
    "id": str(uuid.uuid5(uuid.NAMESPACE_URL, 'ai-qa-team/env-local')),
    "name": "local",
    "values": [
        {"key": "baseUrl", "value": "http://localhost:3003/api", "type": "default", "enabled": True},
        {"key": "roomServiceUrl", "value": "http://localhost:3001", "type": "default", "enabled": True},
        {"key": "bookingServiceUrl", "value": "http://localhost:3000", "type": "default", "enabled": True},
        {"key": "adminPassword", "value": "", "type": "secret", "enabled": True},
    ],
}

TICKETS = {
    'API-003': 'CAND-14', 'API-007': 'CAND-18', 'API-009': 'CAND-18', 'API-008': 'BACKLOG #2 · BUG-02',
    'API-011': 'BUG-01', 'API-014': 'PO-8', 'API-015': 'BUG-02 · PO-7 · BUG-05', 'API-016': 'BUG-02 · PO-7 · BUG-05',
    'API-017': 'CAND-19 · BUG-05', 'API-019a': 'BUG-05', 'API-019b': 'BUG-05', 'API-019c': 'CAND-08 · PO-2',
    'API-020': 'BUG-05', 'API-021': 'BUG-05', 'API-022': 'BUG-05', 'API-024': 'BUG-05', 'API-051': 'BUG-05',
    'API-023': 'BUG-05 (format message accepted as naming the field)', 'API-025': 'CAND-20', 'API-026': 'CAND-20 · BUG-05',
    'API-027': 'CAND-21', 'API-056': 'PO-9', 'API-057': 'CAND-22', 'API-055': 'AC10',
}
for f in collection['item']:
    for it in f['item']:
        key = it['name'].split(' ')[0]
        if key in TICKETS:
            it['request']['description'] = 'Ticket: ' + TICKETS[key]
        elif key.startswith('API-'):
            it['request']['description'] = 'Ticket: none'
json.dump(collection, open(os.path.join(API, 'shady-meadows-api.postman_collection.json'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
json.dump(env, open(os.path.join(API, 'local.postman_environment.json'), 'w', encoding='utf-8'), indent=2)
print('requests:', sum(len(f['item']) for f in collection['item']))
