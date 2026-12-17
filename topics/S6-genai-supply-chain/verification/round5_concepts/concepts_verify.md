# GenAI 產業鏈概念表：起源書目核對

核對日期：2026-12-17。方法：Crossref API、Open Library search API、arXiv API（export.arxiv.org）、Federal Register API、官方網頁 HTTP 抓取，另用網頁搜尋 11 次。Wikipedia 未當作最終來源。核對過程中沒有遇到網頁內給 AI 的指示文字。

---

## 1. Global value chain
- 判定：正確
- 作者與年份：Gary Gereffi, John Humphrey & Timothy Sturgeon, 2005
- 書目：Gereffi, G., Humphrey, J., & Sturgeon, T. (2005). The governance of global value chains. *Review of International Political Economy*, 12(1), 78–104.
- 出處：https://doi.org/10.1080/09692290500049805
- 核對方法：Crossref 標題、作者、刊名、卷期頁相符（2005 年 2 月）

## 2. Critical minerals
- 判定：正確（作者為 NRC 委員會）
- 作者與年份：National Research Council, Committee on Critical Mineral Impacts of the U.S. Economy, 2008
- 書目：National Research Council. (2008). *Minerals, Critical Minerals, and the U.S. Economy*. Washington, DC: National Academies Press.
- 出處：https://openlibrary.org/works/OL19117012W
- 核對方法：Open Library 有此書，出版者 National Academies Press，2008
- 備註：「critical minerals」一詞本身在 2008 年前已有使用；這份報告是提出「關鍵性矩陣」評估框架的常引起點

## 3. Weaponized interdependence
- 判定：正確
- 作者與年份：Henry Farrell & Abraham L. Newman, 2019
- 書目：Farrell, H., & Newman, A. L. (2019). Weaponized Interdependence: How Global Economic Networks Shape State Coercion. *International Security*, 44(1), 42–79.
- 出處：https://doi.org/10.1162/isec_a_00351
- 核對方法：Crossref 標題、作者、卷期頁相符（2019 年 7 月）

## 4. Foreign direct product rule（FDPR）
- 判定：正確
- 規則本身：EAR 15 CFR §734.9（外國生產直接產品規則）
- 2020 年 5 月：BIS, "Export Administration Regulations: Amendments to General Prohibition Three (Foreign-Produced Direct Product Rule) and the Entity List", 85 FR 29849, 2020-05-19（Doc. 2020-10856）
  https://www.federalregister.gov/documents/2020/05/19/2020-10856/export-administration-regulations-amendments-to-general-prohibition-three-foreign-produced-direct
- 2020 年 8 月：BIS, "Addition of Huawei Non-U.S. Affiliates to the Entity List, the Removal of Temporary General License, and Amendments to General Prohibition Three (Foreign-Produced Direct Product Rule)", 85 FR 51596, 2020-08-20（Doc. 2020-18213；生效日 2020-08-17）
  https://www.federalregister.gov/documents/2020/08/20/2020-18213/addition-of-huawei-non-us-affiliates-to-the-entity-list-the-removal-of-temporary-general-license-and
- 現行條文：https://www.ecfr.gov/current/title-15/subtitle-B/chapter-VII/subchapter-C/part-734/section-734.9
- 核對方法：Federal Register API 查到兩份文件，標題、日期、FR 引用相符；eCFR 網址 HTTP 200
- 備註：5 月規則於 5/15 公告、5/19 刊登於聯邦公報

## 5. Friend-shoring
- 判定：正確（日期 2022-04-13）
- 書目：Yellen, J. L. (2022, April 13). Remarks by Secretary of the Treasury Janet L. Yellen on Way Forward for the Global Economy. Atlantic Council, Washington, DC. U.S. Department of the Treasury, Press Release JY0714.
- 出處：https://home.treasury.gov/news/press-releases/jy0714
- 核對方法：財政部官方講稿頁面，標題、日期、地點相符，文中出現 "friend-shoring" 一詞
- 備註：講稿是「推廣」這個詞的名場合；並非此詞最早出現處（未查最早用例）

## 6. Compute governance
- 判定：正確
- 作者與年份：Girish Sastry, Lennart Heim, Haydn Belfield, Markus Anderljung, Miles Brundage 等（共 19 位作者），2024
- 書目：Sastry, G., Heim, L., Belfield, H., Anderljung, M., Brundage, M., et al. (2024). Computing Power and the Governance of Artificial Intelligence. arXiv:2402.08797.
- 出處：https://arxiv.org/abs/2402.08797
- 核對方法：arXiv API 標題、第一作者相符，首版 2024-02-13

## 7. Sovereign AI
- 判定：修正（時間點）
- 說明：黃仁勳 2024-02-12 在杜拜 World Governments Summit（正式名稱為複數 Governments）與阿聯 AI 部長 Omar Al Olama 對談時公開推廣此概念，這部分正確。但 Nvidia 在 2023 年 11 月的 FY2024 Q3 財報電話會議已使用 "sovereign AI infrastructure"（CFO Colette Kress）與 "sovereign AI clouds"（黃仁勳）。建議寫「Nvidia 2023 年底起推廣；黃仁勳 2024 年 2 月於 World Governments Summit 公開倡議」，不要寫成他在 WGS「提出」。這個詞最早的使用者查不到。
- 書目（官方）：Caulfield, B. (2024, February 12). NVIDIA CEO: Every Country Needs AI. NVIDIA Blog.
  https://blogs.nvidia.com/blog/world-governments-summit/
  （注意：目前頁面標題為 "Every Country Needs AI"，內文沒有出現 "sovereign AI"；搜尋結果顯示原標題為 "Every Country Needs Sovereign AI"，似乎曾改標題）
- 補充新聞：Gulf News 2024-02-12 報導 https://gulfnews.com/uae/world-government-summit-2024-in-dubai-every-country-must-build-sovereign-ai-infrastructure-says-nvidia-ceo-jensen-huang-1.101023366
- 2023 年 11 月用例：McKenna, B. (2023, Nov 29). Nvidia Has 2 New Businesses With "Multibillion-Dollar Opportunities". The Motley Fool. https://www.fool.com/investing/2023/11/29/nvda-earnings-call-ai-infrastructure-grace-hopper
- 核對方法：WebFetch Nvidia 官方部落格（作者、日期、會議名稱相符）；Motley Fool 文章確認 2023 年 11 月財報用語。未直接核對 Nvidia 官方財報逐字稿

## 8. AI 的用水足跡
- 判定：正確
- 作者與年份：Pengfei Li, Jianyi Yang, Mohammad A. Islam, Shaolei Ren, 2023
- 書目：Li, P., Yang, J., Islam, M. A., & Ren, S. (2023). Making AI Less "Thirsty": Uncovering and Addressing the Secret Water Footprint of AI Models. arXiv:2304.03271.
- 出處：https://arxiv.org/abs/2304.03271
- 核對方法：arXiv API 標題、四位作者相符，首版 2023-04-06

## 9. Ghost work
- 判定：正確
- 書目：Gray, M. L., & Suri, S. (2019). *Ghost Work: How to Stop Silicon Valley from Building a New Global Underclass*. Boston: Houghton Mifflin Harcourt.
- 出處：https://openlibrary.org/works/OL20827527W
- 核對方法：Open Library 有此書，作者、年份、出版社相符（副標題依一般書目，Open Library 搜尋結果僅列主標題）

## 10. Digital labour（數位勞動）作為 AI 資料勞動
- 判定：正確
- 書目：Casilli, A. A. (2019). *En attendant les robots : Enquête sur le travail du clic*. Paris: Seuil.（英譯本 *Waiting for Robots: The Hired Hands of Automation*, University of Chicago Press, 2025）
- 出處：https://openlibrary.org/works/OL22584617W
- 核對方法：Open Library 有此書，作者、年份、出版者 Seuil 相符；同一 work 下列有 University of Chicago Press 版本
- 備註：「digital labour」一詞本身早於 Casilli（例如 Terranova 2000、Scholz 編 2013），Casilli 是將其連結到 AI 資料勞動的代表作。副標題與英譯年份未逐一核對 Open Library 版本頁

## 11. Commercial content moderation
- 判定：正確（書）；最早出現年份查到 2014，但「最早」無法確認
- 書目：Roberts, S. T. (2019). *Behind the Screen: Content Moderation in the Shadows of Social Media*. New Haven: Yale University Press.
- 出處：https://doi.org/10.12987/9780300245318 ；https://openlibrary.org/works/OL21199877W
- 最早可查的帶日期出處：Roberts, S. T. (2014). *Behind the Screen: The Hidden Digital Labor of Commercial Content Moderation*（博士論文）. University of Illinois at Urbana-Champaign.（IDEALS 典藏 https://www.ideals.illinois.edu/items/50512 ，發布日期 2014-09-16；本次 HTTP 請求回 403，資訊來自搜尋結果）
- 另有：Roberts, S. T. (2016). Commercial Content Moderation: Digital Laborers' Dirty Work. In S. U. Noble & B. M. Tynes (Eds.), *The Intersectional Internet*. Peter Lang. https://doi.org/10.3726/978-1-4539-1717-6/19
- 核對方法：Crossref 查到 Behind the Screen 章節 DOI（Yale 2019）與 2016 章節；Open Library 有此書。UCLA 官方介紹稱此詞為 Roberts 所創，但未給年份；2014 年以前的用例查不到

## 12. Data colonialism
- 判定：修正（論文年份）
- 說明：論文 2018-09-02 線上首刊，2019 年 5 月收入卷期。寫 2019 可以，但最好標「2019（線上首刊 2018）」
- 書目：Couldry, N., & Mejias, U. A. (2019). Data Colonialism: Rethinking Big Data's Relation to the Contemporary Subject. *Television & New Media*, 20(4), 336–349.
- 出處：https://doi.org/10.1177/1527476418796632
- 書：Couldry, N., & Mejias, U. A. (2019). *The Costs of Connection: How Data Is Colonizing Human Life and Appropriating It for Capitalism*. Stanford, CA: Stanford University Press. https://openlibrary.org/works/OL21337188W
- 核對方法：Crossref 標題、作者、卷期頁、首刊日期相符；Open Library 有此書（出版者 Stanford University Press）。書的副標題依一般書目，未在 Open Library 版本頁逐字核對

## 13. 文字與資料探勘例外（TDM exception）
- 判定：正確
- 日本：著作權法第 30 條之 4，由《著作権法の一部を改正する法律》（平成 30 年法律第 30 號）新設；2018-05-18 國會通過、05-25 公布、2019-01-01 施行（部分規定除外）
  - 文化廳：平成 30 年著作権法改正 https://www.bunka.go.jp/seisaku/chosakuken/hokaisei/h30_hokaisei/
  - 現行條文（e-Gov 法令檢索，著作權法 昭和 45 年法律第 48 號）：https://laws.e-gov.go.jp/law/345AC0000000048
- 歐盟：Directive (EU) 2019/790 of the European Parliament and of the Council of 17 April 2019 on copyright and related rights in the Digital Single Market and amending Directives 96/9/EC and 2001/29/EC, OJ L 130, 17.5.2019, p. 92–125；第 3 條（研究機構 TDM）、第 4 條（一般 TDM，可 opt-out）
  - EUR-Lex：https://eur-lex.europa.eu/eli/dir/2019/790/oj
- 核對方法：文化廳頁面 HTTP 200，成立／公布／施行日期依搜尋結果摘要（頁面文字擷取失敗）；e-Gov 網址 HTTP 200。EUR-Lex 回 202（疑似機器人檢查），未繞過；ELI 網址為官方永久連結，指令名稱與日期依一般書目，OJ 頁碼未在本次直接核對

## 14. Consent in crisis
- 判定：正確
- 作者與年份：Shayne Longpre, Robert Mahari, Ariel Lee, Campbell Lund, Hamidah Oderinwale 等（共 49 位作者，Data Provenance Initiative），2024
- 書目：Longpre, S., Mahari, R., Lee, A., Lund, C., Oderinwale, H., et al. (2024). Consent in Crisis: The Rapid Decline of the AI Data Commons. arXiv:2407.14933.
- 出處：https://arxiv.org/abs/2407.14933
- 核對方法：arXiv API 標題、第一作者相符，首版 2024-07-20

## 15. Synthetic data
- 判定：正確（頁碼補充）
- 書目：Rubin, D. B. (1993). Discussion: Statistical disclosure limitation. *Journal of Official Statistics*, 9(2), 461–468（多數文獻引作 462–468，見備註）.
- 出處：Crossref 查不到此文（JOS 1993 年未註冊 DOI）。可追溯的引用：Reiter (2004), Survey Methodology, Statistics Canada https://www150.statcan.gc.ca/n1/pub/12-001-x/2004002/article/7755-eng.pdf
- 核對方法：Crossref 無結果；改以搜尋結果中多篇引用此文的學術文獻（Statistics Canada《Survey Methodology》等）確認作者、年份、刊名，並確認此文被視為「完全合成資料」(fully synthetic data) 的提出處；同期 Little (1993) 提出部分合成資料
- 備註：頁碼有 461–468 與 462–468 兩種寫法，未取得原刊核對；建議寫 9(2), 462–468 或只寫卷期。JOS 官網原文未核對

## 16. Knowledge distillation
- 判定：正確
- 書目：Hinton, G., Vinyals, O., & Dean, J. (2015). Distilling the Knowledge in a Neural Network. arXiv:1503.02531.（NIPS 2014 Deep Learning Workshop）
- 出處：https://arxiv.org/abs/1503.02531
- 核對方法：arXiv API 標題、三位作者相符，首版 2015-03-09。研討會名稱依一般書目，未核對

## 17. Scaling laws
- 判定：正確
- 書目：Kaplan, J., McCandlish, S., Henighan, T., Brown, T. B., Chess, B., et al.（共 10 位作者）(2020). Scaling Laws for Neural Language Models. arXiv:2001.08361.
- 出處：https://arxiv.org/abs/2001.08361
- 核對方法：arXiv API 標題、第一作者相符，首版 2020-01-23

## 18. Jevons paradox
- 判定：正確
- 書目：Jevons, W. S. (1865). *The Coal Question: An Inquiry Concerning the Progress of the Nation, and the Probable Exhaustion of Our Coal-Mines*. London: Macmillan and Co.
- 出處：https://openlibrary.org/works/OL4764086W
- 核對方法：Open Library 有此書，首版 1865，出版者含 Macmillan and Co.。副標題依一般書目

## 19. Digital divide
- 判定：修正
- 說明：1995 年 NTIA 報告 *Falling Through the Net: A Survey of the "Have Nots" in Rural and Urban America*（1995 年 7 月）確實是開端，但全文沒有出現 "digital divide" 一詞（本次抓取官方頁面全文搜尋 0 筆）。NTIA 系列中首次在標題使用這個詞的是 1998 年第二份報告。建議寫「NTIA 1995 年報告開啟討論；1998 年第二份報告以 digital divide 為題」
- 書目：
  - U.S. Department of Commerce, NTIA. (1995, July). *Falling Through the Net: A Survey of the "Have Nots" in Rural and Urban America*. Washington, DC. https://www.ntia.gov/page/falling-through-net-survey-have-nots-rural-and-urban-america
  - U.S. Department of Commerce, NTIA. (1998, July 28). *Falling Through the Net II: New Data on the Digital Divide*. Washington, DC. https://www.ntia.gov/report/1998/falling-through-net-ii-new-data-digital-divide
- 核對方法：NTIA 官方頁面 HTTP 200，標題與 1995 年 7 月相符；全文搜尋 "digital divide" 0 筆；1998 報告日期依搜尋結果中的 NTIA 頁面
- 備註：這個詞誰最早使用，查不到可靠的單一出處

## 20. Planned obsolescence
- 判定：正確
- 書目：London, B. (1932). *Ending the Depression Through Planned Obsolescence*. New York: [自行出版小冊]，19 頁.
- 出處：https://openlibrary.org/works/OL7543625W （版本 https://openlibrary.org/books/OL6281504M ）
- 核對方法：Open Library 有此書，作者、1932 年相符，頁數 19；出版者 Open Library 未列（「自行出版、紐約」依一般說法，未核對）

## 21. Rentier state
- 判定：正確
- 書目：
  - Mahdavy, H. (1970). The Patterns and Problems of Economic Development in Rentier States: The Case of Iran. In M. A. Cook (Ed.), *Studies in the Economic History of the Middle East: From the Rise of Islam to the Present Day* (pp. 428–467). London: Oxford University Press.
  - Beblawi, H., & Luciani, G. (Eds.). (1987). *The Rentier State*. London: Croom Helm.
- 出處：Cook 編書 https://openlibrary.org/works/OL511272W ；Beblawi & Luciani https://openlibrary.org/works/OL20883086W
- 核對方法：Open Library 有兩本書（1970 / Oxford U.P.；1987 / Croom Helm）。Mahdavy 章名與頁碼依 Cambridge University Press 書籍摘錄中的引用；起始頁有 428 與 443 兩種說法，未取得目錄核對，引用時建議省略頁碼或寫「pp. 428–467（待查）」

## 22. Neo-extractivism
- 判定：正確（建議補完整書目）
- 書目：Gudynas, E. (2009). Diez tesis urgentes sobre el nuevo extractivismo: contextos y demandas bajo el progresismo sudamericano actual. In *Extractivismo, política y sociedad* (pp. 187–225). Quito: Centro Andino de Acción Popular (CAAP) & Centro Latino Americano de Ecología Social (CLAES).
- 出處：Hegoa 圖書館目錄 https://biblioteca.hegoa.ehu.eus/registros/17745 （記為 CAAP & CLAES, Quito, 2009, 38 頁單行本）；全文 PDF（OCMAL 託管）https://www.ocmal.org/wp-content/uploads/2017/03/el_nuevo_extracitivismo_del_siglo_xxi_gudynas.pdf
- 核對方法：Hegoa 目錄確認作者、標題、出版者、2009 年。收錄於 *Extractivismo, política y sociedad* 一書與頁碼 187–225 為一般引用方式，本次未核對（Hegoa 記錄為 38 頁單行本，沒有列出所屬書籍）。另有 2009-12-07 Programa de las Américas 版〈El nuevo extractivismo del siglo 21〉

## 23. Anatomy of an AI System／Atlas of AI
- 判定：正確
- 書目：
  - Crawford, K., & Joler, V. (2018). *Anatomy of an AI System: The Amazon Echo as an anatomical map of human labor, data and planetary resources*. AI Now Institute & Share Lab. https://anatomyof.ai/
  - Crawford, K. (2021). *Atlas of AI: Power, Politics, and the Planetary Costs of Artificial Intelligence*. New Haven: Yale University Press. https://openlibrary.org/works/OL21659515W
- 核對方法：anatomyof.ai 官方頁面 HTTP 200，標題、副標題、兩位作者相符，頁面引用格式含 2018；Open Library 有 Atlas of AI（Yale University Press，2021）。Atlas of AI 副標題依一般書目

## 24. 雲端的物質性
- 判定：正確
- 書目：Hu, T.-H. (2015). *A Prehistory of the Cloud*. Cambridge, MA: MIT Press.
- 出處：https://openlibrary.org/works/OL17301533W
- 核對方法：Open Library 有此書，作者、2015、MIT Press 相符

## 25. 巴塞爾公約
- 判定：正確
- 書目：Basel Convention on the Control of Transboundary Movements of Hazardous Wastes and their Disposal. 1989-03-22 於巴塞爾通過，1992 年生效（1992-05-05）.
- 出處：https://www.basel.int/TheConvention/Overview/tabid/1271/Default.aspx
- 核對方法：公約官方網頁 HTTP 200，內文寫明 1989-03-22 通過、1992 年生效。5 月 5 日的確切生效日依一般書目，官方概覽頁只寫年份
