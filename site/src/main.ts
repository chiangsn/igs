// 進入點：hash 路由（#/、#/t/S1/<分頁>、#/links、#/syllabi/<分頁>、#/quality），不需伺服器端 rewrite
import './style.css';
import { loadIndex, loadSyllabi, loadTopic, topicTitle } from './data';
import { renderHome } from './pages/home';
import { renderLinks } from './pages/links';
import { renderQuality } from './pages/quality';
import { renderSyllabi } from './pages/syllabi';
import { renderTopic } from './pages/topic';
import { closeDrawer, esc, hideTip } from './ui';

const app = document.getElementById('app')!;
const nav = document.getElementById('topnav')!;
const topicNav = document.getElementById('topicnav')!;
let cleanup: (() => void) | undefined;
let routeSeq = 0;

// 頁首高度會隨寬度改變：寫進 CSS 變數，供側欄的 sticky 位置與錨點捲動留白使用
const topbar = document.querySelector('.topbar') as HTMLElement;
new ResizeObserver(() => document.documentElement.style.setProperty('--header-h', `${topbar.offsetHeight}px`)).observe(topbar);

async function route() {
  const seq = ++routeSeq; // 快速連點時，只畫最後一次的頁面
  cleanup?.(); cleanup = undefined;
  closeDrawer(); hideTip();
  const raw = location.hash.replace(/^#\/?/, '');
  const [pathPart, query = ''] = raw.split('?');
  const parts = pathPart.split('/').filter(Boolean).map(decodeURIComponent);
  const params = new URLSearchParams(query);
  // 資料較大的主題要等一下：超過 0.2 秒才顯示載入中，避免閃爍
  const slow = window.setTimeout(() => { if (seq === routeSeq) app.innerHTML = '<p class="empty">載入中…</p>'; }, 200);
  try {
    const idx = await loadIndex();
    if (seq !== routeSeq) return;
    // 第二列：各主題（顯示標題，不顯示代號）
    topicNav.innerHTML = idx.topics.map((t) => `<a href="#/t/${esc(t.code)}" class="${parts[0] === 't' && parts[1] === t.code ? 'on' : ''}" title="${esc(t.name)}">${esc(topicTitle(t.code))}</a>`).join('');
    // 手機上主題列可以橫向捲動：把目前的主題捲進畫面
    const onTopic = topicNav.querySelector<HTMLElement>('a.on');
    topicNav.scrollLeft = onTopic ? onTopic.offsetLeft - 24 : 0;
    nav.innerHTML = `<a href="#/" class="${parts.length ? '' : 'on'}">首頁</a>` +
      (idx.crossLinks.length ? `<a href="#/links" class="${parts[0] === 'links' ? 'on' : ''}">跨主題</a>` : '') +
      (idx.syllabi ? `<a href="#/syllabi" class="${parts[0] === 'syllabi' ? 'on' : ''}" title="外部 IGS 導論課盤點">課程大綱</a>` : '') +
      `<a href="#/quality" class="${parts[0] === 'quality' ? 'on' : ''}">資料品質</a>`;
    if (parts[0] === 't' && parts[1]) {
      if (!idx.topics.some((t) => t.code === parts[1])) throw new Error(`找不到主題 ${parts[1]}`);
      const t = await loadTopic(parts[1]);
      if (seq !== routeSeq) return;
      clearTimeout(slow);
      document.title = `${t.name}｜IGS 課程發展`;
      cleanup = renderTopic(app, t, parts[2] ?? '', parts.slice(3), params);
    } else if (parts[0] === 'links') {
      document.title = '跨主題連結｜IGS 課程發展';
      renderLinks(app, idx);
    } else if (parts[0] === 'syllabi' && idx.syllabi) {
      const s = await loadSyllabi();
      if (seq !== routeSeq) return;
      clearTimeout(slow);
      document.title = '課程大綱（外部導論課盤點）｜IGS 課程發展';
      renderSyllabi(app, s, parts[1] ?? '', parts.slice(2), params);
    } else if (parts[0] === 'quality') {
      document.title = '資料品質｜IGS 課程發展';
      await renderQuality(app);
    } else {
      document.title = 'IGS 課程發展資料庫';
      renderHome(app, idx);
    }
  } catch (e) {
    if (seq !== routeSeq) return;
    app.innerHTML = `<div class="empty"><h2>無法顯示此頁</h2><p>${esc((e as Error).message)}</p><p><a href="#/">回首頁</a></p></div>`;
  }
  finally { clearTimeout(slow); }
  // 手機上分頁列可以橫向捲動：把目前的分頁捲進畫面
  const tabs = app.querySelector<HTMLElement>('.tabs'); const onTab = tabs?.querySelector<HTMLElement>('a.on');
  if (tabs && onTab) tabs.scrollLeft = onTab.offsetLeft - tabs.offsetLeft - 24;
  window.scrollTo(0, 0);
}

// 主題切換（淺色／深色），偏好存在 localStorage；不可用時退回系統設定
const THEME_KEY = 'igs-theme';
function applyTheme(v: string | null) {
  if (v === 'light' || v === 'dark') document.documentElement.dataset.theme = v;
  else delete document.documentElement.dataset.theme;
}
try { applyTheme(localStorage.getItem(THEME_KEY)); } catch { /* 無法存取 storage */ }
document.getElementById('themeBtn')!.addEventListener('click', () => {
  const dark = document.documentElement.dataset.theme === 'dark' ||
    (!document.documentElement.dataset.theme && matchMedia('(prefers-color-scheme: dark)').matches);
  const next = dark ? 'light' : 'dark';
  applyTheme(next);
  try { localStorage.setItem(THEME_KEY, next); } catch { /* 忽略 */ }
  route(); // 重新繪製（地圖底圖與圖表顏色）
});

window.addEventListener('hashchange', route);
route();
