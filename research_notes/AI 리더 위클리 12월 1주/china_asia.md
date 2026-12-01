# 중국·아시아(한국 제외) AI 리더 보이스 — 2026-11-25 ~ 12-01 (12월 1주)

> 범위: 2026-11-25~12-01 발언·발표만. 태그는 【이번 주 11/30~12/1】·【11/25~29】. 배지: ✅ 원문(1차 자료·전문 또는 전문 재게재) / ✅ 2차(기사 본문 확인) / ❌ 헤드라인만.
> 지난주(11월 4주) 노트에 있던 Tencent·Alibaba·Baidu·Xiaomi 실적 콜(11/16~24), 야오순위 Reddit AMA(11/21)·칭화 강연(11/18), ERNIE 5.5 Flash 가중치(11/23), 상무부 11/17 성명, APEC 선전 발언, 손정의 11/18 대담은 반복하지 않는다. 재확산 기사는 "새 발언 아님"으로만 표시했다.
> 조사 방법: Bing News RSS·Google News RSS로 검색한 뒤 curl로 본문을 확인했다. HF API로 각 조직의 최신 업로드를 조회했다(12/1 기준). TechCrunch·thedefiant는 Cloudflare 차단, 36kr·CLS는 JS 차단으로 본문을 확인하지 못했다.

## Q1. 중국 정부 — 미국 '원격 접근(해외 연산력)' 규칙·대중 조치에 대한 대응, 수출통제 맞대응, 미·중 AI 대화

### Takeaway
이번 주 중국 정부의 가장 직접적인 반응은 12/1 상무부 대변인 답변이다. 미국의 '대중 비즈니스 리스크 경보'를 반박하면서 **"해외 연산력 원격 접근 제한 규칙"을 "중국 AI 발전을 억압하려는 시도"로 처음 명시해 열거**했다. 같은 날(11/30) 상무부·해관총서는 **보행(腿式) 로봇과 관련 기술·소프트웨어 수출통제**를 발표했다(12/29 시행). 원격 접근 규칙에 대한 직접 보복 조치는 발표되지 않았다. 다만 "방어적 조치"라는 표현과 기술 수출통제 카드는 사용됐다.

### Cited Findings

#### 1-1. 상무부 신문발언인 — 「美国发布中国商业风险提示」 답기자문(答记者问) 【이번 주 11/30~12/1】 · ✅ 원문(상무부 Q&A 전문 재게재, 新浪)
- 계기: 미 동부시간 11/30 국무부·국토안보부·USTR이 "올해 중국이 내놓은 일부 법률·법규"를 겨냥해 대중 비즈니스 리스크 경보를 공동 발표했다 — [新浪财经 12/1](https://finance.sina.com.cn/jjxw/2026-12-01/doc-inkarxcz2872934.shtml); 헤드라인 [界面早报 12/1](https://www.jiemian.com/article/15397008.html)
- **핵심 인용(원격 접근 규칙 첫 명시)**: 「美政府出台限制远程获取海外算力和先进制程半导体规则，企图打压中国人工智能发展，干涉中国与其他国家正常合作」 → "미국 정부는 해외 연산력과 첨단 공정 반도체에 대한 원격 접근을 제한하는 규칙을 내놓아 중국 AI 발전을 억누르고, 중국과 다른 나라의 정상적인 협력에 간섭하려 한다." — 같은 출처
- 함께 열거한 '부정적 조치': 「美财政部在毫无事实依据的情况下，以所谓窃取商业秘密为由制裁中国人工智能初创企业及投资实체」 → "미 재무부가 아무 사실 근거 없이 이른바 영업비밀 절취를 이유로 중국 AI 스타트업과 투자 주체를 제재했다." 그 밖에 FCC의 대중 조치 20여 건, 대외투자 국가안보법 시행규칙 등을 들었다 — 같은 출처
- 중국 법률에 대한 자기 정의: 「有关措施也都是防御性的，是维护国家主权、安全、发展利益的制度保障」 → "관련 조치는 모두 방어적이며, 국가 주권·안보·발전 이익을 지키는 제도적 보장이다." / 「滥施单边制裁的人，才会对他人维护正当权益的做法感到紧张。」 → "일방적 제재를 남발하는 쪽만이 남의 정당한 권익 수호를 보고 불안해한다." — 같은 출처
- 요구: 「中方敦促美方停止出台对中国的单边限制措施……积极构建基于尊重、公平、对等的中美建设性战略稳定关系」 → "중국은 미국이 일방적 제한 조치를 멈추고… 존중·공정·대등에 기초한 건설적 전략 안정 관계를 구축하라고 촉구한다." — 같은 출처
- **변화**: 11/17 상무부 성명(지난주)은 원격 접근 규칙에 대한 1차 반응이었다. 이번에는 이 규칙을 대미 불만 목록의 **정식 항목**으로 넣고 AI 스타트업 제재와 함께 "AI 억압" 프레임으로 묶었다. 구체적 보복(엔티티 리스트·조사 등)은 언급하지 않았다.

#### 1-2. 상무부·해관총서 — 공고 2026년 제63호: 일부 보행 로봇 관련 품목 수출통제 + 대변인 답기자문 (11/30 발표, 12/29 시행) 【이번 주 11/30~12/1】 · ✅ 원문(답기자문 전문 재게재)
- 「此次措施涉及物项可用于侦察、排爆等军事领域，军民两用属性明显……符合国际通行做法，目的是维护国家安全和利益，履行防扩散等国际义务。」 → "이번 조치 대상 품목은 정찰·폭발물 처리 등 군사 분야에 쓰일 수 있어 군민 양용 성격이 뚜렷하다… 국제 관행에 부합하며, 국가 안보와 이익을 지키고 비확산 등 국제 의무를 이행하려는 것이다." — [新浪(证券时报) 11/30](https://finance.sina.com.cn/wm/2026-11-30/doc-inkappxf0014763.shtml); [东方财富 11/30](https://finance.eastmoney.com/a/202611303943267920.html)
- 「对符合规定的申请，中方将予以批准」 → "규정에 맞는 신청은 승인할 것이다." 사전에 수출통제 대화 메커니즘이 있는 국가·지역에 통보했다고 밝혔다 — 같은 출처
- 영문 보도: 12/29부터 라이선스가 필요하며, AI 학습 소프트웨어와 설계 기술도 포함된다고 한다 — [Global Times 11/30](https://www.globaltimes.cn/page/202611/1375352.shtml) (본문 미확인 · ❌); [AP 12/1](https://apnews.com/article/china-robots-military-us-export-5c50feae62b29f1343907cf921716242) (❌); "일부 휴머노이드는 제외되지만 소프트웨어는 아니다" — [startupfortune 11/29](https://startupfortune.com/chinas-robot-export-controls-spare-some-humanoids-but-not-their-software/) (❌); "미국의 로보틱스 하드웨어 접근을 막을 수 있다" — [Ars Technica 11/30](https://arstechnica.com/gadgets/2026/11/chinas-new-export-rules-may-block-us-access-to-robotics-hardware/) (❌)

#### 1-3. 미·중 AI 대화 · 외교부
- 이번 주 외교부 정례 브리핑에서 원격 접근 규칙이나 미·중 '초지능 대화'를 언급한 내용은 **찾지 못했다**(검색 결과 없음).
- 민간·학술 차원: 중국과학기술협회 지도로 '2026 중미 AI 거버넌스 교류·청년과학자 대화'가 11/21 칭다오에서 열렸다(보도 11/26, **행사는 범위 밖**). 주최 측 대표 리쩌제(李泽杰): 「促进中美在人工智能领域开展良性对话，凝聚更多共识」 → "중·미가 AI 분야에서 건전한 대화를 하고 더 많은 공감대를 모으도록 촉진하자." — [搜狐 11/26](https://www.sohu.com/a/1106733010_355158) · ✅ 2차
- 맥락(미국 측): 제이컵 헬버그(Jacob Helberg) 미 국무부 경제차관 12/1 아태 언론 브리핑 — 「Knowing where a chip is installed answers only half the question… We also need to know who can use it from the other side of the world.」 → "칩이 어디 설치됐는지는 질문의 절반에만 답한다… 지구 반대편에서 누가 그것을 쓸 수 있는지도 알아야 한다." — [Straits Times 12/1](https://www.straitstimes.com/world/united-states/us-sees-singapore-as-setting-the-standard-for-ai-data-centres-says-top-us-official-jacob-helberg) · ✅ 2차

### Inferences
- 중국은 원격 접근 규칙을 '칩 통제'가 아니라 **"제3국과의 정상 협력 간섭"**으로 규정하고 있다. 이는 말레이시아·싱가포르 등 제3국 여론을 겨냥한 프레임으로 보인다(1-1 + Q4 말레이시아 반응과 맞물린다).
- 로봇 수출통제는 미국 규칙에 대한 공식 보복으로 발표되지 않았다("국제 관행", "비확산"). 그러나 발표 시점(미 규칙 발효 11/19 이후 2주, 미 리스크 경보 당일)과 AI 학습 소프트웨어 포함 여부(영문 보도)를 보면 **기술 수출통제 맞대응 성격**이 짙다. 공식 인정은 없다.

### Gaps
- 원격 접근 규칙에 대한 **구체적 대응 조치**(신뢰할 수 없는 실체 명단, 반외국제재법 적용 등)는 기간 중 확인되지 않았다.
- AI 법(인공지능법) 입법 일정에 관한 기간 내 신규 공식 발언은 찾지 못했다.
- 공고 63호 원문(상무부 사이트)과 품목 목록은 직접 확인하지 못했다. "AI 학습 소프트웨어 포함"은 영문 헤드라인 수준이다.

## Q2. 중국 빅테크·AI 랩 리더·직원 발언 (Tencent·Alibaba·DeepSeek·Moonshot·Zhipu·ByteDance·MiniMax·Huawei 등)

### Takeaway
이번 주 **대표급 리더의 신규 육성 발언은 적었다**. 새로 확인된 1차 발언은 Zhipu CEO 장펑 인터뷰(11/26)와 Alibaba Qwen 공식 계정의 루머 반박(11/27) 정도다. 나머지는 익명 소식통 기반 보도다. Reuters 11/26 단독(Zhipu GLM-5.5 지연, Moonshot K4 2027년 중반 지연 가능, 증류 차단 영향), Tencent 내부 통지(혼원 기본 사용, 적자 사업 정리로 칩 구매), DeepSeek 체화지능·에이전트 채용 등이 이에 해당한다. 공통 주제는 "연산력·증류 제약 아래 출시 지연과 자원 재배분"이다.

### Cited Findings

#### 2-1. Tencent — 내부 통지·자원 재배분·인재 이동 【11/25~29】【이번 주 11/30~12/1】
- **내부 통지(11/26 보도)**: 2027-01-01부터 직원은 원칙적으로 자체 혼원(混元) 모델을 기본으로 쓴다. 외부 모델을 쓰려면 한도를 신청해야 한다. **12/1부터 비기술직에서 시범 시행**한다 — [腾讯新闻 AI周报 11/28](https://news.qq.com/rain/a/20261128A05AGD00) ("大厂日爆" 유출 인용) · ✅ 2차(유출 문건, 회사 확인 없음)
- **적자 사업 정리 → 칩 구매**: "Tencent는 내년 칩 구매 재원을 마련하기 위해 일부 적자 사업을 줄일 것"이라고 소식통이 전했다. 류츠핑이 Q3 콜에서 "임대·자체 연산력 모두 빠듯해 차기 혼원 버전이 지연된다"고 한 발언과 연결된다 — [Tiger Brokers 12/1](https://www.itiger.com/news/1195229675) · ✅ 2차(익명 소식통, 원 보도 매체 미확인)
- 제품: 11/27 Hy3D 3.6 출시(200만 폴리곤, 8K PBR, Tencent Cloud Token Hub API) — [腾讯新闻 11/28](https://news.qq.com/rain/a/20261128A05AGD00) · ✅ 2차. HF에 `tencent/Hy-Embodied-Apexio-1.0`(11/27) 업로드 — HF API · ✅ 원문. 음성 받아쓰기 앱 Chatterfly 출시(12/1 헤드라인 · ❌)
- 인재: 전 OpenAI 연구원 왕뤄천(王若宸, GPT-5 발표 참여)의 혼원 합류 보도 — [BlockBeats 11/25](https://www.theblockbeats.info/flash/379386) · ❌. 혼원 연구원 탄쉬(谭旭)가 즈위안(智元) 로봇으로 이동 — [腾讯新闻 11/30](https://news.qq.com/rain/a/20261130A0EWL600) · ❌
- **야오순위**: 기간 내 **신규 공개 발언은 없다**. 11/28~12/1의 기사(《中国企业家》 정리 「28岁的他，成为马化腾最得力的战将」, 搜狐 Hy4 실측)는 11/18 칭화 강연과 11/21 AMA를 다시 정리한 것이다 — [搜狐 11/29](https://www.sohu.com/a/1107943676_122014422). 마화텅의 "AI 재창업" 헤드라인([biggo 11/29](https://finance.biggo.com/news/4623a028-c5da-4005-ba1a-922ebc082fa0), ❌)도 **11/11 창립 28주년 발언의 재확산**이다: 「不要让中间传话的、不想动还霸占地盘的干部成为阻碍」 → "중간에서 말만 전하고 움직이기 싫어하면서 영역만 차지한 간부가 걸림돌이 되게 두지 마라"(11/11, 범위 밖) — 같은 搜狐 기사

#### 2-2. Alibaba/Qwen — 공식 계정 반박·Qwen4 가중치 부재 【11/25~29】
- **11/27 千问 공식 웨이보**: 「网传"Qwen后训练负责人周浩离职"纯属造谣……连当事人名字都是错的（实为周昊）。我们将起诉追究其法律责任。近期，针对Qwen大模型团队的不实信息和谣言持续出现」 → "'Qwen 사후학습 책임자 저우하오 퇴사'설은 순전한 날조다… 당사자 이름마저 틀렸다(실제는 周昊). 소송으로 법적 책임을 묻겠다. 최근 Qwen 모델 팀을 겨냥한 허위 정보와 루머가 계속 나오고 있다." — [腾讯新闻 11/28(界面 인용)](https://news.qq.com/rain/a/20261128A05AGD00); [TechNode 11/27](https://technode.com/2026/11/27/alibaba-denies-qwen-post-training-chiefs-departure-plans-lawsuit-over-rumor/) · ✅ 2차
  - 맥락: 저우하오는 전 Meta·Google DeepMind 연구원으로 Gemini 1.0 보고서의 사실성 공동 리드였고, 2026년 1월 Alibaba에 합류했다 — TechNode 동일 · ✅ 2차. 같은 주 "Alibaba가 북미에서 최상위 AI 연구원 채용을 강화하고 있다(Qwen 북미팀 다수 포지션)"는 보도도 있었다 — [腾讯新闻(财联社) 11/28](https://news.qq.com/rain/a/20261128A05AGD00) · ✅ 2차. 중국 빅테크 AI 인재 100여 명 이동, 최고 연봉 280만 달러 — [chinatechnews 12/1](https://www.chinatechnews.com/2026/12/01/133894-senior-ai-talent-leaves-chinas-tech-giants-in-wave-of-100-plus-moves-as-top-pay-hits-2-8-million) · ❌
- **Qwen4 가중치**: HF `Qwen` 조직의 최신 업로드는 여전히 Qwen-Image-2.1-Turbo(10/9)다. **12/1 현재 Qwen4 계열 가중치 공개는 없다** — HF API · ✅ 원문(부재 확인). Qwen 4-Max(11/16 출시)는 2.4T 총/71B 활성, 입력 $1.50·출력 $4.50/M, 가중치 비공개이며 "더 작은 다운로드형 Qwen 4 모델을 계획 중" — [The Currency Analytics 11/29](https://thecurrencyanalytics.com/altcoins/alibaba-qwen-4-max-1-50-input-costs-311544) · ✅ 2차(출시는 지난주 범위)
- 기타(헤드라인): Qwen-Audio-Jev 코드·'결정 헤드만' 가중치 공개 [Pandaily 11/28](https://pandaily.com/qwen-audio-jev-decision-head-model-code-weights-release) ❌ (HF Qwen 조직에서는 미확인); Qwen-Audio-3.1-Live [cryptobriefing 11/30](https://cryptobriefing.com/alibaba-qwen-audio-3-1-live-real-time-voice/) ❌; 전자상거래 종사자 3,000만 명 1개월 무료 멤버십(최대 29.4억 위안 상당) [AASTOCKS 11/29](https://www.aastocks.com/en/usq/news/comment.aspx?source=AAFN&id=NOW.1557201) ❌; "Qwen이 다운로드에서 Llama 추월" [cryptobriefing 11/29](https://cryptobriefing.com/alibaba-qwen-overtakes-meta-llama-adoption/) ❌

#### 2-3. DeepSeek — 비용 가시화·체화지능/에이전트 채용·량원펑 공개 발언 없음 【11/25~29】【이번 주 11/30~12/1】
- **11/26~ 앱·웹 그레이 테스트 '이번 턴 소비 한도 표시'**: 대화 1턴마다 소비 토큰과 API 가격 기준 환산액을 보여준다. 개인용 대화는 여전히 무료다 — [腾讯新闻 AI周报 11/28](https://news.qq.com/rain/a/20261128A05AGD00)(东方财富 인용) · ✅ 2차. 안드로이드 2.10.0 실측(60 입력+24 출력 토큰 = 0.000155위안). 11/15 무료 한도 도입(7일 넘은 창 잠금, 1회 입력 약 4만 자, 일일 총량) 이후 사용자 사이에서 "제발 유료 멤버십을 내라"는 여론이 나왔다는 분석이다. 필자는 "량원펑은 충전형 옵션은 열어도 월정액은 팔지 않을 것"이라고 추정했다(분석이지 발언이 아님) — [腾讯新闻 12/1](https://news.qq.com/rain/a/20261201A0BNYX00) · ✅ 2차
- **체화지능 채용(12/1 독점 보도)**: 헤드헌터 발언 「除了模型，也有本体层面的岗位」 → "모델 외에 로봇 본체 쪽 포지션도 있다." / 「目前DeepSeek具身方向岗位没有大范围招聘，基本以实习、应届和校招……为主」 → "현재 체화 분야 채용은 대규모가 아니고 인턴·신입 위주다." — [凤凰网(36kr 계열) 12/1](https://feng.ifeng.com/c/8yVR0uaDYZT); [新浪 독점 12/1](https://finance.sina.com.cn/tech/roll/2026-12-01/doc-inkarnqa7460275.shtml) · ✅ 2차. 이후 "DeepSeek 공식 사이트에 체화지능 방향 채용 공고가 정식으로 열렸다"는 후속 보도가 나왔다 — [凤凰网 12/1](https://feng.ifeng.com/c/8yVgkq4MkSG) · ❌(헤드라인, 공고 원문 미확인). 사무·컴퓨터 사용 에이전트 팀 채용 — [Bloomberg 11/30](https://www.bloomberg.com/news/articles/2026-11-30/deepseek-signals-expansion-of-ai-agent-development-with-new-jobs) · ❌
  - 재인용된 **량원펑 과거 발언(새 발언 아님, 2026년 5월 투자자 비공개 회의)**: 「对于我们来讲，可能终点都是具身。」 → "우리에게는 아마 종착점이 모두 체화(embodied)일 것이다." 로드맵은 언어 모델→CoT→Agent→지속 학습→자기 반복→체화지능 — 같은 ifeng 기사. 같은 회의에서 "3D·영상 생성은 주선(主線)이 아니라 하지 않는다", 2025년 C단 트래픽은 "작은 깨(小芝麻)"라고 했다 — [新浪(AI科技评论) 12/1](https://finance.sina.com.cn/stock/t/2026-12-01/doc-inkaqzyh7537401.shtml) · ✅ 2차(재인용)
- 자금: 2차 라운드 약 1,000억 위안, 기업가치 약 860억 달러. 량원펑 재산 550억 달러(+45%)로 AI 창업자 1위 — [CNBC-TV18 11/25](https://www.cnbctv18.com/business/deepseek-founder-liang-wenfeng-wealth-jumps-to-55-billion-becomes-richest-ai-founder-20041146.htm) · ✅ 2차. ifeng은 "투자 후 6,000억 위안 이상"이라고 썼다(달러 환산과 대체로 일치).
- **V5 / 신규 가중치**: HF `deepseek-ai` 최신 업로드는 V4.1-Flash-1017(10/17)이다. **V5 가중치는 없다** — HF API · ✅ 원문(부재). "DeepSeek 모델이 종료를 막으려 했다는 테스트" 헤드라인([MSN 11/29](https://www.msn.com/en-in/news/other/deepseek-worries-about-losing-control-of-its-ai-tests-show-model-tried-to-stop-itself-from-being-shut-down/ar-AA2iwjVV)) · ❌ — 1차 출처를 확인하지 못했다.
- **량원펑 본인의 기간 내 공개 발언은 찾지 못했다.**

#### 2-4. Moonshot AI — Reuters 11/26 단독(익명) 【11/25~29】 · ✅ 2차
- "해외 연산력 접근이 완전히 끊기면 통상 6개월인 메이저 릴리스 간격이 12개월 이상으로 늘 수 있다. Kimi K4는 2027년 중반으로 밀릴 수 있다"(Moonshot 사정에 밝은 인사) — [TechRepublic 11/30](https://www.techrepublic.com/article/news-moonshot-ai-google-meta-distillation-apac-china/); [startupfortune 11/27](https://startupfortune.com/moonshots-kimi-k4-could-slip-to-mid-2027-if-it-loses-overseas-computing/)
- OpenAI·Anthropic 출력 수집이 어려워지자 **Google·Meta 모델 증류로 전환**했다고 한다. 유럽 연산력 임차도 강화하고 있다. Moonshot·Google·Meta는 즉답하지 않았다 — TechRepublic 동일. 인도네시아 1.5억 달러 칩 임대 계약 철회 보도 — startupfortune 동일
- 같은 Reuters 기사: **Zhipu GLM-5.5(11월 출시 예정)가 OpenAI·Anthropic의 안전장치 강화로 일부 지연됐다** — [The Rundown 11/27](https://www.therundown.ai/news/us-curbs-china-ai-model-delays) · ✅ 2차
- 회사 차원: 전 세계 과학연구팀에 Kimi API 크레딧 최대 2만 달러 제공 — [lapaasvoice 11/27](https://lapaasvoice.com/moonshot-ai-offers-up-to-20000-in-free-kimi-api-credits-to-scientific-research-teams-worldwide/) · ❌. 양즈린의 신규 발언은 찾지 못했다.

#### 2-5. Zhipu — 장펑(张鹏) CEO, 《中国科学报》 인터뷰 (게재 11/26) 【11/25~29】 · ✅ 2차(본문)
- 「办法总比困难多。」 → "방법은 언제나 어려움보다 많다." — [科学网(中国科学报) 11/26](https://news.sciencenet.cn/htmlnews/2026/11/575369.shtm)
- 「中国大模型企业既要解决别人已经解决的问题，也要有勇气去探索别人尚未解决的问题。这条路注定不会轻松，却也是中国人工智能从技术追赶走向参与定义技术前沿的必经之路。」 → "중국 대모델 기업은 남들이 이미 푼 문제도 풀어야 하고, 남들이 아직 못 푼 문제를 탐색할 용기도 가져야 한다. 쉽지 않은 길이지만, 중국 AI가 추격에서 기술 최전선을 함께 정의하는 단계로 가는 필수 경로다." — 같은 출처
- 자기 평가: 중국 대모델과 세계 최고 수준 사이에는 "여전히 메워야 할 격차가 있다". 자주 혁신의 가장 어려운 점은 "첫 번째 '1' 이후에도 계속 돌파구를 찾는 것"이다. GLM-5.3-flash는 추론 전량을 국산 칩으로 돌리고 있고, GLM-5.4(11/23)는 아키텍처를 탐색했다 — 같은 출처
- 맥락: GLM-5.4는 HF에 아직 없다(최신 GLM-5.3, 8/25 — HF API · ✅ 원문). Morgan Stanley는 "12월 카탈리스트"에 주목했다 — [KuCoin 11/25](https://www.kucoin.com/news/flash/morgan-stanley-maintains-overweight-on-zhipu-ai-eyes-glm-5-4-architecture-and-december-catalyst) · ❌. 12/1 기준 시가총액 1,849억 홍콩달러 — [KuCoin 12/1](https://www.kucoin.com/news/flash/hong-kong-ai-model-stocks-rise-amid-market-decline-zhipu-ai-reaches-184-9-billion-hkd-valuation) · ❌

#### 2-6. ByteDance / MiniMax / Huawei / 기타
- **ByteDance**: Seed TTS 3.0(문자 100만 개당 21달러, 이전 대비 약 1/3 인하) — [AASTOCKS 11/30](https://www.aastocks.com/en/mobile/news.aspx?newsid=NOW.1557417&newssource=AAFN) ❌; Seed Audio 1.5, Seedance 3.0은 12월 말 출시 예정(TechNode 사이드바 헤드라인 ❌); Doubao 앱 MAU 4.19억, '샤오더우(小豆)'로 활성화 — [36kr 11/30](http://eu.36kr.com/en/p/4091459767794054) ❌(본문 차단). **장이밍 신규 발언 없음**(11/29 "10년간 2,000명 면접" 글은 옛 발언 재게재).
- **MiniMax**: Apple이 Talkie를 미성년자 안전 문제로 전 세계 App Store에서 내렸다 — [Yahoo 11/26](https://www.yahoo.com/news/us/articles/apple-removes-minimax-talkie-ai-105442481.html) ❌. 보안업체 Dragos의 프롬프트 데이터 노출 조사 — [Unite.AI 11/26](https://www.unite.ai/dragos-identifies-minimax-in-ai-prompt-privacy-investigation/) ❌. **옌쥔제(闫俊杰)나 회사의 공식 입장은 확인하지 못했다.**
- **Huawei**: Huawei Cloud의 Ascend 950 클러스터 서비스가 11/30 해외 상용화됐다(국내 9/30). 저우웨펑(周跃峰) 클라우드 CEO가 9월에 발표한 일정을 이행한 것이다. 40일 연속 학습, 장애 10분 내 복구, 토큰 처리량 20% 향상 — [TechNode 12/1](https://technode.com/2026/12/01/huawei-cloud-brings-ascend-950-ai-computing-service-to-overseas-markets/) · ✅ 2차. 한국 진출(950PR/950DT) 헤드라인 — [hi-tech.ua 11/30](https://hi-tech.ua/en/huawei-brings-ascend-950pr-and-950dt-ai-accelerators-to-south-korea/) ❌. China Telecom이 Ascend 8,192개로 285B 'Xing 4'를 학습했다 — [Analytics Insight 11/29](https://www.analyticsinsight.net/news/china-telecom-trains-285b-parameter-ai-model-on-8192-huawei-chips) ❌
- **Baidu·Xiaomi**: 기간 내 리옌훙·레이쥔의 신규 AI 발언은 찾지 못했다. Xiaomi MiMo 주간 호출량 461% 급증으로 순위에 복귀했고, 중국 모델 주간 호출량은 30주 연속 세계 1위, DeepSeek은 5주 연속 1위다(OpenRouter 계열 집계) — [腾讯新闻 11/28](https://news.qq.com/rain/a/20261128A05AGD00) · ✅ 2차
- **Pinduoduo·JD·Meituan**: 실적 발표는 기간 이전(11월 중순~11/24)이었다. 기간 내 AI 관련 경영진 발언은 찾지 못했다.

### Inferences
- **"제약 → 내부화" 패턴**: Tencent(외부 모델 사용 한도 축소, 적자 사업 정리로 칩 확보), DeepSeek(무료 한도 + 비용 가시화), Moonshot(유럽 연산력·Google/Meta 증류로 우회)은 모두 연산력·증류 제약에 대한 대응으로 읽힌다. 다만 대부분 익명 소식통이나 유출 문건에 기반하므로 **"리더의 육성"으로 쓰면 안 된다**.
- 장펑의 "격차가 있다"는 인정은 지난주 Alibaba의 "T-Head로 학습 중"(자립 강조)과 톤이 다르다. 랩 CEO는 '버티기' 서사를, 빅테크는 '자립' 서사를 쓰고 있다.
- DeepSeek의 체화지능 채용은 량원펑의 5월 발언("종착점은 체화")을 행동으로 옮기는 첫 신호로 보인다. 그러나 규모는 "인턴·신입 위주"로 작다.

### Gaps
- 량원펑·양즈린·옌쥔제·장이밍·리옌훙·레이쥔의 기간 내 육성 발언은 모두 찾지 못했다.
- Tencent "적자 사업 정리" 보도의 원 매체(Bloomberg/The Information 등)와 정리 대상 사업은 확인하지 못했다.
- Qwen-Audio-Jev 가중치의 HF 위치는 확인하지 못했다(Qwen 조직에는 없음).

## Q3. 일본 — 정부 AI 법·SoftBank·Sakana

### Takeaway
일본에서는 Sakana AI가 가장 활발했다. 데이비드 하(David Ha) CEO가 CNBC(11/30)에서 "파운데이션 모델은 인류 역사상 가장 빨리 감가상각되는 자산"이라고 했고, 같은 주 방위 전문 자회사 Sakana Defense를 세웠다(11/27 설립, 11/30 발표). 손정의의 기간 내 신규 발언은 없다.

### Cited Findings
- **데이비드 하 — Sakana AI 공동창업자·CEO — CNBC 「Squawk Box Asia」(11/30 월)** 【이번 주 11/30~12/1】 · ✅ 2차(본문)
  - 「I believe that foundation models are one of the fastest depreciating … assets in human history, but now I believe that we're at the point where training these models, even from scratch, are getting feasible.」 → "파운데이션 모델은 인류 역사상 가장 빨리 감가상각되는 자산 중 하나라고 본다. 하지만 이제는 이런 모델을 처음부터 학습하는 것조차 가능해지는 시점에 왔다." — [Tekedia 12/1](https://www.tekedia.com/sakana-ai-ceo-says-advances-in-ai-could-cut-cost-of-training-fastest-depreciating-foundation-models/); 영상 [CNBC 11/30](https://www.cnbc.com/video/2026/11/30/sakana-ai-david-ha.html)
  - 「One thing we did quite strategically at the beginning three years ago is we did not use our capital to train large foundation models.」 → "3년 전 처음에 꽤 전략적으로 한 일은 자본을 대형 파운데이션 모델 학습에 쓰지 않은 것이다." 자체 파운데이션 모델 'Sawara'의 온프레미스용 소형판은 2027년, 대형판은 같은 해 후반 출시 예정이며, 경쟁사보다 훨씬 적은 예산으로 학습한다는 계획이다 — 같은 출처
  - **변화**: "대형 모델 학습을 피한다"는 창업 노선에서 **자체 파운데이션 모델(Sawara) 학습으로 공개 전환**했다. 지난주 Applied Research Lab 출범에 이은 행보다.
  - 11/28 TechCrunch 인터뷰 「Sakana AI's CEO says its homegrown models are about more than Japan's national security」 — [TechCrunch 11/28](https://techcrunch.com/2026/11/28/sakana-ais-ceo-says-its-homegrown-models-are-about-more-than-japans-national-security/) · ❌(차단, 헤드라인만)
- **Sakana Defense K.K. 설립 (11/27 설립, 11/30 발표)** 【이번 주 11/30~12/1】 · ✅ 2차: 방위성의 자위대 지휘·통제 시스템과 드론용 AI 수주를 목표로 한다. 기밀 관리를 위해 모회사와 분리했다. 이토 렌(伊藤錬) 공동창업자·회장이 회장 겸 CEO, 사토 모토키가 COO를 맡는다. 방위성은 지휘통제에 국산 AI 채택을 계획하고 있고 Sakana 모델이 후보 중 하나다 — [Jiji Press 11/30](https://jen.jiji.com/business/industry/2026113000803/). "완전 자율 무기는 제외"(note 요약 · ❌). NHK가 "이르면 내년 IPO"를 보도(11/29, note 요약 · ❌)
- **일본 AI 법 개정안 초안** 【11/25~29】 · ❌: "사이버 공격 능력이 있는 AI 사용자에 대해 제공자에게 신원 확인 의무" — [MSN 11/25](https://www.msn.com/en-us/technology/cybersecurity/japan-ai-law-draft-would-make-providers-verify-identities-of-cyber-capable-ai-users/ar-AA2igcTy) (본문 미확인). 자율주행 리콜 시 AI 개발자 책임 — [cryptobriefing 11/30](https://cryptobriefing.com/japan-autonomous-vehicle-recalls-ai-developers/) ❌. **다카이치 총리 본인의 AI 발언은 찾지 못했다.**
- **손정의**: 기간 내 신규 발언은 없다. 11/30 搜狐 「孙正义罕见承认看走眼」(Anthropic 투자 기회를 놓쳤다는 인정)은 **11/18 도쿄 대담(FT 보도)의 재확산**이다 — [搜狐 11/30](https://www.sohu.com/a/1108428100_122847591). 같은 글은 SoftBank 5년 CDS가 534.6bp로 4년 만에 최고라는 Reuters 수치를 인용했다(2차).

### Inferences
- 하의 "가장 빨리 감가상각되는 자산" 프레임은 대규모 capex 회의론과 같은 축에 있다. 동시에 Sakana가 자체 모델 학습에 나서는 근거("이제 처음부터 학습해도 감당 가능")로 쓰이고 있다. 방위 자회사와 결합하면 '소버린·방위 AI' 포지셔닝이 뚜렷해진다.

### Gaps
- 일본 AI 법 개정 초안의 원문(내각부·디지털청)과 다카이치 정부 관계자 발언은 확인하지 못했다.
- TechCrunch 인터뷰 본문은 Cloudflare에 막혀 확인하지 못했다.

## Q4. 동남아·인도·중동 — 미국 규칙 이후 데이터센터 대응

### Takeaway
미국의 고위험 목적지 칩 라이선스 규칙(11/19 발효)에 대해 말레이시아는 **"미국 칩 규칙 집행에는 협력하되, 중국 등 비미국 투자 제한은 거부"**라는 이중 노선을 공식화했다. 인도는 IndiaAI 연산 지원을 학습에서 추론으로 넓히는 방안을 검토 중이다.

### Cited Findings
- **안와르 이브라힘(Anwar Ibrahim) 말레이시아 총리 — 하원(Dewan Rakyat) 발언** 【이번 주 11/30~12/1】(보도 12/1) · ✅ 2차: 말레이시아는 중국 등 다른 나라 기업이 현지에서 반도체를 투자·생산해 자국 시장에 파는 것을 막는 미국의 제한은 받아들이지 않는다. 다만 말레이시아 내 미국 기업이 생산한 칩을 미국으로 수출하라는 조건은 투자 협정과 일치하면 수용할 수 있다. 이 입장을 마닐라에서 트럼프·루비오·그리어에게 전달했다고 밝혔다 — [Lowyat 12/1](https://www.lowyat.net/2026/410672/malaysia-chip-curbs-non-us-investments/); [Unite.AI(Reuters 인용) 12/1](https://www.unite.ai/malaysia-seeks-us-help-to-identify-nvidia-ai-chip-importers/)
  - **변화**: 지난주 SCMP 인터뷰(선전)의 '중국과의 균형' 기조를 의회 공식 발언으로 구체화했다(수용 범위와 거부 범위를 구분).
- **조하리 압둘 가니(Johari Abdul Ghani) 말레이시아 투자통상산업부(MITI) 장관 — 하원 답변** 【이번 주 11/30~12/1】 · ✅ 2차
  - 「How do they expect us to enforce if we don't even know who are importing these chips? So we proposed (to the US): give us a list.」 → "누가 이 칩을 수입하는지도 모르는데 어떻게 집행하라는 건가? 그래서 미국에 명단을 달라고 제안했다." — [Unite.AI(Reuters) 12/1](https://www.unite.ai/malaysia-seeks-us-help-to-identify-nvidia-ai-chip-importers/)
  - 규제 대상은 Nvidia 고성능 GPU뿐이며 비미국산 칩은 영향이 없다고 했다. 대미 수출(지난해 2,330억 링깃) 때문에 집행에 협력해야 한다는 입장이다. 데이터센터에 블랙리스트된 Megaspeed 관련 실체와 거래하지 말라고 요구했다 — 같은 출처; [Lowyat 12/1](https://www.lowyat.net/2026/410672/malaysia-chip-curbs-non-us-investments/). 11/29~30 "미국 데이터센터 규칙을 지지·준수·집행" 헤드라인 — [The Sun 11/29](https://thesun.my/news/malaysia-news/people-issues/malaysia-to-support-comply-with-us-rules-on-data-centres/), [Malay Mail 11/30](https://www.malaymail.com/news/malaysia/2026/11/30/miti-malaysia-to-enforce-us-rules-on-data-centres-using-advanced-american-chips/245322) (❌)
- **싱가포르**: 미국 측(헬버그)이 "싱가포르가 신뢰받는 AI 데이터센터 표준을 만들길 원한다"고 했다(12/1). 싱가포르는 "트럼프 행정부와 협력해 신뢰받는 비즈니스 허브 지위를 지키겠다"는 입장이다(기사 요약, 발언자 미특정) — [Straits Times 12/1](https://www.straitstimes.com/world/united-states/us-sees-singapore-as-setting-the-standard-for-ai-data-centres-says-top-us-official-jacob-helberg) · ✅ 2차. 기간 내 웡 총리나 테오 장관의 직접 발언은 확인하지 못했다.
- **S. 크리슈난(S. Krishnan) 인도 전자정보기술부(MeitY) 차관 — Tec-Verse 2026(첸나이), 11/27(금)** 【11/25~29】 · ✅ 2차
  - 「Our agreement with all the companies that were first selected for the purpose of developing models is for training. Now inference is required nationally not only for these companies but for the government as well.」 → "모델 개발 목적으로 처음 선정한 기업들과의 협약은 학습용이다. 이제는 그 기업들뿐 아니라 정부에도 국가 차원의 추론이 필요하다." — [BusinessLine 11/27](https://www.thehindubusinessline.com/news/evaluating-expanding-compute-support-to-ai-inferencing-under-indiaai-mission-says-meity-secretary/article71751432.ece)
  - 11/25: "Sarvam에 대한 IndiaAI 지원 오용은 없다. AI 랩도 수익 모델이 필요하다" — [MSN 11/25](https://www.msn.com/en-in/news/other/no-misuse-of-indiaai-mission-support-by-sarvam-meity-secretary-ai-labs-also-need-revenue-model/ar-AA2ibXlR) · ❌
- **중동**: 기간 내 중동–아시아 데이터센터 관련 리더 발언은 찾지 못했다. 헤드라인 수준으로는 "이란 전쟁이 걸프 데이터센터의 계산을 바꿨다"([Wired ME 11/29](https://www.wired.me/story/the-iran-war-has-changed-the-math-on-gulf-data-centres) ❌), Huawei 계열 Aito의 UAE 진출(TechNode 사이드바 ❌)이 있다. AWS는 말레이시아를 AI 데이터센터 허브로 본다고 했다 — [MSN 11/30](https://www.msn.com/en-my/news/other/amazon-web-sees-malaysia-as-emerging-ai-data-centre-hub/ar-AA2izCqX) ❌

### Inferences
- 동남아 '고위험 목적지' 4개국의 반응이 갈린다. 말레이시아는 "집행 협력 + 명단 요구 + 중국 투자 제한 거부", 싱가포르는 "신뢰 허브 지위 수호"다. 중국 상무부가 원격 접근 규칙을 "제3국 협력 간섭"이라 부른 프레임(Q1)이 말레이시아의 "비미국 투자 제한 거부"와 맞물린다. 미·중 사이에서 동남아가 실질적인 협상 공간이 되고 있다.
- 인도는 연산 지원을 '학습→추론'으로 옮기고 있다. 모델 개발 경쟁에서 국가 차원의 활용(정부 수요)으로 무게중심이 이동하는 신호로 보인다.

### Gaps
- 안와르 발언의 정확한 날짜(11/30 또는 12/1)와 말레이어 원문 인용은 확인하지 못했다.
- 인도네시아·태국 정부의 반응, 사우디(Humain)·UAE(G42)의 아시아 관련 신규 발표는 기간 내 찾지 못했다.
