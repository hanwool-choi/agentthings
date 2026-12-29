# 자료 출처

게임에서 추출한 파일, 유저 패치 파일, 중계 영상은 들어 있지 않습니다.

## 들어 있거나 가공해서 쓴 자료

| 자료 | 쓴 곳 | 조건 |
|---|---|---|
| [google-research/football](https://github.com/google-research/football) 엔진 폴더의 동작 파일 | 슛, 태클, 선방 등 축구 동작 | Unlicense (동작 파일을 따로 언급하지는 않음) |
| [CMU Graphics Lab Motion Capture Database](http://mocap.cs.cmu.edu) | 걷기, 달리기 | 상업 이용 가능, 데이터 자체의 재판매 금지 |
| [MakeHuman / MPFB](https://github.com/makehumancommunity/mpfb2) 기본 인체와 피부 그림 | 머리 모형의 바탕, 얼굴 그림의 피부색 바탕 | CC0 |
| [three.js](https://threejs.org) | 화면 그리기 | MIT |

The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.

## 손흥민 편에서 계산에만 쓴 도구 (파일은 들어 있지 않음)

- 자세 인식 모델: [RTMPose / RTMW](https://github.com/open-mmlab/mmpose/tree/main/projects/rtmpose) (Apache-2.0). 원본 영상에서 선수 관절 위치를 재는 데 썼습니다.
- 사용자가 제공한 원본 중계 영상: 카메라, 선수, 공의 위치와 시점을 재는 데만 썼습니다. 영상의 화면과 소리는 완성본과 저장소에 없습니다. 남은 것은 `scenes/son_2019/data`의 숫자 자료입니다.

## 비율만 참고한 사진 (파일은 들어 있지 않음)

사진의 픽셀은 쓰지 않았습니다. 머리 모양과 이목구비의 비율을 눈으로 확인하는 데만 썼습니다.

- 박지성: 위키미디어 공용의 [Park Ji-Sung 20080429.jpg](https://commons.wikimedia.org/wiki/File:Park_Ji-Sung_20080429.jpg), [박지성 분류](https://commons.wikimedia.org/wiki/Category:Park_Ji-sung)
- 루이 사아: [Louis Saha, Everton.jpg](https://commons.wikimedia.org/wiki/File:Louis_Saha,_Everton.jpg), [사아 분류](https://commons.wikimedia.org/wiki/Category:Louis_Saha)
- 웨인 루니: [Wayne Rooney.jpg](https://commons.wikimedia.org/wiki/File:Wayne_Rooney.jpg)
- 손흥민: 위키미디어 공용의 [Son Heung-min at 2019 AFC Asian Cup.jpg](https://commons.wikimedia.org/wiki/File:Son_Heung-min_at_2019_AFC_Asian_Cup.jpg) (CC BY 4.0). 얼굴 비율만 참고했습니다.
- 박지성 경기 당일의 머리 모양과 표정: 유튜브 [원본 영상](https://www.youtube.com/watch?v=XDcDviZxq2g)의 공개 정지 화면

## 규격만 참고한 문서

- [pes6-recomp](https://github.com/kilnan/pes6-recomp) (GPL-3.0): 화면 크기, 조명 수, 화면 정보 위치 같은 수치만 읽었습니다. 코드는 쓰지 않았습니다.
- [Kitserver 6 설명서](https://github.com/kitserver/kitserver6): 유니폼과 얼굴 그림의 크기
