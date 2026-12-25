// 跨主題連結：各主題 timeline 的 linked_ids 中指向其他主題的連結（兩端都可點擊）
import type { CrossLink, SiteIndex } from '../data';
import { regionZh, topicTitle } from '../data';
import { esc, eventHref, yearText } from '../ui';

/** 依主題組合（不分方向）分組，例如「S1 ↔ S2」 */
export function linkPairs(links: CrossLink[]): { key: string; a: string; b: string; links: CrossLink[] }[] {
  const m = new Map<string, CrossLink[]>();
  for (const l of links) {
    const [a, b] = [l.from.topic, l.to.topic].sort((x, y) => +x.slice(1) - +y.slice(1));
    const k = `${a}|${b}`;
    if (!m.has(k)) m.set(k, []);
    m.get(k)!.push(l);
  }
  return [...m.entries()].map(([key, links]) => ({ key, a: key.split('|')[0], b: key.split('|')[1], links }))
    .sort((x, y) => y.links.length - x.links.length);
}

/** 主題組合的連結數長條（首頁與本頁共用），由多到少 */
export function pairBars(links: CrossLink[], href: (key: string) => string): string {
  const pairs = linkPairs(links); const max = Math.max(1, ...pairs.map((p) => p.links.length));
  return `<div class="pair-bars">${pairs.map((p) => `<a class="pair-row" href="${href(p.key.replace('|', '-'))}"><span class="pair-name">${esc(topicTitle(p.a))} <span class="muted">↔</span> ${esc(topicTitle(p.b))}</span><span class="mb-track"><span class="mb-fill" style="width:${(p.links.length / max) * 100}%"></span></span><span class="mb-n">${p.links.length}</span></a>`).join('')}</div>`;
}

export function renderLinks(root: HTMLElement, idx: SiteIndex) {
  const pairs = linkPairs(idx.crossLinks);
  const ev = (x: CrossLink['from']) =>
    `<span class="topic-chip">${esc(topicTitle(x.topic))}</span> <a href="${eventHref(x.id)}">${esc(x.name)}</a><div class="muted small">${esc(x.id)} · ${yearText(x)} · ${esc(regionZh(x.region))}</div>`;
  root.innerHTML = `
    <h1>跨主題連結</h1>
    <p class="muted">主題 session 在 <code>timeline.csv</code> 的 <code>linked_ids</code> 引用其他主題的事件 id 時，兩個主題就產生連結。點任一端的事件名稱會跳到該主題的時間軸與地圖並打開事件詳情；在事件詳情中也能看到反方向的連結。</p>
    ${pairs.length ? `<div class="card"><h3>哪些主題彼此連結最多</h3><p class="muted small">共 ${idx.crossLinks.length} 條。點一列展開該組的清單。</p>${pairBars(idx.crossLinks, (k) => `#pair-${k}`)}</div>` : '<p class="empty">目前沒有跨主題連結。</p>'}
    ${pairs.map((p) => {
      const ends = (c: string) => new Set(p.links.flatMap((l) => [l.from, l.to]).filter((x) => x.topic === c).map((x) => x.id)).size;
      return `<details class="card" id="pair-${p.key.replace('|', '-')}">
        <summary>${esc(topicTitle(p.a))} ↔ ${esc(topicTitle(p.b))} <span class="muted small">${p.links.length} 條</span></summary>
        <p class="muted small">涉及「${esc(topicTitle(p.a))}」的 ${ends(p.a)} 個事件、「${esc(topicTitle(p.b))}」的 ${ends(p.b)} 個事件。左欄是寫下連結的一方。</p>
        <div class="table-wrap"><table class="data links-table"><thead><tr><th>記錄連結的事件</th><th></th><th>被連結的事件</th></tr></thead><tbody>${
          p.links.slice().sort((x, y) => (x.from.year_start ?? 0) - (y.from.year_start ?? 0)).map((l) => `<tr><td>${ev(l.from)}</td><td class="muted">→</td><td>${ev(l.to)}</td></tr>`).join('')
        }</tbody></table></div></details>`;
    }).join('')}`;
  // 頁內錨點（hash 路由下用 scrollIntoView）
  root.querySelectorAll<HTMLAnchorElement>('a[href^="#pair-"]').forEach((a) => {
    a.onclick = (e) => { 
      e.preventDefault();
      const d = document.getElementById(a.getAttribute('href')!.slice(1)) as HTMLDetailsElement | null;
      if (d) { d.open = true; d.scrollIntoView({ behavior: 'smooth' }); }
    };
  });
}
