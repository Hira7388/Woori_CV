from ultralytics import YOLO

model = YOLO("05_yolo/01_basic/make_cls_yolo_model/runs/classify/expr2_exp1/weights/best.pt")

model(
    "05_yolo/01_basic/make_cls_yolo_model/dataset_study/1797213227579_8jm5k9.jpg",
    save=True,
    conf=0.1,   # 정확도를 엄격히 보고 싶은 경우 수치를 더 늘린다.
    max_det=3,  # 최대 탐지할 개수
    save_txt=True,  # labels 폴더가 추가로 생성되고 라벨링 진행된 txt 파일이 생성된다. (1차 라벨링을 모델이 해줄 수 있다.)
    visualize=True, # 모델이 어디를 보고 있는지 추가 사진(*_cam.jpg)을 추가로 생성한다.
)