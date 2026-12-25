// 課程大綱頁（S7 外部 IGS 導論課盤點）：課程清單、結構類型、常見單元、讀物、文件
// 資料來自 syllabi/S7-external/（build 時輸出 syllabi.json）。這是外部課程的盤點，不是本院的課程設計。
import * as d3 from 'd3';
import type { CategoryStat, Course, Syllabi, Topic } from '../data';
import { regionZh } from '../data';
import { bindToc, renderMarkdown, tocHtml } from '../markdown';
import { esc, hideTip, pendingBadge, showTip, slotVar } from '../ui';
import { renderReadings } from './readings';

const TABS: [string, string][] = [['', '課程清單'], ['types', '結構類型'], ['units', '常見單元'], ['readings', '教科書與讀本'], ['docs', '文件']];
const LEVEL_ZH: Record<string, string> = { undergrad: '大學部', grad: '研究所' };
const pct = (x: number) => `${Math.round(x * 100)}%`;
const typeName = (s: Syllabi, k: string) => { const t = s.types.find((x) => x.key === k); return t ? `${k} ${t.name}` : k; };
const catLabel = (s: Syllabi, k: string) => s.categories.find((c) => c.key === k)?.label ?? k;
const shortCat = (label: string) => label.replace(/（.*?）/g, '');

export function renderSyllabi(root: HTMLElement, s: Syllabi, tab: string, rest: string[], params: URLSearchParams) {
  const ug = s.courses.filter((c) => c.level === 'undergrad').length;
  const countries = new Set(s.courses.map((c) => c.country)).size;
  root.innerHTML = `
    <div class="topic-head"><h1>課程大綱：${esc(s.name)}</h1></div>
    <div class="card claim">
      <p>這裡是其他學校、教科書與學會的 Introduction to Global Studies 導論課盤點（S7），看外部怎麼組織一學期：${s.courses.length} 門課（大學部 ${ug}、研究所 ${s.courses.length - ug}），來自 ${countries} 個國家或地區。<b>這是外部課程的盤點，不是本院的課程設計</b>；本院的大綱由 SY 另外發展。</p>
      <p class="claim-note muted">單元類別是用關鍵字粗略編碼的（S7 的 <code>scripts/unit_stats.py</code>），只看趨勢：一個單元可以同時編進好幾類；各課的單元粒度不一，比例算的是「有沒有」這類單元，不是花了幾週；樣本取決於哪些學校公開大綱（北美與亞洲較多），不是隨機抽樣。（取自 <code>structures.md</code> 第四節）</p>
      ${s.caveats ? '<details class="small" style="margin-top:6px"><summary class="muted">方法與限制（structures.md 第四節全文）</summary><div class="md" id="caveats"></div></details>' : ''}
    </div>
    <nav class="tabs">${TABS.map(([k, label]) => `<a href="#/syllabi${k ? '/' + k : ''}" class="${k === tab ? 'on' : ''}">${esc(label)}</a>`).join('')}</nav>
    <div id="tab"></div>`;
  if (s.caveats) renderMarkdown(root.querySelector('#caveats') as HTMLElement, s.caveats);
  const host = root.querySelector('#tab') as HTMLElement;
  switch (tab) {
    case 'types': renderTypes(host, s); break;
    case 'units': renderUnits(host, s); break;
    case 'readings':
      // 沿用主題的讀物表：只需要 code、readings 與 readingFacets
      renderReadings(host, { code: s.code, readings: s.readings, config: { readingFacets: [] } } as unknown as Topic, params); break;
    case 'docs': renderDocs(host, s, rest[0]); break;
    default: renderCourses(host, s, params);
  }
}

// ---------- 課程清單 ----------
interface CF { q: string; region: string; type: string; level: string; pendingOnly: boolean; sort: string }
const blank = { q: '', region: '', type: '', level: '', pendingOnly: false };
const cf: CF = { ...blank, sort: 'id' };

function renderCourses(root: HTMLElement, s: Syllabi, params: URLSearchParams) {
  const focus = params.get('id');
  if (focus || params.has('type') || params.has('region') || params.has('level')) {
    Object.assign(cf, blank);
    cf.type = params.get('type') ?? ''; cf.region = params.get('region') ?? ''; cf.level = params.get('level') ?? '';
  }
  const count = (fn: (c: Course) => string) => {
    const m = new Map<string, number>();
    for (const c of s.courses) m.set(fn(c), (m.get(fn(c)) ?? 0) + 1);
    return m;
  };
  const regions = [...count((c) => c.region).entries()].sort((a, b) => b[1] - a[1]);
  const types = count((c) => c.type);
  const levels = count((c) => c.level);
  const opt = (k: keyof CF, label: string, items: [string, number][], name: (v: string) => string) =>
    `<select data-k="${k}" aria-label="${label}"><option value="">${label}：全部</option>${items.map(([v, n]) => `<option value="${esc(v)}" ${cf[k] === v ? 'selected' : ''}>${esc(name(v))}（${n}）</option>`).join('')}</select>`;
  const typeItems: [string, number][] = [...s.types.map((t) => t.key), '待查證'].filter((k) => types.get(k)).map((k) => [k, types.get(k)!]);

  root.innerHTML = `
    <div class="filterbar"><div class="frow wrap">
      <input type="search" data-k="q" class="search wide" placeholder="搜尋學校、課名、單元、教科書…" value="${esc(cf.q)}">
      ${opt('region', '地區', regions, regionZh)}
      ${opt('type', '結構類型', typeItems, (v) => typeName(s, v))}
      ${opt('level', '層級', ['undergrad', 'grad'].filter((v) => levels.get(v)).map((v) => [v, levels.get(v)!]), (v) => LEVEL_ZH[v])}
      <label class="check"><input type="checkbox" data-k="pendingOnly" ${cf.pendingOnly ? 'checked' : ''}> 只看含待查證</label>
      <select data-k="sort" aria-label="排序">
        <option value="id" ${cf.sort === 'id' ? 'selected' : ''}>依 id（收錄順序）</option>
        <option value="institution" ${cf.sort === 'institution' ? 'selected' : ''}>依學校</option>
        <option value="units" ${cf.sort === 'units' ? 'selected' : ''}>單元數多→少</option>
      </select>
      <button class="link-btn" data-reset>清除篩選</button>
    </div></div>
    <div id="ccount" class="muted"></div>
    <div id="clist"></div>`;

  const list = root.querySelector('#clist') as HTMLElement;
  const draw = () => {
    const q = cf.q.toLowerCase();
    const rows = s.courses.filter((c) => (!cf.region || c.region === cf.region) && (!cf.type || c.type === cf.type) &&
      (!cf.level || c.level === cf.level) && (!cf.pendingOnly || c.pending) &&
      (!q || [c.id, c.institution, c.country, c.title, c.program, ...c.units.map((u) => u.text), ...c.textbooks].join(' ').toLowerCase().includes(q)));
    const cmp: Record<string, (a: Course, b: Course) => number> = {
      id: (a, b) => a.id.localeCompare(b.id, undefined, { numeric: true }),
      institution: (a, b) => a.institution.localeCompare(b.institution),
      units: (a, b) => b.units.length - a.units.length,
    };
    rows.sort(cmp[cf.sort]);
    (root.querySelector('#ccount') as HTMLElement).textContent = `${rows.length} / ${s.courses.length} 門課 · 點一門課看單元順序、教科書與評量`;
    list.innerHTML = rows.map((c) => courseHtml(s, c, focus === c.id)).join('') || '<p class="empty">沒有符合條件的課程。</p>';
  };
  root.oninput = (e) => {
    const i = e.target as HTMLInputElement; const k = i.dataset.k as keyof CF | undefined;
    if (!k) return;
    if (k === 'pendingOnly') cf.pendingOnly = i.checked;
    else (cf as unknown as Record<string, string>)[k] = k === 'q' ? i.value.trim() : i.value;
    draw();
  };
  root.onclick = (e) => {
    const b = (e.target as HTMLElement).closest('button') as HTMLButtonElement | null;
    if (!b?.hasAttribute('data-reset')) return;
    Object.assign(cf, blank);
    root.querySelectorAll<HTMLInputElement | HTMLSelectElement>('[data-k]').forEach((x) => {
      if (x.dataset.k === 'sort') return;
      if (x instanceof HTMLInputElement && x.type === 'checkbox') x.checked = false; else x.value = '';
    });
    draw();
  };
  draw();
  if (focus) requestAnimationFrame(() => document.getElementById(`c-${focus}`)?.scrollIntoView({ block: 'start' }));
}

const pendingText = (t: string) => esc(t).replace(/待查證/g, '<span class="pending-text">待查證</span>');

function courseHtml(s: Syllabi, c: Course, open: boolean): string {
  return `<details class="reading course ${open ? 'focus' : ''}" id="c-${esc(c.id)}" ${open ? 'open' : ''}>
    <summary>
      <div class="reading-head">
        <span class="mono muted small">${esc(c.id)}</span>
        <span class="badge ghost" title="結構類型">${esc(typeName(s, c.type))}</span>
        <span class="badge">${LEVEL_ZH[c.level]}</span>
        <span class="badge ghost">${esc(regionZh(c.region))}</span>
        ${pendingBadge(c.pending)}
      </div>
      <h3 class="reading-title">${esc(c.title)}</h3>
      <div class="reading-meta">${esc(c.institution)} · ${esc(c.country)}${c.year ? ` · ${pendingText(c.year)}` : ''} · ${c.units.length} 個單元</div>
    </summary>
    <div class="course-body">
      <div>
        <h4>單元（依原大綱順序）</h4>
        <ol class="units">${c.units.map((u) => `<li>${pendingText(u.text)}${u.cats.length ? `<span class="unit-cats">${u.cats.map((k) => `<span class="chip ghost">${esc(shortCat(catLabel(s, k)))}</span>`).join('')}</span>` : '<span class="unit-cats muted small">（未編入類別）</span>'}</li>`).join('')}</ol>
        <p class="muted small">單元後的標籤是網站照 <code>unit_stats.py</code> 的關鍵字規則編的類別，粗略，只供參考。</p>
      </div>
      <div>
        ${c.program ? `<h4>所屬學程</h4><p>${pendingText(c.program)}</p>` : ''}
        <h4>教科書與讀物</h4>${c.textbooks.length ? `<ul>${c.textbooks.map((t) => `<li>${pendingText(t)}</li>`).join('')}</ul>` : '<p class="muted">（未列）</p>'}
        <h4>評量</h4><p>${c.assessment ? pendingText(c.assessment) : '<span class="muted">（未列）</span>'}</p>
        ${c.notes.length ? `<h4>備註</h4><ul class="small">${c.notes.map((n) => `<li>${pendingText(n)}</li>`).join('')}</ul>` : ''}
        ${c.url ? `<p><a href="${esc(c.url)}" target="_blank" rel="noopener">原始大綱 ↗</a> <span class="muted small">（${c.source === 'collected' ? '使用者提供的資料，已核對原檔' : '網路蒐集'}）</span></p>` : ''}
      </div>
    </div>
  </details>`;
}

// ---------- 結構類型 ----------
function renderTypes(root: HTMLElement, s: Syllabi) {
  const max = Math.max(1, ...s.types.map((t) => Math.max(t.undergrad, t.grad)));
  const pend = s.courses.filter((c) => c.type === '待查證');
  root.innerHTML = `
    <div class="card"><h3>各類型有幾門課</h3>
      <p class="muted small">類型是 S7 從這些課歸納出來的，不是預先設定；很多課是混合型，記的是決定單元先後順序的主要原則。${pend.length ? `結構類型「待查證」的 ${pend.length} 門（${pend.map((c) => esc(c.institution)).join('、')}）不列入。` : ''}</p>
      <div class="legend"><span class="legend-item"><i style="background:${slotVar(0)}"></i>大學部</span><span class="legend-item"><i style="background:${slotVar(1)}"></i>研究所</span></div>
      <div class="type-bars">${s.types.map((t) => `<a class="type-row" href="#type-${t.key}">
        <span class="tb-label"><b>${esc(t.key)}</b> ${esc(t.name)}</span>
        <span class="tb-bars">
          <span class="tb-line"><span class="tb-fill" style="width:${(t.undergrad / max) * 100}%;background:${slotVar(0)}"></span><span class="tb-n">${t.undergrad}</span></span>
          <span class="tb-line"><span class="tb-fill" style="width:${(t.grad / max) * 100}%;background:${slotVar(1)}"></span><span class="tb-n">${t.grad}</span></span>
        </span></a>`).join('')}</div>
    </div>
    ${s.types.map((t) => {
      const cs = s.courses.filter((c) => c.type === t.key);
      return `<div class="card" id="type-${t.key}">
        <div class="card-head"><h3>${esc(t.heading || `${t.key} ${t.name}`)}</h3><span class="muted small">大學部 ${t.undergrad} · 研究所 ${t.grad}</span></div>
        <p><b>決定順序的原則：</b>${esc(t.principle)}${t.textbook && t.textbook !== '—' ? `<br><span class="muted small">教科書中的對應：${esc(t.textbook).replace(/\*([^*]+)\*/g, '<em>$1</em>')}</span>` : ''}</p>
        ${t.md ? `<details><summary class="muted">定義、優缺點與實例（structures.md）</summary><div class="md" data-type-md="${t.key}"></div></details>` : ''}
        ${cs.length ? `<div class="chips">${cs.map((c) => `<a class="chip ghost" href="#/syllabi?id=${esc(c.id)}" title="${esc(c.title)}">${esc(c.institution)}${c.level === 'grad' ? '（研究所）' : ''}</a>`).join('')}</div>
        <a class="small" href="#/syllabi?type=${t.key}">在課程清單中看這 ${cs.length} 門課 →</a>` : ''}
      </div>`;
    }).join('')}`;
  for (const t of s.types) {
    const el = root.querySelector(`[data-type-md="${t.key}"]`) as HTMLElement | null;
    if (el) { renderMarkdown(el, t.md); linkCourseIds(el); }
  }
  root.querySelectorAll<HTMLAnchorElement>('a.type-row').forEach((a) => a.addEventListener('click', (e) => {
    e.preventDefault();
    document.getElementById(a.getAttribute('href')!.slice(1))?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }));
}

// ---------- 常見單元 ----------
let unitLevel: 'undergrad' | 'grad' = 'undergrad';
let unitPick = '';

function renderUnits(root: HTMLElement, s: Syllabi) {
  root.innerHTML = `
    <div class="card">
      <div class="card-head"><h3>各類單元的出現比例與位置</h3>
        <div class="seg" id="lv"><button data-v="undergrad">大學部</button><button data-v="grad">研究所</button></div></div>
      <p class="muted small">每一列是一類單元，依「第一次出現的平均位置」由早到晚排列。橫軸是位置：0＝第一個內容單元，1＝最後一個；藍色圓是平均位置，大小是有這類單元的課所占比例；灰色小點是每一門課，散得越開，代表各校放的位置越不一致。考試、假期、報告週等編不進任何類別的單元不算位置。點一列可以看有哪些課、哪些單元被編進這一類。</p>
      <div id="dots"></div>
    </div>
    <div class="card" id="pick" hidden></div>
    <div class="card"><h3>數字</h3><p class="muted small">和 <code>structures.md</code> 第三節的表相同（build 時逐格比對，見<a href="#/quality">資料品質報告</a>）。</p><div id="utable"></div></div>
    <div class="card"><h3>依地區（大學部，有這類單元的課數）</h3>
      <p class="muted small">「其他」包含歐洲、大洋洲、拉美、奈及利亞、土耳其，組成太雜，只供參考。顏色依各組課數換算的比例。</p><div id="rtable"></div></div>`;

  const draw = () => {
    root.querySelectorAll<HTMLButtonElement>('#lv button').forEach((b) => b.classList.toggle('on', b.dataset.v === unitLevel));
    const st = s.stats[unitLevel].filter((x) => x.n > 0 && x.mean !== null).sort((a, b) => a.mean! - b.mean!);
    drawDots(root.querySelector('#dots') as HTMLElement, st, s);
    const all = [...s.stats[unitLevel]].sort((a, b) => b.n - a.n);
    (root.querySelector('#utable') as HTMLElement).innerHTML = `<div class="table-wrap"><table class="heat"><thead><tr><th>類別</th><th>有此單元的課</th><th>比例</th><th>第一次出現的平均位置</th></tr></thead><tbody>${
      all.map((x) => `<tr><th>${esc(x.label)}</th><td>${x.n} / ${x.of}</td><td>${pct(x.n / x.of)}</td><td>${x.mean === null ? '—' : `${x.mean.toFixed(2)} ${x.band}`}</td></tr>`).join('')}</tbody></table></div>`;
    pick();
  };
  const pick = () => {
    const box = root.querySelector('#pick') as HTMLElement;
    root.querySelectorAll('#dots .dot-row').forEach((g) => g.classList.toggle('on', (g as HTMLElement).dataset.k === unitPick));
    if (!unitPick) { box.hidden = true; return; }
    const cs = s.courses.filter((c) => c.level === unitLevel && c.type !== '待查證' && c.units.some((u) => u.cats.includes(unitPick)));
    box.hidden = false;
    box.innerHTML = `<div class="card-head"><h3>${esc(catLabel(s, unitPick))}：${cs.length} 門${LEVEL_ZH[unitLevel]}課</h3><button class="link-btn" data-close>關閉</button></div>
      <p class="muted small">列出每門課被編進這一類的單元（第幾個／共幾個單元）。關鍵字編碼是粗略的，可以從這裡檢查有沒有誤判。</p>
      <ul class="pick-list">${cs.map((c) => `<li><a href="#/syllabi?id=${esc(c.id)}">${esc(c.institution)}</a> <span class="muted small">${esc(c.title)}</span><ul>${
        c.units.map((u, i) => (u.cats.includes(unitPick) ? `<li><span class="muted small mono">${i + 1}/${c.units.length}</span> ${esc(u.text)}</li>` : '')).join('')}</ul></li>`).join('')}</ul>`;
    box.querySelector('[data-close]')!.addEventListener('click', () => { unitPick = ''; pick(); });
  };
  root.querySelector('#lv')!.addEventListener('click', (e) => {
    const v = (e.target as HTMLElement).closest('button')?.dataset.v as typeof unitLevel | undefined;
    if (v) { unitLevel = v; unitPick = ''; draw(); }
  });
  root.querySelector('#dots')!.addEventListener('click', (e) => {
    const k = ((e.target as Element).closest('.dot-row') as HTMLElement | null)?.dataset.k;
    if (k) { unitPick = unitPick === k ? '' : k; pick(); if (unitPick) root.querySelector('#pick')!.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }
  });

  // 地區表（只有大學部）
  const rt = s.regionTable;
  const order = [...s.stats.undergrad].sort((a, b) => b.n - a.n);
  const color = d3.scaleSequential(d3.interpolateRgb('#cde2fb', '#104281')).domain([0, 1]);
  (root.querySelector('#rtable') as HTMLElement).innerHTML = `<div class="table-wrap"><table class="heat"><thead><tr><th></th>${rt.map((g) => `<th>${esc(g.group)}<div class="muted small">${g.n} 門</div></th>`).join('')}</tr></thead><tbody>${
    order.map((x) => `<tr><th>${esc(x.label)}</th>${rt.map((g) => {
      const n = g.counts[x.key] ?? 0; const v = g.n ? n / g.n : 0;
      const bg = n ? color(v) : 'transparent'; const dark = n && d3.hsl(color(v)).l < 0.55;
      return `<td style="background:${bg};color:${dark ? '#fff' : '#0b0b0b'}" title="${esc(x.label)} · ${esc(g.group)}：${n} / ${g.n} 門（${pct(v)}）">${n || ''}</td>`;
    }).join('')}</tr>`).join('')}</tbody></table></div>`;
  draw();
}

function drawDots(host: HTMLElement, st: CategoryStat[], s: Syllabi) {
  const W = Math.max(320, host.clientWidth || 800);
  const narrow = W < 560;
  const M = { l: narrow ? 104 : 200, r: narrow ? 44 : 64, t: 30, b: 30 };
  const rowH = 30; const H = M.t + M.b + st.length * rowH;
  const x = d3.scaleLinear().domain([0, 1]).range([M.l, W - M.r]);
  const r = d3.scaleSqrt().domain([0, 1]).range([0, 13]);
  const svg = d3.select(host).html('').append('svg').attr('viewBox', `0 0 ${W} ${H}`).attr('width', '100%').attr('role', 'img')
    .attr('aria-label', '各類單元第一次出現的平均位置與出現比例');
  // 前段／中段／後段
  const bands: [number, number, string][] = [[0, 1 / 3, '前段'], [1 / 3, 2 / 3, '中段'], [2 / 3, 1, '後段']];
  bands.forEach(([a, b, label], i) => {
    svg.append('rect').attr('x', x(a)).attr('y', M.t - 6).attr('width', x(b) - x(a)).attr('height', H - M.t - M.b + 12)
      .style('fill', i % 2 ? 'var(--surface-2)' : 'transparent');
    svg.append('text').attr('x', (x(a) + x(b)) / 2).attr('y', M.t - 12).attr('text-anchor', 'middle').attr('class', 'axis-note').text(label);
  });
  svg.append('g').attr('transform', `translate(0,${H - M.b + 6})`).attr('class', 'axis')
    .call(d3.axisBottom(x).ticks(5).tickFormat((d) => (+d === 0 ? '0 開頭' : +d === 1 ? '1 結尾' : String(d))));
  st.forEach((d, i) => {
    const y = M.t + i * rowH + rowH / 2;
    const g = svg.append('g').attr('class', 'dot-row').attr('data-k', d.key).style('cursor', 'pointer');
    g.append('rect').attr('x', 0).attr('y', y - rowH / 2).attr('width', W).attr('height', rowH).attr('class', 'dot-hit');
    g.append('line').attr('x1', M.l).attr('x2', W - M.r).attr('y1', y).attr('y2', y).style('stroke', 'var(--border)');
    g.append('text').attr('x', M.l - 8).attr('y', y + 4).attr('text-anchor', 'end').attr('class', 'bar-label').text(narrow ? shortCat(d.label).slice(0, 7) : shortCat(d.label));
    // 每門課一個小點；同一位置的上下錯開
    const at = new Map<number, number>();
    for (const p of [...d.pos].sort((a, b) => a - b)) {
      const k = Math.round(x(p) / 5); const m = at.get(k) ?? 0; at.set(k, m + 1);
      const dy = Math.min(Math.ceil(m / 2) * 3, 12) * (m % 2 ? 1 : -1);
      g.append('circle').attr('cx', x(p)).attr('cy', y + dy).attr('r', 2.4).attr('class', 'unit-dot');
    }
    g.append('circle').attr('cx', x(d.mean!)).attr('cy', y).attr('r', Math.max(4, r(d.n / d.of)))
      .style('fill', slotVar(0)).style('fill-opacity', 0.8).style('stroke', 'var(--surface-1)').style('stroke-width', 2);
    g.append('text').attr('x', W - M.r + 12).attr('y', y + 4).attr('class', 'bar-value').text(pct(d.n / d.of));
    g.on('mousemove', (ev: MouseEvent) => showTip(ev, `<div class="tip-title">${esc(d.label)}</div><div>${d.n} / ${d.of} 門課（${pct(d.n / d.of)}）</div><div class="muted">第一次出現的平均位置 ${d.mean!.toFixed(2)}（${d.band}）</div><div class="muted small">點一下看有哪些課</div>`))
      .on('mouseleave', hideTip);
  });
  void s;
}

// ---------- 文件 ----------
function renderDocs(root: HTMLElement, s: Syllabi, slug: string | undefined) {
  if (!s.docs.length) { root.innerHTML = '<p class="empty">沒有文件。</p>'; return; }
  const doc = s.docs.find((d) => d.slug === slug) ?? s.docs[0];
  root.innerHTML = `
    <div class="docs-layout">
      <nav class="doc-nav"><div class="doc-group">S7 文件</div>${s.docs.map((d) => `<a href="#/syllabi/docs/${d.slug}" class="${d === doc ? 'on' : ''}" title="${esc(d.file)}">${esc(d.title.replace(/（S7）/, ''))}</a>`).join('')}</nav>
      <div class="doc-layout"><article class="md" id="md"></article><aside id="toc"></aside></div>
    </div>`;
  const art = root.querySelector('#md') as HTMLElement;
  renderMarkdown(art, doc.md);
  linkCourseIds(art);
  art.insertAdjacentHTML('afterbegin', `<div class="muted small doc-file">${esc(s.folder)}/${esc(doc.file)}</div>`);
  (root.querySelector('#toc') as HTMLElement).innerHTML = tocHtml(art);
  bindToc(root);
}

/** 把文字中的 S7-C### 轉成課程清單的連結 */
function linkCourseIds(root: HTMLElement) {
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
    acceptNode: (n) => (n.parentElement?.closest('a, pre, code') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT),
  });
  const nodes: Text[] = [];
  while (walker.nextNode()) nodes.push(walker.currentNode as Text);
  const re = /S7-C\d{3}/g;
  for (const node of nodes) {
    if (!re.test(node.data)) continue;
    re.lastIndex = 0;
    const frag = document.createDocumentFragment();
    let last = 0;
    for (const m of node.data.matchAll(re)) {
      frag.append(node.data.slice(last, m.index));
      const a = document.createElement('a'); a.href = `#/syllabi?id=${m[0]}`; a.textContent = m[0]; a.className = 'mono';
      frag.append(a); last = m.index! + m[0].length;
    }
    frag.append(node.data.slice(last));
    node.replaceWith(frag);
  }
}
