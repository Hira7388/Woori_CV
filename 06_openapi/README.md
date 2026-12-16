# 06_openapi

공공 API로 CCTV 데이터를 받아 YOLO로 분석하는 실습입니다. (강의 페이지 `openapi.html` 요약)

## 배운 내용
- 공공 API 사용 흐름: 인증키 신청 → 키와 조건(도로 유형, 좌표 범위)을 담은 URL 요청 → JSON 응답 파싱.
- 국토교통부 ITS 국가교통정보센터 OpenAPI의 응답에서 CCTV 영상 주소(`cctvurl`)를 꺼내 쓴다.
- 그 외 페이지에서 소개한 API: 알라딘(도서), 기상청 단기예보(data.go.kr), 카카오 로컬, 네이버 검색, Tmap. 각각 키 발급과 호출 예제가 있다.

## 진행 순서
1. 인증키 발급, 요청 파라미터 정리 (`type`=its/ex, `minX·maxX·minY·maxY`, `getType=json`).
2. `urllib`로 요청 → bytes → str → dict → DataFrame(`pd.json_normalize`) 변환 후 `cctvurl` 선택.
3. 위 과정을 `its_cctv(cctv_index)` 함수로 묶어 다른 파일에서 import.
4. `cv2.VideoCapture(URL)`로 영상에 연결하고 YOLO(`yolo11n.pt`)로 프레임마다 탐지, `results[0].plot()`으로 표시.

## 파일
| 파일 | 내용 |
|---|---|
| `v06_01_openapi.py`, `v06_02_openapi.py` | ITS API 요청과 응답 확인 |
| `v06_03_openapi_def.py` | 요청 로직을 함수로 분리 |
| `v06_04_openapi_yolo.py` | CCTV 영상 주소를 YOLO 추론에 연결 |

## 주의할 점
- 인증키는 코드에 쓰지 않고 `.env`의 `ITS_KEY`에 둔다. (`.env.example` 참고) 강의 페이지 예제에는 키가 직접 적혀 있으므로 그대로 옮기지 않는다.
- 응답 개수와 CCTV 이름은 실행 시점마다 달라진다.
- 실행 환경은 `py311`.
