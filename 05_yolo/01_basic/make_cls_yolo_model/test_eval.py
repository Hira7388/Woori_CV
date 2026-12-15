from ultralytics import YOLO # 어차피 best.pt쓰면 필요 없는 상태?

if __name__ == "__main__":
    i = 0
    while i < 5:
        model = YOLO(f"runs/classify/expr_exp{i+1}/weights/best.pt")
        metrics = model.val(data="dataset_expr", split="test")   # test 폴더로 채점
        print(f"모델: {metrics.top1}, 실험명: expr_exp{i+1}")                                  # test 정확도
        i += 1