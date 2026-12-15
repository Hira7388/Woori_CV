import urllib.request   # 인터넷 주소로 자료 요청
import json # 글자로 된 자료를 dict 모양으로 변경
import pandas as pd # 자료를 엑셀 같은 표로 다루는 도구   # pip install pandas
import os
from dotenv import load_dotenv
load_dotenv()
KEY = os.getenv("ITS_KEY")

# 1. 키 인증
# key = KEY

# 2. 도로 유형
road_type = "its"

# 3. 관심 영역(경도 위도)
minX, maxX = 120.95, 127.02
minY, maxY = 30.55, 37.65
getType = "json"

# 4. API 파라미터 조립
url_cctv = (
    f"https://openapi.its.go.kr:9443/cctvInfo"
    f"?apiKey={KEY}&type={road_type}&cctvType=1"
    f"&minX={minX}&maxX={maxX}"
    f"&minY={minY}&maxY={maxY}"
    f"&getType={getType}"
)

# 5. 요청
response = urllib.request.urlopen(url_cctv)
# print(f"response: {response}")

# 6. btyes => str
json_str = response.read().decode("utf-8")
# print(f"json_str: {json_str}")

# 7. str => dict
json_dict = json.loads(json_str)
# print(f"json_dict: {json_dict}")

# 8. dict => 데이터프레임
cctv_play = pd.json_normalize(
    json_dict["response"]["data"]
)
# print(f"cctv_play: {cctv_play}")

# 9. 9. CCTV 영상 출력
test_url = cctv_play["cctvurl"][77]
print(f"선택된 CCTV URL: {test_url}")