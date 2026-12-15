import matplotlib.pyplot as plt # 시각화 관련
from PIL import Image, ImageEnhance, ImageOps   # 이미지 증강

# 1. 이미지 불러오기
img = Image.open("04_data/captured_images/Dog.jpg")
img = img.convert("RGB") # 채널 변경? # 기존의 RGBA => RGB, A : 투명 채널 (뒷 배경?)

# 2. 이미지 증강 - 회전
img_rotated = img.rotate(90)

# 3. 이미지 증강 - 밝기 조절
enhancer = ImageEnhance.Brightness(img)
img_brightness = enhancer.enhance(0.5)

# 4. 이미지 증강 - 좌우 반전
img_flip = ImageOps.mirror(img)

# 4-1. 이미지 증강 - To grey
img_gray = ImageOps.grayscale(img)

# 4-2. 이미지 증강 - Invert
img_invert = ImageOps.invert(img)


# 5. 시각화
fig, ax = plt.subplots(2, 3, figsize=(20, 10))

# 5-1. 원본
ax[0, 0].imshow(img)
ax[0, 0].axis('off')
ax[0, 0].set_title("Original")

# 5-2. 회전
ax[0, 1].imshow(img_rotated)
ax[0, 1].axis('off')
ax[0, 1].set_title("Rotated 90")

# 5-3. 밝기
ax[0, 2].imshow(img_brightness)
ax[0, 2].axis('off')
ax[0, 2].set_title("Brightness")

# 5-4. 좌우 반전
ax[1, 0].imshow(img_flip)
ax[1, 0].axis('off')
ax[1, 0].set_title("Flip")

# 5-5. To Gray
ax[1, 1].imshow(img_gray)
ax[1, 1].axis('off')
ax[1, 1].set_title("To Gray")

# 5-5. Sharpness
ax[1, 2].imshow(img_invert)
ax[1, 2].axis('off')
ax[1, 2].set_title("Invert")

plt.show()

# 6. 이미지 저장
img_rotated.save("./04_data/captured_images/img_rotated.jpg")
img_brightness.save("./04_data/captured_images/img_brightness.jpg")
img_flip.save("./04_data/captured_images/img_flip.jpg")
img_gray.save("./04_data/captured_images/img_gray.jpg")
img_invert.save("./04_data/captured_images/img_invert.jpg")
img.save("./04_data/captured_images/original.jpg")


print("이미지 저장이 완료되었습니다.")