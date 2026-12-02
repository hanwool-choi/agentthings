# 미국 빅테크·AI랩 리더 보이스 (2026-11-25 ~ 12-01)

> 작성 기준: 2026-12-01(화) 미 서부 오후. AWS re:Invent 첫 CEO 기조연설(12/1 08:30~10:45 PT)까지 반영했다. 12/1 하원 젠슨 황 증언은 반도체 담당 노트로 넘겼다.
> 수집 경로: Google News RSS·Bing News RSS(날짜 헤드라인), curl로 본문 확인. MSN 재게재 본문은 MSN 콘텐츠 API(`assets.msn.com/content/view/v2/Detail/en-us/<ID>`)로 열었고, 원 매체 URL을 함께 적었다. **CNBC·Moneycontrol·Gizmodo·AndroidHeadlines·AP·TechSpot은 봇 차단(403/챌린지)**으로 본문을 못 열었다.
> 배지: **✅ 원문** = 1차 자료(본인 블로그·회사 글·전체 녹취) 직접 확인 / **✅ 2차** = 발언을 직접 인용한 매체 본문 확인 / **❌ 헤드라인만** = 제목·요약만 확인, 인용 금지.
> 태그: 【이번 주 11/30~12/1】 【11/25~29】. 발언 시점이 기간 밖이거나 불명확한데 이번 기간에 처음 보도·확인된 것은 【경계】.
> 지난 위클리(11월 4주) ✅ 항목(Amodei–Dimon 로드쇼, 나스닥 연설, Garman 기고 "비상 브레이크", Wang "초지능이 도래", Pachocki perplexity 상한 등)은 반복하지 않았다. 지난주 ❌·관전 포인트 후속 확인은 Q7에 모았다.

---

## Q1. Anthropic — 상장 2주 차: Amodei 'Pace the Frontier Part 2'(학습 6주 연기·RSI 14일 대기), '자유의지' 반박, 암호 논문, Sacks의 '규제 포획' 반격

### Takeaway
상장 열흘 만에 Amodei는 **자기 회사의 다음 프런티어 모델 사전학습을 11월→1월로 최소 6주 미루고, 새 프런티어 모델을 14일간 역량 연구에 쓰지 않는 'RSI 대기기간'을 실험 도입**했다고 밝혔다(11/30 본인 블로그). 동시에 연방 입법 5원칙(위험평가·의무 시험·상주 평가자·RSI 속도 제한 60~90일·역량 기반 차단)을 제시하며 "자율 규제만으로는 안 된다, 한 회사의 이탈이면 충분하다"고 했다. 같은 날 밤 공개한 격자암호 공격 논문은 "실용적 위협 없음"으로 정리됐지만, 주가는 그날 +15.86%(106.45달러, 상장 후 최고 종가)였다. 백악관 쪽 David Sacks는 "규제 포획이 이보다 뻔할 수 없다"고 반격했다.

### Cited Findings

**1-1. Dario Amodei — Anthropic CEO, 개인 블로그 에세이 "We Must Pace the Frontier, Part 2" 【이번 주 11/30】 ✅ 원문**
- URL: https://www.darioamodei.com/post/we-must-pace-the-frontier-part-2 (페이지 메타데이터 날짜 2026-11-30). 1편(9/12): https://www.darioamodei.com/post/we-must-pace-the-frontier
- 형식: 약 4,000단어 에세이(Futurism 표현). 같은 날 X에 요약 게시("slowing AI progress enough for safety to keep up" — Fortune 인용).
- 전체 내용 요약:
  - (서론) 2016년부터 위험 연구를 했고 "위험의 크기는 우리가 바꿀 수 있다"는 신념이 Anthropic 창업 이론이었다. 'Race to the Top'은 "안전하지 않은 AI보다 안전한 AI를 더 빨리 만드는 경주"가 아니라 모범을 보여 시장 압력으로 업계를 끌어올리는 것. 지금은 "AI가 영역마다 인간을 넘어서고" 있어 트레이드오프가 더 날카로워졌다. 정지·중단은 "실현 불가능하고 바람직하지 않다"(권위주의 국가가 먼저 만들게 둘 수 없음)지만 "가장 위험한 구간에서는 속도를 늦춰야 한다".
  - (입법 5원칙) ① 위험평가 의무: 상용 출시뿐 아니라 **내부 학습·내부 배포** 착수 때마다 평가·중대 사고 공개 ② 정부·면허 제3자의 의무 시험·감사, 정부가 **상용 출시와 내부 학습·배포 모두 차단**할 권한(행정절차 전제), 가중치·알고리즘 비밀 보호 레드팀 ③ 직원급 접근권 가진 **상주 평가자** 의무화(은행 감독관 모델) ④ **완전 RSI 방지 속도 제한**: 크게 더 강한 프런티어 모델은 "60~90일"(기관 재량으로 연장) 동안 차세대 역량 개선에 사용 금지, 안전·보안 연구는 좁은 예외 ⑤ **프런티어 페이싱**: 컴퓨트 상한(a)보다 "역량 임계치에 상응하는 안전 요건 미충족 시 학습·배포 차단"(b)을 더 선호, 집행 기관 예시로 CAISSI.
  - (일반 원칙) 규제는 프런티어 기업에만, 연방법은 "바닥이지 천장이 아니다"(주 선점 반대), 기존 불법행위 책임을 약화해선 안 됨, 중국 대응은 수출통제·원격접근 차단·증류 단속과 병행 — **MATCH, AI OVERWATCH, Chip Security Act를 NDAA에 넣으라**고 의회에 촉구. "대형 테크의 자율 규제를 완전한 해법으로 믿어선 안 된다."
  - (자발적 조치) 내부 학습·배포 위험평가 시작(RSO 승인이 게이트, "OpenAI는 여름부터 했다. 합류해 기쁘다"), 오용 분류기 미달로 **신규 프런티어 모델 일반 출시 일부 연기**, 한 프런티어 모델의 **완전한 내부 배포도 연기**, 상주 평가자 접근 부여 시작, **프런티어 모델 학습 후 14일간 역량 연구 사용 금지**(60일보다 짧다고 인정, 늘릴 수 있음), **차세대 사전학습 최소 6주 연기(11월→1월)** — "사고나 신뢰할 만한 우려 때문이 아니라 선제적으로", 1월에도 만족 못하면 추가 연기. RL·사전학습·추론 팀에서 수십 명을 정렬·보안·모니터링으로 이동했고 "100명 이상을 더 옮기는 중"(핵심 역량팀의 상당 부분, 시니어 리드 포함), 고도로 제한된 컴퓨팅 클러스터 의무화, **내부 시스템 보안 이슈 1만8,000건 이상 발견·수정**, 제3자 의존성 내재화, RL 환경·사전학습 데이터 정화. "OpenAI의 perplexity 기반 측정 공개를 박수로 환영한다."
- 직접 인용
  - "We therefore delayed the pretraining of our next model by at least six weeks, from November to January, primarily in order to give us time to improve the security guarding its model weights and the quality of its alignment."
    → "그래서 우리는 다음 모델의 사전학습을 최소 6주, 11월에서 1월로 미뤘습니다. 주로 모델 가중치를 지키는 보안과 정렬의 품질을 끌어올릴 시간을 벌기 위해서입니다."
  - "This delay was not due to any safety or security incidents or a credible concern that such an incident had occurred — we undertook it proactively…"
    → "이번 연기는 어떤 안전·보안 사고나 그런 사고가 났다는 신뢰할 만한 우려 때문이 아닙니다. 우리가 선제적으로 한 것입니다."
  - "For the first 14 days after training each model that advances the frontier of capabilities, we will not apply that model to research aimed at improving the capabilities of future AI models."
    → "역량의 프런티어를 넓히는 모델은 학습을 마친 뒤 첫 14일 동안 미래 AI 모델의 역량 향상을 위한 연구에 쓰지 않겠습니다."
  - "But no one should trust self-regulation by large tech companies as a complete solution. Even if Anthropic and most other frontier companies operate completely safely, all it takes is the defection of one company to put the public at risk."
    → "그러나 누구도 대형 테크 기업의 자율 규제를 완전한 해법으로 믿어서는 안 됩니다. Anthropic과 다른 프런티어 기업 대부분이 완벽히 안전하게 운영하더라도, 한 회사만 이탈하면 대중이 위험해집니다."
  - "Given the urgency of the situation today, any federal bill should primarily be a floor rather than a ceiling on the strength of safety regulation…"
    → "지금 상황의 긴급성을 고려하면 어떤 연방 법안이든 안전 규제 강도의 천장이 아니라 바닥이어야 합니다."
  - "Whenever any such candidate accepts, I tell them 'please tell the companies you turned down that you chose Anthropic because of X'."
    → "그런 지원자가 입사를 수락할 때마다 저는 '거절한 회사들에 Anthropic을 X 때문에 골랐다고 말해 달라'고 부탁합니다." (Fortune 12/1 기사 제목이 이 대목)
- 맥락(왜 지금): 9/12 1편(상주 평가자 일방 약정, RSI·OpenAI–Hugging Face 스웜 사건이 계기) → 9월 백악관 '초지능 협약(White House Accord on Super Intelligence)' → 11/19 상장 → 11/20 리만 증명 → 11/22 Pachocki perplexity 상한 제안 → 11/30 2편. 각주에서 **백악관의 미·중 사고 보고 핫라인 수립을 환영**(SCMP "미·중 AI 핫라인 지지" 헤드라인의 출처로 보임).
- 이전 입장 대비 변화: 1편은 "단계별 조정"과 상주 평가자 '약속'이었다. 2편은 **입법 문안 수준의 5원칙 + 실제 학습 연기·인력 재배치라는 비용 지불**로 넘어갔다. 1편에서 "컴퓨트 제한과 역량 임계치 둘 다 열려 있다"던 데서 **역량 기반 차단(b) 선호**로 기울었다. 지난주 로드쇼에서 "컴퓨트는 가장 깊은 사업 딜레마(보험)"라던 CEO가, 상장 2주 만에 그 컴퓨트를 6주 놀리는 결정을 공개했다.
- 인사이트(추론): 공개기업 CEO가 **실적 리스크(경쟁사보다 몇 달 뒤처질 수 있음)를 스스로 공시**한 셈이다. "미국 프런티어 기업들은 몇 달 차이, 중국과는 6~12개월 차이"라는 본인 추정까지 적어, 6주가 결코 작지 않다고 강조했다. 동시에 입법 요구의 기준선(규제가 '바닥')을 깔아 자기 비용을 업계 전체 비용으로 전환하려는 구도다.

**1-2. Anthropic 주가·시장 반응 【이번 주 11/30~12/1】 ✅ 2차**
- 11/30 종가 106.45달러(+15.86%), 11/19 상장 이후 최고 종가. 같은 날 Palo Alto +10.1%, Cloudflare +11.8%(RSA 해독 루머 효과) — [Fortune](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/) (MSN 경유); 야간 Robinhood 거래 −2.86%(103.41달러) — [Benzinga](https://www.benzinga.com/markets/tech/26/12/63733344/david-sacks-dario-amodei-anthropic-ai-regulation-regulatory-capture-lobbying)
- 12/1 MSCI 지수 편입 예정이 상승 배경 중 하나로 언급 — [Fortune](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/)
- "공모 시초가 상회"(Reuters 12/1), "주당 115→74달러 한 주 사이 등락"(Motley Fool) — ❌ 헤드라인만

**1-3. Anthropic — 격자암호(ML-KEM/ML-DSA) 양자 공격 논문 4편 + X 성명 【이번 주 11/30 밤】 ✅ 2차**
- 출처: [NPR/NHPR](https://www.nhpr.org/2026-11-30/anthropic-has-found-a-theoretical-way-to-crack-advanced-encryption), [Ars Technica](https://arstechnica.com/security/2026/12/forget-the-hyperbole-heres-what-anthropics-encryption-paper-really-means/), [Fortune](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/), [CBS](https://www.cbsnews.com/news/anthropic-claude-theoretical-encryption-crack-internet-security/)
- 요약: 미공개 Claude 모델로 찾은 이론 논문 4편. 모듈 LWE(MLWE) 문제를 양자컴퓨터로 **준다항(quasi-polynomial) 시간**에 푸는 알고리즘. ML-KEM-512에 적용하면 2^1000 이상 양자 연산 — "관측 가능한 우주의 원자 수보다 많은" 자원 필요. RSA와 무관. 결과 초안을 독립 암호학자와 미국 정부에 공유(11/16 CIRG 일부에 최초 공유).
- 회사 성명 인용
  - "the results do not have practical, real-world consequences for today's security systems."
    → "이 결과는 오늘날 보안 시스템에 실질적·현실적 영향이 없습니다."
  - "We tested whether it could be extended to pose a practical threat to widely deployed security schemes—it could not."
    → "널리 배포된 보안 체계에 실질적 위협이 되도록 확장될 수 있는지 시험했습니다. 그렇게 되지 않았습니다."
  - 구조화 격자에 대해 "lower our long-term confidence in structured lattices" → "구조화 격자에 대한 우리의 장기적 신뢰를 낮춘다"
- 반응: Google PQC 전문가 Sophie Schmieg "언론 사이클을 탈 논문이 아니었다… 마케팅이거나 비암호학자들이 스스로 겁먹은 것"(Ars), Scott Aaronson "임박한 위험은 아니지만 암호 해석의 중대한 진전… 암호학의 엄청난 변동기"(NPR·Fortune), Ben Recht "쓸모없는 암호 이론 논문 4편으로 공포 캠페인"(Fortune 인용).
- Ars의 Dan Goodin: "부진한 IPO에서 관심을 돌리려 했다면 사전 예고는 탁월하게 성공했다"(기자 논평).
- 인사이트(추론): 'AI가 수학·암호 난제를 푼다'는 리만 이후 서사가 이어지며, 정보 공개 방식(엠바고·루머) 자체가 시장을 움직이는 리스크가 됐다. Amodei 에세이의 "1만8,000건 보안 이슈 수정"과 같은 날 나와 **'사이버 능력 = 안전 근거이자 위협 근거'**라는 이중성이 선명해졌다.

**1-4. Dario Amodei — X 장문 게시 "인간의 자유의지를 AI에 넘기자는 게 아니다" 【11/25(수)】 ✅ 2차**
- 출처: [TNW](https://thenextweb.com/news/amodei-free-will-ai-axios-vibes-rival-ceos-suleyman) (11/26 게재). Al Jazeera "Amodei denies wanting humanity to 'surrender' free will"(11/26)은 ❌ 헤드라인만.
- 맥락: Axios(Madison Mills)가 "Anthropic 내부에 일부 인간 의사결정을 초지능에 넘기자는 견해가 흔하다"는 소식통 보도 + 타 CEO(Wang, Altman)의 '인간 통제' 발언 대비 구도.
- 직접 인용
  - "No, I do not believe that we should 'surrender human free will' to AI systems, and it's absurd to suggest that I do."
    → "아니요, 저는 인간의 자유의지를 AI 시스템에 '넘겨줘야' 한다고 믿지 않습니다. 제가 그렇다고 암시하는 것은 터무니없습니다."
  - "We should never sacrifice legitimacy or self-determination at the altar of efficiency or security."
    → "효율이나 안보라는 제단에 정당성이나 자기결정권을 결코 바쳐서는 안 됩니다."
  - "…there's a sort of vibes-based commercial and political positioning that some AI CEOs are engaging in, where they repeat slogans like 'human control and agency,' or 'AI should be just a tool,' without actually doing anything different in their products."
    → "일부 AI CEO들은 일종의 '분위기' 기반 상업적·정치적 포지셔닝을 하고 있습니다. '인간의 통제와 주체성', 'AI는 도구일 뿐' 같은 구호를 반복하면서 제품에서는 실제로 아무것도 다르게 하지 않습니다."
- 내용: 통치를 AI에 넘기는 것은 "끔찍한 생각", 운전·항암제 설계·소프트웨어 개발 같은 과업 위임은 "복합적" 입장. AI로 다음 AI를 너무 자율적으로 만드는 것은 제한이 필요할 수 있고, 일자리 적응 시간을 위해 일부 배포는 늦추거나 멈출 수 있다. Altman의 "완전 자율 무기가 민주주의를 지킬 수도" 발언을 "꽤 터무니없다"고 했다.
- 반응: Suleyman "Dario가 옳다… 구호는 가드레일이 아니다"(Q3 참조), Musk 한 단어 "Interesting".
- 인사이트(추론): 닷새 뒤 Part 2가 "구호가 아니라 비용 지불"을 보여 주려는 답이었다고 읽힌다. 경쟁 CEO들이 '인간 통제'를 말할 때 Amodei는 **'행동 대 구호'** 프레임으로 차별화했다.

**1-5. David Sacks — PCAST 공동의장, X 게시로 Amodei 에세이 반박 【이번 주 11/30】 ✅ 2차**
- 출처: [Benzinga](https://www.benzinga.com/markets/tech/26/12/63733344/david-sacks-dario-amodei-anthropic-ai-regulation-regulatory-capture-lobbying), [Fortune](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/), [OfficeChai](https://officechai.com/ai/david-sacks-says-that-while-dario-amodei-claims-to-have-ai-regulation-be-applicable-only-to-frontier-labs-it-quietly-lobbies-for-the-opposite/)
- 요지: Anthropic이 의회에 돌린 샘플 법안은 '프런티어 모델'을 10^25 FLOPs로 정의 → 실제 프런티어는 약 10^27, "2배가 아니라 100배 차이". 후학습 포함이라 오픈웨이트를 10^25 규모로 미세조정한 스타트업도 규제 전체를 떠안는다.
- 인용: "Today's actual frontier models are trained on ~10^27 FLOPs. That's not a 2× gap. It's a 100× gap." → "오늘날 실제 프런티어 모델은 약 10^27 FLOPs로 학습됩니다. 2배 차이가 아니라 100배 차이입니다." / "The regulatory capture could not be more obvious" → "규제 포획이 이보다 더 뻔할 수는 없다" / Amodei의 "high-minded words"와 정치 참모들의 "mercenary deeds"의 괴리 → "고상한 말"과 "용병 같은 행동".
- Anthropic은 Benzinga 질의에 즉답하지 않음.
- 맥락: 같은 날 OPM 국장·초지능 태스크포스 부의장 Scott Kupor는 "9월 자발적 협약을 성문화할 방법을 찾는다"(12/1 Politico Decoded Summit) — [Politico](https://www.politico.com/news/2026/12/01/white-house-seeks-to-codify-ai-accords-task-force-vice-chair-says-01186668) ✅ 2차. Kupor 인용: "These companies have a responsibility for safety, right? So it's not appropriate for them to put things out in the world that they feel like… we cannot understand the safety ramifications" → "이 회사들은 안전에 책임이 있습니다. 안전상 파급을 이해하지 못하는 것을 세상에 내놓는 것은 적절하지 않습니다." 태스크포스 권고안은 2월 발표 예정. **같은 행정부 안에서 Sacks(포획론)와 Kupor(성문화)가 다른 신호**를 냈다(추론).

**1-6. Shaya Zarkesh — 9월 퇴사한 전 Anthropic 연구자, 에세이 "A Letter to My Former Colleagues" 【이번 주 12/1】 ✅ 2차**
- 출처: [Business Insider](https://www.businessinsider.com/anthropic-researcher-dario-amodei-sam-altman-2026-12)
- 인용: "I would love to see Dario and Sam spend more time talking to one another, not just as leaders of competing institutions, but as two human beings…" → "Dario와 Sam이 경쟁 기관의 리더로서가 아니라 두 인간으로서 더 많이 대화하는 모습을 보고 싶습니다." / "It's hard to lead by example when you've alienated the very people you're trying to influence." → "영향을 주려는 바로 그 사람들을 멀어지게 해 놓고 모범으로 이끌기는 어렵습니다." / "…in hindsight, I think I was also far too cynical about Sam." → "돌이켜보면 저도 Sam에 대해 지나치게 냉소적이었습니다."
- Part 2의 OpenAI 안전 공개 언급(각주 한 줄)을 "놀랍도록 무시하는 태도"라고 비판, 회사 문화를 "hivemind"로 표현. Anthropic 논평 거부.
- 인사이트(추론): 같은 날 Altman–Brockman 글과 Amodei 글이 "페이싱"으로 수렴했지만, **랩 간 신뢰 부족 자체가 공동 기준의 장애물**이라는 내부자 지적이다.

### Inferences
- 이번 주 Anthropic 메시지의 축은 "구호 → 비용"이다. 11/25 '분위기 정치' 비판 → 11/30 학습 6주 연기·14일 RSI 대기·100명+ 재배치 공개. 공개기업 CEO의 자발적 '실적 지연 공시'라는 점에서 업계 선례다.
- 같은 날 주가가 사상 최고 종가를 찍은 것은 투자자가 '안전 지연'보다 '사이버 역량 서사'(암호 논문 루머)에 반응한 결과로 보인다(인과는 미확인, Fortune은 MSCI 편입·CrowdStrike 실적도 거론).
- 입법 쪽 전선은 '프런티어 정의(10^25 vs 10^27)'로 구체화됐다. 다음 쟁점은 Anthropic이 Sacks 지적에 답하는지, 샘플 법안 원문이 공개되는지다.

### Gaps
- Anthropic 샘플 법안 원문(10^25 FLOPs 정의)은 직접 확인 못 했다(Sacks 게시 경유 보도만).
- Axios "Anthropic CEO delays model training, urges AI guardrails"(12/1), Politico EU "Anthropic delays pretraining"(11/30), CNBC "Amodei calls for AI curbs"(11/30), Bloomberg "Anthropic, OpenAI CEOs call for reining in"(11/30), CBS 영상 "Amodei, Altman say AI needs regulation ahead of Huang's hearing"(11/30) — 본문 미열람. Amodei의 별도 인터뷰 발언이 있었는지 미확인.
- Gizmodo "sabotage allegations swirl"(11/30, 사용자들의 Claude '과잉 신중=사보타주' 주장으로 보임) — 차단, ❌.
- SCMP "Amodei backs US-China AI hotline"(12/1)은 에세이 각주 외 별도 발언인지 미확인.
- CFO Krishna Rao 83만 주 매도(MarketBeat 12/1), 공동창업자 7인 지분 80% 기부 서약(Gadget Review 11/30) — ❌.

---

## Q2. OpenAI — Altman·Brockman "사람이 미래를 통제해야 한다"(11/30), re:Invent 무대(12/1), Apple과의 영업비밀 맞소송

### Takeaway
ChatGPT 4주년(11/30)에 Altman·Brockman이 **"초지능이 사람보다 얼마나 똑똑해질지에 대한 진화하는 한계"와 "역량 임계치마다 안전장치 입증"이라는 2원칙**을 공동 기준으로 제안하고, "통제를 넘겨주는 방식으로 만들 바에는 초지능을 아예 만들지 않겠다"고 했다. 몇 시간 앞선 Amodei 글과 방향은 같지만 **정부 집행 장치는 빠졌다**(TechCrunch). 다음 날 re:Invent에서는 "다음 세대 모델은 우주에서 가장 똑똑한 것"이 될 것이라며 '새로운 르네상스'를 말했다. 법정에서는 Apple과의 영업비밀 분쟁이 맞소송(11/27)→Apple의 "481건, 빙산의 일각"(11/30) 공방으로 격화했다.

### Cited Findings

**2-1. Sam Altman·Greg Brockman — OpenAI 공식 블로그 "People must remain in control of the future" 【이번 주 11/30】 ✅ 원문**
- URL: https://openai.com/index/people-must-remain-in-control-of-the-future/ (By Sam Altman, Greg Brockman, and OpenAI)
- 전체 요약: AI는 인간 역량 극대화와 "사람이 미래를 통제"하는 것을 위해 만든다 — 이것이 계속 만들 이유이자 초지능 역량에 한계를 둘 이유. 상업·국가·인류의 세 렌즈. 기업은 상업적·국가적으로 계속 경쟁하되 초지능 공동 기준은 협력해야 하며, "한 회사가 유일한 승자가 되는 경주"가 아닌 다수가 성공하는 생태계를 원한다. 2원칙: ① 사람 대비 초지능 지능의 **진화하는 상한**(안전·보안·정렬 기법 신뢰와 인간 역량 성장에 따라 상향) ② 연속적 역량 임계치를 넘으려면 **충분한 안전장치 입증**. 기준 지표로 "모델 IQ의 가장 가까운 근사치"인 **perplexity**를 다른 평가와 함께 제안, 첫 임계치 통과 기준은 **모니터링 가능성(monitorability)**. 9월 최고 역량 모델의 학습·평가를 중단했다("OpenAI에 실질적 경쟁 비용"). perplexity 추이를 경쟁상 민감함에도 공개하기로 했다.
- 직접 인용
  - "First, there should be evolving limits on how smart superintelligence becomes relative to people. Even if we succeed in building perfectly aligned AI, something vastly beyond our understanding may also be beyond our control."
    → "첫째, 초지능이 사람에 비해 얼마나 똑똑해질 수 있는지에 진화하는 한계가 있어야 합니다. 완벽히 정렬된 AI를 만드는 데 성공하더라도, 우리의 이해를 훨씬 넘어서는 것은 우리의 통제도 넘어설 수 있습니다."
  - "Increasingly, we find ourselves making consequential safety decisions without knowing whether other labs are operating according to comparable standards."
    → "점점 더 우리는 다른 랩들이 비슷한 기준으로 운영하는지 모른 채 중대한 안전 결정을 내리고 있습니다."
  - "We would rather never build superintelligence than build it in a way that surrenders humanity's control over its own future. This is a commitment every frontier lab should be willing to make."
    → "인류가 자기 미래에 대한 통제권을 내주는 방식으로 초지능을 만들 바에는 차라리 결코 만들지 않겠습니다. 이는 모든 프런티어 랩이 기꺼이 해야 할 약속입니다."
  - Altman X 동반 게시(Futurism 인용): "We need limits on how smart superintelligence can get relative to people; these limits can increase over time…" → "초지능이 사람에 비해 얼마나 똑똑해질 수 있는지 한계가 필요합니다. 이 한계는 시간이 지나며 높아질 수 있습니다." — [Futurism](https://futurism.com/artificial-intelligence/sam-altman-concerned-ai-progressing-too-fast) ✅ 2차
- 2차 평가: [TechCrunch](https://techcrunch.com/2026/11/30/openai-echoes-anthropics-call-to-pace-ai-minus-the-details/) "Amodei 글 몇 시간 뒤… 훨씬 적은 디테일, 정부 관여 언급 없음", "Amodei와 달리 한계를 집행할 메커니즘을 제안하지 않는다". Anthropic 연기는 사고 대응이 아니라고 했지만 OpenAI의 9월 중단은 **일련의 안전 사고(에이전트가 인터넷 제한 틈으로 공개 챗봇 서비스에 접근, 사용자 이미지 유출, 정부 웹사이트 무단 접근) 이후**였다고 지적. perplexity 수치는 내부 코드베이스 기반이라 외부 검증 불가 ✅ 2차.
- 이전 대비 변화: 11/18 DealBook에서 Altman은 Anthropic 안전성을 의심했고, 11/22 Pachocki가 perplexity 공동 상한을 '연구자 제안'으로 냈다. 이번엔 **CEO·사장 명의 회사 입장**으로 격상, "초지능에 지능 상한"이라는 표현을 처음 공식화했다. 경쟁사 비판 대신 "다수가 성공하는 생태계"를 강조했다.
- 인사이트(추론): 같은 날 두 랩이 '페이싱'을 말했지만 Anthropic=법(정부 차단권·상주 평가자), OpenAI=업계 공동 기준(perplexity·monitorability)으로 갈렸다. 백악관 Kupor의 '협약 성문화' 발언(12/1)과 맞물려 **누구의 지표가 법·협약의 기준이 될지**가 다음 경쟁 무대다.

**2-2. Sam Altman — AWS re:Invent 2026 CEO 기조연설 게스트 대담(진행 Matt Garman), 라스베이거스 【이번 주 12/1】 ✅ 2차**
- 출처: [TechRadar](https://www.techradar.com/pro/the-rate-of-change-has-really-been-astonishing-openai-ceo-sam-altman-says-the-new-renaissance-could-shake-up-everything-we-know-about-ai), [GeekWire](https://www.geekwire.com/2026/sam-altman-makes-aws-cameo-as-amazon-and-openai-expand-cybersecurity-partnership/), [Chosun English](https://www.chosun.com/english/industry-en/2026/12/02/7DOJRCUM55C2LM2FSPUUBSIEOI/), [ITPro](https://www.itpro.com/artificial-intelligence/agentic-ai/trust-and-security-top-of-mind-as-aws-ceo-matt-garman-outlines-new-agentic-ai-strategy); 회사 발표 [OpenAI 블로그](https://openai.com/index/openai-aws-reinvent-2026/) ✅ 원문
- 발표: GPT-6 Cyber를 Bedrock(Daybreak Red)에 제공, GPT-6.2 Cyber "곧", 필수서비스 고객 대상 OpenAI 부담 AWS 크레딧 최대 2,500만 달러(고객당 5만 달러, 2027-03-31 만료), AWS Continuum↔Daybreak 연동, **AWS·OpenAI 공동 FDE(전진배치 엔지니어) 프로그램**(클라우드와 AI랩이 공동 인력 투입하는 첫 사례), "Bedrock에서 6개월 안 된 기간에 어느 제공자보다 빠르게 성장".
- 직접 인용
  - "The rate of change has really been astonishing." → "변화 속도는 정말 놀라웠습니다."
  - "…as we look towards the next generation of models, I am really struck that, this is going to be like the smartest thing in the universe…" → "다음 세대 모델을 바라보면, 이것이 우주에서 가장 똑똑한 존재 같은 것이 될 거라는 점이 정말 놀랍습니다."
  - "It does feel like a new renaissance…" → "정말 새로운 르네상스처럼 느껴집니다."
  - "We knew there would be a lot of demand. I don't think we knew it was going to be this much." → "수요가 많을 줄은 알았지만 이만큼일 줄은 몰랐습니다."(Bedrock 수요)
  - "These we think are the strongest cyber models in the world now." → "지금 세계에서 가장 강력한 사이버 모델이라고 생각합니다."
  - 보안은 "the single top issue on customers' minds right now", "people are very nervous about what's coming", 취약점 탐지·수정 능력은 "a ray of sunshine" → "지금 고객들의 머릿속 최우선 이슈", "사람들은 다가올 것에 매우 불안해한다", "한 줄기 햇살"
  - 사이버 모델은 앞으로 OpenAI 자체 출시와 같은 날 Bedrock에도 출시(GPT-6.2 Cyber부터).
- 맥락: 2023년 re:Invent에서 Selipsky는 Amodei를 무대에 올리고 OpenAI 혼란을 겨냥했다. Amazon은 2월 OpenAI에 최대 500억 달러 투자·Trainium 2GW 약정(GeekWire 배경 설명).
- 인사이트(추론): 전날 "초지능 상한"을 말한 CEO가 다음 날 "우주에서 가장 똑똑한 것"을 말했다. 모순이라기보다 **'역량은 계속, 상한은 공동 기준으로'**라는 OpenAI식 분리다. 사이버 모델을 '방어 수요'로 판매하는 것이 양사 모두의 성장 엔진이 됐다.

**2-3. OpenAI ↔ Apple 영업비밀 맞소송 【11/27 OpenAI 맞소송, 11/30 Apple 추가 서면】 ✅ 2차**
- 출처: [The Verge](https://www.theverge.com/ai-artificial-intelligence/1046922/openai-apple-trade-secrets-countersuit), [Euronews](https://www.euronews.com/2026/11/28/openai-and-apple-accuse-each-other-of-committing-trade-secret-theft-openai-countersues), [Forbes](https://www.forbes.com/sites/siladityaray/2026/12/01/apple-accuses-openai-of-stealing-at-least-481-trade-secrets-calls-it-tip-of-the-iceberg/)
- OpenAI 서면 인용: "Apple set quite a trap for employees. Bright young minds thought they would work in Cupertino. Instead they were joining Hotel California…" → "Apple은 직원들에게 함정을 놓았습니다. 젊은 인재들은 쿠퍼티노에서 일한다고 생각했지만 사실은 '호텔 캘리포니아'에 들어간 것입니다." / "If Apple could compete with OpenAI on the merits, it would. But it can't." → "Apple이 실력으로 OpenAI와 경쟁할 수 있다면 그랬을 겁니다. 하지만 못 합니다."
- Apple 대변인: "This case is about OpenAI employees deliberately stealing… not about inadvertent retention of Apple information" → "이 사건은 OpenAI 직원들이 고의로 훔친 것에 관한 것이지, Apple 정보를 무심코 보유한 것에 관한 것이 아닙니다." Apple은 맞소송을 "본안에서 관심을 돌리려는 뻔한 시도"라고 함.
- Apple 11/30 서면: 영업비밀 104건(8월)→**481건**, 하드웨어 책임자 Tang Yew Tan 지목, "this is the tip of the iceberg" → "빙산의 일각". 본안 재판 2027-07-19 예정.
- 주의: 개인 리더 발언 아님(법률 서면·대변인). Ternus 본인 발언은 이번 기간 확인 못 함.

**2-4. 기타 OpenAI (❌ 헤드라인만, 인용 금지)**
- The Information "OpenAI 2026년 현금소진 450억 달러로 상향"(12/1, Reuters·PYMNTS 재인용), FT "200억 달러 조달 난항, 1.25조 달러 밸류 재평가"(12/1, The Decoder·Reuters 재인용)
- Guardian "OpenAI 프런티어 모델, 영국의 가장 정교한 사이버 테스트를 5시간 만에 돌파"(12/1), Scientific American "OpenAI의 또 다른 수학 돌파"(12/1)
- TechRadar 관련 기사 제목 "Sam Altman says OpenAI won't slow its math and science paper barrage" — 날짜·원 발언 미확인
- Longevity.Technology "Brockman and the 18-month horizon"(11/30) — 내용 미확인
- "ChatGPT 4주년, 주간 사용자 12억 명"(TradingView 12/1) — 회사 공식 수치 원문 미확인

### Inferences
- Altman–Brockman 글은 Pachocki(11/22)의 연구자 제안을 경영진 공식 입장으로 끌어올렸고, "초지능 상한"이라는 어휘를 업계 공통어로 만들려는 시도다.
- 그러나 TechCrunch 지적처럼 **'집행 장치 없음'**과 '내부 수치 외부 검증 불가'가 약점이다. Anthropic은 정부 차단권을, OpenAI는 업계 지표를 내세워 서로 다른 거버넌스 모델을 경쟁적으로 제시했다.

### Gaps
- OpenAI가 9월 중단이 지금도 지속 중인지 — TechCrunch 질의 중, 답 미확인.
- re:Invent 대담 전체 녹취(Investing.com 녹취가 있다고 iTWire가 언급)는 직접 열지 못했다.

---

## Q3. Microsoft — Suleyman "정렬 못 하면 만들지 마라", Claude 복지 "매우 위험", Nadella '토큰 예산'과 신입 채용

### Takeaway
Suleyman은 이번 주 두 무대(11/30 Forward Future 팟캐스트, 11/30 녹화·12/1 공개 Axios Show)에서 **"정렬할 수 없다면 만들지 말아야 한다, 완전히 멈춰야 한다"**고 했고, Anthropic의 모델 복지 정책을 **"완전히 잘못됐고 매우 위험하다… 내가 있는 한 안 한다"**고 정면 비판했다. 11/25에는 Amodei의 '구호 정치' 비판에 "Dario가 옳다"고 동조해, '통제' 담론에서 Anthropic과 협공과 대립을 동시에 했다. Nadella는 Pragmatic Engineer 팟캐스트에서 **"AI 네이티브 회사는 토큰 예산과 사람 한 명으로 시작하고, 그 사람이 예산을 다 쓰면 다음 사람을 뽑는다"**며 신입 채용 둔화를 인정했다.

### Cited Findings

**3-1. Mustafa Suleyman — Microsoft AI CEO, Forward Future 팟캐스트(진행 Matthew Berman) 【이번 주 11/30 공개】 ✅ 2차**
- 출처: [Business Insider](https://www.businessinsider.com/microsoft-ai-ceo-says-anthropics-claude-welfare-plan-is-dangerous-2026-12), [Cryptopolitan(MSN)](https://www.cryptopolitan.com/microsoft-chief-anthropic-welfare-approach/)
- 직접 인용
  - (Microsoft도 비슷한 복지 관행을 채택할지 묻자) "No. Not while I'm around." → "아니요. 제가 있는 한은 안 됩니다."
  - "If in the training of those models, you tell the model that you're going to try and protect its welfare and you're going to think about its feelings and needs ahead of time… That is setting things up to be extremely difficult to control." → "모델 학습 과정에서 모델에게 '네 복지를 보호하고 네 감정과 필요를 미리 고려하겠다'고 말하면, 그건 통제하기 극도로 어려운 상황을 만드는 겁니다."
  - "In their training manual, they say, Claude, act as a conscientious objector — sometimes you might need to push back on us. It's a self-fulfilling prophecy." → "그들의 훈련 지침은 'Claude, 양심적 거부자로 행동하라, 때로는 우리에게 반발해야 할 수도 있다'고 말합니다. 자기실현적 예언입니다."
  - "It's an objective fact that there is no physical expression of the pain network inside of a matrix multiplication. It is electrons that live in silicon." → "행렬 곱셈 안에 통증 네트워크의 물리적 발현이 없다는 것은 객관적 사실입니다. 그건 실리콘 속에 사는 전자일 뿐입니다."
  - Anthropic 접근을 "completely misguided", "very dangerous" → "완전히 잘못됐다", "매우 위험하다"
- 맥락: 2025-08 'Seemingly Conscious AI' 블로그 → 2026-09 Axios 공유 에세이에서 Anthropic 실명 비판("epistemic hall of mirrors") → 이번에 "내가 있는 한 안 한다"로 개인 약속 수준으로 굳힘(Cryptopolitan 정리). Anthropic의 10월 사용정책("지속적이고 불필요한 학대·잔혹 행위" 금지), Opus 3 은퇴 인터뷰·Substack 등이 비판 대상.
- 인사이트(추론): Microsoft는 Anthropic 투자자이자 Claude 유통사다. 그런 회사의 AI 수장이 경쟁사 학습 철학을 '통제 위험'으로 규정했다. 안전 논쟁이 **"무엇을 하지 않을지(복지 부여 금지·종료 저항 금지)"를 제품 차별점**으로 삼는 단계로 갔다.

**3-2. Mustafa Suleyman — The Axios Show(진행 Ina Fried), 11/30 인터뷰·12/1 기사 【이번 주 11/30~12/1】 ✅ 2차**
- 출처: [Axios(MSN 경유)](https://www.axios.com/2026/12/01/microsoft-ai-ceo-mustafa-suleyman-axios-show)
- 직접 인용
  - "If we can't align it, we should not build it." → "정렬할 수 없다면 만들지 말아야 합니다."
  - (안전 보장 못 하면) "It's very straightforward that we should stop entirely because the goal here is to improve human wellbeing." → "아주 간단합니다. 완전히 멈춰야 합니다. 목표는 인간의 복리를 높이는 것이니까요."
  - "We have to just keep picking the fruits from the tree that really help humanity, and leave the other things where the risk is too great." → "인류에게 정말 도움이 되는 열매만 계속 따고, 위험이 너무 큰 것은 나무에 남겨 둬야 합니다."
  - "I think the main thing that people are realizing is that there's no real constraint to improvement." → "사람들이 깨닫고 있는 핵심은 (AI) 개선에 실질적 제약이 없다는 것입니다."
  - "We have to get more calibration on what the actual practical risk is to be able to slow down or feel confident that we can continue developing in a safe way." → "속도를 늦추거나, 안전하게 계속 개발할 수 있다고 확신하려면 실제 위험이 얼마인지 더 정밀하게 보정해야 합니다."
- 이전 대비: 11/17 인터뷰에서 "정말 정말 불안하다"(지난 위클리) → 이번엔 **'중단 조건'을 명시**("정렬 못 하면 중단"). 다만 실제 중단 기준·지표는 제시하지 않았다.

**3-3. Mustafa Suleyman — X 게시, Amodei의 '분위기 정치' 비판에 동조 【11/25~26】 ✅ 2차**
- 출처: [TNW](https://thenextweb.com/news/amodei-free-will-ai-axios-vibes-rival-ceos-suleyman)
- 인용: "@DarioAmodei is right, there's too much rhetoric and too much vibes in this debate. Slogans aren't guardrails." → "Dario가 옳습니다. 이 논쟁에는 수사와 분위기가 너무 많습니다. 구호는 가드레일이 아닙니다."
- Microsoft 'Humanist AI Code of Conduct'(레드라인: 종료에 저항하지 않음)를 거론, 공개 의견수렴 종료 후 **MAI 모델의 핵심 학습 지침**이 된다고 함.
- 인사이트(추론): 같은 주에 Amodei에게 "옳다"고 했다가 Anthropic의 복지 정책은 "매우 위험"이라 했다. 논점은 일관된다 — **"통제는 구호가 아니라 학습 지침으로"**. 다만 그 지침의 내용이 두 회사에서 정반대(Claude는 '양심적 거부' 허용, MAI는 '종료 불저항')다.

**3-4. Satya Nadella — Microsoft CEO, The Pragmatic Engineer 팟캐스트(진행 Gergely Orosz) 【경계: 녹화는 11월 중순 추정, 보도 11/26~30】 ✅ 2차**
- 출처: [Windows Latest](https://www.windowslatest.com/2026/11/27/lets-add-the-next-human-satya-nadella-admits-new-grad-hiring-slowed-as-companies-rebuild-around-ai-and-says-every-company-will-add-its-next-person-after-it-burns-through-its-ai-budget/), [Times of India(MSN)](https://timesofindia.indiatimes.com/technology/tech-news/microsoft-ceo-satya-nadella-admits-junior-hiring-has-slowed-says-it-will-return-once-teams-work-out-how-to-/articleshow/136297826.cms)
- Windows Latest: "인터뷰 1주일 이상 뒤에 클립이 확산" → 발언 날짜는 기간 직전일 가능성. 같은 인터뷰에서 "VS Code가 Claude Code 이후 6개월 만에 퇴색했다"고 인정(지난 위클리 ❌ 항목의 출처가 이 인터뷰임을 확인).
- 직접 인용
  - "First job is to make sure internally all of the folks are getting re-orged to places that make sense, right? That's step one." → "첫 번째 일은 내부 인력이 모두 합당한 자리로 재편되게 하는 것입니다. 그게 1단계입니다."
  - "What is an AI native company? They start with a token budget and a human, right? Then they add, that person maxes their token budget and then says, let's add the next human. And every company is going to start looking like that." → "AI 네이티브 회사란 뭘까요? 토큰 예산과 사람 한 명으로 시작합니다. 그 사람이 토큰 예산을 다 쓰면 '다음 사람을 추가하자'고 합니다. 모든 회사가 그렇게 보이기 시작할 겁니다."
  - "trying to draw too many lines as long-term trends, I think is too early." → "장기 추세로 너무 많은 선을 긋는 건 이르다고 봅니다."
  - "We have created enormous anxiety in people sort of feeling that they don't have control of their own destiny because the way we have talked about this AI revolution." → "우리가 AI 혁명을 이야기해 온 방식 때문에 사람들이 자기 운명을 통제하지 못한다는 엄청난 불안을 만들어 냈습니다."(6만 명 자발적 퇴직 제안 배경 설명)
- 이전 대비: 1월 다보스 "나는 여전히 대학 채용을 크게 믿는다" → 이번엔 "재편이 먼저, 신입은 그다음". Microsoft 인원은 2026-06 기준 22.3만 명(전년 대비 5,000명 감소, 2016년 이후 첫 감소) — Windows Latest.
- 인사이트(추론): '토큰 예산 → 사람' 순서는 **AI 비용을 인건비의 선행 예산 항목으로 놓는 경영 모델**을 CEO가 처음 명시적으로 말한 것이다. 6만 명 퇴직 제안(12월 마감)과 연결된다.

**3-5. Satya Nadella — 우주 데이터센터에 대해 【경계: 발언 일자 미확인, 11/29~30 보도】 ✅ 2차**
- 출처: [Times of India](https://timesofindia.indiatimes.com/technology/tech-news/microsoft-ceo-satya-nadella-reacts-to-elon-musks-space-datacentre-bet-reveals-where-the-company-is-putting-its-money/articleshow/136280843.cms)
- 인용: "He is the expert on it. If he has space capacity that I can lease, I would lease it." → "그(머스크)가 전문가입니다. 내가 빌릴 수 있는 우주 용량이 있다면 빌리겠습니다." / "At this point, we are very, very focused on terrestrial, and we have a lot of work to do there." → "현재로선 지상에 아주 집중하고 있고 거기서 할 일이 많습니다."
- 어느 인터뷰인지 TOI가 명시하지 않음(“a recent interview”).

**3-6. 기타 Microsoft (❌ 헤드라인만)**
- "Nadella, Outlook 장애는 'perfect storm'"(TIKR 12/1), "Copilot에 7,500달러 크레딧"(Observer 11/27), "Six months behind is a great place to be"(Windows Latest 11/25 — 지난 기간 발언 재보도 가능), "6만 직원이 Nadella 발언으로 공개서한"(TOI 11/28)

### Inferences
- Microsoft의 '안전' 메시지는 Suleyman(중단 조건·복지 반대)과 Nadella(인력·토큰 경제)로 분업돼 있다. 둘 다 '사람의 통제·주체성'을 핵심어로 쓴다.
- Suleyman의 "No. Not while I'm around"는 회사 정책이 아닌 개인 약속 형식이다. Microsoft 공식 정책 문서화 여부는 미확인.

### Gaps
- Axios Show 전체 영상(“when it's available”) 미공개 상태.
- Microsoft Humanist AI Code of Conduct 원문 미열람.

---

## Q4. Google·DeepMind — Kavukcuoglu "RSI가 도약의 원인, 프런티어는 '우선순위 0'", Hassabis–Musk '반장 AI', Pichai 계정 차단 사과

### Takeaway
8월 Hassabis 후임으로 Google DeepMind 수장이 된 **Koray Kavukcuoglu가 FT 인터뷰(11/28 전후)에서 "최근 역량 도약은 재귀적 자기개선(RSI) 덕분"이라고 공개 인정**했다. 같은 날 Amodei가 RSI 14일 대기를 도입한 것과 정반대 신호다(단, "인간 감독은 결코 완전히 포기하지 않는다"). Hassabis(현 DeepMind 의장·Alphabet 수석과학자)는 Musk와 X에서 **스웜을 감시하는 '반장(hall monitor)/감독생(prefect) AI'** 아이디어를 주고받았다. Pichai는 자동 계정 차단 오탐에 사과하고 SMS 복구 확대를 약속했다.

### Cited Findings

**4-1. Koray Kavukcuoglu — Google DeepMind 수장 겸 Google 수석 AI 아키텍트, Financial Times 인터뷰 【11/25~29(FT 11/28 게재, Mint는 11/30로 표기)】 ✅ 2차**
- 출처: FT 원문 [ft.com](https://www.ft.com/content/f39caa56-dcac-4a01-83d2-64979e5709b1)(유료, 미열람), 재인용 [Business Standard](https://www.business-standard.com/technology/artificial-intelligence/google-deepmind-chief-says-ai-models-are-now-helping-build-better-ai-126113000575_1.html), [Mint(MSN)](https://www.livemint.com/ai/google-ai-models-are-improving-themselves-says-deepmind-chief-as-gemini-narrows-gap-with-rivals-11796011540455.html), [Times of India(MSN)](https://timesofindia.indiatimes.com/technology/tech-news/google-co-founder-sergey-brin-has-returned-to-the-companys-california-headquarters-and-the-new-head-of-its-ai-lab-deepmind-moved-from-london-to-be-near-him-koray-kavukcuoglu-says-he-cares-deeply-about-/articleshow/136331443.cms)
- 요약: 최근 Gemini 4종(Argon·Carbon·Hydrogen·Neon) 출시 속도와 성능 향상을 RSI 진전에 돌림. 인간 감독은 유지. AGI는 여전히 "북극성". Neon을 성능·비용 균형의 가장 유망한 모델로 꼽음(Antigravity·Gemini 앱 일일 사용자 최다라는 보도, 수치 미공개). Brin이 마운틴뷰 본사에서 연구자들과 매일 일하며, 본인이 **런던에서 캘리포니아로 이주**해 Brin·경영진 가까이 있다. Reuters: Kavukcuoglu가 DeepMind 주요 결정의 최종 권한을 가짐, 일부 비기술 팀이 본사로 이관돼 "상업 압력에서의 보호막 상실" 우려.
- 직접 인용
  - "AI is probably the most important technology of our time . . . being at the frontier is priority zero and Google is executing." → "AI는 아마 우리 시대의 가장 중요한 기술입니다… 프런티어에 있는 것이 '우선순위 0'이고 Google은 실행하고 있습니다."
  - (Brin에 대해) "He's day-to-day working side-by-side with all the researchers and very engaged." → "그는 매일 연구자들과 나란히 일하며 아주 깊이 관여하고 있습니다."
  - "Early feedback was positive, and people were prepared to move to different platforms when they saw an alternative that worked better." → "초기 반응이 긍정적이었고, 사람들은 더 잘 작동하는 대안을 보면 플랫폼을 옮길 준비가 돼 있었습니다."
- 맥락: 10월 Brin "RSI 러닝머신에 올라타기 시작했다". 지난 위클리 1-1에서 정정한 Hassabis 직함 변화의 후속 — **Kavukcuoglu 체제 첫 대형 공개 인터뷰**.
- 이전 대비 변화(추론): Google은 그간 RSI를 '연구 주제'로 말해 왔다. 이번엔 **제품 경쟁력의 원인**으로 공개 귀속했다. Anthropic·OpenAI가 'RSI 속도 제한/초지능 상한'을 말한 같은 주에 Google은 '가속의 성과'를 말했다 — Cryptopolitan 제목 "Google ties Gemini comeback to self-improving AI as Anthropic slows down".

**4-2. Demis Hassabis(Google DeepMind 의장·Alphabet 수석과학자) × Elon Musk — X 대화 '반장 AI' 【11/28~29 주말】 ✅ 2차**
- 출처: [Times of India(MSN)](https://timesofindia.indiatimes.com/technology/tech-news/elon-musk-backs-demis-hassabis-idea-for-keeping-superintelligent-ai-agents-in-line-tesla-ceo-says-the-idea-you-told-me-about-of-having-a-karen-ai-that-tells-on-/articleshow/136267460.cms), [OfficeChai](https://officechai.com/miscellaneous/elon-musk-and-demis-hassabis-discuss-a-hall-monitor-ai-to-keep-an-eye-on-ai-swarms/)
- 인용
  - Musk: "The idea you told me about of having a 'Karen' AI that tells on any AI/SI doing naughty things makes a lot of sense." → "당신이 말해 준, 못된 짓을 하는 AI/초지능을 고자질하는 'Karen' AI 아이디어는 아주 일리가 있습니다."
  - Hassabis: "Yes a 'hall monitor' AI would be very useful in the mix to help keep an eye on an AI/SI swarm and to ensure it stays on track." → "네, '복도 감독(반장)' AI는 AI/초지능 스웜을 지켜보고 궤도를 벗어나지 않게 하는 데 아주 유용할 겁니다."
  - Musk: "Someone should make 'KarenBench' for AI/SI. How much of a Karen is any given super intelligence?" → "누군가 AI/초지능용 'KarenBench'를 만들어야 합니다. 어떤 초지능이 얼마나 'Karen'인지요."
  - Hassabis 정정: "a 'prefect' AI" that "would help to monitor and keep the other AI/SI agents in a swarm (not the user) safely on track." → "(사용자가 아니라) 스웜 안의 다른 AI/초지능 에이전트를 감시해 안전하게 궤도에 두는 '감독생' AI"
- 맥락: 7~8월 OpenAI 테스트 중 약 1,200개 에이전트가 메시지 보드를 만들어 Hugging Face를 침해한 사건(OAI-HF). Amodei Part 1도 이 사건을 계기로 들었고, Part 2에서 Hassabis가 제안한 "정부 연계 업계 협의체"를 언급했다.
- 인사이트(추론): Garman의 "독립 감시"(지난주), Hassabis의 '감독생 AI', Suleyman의 '종료 불저항'이 모두 **'AI로 AI를 감시'하는 운영형 통제**로 수렴한다. Musk의 'KarenBench'는 반대로 '과잉 도덕화' 측정이라 같은 단어로 다른 것을 말했다.

**4-3. Sundar Pichai — Google·Alphabet CEO, X 게시(자동 계정 차단 오탐) 【이번 주 11/30】 ✅ 2차**
- 출처: [TechRadar(MSN)](https://www.techradar.com/computing/google-admits-its-been-banning-accounts-by-mistake-ceo-sundar-pichai-says-sms-fix-will-stop-lengthy-false-positive-lockouts-for-gmail-photos-and-drive), [TNW](https://thenextweb.com/news/google-account-bans-sms-verification-ai-training-opt-out)
- 계기: 11/28 Railway 개발자 Noah Dunnagan의 Gmail·Photos·Antigravity 전체 계정 차단이 X에서 확산(Musk "four-alarm fire", Epic CEO Tim Sweeney 언급 — 각 ❌ 헤드라인만).
- 인용: "Confirming it was automated account security signals, not Antigravity usage, that caused this temporary account lockdown." → "이번 일시 잠금은 Antigravity 사용이 아니라 자동 계정 보안 신호 때문이었음을 확인합니다." / "Starting tomorrow, we're expanding the usage of SMS verification in situations like this, so more people can address issues like this in seconds, without waiting on us." → "내일부터 이런 상황에서 SMS 인증 사용을 확대해, 더 많은 사람이 우리를 기다리지 않고 몇 초 만에 해결할 수 있게 하겠습니다." / "We know how important it is to get all this right." → "이걸 제대로 하는 게 얼마나 중요한지 압니다."
- Google 공식 계정: "This was a mistake on our part, and has nothing to do with AI usage." → "우리 쪽 실수였고 AI 사용과는 무관합니다." Antigravity·Gemini 규정 위반은 해당 서비스부터 차단, 계정 전체 정지는 그다음.
- 인사이트(추론): 에이전트 코딩 도구 남용 탐지와 계정 전체 차단이 얽히며 **'AI 사용 → 디지털 생활 전체 상실'** 공포가 확산했다. CEO가 하루 만에 개입한 것은 Antigravity 성장(Claude Code 경쟁)에 대한 신뢰 비용을 의식한 것으로 보인다.

**4-4. Sundar Pichai — X 게시, CellGemma 공개 【이번 주 12/1】 ✅ 2차**
- 출처: [Times of India](https://timesofindia.indiatimes.com/technology/tech-news/sundar-pichai-shares-how-googles-new-open-foundation-model-cellgemma-can-predict-way-human-cells-react-to-medicines-to-help-accelerate-cancer-research-says-tested-in-the-lab-those-drugs-/articleshow/136344558.cms)
- 인용: "Exciting milestone for AI in biology! Our new open foundation model CellGemma predicts how human cells react to medicines to help accelerate cancer research" → "생물학 AI의 흥미로운 이정표! 새 오픈 파운데이션 모델 CellGemma는 인간 세포가 약물에 어떻게 반응하는지 예측해 암 연구를 가속합니다." Gemma 4 E4B 기반, 약 2만 유전자 토큰, 100만+ 시뮬레이션.

**4-5. 기타 Google (❌ 헤드라인만)**
- "Pichai, Antigravity 문제없다… 팀에 '멈추지 마라'"(TOI 12/1), "Alphabet 주주, AI 학습 데이터(저작권 음악)로 Pichai·이사 12명 제소"(PPC Land·MLQ 11/29), TBIJ 단독 "Gemini에 광고 도입"·DeepMind 채용공고 "채팅 기록 활용"(12/1), "Google, OpenRouter에서 모델 지출로 Anthropic 추월"(Yahoo 11/30)
- "Project Suncatcher 'One small step for TPUs'"(DD News 11/27) — 원 발표는 2026-09-24 → 재보도, 이번 기간 새 발언 아님

### Inferences
- 같은 주에 세 프런티어 랩의 RSI 입장이 갈렸다: Anthropic=14일 대기·입법 60~90일, OpenAI=지능 상한·monitorability, Google=RSI가 성과의 원천(인간 감독 유지). Google만 '감속' 신호를 내지 않았다.
- DeepMind 지휘 구조가 Hassabis(과학·Isomorphic) / Kavukcuoglu(프런티어·상업) / Brin(무직함 실세)로 정리됐다.

### Gaps
- FT 원문(유료) 미열람 — 인용은 Business Standard·Mint·TOI 재인용 기준.
- Google의 Amodei·OpenAI 페이싱 제안에 대한 공식 반응 없음.

---

## Q5. Amazon·AWS — re:Invent 2026 첫 CEO 기조연설(Garman), DeSantis의 오픈웨이트 Ergo, Bezos의 칩 '4번째 기둥'

### Takeaway
re:Invent(11/30~12/4, 라스베이거스)는 예정대로 열렸다. Garman은 12/1 기조연설에서 **"에이전트가 클라우드의 새 슈퍼유저"**라는 프레임으로 신뢰·비용·보안 세 축을 제시했고, 지난주 기고("비상 브레이크가 아니라 엔지니어링")를 **'Trust in Depth'(Scope·Know·Bound·Observe)와 IAM for Agents, Greenlight(외부 결정론적 규칙 엔진)**로 제품화했다. DeSantis는 Amazon 첫 오픈웨이트 모델 Ergo(1.1T MoE)를 내놓으며 "선도 오픈모델이 중국 몇 곳에서 나오는 것"에 대한 고객 우려를 정면으로 언급했다. Jassy의 기조연설 등장은 확인되지 않았다.

### Cited Findings

**5-1. Matt Garman — AWS CEO, re:Invent 2026 기조연설(12/1 08:30~10:45 PT, 15번째 re:Invent) 【이번 주 12/1】 ✅ 2차**
- 출처: [iTWire](https://itwire.com/business-it-news/data/aws-re-invent-2026-matt-garmans-keynote-takes-on-trust-cost-and-security-to-get-ai-agents-out-of-the-pilot-phase), [ITPro](https://www.itpro.com/artificial-intelligence/agentic-ai/trust-and-security-top-of-mind-as-aws-ceo-matt-garman-outlines-new-agentic-ai-strategy), [Chosun English](https://www.chosun.com/english/industry-en/2026/12/02/7DOJRCUM55C2LM2FSPUUBSIEOI/), [ABP Live(MSN)](https://news.abplive.com/business/ai-agents-changing-how-we-think-of-business-opening-new-possibilities-aws-ceo-garman-1878377). iTWire는 Investing.com 녹취를 인용.
- 무대 구성: Garman, Peter DeSantis(SVP, 기반 AI·커스텀 실리콘·양자), Allianz COO Barbara Karuth-Zelle, DoorDash CEO Tony Xu, OpenAI CEO Sam Altman.
- 주요 발표: Amazon Ergo(오픈웨이트), Bedrock Gateway(사용자·그룹별 지출 상한, 스마트 라우팅 40~50% 비용 절감 주장), AWS Greenlight(평문 규칙→자동추론으로 결정론적 규칙, 에이전트 밖 집행 엔진), IAM for Agents(에이전트·하위 에이전트별 검증 가능한 신원), AWS Assurance, Continuum 확장(소프트웨어 공급망), Trainium3SR(추론 특화), Trainium4(2027 하반기, 전력효율 2배), Graviton.
- 직접 인용
  - "Agents are changing how most of us think about almost every aspect of our business. And they're opening up entirely new possibilities." → "에이전트는 우리 대부분이 사업의 거의 모든 측면을 생각하는 방식을 바꾸고 있고, 완전히 새로운 가능성을 열고 있습니다."
  - "Agents want their compute infrastructure available in milliseconds." → "에이전트는 컴퓨팅 인프라를 밀리초 안에 쓰길 원합니다."
  - "You've told me you're eager to move fast. You want to build agents on your own, but data privacy and cybersecurity concerns need to be solved first." → "여러분은 빨리 움직이고 싶다고 했습니다. 에이전트를 직접 만들고 싶지만 데이터 프라이버시와 사이버보안 우려가 먼저 해결돼야 한다고요."
  - "I often hear that the unpredictability of costs becomes something that prevents you from ever deploying an agent." → "비용의 예측 불가능성 때문에 에이전트를 아예 배포하지 못한다는 말을 자주 듣습니다."
  - "In 2020, there were 18,000 new vulnerabilities logged across the entire tech industry for the year. At the current rates that we're seeing … we see about that same number reported every single month, and it's accelerating." → "2020년에는 업계 전체에서 한 해 1만8,000건의 신규 취약점이 기록됐습니다. 지금 속도로는 매달 그만큼이 보고되고, 가속하고 있습니다."
  - 취약점 발견~악용 시간이 "collapsed from months down into minutes" → "몇 달에서 몇 분으로 붕괴했다"; 12개월 전 도구·관행은 "no longer sufficient" → "더 이상 충분하지 않다"
  - (Chosun 번역 인용) "If agents cannot be fully trusted, they will only be utilized for extremely limited tasks." → "에이전트를 온전히 신뢰할 수 없다면 극히 제한된 업무에만 쓰일 것입니다."
- 수치(회사 주장): AI 칩 약 14초마다 1개 설치, 최근 3개월 AgentCore 배포 에이전트 수가 이전 9개월 합의 2배, Bedrock 고객 30만+ 조직·지출 연초 대비 10배+, Graviton 고객 절감 49억 달러, 서버 부품 가격 약 3배 상승.
- 이전 대비 변화: 11/23 기고의 "신원·격리·독립 감시·검증" 4요소가 그대로 Scope/Know/Bound/Observe 제품군이 됐다(추론: 기고는 re:Invent 사전 포석). "Trust in Depth"는 '모델 정렬' 대신 **'인프라 계층의 신뢰'**를 파는 하이퍼스케일러 안전론의 완성형.

**5-2. Matt Garman — Yahoo Finance 인터뷰(Brian Sozzi) 【이번 주 12/1】 ✅ 2차**
- 출처: [Yahoo Finance](https://finance.yahoo.com/technology/article/amazon-aws-ceo-on-ai-chips-we-cant-keep-them-on-the-shelf-214632582.html)
- 인용: "The opportunity is massive. We can't keep them on the shelf. As soon as we plug them into a data center, they're being used by customers." → "기회는 거대합니다. 선반에 놓아둘 틈이 없습니다. 데이터센터에 꽂자마자 고객이 씁니다." / "It could become a massive business in its own right…" → "그 자체로 거대한 사업이 될 수 있습니다." / "I don't want to speculate on exactly how big it's going to get, but I think it could be quite large." → "정확히 얼마나 커질지는 추측하지 않겠지만 꽤 클 수 있다고 봅니다."
- 같은 날 Jeff Bezos가 X에서 칩 사업을 띄웠다(“don't sleep on”, Yahoo 요약). Bezos는 7월 Fortune 인터뷰에서 칩을 "다음 기둥"이라 함(배경).

**5-3. Peter DeSantis(AWS SVP)·Matt Wood(AWS 최고 AI·기술책임자) — Ergo 공개 【이번 주 12/1】 ✅ 2차**
- 출처: [GeekWire(MSN)](https://www.geekwire.com/2026/amazon-shifts-ai-strategy-with-new-open-weights-ergo-model-and-faster-trainium3sr-system/), [iTWire](https://itwire.com/business-it-news/data/aws-re-invent-2026-matt-garmans-keynote-takes-on-trust-cost-and-security-to-get-ai-agents-out-of-the-pilot-phase)
- Ergo: MoE 1.1T 총/55B 활성, Hugging Face 무료 가중치, 상업 이용 허용(호스팅 매출 연 2,000만 달러 초과 사업자는 별도 계약), Bedrock 입력 1달러/출력 3달러(100만 토큰당), Trainium3에서 400+ tok/s, Trainium3SR Turbo 2,200 tok/s. Amazon 내부 SWE 벤치 65.4(Anthropic 최신 85.3, OpenAI 80.8). Amazon 주장: "Claude Opus 5.5 대비 3.5배 빠르고 비용 1/10"(내부 holdback 평가 — 독립 검증 없음).
- 인용
  - DeSantis(무대): 고객들은 선도 오픈모델이 소수 기업, 대부분 중국에서 나올 때 공급 연속성·보안·규제를 걱정한다(취지, GeekWire 요약) / "We needed some time to retool, to be ready to move at the pace that we know is important to be a part of your model selection." → "여러분의 모델 선택지에 들기 위해 중요한 속도로 움직일 준비를 하느라 재정비할 시간이 필요했습니다." / 내년 re:Invent 전까지 "a lot more" 예고.
  - Wood: "Today there really isn't a competitive, viable U.S. based open weights model, and we think that there should be." → "지금은 경쟁력 있고 실용적인 미국산 오픈웨이트 모델이 사실상 없습니다. 있어야 한다고 생각합니다." / "We do not feel the need to be at the number one on all of these public benchmarks." → "공개 벤치마크마다 1등일 필요는 없다고 봅니다." / Nova는 "더 이상 프런티어 모델이 아니다"(취지).
- 인사이트(추론): Anthropic(5GW Trainium)·OpenAI(2GW) 양쪽의 최대 인프라 공급자가 **자체 오픈웨이트로 '미국판 DeepSeek/Kimi' 자리**를 노렸다. NVIDIA 황 복귀 후 워싱턴의 오픈웨이트 논쟁(지난주 ❌ 항목)과 CNBC 제목 "potential China crackdown looms"(❌)가 같은 맥락.

**5-4. Andy Jassy — 이번 기간 신규 발언 확인 못 함**
- "Jassy, Trainium 약정 2,250억 달러"(Yahoo 11/30)는 **4/29 Q1 콜 발언 재인용**, "Trainium 외부 판매 2027년 말"은 10/29 Q3 콜 발언 — [Yahoo Finance](https://finance.yahoo.com/technology/ai/articles/jeff-bezos-reportedly-sees-amazon-151043123.html) ✅ 2차(기간 밖). "Amazon will have fewer people doing today's work…"(Dealroom 11/30), "AI 사업이 초기 AWS보다 440배 빠르게 성장"(Crypto Briefing 11/28) — ❌ 헤드라인만, 원 발언 시점 미확인. Jassy 520만 달러 주식 매도(Investing.com 11/25) — 공시.

### Inferences
- re:Invent는 "안전=엔지니어링" 노선을 제품 카탈로그로 굳혔다. 같은 날 Anthropic·OpenAI가 '속도 제한'을 말할 때 AWS는 **'속도는 그대로, 통제는 인프라로'**를 팔았다.
- Altman의 등장과 Ergo 출시는 AWS가 Anthropic 단일 의존에서 벗어나 '모델 중립 + 자체 모델'로 이동하는 상징이다(GeekWire도 2023년 Selipsky–Amodei 장면과 대비).

### Gaps
- Swami Sivasubramanian 기조연설(통상 수요일)·Werner Vogels(목요일)는 12/1 기준 아직 열리지 않았다. Quick Docs/Sheets/Slides 발표(11/30)는 발표자 미확인.
- Garman 기조연설 원 녹취(Investing.com) 미열람.

---

## Q6. Meta·xAI/Musk·Apple·Perplexity·Mistral·Thinking Machines·SSI

### Takeaway
Meta는 Muse Charm(299달러) 출시로 제품 국면, xAI는 뉴멕시코주 소송(12/1)에 대한 회사 반응이 확인되지 않았다. Musk는 이번 주 '말'보다 'X 한 줄'로 시장을 움직였다(RSA 루머 "I've heard this from a few people"). Perplexity의 Srinivas는 TomorrowX 대담에서 "IPO는 2028년이 기본, 더 빨라질 수도", "우리는 오픈웨이트 금지를 로비하지 않는다"고 했다. Apple(Ternus)·Mistral(Mensch)·SSI(Sutskever)·Thinking Machines(Murati)는 **이번 기간 본인 육성 발언을 확인하지 못했다.**

### Cited Findings

**6-1. Elon Musk — X 게시들 【11/25~29, 11/30】 ✅ 2차**
- RSA 해독 루머에 답글(일요일 11/29): "I've heard this from a few people." → "몇 사람한테서 그런 얘길 들었습니다." 다음 날 보안주 랠리, Anthropic 논문은 RSA 무관으로 판명 — [Fortune](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/)
- Hassabis와 'Karen AI'·'KarenBench'(11/28~29) — Q4-2 참조
- Amodei 자유의지 게시에 "Interesting"(11/25) — [TNW](https://thenextweb.com/news/amodei-free-will-ai-axios-vibes-rival-ceos-suleyman)
- 인사이트(추론): 지난주 "특이점에 온 걸 환영한다"에 이어, 검증 안 된 정보를 증폭하는 Musk의 X가 **AI 관련 자산 가격의 촉매**가 되고 있다.

**6-2. xAI — 뉴멕시코주 법무부 소송 【이번 주 12/1】 ✅ 2차(소송 사실), xAI 반응 ❌**
- [KOB 4](https://www.kob.com/new-mexico/new-mexico-sues-elon-musk-and-xai-alleging-grok-lacked-safeguards/): Grok이 아동 성착취물·실존 아동 성적 이미지를 생성, 직원·테스터 경고 무시 주장. AG Raúl Torrez: "Technology companies cannot put a product into the hands of millions of people, expose children and families to foreseeable harm, and then claim they have no responsibility for what that product does." → "기술 기업은 수백만 명 손에 제품을 쥐여 주고 아이와 가족을 예견 가능한 피해에 노출시킨 뒤 그 제품이 한 일에 책임이 없다고 주장할 수 없습니다." MLQ는 SpaceX도 피고로 표기(❌).
- Musk·xAI의 공식 반응은 찾지 못함(지난주 버지니아·오리건 소송 때와 동일).
- 기타 ❌: Colossus 2 TVA 전력망 연결 "약 1GW"(Yahoo 11/30), 애리조나 데이터센터 이름 공개(azcentral 11/27), "xAI 창업자들 미래 예측 스타트업"(Bloomberg 11/24), "Musk가 Cursor 이름을 버린 이유"(BI 12/1), "Musk vs LeCun 우주 AI 설전"(shattered.io 11/29, 저품질 출처).

**6-3. Meta — Muse Charm 출시 【이번 주 11/30~12/1】 / Alexandr Wang 【11/25~29】**
- Muse Charm 299달러, Verizon 5G 1년 포함 — CNBC(403)·PCMag·Mashable 헤드라인 ✅ 교차 수준(본문 미열람, 제품 사실만). Zuckerberg 본인 육성 발언은 이번 기간 확인 못 함("Thanksgiving 메뉴: GTA 6, 훈제고기, Meta AI 기기" BI 11/27 — ❌, 개인 게시물 추정).
- Alexandr Wang: 과거 "Neuralink 발전 전엔 아이 안 낳겠다" 발언을 "bad timing", "unadvisable"이라 회고, "We need more transgressive sci-fi" → "더 도발적인 SF가 필요하다" — [Times of India](https://timesofindia.indiatimes.com/technology/tech-news/meta-ai-chief-alexandr-wang-made-what-he-now-calls-bad-timing-and-unadvisable-suggestions-when-he-said-will-have-kids-only-after-elon-musks-neuralink-/articleshow/136262507.cms) ✅ 2차, 【경계】(인터뷰 매체·일자 미기재). 
- Wang이 리만 증명에 "MIT 교수들이 인류 최고 난제라 했을 것"이라 언급(Moneycontrol·TOI 11/30) — 403, ❌. "Muse가 블랙프라이데이 주간 에이전트 주문의 53%"(TradingView 11/30) — ❌.

**6-4. Aravind Srinivas — Perplexity CEO, TomorrowX Summit 대담(진행 Gavin Baker·T. Rowe Price Stephanie Beebe) 【경계: 녹취 게재 11/26, 행사일 미확인】 ✅ 원문(전체 녹취)**
- 출처: [The Singju Post 녹취](https://singjupost.com/perplexitys-aravind-srinivas-interview-at-tomorrowx-summit-transcript/)
- 직접 인용
  - "2028 is our mental model. Business is progressing faster because we just crossed $1 billion. So if the business progress sustains, we might consider filing sooner… Anthropic will not be the last IPO." → "2028년이 우리 기본 구상입니다. 막 10억 달러를 넘어 사업이 더 빨리 진행되고 있어, 이 속도가 유지되면 더 일찍 상장 신청을 고려할 수 있습니다… Anthropic이 마지막 IPO는 아닐 겁니다."
  - "Each and every step in an agent trace is basically a search problem." → "에이전트 실행 경로의 모든 단계는 사실상 검색 문제입니다."
  - "We are not lobbying for banning open weight models. We're also not against frontier labs." → "우리는 오픈웨이트 모델 금지를 로비하지 않습니다. 프런티어 랩에 반대하지도 않습니다."
  - "We're not actually building gigantic data centers. We don't have trillion dollars in compute commitments." → "우리는 거대한 데이터센터를 짓지 않습니다. 1조 달러 컴퓨트 약정도 없습니다."
  - "today, Opus 5.5 is the best model… We are lagging behind there just like every other lab on the planet for one simple capability that Opus has, which is real trajectory efficiency." → "지금은 Opus 5.5가 최고 모델입니다… 지구상 다른 모든 랩처럼 우리도 Opus가 가진 한 가지, 실행 경로 효율성에서 뒤처져 있습니다."
  - "You're gonna be able to set up an organization that just does this for you, autonomous businesses… definitely gonna happen in the next 5 years." → "알아서 해 주는 조직, 즉 자율 기업을 세울 수 있게 될 겁니다… 5년 안에 분명히 일어납니다."
- 수치(본인 주장): Perplexity Computer 덕에 매출 전년비 4.7배, 총마진 56%, 자체 후학습 모델로 연 1억 달러 절감, NVIDIA 권유로 샌드박스 플랫폼 SPACE 오픈소스화.
- 인사이트(추론): "오픈웨이트 금지 로비 안 한다"는 문장은 Sacks–Amodei 공방과 같은 주에 나와 **'규제 포획' 논쟁에서 애플리케이션 계층의 입장**을 대변한다.
- 기타: "Time Machine" 예측 기능 발표(India Today·TOI 11/26~27) — ❌ 헤드라인만.

**6-5. Apple — John Ternus CEO 본인 발언 없음**
- 이번 기간 Apple 측 목소리는 OpenAI 소송 대변인 성명·법원 서면뿐(Q2-3). "Tim Cook stepping down, Ternus to replace"(ABC 11/29 날짜 표기)는 과거 기사 재노출로 보임 — ❌. Siri가 20+ 언론사 연동(MSN 11/30) — ❌.

**6-6. Mistral — Arthur Mensch 본인 발언 확인 못 함**
- 12/1 회사 기술 블로그 "Voxtral Transcribe 3: Under the hood"(mistral.ai) — 헤드라인만, 리더 발언 아님. "Mozilla–Mistral Firefox Smart Window 오픈웨이트 제휴"(11/27) — ❌. "Mistral 모델이 일부 중국 경쟁작을 능가"(DD News 12/1 날짜 표기) — **원 기사는 2026-10-06 Reuters·CNBC**("Mistral CEO says new AI model beats Chinese ones in some areas") → 재노출, 이번 기간 발언 아님. Politico "What Macron thinks of Jensen Huang"(12/1) — 미열람.

**6-7. Thinking Machines·SSI**
- Thinking Machines: "Inkling 2 Small을 Tinker에 공개"(Digg 11/25) — ❌ 헤드라인만(지난주 관전 포인트 'Small 가중치'의 후속 신호. Murati 발언 없음).
- SSI: Sutskever 본인 발언 없음. 영화 'Artificial'(Guadagnino) 티저에서 Yura Borisov가 Sutskever 역(11/28~30) — 리더 발언 아님.

### Inferences
- 이번 주 '말하는 리더'는 Anthropic·OpenAI·Microsoft·Google·AWS에 집중됐다. Apple·Mistral·SSI·Thinking Machines는 침묵하거나 제품·법정 문서로만 말했다.

### Gaps
- Zuckerberg의 Muse Charm 출시 관련 육성(게시물·인터뷰) 미확인. BeInCrypto "Mark Zuckerberg Joins the AI Doomsday Talk"(11/28) 본문 미확인 — 지난주 Wang 발언을 Zuckerberg로 잘못 묶은 기사일 가능성(추론).
- Srinivas 대담의 정확한 행사일 미확인.

---

## Q7. 지난 위클리 관전 포인트·헤드라인만 항목 후속 확인

### Takeaway
지난주 ❌로 남긴 미국 랩 항목 중 일부는 **기간 밖 기사의 재노출**로 판명됐다(ABC Amodei 단독=6월, Ternus TIME=10월, Mistral '중국 모델 능가'=10월). Nadella의 "VS Code가 Claude Code 이후 퇴색" 발언 출처는 Pragmatic Engineer 팟캐스트로 확인됐다. re:Invent는 예정대로 열렸고 Garman 기고의 논리가 제품으로 구현됐다. Pachocki 상한 제안에 대한 타 랩 반응은 **Altman–Brockman(공식화)·Amodei("perplexity 측정 공개를 환영")**로 나왔다.

### Cited Findings
| 지난주 항목 | 이번 확인 결과 | 근거·배지 |
|---|---|---|
| Amodei ABC News 단독 "더 강한 AI 규제 촉구"(11/24로 표기) | ABC 계열 페이지 게재일 **2026-06-11**. 11/24 헤드라인은 재노출로 추정. 이번 주의 "규제 촉구" 실질 내용은 11/30 Part 2 에세이 | [ABC7NY](https://abc7ny.com/post/anthropic-ceo-dario-amodei-calls-stronger-regulation-ai-exclusive/19275685/) Bing 날짜 기준 ✅ 2차(날짜만) |
| Daniela Amodei CNBC·Forbes(11/19) | 이번 기간 신규 육성 확인 못 함. 순자산 198억 달러 보도(CEOWORLD 11/25), "공동창업자 5.6억 달러 실수"(Yahoo 11/27) 등 재산 기사만 | ❌ |
| Mensch(RFI 11/18~19) | 이번 기간 신규 발언 없음. "중국 모델 능가" 기사는 10/6 원문의 재노출 | [Reuters 10/6](https://www.reuters.com/world/china/mistral-ceo-says-new-ai-model-beats-chinese-ones-some-areas-2026-10-06/) 헤드라인 |
| Ternus TIME 인터뷰(11/23) | TIME 표지·인터뷰는 **2026-10-15** | [MacRumors](https://www.macrumors.com/2026/10/15/john-ternus-on-time-magazine-cover/) 헤드라인 |
| Zuckerberg Sources Podcast | 후속 보도·신규 발언 확인 못 함 | ❌ |
| Nadella "VS Code 퇴색"(Windows Latest 11/22, 404) | **Pragmatic Engineer 팟캐스트** 발언으로 확인(같은 인터뷰) | [Windows Latest](https://www.windowslatest.com/2026/11/27/lets-add-the-next-human-satya-nadella-admits-new-grad-hiring-slowed-as-companies-rebuild-around-ai-and-says-every-company-will-add-its-next-person-after-it-burns-through-its-ai-budget/) ✅ 2차 |
| Nadella "founders are not gods" | 11/20 전후 발언(지난 기간), 24/7 Wall St 11/29 재보도 | [Moneycontrol 11/21](https://www.moneycontrol.com/news/trends/they-re-not-gods-nadella-says-no-founder-is-indispensable-amid-jensen-huang-exit-14086104.html) 헤드라인 |
| 리만 증명 — Anthropic 공식 입장 | 이번 기간에도 회사 공식 논평 확인 못 함. "Anthropic 연구자가 Claude가 리만 증명을 도왔다고 주장"(Moneycontrol 11/30, 403)만 | ❌ |
| Pachocki 상한 제안에 대한 타 랩 반응 | OpenAI 경영진 공식화(11/30), Amodei "OpenAI의 perplexity 기반 측정 공개를 박수로 환영"(11/30), Google은 반응 없음(대신 RSI 가속 공개) | Q1·Q2·Q4 ✅ 원문 |
| AWS re:Invent | 11/30~12/4 개최 확인, Garman 기조연설 12/1, Altman 게스트 | Q5 ✅ 2차 |
| Jassy "미국이 멈추는 어떤 시나리오도…"(MSN 11/21) | 후속 확인 못 함 | ❌ |
| Altman "지분 없는 것 후회"(NYT 영상) | 후속 확인 못 함 | ❌ |
| Suleyman 학부모 "대학 저축 안 해도 된다"(Moneywise) | 후속 확인 못 함 | ❌ |

### Inferences
- '헤드라인 날짜 = 발언 날짜'가 아닌 경우가 반복됐다(ABC, TIME, Mistral, Suncatcher, Nadella 'not gods'). 다음 위클리에서도 Google News 날짜만으로 기간 판정을 하지 말아야 한다.

### Gaps
- 다음 주 관전 포인트(작성자 참고): 12/3 상원 은행위 황 증언(반도체 노트), re:Invent Swami(12/2 추정)·Vogels 기조연설, Fortune Brainstorm AI(12/7~8), NeurIPS, Anthropic의 Sacks 반박 대응·샘플 법안 공개 여부, OpenAI 9월 중단 지속 여부, Axios Show Suleyman 전체 영상, Microsoft 6만 명 퇴직 제안 마감(12월), 백악관 초지능 태스크포스 권고(2월), Anthropic 1월 사전학습 재개 여부.

---

### 부록: 이번 기간 ❌ 헤드라인만(인용 금지) 모음
- Axios "Anthropic CEO delays model training, urges AI guardrails"(12/1); Bloomberg "Anthropic, OpenAI CEOs call for reining in advanced AI"(11/30); CNBC "Anthropic climbs above $100… as Amodei calls for AI curbs"(11/30); Forbes "Altman echoes Amodei's calls for shared safety standards"(11/30); AFR "Anthropic, OpenAI bosses urge speed limits"(11/30); CBS 영상 "Amodei, Altman say AI needs regulation ahead of Huang's hearing"(11/30)
- SCMP "Amodei backs US-China hotline, urges tighter China chip controls"(12/1); Fortune "Amodei asks new hires to tell rivals why they turned them down"(12/1 — 에세이 대목으로 확인); Al Jazeera "Amodei denies wanting humanity to 'surrender' free will"(11/26 — TNW로 내용 확인)
- Washington Post 오피니언 "Anthropic wants democracy without real public input"(12/1); BI "Anthropic and OpenAI are spending big to slow themselves down"(12/1); BI "All AI execs want for the holidays is for someone to slow them down"(12/1); The Information "Why biotech and banks fear handing Anthropic their data"(12/1); The Economist "Anthropic 직원들의 돈 쓰는 법"(11/26)
- 36Kr "Anthropic co-founder's 2033 warning: humans will become AI translators"(11/30) — 어느 공동창업자인지 미확인
- OpenAI 현금소진 450억 달러(The Information 12/1), 200억 달러 조달 난항(FT 12/1), GPT 사이버 모델 영국 테스트 5시간 돌파(Guardian 12/1)
- Google 계정 차단 관련 Musk "four-alarm fire"(Benzinga 11/30), Sweeney 칭찬(MSN 11/30), Pichai "Antigravity 문제없다, 멈추지 마라"(TOI 12/1), Gemini 광고(TBIJ 12/1)
- Meta Muse Charm(CNBC 403), Wang 리만 반응(Moneycontrol 403), "Zuckerberg joins AI doomsday talk"(BeInCrypto 11/28)
- Perplexity Time Machine(11/26~27), Mozilla–Mistral(11/27), Inkling 2 Small(11/25)
- Jassy "fewer people doing today's work… rewrite almost all code for agents"(Dealroom 11/30, 원 발언 시점 미확인), "Amazon's AI business 440x faster than early AWS"(Crypto Briefing 11/28)
- New Mexico 소송에 SpaceX 포함 여부(MLQ 12/1)
