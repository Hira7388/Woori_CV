# 10_ocr

이미지에서 글자를 추출하는 OCR 실습입니다. (강의 페이지 `ocr.html` 요약)

## 배운 내용
- 구성: Tesseract 엔진(외부 프로그램, 구글 개발) + `pytesseract`(파이썬 래퍼) + `Pillow`(이미지 로드).
- `pytesseract.image_to_string(image, lang=...)`로 텍스트를 얻고, `lang`으로 언어를 지정한다. (`eng`, `kor`, `eng+kor`)
- 대안 도구로 EasyOCR, PaddleOCR가 언급됨.

## 진행 순서
1. Windows용 Tesseract-OCR 설치 (기본 경로 `C:/Program Files/Tesseract-OCR/tesseract.exe`), 한국어는 `kor` 언어팩 추가.
2. `pip install pytesseract pillow`.
3. `pytesseract.pytesseract.tesseract_cmd`에 실행 파일 경로 지정.
4. `Image.open()` 후 `image_to_string` 호출.

## 파일
| 파일 | 내용 |
|---|---|
| `v10_02_ocr_img.py` | 영어 이미지 OCR (`lang="eng"`) |
| `v10_03_ocr_kor.py` | 영어+한국어 OCR (`lang="eng+kor"`) |
| `ocr.png`, `ocr_eng_kor.png` | 실습 이미지 |

## 주의할 점
- `kor` 언어팩이 없으면 실행 시 오류가 난다.
- 저해상도나 특수 글꼴은 인식률이 낮다. 흑백 변환, 크기 조정 같은 전처리를 권장.
- 결과에 줄바꿈이 섞이므로 `.strip()`으로 정리.
- 이미지 경로는 실행 위치에 따라 달라질 수 있다.
