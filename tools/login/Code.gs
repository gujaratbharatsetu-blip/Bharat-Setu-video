/* ભારત સેતુ લૉગિન: runs as a Google Apps Script web app in the channel's own Google account.
   Sends the login code by SMS (StartMessaging), and writes people and likes to the private sheet "ભારત સેતુ લોકો અને લાઈક".
   The SMS key is kept only in Project Settings > Script properties, name SM_KEY. */
const DAY_MAX = 100;   // at most this many SMS a day in all, so that nobody can empty the wallet
const NUM_MAX = 4;     // and this many a day to one number
const OWNER = '9326358974'; // the channel's public number: only its login may open the owner page (website/malik)
const PR = PropertiesService.getScriptProperties();
function setup() {
  if (!PR.getProperty('SECRET')) PR.setProperty('SECRET', Utilities.getUuid() + Utilities.getUuid());
  if (!PR.getProperty('SHEET')) {
    const s = SpreadsheetApp.create('ભારત સેતુ લોકો અને લાઈક');
    const a = s.getSheets()[0].setName('લોકો'), b = s.insertSheet('લાઈક'), c = s.insertSheet('વિડિયો પ્રમાણે');
    a.appendRow(['નામ', 'મોબાઇલ', 'જોડાયા', 'કોડ']); b.appendRow(['ક્યારે', 'નામ', 'મોબાઇલ', 'સમાચાર', 'લિંક', 'કોડ', 'વિડિયો']);
    a.getRange('B:B').setNumberFormat('@'); b.getRange('C:C').setNumberFormat('@'); b.getRange('G:G').setNumberFormat('@');
    c.getRange('A1').setFormula('=IFERROR(QUERY(\'લાઈક\'!A2:G,"select D, count(G) where G is not null group by D order by count(G) desc label D \'સમાચાર\', count(G) \'કુલ લાઈક\'",0),"હજી કોઈ લાઈક નથી")');
    [a, b, c].forEach(x => { x.setFrozenRows(1); x.getRange('1:1').setFontWeight('bold').setBackground('#10245e').setFontColor('#ffffff'); });
    a.setColumnWidth(1, 200).setColumnWidth(3, 160); b.setColumnWidth(1, 160).setColumnWidth(4, 480).setColumnWidth(5, 320); c.setColumnWidth(1, 560);
    PR.setProperty('SHEET', s.getId());
  }
  UrlFetchApp.fetch('https://api.startmessaging.com/', { muteHttpExceptions: true });
  console.log('OK ' + SpreadsheetApp.openById(PR.getProperty('SHEET')).getUrl());
}
const tab = n => SpreadsheetApp.openById(PR.getProperty('SHEET')).getSheetByName(n);
const hex = b => b.map(x => ('0' + (x & 255).toString(16)).slice(-2)).join('');
const sign = u => u + '.' + hex(Utilities.computeHmacSha256Signature(u, PR.getProperty('SECRET')));
const who = t => { const u = String(t || '').split('.')[0]; if (!/^[0-9a-f]{12}$/.test(u) || sign(u) !== t) throw 'login';
  const r = tab('લોકો').getDataRange().getValues().find(x => x[3] === u); if (!r) throw 'login'; return { u: u, n: r[0], m: String(r[1]) }; };
// The admin app has its own login: the owner's number, checked by SMS inside the admin app. A login in the news app does not open it.
const asign = u => u + '.' + hex(Utilities.computeHmacSha256Signature('admin.' + u, PR.getProperty('SECRET')));
const boss = t => { const u = String(t || '').split('.')[0]; if (!/^[0-9a-f]{12}$/.test(u) || asign(u) !== t) throw 'login';
  const r = tab('લોકો').getDataRange().getValues().find(x => x[3] === u); if (!r || String(r[1]) !== OWNER) throw 'login'; };
const msgs = () => { try { return JSON.parse(PR.getProperty('MSG') || '[]'); } catch (e) { return []; } };
const now = () => Utilities.formatDate(new Date(), 'Asia/Kolkata', 'dd-MM-yyyy HH:mm');
const text = (s, n) => String(s || '').replace(/[\u0000-\u001f<>]/g, ' ').replace(/^[\s=+\-@']+/, '').trim().slice(0, n);
const mob = m => { m = String(m || '').replace(/\D/g, '').slice(-10); if (!/^[6-9]\d{9}$/.test(m)) throw 'number'; return m; };
const sms = (p, d) => { const k = PR.getProperty('SM_KEY'); if (!k) throw 'off';
  const r = UrlFetchApp.fetch('https://api.startmessaging.com/otp/' + p, { method: 'post', contentType: 'application/json', headers: { 'X-API-Key': k }, payload: JSON.stringify(d), muteHttpExceptions: true });
  let j = {}; try { j = JSON.parse(r.getContentText()); } catch (e) {} return { ok: r.getResponseCode() < 300, c: r.getResponseCode(), j: j, s: r.getContentText() }; };
const GN = ['લાઈટ', 'પીવાનું પાણી', 'રસ્તો', 'ગટર અને સફાઈ', 'દવાખાનું', 'શાળા', 'એસ.ટી. બસ'];
const sendotp = (m, key) => { const C = CacheService.getScriptCache(), d = Utilities.formatDate(new Date(), 'Asia/Kolkata', 'yyyyMMdd');
    const all = PR.getProperty('DAY') === d ? +PR.getProperty('DAYN') : 0, one = +C.get('n' + m) || 0;
    if (all >= DAY_MAX) throw 'full'; if (one >= NUM_MAX) throw 'many';
    const r = sms('send', { phoneNumber: '+91' + m, idempotencyKey: Utilities.getUuid() });
    if (!r.ok) { console.error('send', r.c, r.s.slice(0, 300)); throw /RATE_LIMIT/.test(r.s) ? 'many' : 'sms'; }
    PR.setProperties({ DAY: d, DAYN: String(all + 1) }); C.put('n' + m, String(one + 1), 21600);
    const id = r.j.data && r.j.data.requestId || r.j.requestId; C.put(key + id, m, 600); return id; };
const checkotp = (id, c, key) => { const r = sms('verify', { requestId: id, otpCode: c });
    if (!r.ok || (r.j.data && r.j.data.verified === false)) { console.warn('verify', r.c, r.s.slice(0, 300)); throw /EXPIRED|EXCEEDED|ALREADY/.test(r.s) ? 'late' : 'code'; }
    CacheService.getScriptCache().remove(key + id); };
// ---- Reference IDs (BS101...). The owner makes them in the admin app; a new person who logs in through one is counted for it. No money anywhere: this is only a progress report.
// Tab 'રેફરન્સ ટીમ': id, name, mobile, since, on. Tab 'રેફરન્સ': joined, id, name, mobile, person, hash of mobile, phone, first and last opening of the installed app (ms), openings, same phone.
const HRS = 72, OFF = 3, RT = 'રેફરન્સ ટીમ', RR = 'રેફરન્સ';
const book = (n, h) => { const S = SpreadsheetApp.openById(PR.getProperty('SHEET')); let t = S.getSheetByName(n); if (!t && h) { t = S.insertSheet(n); t.getRange('A:K').setNumberFormat('@'); t.appendRow(h); t.setFrozenRows(1); } return t; };
const rows = n => { const t = book(n); return t ? t.getDataRange().getDisplayValues().slice(1) : []; };
const refid = r => { r = String(r || '').toUpperCase().replace(/[^A-Z0-9]/g, ''); return /^\d{3,5}$/.test(r) ? 'BS' + r : r; };
const team = r => rows(RT).find(x => x[0] === refid(r) && x[4] === '1');
// A phone does not tell anybody that an app was removed. So an app that nobody opened for OFF days counts as closed, and counts again as soon as it is opened.
// k 72 hours full and still in use, z 72 hours full but closed since, w waiting for 72 hours, x closed within the 72 hours, n logged in but app not on the phone, d a phone that was already counted
const rstate = x => { const f = +x[7] || 0, l = +x[8] || 0; return x[10] ? 'd' : !f ? 'n' : l - f >= HRS * 36e5 ? (Date.now() - l > OFF * 864e5 || !x[4] ? 'z' : 'k') : Date.now() - f < HRS * 36e5 ? 'w' : 'x'; };
// Tab 'લોકો', columns F and G: when the installed app was last opened and when the person logged out (ms). k in use, z not opened for OFF days, o logged out, n nothing known yet
const mark = (u, open, out) => { const t = tab('લોકો'), v = t.getDataRange().getDisplayValues(), i = v.findIndex((x, n) => n && x[3] === u); if (!v[0][5]) { t.getRange('F:G').setNumberFormat('@'); t.getRange(1, 6, 1, 2).setValues([['એપ છેલ્લે ખોલી', 'લૉગઆઉટ']]); } if (i > 0) t.getRange(i + 1, 6, 1, 2).setValues([[open === null ? v[i][5] || '' : open, out]]); };
const pstate = x => +x[6] ? 'o' : !+x[5] ? 'n' : Date.now() - x[5] > OFF * 864e5 ? 'z' : 'k';
const phone = d => /^[0-9a-f]{16}$/.test(String(d || '')) ? d : '';
const newref = (rf, n, m, u, dv) => { const T = team(rf); if (!T || T[2] === m) return 0; const h = hex(Utilities.computeHmacSha256Signature('m' + m, PR.getProperty('SECRET'))).slice(0, 24), old = rows(RR); if (old.some(x => x[5] === h)) return 0; dv = phone(dv);
  book(RR, ['જોડાયા', 'રેફરન્સ ID', 'નામ', 'મોબાઇલ', 'કોડ', 'નિશાની', 'ફોન', 'એપ પહેલી વાર ખોલી', 'એપ છેલ્લે ખોલી', 'કેટલી વાર', 'એ જ ફોન']).appendRow([now(), T[0], n, m, u, h, dv, '', '', '0', dv && old.some(x => x[6] === dv) ? '1' : '']); return 1; };
const rteam = () => { const d = now().slice(0, 10), R = rows(RR); return rows(RT).map(t => { const o = { id: t[0], n: t[1], m: t[2], d: t[3], on: +t[4], t: 0, mo: {} }; R.forEach(x => { if (x[1] !== t[0]) return; const k = x[0].slice(3, 10), c = o.mo[k] = o.mo[k] || { l: 0 }; c.l++; const s = rstate(x); c[s] = (c[s] || 0) + 1; if (x[0].slice(0, 10) === d) o.t++; }); return o; }); };
// Google Play reviewers cannot receive an SMS: one made-up number with its own code, kept only in Script properties and in the private sheet, never in this file.
// Run reviewer() once from the editor. To switch the test login off, delete TEST_NUM and TEST_CODE there.
function reviewer() {
  if (!PR.getProperty('TEST_NUM') || !PR.getProperty('TEST_CODE')) { const h = hex(Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, Utilities.getUuid()));
    PR.setProperties({ TEST_NUM: '6' + String(parseInt(h.slice(0, 8), 16) % 1e9).padStart(9, '0'), TEST_CODE: String(100000 + parseInt(h.slice(8, 16), 16) % 900000) }); }
  const S = SpreadsheetApp.openById(PR.getProperty('SHEET')), t = S.getSheetByName('Google ટેસ્ટ') || S.insertSheet('Google ટેસ્ટ');
  t.getRange('B:B').setNumberFormat('@'); t.getRange(1, 1, 2, 2).setValues([['ટેસ્ટ મોબાઇલ નંબર', PR.getProperty('TEST_NUM')], ['ટેસ્ટ કોડ', PR.getProperty('TEST_CODE')]]); t.setColumnWidth(1, 200).setColumnWidth(2, 160);
  console.log('OK');
}
const A = {
  otp(q) { const m = mob(q.m); if (q.adm && m !== OWNER) throw 'owner'; if (q.rf && !team(q.rf)) throw 'ref'; if (!q.adm && !q.rf && m === PR.getProperty('TEST_NUM')) { const id = 'test-' + Utilities.getUuid(); CacheService.getScriptCache().put('r' + id, m, 600); return { r: id }; } // no SMS
    return { r: sendotp(m, 'r') }; },
  ok(q) { const m = CacheService.getScriptCache().get('r' + q.r); if (!m) throw 'late'; if (q.adm && m !== OWNER) throw 'owner'; const n = q.adm ? 'માલિક' : text(q.n, 40); if (n.length < 2) throw 'name';
    if (!/^\d{4,6}$/.test(q.c)) throw 'code';
    const test = String(q.r).indexOf('test-') === 0;
    if (test) { const C = CacheService.getScriptCache(), f = +C.get('tf') || 0; if (q.adm || m !== PR.getProperty('TEST_NUM')) throw 'code'; if (f >= 20) throw 'many';
      if (q.c !== PR.getProperty('TEST_CODE')) { C.put('tf', String(f + 1), 21600); throw 'code'; } C.remove('r' + q.r); }
    else checkotp(q.r, q.c, 'r');
    const t = tab('લોકો'), v = t.getDataRange().getValues(), i = v.findIndex(x => String(x[1]) === m); let u, rf = 0;
    if (i > 0) { u = v[i][3]; if (!q.adm) { t.getRange(i + 1, 1).setValue(n); if (v[i][6]) t.getRange(i + 1, 7).setValue(''); } } else { u = hex(Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, Utilities.getUuid())).slice(0, 12); t.appendRow([n, m, now(), u]); if (q.rf && !q.adm && !test) rf = newref(q.rf, n, m, u, q.dv); }
    return { t: q.adm ? asign(u) : sign(u), n: n, rf: rf }; },
  // The installed app was opened by a logged-in person: the time goes to their row, and to the reference ID if they came through one
  act(q) { const w = who(q.t), T = Date.now(), dv = phone(q.dv); mark(w.u, String(T), ''); const t = book(RR), v = t ? t.getDataRange().getDisplayValues() : [], i = v.findIndex((x, n) => n && x[4] === w.u); if (i < 1) return {}; const x = v[i];
    x[7] = x[7] || String(T); x[8] = String(T); x[9] = String((+x[9] || 0) + 1); if (dv && dv !== x[6] && v.some((y, n) => n && n !== i && y[6] === dv)) x[10] = '1'; if (dv) x[6] = dv;
    t.getRange(i + 1, 7, 1, 5).setValues([x.slice(6, 11)]); return {}; },
  // A new ID is made only after the code sent to that person's own phone is typed in. The key 'x' keeps this code from being used for a login
  refotp(q) { boss(q.t); const m = mob(q.m); if (text(q.n, 40).length < 2) throw 'name'; if (rows(RT).some(x => x[2] === m)) throw 'have'; return { r: sendotp(m, 'x') }; },
  refadd(q) { boss(q.t); const n = text(q.n, 40), m = CacheService.getScriptCache().get('x' + q.r); if (!m) throw 'late'; if (n.length < 2) throw 'name'; if (!/^\d{4,6}$/.test(q.c)) throw 'code'; const v = rows(RT); if (v.some(x => x[2] === m)) throw 'have'; checkotp(q.r, q.c, 'x');
    const id = 'BS' + (v.reduce((a, x) => Math.max(a, +x[0].slice(2) || 0), 100) + 1); book(RT, ['રેફરન્સ ID', 'નામ', 'મોબાઇલ', 'ક્યારથી', 'ચાલુ']).appendRow([id, n, m, now(), '1']); return { id: id, rf: rteam() }; },
  refon(q) { boss(q.t); const t = book(RT), v = rows(RT), i = v.findIndex(x => x[0] === q.id); if (i < 0) throw 'bad'; t.getRange(i + 2, 5).setValue(q.on ? '1' : '0'); return { rf: rteam() }; },
  refd(q) { boss(q.t); return { r: rows(RR).filter(x => x[1] === q.id && (!q.mo || x[0].slice(3, 10) === q.mo)).slice(-1000).reverse().map(x => ({ d: x[0], n: x[2], m: x[3], s: rstate(x), h: +x[7] || 0, z: +x[8] || 0, c: +x[9] || 0 })) }; },
  like(q) { const w = who(q.t), t = tab('લાઈક'), v = t.getDataRange().getValues();
    (q.v || []).slice(0, 50).forEach(x => { if (!/^[\w-]{11}$/.test(x.id)) return; const i = v.findIndex(r => r[5] === w.u && r[6] === x.id);
      if (q.on && i < 0) { const row = [now(), w.n, w.m, text(x.t, 150), 'https://youtu.be/' + x.id, w.u, x.id]; t.appendRow(row); v.push(row); }
      else if (!q.on && i > 0) { t.deleteRow(i + 1); v.splice(i, 1); } }); return {}; },
  // A message to every phone. It waits in MSG; the GitHub job (website/push.py) reads it with doGet?q=msgs and sends it once.
  msg(q) { boss(q.t); const T = text(q.h, 60), B = text(q.b, 160), l = String(q.l || './').trim(), L = msgs(), d = now().slice(0, 10);
    if (T.length < 3) throw 'title'; if (l !== './' && l !== './#vote' && !/^https:\/\/[^\s<>"']{4,300}$/.test(l)) throw 'link';
    if (L.filter(x => x.d.indexOf(d) === 0).length >= 10) throw 'max'; if (L[0] && L[0].h === T && L[0].b === B && Date.now() - L[0].s < 6e5) throw 'dup';
    const m = { id: hex(Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, Utilities.getUuid())).slice(0, 16), h: T, b: B, l: l, d: now(), s: Date.now(), now: q.now ? 1 : 0 };
    PR.setProperty('MSG', JSON.stringify([m].concat(L).slice(0, 12)));
    try { const S = SpreadsheetApp.openById(PR.getProperty('SHEET')); let t = S.getSheetByName('સંદેશ'); if (!t) { t = S.insertSheet('સંદેશ'); t.appendRow(['ક્યારે', 'શીર્ષક', 'સંદેશ', 'લિંક', 'કોડ']); } t.appendRow([m.d, T, B, l, m.id]); } catch (e) { console.error(e); }
    return { msgs: msgs() }; },
  // At night a message waits for 7:00 unless the owner says "now"
  nowmsg(q) { boss(q.t); PR.setProperty('MSG', JSON.stringify(msgs().map(x => { if (x.id === q.id) x.now = 1; return x; }))); return { msgs: msgs() }; },
  // Takes back a message that has not gone out yet
  unmsg(q) { boss(q.t); PR.setProperty('MSG', JSON.stringify(msgs().filter(x => x.id !== q.id))); return { msgs: msgs() }; },
  // Logged out in the app
  out(q) { const w = who(q.t); mark(w.u, null, String(Date.now())); return {}; },
  adm(q) { boss(q.t);
    const P = tab('લોકો').getDataRange().getDisplayValues().slice(1).filter(x => x[3]), K = tab('લાઈક').getDataRange().getDisplayValues().slice(1).filter(x => x[6]), n = {}, v = {};
    K.forEach(x => { n[x[5]] = (n[x[5]] || 0) + 1; const o = v[x[6]] = v[x[6]] || { id: x[6], t: x[3], c: 0, w: [] }; o.c++; if (o.w.length < 100) o.w.push(x[1]); });
    const d = Utilities.formatDate(new Date(), 'Asia/Kolkata', 'dd-MM-yyyy');
    // Visitor counts of the website and the app, left there every five minutes by tools/stats
    let web = null; try { web = JSON.parse(tab('આંકડા').getRange('A1').getValue()); } catch (e) {}
    let G = []; try { G = tab('ગામ').getDataRange().getDisplayValues().slice(1).filter(x => x[16]); } catch (e) {}
    return { web: web, rf: rteam(), gam: { n: G.length, today: G.filter(x => x[0].indexOf(d) === 0).length, r: G.slice(-500).reverse().map(x => x.slice(0, 16)) }, msgs: msgs(), people: P.length, newp: P.filter(x => x[2].indexOf(d) === 0).length, likes: K.length, newl: K.filter(x => x[0].indexOf(d) === 0).length,
      list: P.slice(-300).reverse().map(x => ({ n: x[0], m: x[1], d: x[2], c: n[x[3]] || 0, b: x[4] ? 1 : 0, s: pstate(x), z: +x[5] || 0 })), st: P.reduce((o, x) => { const s = pstate(x); o[s] = (o[s] || 0) + 1; return o; }, {}), top: Object.keys(v).map(k => v[k]).sort((a, b) => b.c - a.c).slice(0, 30), sms: PR.getProperty('DAY') === Utilities.formatDate(new Date(), 'Asia/Kolkata', 'yyyyMMdd') ? +PR.getProperty('DAYN') : 0 }; },
  // Links a phone's notifications (only the hash of its delivery address) to the person logged in on it, so that the owner can see whom a message reached
  dev(q) { const w = who(q.t), p = String(q.p || ''); if (!/^[0-9a-f]{64}$/.test(p)) throw 'bad'; const t = tab('લોકો'), v = t.getDataRange().getValues(); if (!v[0][4]) t.getRange(1, 5).setValue('ફોન');
    v.forEach((x, i) => { if (!i) return; const o = String(x[4] || '').split(' ').filter(Boolean), n = o.filter(y => y !== p); if (x[3] === w.u) n.unshift(p); if (n.join(' ') !== o.join(' ')) t.getRange(i + 1, 5).setValue(n.slice(0, 5).join(' ')); }); return {}; },
  // Whom a message reached: website/push.py leaves short codes in poll/m-ID, made from phone and message, which only this script can turn into names
  got(q) { boss(q.t); if (!/^[0-9a-f]{16}$/.test(q.id)) throw 'bad';
    const r = UrlFetchApp.fetch('https://firestore.googleapis.com/v1/projects/bharat-setu-website/databases/(default)/documents/poll/m-' + q.id, { muteHttpExceptions: true }), f = r.getResponseCode() === 200 ? JSON.parse(r.getContentText()).fields : {};
    if (!f.g) return { old: 1 }; const g = f.g.stringValue.split(' ').filter(Boolean), used = {}, yes = [], no = [];
    // Who joined only after the message went out is left out of "no"; off marks a person with no phone linked for notifications
    const sent = (msgs().filter(x => x.id === q.id)[0] || {}).s || 0, joined = x => { const a = String(x).match(/^(\d\d?)[-\/.](\d\d?)[-\/.](\d{4}),? (\d\d?):(\d\d)/); return a ? Date.UTC(+a[3], a[2] - 1, +a[1], +a[4], +a[5]) - 198e5 : 0; }; let late = 0;
    tab('લોકો').getDataRange().getDisplayValues().slice(1).filter(x => x[3]).forEach(x => { let k = 0; String(x[4] || '').split(' ').filter(Boolean).forEach(p => { const c = hex(Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, p + q.id)).slice(0, 12); if (g.indexOf(c) >= 0) { used[c] = 1; k++; } }); if (k) yes.push({ n: x[0], m: x[1] }); else if (sent && joined(x[2]) > sent) late++; else no.push({ n: x[0], m: x[1], off: x[4] ? 0 : 1 }); });
    return { yes: yes, no: no, late: late, more: g.length - Object.keys(used).length }; },
  // The village report card: one row for each person, replaced when they answer again. g = answers 0 (good), 1, 2 (bad), -1 (does not know); m = marks for the sarpanch or municipality
  gam(q) { const w = who(q.t), v = text(q.v, 40), d = text(q.d, 30), k = text(q.k, 40), a = Array.isArray(q.g) ? q.g : [], m = q.m, x = text(q.x, 200);
    if (v.length < 2 || d.length < 2 || k.length < 2 || a.length !== 7 || a.some(z => [0, 1, 2, -1].indexOf(z) < 0) || a.every(z => z < 0) || !Number.isInteger(m) || m < 0 || m > 10) throw 'bad';
    const S = SpreadsheetApp.openById(PR.getProperty('SHEET')); let t = S.getSheetByName('ગામ');
    if (!t) { t = S.insertSheet('ગામ'); t.getRange('A:T').setNumberFormat('@'); t.appendRow(['ક્યારે', 'નામ', 'મોબાઇલ', 'ગામ', 'તાલુકો', 'જિલ્લો'].concat(GN, ['સરપંચ/પાલિકા', 'કુલ ગુણ', 'સૌથી મોટો પ્રશ્ન', 'કોડ'])); t.setFrozenRows(1); }
    const known = a.filter(z => z >= 0), s = Math.round((known.reduce((n, z) => n + [10, 5, 0][z], 0) + m) * 100 / (known.length * 10 + 10));
    const row = [now(), w.n, w.m, v, k, d].concat(a.map(z => z < 0 ? '-' : String([10, 5, 0][z])), [String(m), String(s), x, w.u]), all = t.getDataRange().getDisplayValues(), i = all.findIndex((r, n) => n && r[16] === w.u);
    if (i > 0) { t.getRange(i + 1, 1, 1, row.length).setValues([row]); all[i] = row; } else { t.appendRow(row); all.push(row); }
    // The average of a village or district is told only when five people have answered
    const av = f => { const r = all.slice(1).filter(f); return r.length < 5 ? null : { n: r.length, s: Math.round(r.reduce((n, z) => n + (+z[14] || 0), 0) / r.length) }; };
    return { s: s, gv: av(r => r[3] === v && r[4] === k && r[5] === d), gd: av(r => r[5] === d) }; },
  del(q) { const w = who(q.t); ['લાઈક', 'ગામ', 'લોકો'].forEach(n => { const t = tab(n); if (!t) return; const v = t.getDataRange().getValues(); for (let i = v.length - 1; i > 0; i--) if (v[i][n === 'લોકો' ? 3 : n === 'ગામ' ? 16 : 5] === w.u) t.deleteRow(i + 1); });
    const t = book(RR), v = t ? t.getDataRange().getDisplayValues() : []; v.forEach((x, i) => { if (i && x[4] === w.u) t.getRange(i + 1, 3, 1, 3).setValues([['(ખાતું કાઢી નાખ્યું)', '', '']]); }); return {}; }
};
function doPost(e) { let o; const L = LockService.getScriptLock();
  try { const q = JSON.parse(e.postData.contents); L.waitLock(q.a === 'act' ? 4000 : 20000); /* logins go first */ if (!Object.prototype.hasOwnProperty.call(A, q.a)) throw 'bad'; o = Object.assign({ ok: 1 }, A[q.a](q)); }
  catch (x) { if (typeof x !== 'string') console.error(x); o = { ok: 0, e: typeof x === 'string' ? x : 'err' }; } finally { L.releaseLock(); }
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function doGet(e) { return ContentService.createTextOutput(e && e.parameter && e.parameter.q === 'msgs' ? JSON.stringify(msgs().filter(x => Date.now() - x.s < 1296e5)) : '{"ok":1}').setMimeType(ContentService.MimeType.JSON); }
