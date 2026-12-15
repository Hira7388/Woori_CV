# build_dataset.py — raw/fashion-mnist 에서 clothes / shoes / bag 3클래스 dataset/ 만들기
# 실행(프로젝트 폴더에서): python build_dataset.py
# 원본(raw/)은 읽기만 하고 복사본만 dataset/ 에 만든다.

import random
import shutil
from pathlib import Path

RAW = Path("raw/fashion-mnist")
OUT = Path("dataset")
SEED = 42  # 같은 seed → 다시 실행해도 같은 이미지가 뽑힌다

# 폴더 번호 → 우리 클래스 (대응표 확인 완료)
GROUPS = {
    "clothes": [0, 1, 2, 3, 4, 6],  # 티셔츠·하의·풀오버·드레스·코트·셔츠
    "shoes": [5, 7, 9],             # 샌들·스니커즈·앵클부츠
    "bag": [8],                     # 가방
}

# 클래스당 장수 (7:2:1 → 300장)
SPLIT = {"train": 210, "val": 60, "test": 30}


def sample_files(folder: Path, n: int, rng: random.Random) -> list[Path]:
    """folder 안의 png 에서 서로 다른 n 장을 무작위로 골라 돌려준다."""
    files = sorted(folder.glob("*.png"))
    if len(files) < n:
        raise ValueError(f"현재 폴더: {folder}\n 현재 파일 수: {len(files)}\n 필요한 수: {n}")
    return rng.sample(files, n)


def main():
    rng = random.Random(SEED)

    for cls, folders in GROUPS.items():
        k = len(folders)  # 이 클래스를 이루는 하위 종류 수
        assert all(n % k == 0 for n in SPLIT.values()), f"{cls}: 장수가 {k}로 나누어떨어지지 않음"
        per = {s: n // k for s, n in SPLIT.items()}  # 하위 종류 1개당 장수

        for f in folders:
            # train + val 은 원본 train 에서 한 번에 뽑아 앞/뒤로 잘라 쓴다 → 서로 겹치지 않음
            pool = sample_files(RAW / "train" / str(f), per["train"] + per["val"], rng)
            chosen = {
                "train": pool[: per["train"]],
                "val": pool[per["train"] :],
                "test": sample_files(RAW / "test" / str(f), per["test"], rng),  # test 는 원본 test 에서
            }
            for split, files in chosen.items():
                dest = OUT / split / cls
                dest.mkdir(parents=True, exist_ok=True)
                for p in files:
                    shutil.copy2(p, dest / f"{f}_{p.name}")  # 하위 종류 번호를 앞에 붙여 이름 충돌 방지

    # 결과 장수 출력
    for split in SPLIT:
        for cls in GROUPS:
            print(split, cls, len(list((OUT / split / cls).glob("*.png"))))


if __name__ == "__main__":
    main()
