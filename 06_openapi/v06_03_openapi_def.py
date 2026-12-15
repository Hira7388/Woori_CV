import urllib.request   # 인터넷 주소로 자료 요청
import json # 글자로 된 자료를 dict 모양으로 변경
import pandas as pd # 자료를 엑셀 같은 표로 다루는 도구   # pip install pandas
import os
from dotenv import load_dotenv
load_dotenv()
KEY = os.getenv("ITS_KEY")

# its_cctv 함수로 만들어 주세요
# 매개변수는 cctv_index
# 반환값은 cctv url
def its_cctv(cctv_index: int = 1) -> str:
    # 1. 키 인증
    key = KEY
    # 2. 도로 유형
    road_type = "its"
    # 3. 관심 영역(경도 위도)
    minX, maxX = 120.95, 127.02
    minY, maxY = 30.55, 37.65
    getType = "json"
    # 4. API 파라미터 조립
    url_cctv = (
        f"https://openapi.its.go.kr:9443/cctvInfo"
        f"?apiKey={key}&type={road_type}&cctvType=1"
        f"&minX={minX}&maxX={maxX}"
        f"&minY={minY}&maxY={maxY}"
        f"&getType={getType}"
    )
    
    response = urllib.request.urlopen(url_cctv)
    json_str = response.read().decode("utf-8")
    json_dict = json.loads(json_str)
    cctv_play = pd.json_normalize(
        json_dict["response"]["data"]
    )
    cctv_url = cctv_play["cctvurl"][cctv_index]
    print(f"선택된 CCTV URL: {cctv_url}")
    
    return cctv_url

if __name__ == "__main__":
    its_cctv(3)