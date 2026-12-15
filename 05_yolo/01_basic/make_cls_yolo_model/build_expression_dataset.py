# build_expression_dataset.py — FER 가공본 + FANE 를 합쳐 happy / sad / normal 3클래스 dataset_expr/ 만들기
# 실행(프로젝트 폴더에서): python build_expression_dataset.py
# 원본 폴더는 읽기만 하고, 복사본만 dataset_expr/ 에 만든다.

import hashlib
import random
import shutil
from pathlib import Path

from PIL import Image

FER = Path("Facial Emotion Recognition.v2i.folder")       # 흑백, 증강본 포함 (원본 1장당 3개 버전)
FANE = Path("FANE Facial Expressions & Emotion Dataset")  # 대부분 컬러, 일부 깨진 파일 있음
OUT = Path("dataset_expr")
SEED = 42

# 원본 폴더 이름 → 우리 클래스 이름 (채점 서버는 happy · sad · normal 로 본다)
CLASS_MAP = {"happy": "happy", "sad": "sad", "neutral": "normal"}

# 출처별로 클래스당 뽑을 장수 → 클래스당 총 2000장 (세 클래스 모두 같은 비율)
PER_SOURCE = {"fer": 800, "fane": 1200}
RATIO = {"train": 0.7, "val": 0.2}  # 나머지는 test


def one_per_source(files: list[Path]) -> list[Path]:
    """FER 는 같은 원본에서 만든 증강본이 3개씩 있다. 원본마다 1개만 남긴 리스트를 돌려준다."""
    # TODO(human): 파일 이름에서 원본 id 를 뽑아 id 당 1개만 남기기
    seen = set()
    out = []
    for p in files:
        src_id = p.name.split("_jpg.")[0]
        if src_id not in seen:
            seen.add(src_id)
            out.append(p)
    return out
    # raise NotImplementedError


def readable_images(files: list[Path]) -> list[Path]:
    """깨져서 열리지 않는 이미지는 제외한다."""
    ok = []
    for p in files:
        try:
            with Image.open(p) as im:
                im.verify()
            ok.append(p)
        except Exception:
            print("깨진 파일 제외:", p.name)
    return ok


def drop_exact_duplicates(files: list[Path]) -> list[Path]:
    """파일 내용이 완전히 같은 이미지는 1개만 남긴다."""
    seen, out = set(), []
    for p in files:
        h = hashlib.md5(p.read_bytes()).hexdigest()
        if h not in seen:
            seen.add(h)
            out.append(p)
    return out


def cross_class_hashes() -> set[str]:
    """FANE 에서 2개 이상의 클래스 폴더에 같은 내용으로 들어 있는 이미지(정답이 모호함)의 해시."""
    owners: dict[str, set[str]] = {}
    for folder_name in CLASS_MAP:
        for p in (FANE / folder_name).glob("*.jpg"):
            owners.setdefault(hashlib.md5(p.read_bytes()).hexdigest(), set()).add(folder_name)
    return {h for h, folders in owners.items() if len(folders) > 1}


def candidates(source: str, folder_name: str, ambiguous: set[str]) -> list[Path]:
    if source == "fer":
        files = []
        for split in ("train", "test"):  # 원본 split 은 무시하고 전부 한 풀로 모은 뒤 우리가 다시 나눔
            files += sorted((FER / split / folder_name).glob("*.jpg"))
        return one_per_source(files)
    files = sorted((FANE / folder_name).glob("*.jpg"))
    files = [p for p in files if hashlib.md5(p.read_bytes()).hexdigest() not in ambiguous]  # 클래스 모순 사진 제외
    return drop_exact_duplicates(readable_images(files))


def main():
    if OUT.exists():
        raise SystemExit(f"{OUT} 가 이미 있음 → 지우거나 이름을 바꾼 뒤 다시 실행")
    rng = random.Random(SEED)
    ambiguous = cross_class_hashes()
    print("클래스가 모순되는 FANE 이미지(제외):", len(ambiguous), "종류")

    for folder_name, cls in CLASS_MAP.items():
        for source, n in PER_SOURCE.items():
            pool = candidates(source, folder_name, ambiguous)
            if len(pool) < n:
                raise SystemExit(f"{source}/{folder_name}: {len(pool)}장뿐이라 {n}장을 못 뽑음")
            picked = rng.sample(pool, n)  # 출처별로 따로 뽑아 split 에도 같은 비율로 들어가게 함
            n_train, n_val = int(n * RATIO["train"]), int(n * RATIO["val"])
            parts = {"train": picked[:n_train], "val": picked[n_train:n_train + n_val], "test": picked[n_train + n_val:]}
            for split, files in parts.items():
                dest = OUT / split / cls
                dest.mkdir(parents=True, exist_ok=True)
                for p in files:
                    shutil.copy2(p, dest / f"{source}_{p.name}")  # 출처 이름을 앞에 붙임

    for split in ("train", "val", "test"):
        for cls in CLASS_MAP.values():
            files = list((OUT / split / cls).glob("*.jpg"))
            fer_n = sum(f.name.startswith("fer_") for f in files)
            print(split, cls, len(files), f"(fer {fer_n} / fane {len(files) - fer_n})")


if __name__ == "__main__":
    main()
