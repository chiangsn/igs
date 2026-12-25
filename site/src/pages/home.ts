// 首頁：專案簡介與主題列表
import type { SiteIndex } from '../data';
import { regionZh } from '../data';
import { esc } from '../ui';
import { pairBars } from './links';

export function renderHome(root: HTMLElement, idx: SiteIndex) {
  root.innerHTML = `
    <section class="hero">
      <h1>全球研究導論 課程發展資料庫</h1>
      <p class="lead">本網站把各主題 session 蒐集的教材（事件時間軸、概念、讀物、案例與活動）整理成可互動的視覺化，供 IGS（Introduction to Global Studies）教學團隊內部分析與備課使用。資料在每次 build 時從 <code>topics/</code> 讀取，主題更新後重新部署即同步。</p>
      <p class="muted small">內部用途，不供搜尋引擎索引。標示 <span class="badge pending">⚠ 待查證</span> 的項目尚未核實，引用前請確認原始來源。</p>
    </section>
    <h2>主題</h2>
    <div class="topic-grid">${idx.topics.map((t) => {
      const s = t.stats;
      const pend = s.pending.events + s.pending.readings + s.pending.concepts + s.pending.documents + s.pending.links;
      const regs = s.events ? idx.regions.map((r) => [r, s.regionCounts[r] ?? 0] as [string, number]) : []; // 各主題同一順序，才能上下左右對照
      const max = Math.max(1, ...regs.map((r) => r[1]));
      // 數字方塊的欄數依個數決定，避免最後一個單獨落到下一行
      const nStat = 4 + (s.documents ? 1 : 0) + (s.links ? 1 : 0) + (s.subdirTabs ?? []).length;
      return `<a class="topic-card" href="#/t/${esc(t.code)}">
        <h3>${esc(t.name)}</h3>
        ${t.status ? `<p class="muted small status-line" title="${esc(t.status)}">${esc(t.status)}</p>` : ''}
        <div class="mini-stats" style="--cols:${nStat <= 5 ? nStat : Math.ceil(nStat / 2)}">
          <div><b>${s.events}</b><span>事件</span></div>
          <div><b>${s.readings}</b><span>讀物</span></div>
          <div><b>${s.concepts}</b><span>概念</span></div>
          ${s.documents ? `<div><b>${s.documents}</b><span>一手文件</span></div>` : ''}
          ${s.links ? `<div><b>${s.links}</b><span>跨國連結</span></div>` : ''}
          ${(s.subdirTabs ?? []).map((d) => `<div><b>${d.n}</b><span>${esc(d.label)}</span></div>`).join('')}
          <div><b class="${pend ? 'pending-text' : ''}">${pend}</b><span>待查證</span></div>
        </div>
        ${s.yearMin !== null ? `<p class="muted small">涵蓋 ${s.yearMin}–${s.yearMax} 年</p>` : ''}
        ${regs.length ? `<div class="mini-bars" aria-label="區域分布">${regs.map(([r, n]) => `<div class="mini-bar"><span class="mb-label">${esc(regionZh(r))}</span><span class="mb-track"><span class="mb-fill" style="width:${(n / max) * 100}%"></span></span><span class="mb-n">${n}</span></div>`).join('')}</div>` : ''}
      </a>`;
    }).join('') || '<p class="empty">topics/ 底下還沒有主題。</p>'}</div>
    ${idx.syllabi ? `<h2>課程大綱</h2>
    <div class="topic-grid"><a class="topic-card" href="#/syllabi">
      <h3>外部 IGS 導論課盤點</h3>
      <p class="muted small">其他學校、教科書與學會的導論課怎麼組織一學期：課程清單、結構類型、常見單元。是外部課程的盤點，不是本院的課程設計。</p>
      <div class="mini-stats" style="--cols:3">
        <div><b>${idx.syllabi.courses}</b><span>門課</span></div>
        <div><b>${idx.syllabi.undergrad}</b><span>大學部</span></div>
        <div><b>${idx.syllabi.grad}</b><span>研究所</span></div>
        <div><b>${idx.syllabi.countries}</b><span>國家或地區</span></div>
        <div><b>${idx.syllabi.types}</b><span>結構類型</span></div>
        <div><b>${idx.syllabi.readings}</b><span>教科書與讀本</span></div>
      </div>
    </a></div>` : ''}
    ${idx.crossLinks.length ? `<h2>跨主題連結</h2>
    <div class="card">${pairBars(idx.crossLinks, () => '#/links')}</div>` : ''}
    <p class="muted small">資料產生時間：${esc(idx.generatedAt)} · <a href="#/quality">資料品質報告</a></p>
  `;
}
