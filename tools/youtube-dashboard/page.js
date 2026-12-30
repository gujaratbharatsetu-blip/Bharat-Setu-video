
const fmt = (n) => Math.round(Number(n)).toLocaleString('en-IN');
dash.calc('tshorts', {inputs: ['videos'], title: 'આજના Shorts', description: 'આજે (IST) મૂકેલા Shorts.', fn: (videos) => {
  const ist = (t) => new Date(new Date(t).getTime() + 19800000).toISOString().slice(0, 10);
  return videos.filter((x) => x.published_at && ist(x.published_at) === ist(Date.now()) && /#shorts/i.test(x.video_title)).map((x) => ({id: x.video, title: x.video_title, views: Number(x.video_view_count), comments: Number(x.video_comment_count)})).sort((a, b) => b.views - a.views);
}});
dash.calc('tlong', {inputs: ['videos'], title: 'આજના લાંબા વિડિયો', description: 'આજે (IST) મૂકેલા લાંબા વિડિયો.', fn: (videos) => {
  const ist = (t) => new Date(new Date(t).getTime() + 19800000).toISOString().slice(0, 10);
  return videos.filter((x) => x.published_at && ist(x.published_at) === ist(Date.now()) && !/#shorts/i.test(x.video_title)).map((x) => ({id: x.video, title: x.video_title, views: Number(x.video_view_count), comments: Number(x.video_comment_count)})).sort((a, b) => b.views - a.views);
}});
dash.calc('yshorts', {inputs: ['videos'], title: 'ગઈકાલના Shorts', description: 'ગઈકાલે (IST) મૂકેલા Shorts.', fn: (videos) => {
  const ist = (t) => new Date(new Date(t).getTime() + 19800000).toISOString().slice(0, 10);
  return videos.filter((x) => x.published_at && ist(x.published_at) === ist(Date.now() - 86400000) && /#shorts/i.test(x.video_title)).map((x) => ({id: x.video, title: x.video_title, views: Number(x.video_view_count), comments: Number(x.video_comment_count)})).sort((a, b) => b.views - a.views);
}});
dash.calc('byday', {inputs: ['videos'], title: 'દિવસ પ્રમાણે વિડિયો', description: 'મૂક્યાની તારીખ (IST) પ્રમાણે વિડિયો અને તેમના અત્યાર સુધીના વ્યૂઝ.', fn: (videos) => {
  const ist = (t) => new Date(new Date(t).getTime() + 19800000).toISOString().slice(0, 10);
  const out = [];
  for (let i = 29; i >= 0; i--) {
    const day = ist(Date.now() - i * 86400000);
    const l = videos.filter((x) => x.published_at && ist(x.published_at) === day);
    const s = l.filter((x) => /#shorts/i.test(x.video_title)).length;
    out.push({day, shorts: s, longs: l.length - s, views: l.reduce((a, x) => a + Number(x.video_view_count), 0)});
  }
  return out;
}});
dash.calc('cmp', {inputs: ['videos'], title: 'આજ અને ગઈકાલ', description: 'બે દિવસમાં મૂકેલા વિડિયોની ગણતરી.', fn: (videos) => {
  const ist = (t) => new Date(new Date(t).getTime() + 19800000).toISOString().slice(0, 10);
  return [['આજ', 0], ['ગઈકાલ', 1]].map(([label, i]) => {
    const day = ist(Date.now() - i * 86400000);
    const l = videos.filter((x) => x.published_at && ist(x.published_at) === day);
    const s = l.filter((x) => /#shorts/i.test(x.video_title)).length;
    return {day, label, shorts: s, longs: l.length - s, views: l.reduce((a, x) => a + Number(x.video_view_count), 0)};
  });
}});
dash.calc('days', {inputs: ['daily'], title: 'રોજના આંકડા', description: 'ખાલી દિવસોને શૂન્ય ગણ્યા છે; કલાક = મિનિટ ÷ 60.', fn: (daily) => {
  if (!daily.length) return [];
  const by = new Map(daily.map((r) => [String(r.date).slice(0, 10), r]));
  const ds = [...by.keys()].sort();
  const out = [];
  for (let t = Date.parse(ds[0]); t <= Date.parse(ds[ds.length - 1]); t += 86400000) {
    const day = new Date(t).toISOString().slice(0, 10), r = by.get(day) || {};
    out.push({day, diff: Number(r.views || 0) - (out.length ? out[out.length - 1].views : 0), net: Number(r.subscribers_gained_channel || 0) - Number(r.subscribers_lost_channel || 0), views: Number(r.views || 0), hours: Math.round(Number(r.estimated_minutes_watched || 0) / 60), gained: Number(r.subscribers_gained_channel || 0), lost: Number(r.subscribers_lost_channel || 0)});
  }
  return out;
}});

for (const [name, col] of [['subs', 'subscriber_count'], ['views', 'view_count'], ['vids', 'video_count']]) {
  dash.draw(name, (el) => {
    const s = dash.data('channel');
    el.textContent = s.status === 'ok' && s.data[0] ? fmt(s.data[0][col]) : '—';
    if (s.status !== 'loading') el.classList.remove('dash-skeleton');
  });
}

const message = (s) => s.status === 'error' ? 'આંકડા લોડ ન થયા' : s.status === 'loading' ? 'લોડ થાય છે…' : '—';
const table = (name, cells) => dash.draw(name, (el) => {
  const s = dash.data(name);
  const rows = s.status === 'ok' ? s.data : [];
  if (!rows.length) {
    const tr = document.createElement('tr'), td = document.createElement('td');
    td.colSpan = 4; td.textContent = s.status === 'ok' ? 'હજુ કોઈ વિડિયો નથી' : message(s);
    tr.append(td); el.replaceChildren(tr); return;
  }
  el.replaceChildren(...rows.map((r) => {
    const tr = document.createElement('tr');
    tr.dataset.key = r.id || r.day;
    for (const [col, f, cls] of cells) {
      const td = document.createElement('td');
      td.textContent = f(r[col]);
      if (cls) td.className = cls(r[col]);
      tr.append(td);
    }
    return tr;
  }));
});
const tone = (v) => v >= 5000 ? 'bs-up' : v < 500 ? 'bs-down' : '';
for (const n of ['tshorts', 'tlong', 'yshorts']) table(n, [['title', String], ['views', fmt, tone], ['comments', fmt]]);
table('cmp', [['label', String], ['shorts', fmt], ['longs', fmt], ['views', fmt]]);

let mode = 'views';
for (const b of document.querySelectorAll('.bs-tab')) b.addEventListener('click', () => {
  mode = b.dataset.m;
  for (const o of document.querySelectorAll('.bs-tab')) o.setAttribute('aria-pressed', String(o === b));
  dash.draw('chart');
});
const dlabel = (d) => new Date(d + 'T00:00:00Z').toLocaleDateString('gu-IN-u-nu-latn', {day: 'numeric', month: 'short', timeZone: 'UTC'});
const wday = (d) => new Date(d + 'T00:00:00Z').toLocaleDateString('gu-IN', {weekday: 'short', timeZone: 'UTC'});
const short = (n) => n >= 100000 ? (n / 100000).toFixed(2) + ' લાખ' : n >= 1000 ? (n / 1000).toFixed(1) + 'k' : String(n);
const signed = (n) => (n > 0 ? '▲ ' : n < 0 ? '▼ ' : '') + fmt(Math.abs(n));

dash.draw('datewise', (el) => {
  const s = dash.data('days');
  if (s.status !== 'ok' || !s.data || !s.data.length) {
    const tr = document.createElement('tr'), td = document.createElement('td');
    td.colSpan = 5; td.textContent = message(s); tr.append(td); el.replaceChildren(tr); return;
  }
  el.replaceChildren(...[...s.data].reverse().map((r) => {
    const tr = document.createElement('tr'); tr.dataset.key = r.day;
    for (const [text, cls] of [[dlabel(r.day) + ', ' + wday(r.day), 'bs-nw'], [fmt(r.views)], [(r.diff > 0 ? '+' : r.diff < 0 ? '-' : '') + fmt(Math.abs(r.diff)), r.diff > 0 ? 'bs-up bs-nw' : r.diff < 0 ? 'bs-down bs-nw' : 'bs-nw'], [fmt(r.hours)], [fmt(r.net)]]) {
      const td = document.createElement('td'); td.textContent = text; if (cls) td.className = cls; tr.append(td);
    }
    return tr;
  }));
});

dash.draw('chart', (el) => {
  const s = dash.data(mode === 'pub' ? 'byday' : 'days');
  if (s.status !== 'ok' || !s.data || !s.data.length) { el.textContent = s.status === 'ok' ? 'આંકડા નથી' : message(s); return; }
  const key = mode === 'hours' ? 'hours' : 'views';
  const rows = s.data.map((r, i, a) => ({...r, v: r[key], p: i ? a[i - 1][key] : 0}));
  const unit = mode === 'hours' ? 'કલાક' : 'વ્યૂઝ';
  const left = 46, h = 320, m = {t: 26, b: 46};
  const avail = (el.clientWidth || 360) - left;
  const w = Math.max(avail, rows.length * 52);
  const x = d3.scaleBand(rows.map((r) => r.day), [0, w]).padding(0.25);
  const y = d3.scaleLinear([0, d3.max(rows, (r) => r.v) || 1], [h - m.b, m.t]).nice();
  const axis = d3.create('svg').attr('width', left).attr('height', h).attr('aria-hidden', 'true');
  const svg = d3.create('svg').attr('width', w).attr('height', h).attr('role', 'img').attr('aria-label', 'તારીખ પ્રમાણે વધઘટનો ચાર્ટ');
  for (const t of y.ticks(5)) {
    svg.append('line').attr('x1', 0).attr('x2', w).attr('y1', y(t)).attr('y2', y(t)).style('stroke', 'var(--cds-chart-grid)');
    axis.append('text').attr('x', left - 4).attr('y', y(t) + 4).attr('text-anchor', 'end').text(t >= 100000 ? t / 100000 + ' લાખ' : t >= 1000 ? t / 1000 + 'k' : t);
  }
  const mark = svg.append('rect').attr('y', 0).attr('height', h).attr('width', x.step()).style('fill', 'var(--cds-chart-grid)');
  const c = (r) => x(r.day) + x.bandwidth() / 2;
  svg.selectAll('rect.b').data(rows).join('rect').attr('class', 'b').attr('x', (r) => x(r.day)).attr('width', x.bandwidth())
    .attr('y', (r) => Math.min(y(r.v), y(r.p))).attr('height', (r) => Math.max(3, Math.abs(y(r.v) - y(r.p))))
    .style('fill', (r) => r.v >= r.p ? 'var(--color-ok)' : 'var(--color-bad)');
  for (const r of rows) {
    svg.append('text').attr('x', c(r)).attr('y', Math.min(y(r.v), y(r.p)) - 6).attr('text-anchor', 'middle').text(short(r.v));
    const [d, mon] = dlabel(r.day).split(' ');
    svg.append('text').attr('x', c(r)).attr('y', h - 26).attr('text-anchor', 'middle').text(d);
    svg.append('text').attr('x', c(r)).attr('y', h - 10).attr('text-anchor', 'middle').text(mon);
  }
  const info = document.createElement('div'); info.className = 'bs-info';
  const show = (r) => {
    mark.attr('x', x(r.day) - (x.step() - x.bandwidth()) / 2);
    info.textContent = `${dlabel(r.day)}, ${wday(r.day)}\n${unit}: ${fmt(r.v)} (${signed(r.v - r.p)})\n` + (mode === 'pub' ? `Shorts: ${r.shorts}, લાંબા: ${r.longs}` : `${mode === 'hours' ? 'વ્યૂઝ: ' + fmt(r.views) : 'જોવાયાના કલાક: ' + fmt(r.hours)}\nસબસ્ક્રાઇબર: +${r.gained} / −${r.lost}`);
  };
  svg.selectAll('rect.h').data(rows).join('rect').attr('class', 'h').attr('x', (r) => x(r.day)).attr('width', x.step()).attr('y', 0).attr('height', h)
    .style('fill', 'transparent').on('click pointerenter', (e, r) => show(r));
  show(rows[rows.length - 1]);
  const box = document.createElement('div'); box.className = 'bs-flex';
  const pan = document.createElement('div'); pan.className = 'bs-pan'; pan.append(svg.node());
  box.append(axis.node(), pan);
  const last = document.createElement('p'); last.className = 'bs-note';
  last.textContent = `${dlabel(rows[0].day)} થી ${dlabel(rows[rows.length - 1].day)} સુધીના આંકડા`;
  el.replaceChildren(box, info, last);
  pan.scrollLeft = pan.scrollWidth;
});
