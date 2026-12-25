// build-data.mjs 輸出的 JSON 型別與載入函式

export interface Period { n: number; name: string; label: string; start: number | null; end: number | null }

export interface EventItem {
  id: string; year_start: number | null; year_end: number | null; region: string; countries: string[];
  lat: number | null; lon: number | null; name: string; type: string; issues: string[];
  actors: string; outcome: string; linked_ids: string[]; sources: string[]; pending: boolean;
  /** 其他主題中連到這個事件的 id */
  backlinks: string[];
}

/** 其他主題事件的摘要（跨主題連結用） */
export interface ExternalEvent {
  id: string; topic: string; name: string; year_start: number | null; year_end: number | null; region: string; type: string;
  countries: string[]; lat: number | null; lon: number | null;
}

/** 推導的事件內負擔轉嫁：directed 時 from（外部行動者）→ to（受影響地）；座標為國家代表座標 [lat, lon] */
export interface DerivedBurden {
  event_id: string; from: string; to: string; directed: boolean; by: string[];
  fromXY: [number, number]; toXY: [number, number]; year: number | null;
}

/** 跨國連結（data/links.csv）。year＝兩端事件 year_start 較晚者，視為連結成立的年份 */
export interface Link {
  id: string; from_id: string; to_id: string; flows: string[]; mechanism: string;
  /** 次要機制（link-typology 第二版，選填；空字串＝沒有） */
  mechanism2: string;
  direction: 'forward' | 'mutual';
  note: string; sources: string[]; pending: boolean; year: number;
  /** 南北分類：分類 key → 南南／南北／北北／南—全球／北—全球／全球—全球／無法判斷（site/north-south.json 設定後才有） */
  ns?: Record<string, string>;
}

export interface Reading {
  id: string; title: string; authors: string[]; year: number | null; type: string; language: string;
  level: string; source: string; url: string; access: string; summary: string; tags: string[];
  regions: string[]; pending: boolean;
  /** language=other 時的具體語言代號（ja、ko…），來自 tags 第一個標籤 */
  langDetail?: string;
}

export interface Concept {
  id: string; concept: string; name: string; name_zh: string; origin_raw: string; regions: string[];
  year: number | null; authors: string[]; definition: string; sources: string[];
  /** 選用欄位（S4）：所屬單元、相關事件 */
  modules: string[]; timeline_ids: string[]; pending: boolean;
  /** conceptGroups 的索引（沒有分組為 undefined 或 -1） */
  group?: number;
}

export interface PrimaryDoc {
  id: string; year: number | null; title: string; issuing_body: string; doc_type: string; modules: string[];
  significance: string; url: string; access: string; sources: string[]; pending: boolean;
}

/** group：main、work，或子資料夾名稱（regions、impacts、modules…） */
export interface Doc { slug: string; file: string; group: string; title: string; md: string }

export interface IssueGroup { key: string; label: string; filter: boolean; keywords: string[] }

export interface TopicConfig {
  thesis: {
    view: 'regions' | 'issues'; label: string; focusRegion: string | null; claim: string; note: string; compare: string[];
    /** issues 視圖：加「群組 × 分期」與「區域 × 分期」 */
    groupTrend: boolean; regionHeat: boolean;
    /** 群組 × 區域熱圖 */
    groupRegion: boolean;
    /** 讀物上的指定標籤依出版年代的分布 */
    readingTagTrend: { title: string; tags: string[]; labels: Record<string, string> } | null;
    /** 'groups'：關鍵字長條依群組順序排列（S6 產業鏈由上游到下游），預設依出現次數 */
    barOrder?: string;
    /** 只看 issue 的第一個標籤 */
    firstTag?: boolean;
  };
  issueGroups: IssueGroup[];
  subdirs: { dir: string; label: string; tab: boolean }[];
  overviewStats: string[];
  timelineLanes: 'region' | 'type' | 'group';
  readingFacets: ReadingFacet[];
  conceptGroups: { label: string }[];
  otherLanguageTag: boolean;
  /** 相關事件網絡頁首的補充說明 */
  networkNote: string;
  /** 推導負擔轉嫁的狀態（例如「待確認」；空字串＝已確認） */
  derivedStatus: string;
}

/** 讀物標籤篩選：pattern 挑出 tags，values 為實際出現的值，names 為顯示名稱 */
export interface ReadingFacet { label: string; pattern: string; values: string[]; names: Record<string, string>;
  /** 只看 tags 的第一個標籤（S6 的產業鏈層） */
  firstOnly?: boolean }

export interface ChartSeries { col: string; label: string; low?: string; high?: string }
export interface ChartExtra { col: string; label: string; suffix?: string }
/** 統計圖：資料只含設定用到的欄位 */
export interface StatChart {
  id: string; title: string; kind: 'line' | 'stacked' | 'bar' | 'columns'; file: string;
  x?: string; category?: string; value?: string; series?: ChartSeries[]; /** 折線太多時改畫小倍數圖（每條線一格，共用座標） */ multiples?: boolean; extra?: ChartExtra[];
  unit: string; format?: 'wan'; note: string; source: string; url: string; license: string;
  data: Record<string, number | string | null>[];
}

export interface TopicStats {
  events: number; readings: number; concepts: number; docs: number; documents: number; regionCounts: Record<string, number>;
  pending: { events: number; readings: number; concepts: number; documents: number; links: number };
  subdirTabs: { dir: string; label: string; n: number }[];
  links: number;
  yearMin: number | null; yearMax: number | null; warnings: number;
}

export interface TopicSummary {
  code: string; folder: string; name: string; status: string; stats: TopicStats;
  has: { timeline: boolean; readings: boolean; concepts: boolean; documents: boolean; links: boolean }; periodCount: number;
}

export interface Topic extends TopicSummary {
  periods: Period[]; events: EventItem[]; readings: Reading[]; concepts: Concept[]; documents: PrimaryDoc[]; docs: Doc[];
  config: TopicConfig; charts: StatChart[]; external: Record<string, ExternalEvent>; links: Link[];
  /** 網站上有的主題代號（其他主題的 id 只在對方主題已上網站時才連結） */
  siteTopics: string[];
  /** links.csv 的格式版本：2＝有 mechanism_2 欄（mutual 只用於互相影響）；1＝第一版；0＝沒有 links.csv */
  linksVersion: number;
  /** 統計表的來源說明檔（data/sources-stats.md 或 data/README.md） */
  statsDoc: string;
  /** data/links-caveats.md：short＝一句話版本，detail＝詳細說明（Markdown） */
  linksCaveats: { short: string; detail: string } | null;
  /** 網站依 country 推導的事件內負擔轉嫁 */
  derived: DerivedBurden[];
  /** 南北分類（當成議題，並列多種分類）；沒有 links.csv 或沒有設定時為 null */
  northSouth: {
    schemes: { key: string; label: string; short: string; source: string; url: string; basis: string; caveat: string }[];
    /** 連結兩端涉及的國家在各分類下的歸屬：north / south / unknown */
    countries: ({ country: string } & Record<string, string>)[];
  } | null;
}

export interface CrossLink { from: ExternalEvent; to: ExternalEvent }

// ---------- S7 外部課程大綱盤點（syllabi.json）----------
export interface SyllabusUnit { text: string; cats: string[] }
export interface Course {
  id: string; institution: string; country: string; region: string; title: string; program: string; year: string; language: string;
  /** 結構類型 A–I 或「待查證」 */
  type: string; level: 'undergrad' | 'grad'; units: SyllabusUnit[]; textbooks: string[]; assessment: string;
  url: string; access: string; source: string; notes: string[]; pending: boolean; regionGroup: string;
}
export interface CategoryStat { key: string; label: string; n: number; of: number; mean: number | null; band: string; /** 各課第一次出現的相對位置 */ pos: number[] }
export interface StructureType {
  key: string; name: string; principle: string; textbook: string; heading: string; md: string; undergrad: number; grad: number;
}
export interface Syllabi {
  code: string; name: string; folder: string; courses: Course[]; readings: Reading[]; docs: Doc[]; types: StructureType[];
  stats: { undergrad: CategoryStat[]; grad: CategoryStat[] };
  regionTable: { group: string; n: number; counts: Record<string, number> }[];
  regionGroups: string[]; categories: { key: string; label: string }[];
  /** structures.md 第四節「方法與限制」 */
  caveats: string; checks: string[];
}
export interface SyllabiSummary { courses: number; undergrad: number; grad: number; readings: number; types: number; countries: number; warnings: number }

export interface SiteIndex { generatedAt: string; regions: string[]; topics: TopicSummary[]; crossLinks: CrossLink[]; syllabi: SyllabiSummary | null }

const base = import.meta.env.BASE_URL;
let indexPromise: Promise<SiteIndex> | null = null;
const topicCache = new Map<string, Promise<Topic>>();

async function getJson<T>(p: string): Promise<T> {
  const res = await fetch(`${base}data/${p}`);
  if (!res.ok) throw new Error(`無法載入 ${p}（HTTP ${res.status}）`);
  return res.json() as Promise<T>;
}

export function loadIndex(): Promise<SiteIndex> {
  return (indexPromise ??= getJson<SiteIndex>('index.json').then((idx) => {
    for (const t of idx.topics) titles.set(t.code, shortTitle(t.name));
    return idx;
  }));
}

/** 主題的短標題：去掉「：」之後的副標與括號補充 */
const shortTitle = (name: string) => name.replace(/[：:].*$/, '').replace(/（.*?）|\(.*?\)/g, '').trim() || name;
const titles = new Map<string, string>();
/** 由代號查短標題（畫面上一律顯示標題，不顯示代號） */
export const topicTitle = (code: string) => titles.get(code) ?? code;

export function loadTopic(code: string): Promise<Topic> {
  if (!topicCache.has(code)) topicCache.set(code, getJson<Topic>(`topics/${code}.json`));
  return topicCache.get(code)!;
}

let syllabiPromise: Promise<Syllabi> | null = null;
export function loadSyllabi(): Promise<Syllabi> {
  return (syllabiPromise ??= getJson<Syllabi>('syllabi.json'));
}

export async function loadReport(): Promise<string> {
  const res = await fetch(`${base}data/report.md`);
  return res.ok ? res.text() : '# 資料品質報告\n\n找不到報告。';
}

// 區域中文名稱（顯示用；資料本身保留英文固定分類）
export const REGION_ZH: Record<string, string> = {
  'East Asia': '東亞', 'Southeast Asia': '東南亞', 'South Asia': '南亞',
  'Middle East & North Africa': '中東與北非', 'Sub-Saharan Africa': '撒哈拉以南非洲', 'Europe': '歐洲',
  'North America': '北美', 'Latin America & Caribbean': '拉丁美洲與加勒比海', 'Oceania & Pacific': '大洋洲與太平洋',
  'Arctic': '北極', 'Global': '全球／跨國',
};
export const regionZh = (r: string) => REGION_ZH[r] ?? r;

export const TYPE_ZH: Record<string, string> = {
  movement: '運動', disaster: '災害', lawsuit: '訴訟', policy: '政策', treaty: '條約', conference: '會議', publication: '出版',
  war: '戰爭', institution: '機構', program: '計畫', technology: '技術',
  book: '書', chapter: '章節', article: '論文', report: '報告', news: '新聞', dataset: '資料集', other: '其他',
};
export const LANG_ZH: Record<string, string> = { en: '英文', zh: '中文', other: '其他語言' };
/** language=other 的具體語言 */
export const LANG_DETAIL_ZH: Record<string, string> = {
  ja: '日文', ko: '韓文', es: '西班牙文', pt: '葡萄牙文', fr: '法文', de: '德文', ru: '俄文', ar: '阿拉伯文', id: '印尼文', vi: '越南文', th: '泰文', hi: '印地文', sw: '史瓦希里文', it: '義大利文', nl: '荷蘭文',
};
// 跨國連結的詞彙（link-typology.md）
export const FLOWS = ['people', 'capital', 'technology', 'material', 'media', 'ideas'];
export const FLOW_ZH: Record<string, string> = { people: '人', capital: '資本', technology: '技術', material: '物質', media: '影像與敘事', ideas: '觀念與規範' };
export const MECHANISMS = ['diffusion', 'burden_shifting', 'imposition', 'template', 'translation', 'contestation', 'evasion',
  'commodity_chain', 'boomerang', 'scale_up', 'colonial', 'geopolitical', 'litigation', 'memory'];
export const MECH_ZH: Record<string, string> = {
  diffusion: '傳播與學習', burden_shifting: '負擔轉嫁', imposition: '強加與條件', template: '模板採納', translation: '在地轉譯',
  contestation: '反制與另立框架', evasion: '規避與違規',
  commodity_chain: '商品鏈與跨國企業', boomerang: '串連與迴力鏢', scale_up: '由地方到全球', colonial: '帝國與殖民的延續',
  geopolitical: '地緣政治介入', litigation: '跨國司法', memory: '記憶的相互引用',
};
export const LEVEL_ZH: Record<string, string> = { intro: '入門', intermediate: '中階', advanced: '進階' };
export const ACCESS_ZH: Record<string, string> = { open: '公開取得', library: '需圖書館', paywall: '付費' };
