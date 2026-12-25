// 時期欄：熱圖、比重圖、斷裂圖共用。有歷史分期就用分期；沒有分期時用年代；
// 事件集中在最近十幾年的主題（S6）改用「某年以前」＋逐年，否則幾乎所有事件都落在同一個年代
import * as d3 from 'd3';
import type { Topic } from './data';
import { timeScale } from './timescale';

export interface TimeCol { label: string; sub: string; title: string; test: (year: number) => boolean }

export function timeColumns(t: Topic): { heading: string; cols: TimeCol[] } {
  const usable = t.periods.filter((p) => p.start !== null || p.end !== null);
  if (usable.length) {
    return { heading: '歷史分期', cols: usable.map((p) => ({
      label: `第${'一二三四五六七八九十'[p.n - 1] ?? p.n}期`,
      sub: p.start === null ? `${p.end} 前` : p.end === null ? `${p.start}–` : `${p.start}–${p.end}`,
      title: p.name, test: (y: number) => (p.start === null || y >= p.start) && (p.end === null || y <= p.end),
    })) };
  }
  const years = t.events.map((e) => e.year_start).filter((y): y is number => y !== null);
  const [lo, hi] = d3.extent(years) as [number, number];
  const { brk } = timeScale(years, [0, 1000]);
  if (brk !== null && hi - brk < 15) {
    return { heading: '年份', cols: [
      { label: `${brk - 1} 以前`, sub: '', title: `${brk - 1} 年以前`, test: (y: number) => y < brk },
      ...d3.range(brk, hi + 1).map((d) => ({ label: String(d), sub: '', title: `${d} 年`, test: (y: number) => y === d })),
    ] };
  }
  return { heading: '年代', cols: d3.range(Math.floor(lo / 10) * 10, hi + 1, 10)
    .map((d) => ({ label: `${d}s`, sub: '', title: `${d} 年代`, test: (y: number) => Math.floor(y / 10) * 10 === d })) };
}
