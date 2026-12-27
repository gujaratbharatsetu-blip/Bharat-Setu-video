/* ભારત સેતુ આંકડા: reads the visitor counts of the website and the app from Google Analytics every five minutes and leaves them, as one line of JSON, in the tab "આંકડા" of the private sheet. The login script (tools/login) hands them to the admin app.
   A separate project on purpose: the login must never wait for, or lose its permission because of, Analytics.
   Script property SHEET holds the id of the sheet. Run setup() once. */
const GA = 'properties/571607022', SITE = 'ભારત સેતુ વેબસાઇટ', HOST = 'bharatsetunews.com', FROM = 20261228;
// The website is told apart from the app by its address. Until 28 Dec 2026, 00:47 the app lived at that address, so only days from FROM on count as the website.
// The live count has no address in it, so there the page title is used.
const BUTTONS = ['app_button', 'whatsapp_button', 'advert_button', 'tip_button', 'join_button', 'youtube_button', 'instagram_button', 'facebook_button', 'x_button'];
const RANGES = [{ name: 'd', startDate: 'today', endDate: 'today' }, { name: 'w', startDate: '6daysAgo', endDate: 'today' }, { name: 'm', startDate: '27daysAgo', endDate: 'today' }];
const IS = (f, v) => ({ filter: { fieldName: f, inListFilter: { values: v } } });
// Only visitors in India: most hits from abroad come from data centres (Boardman, Ashburn), which are machines, not people
const INDIA = f => ({ andGroup: { expressions: [IS('country', ['India'])].concat(f || []) } });
const run = q => AnalyticsData.Properties.runReport(q, GA);
const sums = (filter) => { const o = {}; (run({ dateRanges: RANGES, metrics: [{ name: 'activeUsers' }, { name: 'screenPageViews' }], dimensionFilter: INDIA(filter) }).rows || []).forEach(r => { o[r.dimensionValues[0].value] = r.metricValues.map(x => +x.value); });
  return { d: o.d || [0, 0], w: o.w || [0, 0], m: o.m || [0, 0] }; };
const events = names => { const o = {}; (run({ dateRanges: RANGES, dimensions: [{ name: 'eventName' }], metrics: [{ name: 'eventCount' }], dimensionFilter: INDIA(IS('eventName', names)) }).rows || []).forEach(r => { const n = r.dimensionValues[0].value; (o[n] = o[n] || { d: 0, w: 0, m: 0 })[r.dimensionValues[1].value] = +r.metricValues[0].value; }); return o; };
function update() {
  const days = []; for (let t = Date.now(), i = 0; i < 28; i++, t -= 864e5) { const x = Utilities.formatDate(new Date(t), 'Asia/Kolkata', 'yyyyMMdd'); if (+x >= FROM) days.push(x); }
  const site = { andGroup: { expressions: [IS('hostName', [HOST]), IS('date', days)] } }, app = { notExpression: site };
  const live = f => { const r = AnalyticsData.Properties.runRealtimeReport({ metrics: [{ name: 'activeUsers' }], dimensionFilter: INDIA(f) }, GA).rows; return r ? +r[0].metricValues[0].value : 0; };
  const now = live(IS('unifiedScreenName', [SITE])), all = live();
  const city = (run({ dateRanges: [RANGES[2]], dimensions: [{ name: 'city' }], metrics: [{ name: 'activeUsers' }], dimensionFilter: INDIA(site), orderBys: [{ desc: true, metric: { metricName: 'activeUsers' } }], limit: 6 }).rows || []).map(r => [r.dimensionValues[0].value, +r.metricValues[0].value]).filter(x => x[0] && x[0] !== '(not set)').slice(0, 5);
  const out = { at: Date.now(), site: Object.assign(sums(site), { now: now, ev: events(BUTTONS), city: city }), app: Object.assign(sums(app), { now: Math.max(0, all - now), ev: events(['app_install']) }) };
  const s = SpreadsheetApp.openById(PropertiesService.getScriptProperties().getProperty('SHEET')); (s.getSheetByName('આંકડા') || s.insertSheet('આંકડા')).getRange('A1').setValue(JSON.stringify(out)); return out;
}
function setup() {
  const o = update(); ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t)); ScriptApp.newTrigger('update').timeBased().everyMinutes(5).create();
  console.log('OK ' + JSON.stringify(o));
}
