import cv2
import matplotlib.pyplot as plt

image=cv2.imread("Colorful Image.webp")
image_rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
plt.imshow(image_rgb)
plt.title("RGB Image")
plt.show()

image_grey=cv2.cvtColor(image_rgb,cv2.COLOR_BGR2GRAY)
plt.imshow(image_grey)
plt.title("RGB Image")
plt.show()

cropped_image=image[50:100,100:200]
image_crop=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
plt.imshow(image_crop)
plt.title("RGB Image")
plt.show()