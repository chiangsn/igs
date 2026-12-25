// 年份比例尺：早期事件少、近年事件多時，把早期壓縮在左側一小段，讓事件密集的年代有足夠寬度
import * as d3 from 'd3';

const EARLY_SHARE = 0.15; // 分界年之前最多容納幾成的資料
const EARLY_WIDTH = 0.16; // 壓縮後，分界年之前占的寬度

export interface TimeScale {
  x: d3.ScaleLinear<number, number>;
  /** 比例改變的年份；null＝整條軸等比例 */
  brk: number | null;
  ticks: number[];
}

/** years：決定密度的年份（用全部資料，不用篩選後的，篩選時比例才不會跳動）；lastEnd：最晚的結束年 */
export function timeScale(years: number[], range: [number, number], pad: [number, number] = [2, 2], lastEnd = -Infinity): TimeScale {
  const ys = years.slice().sort(d3.ascending);
  const lo = Math.floor((ys[0] - pad[0]) / 10) * 10;
  // 進行中或預定的事件可能結束在最後一個開始年之後：最多多留 6 年，再晚的畫到軸尾
  const hi = Math.max(ys[ys.length - 1] + pad[1], Math.min(lastEnd + 1, ys[ys.length - 1] + 6));
  const [r0, r1] = range;
  const cut = Math.floor(d3.quantileSorted(ys, EARLY_SHARE)! / 10) * 10;
  // 只有早期空白明顯（等比例會占三成以上寬度）才壓縮
  const brk = cut > lo && (cut - lo) / (hi - lo) > 0.3 ? cut : null;
  const x = d3.scaleLinear().clamp(true);
  if (brk === null) x.domain([lo, hi]).range([r0, r1]);
  else x.domain([lo, brk, hi]).range([r0, r0 + (r1 - r0) * EARLY_WIDTH, r1]);
  const from = brk ?? lo;
  const main = d3.scaleLinear().domain([from, hi]).ticks(Math.max(3, Math.min(12, Math.floor((r1 - x(from)) / 70)))).filter(Number.isInteger);
  const ticks = [...new Set([...(brk === null ? [] : [lo, brk]), ...main])].sort(d3.ascending)
    .filter((t, i, a) => i === 0 || t === brk || x(t) - x(a[i - 1]) >= 30);
  return { x, brk, ticks };
}

/** 在分界年畫一條虛線，並在軸下方註明左側比例壓縮 */
export function drawBreak(g: d3.Selection<SVGGElement, unknown, null, undefined>, s: TimeScale, top: number, bottom: number) {
  if (s.brk === null) return;
  g.append('line').attr('x1', s.x(s.brk)).attr('x2', s.x(s.brk)).attr('y1', top).attr('y2', bottom).attr('class', 'scale-break');
  g.append('text').attr('x', s.x(s.brk) - 4).attr('y', bottom + 30).attr('text-anchor', 'end').attr('class', 'axis-note').text('← 比例壓縮');
}
