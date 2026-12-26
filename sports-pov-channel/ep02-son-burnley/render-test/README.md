# H컷 렌더 테스트 (생성형 AI·크레딧 없이 코드로 제작)

피니시 순간(칩슛)을 선수 1인칭으로 재현한다. 실존 선수의 얼굴·이름·등번호·엠블럼·스폰서는 넣지 않는다.

| 단계 | 파일 | 역할 |
|---|---|---|
| 피부·옷감 디테일 | `detail.cpp` (C++) | 모공, 피부결, 핏줄, 저지 짜임을 4K 맵으로 계산 |
| 손·장갑·무릎·축구화 | `limbs.cpp` (C++), `parts4.py`, `sockfix.py` | 관절 주름, 손톱, 힘줄, 라텍스 손바닥, 봉제선, 스트랩, 슬개골, 다리털, 스터드, 끈, 흙·잔디 얼룩 |
| 의류 물리 | `cloth.cpp` (C++) | 신축, 주름, 몸 충돌, 바람, 자기 충돌 |
| 인체 | `human2.py`, `human3.py`, `kits.py` | 체형, 의류 패턴, 머리카락, 축구화, 피부 재질 |
| 동작 | `people3.py hero\|gk` | 46프레임 동작과 의류 시뮬레이션 저장 |
| 장면 렌더 | `scene2.py` | 경기장, 잔디, 관중, 조명, 1인칭 카메라 (Blender Cycles 광선 추적) |
| 중계 질감 | `post/` (Three.js, GLSL) | 렌즈, 번짐, 색 보정, 방송 윤곽 강조, 노이즈 |
| 비교용 | `threejs-compare/` (Three.js) | 같은 인물의 실시간 렌더 |

실행 순서: `g++ -O3 -march=native -ffast-math -fopenmp cloth.cpp -o cloth` / `g++ -O3 -march=native -fopenmp detail.cpp -o detail` / `g++ -O3 -march=native -fopenmp limbs.cpp -o limbs` → `people3.py hero`, `people3.py gk` → `FR=0,1,...,46 Q=.667 S=20 OUT=v2 python3 scene2.py` → `FR=12,...,33 Q=.667 S=20 OUT=vh python3 scene2h.py` (느린 장면용 중간 프레임) → `final.sh`

코드 안의 경로는 작업 폴더 기준으로 고정돼 있어 다른 곳에서 돌리려면 `HERE`, `D`, `B` 값을 바꿔야 한다.
`close.py <hero|gk> <프레임> <boot|hand|glove|knee2>`로 부위별 확대 점검을 한다.

축구화와 장갑은 직접 만든 무브랜드 디자인이다. MakeHuman 신발 텍스처에는 실제 브랜드 로고가 들어 있어 쓰지 않는다.
자료: MakeHuman 기본 인체·피부·눈썹(CC0), Poly Haven 축구공(CC0). 용량 때문에 저장소에는 넣지 않았다.

결과물은 `ep01-hcut.mp4`(파일명은 순서 변경 전 이름)이다(4.3초, 1080×1920, 24fps. 720×1280으로 렌더링해 확대). CPU 4코어에서 프레임당 약 48초가 걸린다.
