from ultralytics import solutions

# 1. 검색 앱 생성
app = solutions.SearchApp(
    # data="",    # 사진 폴더 경로
    device="cpu",
)

# 2. 앱 서버 생성
app.run(debug=True)