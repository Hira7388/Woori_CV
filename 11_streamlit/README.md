# 11_streamlit

Python만으로 웹 앱을 만들어 CCTV YOLO 탐지 화면과 실시간 그래프를 보여 주는 실습입니다. (강의 페이지 `streamlit.html` 요약)

## 배운 내용
- Streamlit은 스크립트를 위에서 아래로 실행하는 구조이고, 실행은 `streamlit run 파일명.py`.
- `st.set_page_config(layout="wide")`는 코드 최상단에 둔다.
- `st.empty()`로 빈 자리(placeholder)를 만들고, 루프 안에서 계속 덮어써 영상처럼 보이게 한다.
- `@st.cache_resource`로 모델을 한 번만 로드한다.

## 진행 순서
1. `pip install streamlit`.
2. placeholder 생성 후 `cv2.VideoCapture(m3u8 URL)`로 CCTV 연결.
3. 프레임마다 `model(frame)` → `results[0].plot()` → `frame_placeholder.image(frame, channels="BGR")`.
4. 레이아웃을 2단으로: 위는 영상, 아래는 `chart_box.bar_chart(counts)`로 탐지 개수 막대그래프 갱신.
   - 라벨은 `pd.Series(labels, dtype=str).value_counts()`로 센다. (`dtype=str`은 탐지 0개일 때 오류 방지)
5. 종료 시 `cap.release()`.

## 파일
| 파일 | 내용 |
|---|---|
| `v11_02_streamlit_basic.py` | YOLO 실시간 CCTV 탐지 기본 앱 |

## 주의할 점
- OpenCV는 BGR 순서라 `channels="BGR"`을 지정해야 색이 맞다.
- 루프가 끝나지 않으므로 중지 제어(예: `st.button`)가 필요할 수 있다.
- 예제 CCTV 주소는 외부 서비스라 접속 불가하거나 바뀔 수 있다.
- 모델 가중치(`yolo11n.pt`)는 git에 올리지 않는다.
- 가중치는 이 폴더가 아니라 상위 폴더(`woori/yolo11n.pt`)의 파일을 쓴다. `YOLO("yolo11n.pt")`처럼 이름만 주면 실행 위치(cwd)에서만 찾고 없으면 새로 내려받기 때문에, 코드에서 `Path(__file__).resolve().parent.parent / "yolo11n.pt"`로 경로를 고정했다.
