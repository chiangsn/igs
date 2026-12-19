"""S7 單元編碼與統計（可重做的檢查）。
用法：python scripts/unit_stats.py            （在 syllabi/S7-external/ 下執行）
讀 syllabi-catalog.csv 的 units 欄（以 ; 分隔），用下方關鍵字規則把每個單元編進 0 到多個類別，
輸出：各類別「有幾門課至少有一個單元」與「第一次出現的相對位置」（0＝第一個單元，1＝最後一個）。
沒有編進任何類別的單元（考試、假期、報告週等）不算進位置的分母。
大學部與研究所（notes 開頭為 [研究所]）分開算；structure_type 為「待查證」的課不算。
關鍵字比對是粗略的編碼，結果只供看趨勢，見 structures.md 的「方法與限制」。
"""
import csv,re,sys,collections,os
HERE=os.path.dirname(os.path.abspath(__file__))
CAT_FILE=os.path.join(HERE,'..','syllabi-catalog.csv')
CAT=[
('concept',r'introduc|what is global|overview|explaining global|going global|imagining the global|key concepts|global, globalisation|concept of global|conceptual|conceptualiz|globality|course intro|引言|基本概念|orientation|globaloney|perspectives on|globalized world|types of global'),
('history',r'histor|proto-|1870|colonial|empire|imperial|atlantic capitalism|hinterland|bandung|decoloni|periodiz|ussr|revolution|cold war|golden age|great retreat|world war|\bwwi'),
('theory',r'theor|world.system|approaches|approach\b|paradigm|ideolog|globalism|key thinkers|decentre|hyperglobal'),
('economy',r'econom|trade|financ|capital|market|business|commodit|corporat|labor|labour|wto|gatt|exchange rate|production|the box|logistics|investment|neoliberal|structural adjustment|washington|debt|\boil\b|imf|貿|經|jaebol|monetary'),
('development',r'develop|poverty|inequal|north.south|global south|\baid\b|divide|disparit'),
('security',r'(?<!food )secur|crime|\bwars?\b|conflict|terror|peace|violence|military|weapon|failing states|state vs|armed|nuclear'),
('governance',r'governance|international (organi|communit|institution)|united nations|\bun\b|collective action|organi[sz]ations|管治|interstate|international affairs|key actors|non-state|international relations|regionalism|地區整合|international studies|legal|\blaw\b|brics|\bwto\b|regional trading'),
('state_politics',r'\bpolitic|political|\bstates?\b|nation-state|nationalism|\bnations\b|democra|autocrac|government|sovereign|power|國家'),
('culture',r'cultur|identit|religio|values|civiliz|popular|k-culture|soft power|westerni|西化|mukbang|hofstede|\bsociety\b|diversity|education|fashion|sports'),
('migration_population',r'migra|diaspora|refugee|immigra|demograph|population|movement of people|borders and migration'),
('environment',r'environ|climat|ecolog|anthropocene|sustainab|ocean|coral|plastic|water|holocene|degrowth|growth and its limits|growth paradigm|extraction|biodivers|planet|sdg|endangered|food waste|energy|enough'),
('health',r'health|disease|covid|pandemic'),
('human_rights_gender',r'human rights|\brights\b|women|gender|feminis|child labor'),
('tech_media',r'technolog|\bmedia\b|internet|cyber|communication|information|digital|artificial intel|\bai\b|space race|knowledge economy'),
('movements',r'social movement|movements|civil society|resistance|anti-global|alternative global|activis|\bngos?\b|反全球化|justice globalism|hope|what is to be done|manifesto|advocacy'),
('city',r'\bcit(y|ies)\b|urban'),
('food_commodity',r'food|agricultur|tomato|t-shirt|cotton|flip flop|fisher|mukbang'),
('methods_skills',r'method|research|library|ethnograph|writing|workshop|presentation|interdisciplin|project|simulation|pecha kucha'),
('futures_citizenship',r'future|citizen|self in the global|re-imagining|where do we go|reflection'),
('region_case',r'china|asia|africa|korea|india|japan|vietnam|myanmar|ghana|morocco|\beurope|\beu\b|歐盟|南韓|texas|australia|latin|middle east|一带一路|belt and road|hong kong|mauritius|hawaii|brazil'),
]

LABEL={'concept':'導論／概念','history':'歷史','theory':'理論','economy':'經濟（貿易、金融、資本主義）','development':'發展與不平等','security':'安全、戰爭與和平','governance':'全球治理與國際組織','state_politics':'國家與政治','culture':'文化與認同','migration_population':'遷移與人口','environment':'環境與氣候','health':'健康','human_rights_gender':'人權與性別','tech_media':'科技與媒體','movements':'社會運動與反全球化','city':'城市','food_commodity':'糧食與商品鏈','methods_skills':'方法與技能（研究、模擬、報告）','futures_citizenship':'未來與全球公民','region_case':'特定國家或區域案例'}
def code(u):
    s=re.sub(r'^\s*(W|U|S|L|A|M|Module|Unit)?\s*[\dIVX]+[\-–\d]*[\.:)]?\s*','',u,flags=re.I).lower()
    return [k for k,p in CAT if re.search(p,s)]
def main():
    sys.stdout.reconfigure(encoding="utf-8")
    R=list(csv.DictReader(open(CAT_FILE,encoding='utf-8')))
    R=[r for r in R if r['structure_type']!='待查證']
    w=csv.writer(sys.stdout)
    w.writerow(['level','category','label','n_courses','of','share','mean_first_position','band'])
    for L in ['undergrad','grad']:
        G=[r for r in R if r['notes'].startswith('[研究所]')==(L=='grad')]
        for c,_ in CAT:
            pos=[]
            for r in G:
                cu=[x for x in (code(u) for u in r['units'].split(';')) if x]
                ix=[i for i,x in enumerate(cu) if c in x]
                if ix: pos.append(ix[0]/max(1,len(cu)-1))
            m=sum(pos)/len(pos) if pos else ''
            band='' if m=='' else ('前段' if m<1/3 else '中段' if m<2/3 else '後段')
            w.writerow([L,c,LABEL[c],len(pos),len(G),f"{len(pos)/len(G):.0%}",'' if m=='' else f"{m:.2f}",band])
    # 依區域（大學部）
    def grp(r):
        if r['country']=='Taiwan': return '台灣'
        if r['region']=='North America': return '北美'
        if r['region'] in ('East Asia','Southeast Asia','South Asia'): return '亞洲（台灣以外）'
        return '其他（歐洲、大洋洲、拉美、非洲、中東北非）'
    U=[r for r in R if not r['notes'].startswith('[研究所]')]
    print()
    w.writerow(['region_group','n']+[c for c,_ in CAT])
    for g in ['北美','亞洲（台灣以外）','台灣','其他（歐洲、大洋洲、拉美、非洲、中東北非）']:
        G=[r for r in U if grp(r)==g]
        row=[g,len(G)]
        for c,_ in CAT:
            row.append(sum(1 for r in G if any(c in code(u) for u in r['units'].split(';'))))
        w.writerow(row)
    print()
    w.writerow(['structure_type','undergrad','grad'])
    for t in sorted(set(r['structure_type'] for r in R)):
        w.writerow([t,sum(1 for r in U if r['structure_type']==t),sum(1 for r in R if r['structure_type']==t and r['notes'].startswith('[研究所]'))])
if __name__=='__main__': main()
