// 區域比較：事件數、起點與時間分布、議題／類型組成。設定 focusRegion 時強調該區域（S1：北美，呈現「不以美國為中心」的論點）
import * as d3 from 'd3';
import type { Topic } from '../data';
import { regionZh } from '../data';
import { timeColumns } from '../timecols';
import { esc, hideTip, legendHtml, palette, showTip, slotVar } from '../ui';

const LOW_N = 10; // 事件少於這個數時，比例標成淡色
const LANES = ['East Asia', 'Southeast Asia', 'South Asia', 'Middle East & North Africa', 'Sub-Saharan Africa', 'Europe', 'North America', 'Latin America & Caribbean', 'Oceania & Pacific', 'Arctic', 'Global'];

export function renderRegions(root: HTMLElement, t: Topic) {
  const FOCUS = t.config.thesis.focusRegion;
  const ev = t.events.filter((e) => e.year_start !== null);
  if (!ev.length) { root.innerHTML = '<p class="empty">此主題沒有 timeline.csv。</p>'; return; }
  const regions = LANES.filter((r) => ev.some((e) => e.region === r));
  const by = d3.group(ev, (e) => e.region);
  const count = (r: string) => by.get(r)?.length ?? 0;
  const sorted = regions.slice().sort((a, b) => count(b) - count(a));
  const total = ev.length;
  const na = FOCUS ? count(FOCUS) : 0;
  const earliest = (r: string) => d3.min(by.get(r) ?? [], (e) => e.year_start!)!;
  const naFirst = FOCUS && by.has(FOCUS) ? earliest(FOCUS) : null;
  const fz = FOCUS ? regionZh(FOCUS) : '';
  const earlier = naFirst === null ? [] : regions.filter((r) => r !== FOCUS && r !== 'Global' && earliest(r) < naFirst);
  const top = sorted[0];

  root.innerHTML = `
    <div class="stat-row">
      ${FOCUS ? `<div class="stat"><div class="stat-num">${na ? ((na / total) * 100).toFixed(1) + '%' : '—'}</div><div class="stat-label">${esc(fz)}事件占全部事件（${na} / ${total}）</div></div>` : ''}
      <div class="stat"><div class="stat-num">${esc(regionZh(top))}</div><div class="stat-label">事件最多的區域（${count(top)} 筆）</div></div>
      ${FOCUS ? `<div class="stat"><div class="stat-num">${earlier.length} 個</div><div class="stat-label">區域的最早事件早於${esc(fz)}最早事件${naFirst !== null ? `（${naFirst}）` : ''}</div></div>`
    : `<div class="stat"><div class="stat-num">${regions.length} 個</div><div class="stat-label">有事件的區域</div></div>`}
    </div>
    <div class="card"><h3>各區域事件數</h3><p class="muted small">${FOCUS ? `${esc(fz)}以強調色標示。` : ''}全球／跨國指國際會議、條約與跨國網絡。</p><div id="bars"></div></div>
    <div class="card"><h3>各區域的起點與時間分布</h3><p class="muted small">每列為一個區域：線段從最早到最晚事件，<b>大圓點＝最早事件</b>，小點為各事件，直線＝中位年份。滑過最早事件可看名稱。</p><div id="span"></div></div>
    <div class="card"><div class="card-head"><h3>各區域組成</h3>
      <div class="seg" id="compBy"><button class="on" data-v="issue">議題</button><button data-v="type">類型</button></div></div>
      <p class="muted small" id="compNote"></p><div id="compLegend"></div><div id="comp"></div></div>
    <div class="card"><h3>區域 × ${timeColumns(t).heading}</h3><p class="muted small">格子數字＝該區域在該時期開始的事件數，顏色越深越多。</p><div id="heat"></div></div>
  `;

  // ---- 1. 事件數長條 ----
  {
    const host = root.querySelector('#bars') as HTMLElement;
    const W = Math.max(host.clientWidth, 560); const rowH = 26; const M = { l: 150, r: 60, t: 4, b: 4 };
    const H = M.t + M.b + rowH * sorted.length;
    const x = d3.scaleLinear().domain([0, count(sorted[0])]).range([0, W - M.l - M.r]);
    const svg = d3.select(host).append('svg').attr('width', W).attr('height', H);
    const g = svg.append('g').attr('transform', `translate(${M.l},${M.t})`);
    sorted.forEach((r, i) => {
      const y = i * rowH;
      g.append('text').attr('x', -10).attr('y', y + rowH / 2 + 4).attr('text-anchor', 'end').attr('class', r === FOCUS ? 'bar-label focus' : 'bar-label').text(regionZh(r));
      g.append('path').attr('d', roundedBar(0, y + 5, x(count(r)), rowH - 10, 4)).style('fill', r === FOCUS ? 'var(--series-2)' : 'var(--series-1)')
        .on('mousemove', (e) => showTip(e, `<div class="tip-title">${esc(regionZh(r))}</div>${count(r)} 筆（${((count(r) / total) * 100).toFixed(1)}%）`)).on('mouseleave', hideTip);
      g.append('text').attr('x', x(count(r)) + 6).attr('y', y + rowH / 2 + 4).attr('class', 'bar-value').text(`${count(r)}（${((count(r) / total) * 100).toFixed(0)}%）`);
    });
  }

  // ---- 2. 起點與分布 ----
  {
    const host = root.querySelector('#span') as HTMLElement;
    const order = regions.slice().sort((a, b) => earliest(a) - earliest(b));
    const W = Math.max(host.clientWidth, 560); const rowH = 28; const M = { l: 150, r: 20, t: 8, b: 26 };
    const H = M.t + M.b + rowH * order.length;
    const x = d3.scaleLinear().domain([Math.floor((d3.min(ev, (e) => e.year_start!)! - 5) / 10) * 10, (d3.max(ev, (e) => e.year_start!)!) + 3]).range([0, W - M.l - M.r]);
    const svg = d3.select(host).append('svg').attr('width', W).attr('height', H);
    const g = svg.append('g').attr('transform', `translate(${M.l},${M.t})`);
    g.append('g').attr('class', 'axis grid').attr('transform', `translate(0,${rowH * order.length})`).call(d3.axisBottom(x).ticks(10).tickFormat(d3.format('d')).tickSize(-rowH * order.length));
    order.forEach((r, i) => {
      const y = i * rowH + rowH / 2; const items = by.get(r)!;
      const ys = items.map((e) => e.year_start!).sort((a, b) => a - b);
      g.append('text').attr('x', -10).attr('y', y + 4).attr('text-anchor', 'end').attr('class', r === FOCUS ? 'bar-label focus' : 'bar-label').text(regionZh(r));
      g.append('line').attr('x1', x(ys[0])).attr('x2', x(ys[ys.length - 1])).attr('y1', y).attr('y2', y).attr('class', 'span-line');
      for (const e of items) g.append('circle').attr('cx', x(e.year_start!)).attr('cy', y).attr('r', 2.2).attr('class', 'span-dot');
      const med = d3.median(ys)!;
      g.append('line').attr('x1', x(med)).attr('x2', x(med)).attr('y1', y - 7).attr('y2', y + 7).attr('class', 'span-med');
      const first = items.reduce((a, b) => (a.year_start! <= b.year_start! ? a : b));
      g.append('circle').attr('cx', x(ys[0])).attr('cy', y).attr('r', 6).style('fill', r === FOCUS ? 'var(--series-2)' : 'var(--series-1)').attr('class', 'span-first')
        .on('mousemove', (e) => showTip(e, `<div class="tip-title">${esc(regionZh(r))} 最早：${ys[0]}</div>${esc(first.name)}<div class="muted">中位年份 ${Math.round(med)}</div>`)).on('mouseleave', hideTip);
      g.append('text').attr('x', x(ys[0]) - 9).attr('y', y + 4).attr('text-anchor', 'end').attr('class', 'span-year').text(ys[0]);
    });
  }

  // ---- 3. 組成（100% 堆疊） ----
  // 議題：一筆事件可以有多個議題，不能堆疊成 100%，改用熱圖看各區域標了該議題的比例
  const drawIssueHeat = () => {
    const host = root.querySelector('#comp') as HTMLElement;
    (root.querySelector('#compLegend') as HTMLElement).innerHTML = '';
    const n = d3.rollup(ev.flatMap((e) => e.issues), (v) => v.length, (i) => i);
    const issues = [...n.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, 12).map((x) => x[0]);
    const share = (r: string, i: string) => by.get(r)!.filter((e) => e.issues.includes(i)).length / count(r);
    const max = d3.max(sorted.filter((r) => count(r) >= LOW_N), (r) => d3.max(issues, (i) => share(r, i))) ?? 1;
    const color = d3.scaleSequential(d3.interpolateRgb('#cde2fb', '#104281')).domain([0, max]).clamp(true);
    (root.querySelector('#compNote') as HTMLElement).textContent = `格子＝該區域的事件中，標了這個議題的比例（全主題最常見的 12 個議題）。一筆事件可以有多個議題，所以每列相加會超過 100%。淡色字的列事件少於 ${LOW_N} 筆，比例只供參考。`;
    host.innerHTML = `<div class="table-wrap"><table class="heat"><thead><tr><th></th><th>事件數</th>${issues.map((i) => `<th>${esc(i)}</th>`).join('')}</tr></thead><tbody>${
      sorted.map((r) => `<tr class="${count(r) < LOW_N ? 'low-n' : ''}"><th class="${r === FOCUS ? 'focus' : ''}">${esc(regionZh(r))}</th><td class="total">${count(r)}</td>${issues.map((i) => {
        const v = share(r, i); const dark = v && d3.hsl(color(v)).l < 0.55;
        return `<td style="background:${v ? color(v) : 'transparent'};color:${dark ? '#fff' : v ? '#0b0b0b' : 'inherit'}" title="${esc(regionZh(r))} · ${esc(i)}：${Math.round(v * count(r))} / ${count(r)} 筆">${v ? `${Math.round(v * 100)}%` : ''}</td>`;
      }).join('')}</tr>`).join('')
    }</tbody></table></div>`;
  };
  const drawComp = () => {
    const mode = 'type';
    const host = root.querySelector('#comp') as HTMLElement; host.innerHTML = '';
    const p = palette(t, mode);
    (root.querySelector('#compLegend') as HTMLElement).innerHTML = legendHtml(p);
    (root.querySelector('#compNote') as HTMLElement).textContent = '每個事件依類型歸類一次。顏色與地圖、時間軸一致；括號內為事件數，數量少的區域比例只供參考。';
    const W = Math.max(host.clientWidth, 560); const rowH = 26; const M = { l: 150, r: 20, t: 4, b: 22 };
    const H = M.t + M.b + rowH * sorted.length;
    const x = d3.scaleLinear().domain([0, 1]).range([0, W - M.l - M.r]);
    const svg = d3.select(host).append('svg').attr('width', W).attr('height', H);
    const g = svg.append('g').attr('transform', `translate(${M.l},${M.t})`);
    g.append('g').attr('class', 'axis').attr('transform', `translate(0,${rowH * sorted.length})`).call(d3.axisBottom(x).ticks(5).tickFormat(d3.format('.0%')));
    sorted.forEach((r, i) => {
      const items = by.get(r)!; const y = i * rowH;
      const slots = p.keys.map((_, k) => items.filter((e) => {
        const s = p.slot(e); return k === p.keys.length - 1 && p.keys[k] === '其他' ? s === -1 : s === k;
      }).length);
      g.append('text').attr('x', -10).attr('y', y + rowH / 2 + 4).attr('text-anchor', 'end').attr('class', r === FOCUS ? 'bar-label focus' : 'bar-label').text(`${regionZh(r)}（${items.length}）`);
      let acc = 0;
      slots.forEach((n, k) => {
        if (!n) return;
        const x0 = x(acc / items.length); const w = x(n / items.length);
        const isOther = p.keys[k] === '其他';
        g.append('rect').attr('x', x0 + 1).attr('y', y + 4).attr('width', Math.max(w - 2, 0.5)).attr('height', rowH - 8)
          .style('fill', isOther ? 'var(--series-other)' : slotVar(k))
          .on('mousemove', (e) => showTip(e, `<div class="tip-title">${esc(regionZh(r))} · ${esc(p.labels[k])}</div>${n} 筆（${Math.round((n / items.length) * 100)}%）`)).on('mouseleave', hideTip);
        acc += n;
      });
    });
  };
  drawIssueHeat();
  const seg = root.querySelector('#compBy') as HTMLElement;
  seg.onclick = (e) => {
    const b = (e.target as HTMLElement).closest('button'); if (!b) return;
    seg.querySelectorAll('button').forEach((x) => x.classList.toggle('on', x === b));
    if (b.dataset.v === 'issue') drawIssueHeat(); else drawComp();
  };

  // ---- 4. 區域 × 分期熱圖 ----
  {
    const bins = timeColumns(t).cols;
    const cells = sorted.map((r) => bins.map((b) => (by.get(r) ?? []).filter((e) => b.test(e.year_start!)).length));
    const max = Math.max(1, ...cells.flat());
    const color = d3.scaleSequential(d3.interpolateRgb('#cde2fb', '#104281')).domain([1, max]);
    (root.querySelector('#heat') as HTMLElement).innerHTML = `<div class="table-wrap"><table class="heat"><thead><tr><th></th>${bins.map((b) => `<th>${esc(b.label)}<div class="muted small">${esc(b.sub)}</div></th>`).join('')}<th>合計</th></tr></thead><tbody>${
      sorted.map((r, i) => `<tr><th class="${r === FOCUS ? 'focus' : ''}">${esc(regionZh(r))}</th>${cells[i].map((v, j) => {
        const light = v && d3.hsl(color(v)).l < 0.55;
        return `<td style="background:${v ? color(v) : 'transparent'};color:${light ? '#fff' : '#0b0b0b'}" title="${esc(regionZh(r))} · ${esc(bins[j].label)}：${v}">${v || ''}</td>`;
      }).join('')}<td class="total">${count(r)}</td></tr>`).join('')
    }</tbody></table></div>`;
  }
}

function roundedBar(x: number, y: number, w: number, h: number, r: number) {
  // 只有資料端（右側）圓角，基線端方角
  const rr = Math.min(r, w, h / 2);
  return `M${x},${y}H${x + w - rr}Q${x + w},${y} ${x + w},${y + rr}V${y + h - rr}Q${x + w},${y + h} ${x + w - rr},${y + h}H${x}Z`;
}
