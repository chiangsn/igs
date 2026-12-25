// S7 課程單元的關鍵字編碼：照搬 syllabi/S7-external/scripts/unit_stats.py 的規則（2026-12-17 版）。
// 規則改了要同步：S7 改 unit_stats.py 後，把 CAT、LABEL、code() 照新版更新，build 會再和 structures.md 第三節的表比對。
// Python 的 re 與 JS 的 RegExp 在這些規則上行為相同（\b、(?<!…)、字元類別）；字串先轉小寫，所以規則不必加 i 旗標。

export const CAT = [
  ['concept', /introduc|what is global|overview|explaining global|going global|imagining the global|key concepts|global, globalisation|concept of global|conceptual|conceptualiz|globality|course intro|引言|基本概念|orientation|globaloney|perspectives on|globalized world|types of global/],
  ['history', /histor|proto-|1870|colonial|empire|imperial|atlantic capitalism|hinterland|bandung|decoloni|periodiz|ussr|revolution|cold war|golden age|great retreat|world war|\bwwi/],
  ['theory', /theor|world.system|approaches|approach\b|paradigm|ideolog|globalism|key thinkers|decentre|hyperglobal/],
  ['economy', /econom|trade|financ|capital|market|business|commodit|corporat|labor|labour|wto|gatt|exchange rate|production|the box|logistics|investment|neoliberal|structural adjustment|washington|debt|\boil\b|imf|貿|經|jaebol|monetary/],
  ['development', /develop|poverty|inequal|north.south|global south|\baid\b|divide|disparit/],
  ['security', /(?<!food )secur|crime|\bwars?\b|conflict|terror|peace|violence|military|weapon|failing states|state vs|armed|nuclear/],
  ['governance', /governance|international (organi|communit|institution)|united nations|\bun\b|collective action|organi[sz]ations|管治|interstate|international affairs|key actors|non-state|international relations|regionalism|地區整合|international studies|legal|\blaw\b|brics|\bwto\b|regional trading/],
  ['state_politics', /\bpolitic|political|\bstates?\b|nation-state|nationalism|\bnations\b|democra|autocrac|government|sovereign|power|國家/],
  ['culture', /cultur|identit|religio|values|civiliz|popular|k-culture|soft power|westerni|西化|mukbang|hofstede|\bsociety\b|diversity|education|fashion|sports/],
  ['migration_population', /migra|diaspora|refugee|immigra|demograph|population|movement of people|borders and migration/],
  ['environment', /environ|climat|ecolog|anthropocene|sustainab|ocean|coral|plastic|water|holocene|degrowth|growth and its limits|growth paradigm|extraction|biodivers|planet|sdg|endangered|food waste|energy|enough/],
  ['health', /health|disease|covid|pandemic/],
  ['human_rights_gender', /human rights|\brights\b|women|gender|feminis|child labor/],
  ['tech_media', /technolog|\bmedia\b|internet|cyber|communication|information|digital|artificial intel|\bai\b|space race|knowledge economy/],
  ['movements', /social movement|movements|civil society|resistance|anti-global|alternative global|activis|\bngos?\b|反全球化|justice globalism|hope|what is to be done|manifesto|advocacy/],
  ['city', /\bcit(y|ies)\b|urban/],
  ['food_commodity', /food|agricultur|tomato|t-shirt|cotton|flip flop|fisher|mukbang/],
  ['methods_skills', /method|research|library|ethnograph|writing|workshop|presentation|interdisciplin|project|simulation|pecha kucha/],
  ['futures_citizenship', /future|citizen|self in the global|re-imagining|where do we go|reflection/],
  ['region_case', /china|asia|africa|korea|india|japan|vietnam|myanmar|ghana|morocco|\beurope|\beu\b|歐盟|南韓|texas|australia|latin|middle east|一带一路|belt and road|hong kong|mauritius|hawaii|brazil/],
];

export const LABEL = {
  concept: '導論／概念', history: '歷史', theory: '理論', economy: '經濟（貿易、金融、資本主義）', development: '發展與不平等',
  security: '安全、戰爭與和平', governance: '全球治理與國際組織', state_politics: '國家與政治', culture: '文化與認同',
  migration_population: '遷移與人口', environment: '環境與氣候', health: '健康', human_rights_gender: '人權與性別',
  tech_media: '科技與媒體', movements: '社會運動與反全球化', city: '城市', food_commodity: '糧食與商品鏈',
  methods_skills: '方法與技能（研究、模擬、報告）', futures_citizenship: '未來與全球公民', region_case: '特定國家或區域案例',
};

// 先去掉週次或單元編號（W1、U3、Module 2、IV. 等），再轉小寫比對
const PREFIX = /^\s*(W|U|S|L|A|M|Module|Unit)?\s*[\dIVX]+[-–\d]*[.:)]?\s*/i;
export function code(unit) {
  const s = unit.replace(PREFIX, '').toLowerCase();
  return CAT.filter(([, re]) => re.test(s)).map(([k]) => k);
}

const band = (m) => (m < 1 / 3 ? '前段' : m < 2 / 3 ? '中段' : '後段');

/** 一組課的各類別統計：n＝有此類別的課數；mean＝第一次出現的平均相對位置（只計編得進類別的單元） */
export function categoryStats(courses) {
  return CAT.map(([k]) => {
    const pos = [];
    for (const c of courses) {
      const cu = c.units.map((u) => u.cats).filter((x) => x.length);
      const i = cu.findIndex((x) => x.includes(k));
      if (i >= 0) pos.push(i / Math.max(1, cu.length - 1));
    }
    const mean = pos.length ? pos.reduce((a, b) => a + b, 0) / pos.length : null;
    return { key: k, label: LABEL[k], n: pos.length, of: courses.length, mean, band: mean === null ? '' : band(mean), pos: pos.map((x) => +x.toFixed(3)) };
  });
}

/** unit_stats.py 的地區分組（大學部） */
export function regionGroup(c) {
  if (c.country === 'Taiwan') return '台灣';
  if (c.region === 'North America') return '北美';
  if (['East Asia', 'Southeast Asia', 'South Asia'].includes(c.region)) return '亞洲（台灣以外）';
  return '其他';
}
export const REGION_GROUPS = ['北美', '亞洲（台灣以外）', '台灣', '其他'];
