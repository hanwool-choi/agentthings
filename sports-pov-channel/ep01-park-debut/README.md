# 1편 렌더 코드

생성형 AI와 크레딧 없이 코드로 만든 16초 영상(`episode.mp4`, 1080×1920, 24fps)의 전체 소스. 실존 인물의 얼굴·이름·등번호, 구단 문장, 스폰서는 넣지 않는다.

| 파일 (`code/`) | 역할 |
|---|---|
| `act.py` | 8명의 동선·동작·표정, 공의 궤적, 시선, 편집표 |
| `human5.py` | 인체, 표정 단위 10종(눈·눈썹·입·코), 시선 추적, 니트 장갑 |
| `people5.py <이름>` | 한 명의 전 구간 자세와 의류 물리 계산. `--fast`는 의류 물리 생략 |
| `untuck.py <이름>` | 반바지와 속바지가 상의를 뚫고 나온 곳을 찾아 안쪽으로 밀어 넣음 |
| `inner.py <이름>` | 크게 튀어나온 주름을 다리 쪽으로 밀어 넣는 보조 보정(카메라 앞 수비수 `def2`에만 사용) |
| `splice.py` | 일부 구간만 다시 계산한 동작을 이어 붙임 |
| `crowd5.py` | 관중 1만 4천여 명. 12가지 체형, 14가지 자세, 사람마다 다른 반응 시간 |
| `scene5.py` | 경기장·잔디·조명·카메라, Blender Cycles 렌더 |
| `post/` | 색 보정, 번짐, 센서 노이즈 (Three.js) |
| `audio.py` | 관중 함성, 발소리, 타격음 합성 |
| `pass.sh`, `final.sh` | 전체 렌더, 조립. 167번 프레임은 공 카메라가 수비수를 통과하므로 `NOCAM=def2 FR=167`로 따로 렌더 |

기본 인체와 의류·손·피부 계산 코드(`human2.py`~`human3.py`, `parts4.py`, `cloth.cpp`, `limbs.cpp`, `detail.cpp`)는 `../ep02-son-burnley/render-test/`에 있다.

순서: `python3 crowd5.py` → `python3 people5.py hero`(다른 일곱 명도 동일) → `untuck.py --write`(`PART=undersh`로 한 번 더) → `pass.sh` → `final.sh`.
CPU 4코어에서 의류 계산 약 35분, 렌더 프레임당 약 30초, 메모리 약 8 GB. 경로는 작업 폴더 기준으로 고정돼 있어 다른 곳에서는 `EP`, `B` 값을 바꿔야 한다.

자료: MakeHuman 인체·피부(CC0), Poly Haven 축구공(CC0). 용량 때문에 저장소에는 넣지 않았다.
