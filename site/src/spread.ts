// 地圖上重疊的事件（同一地點，或在目前縮放比例下太靠近的城市）沿螺旋讓開，否則後畫的點會把前面的完全蓋住
import L from 'leaflet';

const GAP = 9;  // 兩點中心至少相距的像素（點的直徑約 10 px，容許邊緣稍微相接）
const STEP = 5; // 螺旋每一步的尺度，越小越貼近原位置
const GOLDEN = Math.PI * (3 - Math.sqrt(5));

/** 回傳每個 id 的顯示位置與同地點筆數。位移以像素計，縮放後要重算；依年代放置，播放時已出現的點不會跳動 */
export function spreadPoints<T extends { id: string; lat: number | null; lon: number | null; year_start: number | null }>(map: L.Map, items: T[]) {
  const key = (e: T) => `${e.lat!.toFixed(1)},${e.lon!.toFixed(1)}`;
  const list = items.filter((e) => e.lat !== null && e.lon !== null).sort((a, b) => (a.year_start ?? 0) - (b.year_start ?? 0));
  const count = new Map<string, number>();
  for (const e of list) count.set(key(e), (count.get(key(e)) ?? 0) + 1);

  const zoom = map.getZoom();
  const grid = new Map<string, L.Point[]>(); // 以 GAP 為格寬，只需比對鄰近九格
  const cell = (v: number) => Math.floor(v / GAP);
  const free = (p: L.Point) => {
    for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) {
      if (grid.get(`${cell(p.x) + i},${cell(p.y) + j}`)?.some((q) => q.distanceTo(p) < GAP)) return false;
    }
    return true;
  };
  const out = new Map<string, { at: L.LatLng; n: number }>();
  for (const e of list) {
    const c = map.project([e.lat!, e.lon!], zoom);
    let p = c;
    for (let i = 1; !free(p) && i < 2000; i++) {
      const r = STEP * Math.sqrt(i); const a = i * GOLDEN;
      p = L.point(c.x + r * Math.cos(a), c.y + r * Math.sin(a));
    }
    const k = `${cell(p.x)},${cell(p.y)}`; const at = grid.get(k);
    if (at) at.push(p); else grid.set(k, [p]);
    out.set(e.id, { at: p === c ? L.latLng(e.lat!, e.lon!) : map.unproject(p, zoom), n: count.get(key(e))! });
  }
  return out;
}
