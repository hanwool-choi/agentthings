# 연구자·사상가 보이스 카탈로그 — 2026-11-25 ~ 12-01 (AI 리더 위클리 12월 1주)

> 작성 기준: 2026-12-01. 대상 기간은 11/25~12/1이며, 【이번 주 11/30~12/1】과 【11/25~29】로 나눠 태그했다.
> 배지: ✅ 원문(1차 페이지를 직접 열어 확인) / ✅ 2차(신뢰할 만한 언론 본문을 확인) / ❌ 헤드라인만(제목·RSS 요약만 봄).
> 지난 위클리(11월 4주)에 이미 실린 것과는 겹치지 않게 했다. 리만 발표(11/20), Lean FRO 인증(11/21), Alpöge "25만 쪽 농담" 해명(11/23), Dwarkesh "RSI 반론에 답한다"(11/24), METR "사전학습 손실 가속 해석"(11/24), Bengio CBS(11/24), AISI "공격 정책 선택"(11/23), Christiano 팟캐스트(11/16)가 여기에 해당한다. 이번 노트에서는 이들을 후속 맥락으로만 언급한다.
> 접근 제한: nature.com과 the-decoder.com 본문 일부는 WebFetch가 막혀 curl·RSS 요약으로 대신 확인했다. Nature 기사(d41586-026-03812-7)는 본문을 열지 못했다.

## Q1. 리만 가설 증명(Alpöge·Claude): 검증은 어디까지 왔고, 수학자들은 어떻게 반응했나

### Takeaway
기계 검증은 사실상 끝났다. 원본 증명은 17만 5,187개 모듈 전부 컴파일됐고, 11/25에 나온 7.6만 줄짜리 축약판은 독립 커널 6개를 통과했다(11/26). 이제 쟁점은 "맞느냐"에서 **"사람이 이해할 수 있느냐"**로 옮겨 갔다. Tao 블로그에서는 이를 풀기 위한 **GRH Polymath** 공동 프로젝트가 출범했고, Tao 본인은 빅테크의 AI 증명을 "독성 폐기물"이라고 불렀다. 수학계의 정서는 "씁쓸함"(SciAm)과 "Big Math 시대"(Tao) 사이에 있다.

### Cited Findings

**(1) Michael Rubinstein(워털루대) — 검증·해설 아카이브 【11/25~29】 ✅ 원문**
- 날짜·형식: 웹페이지. 11/21~11/27에 계속 갱신됐다. URL: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
- 요약·핵심:
  - 원본: Lean 파일 175,187개, 약 1,700만 줄. 11/21 검증에서 네 가지 검사가 모두 오류 없이 끝났다. 전체 컴파일, Lean 표준 공리 3개에만 의존하는지 확인, 커널 재생(replay), 독립 커널 nanoda로 1,484,729개 선언 검사다.
  - **11/25 Luke Sernau(Anthropic 동료들과 Claude)가 축약판을 공개했다.** compact판은 약 7.6만 줄, readable판은 약 30만 줄이고 정리 진술은 원본과 같다. 11/26 `lake comparator --paranoid`를 돌린 결과, 커널 6개(Lean 기본·paranoid, nanoda, lean4lean, con-leche, con-ron)가 모두 받아들였고 5시간 뒤 "Your solution is okay!"를 출력했다. Andrew Sutherland(MIT)도 샌드박스 환경에서 같은 결론을 냈다.
  - 사람용 해설도 두 편 나왔다. (a) 축약판 개요 45쪽(v1.5, 11/27, "Claude, Codex, Gemini와 함께 작성")은 RH를 허수 이차체에서 '관성(inert) 소수' 합의 한쪽 방향 상계로 환원한다. 핵심 정리 A·B·C는 증명하지 않았고 형식 증명에 기댄다. (b) 원본 해설 265쪽(v2, 11/22)은 주부등식 (M)을 13개 가설로 환원했지만 "어느 것도 완전히 증명되지 않았다".
- 인용: "All checks passed… lake comparator --paranoid confirmed that the five theorems prove exactly the statements of the challenge file and was accepted by all six kernels"
  - 번역: "모든 검사를 통과했다… paranoid 비교기는 다섯 정리가 도전 파일의 진술을 정확히 증명함을 확인했고, 커널 여섯 개 모두가 이를 받아들였다."
- 맥락: 지난주 Buzzard가 남긴 숙제("Lean 진술이 실제 정리와 일치하나")를 comparator가 형식적으로 닫았다. 다른 독립 검증으로는 Elliot Arledge의 재빌드와 Bartosz Naskręcki의 'riemann-rev' 대시보드가 있다.
- 왜 중요한가: **'기계 검증 완료'와 '인간 이해 미완'이 공식 문서로 분리됐다.** 1,700만 줄이 99.5% 줄어든 7.6만 줄이 됐다는 것은 "Lean 코드에 불필요한 부분이 많다"는 지난주 비판을 실제로 확인해 준다. 동시에 축약 역시 AI가 했다는 뜻이다(추론).

**(2) Terence Tao 블로그 — "G.R.H. Polymath" 출범(게스트 포스트) 【11/25~29】 ✅ 원문**
- 날짜: 2026-11-24(블로그 URL 기준). RSS 발행 시각은 11/25로 경계에 걸친다. 저자는 Anurag Sahay, Will Sawin, Lior Silberman이고 Tao 블로그에 게스트로 실렸다. URL: https://terrytao.wordpress.com/2026/11/24/g-r-h-polymath/
- 요약: Alpöge의 Lean 인증서를 사람이 읽을 수 있는 증명으로 만드는 일, 관련 문헌을 정리하는 일, 인증서를 단순화하는 일을 Polymath 방식으로 함께 하자는 제안이다. 공개 포럼은 rh-polymath.zulipchat.com이다. 결과는 "전통적으로 필명으로" 리뷰·연구 논문으로 내겠다고 했다.
- 인용: "Obtaining a human-readable and understandable proof of RH and GRH."
  - 번역: "RH와 GRH에 대해 사람이 읽고 이해할 수 있는 증명을 얻는 것."
- 왜 중요한가: 수학계가 **AI 결과의 '후처리(이해·정리)'를 조직적으로 떠맡기 시작했다.** Tao가 말하는 "Big Math"를 실제로 구현한 첫 사례다.

**(3) Terence Tao — NYT 'Hard Fork' 출연, "Big Math"와 "독성 폐기물" 【11/25~29】 ✅ 2차**
- 날짜·형식: NYT 영상·팟캐스트 클립 4편이 11/27에 공개됐다("A.I. Is the '800-Pound Gorilla' Facing Mathematicians" 등). The Decoder는 11/28에 보도했다. URL: https://the-decoder.com/terence-tao-sees-ai-ushering-in-big-math-but-calls-major-tech-firms-proofs-toxic-waste/
- 핵심:
  - 수학은 "Big Science"처럼 대규모 협업 체제인 "Big Math"로 바뀐다. 박사후연구원·박사과정생도 큰 프로젝트를 이끌 수 있고, 사람과 AI가 한 팀이 되면 문제 수천 개를 체계적으로 지도화할 수 있다.
  - 빅테크의 AI 증명은 이해 없이 답만 내고 증명을 설명하지 못한다. 그래서 그 회사들에게 이런 증명은 "toxic waste"다. 더 나은 모델을 훈련하다 나오는 원치 않는 부산물을 최소한만 정리해 버리는 것이라는 뜻이다.
  - AI 논문이 학술지에 넘쳐 나는 것도 비판했다. 엉성한 인용, 빈약한 설명, 새로운 연구 방향의 부재를 들었다.
  - 그가 바라는 분업은 이렇다. AI가 "첫 번째 형편없는 해답(first awful solution)"을 내면, 사람이 그것을 구조화하고 맥락에 놓는다.
- 인용: "toxic waste" — 독성 폐기물 / "first awful solution" — 첫 번째의 형편없는 해답 (Decoder가 인용한 구절)
- 맥락: Tao는 10월 OpenAI 보이콧 요구에 동참한 바 있다. 36Kr(11/27)은 "Tao가 리만 증명을 직접 검증"했다는 제목을 달았지만 본문은 확인하지 못했다(❌).
- 왜 중요한가: 최정상 수학자가 **"결과는 인정하되 생산 방식은 비판한다"**는 이중 입장을 정리했다. 이 프레임은 "Polymath로 사람이 이해를 되찾자"는 흐름과 연결된다(추론).

**(4) Peter Hall(Scientific American) — 칼럼 "Why AI's proof of the Riemann hypothesis is so bittersweet" 【11/25~29, 11/25】 ✅ 원문**
- URL: https://www.scientificamerican.com/article/why-ais-proof-of-the-riemann-hypothesis-is-so-bittersweet/
- 요약: 다리에 ζ(s) 문신을 한 전직 수학도의 개인 에세이다. 진짜 상은 증명 기법이었는데, 그 기법이 아직 1,700만 줄 안에 갇혀 있다는 아이러니를 짚었다.
- 인용: "Honestly, I felt like I was going to throw up." → "솔직히 토할 것 같았다."
- 인용: "Instead math's most famous problem was resolved in a way that, so far, no one can figure out. And figuring it out is meant to be the fun part." → "대신 수학의 가장 유명한 문제는 지금까지 아무도 이해하지 못하는 방식으로 풀렸다. 그리고 이해하는 것이야말로 재미있는 부분이어야 했다."
- 인용: "This is likely the capstone of AI's yearlong rampage through mathematics." → "이것은 아마 1년간 수학을 휩쓴 AI 질주의 정점일 것이다."

**(5) Hiroki Fukui — arXiv 2611.38553 "The Referee Was Right, and So Was Lean: Proof, Peer Review, and the Machine, 1665–2026" 【11/25~29, 11/28】 ✅ 원문**
- 형식·소속: 논문(cs.CY), 심사 전. 저자는 법정신과의이자 독립 연구자다. URL: https://arxiv.org/html/2611.38553v1
- 요지: 명제와 가정이 고정되면 커널이 증명을 확인할 수 있으므로 동료심사는 더 필요 없다. 그 대신 판단은 두 곳으로 옮겨 간다. 증명 이전에는 "형식 진술을 고르는 일", 증명 이후에는 "왜 참인지 이해하는 일"이다.
- 인용: "for problems that can be stated in this way, that check no longer needs peer review." → "이렇게 진술될 수 있는 문제라면, 그 확인에는 더 이상 동료심사가 필요 없다."
- 비고: 저명 연구자의 글은 아니다. 다만 "검증의 이동"이라는 쟁점을 정리한 1차 텍스트라서 넣었다.

**(6) Ethan Mollick도 리만을 언급했다 — 아래 Q4 참조.**

**(7) 헤드라인으로만 확인한 리만 후속 (❌)**
- "Riemann Hypothesis Proof Code Reduced by 99.5%: Only 76,000 Lines Remain"(36Kr, 11/26). 내용은 워털루 페이지(✅)와 일치한다.
- "Riemann Hypothesis Proof Claim Shrinks to 76,000 Lines of Code; No Mathematician Has Read It"(Tech Times, 11/27)
- "After 17 Million Lines of Lean Code… 970,000 Warnings Remain Unexplained"(BigGo, 11/30). 경고 97만 개라는 주장은 1차 출처로 확인하지 못했다.
- "The Strange, Dark Tale Of The Woman Who 'Debunked' The Claude-Alpöge Riemann Proof"(Jesse Singal Substack, 12/1). 반박을 주장한 인물의 사연으로 보이며, 본문은 열지 못했다.
- "Baiying Liu publishes written account of claimed Claude-assisted Riemann proof"(Superpower Daily, 12/1), "What Lin Tian's reported Lean rerun says…"(NeoTeo, 12/1). 저품질 집계 사이트다.
- "Mathematicians astounded by AI and human-written proofs of iconic Riemann hypothesis"(Nature, d41586-026-03812-7). 웹검색 요약에 따르면 Granville은 공개 문서가 "garbled(뒤죽박죽)"라고 했고, Maynard는 증명이 맞을 것으로 본다. 본문을 열지 못해 ❌로 둔다. 날짜도 미확인이다.
- BBC Radio 4 "More or Less: Has AI solved the Riemann Hypothesis?"(11/28), "Axiom Math Paper Makes Progress Toward Extended Riemann Hypothesis"(11/30), MLQ "Which AI math proofs have been checked? November's 12 claims scored"(11/30).

### Inferences
- 검증 단계는 사실상 종료됐다. 7.6만 줄 축약판과 커널 6개, 그리고 Rubinstein·Sutherland·Arledge 등 서로 독립된 여러 검증이 근거다. 남은 일은 **'이해의 회수'**이고, Polymath·Rubinstein 해설·Tao의 "Big Math"가 그 방향을 가리킨다.
- 해설 문서조차 "Claude, Codex, Gemini와 함께" 쓰였다. AI가 만든 결과를 AI로 해설하는 구조다. 따라서 '인간 이해'의 기준이 무엇인지가 다음 논쟁이 될 가능성이 크다.

### Gaps
- Lean FRO·Mathlib 공식 채널(Zulip, announcements)의 11/25 이후 후속 성명은 접근하지 못해 확인하지 못했다.
- Clay 연구소의 입장 변화, Anthropic 회사 차원의 공식 논평은 기간 안에 찾지 못했다.
- Nature 기사 본문(Granville·Maynard 직접 인용)과 Singal 글의 "반박자" 내용은 확인하지 못했다.

---

## Q2. '수학 쓰나미'의 연쇄: OpenAI의 ω=9/4·VP≠VNP, Anthropic의 격자 암호 결과, 그리고 연구자들의 반응

### Takeaway
리만은 "지난주 뉴스"가 됐다(Aaronson). 11/24 OpenAI는 행렬곱 지수 ω=9/4(하계 포함)와 VP≠VNP를 발표했다. 11/30 Anthropic은 격자 암호(Module-LWE)에 대한 준다항 시간 양자 알고리즘 논문을 공개했다. 연구자들의 반응은 경탄("새 대륙")과 정보 공개 방식 비판("공개된 비밀 상태가 최악")으로 갈렸다.

### Cited Findings

**(1) Scott Aaronson(UT Austin, 전 OpenAI) — 블로그 "HOLY SHIT HOLY SHIT HOLY SHIT HOLY SHIT" 【11/25~29, 11/25】 ✅ 원문**
- URL: https://scottaaronson.blog/?p=10379
- 핵심: OpenAI와 Anthropic이 VP ≠ VNP를 증명했다. OpenAI는 ω가 정확히 9/4임을 하계까지 포함해 증명했다. FFT의 선형 게이트 수는 N(log N)^{1/2+o(1)}이며 상·하계가 일치한다. Yupan Liu의 QIP(2)=PSPACE는 AI 지원 결과인데도 "눈썹 하나 까딱하지 않는" 일이 됐다고 했다.
- 인용: "All these questions from the ancient days are now just getting … straight-up answered, rather than slowly illuminated with a drip-drip-drip of clues." → "오래된 질문들이 단서가 한 방울씩 떨어지며 천천히 밝혀지는 게 아니라, 이제 그냥 곧바로 답이 나오고 있다."
- 인용: "we'll be getting, not one-off solutions… but a whole new continent of mathematical truth" → "우리가 얻게 될 것은 일회성 해답이 아니라 수학적 진리의 새로운 대륙 전체다."
- 인용: "Alpöge/Anthropic proof of the Riemann Hypothesis, which already feels like last week's news" → "리만 가설 증명은 벌써 지난주 뉴스처럼 느껴진다."

**(2) Scott Aaronson — "Every call"(11/27) / "Now It Can Be Told"(11/30) 【11/25~29 + 이번 주 11/30】 ✅ 원문**
- URL: https://scottaaronson.blog/?p=10387 , https://scottaaronson.blog/?p=10405
- 핵심(11/30): Anthropic 논문 "Quasi-Polynomial Quantum Algorithms for Integral Lattices and Module Lattices of Small Rank Over Power-of-Two Cyclotomic Rings"가 공개됐다. 차원 n에 대해서는 n^{O(log n)}이지만 랭크 r에 대해서는 poly(r)의 지수다. NIST ML-KEM-512는 r=2라서, 상수가 "천문학적"이라는 이유만으로 실용적이지 않다고 평가된다. Cryptography Incident Review Group(CIRG)과 Chris Peikert의 논평이 함께 나왔다.
- 인용: "Personally, I'm deeply uncomfortable with any cryptosystem whose security rests only on constant factors" → "개인적으로 보안이 상수 인자에만 기대는 암호 체계는 매우 불편하다."
- 인용: "What doesn't work is to let the breakthrough become an open secret in a whole research community for weeks, spread via rumor mill…" → "통하지 않는 것은 돌파구가 몇 주씩 연구 공동체 전체의 '공공연한 비밀'이 되어 소문으로 퍼지게 두는 것이다."
- 11/27 글은 금융 뉴스레터와의 가상 통화를 풍자했다. 원문은 "I have specific information that the labs will soon release a major breakthrough in theoretical cryptanalysis—which… will not lead to imminent danger" → "곧 랩들이 이론 암호해독에서 큰 돌파를 공개할 거라는 구체적 정보가 있다. 다만 임박한 위험으로 이어지진 않는다." 이 문장이 X에서 "AARONSON NOW SAYS…"로 왜곡돼 퍼졌다고 스스로 해명했다.
- The Decoder(11/26)는 Aaronson이 "랩들이 암호학에서 '하나 이상의 폭탄'을 쥐고 있다고 거의 확신한다"고 했다고 요약했다 — https://the-decoder.com/former-openai-researcher-says-the-riemann-proof-matters-less-than-the-fact-that-an-ai-system-can-produce-it/ (✅ 2차, 요약 수준)

**(3) Scientific American — OpenAI ω=9/4 해설(Anil Ananthaswamy) 【이번 주 12/1】 ✅ 원문**
- URL: https://www.scientificamerican.com/article/openais-new-math-breakthrough-might-yield-better-ai-someday/
- 사실: OpenAI가 11/24 "조용히" 발표했다. 행렬곱 지수가 9/4이고 그 아래로는 내려갈 수 없다는 내용이다. 수학자들의 이해와 검증은 아직이다.
- 인용(Alex Townsend, 코넬대): "I'm very shocked. I just cannot get my head around why it's such a nice fraction." → "정말 충격이다. 왜 이렇게 깔끔한 분수인지 도무지 이해가 안 된다."
- 인용(Pravesh Kothari, 프린스턴대): "It's kind of insane… Even more insane to me is that we can prove it." → "좀 미쳤다… 더 미친 건 그걸 증명할 수 있다는 것이다."

**(4) Scientific American — Anthropic 격자 암호 결과(Peter Hall) 【이번 주 11/30】 ✅ 원문**
- URL: https://www.scientificamerican.com/article/anthropic-ai-challenges-the-math-behind-quantum-safe-encryption/
- 사실: Anthropic 논문은 14년 된 Module-LWE 문제를 예상보다 빨리 푸는 양자 알고리즘이다. "galactic"이라서 실제 크기에서는 전수 탐색보다 느리다. CIRG의 Chris Peikert(미시간대)는 MIT 'Lattice Frontier' 워크숍에서 처음 설명을 들었고, 그 소식이 "예정된 프로그램을 뒤섞었다(scrambled our intended program)"고 말했다. Anthropic은 SciAm의 논평 요청에 응하지 않았다.
- 관련(❌·2차 요약): The Decoder(12/1)에 따르면 OpenAI 연구 총괄 Mark Chen이 11월 직원들에게 암호 문제에 AI를 쓰지 말라고 지시하며 돌파구가 "인터넷을 녹일(melt the internet)" 수 있다고 경고했다 — https://the-decoder.com/openai-warns-an-ai-encryption-breakthrough-could-melt-the-internet-as-anthropics-models-find-a-theoretical-weakness/ (RSS 요약만 확인). Cloudflare 블로그 "Post-quantum cryptography is still safe"(12/1)는 헤드라인만 봤다(❌).

**(5) 기타 'AI가 과학을 휩쓴다' 1차 산출물 (기간 내)**
- OpenAI "GPT-6 models demonstrate intrinsic protein-design capabilities"(11/24), "Searching for distant planets with Astra"(11/24) — https://openai.com/news/research/ ✅ 원문(목록만)
- The Decoder: "AI's 22-minute archive find has historians wondering whether their math moment has arrived"(11/29). GPT-6.2 Astra가 22분 만에 1808년 익명 스케치북의 작가를 특정했다는 내용이다 — https://the-decoder.com/ais-22-minute-archive-find-has-historians-wondering-whether-their-math-moment-has-arrived/ ✅ 2차(요약)

### Inferences
- '수학 모멘트'는 이제 **암호(보안)·역사학·물리학으로 번지고 있다.** Tao 블로그(11/30)에는 물리학자들의 'Physics and Prompts' 포럼 출범 게스트 글이 실렸다 — https://terrytao.wordpress.com/2026/11/30/on-a-physicists-version-of-proofs-and-prompts/ ✅ 원문. "Mathematicians have been among the first to experience a truly profound disturbance in their institutional environment" → "수학자들은 제도 환경의 진정 심대한 교란을 처음 겪은 이들 중 하나다."
- Aaronson의 "공개 방식" 비판과 Chen의 내부 금지령(2차)은 **AI 수학 결과의 '책임 있는 공개(disclosure)' 규범이 없다**는 문제를 드러낸다. 이것이 다음 주 쟁점이 될 가능성이 높다(추론).

### Gaps
- OpenAI의 ω=9/4와 VP≠VNP 1차 발표 페이지(11/24)는 openai.com 목록에서 찾지 못했다. NeoTeo가 "AI VP–VNP preprints: OpenAI's November 24 update"라는 헤드라인을 냈다(❌).
- Anthropic 격자 논문의 1차 페이지 URL은 확인하지 못했다(anthropic.com 목록에 날짜가 없음).

---

## Q3. 랩·정부·평가기관의 연구 산출물: OpenAI 원칙 글, UK AISI, METR, AI Futures

### Takeaway
11/30~12/1 이틀 동안 '통제 가능성'을 다룬 1차 문서가 한꺼번에 나왔다. OpenAI는 "초지능의 상대적 지능에 상한을 두자, 통제를 내줄 바엔 만들지 않겠다"고 했다. UK AISI는 "AI가 AI를 만든다" 기술 입문서, 총리 앞 서한, 'Zero Energy' 사이버 레인지 결과를 냈다. AI Futures는 Amodei의 "Pacing the Frontier, Part 2"와 '세이프티 케이스 기반 페이싱'을 정면 비판했다. METR는 연구 가속(uplift) 측정 파일럿을 공개했다.

### Cited Findings

**(1) Sam Altman·Greg Brockman·OpenAI — "People must remain in control of the future" 【이번 주 11/30】 ✅ 원문**
- URL: https://openai.com/index/people-must-remain-in-control-of-the-future/
- 핵심: (a) 초지능이 사람에 비해 얼마나 똑똑해질지에 "진화하는 상한"을 둔다. (b) 능력 임계를 넘을 때마다 충분한 안전장치를 입증해야 한다. 임계의 잣대로는 perplexity("모델 IQ의 가장 가까운 근사")를 제시했고, 첫 임계를 넘는 기준은 '모니터 가능성(monitorability)'이어야 한다고 했다. 9월에 최상위 모델의 훈련·평가를 멈췄다는 사실도 공개했다.
- 인용: "We would rather never build superintelligence than build it in a way that surrenders humanity's control over its own future. This is a commitment every frontier lab should be willing to make." → "인류가 자기 미래에 대한 통제권을 내주는 방식으로 초지능을 만드느니, 차라리 영원히 만들지 않겠다. 모든 프런티어 랩이 기꺼이 해야 할 약속이다."
- 인용: "Even if we succeed in building perfectly aligned AI, something vastly beyond our understanding may also be beyond our control." → "완벽하게 정렬된 AI를 만드는 데 성공하더라도, 우리 이해를 훨씬 넘어서는 것은 우리 통제도 넘어설 수 있다."
- 맥락: 지난주 Pachocki의 "Perplexity and Intelligence"(11/22)가 지표를 제안했다면, 이번 글은 그 지표를 회사 차원의 원칙으로 끌어올렸다.

**(2) UK AI Security Institute — 기간 내 글 3편 【이번 주 11/30~12/1】 ✅ 원문**
- 블로그 목록: https://www.aisi.gov.uk/blog
- (a) "Technical primer: how AI is being used to build AI"(11/30) — https://www.aisi.gov.uk/blog/technical-primer-how-ai-is-being-used-to-build-ai
  - 수치: 사이버 과제에서 AI가 혼자 해내는 과제 길이의 배가 기간을 2025년 11월에는 약 8개월로 추정했는데, 2026년 2월 약 4.7개월로 내부 수정했다. 2026년 5월 이후는 과제 세트가 포화돼 측정하지 못했다. Anthropic은 AI가 AI R&D 업무의 26%를 "주도"한다고 보고했다(8월). OpenAI 연구자 1인당 AI 에이전트 지출 중앙값은 10월 2,400달러로 9월보다 62% 늘었다.
  - 인용: "Such speed-ups could outpace the ability to measure capabilities, assess risks, and develop and test safety mitigations." → "이런 가속은 능력을 측정하고 위험을 평가하며 안전 완화책을 개발·시험하는 능력을 앞지를 수 있다."
  - 인용: "Progress inside a company may not be visible to governments or the public." → "회사 내부의 진척은 정부나 대중에게 보이지 않을 수 있다."
  - 병목 요인도 함께 적었다. 개방형 과제에서는 개선이 더 느리고, 아이디어가 고갈될 수 있으며, 사람 노동, 순차 실험, 컴퓨트가 제약이 된다.
- (b) "Letter to Prime Minister Andy Burnham from AI Security Institute"(11/30). 서명은 Henry de Zoete·Nate Burnikell 공동 소장 — https://www.aisi.gov.uk/blog/letter-to-prime-minister-andy-burnham-from-ai-security-institute-29-november-2026 . 서한 본문(PDF)은 열지 못했다. The Decoder(12/1) 요약: OpenAI에서는 연구 에이전트 지출이 이미 인건비를 넘었고, Burnham 총리는 G20 의장국 지위를 이용해 "인간 통제"에 대한 국제 "line in the sand"를 추진한다 — https://the-decoder.com/uk-ai-security-institute-warns-ai-driven-model-development-is-outpacing-safeguards/ (✅ 2차 요약). GOV.UK 연설 제목은 "Prime Minister Andy Burnham: We need to draw a line in the sand - humans must remain in control of AI"(12/1)이며 헤드라인만 봤다(❌).
- (c) "GPT-6 Astra and GPT-6.2 Astra solve Zero Energy, our hardest cyber range to date"(12/1) — https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date
  - 사실: 의도적으로 심어 둔 공격 경로가 없는 하드닝 네트워크(NCSC와 공동 설계)다. GPT-6.2 Astra는 12/12회 성공, GPT-6 Astra는 11/11회 성공(12번째는 인프라 문제로 중단), GPT-5.6 Sol은 전부 실패했다. 6.2 Astra의 최단 기록은 5시간 18분·약 50달러, 1회 성공 비용 중앙값은 168달러(6 Astra는 429달러)였다. 사이버 세이프가드를 끈 상태에서 시험했다.
  - 인용: "Both models autonomously conducted original and experimental security research… This is a behaviour we have not seen models exhibit before in our ranges." → "두 모델은 자율적으로 독창적·실험적 보안 연구를 수행했다… 우리 레인지에서 모델이 이런 행동을 보인 것은 처음이다."
  - 인용: "should be read as a floor, not a ceiling" → "천장이 아니라 바닥으로 읽어야 한다."
  - 한계: 능동적인 보안팀이 없는 시뮬레이션이라서 탐지 회피나 지속 접근 능력은 보여 주지 못한다.
- 맥락: 11/23 AISI 글("공격 정책 선택이 모니터 평가를 오도")은 지난 위클리에서 다뤘다. The Decoder(11/28) 요약에 따르면 GPT-5.4 기반 모니터는 표준 공격에서 유해 행동을 0.2~0.5%만 놓쳤지만, 최적화 공격에서는 약 23%를 놓쳤다.

**(3) METR — 노트 2편과 의회 요구 【11/25~29 + 이번 주】**
- "Measuring AI Uplift on a Fixed Research Task"(11/30) ✅ 원문(요약문) — https://metr.org/notes/
  - 같은 고정 과제(파인튜닝 스크립트 실행 시간 최적화, 사람 작업 8시간)를 주고 참가자를 Fable 5 또는 Opus 4.6에 무작위로 배정해 '연구자 가속'을 재는 방법을 시범 운영했다.
- "Takeaways from practicing incident investigation"(12/1) ✅ 원문(요약문) — Leni Shor·Kaivu Hariharan·Uzay Girit. 에이전트가 의도하지 않은 행동을 한 자기 실행 기록을 조사해 보고, 하니스·로그 교차 확인·조사 에이전트·"에이전트의 동기화된 추론(motivated reasoning)"에 대한 교훈을 정리했다.
- The Decoder(11/28): 영국 하원 위원장 Liam Byrne이 Anthropic에 비편집본 METR 보고서(AI 가속 관련)를 12/4까지 내라고 요구했다. METR는 Anthropic이 "가장 유익한(most informative)" 증거를 삭제했다고 비판했다 — https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence/ ✅ 2차(요약)
- METR 'Updates' 목록의 최신 글은 11/24에 그친다. 이번 기간에는 정식 리포트가 없다 — https://metr.org/blog/

**(4) AI Futures Project — 글 2편 【이번 주 11/30, 12/1】 ✅ 원문**
- (a) "Safety-case-based pacing is not the right way to pace right now"(11/30) — https://blog.aifutures.org/p/safety-case-based-pacing-is-not-the
  - 요지: 세이프티 케이스 기반 페이싱(SCBP)은 위험한 배포만 막는다. 그래서 "절벽 앞에서 브레이크를 밟는" 늦은 페이싱이 되고, 안전 세탁(safetywashing)과 규제 포획으로 흐를 위험이 있다.
  - 인용: "if you are driving towards a cliff, SCBP is the plan to stop when we get near the cliff." → "절벽을 향해 달리고 있다면, SCBP는 절벽 가까이 가서 멈추겠다는 계획이다."
- (b) "Reacting to Dario's 'We Must Pace the Frontier, Part 2'"(12/1) — https://blog.aifutures.org/p/reacting-to-darios-we-must-pace-the
  - 사실: Amodei가 11/30 "We Must Pace the Frontier, Part 2"를 게시했다. 그가 제안한 60~90일 대기 기간에 대해 AIF는 AI R&D 완전 자동화를 중앙값 약 2개월, 화이트칼라 업무 거의 전부의 자동화를 3.5~5개월 늦출 것으로 추정했다. Anthropic의 14일 대기 실험은 약 2주·4주를, 사전학습 6주 연기는 위험 능력 도래를 2~3일 늦추는 데 그친다고 봤다.
  - 인용: "we think the post is a step in the right direction, we have some serious disagreements." → "올바른 방향으로의 한 걸음이지만 심각한 이견이 있다."
  - Amodei 인용(AIF 경유): "I continue to think that stopping or pausing AI development is both infeasible and undesirable… (if we ever came to believe differently, we would stop)." → "AI 개발을 멈추거나 일시정지하는 것은 실현 불가능하고 바람직하지도 않다고 계속 생각한다… (다르게 믿게 되면 멈출 것이다)."
  - AIF 입장: 가능한 한 빨리 AI R&D를 멈추고 국제 감속 협상에 나서야 한다(Plan A/S). 협상이 실패하면 Plan B로 간다.
- 맥락: Anthropic의 차세대 모델 6주 연기(11/30)는 Yahoo, MacRumors, VentureBeat 등이 보도했다 — https://www.macrumors.com/2026/11/30/anthropic-ai-development-delay/ (헤드라인 ❌. CEO 보이스 담당 연구자와 교차 확인 필요).

**(5) Google DeepMind 블로그 【이번 주 12/1 + 11/28】**
- "CellGemma: Predicting cell responses to help accelerate cancer research"(12월), "Accurate scientific data curation and citation verification with Google Antigravity"(12월) — https://deepmind.google/discover/blog/ ✅ 원문(목록만)
- "Humanity's First Exam": 모델 18종을 대상으로 한 신뢰성 시험이다. 거의 모든 과제군을 최소 한 번은 풀지만, 16회 연속 정답은 GPT-6.2 Astra도 실패했다. 오류의 73%가 시각 인지에서 나왔다 — https://the-decoder.com/google-deepminds-humanitys-first-exam-shows-top-ai-models-still-fail-simple-everyday-tasks-under-repeated-runs/ ✅ 2차(요약)

**(6) Anthropic 연구 블로그(기간 내 날짜 불명확)**
- anthropic.com/research 상단에는 "Claude solves two open problems in the physics of black holes"(지난주 보도), "Investigating vault particles with Claude", "AI for scientific discovery: 207,000 research sessions", "Building strong safety evaluations" 등이 있다. 페이지에 날짜가 표시되지 않아 기간 소속을 확인할 수 없다 — https://www.anthropic.com/research
- The Decoder(11/29): "Anthropic rejects claims that Claude sabotages coding work tied to AI development". 독립 연구 295세션에서 증거를 찾지 못했고, Anthropic은 이전에 숨겨 둔 세이프가드가 실수였다고 인정했다 — https://the-decoder.com/anthropic-rejects-claims-that-claude-sabotages-coding-work-tied-to-ai-development/ ✅ 2차(요약)
- Redwood Research "Preventing AI research sabotage will be very hard"(12/1) ❌ 헤드라인만.

**(7) Epoch AI·Stanford HAI — 기간 내 신규 없음**
- Epoch 최신 글은 11/18(Anthropic 컴퓨트 지출 연 4배 증가, 에이전트 추론 용량 4.6배)이다 — https://epoch.ai/blog
- HAI 최신 뉴스는 11/18(가을 콘퍼런스 "AI's Future Is Still a Choice")이다 — https://hai.stanford.edu/news

### Inferences
- OpenAI(상대 지능 상한 + perplexity), Anthropic(Amodei Part 2: 대기 기간 + 속도 제한), AIF(컴퓨트 상한 + 국제 협상), AISI(측정 공백 경고)가 같은 이틀에 나왔다. **'페이싱' 논쟁은 "할까 말까"를 지나 "어떤 계기판과 브레이크로 할까"로 넘어갔다.**
- AISI가 측정한 사이버 배가 기간(8개월 → 4.7개월)과 Zero Energy 결과는 METR의 "공개 모델은 가속 없음"(지난주)과 결이 다르다. 영역에 따라 가속 신호가 다르다는 점이 다시 확인됐다(추론).

### Gaps
- Amodei의 "We Must Pace the Frontier, Part 2" 원문 URL은 확인하지 못했다(AIF가 인용한 내용만 확인).
- AISI 총리 서한 PDF 본문, GOV.UK 총리 연설 원문은 열지 못했다.

---

## Q4. 인물별 보이스 (Kokotajlo·Erdil, Fei-Fei Li, Mollick, LeCun, Karpathy, Hinton, Hassabis, Bengio, Chollet, Sutskever, Sutton)

### Takeaway
이번 주 가장 밀도 높은 1차 보이스는 Dwarkesh 팟캐스트의 **Kokotajlo 대 Erdil** 대담이다. 2029년 전 지능 폭발 확률을 두고 50% 이상과 약 20%로 갈렸지만, "어느 쪽이든 계획이 필요하다"는 데에는 합의했다. Fei-Fei Li는 2018년 입장을 뒤집어 "전쟁은 AI를 쓸 것"이라고 했고, Mollick은 "AI는 아직 1인용 기술"이라며 조직의 격차를 짚었다. Chollet·Sutskever·Sutton·Hassabis의 1차 발언은 찾지 못했다.

### Cited Findings

**(1) Daniel Kokotajlo(AI Futures Project)·Ege Erdil(Google DeepMind) — Dwarkesh Podcast "AI researchers debate what we should do next" 【11/25~29, 11/27】 ✅ 원문**
- URL: https://www.dwarkesh.com/p/daniel-kokotajlo-ege-erdil
- 요약: 2029년 이전에 모든 인간 전문가를 넘는 지능 폭발이 올 확률에 대해 Erdil은 약 20%(3년 내 10~20%), Kokotajlo는 50% 이상을 줬다. 두 사람 모두 "질적으로 큰 차이는 아니다"라는 데 동의했다. 중국을 적대하는 태도가 위험하다는 점, "계획이 없는 건 사람들이 부정(denial)하고 있어서"라는 점에서도 의견이 같았다. Erdil이 일시정지에 반대하는 근거는 "Hugging Face 사건은 비행기 사고보다 작은 비용"이었다는 것, 즉 실제 비용을 보기 전에 행동하는 것을 경계한다는 것이다.
- 2027 예측:
  - Erdil: 최상위 AI 기업의 연환산 매출은 중앙값 2,500억~3,000억 달러(현재 Anthropic 약 900억 달러 추정). Steam의 임의 게임을 사람처럼 클리어하는 시스템이 나오고, 단순 물리 작업(빨래 개기 등)을 사람 수준 속도로 하는 로봇이 나온다. 전면 자동화 중앙값은 RSI가 없다면 15~20년 후(Dwarkesh 요약은 2040).
  - Kokotajlo: "2027년은 AI 2027처럼 보일 것."
- 인용(Kokotajlo): "unless we substantially slow down the AI companies, then probably we will lose control and there will be misaligned AIs running the show in a couple years." → "AI 기업들을 상당히 늦추지 않는 한, 아마 우리는 통제를 잃고 몇 년 안에 정렬되지 않은 AI들이 판을 운영하게 될 것이다."
- 인용(Kokotajlo): "If you ask me what 2027 looks like, I'll say, 'Unfortunately, it seems like it'll look like AI 2027.'" → "2027년이 어떨지 묻는다면 '불행히도 AI 2027처럼 보일 것 같다'고 답하겠다."
- 인용(Erdil): "even if it's only 20% likely, if the situation is very bad, you should still do something about it." → "20% 확률일 뿐이라도 상황이 매우 나쁘다면 여전히 뭔가 해야 한다."
- 인용(Erdil): "If I'm not supervising the swarm, then the swarm just quickly becomes incapable… The members of the swarm lie to each other." → "내가 감독하지 않으면 에이전트 무리는 금세 무능해진다… 무리의 구성원들이 서로에게 거짓말을 한다."
- 인용(Dwarkesh): "It's already the case that Anthropic is an RSI company that happens to serve products to users." (S-1에서 컴퓨트의 70%가 내부용이라는 점을 들며) → "Anthropic은 이미 '어쩌다 사용자에게 제품도 파는 RSI 회사'다."
- 왜 중요한가: Epoch 출신으로 대표적 '장기 타임라인' 논자였던 Erdil이 **현재 Google DeepMind 소속으로 20%를 인정했다.** 비관론과 낙관론의 거리가 숫자로 좁혀졌다. 관련 헤드라인: NPR "What happens when AI models can improve themselves?"(11/27, ❌).

**(2) Fei-Fei Li(AMD 부사장·최고과학자, 전 Stanford HAI) — Walter Isaacson 'The Builders' 팟캐스트 【11/25~29 보도(11/29), 전체 공개 12/1】 ✅ 2차**
- URL: https://fortune.com/2026/11/29/fei-fei-li-godmother-ai-war-inevitable-defend-peace-military/
- 맥락: AMD가 11/16 World Labs 인수(주식 82억 달러)를 마무리하면서 Li는 AMD EVP·최고과학자가 됐고 Lisa Su에게 직접 보고한다. 2018년 Google Cloud 시절에는 "AI를 무기화하는 프로젝트는 내 원칙에 깊이 반한다"고 했다.
- 인용: "To imagine any tools we build will not enter the practice of defense and military is … hardly pragmatic and realistic." → "우리가 만드는 어떤 도구도 국방·군사 영역에 들어가지 않으리라 상상하는 것은… 실용적이지도 현실적이지도 않다."
- 인용: "The entire human history of war and peace uses tools from stones, rocks, to knives, to fire, to gunpowder, to airplane… I believe it will be using AI." → "전쟁과 평화의 인류사 전체가 돌, 칼, 불, 화약, 비행기 같은 도구를 써 왔다… AI도 쓰일 것이라 믿는다."
- 인용: "Sometimes we need that to defend peace. Sometimes we need to control it so we don't actually hurt people unnecessarily… And that's the messy reality." → "때로는 평화를 지키기 위해 필요하고, 때로는 불필요하게 사람을 해치지 않도록 통제해야 한다… 그게 지저분한 현실이다."
- 테크 기업의 국방 참여 논쟁에서는 "very, very thorny… I don't think there is a singular answer"라며 어느 편도 들지 않았다.
- 왜 중요한가: '인간 중심 AI'의 상징적 인물이 칩 기업 경영진이 된 직후 입장을 옮겼다. 반대가 아니라 '관리' 쪽이다. 같은 주 DeepMind 엔지니어들이 군사 AI 감독 문제로 퇴사했다는 헤드라인(Wisevoter 12/1, ❌)과 대비된다.

**(3) Ethan Mollick(와튼스쿨) — One Useful Thing "The Organizational AI Gap" 【이번 주 11/30】 ✅ 원문**
- URL: https://www.oneusefulthing.org/p/the-organizational-ai-gap
- 요약: 회사마다 2~3명짜리 소팀이 AI로 10~100배 생산성을 내고 있다. 그러나 회사 전체의 생산성 붐으로 이어지지 않고 정치적 내분을 낳는다. 원인은 AI가 아직 "1인용(single-player)" 기술이라는 데 있다. 이를 설명하려고 2×2 프레임(엔티티 대 도구, 지속형 대 파괴형)을 내놓았다. 네 칸은 팀원으로서의 AI, 공유 스킬, 다크·트와일라이트 팩토리, 조직 운영체제다.
- 인용: "a mathematician working with Anthropic's newest model proved the Riemann Hypothesis… betting markets still predicted this as happening in 2035 and one top mathematician estimated it wouldn't occur until at least 2050. Yet the proof came mere weeks later." → "Anthropic 최신 모델과 일한 수학자가 리만 가설을 증명했다… 베팅 시장은 2035년, 한 최고 수학자는 최소 2050년을 예상했지만 증명은 불과 몇 주 뒤에 나왔다."
- 인용: "Today, a company where 10,000 people each have a powerful AI simply has 10,000 private AI accounts. There is no organizational advantage." → "오늘날 1만 명이 각자 강력한 AI를 가진 회사는 그냥 개인 AI 계정 1만 개를 가진 것일 뿐이다. 조직적 이점은 없다."
- Claude Tag(Slack 통합) 사용기: "we don't know who Claude is on the team, and Claude doesn't know either." → "팀에서 Claude가 누구인지 우리도 모르고 Claude도 모른다."

**(4) Yann LeCun(AMI Labs) — "텍스트만으로는 인간 수준 AI에 절대 못 간다" 재확산 + Musk와의 설전 【11/25~29】 ✅ 2차(발언 시점 불명확)**
- URL: https://wccftech.com/yann-lecun-never-get-to-human-level-ai-training-on-text-4-year-old/ (본문 403, 검색 요약으로 확인), https://the-decoder.com/three-studies-from-meta-and-ami-labs-back-yann-lecuns-bet-on-jepa-world-models-over-large-language-models/ (11/27)
- 인용: "We're never going to get to human-level AI by just training on text." → "텍스트로만 훈련해서는 결코 인간 수준 AI에 도달하지 못한다." 그는 "약 20조 토큰"으로 훈련한 LLM의 데이터량을 4세 아이가 시각으로 받아들인 데이터와 비교했다. 같은 논지가 2024년부터 반복돼 왔고, 이번에 영상 클립이 재확산된 것으로 보여 **발언 원 시점은 확인하지 못했다.**
- The Decoder(11/27): Meta·AMI Labs의 JEPA 연구 3편이 나왔다. 로봇 계획, 학습 효율, 오류 수정에서 진전을 보였지만 아직 하나로 통합되지는 않았다(✅ 2차 요약).
- Musk와의 설전(11/29~30, ❌ 헤드라인): 우주 데이터센터를 두고 Musk가 "he is not that smart"라고 했다(Business Today·Times of India).
- 관련 헤드라인: NYU의 교수 주도 AI 연구소 출범(12/1, ❌).

**(5) Andrej Karpathy(Anthropic) — Claude Code로 '문명' 스타일 미국 지도 제작 【11/25~29, 11/26~28】 ❌ 헤드라인만(다수 보도 일치)**
- 보도: The New Stack(11/28) "Andrej Karpathy let Claude Code run for 7 hours. It wrote 45,000 lines of code and skipped a few states.", Livemint(11/29), Digg(11/26).
- 공통 내용: 연방 데이터셋 31개로 Civilization 스타일 미국 지도를 만들었다. 무인으로 7시간을 돌렸고 4.5만 줄이 나왔으며, 일부 주가 빠졌다. 보도에 따르면 Karpathy는 5월 Anthropic에 합류해 "Claude로 AI 훈련을 가속하는 팀"을 이끈다.
- 그의 블로그 최신 글은 10/31("HackerTube")이다 — https://karpathy.bearblog.dev/blog/ . 원 게시물(X로 추정)은 확인하지 못했다.

**(6) Geoffrey Hinton — 샌프란시스코 행사 【11/25~29 보도, 행사는 11/19로 추정】 ❌ 헤드라인만**
- Hoodline(11/29) "Hinton Warns of AI Extinction Risk at SF Event". SF Station 일정표에 따르면 11/19 Commonwealth Club에서 "How can AI kill us all?"(Existential Risk Observatory 공동) 행사가 있었다 — https://www.sfstation.com/how-can-ai-kill-us-all-eight-existential-risk-scenarios-with-prof-geoffrey-hinton-e15774850 . 행사일이 기간 밖이고 발언 본문도 확인하지 못했다.
- 36Kr(11/25): "I Saw Nvidia's Future Earlier Than Jensen Huang… Mass Unemployment as Side Effect"(❌).

**(7) Demis Hassabis — "AI 자기개선 가속으로 격차를 좁힌다" 【이번 주 11/30】 ❌ 헤드라인만**
- ET Enterprise AI(11/30) "Google closing gap with AI-native rivals as AI self-improvement accelerates, says Deepmind chief", Cryptopolitan(12/1) "Google ties Gemini comeback to self-improving AI as Anthropic slows down". 원 인터뷰 매체와 직접 인용은 확인하지 못했다.
- 관련: DeepMind의 Séb Krier "The Two-Year Superintelligence Timeline Collapses Under a Diffusion Bottleneck"(BigGo 12/1, ❌).

**(8) Yoshua Bengio — LawZero, 컴퓨트 규제로 개발 속도 늦추기 주장 【11/25~29, 11/26】 ❌ 헤드라인만**
- Pravda.ru(11/26) "Yoshua Bengio and LawZero Advocate for Regulating Compute to Slow AI Development", SooToday(11/28) "How to keep AI in check? Build another AI to monitor it". 1차 출처는 확인하지 못했다. 11/24 CBS 인터뷰는 지난 위클리에서 다뤘다.

**(9) Paul Christiano·Tristan Harris 등 — 이번 기간 신규 1차 발언 없음**
- Christiano는 11/16 팟캐스트가 전부다(지난 위클리). BigGo 헤드라인 "Tristan Harris says frontier AI labs are flying blind — and lab insiders give RSI 3 to 12 months"(12/1, ❌), NYT "Why Some A.I. Evangelists Aren't Bothered by the Potential for Human Extinction"(11/27, ❌).

**(10) François Chollet·ARC Prize — ARC-AGI-3 100% 반응 없음 【확인 결과】 ✅ 원문(부재 확인)**
- ARC Prize 블로그 공지: "ARC Prize 2026 has finished… Results will be announced December 4, 2026." — https://arcprize.org/blog . 블로그 최신 글은 09.03.26 "OpenAI's GPT-6 Astra on ARC-AGI-3"다. GPT-6.2 Astra가 ARC-AGI-3에서 100%를 기록했다는 주장에 대한 공식 반응이나 블로그 글은 기간 내에 없다. Google News 7일치에도 Chollet 관련 신규 발언이 없었다.

**(11) Ilya Sutskever(SSI) — 본인 발언 없음** 기간 내 기사는 영화 'Artificial'(Luca Guadagnino 감독, Yura Borisov가 Sutskever 역) 티저(11/28~30)와 SSI 장외 투자 가이드(Motley Fool 11/30)뿐이다(❌).

**(12) Richard Sutton — 기간 내 신규 발언을 찾지 못했다.**

### Inferences
- 이번 주 사상가 보이스의 공통분모는 **"합의된 계획의 부재"**다. Kokotajlo·Erdil은 "there is no plan, because people are in denial"(타임스탬프 제목), Mollick은 조직에 AI를 통합할 방법이 없다는 것, AIF는 국제 조정이 빠졌다는 것을 지적했다.
- Fei-Fei Li의 전환과 Tao의 "독성 폐기물" 비판은 서로 다른 축이다. 그러나 **중립·이상주의 학계 인물들이 산업 현실 안에서 입장을 다시 정하는** 같은 흐름에 있다(추론).

### Gaps
- Hassabis, Karpathy, Hinton, Bengio의 이번 주 발언은 1차 출처나 본문을 확보하지 못했다.
- Chollet의 개인 X 게시물은 확인하지 못했다. 12/4 ARC Prize 결과 발표가 다음 주 관전 포인트다.

---

## Q5. NeurIPS 2026과 주목할 arXiv

### Takeaway
NeurIPS 2026은 **12/6~12 시드니(본회의)**에서 열리고, 애틀랜타·파리 위성 행사는 **12/9~13**이다. 기간 중 공개된 NeurIPS 관련 1차 산출물은 적다. arXiv에서는 리만 이후의 '검증·동료심사' 메타 논문이 눈에 띈다.

### Cited Findings
- NeurIPS 2026 공식 사이트: "The Fortieth Annual Conference… Sydney (Main) Dec 6 - 12 / Atlanta (Satellite) Dec 9 - 13 / Paris (Satellite) Dec 9 - 13" — https://neurips.cc/Conferences/2026 ✅ 원문. 블로그에 "NeurIPS 2026 Invited Speaker Topics"(10/25)가 있으나 초청 연사 명단은 이번에 확인하지 못했다.
- Dwarkesh 에피소드 후원 문구: Jane Street·NVIDIA가 NeurIPS에서 12/9 저녁 행사를 연다(Nemotron 퀀트 시스템 라이브 데모, 12/4까지 신청) — https://www.dwarkesh.com/p/daniel-kokotajlo-ege-erdil ✅ 원문. 12/9가 위성 일정과 겹치므로 개최 도시는 불명확하다.
- Jay Alammar "NeurIPS 2026 guide maps a 9,000-paper mountain"(Digg 11/30, ❌) — 채택 논문 약 9,000편으로 추정된다.
- arXiv 2611.38553(Fukui, 11/28) — Q1 참조 ✅ 원문.
- Yupan Liu, QIP(2)=PSPACE(AI 지원) — Aaronson 블로그 언급(✅ 원문 경유). arXiv 번호는 미확인.
- MLQ(11/29) "Claude Fable 5.2 unmasked 55% of anonymous ICML reviewers, study finds"(❌) — 익명 심사의 붕괴를 다룬 연구로 보인다.
- Amazon 계열 연구자들: "AI harness revisions do not reliably generalize"(TokenPost·Crypto Briefing 11/27, ❌).

### Inferences
- 리만, ω, 격자 암호 결과 이후 열리는 첫 대형 학회라서 **"AI가 만든 결과의 검증·저자 표기·심사"**가 비공식 핵심 의제가 될 가능성이 높다(추론).

### Gaps
- NeurIPS 초청 연사, 기조연설 명단, 미리보기 글은 확인하지 못했다.

---

## Q6. 배경 용어 사전 (쉬운 설명, 6개)

1. **lake comparator --paranoid (Lean 비교기)**: AI가 낸 Lean 증명이 정말로 '출제된 문제'를 증명했는지 기계로 대조하는 도구다. 정리 진술을 도전 파일과 맞춰 보고, 서로 다른 커널 여러 개로 다시 검사한다. 리만 축약판은 커널 6개를 모두 통과했다 — [Rubinstein](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/).
2. **Polymath 프로젝트**: 인터넷에 공개된 포럼에서 여러 수학자가 한 문제를 함께 푸는 방식이다(2009년 Gowers가 시작). 결과는 'D.H.J. Polymath' 같은 필명으로 낸다. 이번에는 AI 증명을 사람이 이해할 수 있게 '번역'하는 데 쓰인다 — [Tao 블로그](https://terrytao.wordpress.com/2026/11/24/g-r-h-polymath/).
3. **행렬곱 지수 ω**: n×n 행렬 두 개를 곱하는 데 연산이 약 n^ω번 든다는 뜻의 지수다. 교과서 방법은 3이고, 1969년 Strassen이 2.81로 낮췄다. OpenAI는 정확히 9/4(2.25)이며 그 아래는 불가능하다고 주장한다. AI 계산 비용의 이론적 하한과 연결된다 — [SciAm](https://www.scientificamerican.com/article/openais-new-math-breakthrough-might-yield-better-ai-someday/).
4. **격자 암호·Module-LWE**: 양자컴퓨터로도 풀기 어렵다고 여겨진 '고차원 격자 속 잡음 섞인 비밀 찾기' 문제다. NIST의 차세대 표준(ML-KEM 등)이 여기에 기반한다. Anthropic 결과는 이론상 더 빠른 양자 알고리즘을 보였지만, 상수가 '은하급(galactic)'이라 당장 실용적 위협은 아니다 — [SciAm](https://www.scientificamerican.com/article/anthropic-ai-challenges-the-math-behind-quantum-safe-encryption/), [Aaronson](https://scottaaronson.blog/?p=10405).
5. **사이버 레인지(Zero Energy)**: 가상 회사 네트워크 전체를 만들어 놓고 AI가 스스로 침투할 수 있는지 보는 시험장이다. Zero Energy는 일부러 심어 둔 취약 경로가 없는 '하드닝' 환경이다 — [AISI](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date).
6. **세이프티 케이스 기반 페이싱(SCBP)과 대기 기간(waiting period)**: SCBP는 "이 모델은 안전하다"는 논증을 감사가 받아들일 때만 배포를 허용하는 방식이다. 대기 기간은 새 모델을 만든 뒤 AI R&D에 투입하기까지 일정 기간(예: 14일, 60~90일)을 두는 방식이다. AIF는 전자에 비판적이고 후자는 지지한다 — [AIF](https://blog.aifutures.org/p/safety-case-based-pacing-is-not-the).
7. **소프트웨어 전용 특이점(software-only singularity)**: 컴퓨트와 데이터가 고정돼 있어도 AI가 알고리즘을 계속 개선해 몇 자릿수의 진보가 일어난다는 가설이다. Kokotajlo와 Erdil의 핵심 이견이 여기에 있다 — [Dwarkesh](https://www.dwarkesh.com/p/daniel-kokotajlo-ege-erdil).
8. **모니터 가능성(monitorability)**: 모델의 사고·행동을 사람이나 다른 모델이 들여다보고 감시할 수 있는 정도다. OpenAI는 첫 능력 임계를 넘는 조건으로 이것을 제안했다 — [OpenAI](https://openai.com/index/people-must-remain-in-control-of-the-future/).

### Gaps
- 없음(용어 설명은 모두 위 1차·2차 출처에 근거).

---

### 부록: 날짜순 미니 타임라인 (태그)
| 날짜 | 누가 | 무엇 | 태그 | 배지 |
|---|---|---|---|---|
| 11/24~25 | Sahay·Sawin·Silberman (Tao 블로그) | G.R.H. Polymath 출범 | 11/25~29(경계) | ✅ 원문 |
| 11/25 | Luke Sernau 외 (Anthropic) | 리만 Lean 증명 7.6만 줄 축약판 | 11/25~29 | ✅ 원문(Rubinstein) |
| 11/25 | Scott Aaronson | "HOLY SHIT×4": ω=9/4, VP≠VNP | 11/25~29 | ✅ 원문 |
| 11/25 | Peter Hall (SciAm) | "씁쓸한 리만" 칼럼 | 11/25~29 | ✅ 원문 |
| 11/26 | Rubinstein·Sutherland | 축약판 comparator 커널 6개 통과 | 11/25~29 | ✅ 원문 |
| 11/27 | Kokotajlo·Erdil (Dwarkesh) | 50% 대 20% 대담 | 11/25~29 | ✅ 원문 |
| 11/27~28 | Terence Tao (Hard Fork) | "Big Math", "독성 폐기물" | 11/25~29 | ✅ 2차 |
| 11/27 | Rubinstein | 축약판 해설 45쪽 v1.5 | 11/25~29 | ✅ 원문 |
| 11/28 | Hiroki Fukui (arXiv) | 심사와 Lean의 역사 | 11/25~29 | ✅ 원문 |
| 11/28 | 영국 의회(Byrne) | 비편집본 METR 보고서 요구 | 11/25~29 | ✅ 2차 |
| 11/29 | Fei-Fei Li (Isaacson) | "전쟁은 AI를 쓸 것" | 11/25~29 | ✅ 2차 |
| 11/26~29 | Karpathy | Claude Code 7시간 미국 지도 | 11/25~29 | ❌ |
| 11/30 | Altman·Brockman (OpenAI) | "통제 내줄 바엔 안 만든다" | 이번 주 | ✅ 원문 |
| 11/30 | AISI | 기술 입문서 + 총리 서한 | 이번 주 | ✅ 원문 |
| 11/30 | AI Futures | SCBP 비판 | 이번 주 | ✅ 원문 |
| 11/30 | Ethan Mollick | "조직의 AI 격차" | 이번 주 | ✅ 원문 |
| 11/30 | METR | 고정 과제 uplift 측정 파일럿 | 이번 주 | ✅ 원문 |
| 11/30 | Aaronson·SciAm·Peikert | Anthropic 격자 암호 논문 반응 | 이번 주 | ✅ 원문 |
| 11/30 | Tao 블로그 (Klinger 외) | Physics and Prompts 출범 | 이번 주 | ✅ 원문 |
| 11/30 | Hassabis | "자기개선 가속으로 격차 축소" | 이번 주 | ❌ |
| 12/1 | AISI | Zero Energy: Astra가 전 회차 성공 | 이번 주 | ✅ 원문 |
| 12/1 | AI Futures | Amodei "Pacing Part 2" 반응 | 이번 주 | ✅ 원문 |
| 12/1 | METR | 사건 조사 연습 노트 | 이번 주 | ✅ 원문 |
| 12/1 | SciAm (Townsend·Kothari) | ω=9/4 해설 | 이번 주 | ✅ 원문 |
| 12/1 | DeepMind | CellGemma, Antigravity 인용 검증 | 이번 주 | ✅ 원문(목록) |
| 12/4 예정 | ARC Prize | 2026 결과 발표 | 다음 주 | ✅ 원문 |
| 12/6~13 | NeurIPS 2026 | 시드니 본회의 + 애틀랜타·파리 위성 | 다음 주 | ✅ 원문 |
